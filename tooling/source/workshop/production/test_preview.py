import unittest
from collections import namedtuple
from types import SimpleNamespace
from .preview_materials import use_native_material_groups

Triangle = namedtuple('Triangle', 'a b c material')


class PreviewMaterialsTest(unittest.TestCase):
    def geometry(self, split):
        return SimpleNamespace(triangles=[Triangle(0, 1, 2, 0), Triangle(3, 4, 5, 0)],
                               extensions={'mat_split': split}, materials=['face', 'eye'],
                               uv_layers=[object()], vertices=[object()])

    def test_separate_eye_material_survives_import(self):
        split = [Triangle(0, 1, 2, 0), Triangle(3, 4, 5, 1)]
        geometry = self.geometry(split)
        vertices, uv = geometry.vertices, geometry.uv_layers
        self.assertTrue(use_native_material_groups(geometry))
        self.assertEqual([t.material for t in geometry.triangles], [0, 1])
        self.assertIs(geometry.vertices, vertices)
        self.assertIs(geometry.uv_layers, uv)

    def test_rejects_different_topology(self):
        with self.assertRaisesRegex(ValueError, 'topology'):
            use_native_material_groups(self.geometry([Triangle(0, 1, 2, 0)]))

    def test_rejects_missing_material(self):
        with self.assertRaisesRegex(ValueError, 'absent material'):
            use_native_material_groups(self.geometry([Triangle(0, 1, 2, 0), Triangle(3, 4, 5, 2)]))


if __name__ == '__main__':
    unittest.main()
