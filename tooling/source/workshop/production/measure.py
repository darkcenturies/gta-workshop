"""Measure original stills or PCM16 audio locally. Never edit inputs."""

import argparse
from hashlib import sha256
import json
from math import dist, sqrt
from pathlib import Path
import wave

import numpy as np
from PIL import Image


def identity(path):
    with path.open("rb") as f:
        digest = sha256()
        for block in iter(lambda: f.read(1024 * 1024), b""):
            digest.update(block)
    return {"name": path.name, "sha256": digest.hexdigest()}


def stills(reference, candidate, markers, palette=False):
    """Correspondences use integer pixel centers in each original image."""
    rows = json.loads(markers.read_text(encoding="utf-8-sig"))
    if not isinstance(rows, list) or not rows or (palette and len(rows) < 10):
        raise ValueError("Provide landmarks, at least ten for a palette comparison")
    with Image.open(reference) as a, Image.open(candidate) as b:
        images = [im.convert("RGBA") for im in (a, b)]
    result = {"inputs": [identity(p) for p in (reference, candidate, markers)],
              "sizes": [im.size for im in images], "samples": []}
    seen = [set(), set()]
    labels = set()
    for label, p, q in rows:
        if not isinstance(label, str) or not label.strip() or label in labels:
            raise ValueError("Each landmark needs a unique label")
        labels.add(label)
        colors = []
        for image, xy, used in zip(images, (p, q), seen):
            if (not isinstance(xy, list) or len(xy) != 2 or
                    any(type(v) is not int or v < 0 or v >= bound for v, bound in zip(xy, image.size))):
                raise ValueError(f"Outside image or invalid coordinates for {label}")
            if tuple(xy) in used:
                raise ValueError(f"Repeated point for {label}")
            used.add(tuple(xy))
            colors.append(image.getpixel(tuple(xy)))
        if palette and any(color[3] != 255 for color in colors):
            raise ValueError(f"Use opaque palette points for {label}")
        row = {"label": label, "xy": [p, q], "rgba": colors,
               "delta_rgb": [y - x for x, y in zip(colors[0][:3], colors[1][:3])]}
        if images[0].size == images[1].size:
            row["distance_px"] = round(dist(p, q), 3)
        result["samples"].append(row)
    result["limit"] = "Raw channel values. Pixel distances require matching camera and crop."
    return result


def audio(path):
    with wave.open(str(path), "rb") as stream:
        if stream.getsampwidth() != 2 or stream.getcomptype() != "NONE":
            raise ValueError("Use a decoded little-endian 16-bit PCM WAV")
        n, channels, hz = stream.getnframes(), stream.getnchannels(), stream.getframerate()
        if not n or not hz:
            raise ValueError("Empty audio or invalid sample rate")
        peak = np.zeros(channels)
        rails = np.zeros(channels, dtype=np.int64)
        power = np.zeros(channels)
        total = 0
        while raw := stream.readframes(65536):
            x = np.frombuffer(raw, dtype="<i2").reshape(-1, channels).astype(float)
            peak = np.maximum(peak, abs(x).max(axis=0))
            rails += ((x == -32768) | (x == 32767)).sum(axis=0)
            power += (x * x).sum(axis=0)
            total += len(x)
        if total != n:
            raise ValueError("Truncated PCM data")
    return {"input": identity(path), "hz": hz, "frames": n, "seconds": n / hz,
            "channels": [{"peak": float(p / 32768), "rms": sqrt(s / n) / 32768,
                          "rail_samples": int(r)} for p, s, r in zip(peak, power, rails)],
            "limit": "Full-scale samples flag review. Listen to the take and the final mix."}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest="mode", required=True)
    still = commands.add_parser("stills")
    for arg in ("reference", "candidate", "markers"):
        still.add_argument(arg, type=Path)
    still.add_argument("--palette", action="store_true")
    commands.add_parser("audio").add_argument("wav", type=Path)
    args = parser.parse_args()
    result = (audio(args.wav) if args.mode == "audio" else
              stills(args.reference, args.candidate, args.markers, args.palette))
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
