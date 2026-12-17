"""Original fixtures for image, voice, review and geometry workflows."""

import hashlib
import json
import math
from pathlib import Path
import struct
from tempfile import TemporaryDirectory
import unittest
import wave

from PIL import Image

from . import measure, review, speech, subtitles, pace, review_queue
from .photosculpture import Trace
from .collision_geometry import clean_faces
from .character_mesh import chunk_bytes
from .convert_classic_rig import chunks


class Production(unittest.TestCase):
    def test_landmark_measurement(self):
        with TemporaryDirectory() as folder:
            a, b, points = (Path(folder) / name for name in ("a.png", "b.png", "p.json"))
            Image.new("RGB", (10, 4), (8, 24, 55)).save(a)
            Image.new("RGB", (10, 4), (9, 20, 55)).save(b)
            rows = [[str(i), [i, 0], [i, 3]] for i in range(10)]
            points.write_text(json.dumps(rows))
            first = measure.stills(a, b, points, True)["samples"][0]
            self.assertEqual(first["distance_px"], 3)
            self.assertEqual(first["delta_rgb"], [1, -4, 0])
            Image.new("RGBA", (11, 5)).save(b)
            self.assertNotIn("distance_px", measure.stills(a, b, points)["samples"][0])
            with self.assertRaises(ValueError):
                measure.stills(a, b, points, True)
            for bad in (rows[:9], rows + [["extra", [2, 0], [3, 4]]], [["invalid", [-1, 0], [1, 1]]]):
                points.write_text(json.dumps(bad))
                with self.assertRaises(ValueError):
                    measure.stills(a, a, points, len(bad) > 1)

    def test_pcm_channels(self):
        with TemporaryDirectory() as folder:
            wav = Path(folder) / "stereo.wav"
            with wave.open(str(wav), "wb") as stream:
                stream.setparams((2, 2, 8000, 0, "NONE", ""))
                stream.writeframes(struct.pack("<4h", -32768, 0, 32767, 0))
            result = measure.audio(wav)
            self.assertEqual(result["seconds"], 2 / 8000)
            self.assertEqual(result["channels"][0]["rail_samples"], 2)
            self.assertEqual(result["channels"][1]["rms"], 0)
            wav.write_bytes(wav.read_bytes()[:-4])
            with self.assertRaises(ValueError):
                measure.audio(wav)

    def test_depth_and_camera(self):
        view = Trace(math.pi/4, math.pi/15, 1400, 230, 250)
        p, q = (view.point(112, 145, depth) for depth in (-.03, .03))
        self.assertGreater(math.dist(p, q), .06)
        for point in (p, q):
            self.assertLess(math.dist(view.project(point), (112, 145)), 1e-8)
        with self.assertRaises(ValueError):
            Trace(0, 0, 1, 0, 0)

    def test_cut_and_normalization(self):
        text = "Doors open. Step back."
        takes = speech.utterances({"lines": ["Doors open.", "Step back."]})
        self.assertEqual(takes[0]["text"], text)
        words = [dict(word=w, start=i, end=i+.9) for i, w in enumerate(text.split())]
        cues = subtitles.cues(text, words)
        self.assertEqual(len(cues), 2)
        self.assertLessEqual(cues[0]["end"], cues[1]["begin"])
        with self.assertRaises(ValueError):
            subtitles.cues(text, words[1:])
        with TemporaryDirectory() as folder:
            root = Path(folder)
            scene = root / "take1"
            scene.mkdir()
            (scene/"clip.wav").write_bytes(b"fixture")
            manifest = scene / "manifest.json"
            manifest.write_text(json.dumps([dict(text=text, file="clip.wav")]))
            row = dict(scene="take1", file="clip.wav", expected=text, words=words,
                       audio_sha256=hashlib.sha256(b"fixture").hexdigest())
            (root/"words.json").write_text(json.dumps({"lines":[row]}))
            self.assertEqual(subtitles.align(root/"words.json", root), 2)
            (scene/"clip.wav").write_bytes(b"other")
            with self.assertRaises(ValueError):
                subtitles.align(root/"words.json", root)
            with self.assertRaises(ValueError):
                pace.pace(root, root, None)

    def test_collision_and_mesh(self):
        record = bytes(76) + struct.pack("<I9f",3,0,0,0,1,0,0,0,1,0)
        face = struct.pack("<4I",0,1,2,33)
        def pack(faces):
            payload = record + struct.pack("<I", len(faces)) + b"".join(faces)
            return b"COLL" + struct.pack("<I", len(payload)) + payload
        self.assertEqual(clean_faces(pack([face,bytes(16)])), (pack([face]), {"":[1]}))
        with self.assertRaises(ValueError):
            clean_faces(pack([face])[:-2])
        blob = struct.pack("<III", 1, 3, 0) + b"abc"
        self.assertEqual(chunk_bytes(blob, next(chunks(blob))), blob)

    def test_review_and_queue(self):
        plan = list(review.report({"control":"compare","trial":"play"}, ["photosculpture"]))
        self.assertEqual(sum("Pending" in line for line in plan), 10)
        with self.assertRaises(ValueError):
            review.select(["wrong"])
        html = '<script>const D={"jobs":[["A01 Quay","Next","art","check"]]};</script>'
        self.assertIn("A01", review_queue.index_jobs(html)[0])
        with self.assertRaises(ValueError):
            review_queue.index_jobs(html + html)
