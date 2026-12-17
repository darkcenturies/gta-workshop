"""Authored seat-profile refit of locally converted motion; no game inputs bundled."""
import math
import struct
import numpy as np
from . import animation_retarget as anim

# Additional offsets from the previous import, in seated-model metres.
# Normal seats have headroom for a straighter lumbar section. Low seats retain
# the imported upper-body recline and tilt the pelvis without stretching bones.
PROFILES = {
    'driver-normal': (10/128, 3/128, -5., -10.),
    'driver-low': (14/128, -3/128, 24., 0.),
    'passenger-normal': (10/128, 3/128, -5., -8.),
    'passenger-low': (14/128, -3/128, 24., 0.),
}

def profile(name):
    name = name.lower()
    if name == 'car_sitp': return 'passenger-normal'
    if name == 'car_sitplo': return 'passenger-low'
    if name in ('car_sit', 'drive_l', 'drive_r'): return 'driver-normal'
    # Shared drive-by/reverse clips use the profile that fits the lower roof.
    return 'driver-low'

def pitch(degrees):
    a=math.radians(degrees);c,s=math.cos(a),math.sin(a)
    return np.array([[1,0,0],[0,c,-s],[0,s,c]])

def worlds(rig, local):
    return_value=[]
    for bone, m in zip(rig, local):
        return_value.append((return_value[bone['parent']] if bone['parent']>=0 else np.eye(4)) @ m)
    return return_value

def align(a,b):
    a=a/np.linalg.norm(a);b=b/np.linalg.norm(b);v=np.cross(a,b);c=float(a@b)
    if c < -.999999:
        axis=np.cross(a, [1,0,0] if abs(a[0])<.8 else [0,1,0]);axis/=np.linalg.norm(axis)
        return 2*np.outer(axis,axis)-np.eye(3)
    k=np.array([[0,-v[2],v[1]],[v[2],0,-v[0]],[-v[1],v[0],0]])
    return np.eye(3)+k+k@k/(1+c)

def hold_hand(rig, local, old, side, indices):
    u,e,h=[indices[n] for n in ('Supperarm'+side,'Slowerarm'+side,'S'+side.upper()+'hand')]
    w=worlds(rig,local);shoulder=w[u][:3,3];target=old[h][:3,3]
    l1=np.linalg.norm(w[e][:3,3]-shoulder);l2=np.linalg.norm(w[h][:3,3]-w[e][:3,3])
    delta=target-shoulder;distance=np.linalg.norm(delta)
    if min(l1,l2,distance)<1e-8:raise ValueError('Degenerate arm chain')
    direction=delta/distance;distance=np.clip(distance,abs(l1-l2)+1e-6,l1+l2-1e-6)
    target=shoulder+direction*distance
    bend=old[e][:3,3]-old[u][:3,3];bend-=direction*(bend@direction)
    if np.linalg.norm(bend)<1e-6:
        bend=np.cross(direction,[0,0,1] if abs(direction[2])<.9 else [1,0,0])
    bend/=np.linalg.norm(bend)
    reach=(distance*distance+l1*l1-l2*l2)/(2*distance)
    elbow=shoulder+direction*reach+bend*math.sqrt(max(0,l1*l1-reach*reach))
    rotation=align(w[e][:3,3]-shoulder,elbow-shoulder) @ w[u][:3,:3]
    local[u][:3,:3]=w[rig[u]['parent']][:3,:3].T @ rotation
    w=worlds(rig,local)
    rotation=align(w[h][:3,3]-w[e][:3,3],target-w[e][:3,3]) @ w[e][:3,:3]
    local[e][:3,:3]=w[u][:3,:3].T @ rotation
    w=worlds(rig,local)
    local[h][:3,:3]=w[e][:3,:3].T @ old[h][:3,:3]

def refit(dgan, rig, name):
    blob=anim.chunk(b'ANPK',anim.chunk(b'INFO',struct.pack('<I',1))+anim.chunk(b'NAME',b'pose\0')+dgan)
    tracks=anim.read_anpk(blob)[1][0][3]
    indices={b['name']:i for i,b in enumerate(rig)}
    dy,dz,hip,spine=PROFILES[profile(name)]
    hip_rotation,spine_rotation=pitch(hip),pitch(spine)
    transformed={b:[] for b in tracks}
    values={b:[(f[-1],np.array(f[:4]),np.array(f[4:7]) if len(f)==8 else None) for f in frames] for b,frames in tracks.items() if frames}
    for time in sorted({f[-1] for frames in tracks.values() for f in frames}):
        local=[]
        for bone in rig:
            m=bone['local'].copy()
            if bone['name'] in values:
                q,t=anim.sample(values[bone['name']],time);m[:3,:3]=anim.qmatrix(q).T
                if t is not None:m[:3,3]=t
            local.append(m)
        old=worlds(rig,local);desired={}
        for i,bone in enumerate(rig):
            n=bone['name']
            if n=='Swaist':desired[i]=hip_rotation @ old[i][:3,:3]
            elif n in anim.MAPPING:
                desired[i]=(np.eye(3) if n.startswith(('Supperleg','Slowerleg','Sfoot')) else spine_rotation) @ old[i][:3,:3]
        for i,bone in enumerate(rig):
            if i not in desired:continue
            parent=bone['parent'];parent_rotation=desired.get(parent,old[parent][:3,:3] if parent>=0 else np.eye(3))
            local[i][:3,:3]=parent_rotation.T @ desired[i]
        local[indices['Swaist']][:3,3]+=np.array([0,dy,dz])
        if name.lower() not in ('car_sitp','car_sitplo'):
            for side in ('r','l'):hold_hand(rig,local,old,side,indices)
        for bone,frames in tracks.items():
            for frame in frames:
                if abs(frame[-1]-time)>1e-7:continue
                m=local[indices[bone]];q=anim.matrixq(m[:3,:3]);q[:3]*=-1
                previous=transformed[bone]
                if previous and np.dot(previous[-1][:4],q)<0:q=-q
                transformed[bone].append((*q,*(m[:3,3] if len(frame)==8 else ()),time))
    parts=list(anim.anpk_chunks(next(anim.anpk_chunks(dgan))[1]));body=parts[0][2]
    for tag,sequence,raw in parts[1:]:
        header,frames=list(anim.anpk_chunks(sequence));bone=anim.cstr(header[1])
        fmt='<8f' if frames[0]==b'KRT0' else '<5f'
        if len(transformed[bone])!=len(tracks[bone]):raise ValueError('Refit changed key count')
        body+=anim.chunk(tag,header[2]+anim.chunk(frames[0],b''.join(struct.pack(fmt,*f) for f in transformed[bone])))
    return anim.chunk(b'DGAN',body)
