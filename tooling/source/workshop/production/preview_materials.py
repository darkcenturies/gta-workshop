"""Preserve native BinMesh material groups in a rigid DFF authoring preview."""
from collections import Counter


def use_native_material_groups(geometry):
    """Use the native renderer's face groups without changing topology or UVs.

    Some imported DFFs have all-zero material indices in the geometry struct,
    while their BinMesh extension correctly divides the same faces by material.
    DragonFF exposes the decoded BinMesh faces through ``mat_split``.
    """
    split = geometry.extensions.get('mat_split')
    if not split:
        return False
    topology = lambda faces: Counter(tuple(sorted((t.a, t.b, t.c))) for t in faces)
    if topology(split) != topology(geometry.triangles):
        raise ValueError('Native material groups do not match the geometry topology')
    if any(t.material < 0 or t.material >= len(geometry.materials) for t in split):
        raise ValueError('Native material group references an absent material')
    geometry.triangles = list(split)
    return True
