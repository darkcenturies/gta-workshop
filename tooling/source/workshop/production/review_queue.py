"""Edit embedded Studio job defaults offline. Always create a new destination."""

import argparse
import csv
import json
from pathlib import Path
import re

HEADER = ["code", "status", "owner", "next"]
LEGACY_LANES = ("Next", "Working", "Check in game", "Waiting", "Recorded")
LANES = LEGACY_LANES + ("Deferred",)
BOARD = re.compile(r"\bcol\s*=\s*(\[[^\]]*\])")
START = re.compile(r"<script\b[^>]*>\s*const\s+D\s*=\s*", re.I)
SPACE = re.compile(r"[ \t\r\n]*")
STRING = re.compile(r'"(?:[^"\\]|\\.)*"')


def invalid_number(value):
    raise ValueError(f"Invalid JSON number {value}")


def job_array(html):
    """Read only top-level members of D by offset. Nested jobs keys are unrelated."""
    starts = list(START.finditer(html))
    if len(starts) != 1:
        raise ValueError("Expected one script beginning with const D=")
    decoder = json.JSONDecoder(parse_constant=invalid_number)

    def after(pos, token):
        if not html.startswith(token, pos):
            raise ValueError(f"Expected {token!r} at character {pos}")
        return SPACE.match(html, pos + len(token)).end()

    pos = after(starts[0].end(), "{")
    found = None
    keys = set()
    while True:
        key, end = decoder.raw_decode(html, pos)
        if not isinstance(key, str) or key in keys:
            raise ValueError(f"Invalid or duplicate D key at character {pos}")
        keys.add(key)
        pos = after(SPACE.match(html, end).end(), ":")
        value, end = decoder.raw_decode(html, pos)
        if key == "jobs":
            if not isinstance(value, list) or not value:
                raise ValueError("Expected a nonempty D.jobs array")
            found = value, pos, end
        del value
        pos = SPACE.match(html, end).end()
        if html.startswith("}", pos):
            break
        pos = after(pos, ",")
    if found is None:
        raise ValueError("Missing D.jobs")
    if not re.match(r"\s*(?:;|</script\s*>)", html[pos + 1 : pos + 256], re.I):
        raise ValueError("Expected the end of the const D assignment")
    # Older Studio pages cannot display a Deferred card. Inspect the literal
    # lane list after the data, never an assignment embedded in a job string.
    board = BOARD.search(html, pos + 1)
    lanes = LANES
    if board:
        lanes = tuple(json.loads(board[1].replace("'", '"')))
        if lanes not in (LEGACY_LANES, LANES):
            raise ValueError("Unrecognised Studio column list")
    return found, lanes


def index_jobs(html):
    (rows, start, end), lanes = job_array(html)
    # Once validated, each row has exactly four JSON string tokens in source order.
    tokens = STRING.finditer(html, start, end)
    jobs = {}
    for number, row in enumerate(rows, 1):
        if not (
            isinstance(row, list)
            and len(row) == 4
            and all(isinstance(s, str) for s in row)
        ):
            raise ValueError(f"Job {number} must contain four strings")
        code = row[0].partition(" ")[0]
        if not re.fullmatch(r"[A-Z]+[0-9]+", code) or code in jobs:
            raise ValueError(f"Invalid or duplicate job code {code!r}")
        if row[1] not in lanes:
            raise ValueError(f"{code} has an unknown Studio lane {row[1]!r}")
        spans = [next(tokens).span() for _ in row]
        jobs[code] = (row, spans)
    return jobs, lanes


def changes(path, jobs, lanes):
    edits = []
    seen = set()
    with path.open(encoding="utf-8-sig", newline="") as stream:
        reader = csv.reader(stream, strict=True)
        if next(reader, None) != HEADER:
            raise ValueError("Expected CSV header " + ",".join(HEADER))
        for fields in reader:
            if not fields:
                continue
            line = reader.line_num
            if len(fields) != len(HEADER):
                raise ValueError(f"CSV line {line} needs four fields")
            code = fields[0]
            if code not in jobs or code in seen:
                raise ValueError(
                    f"CSV line {line} has unknown or duplicate code {code!r}"
                )
            seen.add(code)
            row, spans = jobs[code]
            for i, new in enumerate(fields[1:], 1):
                if not new or new == row[i]:
                    continue
                if not new.strip() or "\0" in new:
                    raise ValueError(f"CSV line {line} has invalid {HEADER[i]}")
                if i == 1 and new not in lanes:
                    raise ValueError(f"{code} status must be one of {', '.join(lanes)}")
                # Literal HTML end tags must never reach the script parser.
                literal = json.dumps(new).replace("<", r"\u003c")
                edits.append((*spans[i], literal, code, HEADER[i], row[i], new))
    if not seen:
        raise ValueError("CSV contains no jobs")
    return sorted(edits)


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument(
        "--studio",
        type=Path,
        default=Path(__file__).with_name("Studio.html"),
        help="source HTML (default Studio.html beside this tool)",
    )
    actions = parser.add_subparsers(dest="action", required=True)
    export = actions.add_parser("export", help="create a new CSV of job defaults")
    export.add_argument("csv", type=Path)
    update = actions.add_parser("update", help="preview changes or write new HTML")
    update.add_argument("csv", type=Path)
    mode = update.add_mutually_exclusive_group(required=True)
    mode.add_argument(
        "--dry-run", action="store_true", help="validate and show changes only"
    )
    mode.add_argument("--output", type=Path, help="new HTML path, must not exist")
    args = parser.parse_args()
    try:
        # Binary I/O preserves the original UTF-8 BOM, mixed line endings and whitespace.
        html = args.studio.read_bytes().decode("utf-8")
        jobs, lanes = index_jobs(html)
        if args.action == "export":
            with args.csv.open("x", encoding="utf-8-sig", newline="") as stream:
                writer = csv.writer(stream)
                writer.writerow(HEADER)
                for code, (row, _) in jobs.items():
                    writer.writerow([code, *row[1:]])
            print(f"Exported {len(jobs)} jobs.")
            return

        edits = changes(args.csv, jobs, lanes)
        for _, _, _, code, field, old, new in edits:
            print(f"{code} {field}  {ascii(old)} -> {ascii(new)}")
        print(f"{len(jobs)} jobs checked, {len(edits)} fields changed in preview.")
        if args.dry_run or not edits:
            print("No files written.")
            return
        with args.output.open("xb") as stream:
            pos = 0
            for start, end, literal, *_ in edits:
                stream.write(html[pos:start].encode("utf-8"))
                stream.write(literal.encode("ascii"))
                pos = end
            stream.write(html[pos:].encode("utf-8"))
        print("Created new Studio HTML.")
    except (OSError, ValueError, csv.Error, RecursionError) as error:
        parser.error(str(error))


if __name__ == "__main__":
    main()
