"""Small non-native RenderWare mesh reader for deterministic character edits.

Offsets follow the pinned librw Geometry::streamRead layout, including III's
pre-3.4 surface properties. Unmodified chunks retain their original bytes.
"""
import struct
import numpy as np
from .convert_classic_rig import chunks, children, one, frames


def chunk_bytes(data, chunk):
    return bytes(data[chunk[1]-12:chunk[2]])


def replace(data, chunk, payload):
    return struct.pack('<III', chunk[0], len(payload), struct.unpack_from('<I', data, chunk[1]-4)[0])+payload


def geometries(data):
    clump = one(list(chunks(data)), 16)
    return [g for g in children(data, one(children(data, clump), 26)) if g[0] == 15]


def surface(data, geometry):
    a, b = one(children(data, geometry), 1)[1:]
    flags, nt, nv, nm = struct.unpack_from('<IIII', data, a)
    if nm != 1 or flags & 0x01000000:
        raise ValueError('Expected one non-native morph target')
    stamp = struct.unpack_from('<I', data, a-4)[0]
    version = (((stamp >> 14) & 0x3ff00)+0x30000 | ((stamp >> 16) & 0x3f)) if stamp & 0xffff0000 else stamp << 8
    nuv = (flags >> 16) & 255 or (2 if flags & 128 else 1 if flags & 4 else 0)
    uv = a+16+(12 if version < 0x34000 else 0)+(nv*4 if flags & 8 else 0)
    tri = uv+nv*8*nuv
    sphere = tri+nt*8
    hasv, hasn = struct.unpack_from('<II', data, sphere+16)
    vertex, normal = sphere+24, sphere+24+nv*12
    if not hasv or not hasn or normal+nv*12 != b or nuv != 1:
        raise ValueError('Expected textured vertices and normals')
    return dict(nv=nv, nt=nt, uv=uv, tri=tri, sphere=sphere, vertex=vertex, normal=normal,
                points=np.frombuffer(data, '<f4', nv*3, vertex).reshape(-1, 3).copy(),
                normals=np.frombuffer(data, '<f4', nv*3, normal).reshape(-1, 3).copy(),
                uvs=np.frombuffer(data, '<f4', nv*2, uv).reshape(-1, 2).copy(),
                triangles=np.frombuffer(data, '<u2', nt*4, tri).reshape(-1, 4).copy())


def replace_geometries(data, replacements):
    clump = one(list(chunks(data)), 16)
    gl = one(children(data, clump), 26)
    payload = bytearray(); index = 0
    for row in children(data, gl):
        payload += replacements.get(index, chunk_bytes(data, row)) if row[0] == 15 else chunk_bytes(data, row)
        if row[0] == 15: index += 1
    changed = replace(data, gl, payload)
    return (data[:clump[1]-12]+replace(data, clump, data[clump[1]:gl[1]-12]+changed+data[gl[2]:clump[2]])+
            data[clump[2]:])


def named_geometries(data):
    rows, _ = frames(data)
    clump = one(list(chunks(data)), 16)
    result = {}
    for atomic in [r for r in children(data, clump) if r[0] == 20]:
        a = one(children(data, atomic), 1)[1]
        frame, geometry = struct.unpack_from('<II', data, a)
        result[rows[frame]['name']] = geometry
    return result


def material_named(data, geometry, name):
    materials = [c for c in children(data, one(children(data, geometry), 8)) if c[0] == 7]
    for index, material in enumerate(materials):
        for texture in [c for c in children(data, material) if c[0] == 6]:
            strings = [c for c in children(data, texture) if c[0] == 2]
            if strings and data[strings[0][1]:strings[0][2]].split(b'\0')[0].decode('ascii').lower() == name.lower():
                return index
    raise ValueError('Missing character material: '+name)


def update_bounds(data, s, points):
    center = (points.min(0)+points.max(0))/2
    struct.pack_into('<4f', data, s['sphere'], *center, float(np.linalg.norm(points-center, axis=1).max()))


def binmesh(triangles, stamp):
    materials = sorted(set(int(m) for m in triangles[:, 2]))
    payload = struct.pack('<III', 0, len(materials), len(triangles)*3)
    for material in materials:
        indices = triangles[triangles[:, 2] == material][:, [1, 0, 3]].astype('<u4')
        payload += struct.pack('<II', indices.size, material)+indices.tobytes()
    return struct.pack('<III', 0x50e, len(payload), stamp)+payload
