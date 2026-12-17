"""Rebase the supplied SA model onto native III animation axes and origin.

Reads a local stock rigid player as the bone-axis donor. No donor geometry
is copied. Keep source topology/UVs and articulate its own arm lengths once.
"""
import struct
import numpy as np

CORE=(0,51,52,53,41,42,43,2,3,5,22,23,24,32,33,34)
BONES={tag:i for i,tag in enumerate(CORE)}
NAMES=('Swaist','Supperlegr','Slowerlegr','Sfootr','Supperlegl','Slowerlegl',
       'Sfootl','Smid','Storso','Shead','Supperarmr','Slowerarmr','SRhand',
       'Supperarml','Slowerarml','SLhand')
ARMS={22,23,24,32,33,34}

def chunks(data,start=0,end=None):
    end=len(data) if end is None else end
    while start<end:
        if end-start<12:raise ValueError('Truncated model chunk')
        kind,size,_=struct.unpack_from('<III',data,start);a=start+12;b=a+size
        if b>end:raise ValueError('Model chunk exceeds its parent')
        yield kind,a,b
        start=b

def children(data,chunk):return list(chunks(data,chunk[1],chunk[2]))
def one(rows,kind):
    matches=[r for r in rows if r[0]==kind]
    if len(matches)!=1:raise ValueError('Unexpected model chunk count')
    return matches[0]
def matrix(values):
    result=np.eye(4);result[:3,:3]=np.array(values[:9]).reshape(3,3);result[3,:3]=values[9:12]
    return result

def frames(data):
    clump=one(list(chunks(data)),0x10);frame_list=one(children(data,clump),14)
    rows=children(data,frame_list);a=one(rows,1)[1];count=struct.unpack_from('<I',data,a)[0]
    extensions=[r for r in rows if r[0]==3]
    if len(extensions)!=count:raise ValueError('Frame extensions differ')
    result=[];hier=None
    for i in range(count):
        at=a+4+i*56;v=struct.unpack_from('<12fii',data,at)
        if v[12]>=i:raise ValueError('Invalid frame parent order')
        row=dict(at=at,parent=v[12],matrix=matrix(v),tag=None,hanim=None,name='')
        for kind,x,y in children(data,extensions[i]):
            if kind==0x11e:
                version,tag,n=struct.unpack_from('<III',data,x)
                if version!=256:raise ValueError('Unexpected HAnim version')
                row.update(tag=tag,hanim=x)
                if n:
                    if hier is not None:raise ValueError('Multiple hierarchies')
                    hier=(x,[struct.unpack_from('<III',data,x+20+j*12) for j in range(n)])
            if kind==0x253f2fe:row.update(name=data[x:y].split(b'\0')[0].decode('ascii'),name_at=x,name_len=y-x)
        result.append(row)
    return result,hier

def donor_axes(data):
    rows,_=frames(data);world=[];by_name={}
    for row in rows:
        m=row['matrix'].copy()
        if row['name'].lower()=='swaist':m[3,:3]=0
        world.append(m if row['parent']<0 else m@world[row['parent']])
        by_name[row['name'].lower()]=world[-1]
    if not set(n.lower() for n in NAMES)<=set(by_name):raise ValueError('Expected the stock rigid III player rig')
    result=[]
    for name in NAMES:
        left,_,right=np.linalg.svd(by_name[name.lower()][:3,:3]);fix=np.eye(3);fix[2,2]=np.linalg.det(left@right)
        result.append(left@fix@right)
    return result

