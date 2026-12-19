"""A backup archive must never override the live world's assets."""
import json
import runpy
from pathlib import Path
import struct
import subprocess
import sys
import tempfile
import unittest

class IndexTest(unittest.TestCase):
    def test_named_backups_are_excluded(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            def archive(path):
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(b'VER2' + struct.pack('<I', 1) +
                    struct.pack('<IHH24s', 1, 1, 1, b'road.dff'))
            live = root / 'models' / 'world.img'
            archive(live)
            archive(root / 'valkyrie-hd-backup-20260905' / 'world.img')
            loose = root / 'modloader' / 'skin-backups'
            loose.mkdir(parents=True)
            (loose / 'road.dff').write_bytes(b'old')
            output = root / 'index.json'
            subprocess.run([sys.executable, str(Path(__file__).with_name('world3d-index.py')),
                            str(root), str(output)], check=True, capture_output=True)
            record = json.loads(output.read_text())['models']['road']
            self.assertEqual(Path(record['src']), live)

class BoundsTest(unittest.TestCase):
    def test_packed_geometry_versions(self):
        shape = runpy.run_path(str(Path(__file__).with_name('world3d-bounds.py')))['model_shape']
        for version, legacy in ((0x302, True), (0x0800ffff, True),
                                (0x0c02ffff, True), (0x1003ffff, False),
                                (0x1803ffff, False)):
            with self.subTest(version=hex(version)):
                def chunk(kind, body):
                    return struct.pack('<III', kind, len(body), version) + body

                data = struct.pack('<HBBIII', 12, 1, 0, 1, 3, 1)
                if legacy:
                    data += struct.pack('<3f', 1, 0, 1)
                data += bytes(3 * (4 + 8))  # prelight and UV
                data += struct.pack('<4H', 1, 0, 0, 2)
                data += struct.pack('<4fII', 4, 3, 0, 10, 1, 0)
                data += struct.pack('<9f', 1, 0, -2, 7, 0, 2, 1, 6, 0)
                reach, centre, half = shape(chunk(15, chunk(1, data)))
                self.assertEqual(reach, 15)
                self.assertEqual(list(centre), [4, 3, 0])
                self.assertEqual(list(half), [3, 3, 2])


if __name__ == '__main__':
    unittest.main()
