"""Patch only RW 3.3 geometry/material coefficients, preserving plugin bytes."""
import struct


def native_surface_properties(raw):
    result=bytearray(raw);changed=0
    def visit(start,end,parent=None):
        nonlocal changed
        offset=start
        while offset<end:
            if offset+12>end:raise ValueError('Truncated RW chunk header')
            kind,size,version=struct.unpack_from('<III',raw,offset);body=offset+12;stop=body+size
            if stop>end:raise ValueError('RW child extends beyond parent')
            if kind==1 and parent in (7,15):
                if size<28:raise ValueError('Expected RW 3.3 surface properties')
                # Exported 0x33002 is encoded as 0x0c02ffff. Later geometry
                # versions do not contain this field and must not be patched.
                if version!=0x0c02ffff:raise ValueError(('Unsupported RW version',hex(version)))
                struct.pack_into('<fff',result,body+16,1.,.05 if parent==7 else 1.,1.);changed+=1
            elif kind in (7,8,15,16,26):visit(body,stop,kind)
            offset=stop
    visit(0,len(raw))
    if not changed:raise ValueError('No geometry/material structures found')
    return bytes(result)