def surface(data, vice_city=False):
    clump=one(list(chunks(data)),16)
    geo_list=one(children(data,clump),26);g=one(children(data,geo_list),15)
    rows=children(data,g);_,a,b=one(rows,1)
    flags,nt,nv,nm=struct.unpack_from('<IIII',data,a)
    if nm!=1 or flags&0x01000000:raise ValueError('Expected one non-native morph target')
    uvcount=(flags>>16)&255 or (2 if flags&128 else 1 if flags&4 else 0)
    header=28 if vice_city else 16
    sphere=a+header+(nv*4 if flags&8 else 0)+nv*8*uvcount+nt*8
    hasv,hasn=struct.unpack_from('<II',data,sphere+16)
    if not hasv or not hasn or sphere+24+nv*24!=b:raise ValueError('Expected vertices and normals')
    vertex=sphere+24;normal=vertex+nv*12
    _,skin,skin_end=one(children(data,one(rows,3)),0x116)
    nb,nu,nw,_=data[skin:skin+4]
    if vice_city:
        if (nb,nu,nw)!=(24,0,0):raise ValueError('Expected the classic Vice City player skin')
    elif nb!=32 or not nu or nw>4:raise ValueError('Expected complete SA skin')
    indices=skin+4+nu;weights=indices+nv*4;bind=weights+nv*16
    stride=68 if vice_city else 64
    start=bind+4 if vice_city else bind
    if bind+nb*stride>skin_end:raise ValueError('Truncated skin matrices')
    if vice_city and any(struct.unpack_from('<I',data,bind+i*stride)[0]!=0xDEADDEAD for i in range(nb)):
        raise ValueError('Unexpected Vice City skin matrix marker')
    binds=np.ndarray((nb,4,4),dtype='<f4',buffer=data,offset=start,strides=(stride,16,4)).copy()
    if vice_city:
        # These values are RenderWare flags and padding in pre-3.5 skins.
        binds[:,:3,3]=0;binds[:,3,3]=1
    return dict(flags=flags,vertices=np.frombuffer(data,'<f4',nv*3,vertex).reshape(-1,3).copy(),
                normals=np.frombuffer(data,'<f4',nv*3,normal).reshape(-1,3).copy(),
                indices=np.frombuffer(data,'u1',nv*4,indices).reshape(-1,4).copy(),
                weights=np.frombuffer(data,'<f4',nv*4,weights).reshape(-1,4).copy(),
                binds=binds, bone_count=nb, bind_stride=stride,
                vertex_at=vertex,normal_at=normal,indices_at=indices,weights_at=weights,bind_at=start,sphere_at=sphere)

def rename_vice_root(data):
    clump=one(list(chunks(data)),0x10)
    frame_list=one(children(data,clump),14)
    root_extension=next(row for row in children(data,frame_list) if row[0]==3)
    name=one(children(data,root_extension),0x253f2fe)
    if data[name[1]:name[2]].rstrip(b'\0')!=b'Root':raise ValueError('Expected the Vice City player root')
    value=b'2d-ped\0\0'
    delta=len(value)-(name[2]-name[1])
    out=bytearray(data)
    for _,start,end in (clump,frame_list,root_extension,name):
        struct.pack_into('<I',out,start-8,end-start+delta)
    out[name[1]:name[2]]=value
    return bytes(out)


