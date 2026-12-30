"""Verify public tool source, hashes, Python syntax and the approved inventory."""
import ast
import hashlib
import json
from pathlib import Path
import re
import subprocess

ROOT = Path(__file__).resolve().parents[1]


def check_field_guides(topics, tracked):
    """Keep the reading paths, catalogue and evidence records in agreement."""
    catalog = (ROOT / "docs/workshop/CATALOG.md").read_text(encoding="utf-8")
    findings = json.loads((ROOT / "research/gta3-public-findings.json").read_text(encoding="utf-8"))
    records = {row["id"]: row for row in findings["records"]}
    assert len(records) == len(findings["records"]), "Duplicate finding ID"
    checked = set()
    for topic in topics:
        if "field_guide" not in topic and "field_cases" not in topic:
            continue
        guide = topic["field_guide"]
        assert guide in tracked and guide.startswith("docs/workshop/"), guide
        path = ROOT / guide
        text = path.read_text(encoding="utf-8")
        # Field guides use simple ASCII section names for stable GitHub anchors.
        anchors = [name.lower().replace(" ", "-") for name in
                   re.findall(r"^## ([A-Za-z0-9 ]+)$", text, re.M)]
        for case in topic["field_cases"]:
            assert case not in checked and anchors.count(case) == 1, case
            assert f"]({path.name}#{case})" in catalog, f"Missing catalogue link for {case}"
            sources = {item.get("path") for item in records[case]["sources"]}
            assert guide in sources and any(s and s != guide and s in tracked for s in sources), case
            checked.add(case)
        for target in re.findall(r"\]\(([^()\s]+)\)", text):
            if target.startswith("https://"):
                continue
            link, _, anchor = target.partition("#")
            dest = (path.parent / link).resolve() if link else path
            assert dest.relative_to(ROOT).as_posix() in tracked, target
            if anchor:
                page = dest.read_text(encoding="utf-8")
                headings = re.findall(r"^#{1,6} (.+)$", page, re.M)
                assert (f'id="{anchor}"' in page or
                        anchor in [h.lower().replace(" ", "-") for h in headings]), target
    assert checked, "No field cases indexed"
    print(f"{len(checked)} field cases matched their guide, catalogue links and findings.")


def check_versioning(rule, tracked):
    """Keep the mandatory Kalcor policy reachable from each review entry point."""
    assert rule["name"] == "Kalcor" and rule["required"] is True, "Kalcor versioning is required"
    policy, anchor = rule["policy"].split("#")
    assert policy in tracked and rule["evidence"] in tracked
    guide = (ROOT / policy).read_text(encoding="utf-8")
    heading = "## Kalcor versioning"
    assert guide.splitlines().count(heading) == 1 and anchor == "kalcor-versioning"
    assert f"](#{anchor})" in guide.split("## Review record\n", 1)[1]
    for entry in ("AGENTS.md", "CONTRIBUTING.md", "PUBLICATION.md",
                  ".github/pull_request_template.md", "docs/workshop/CATALOG.md", rule["evidence"]):
        source = ROOT / entry
        links = re.findall(r"\[Kalcor versioning\]\(([^)]+)\)", source.read_text(encoding="utf-8"))
        assert len(links) == 1, f"Missing or duplicate Kalcor policy link in {entry}"
        link = links[0]
        if link.startswith("https://"):
            assert link == "https://github.com/darkcenturies/gta-workshop/blob/main/" + rule["policy"]
        else:
            destination, _, fragment = link.partition("#")
            assert (source.parent / destination).resolve() == ROOT / policy and fragment == anchor, entry


def main():
    registry = json.loads((ROOT / "tooling/registry.json").read_text())
    ids = set()
    commands = set()
    for entry in registry["entries"]:
        assert entry["id"] not in ids
        ids.add(entry["id"])
        if 'command' in entry:
            assert entry['command'] == entry['family']
            assert entry['command'] not in commands
            commands.add(entry['command'])
        path = ROOT / entry["path"]
        assert path.resolve().is_relative_to(ROOT / "tooling/source")
        data = path.read_bytes()
        assert hashlib.sha256(data).hexdigest() == entry["sha256"], entry["path"]
        text = data.decode("utf-8-sig")
        assert not re.search(r'(?:gh[pousr]_|github_pat_)[A-Za-z0-9_]{20,}|-----BEGIN [A-Z ]*PRIVATE KEY', text), entry["path"]
        if path.suffix == ".py":
            ast.parse(text, filename=entry["path"])
    assert {e["path"] for e in registry["entries"]} == {
        p.relative_to(ROOT).as_posix() for p in (ROOT / "tooling/source").rglob("*")
        if p.is_file() and p.name != "LICENSE" and "__pycache__" not in p.parts
    }
    catalog = json.loads((ROOT / "docs/workshop/catalog.json").read_text())
    families = catalog["method_families"]
    original = {'valkyrie-' + name for name in
                ('models', 'world', 'routes', 'textures', 'collision', 'animation',
                 'binary', 'pipeline', 'content', 'signal')}
    standalone = {'valkyrie-' + name for name in
                  ('scripts', 'timing', 'rendering', 'population', 'settings', 'saves',
                   'capture', 'diagnostics', 'restoration')}
    assert {family['id'] for family in families} == original | standalone
    assert commands == standalone
    assert len(families) == len(original | standalone)
    assert {entry["family"] for entry in registry["entries"]} == {family["id"] for family in families}
    for family in families:
        assert set(family["source_paths"]) == {
            e["path"] for e in registry["entries"] if e["family"] == family["id"]
        }
    approved = json.loads((ROOT / "publication/approved-files.json").read_text())["paths"]
    tracked = subprocess.check_output(["git", "ls-files"], cwd=ROOT, text=True).splitlines()
    check_versioning(catalog["versioning"], set(tracked))
    production = catalog["production"]
    expected = {
        "reference-alignment", "vehicle-materials", "character-continuity",
        "photosculpture", "mission-handoff", "animation-contacts",
        "rendering-controls", "visual-comparisons", "sound-production",
    }
    assert expected <= set(production["field_cases"]), "Missing production cases"
    check_field_guides([*catalog["topics"], production], set(tracked))
    # Inspect literal metadata without executing a newly contributed tool.
    module = ast.parse((ROOT / "tooling/source/workshop/production/review.py").read_text(encoding="utf-8"))
    routes = next(ast.literal_eval(n.value) for n in module.body if isinstance(n, ast.Assign)
                  and getattr(n.targets[0], "id", None) == "ROUTES")
    assert {guide for _, guide in routes.values()} == {
        "MAPPING.md", *("PRODUCTION.md#" + case for case in production["field_cases"])
    }, "Review planner and indexed methods differ"
    assert len(routes) == len(production["field_cases"]) + 1
    assert set(approved) == set(tracked), "Stage new public paths before this check."
    assert not any(p.startswith(("client/", "deploy/", "third_party/")) for p in tracked)
    print(f'{len(ids)} tool/support entries: hashes, Python syntax and approved paths passed.')

if __name__ == "__main__":
    main()
