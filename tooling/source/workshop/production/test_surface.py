import struct,unittest
from .surface_properties import native_surface_properties

def chunk(kind,data,version=0x0c02ffff):return struct.pack('<III',kind,len(data),version)+data

class SurfaceTests(unittest.TestCase):
    def test_preserves_plugins_and_geometry_data(self):
        material=chunk(7,chunk(1,b'\x00'*16+struct.pack('<fff',1,.5,.88))+chunk(3,b'untouched-material-extension'))
        geometry=chunk(15,chunk(1,b'\x00'*16+struct.pack('<fff',0,0,0)+b'original-mesh-and-UV-data')+chunk(8,chunk(1,b'\x00'*4)+material)+chunk(3,b'untouched-geometry-extension'))
        source=chunk(16,chunk(26,geometry));out=native_surface_properties(source)
        expected=source.replace(struct.pack('<fff',0,0,0)+b'original',struct.pack('<fff',1,1,1)+b'original').replace(struct.pack('<fff',1,.5,.88),struct.pack('<fff',1,.05,1))
        self.assertEqual(out,expected)
        self.assertEqual(native_surface_properties(out),out)

    def test_rejects_other_versions_and_truncation(self):
        with self.assertRaises(ValueError):native_surface_properties(chunk(15,chunk(1,b'\x00'*28,0x1803ffff)))
        with self.assertRaises(ValueError):native_surface_properties(b'bad')
        with self.assertRaises(ValueError):native_surface_properties(chunk(15,chunk(1,b'\x00'*28))[:-1])

if __name__=='__main__':unittest.main()
