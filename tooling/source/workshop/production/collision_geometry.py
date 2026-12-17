"""Remove collapsed and float-precision sliver COL1 faces using the native float32 vertex precision.

Keep surviving face bytes, winding, surface IDs, vertices and bounds unchanged.
This is export hygiene; the native loader independently protects legacy inputs.
"""
import struct
import numpy as np


def clean_faces(data):
    output=bytearray();removed={};offset=0
    while offset<len(data):
        if data[offset:offset+4]!=b'COLL':raise ValueError('Expected classic COLL')
        size=struct.unpack_from('<I',data,offset+4)[0]
        record=data[offset+8:offset+8+size]
        if len(record)!=size:raise ValueError('Truncated COLL record')
        name=record[:24].split(b'\0')[0].decode('ascii');pos=64
        for stride in (20,24,28):
            count=struct.unpack_from('<I',record,pos)[0];pos+=4+count*stride
        count=struct.unpack_from('<I',record,pos)[0];pos+=4
        vertices=np.frombuffer(record,dtype='<f4',count=count*3,offset=pos).reshape(-1,3);pos+=count*12
        count=struct.unpack_from('<I',record,pos)[0]
        faces=np.frombuffer(record,dtype='<u4',count=count*4,offset=pos+4).reshape(-1,4)
        a,b,c=(vertices[faces[:,i]] for i in range(3))
        normals=np.cross(b-a,c-a);area=np.sum(normals*normals,axis=1)
        longest=np.maximum.reduce([np.sum(edge*edge,axis=1) for edge in (b-a,c-a,c-b)])
        keep=np.isfinite(area)&(area>longest*longest*np.float32(1.e-12))
        if not keep.all():
            removed[name]=np.flatnonzero(~keep).tolist()
            record=record[:pos]+struct.pack('<I',int(keep.sum()))+faces[keep].tobytes()+record[pos+4+count*16:]
        output+=b'COLL'+struct.pack('<I',len(record))+record
        offset+=size+8
    return bytes(output),removed
