"""Coupled refit regressions with an independently authored two-arm skeleton."""
import struct
import unittest
import numpy as np
from . import animation_retarget as anim
from .vehicle_pose_fit import refit,worlds,pitch,profile

def fixture():
    definitions=[('Swaist',-1,(0,0,0)),('Smid',0,(0,0,.1)),('Storso',1,(0,0,.2)),('Shead',2,(0,0,.25))]
    for side,x in [('r',-.17),('l',.17)]:
        u=len(definitions);definitions += [('Supperarm'+side,2,(x,0,.2)),('Slowerarm'+side,u,(0,.2,-.1)),('S'+side.upper()+'hand',u+1,(0,.2,0))]
    for side,x in [('r',-.08),('l',.08)]:
        u=len(definitions);definitions += [('Supperleg'+side,0,(x,0,-.1)),('Slowerleg'+side,u,(0,.3,0)),('Sfoot'+side,u+1,(0,0,-.3))]
    rig=[];body=anim.chunk(b'INFO',struct.pack('<II',len(definitions),0))
    for name,parent,pos in definitions:
        m=np.eye(4);m[:3,3]=pos
        rig.append(dict(name=name,parent=parent,local=m))
        q=anim.matrixq(pitch(25) if name=='Smid' else np.eye(3));q[:3]*=-1
        translated=name=='Swaist';values=[(*q,*((0,0,.8) if translated else ()),t) for t in (0.,1.)]
        header=name.encode().ljust(28,b'\0')+struct.pack('<III',2,0,0)
        body+=anim.chunk(b'CPAN',anim.chunk(b'ANIM',header)+anim.chunk(b'KRT0' if translated else b'KR00',b''.join(struct.pack('<8f' if translated else '<5f',*v) for v in values)))
    return rig,anim.chunk(b'DGAN',body)

def tracks(dgan):
    return anim.read_anpk(anim.chunk(b'ANPK',anim.chunk(b'INFO',struct.pack('<I',1))+anim.chunk(b'NAME',b'test\0')+dgan))[1][0][3]

def posed(rig,values):
    local=[]
    for b in rig:
        m=b['local'].copy();f=values[b['name']][0];m[:3,:3]=anim.qmatrix(np.array(f[:4])).T
        if len(f)==8:m[:3,3]=f[4:7]
        local.append(m)
    return worlds(rig,local)

class SeatRefitTests(unittest.TestCase):
    def test_driver_hands_keep_paths_without_stretching_bones(self):
        rig,dgan=fixture();before=posed(rig,tracks(dgan))
        for clip in ('CAR_sit','CAR_Lsit','DRIVE_L','Drive_LO_l','Driveby_L','CAR_LB'):
            after=posed(rig,tracks(refit(dgan,rig,clip)))
            for i,b in enumerate(rig):
                self.assertAlmostEqual(np.linalg.det(after[i][:3,:3]),1.,places=6)
                if b['parent']>=0:
                    p=b['parent'];self.assertAlmostEqual(np.linalg.norm(after[i][:3,3]-after[p][:3,3]),np.linalg.norm(before[i][:3,3]-before[p][:3,3]),places=6)
                if b['name'] in ('SRhand','SLhand'):
                    np.testing.assert_allclose(after[i],before[i],atol=1e-6)

    def test_profiles_differ_without_changing_key_times_or_track_types(self):
        rig,dgan=fixture();before=tracks(dgan)
        normal=tracks(refit(dgan,rig,'CAR_sit'));low=tracks(refit(dgan,rig,'CAR_Lsit'))
        self.assertNotEqual(normal['Smid'],low['Smid'])
        self.assertNotEqual(normal['Swaist'],low['Swaist'])
        for result in (normal,low):
            self.assertEqual(set(result),set(before))
            for name,values in result.items():
                self.assertEqual([len(f) for f in values],[len(f) for f in before[name]])
                self.assertEqual([f[-1] for f in values],[f[-1] for f in before[name]])
        self.assertEqual(profile('Driveby_L'),'driver-low')
        self.assertEqual(profile('CAR_sitp'),'passenger-normal')
        self.assertEqual(profile('CAR_sitpLO'),'passenger-low')

if __name__=='__main__':unittest.main()