def convert(data,donor,normalize_weights=False,sanitize_matrices=False,vice_city=False):
    if vice_city:data=rename_vice_root(data)
    output=bytearray(data);rows,h=frames(data);s=surface(data,vice_city)
    if vice_city and rows[0]['tag']==0xFFFFFFFF:rows[0]['tag']=None
    count=s['bone_count']
    if normalize_weights:
        # Some donors have non-unit influence rows. Native
        # skinning uses these sums directly, shrinking joints toward the origin.
        weights=s['weights'];totals=weights.sum(axis=1)
        if not np.isfinite(weights).all() or (weights<0).any() or (totals<=0).any() or s['indices'].max()>=count:
            raise ValueError('Invalid source skin influences')
        s['weights']=weights/totals[:,None]
    if not h or len(h[1])!=count:raise ValueError('Expected one complete skinned hierarchy')
    by_id={r['tag']:i for i,r in enumerate(rows) if r['tag'] is not None}
    if len(by_id)!=count or not set(CORE)<=set(by_id):raise ValueError('Incomplete skinned anatomy')
    if [index for _,index,_ in h[1]]!=list(range(count)):raise ValueError('Unexpected skin matrix order')
    original={tag:np.linalg.inv(s['binds'][index]) for tag,index,_ in h[1]}
    bases=donor_axes(donor)
    axis=np.linalg.inv(original[0][:3,:3])@np.array([[0.,1.,0.],[0.,0.,1.],[1.,0.,0.]])@bases[0]
    origin=original[0][3,:3]
    source={};world={};arm_ancestor={}
    for tag,old in original.items():
        m=old.copy();m[:3,:3]=old[:3,:3]@axis;m[3,:3]=(old[3,:3]-origin)@axis;source[tag]=m
    for i,row in enumerate(rows):
        tag=row['tag']
        if tag is None:continue
        ancestor=i
        while rows[ancestor]['tag'] not in CORE:ancestor=rows[ancestor]['parent']
        m=np.eye(4);m[:3,:3]=bases[BONES[rows[ancestor]['tag']]];m[3,:3]=source[tag][3,:3];world[tag]=m
        ancestor=i
        while ancestor>0 and rows[ancestor]['tag'] not in ARMS:ancestor=rows[ancestor]['parent']
        if rows[ancestor]['tag'] in ARMS:arm_ancestor[tag]=rows[ancestor]['tag']
    transfers={}
    for tag in (32,33,34,22,23,24):
        parent=rows[rows[by_id[tag]]['parent']]['tag']
        if parent in ARMS:
            delta=source[tag][3,:3]-source[parent][3,:3]
            world[tag][3,:3]=world[parent][3,:3]+delta@np.linalg.inv(source[parent][:3,:3])@world[parent][:3,:3]
        transfers[tag]=np.linalg.inv(source[tag])@world[tag]
    for tag,arm in arm_ancestor.items():
        if tag not in ARMS:world[tag]=source[tag]@transfers[arm]
    for row in rows:
        tag=row['tag'];m=np.eye(4)
        if tag is not None:
            parent=rows[row['parent']]['tag'];m=world[tag] if parent is None else world[tag]@np.linalg.inv(world[parent])
            struct.pack_into('<I',output,row['hanim']+4,BONES.get(tag,1000+tag))
        struct.pack_into('<12f',output,row['at'],*m[:3,:3].flatten(),*m[3,:3])
    # Retain original hierarchy traversal, flags and skin palette indices.
    for j,(tag,index,_) in enumerate(h[1]):
        struct.pack_into('<I',output,h[0]+20+j*12,BONES.get(tag,1000+tag))
        inverse=np.linalg.inv(source[tag] if tag in arm_ancestor else world[tag])
        # Native RwMatrix treats column four as integer flags/padding. Tiny
        # floating inverse residuals there can spuriously mark a toe matrix as
        # identity and make native skinning skip its inverse bind transform.
        if sanitize_matrices:inverse[:3,3]=0;inverse[3,3]=1
        at=s['bind_at']+index*s['bind_stride']
        output[at:at+64]=inverse.astype('<f4').tobytes()
    s['vertices']=(s['vertices']-origin)@axis;s['normals']=s['normals']@axis
    for array,at in (('vertices','vertex_at'),('normals','normal_at'),('weights','weights_at')):
        raw=s[array].astype('<f4').tobytes();output[s[at]:s[at]+len(raw)]=raw
    raw=s['indices'].tobytes();output[s['indices_at']:s['indices_at']+len(raw)]=raw
    # Conservative rest/neutral sphere prevents culling the articulated limbs.
    points=np.c_[s['vertices'],np.ones(len(s['vertices']))];posed=np.zeros_like(s['vertices'])
    palette=[np.linalg.inv(source[tag] if tag in arm_ancestor else world[tag])@world[tag] for tag,_,_ in h[1]]
    for j,(indices,weights) in enumerate(zip(s['indices'],s['weights'])):
        for b,w in zip(indices,weights):
            if w:posed[j]+=(points[j]@palette[b])[:3]*w
    allpoints=np.r_[s['vertices'],posed];center=(allpoints.min(0)+allpoints.max(0))/2
    struct.pack_into('<4f',output,s['sphere_at'],*center,float(np.linalg.norm(allpoints-center,axis=1).max()))
    root=rows[0]
    if root.get('name_len',0)<7:raise ValueError('Missing preview identity')
    output[root['name_at']:root['name_at']+root['name_len']]=b'2d-ped'.ljust(root['name_len'],b'\0')
    if not np.isfinite(posed).all():raise ValueError('Invalid converted surface')
    return bytes(output)

def convert_dictionary(data):
    # SA packs texture count and device ID into two uint16s; III reads an int32.
    # librw reads the native D3D9 raster itself, so retain every native texel byte.
    if len(data)<28:raise ValueError('Truncated texture dictionary')
    kind,size,_=struct.unpack_from('<III',data)
    structure,length,_=struct.unpack_from('<III',data,12)
    count,device=struct.unpack_from('<HH',data,24)
    if kind!=0x16 or size!=len(data)-12 or structure!=1 or length!=4 or count!=1 or device!=2:
        raise ValueError('Expected one SA D3D9 texture')
    output=bytearray(data);struct.pack_into('<I',output,24,count)
    return bytes(output)
