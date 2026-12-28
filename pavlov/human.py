"""Stylised humans built from the CC0 MakeHuman base mesh, posed with numpy skinning + analytic IK."""
import json, gzip, os, numpy as np, bpy
from math import radians, sin, cos, pi
from mathutils import Matrix, Vector
D=os.environ.get('MPFB','/tmp/claude-0/s/609410298896/scratchpad/mh/mpfb2/src/mpfb/data/')
UP=np.array([0,0,1.]); FWD=np.array([0,-1.,0])   # Blender space, characters face -Y
def n(v): v=np.asarray(v,float); return v/(np.linalg.norm(v)+1e-12)
def ax(a,ang):
    a=n(a); c,s=cos(ang),sin(ang); x,y,z=a
    return np.array([[c+x*x*(1-c),x*y*(1-c)-z*s,x*z*(1-c)+y*s],[y*x*(1-c)+z*s,c+y*y*(1-c),y*z*(1-c)-x*s],[z*x*(1-c)-y*s,z*y*(1-c)+x*s,c+z*z*(1-c)]])
def frame(d,s):
    d=n(d); s=n(np.asarray(s,float)-d*np.dot(s,d)); return np.stack([d,s,np.cross(d,s)],1)
def euler(yaw=0,pitch=0,roll=0):
    """degrees. yaw + turns to the character's left, pitch + bends forward, roll + leans to its left"""
    return ax(UP,radians(yaw))@ax([1,0,0],radians(pitch))@ax([0,1,0],radians(roll))
def slerp(A,B,t):
    q=Matrix(A.tolist()).to_quaternion().slerp(Matrix(B.tolist()).to_quaternion(),t); return np.array(q.to_matrix())
def ss(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)

_c={}
def _load():
    if _c: return _c
    V=[];F=[];
    for l in open(D+'3dobjs/base.obj'):
        if l.startswith('v '): V.append([float(x) for x in l.split()[1:4]])
        elif l.startswith('f '): F.append([int(p.split('/')[0])-1 for p in l.split()[1:]])
    g=json.load(open(D+'mesh_metadata/basemesh_vertex_groups.json')); G={}
    for k,r in g.items():
        o=[]
        for a in r: o+=list(range(a[0],a[1]+1)) if isinstance(a,list) else [a]
        G[k]=np.array(o)
    rig=json.load(open(D+'rigs/standard/rig.game_engine.json')); rig=rig.get('bones',rig)
    w=json.load(open(D+'rigs/standard/weights.game_engine.json'))['weights']
    names=[]
    def add(b):
        names.append(b)
        for c in rig:
            if rig[c]['parent']==b: add(c)
    add('Root'); W=np.zeros((len(V),len(names)))
    for b,l in w.items():
        for i,x in l: W[i,names.index(b)]+=x
    W/=np.maximum(W.sum(1,keepdims=True),1e-9)
    _c.update(V=np.array(V),F=F,G=G,rig=rig,names=names,W=W); return _c
def target(name):
    p=D+'targets/'+name+'.target.gz'; d=np.zeros_like(_load()['V'])
    for l in gzip.open(p,'rt'):
        s=l.split()
        if len(s)==4 and s[0][0]!='#': d[int(s[0])]=[float(x) for x in s[1:]]
    return d
def conv(v): return np.stack([v[...,0],-v[...,2],v[...,1]],-1)*0.1

def rest(m):
    if 'rest' in m.attributes: return
    a=m.attributes.new('rest','FLOAT_VECTOR','POINT'); co=np.zeros(len(m.vertices)*3,'f'); m.vertices.foreach_get('co',co); a.data.foreach_set('vector',co)
def mesh_obj(name,V,F,mat,subs=1,cols=None,smooth=True):
    m=bpy.data.meshes.new(name); m.from_pydata(V.tolist(),[],F); m.update(); rest(m)
    if smooth: m.shade_smooth()
    o=bpy.data.objects.new(name,m); bpy.context.scene.collection.objects.link(o)
    if mat: m.materials.append(mat)
    if subs: s=o.modifiers.new('s','SUBSURF'); s.levels=s.render_levels=subs
    if cols is not None:
        a=m.color_attributes.new('Col','FLOAT_COLOR','POINT'); a.data.foreach_set('color',np.concatenate([cols,np.ones((len(V),1))],1).ravel().astype('f'))
    return o

UNITS='expression/units/caucasian/'
EXPR={'blinkL':'eye-left-closure','blinkR':'eye-right-closure','wideL':'eye-left-opened-up','wideR':'eye-right-opened-up','slitL':'eye-left-slit','slitR':'eye-right-slit',
 'downL':'eyebrows-left-down','downR':'eyebrows-right-down','innerL':'eyebrows-left-inner-up','innerR':'eyebrows-right-inner-up','upL':'eyebrows-left-up','upR':'eyebrows-right-up',
 'smile':'mouth-corner-puller','frown':'mouth-depression','open':'mouth-open','press':'mouth-compression','grit':'mouth-retraction'}

class Human:
    """parts: body skin, clothes (all skinned), rigid head/hand gear."""
    def __init__(s,name,face={},macro=None,scale=1.,head=1.27,mats=None,outfit='tunic',hat='helmet',skin=(.62,.36,.24),brow=(.05,.03,.02),iris=(.10,.05,.02),stubble=.18,dirt=.12,hair=(.03,.02,.015),old=False,mous=False,cols=None,lod=1,belt=True,star=True,patch=False,goggles=None,braids=None,collar=None,browk=1.):
        s.browk=browk; s.nostrap=braids is not None
        c=_load(); s.name=name; s.stars=star; s.isold=old; s.names=c['names']; s.ix={b:i for i,b in enumerate(s.names)}
        face={**{'torso/measure-shoulder-dist-decr':.55,'torso/torso-vshape-decr':.0,'*eyes/#-eye-scale-incr':1.0,'neck/measure-neck-height-incr':.45},**face}; macro=macro or {'macrodetails/caucasian-male-young':1,'macrodetails/universal-male-young-averagemuscle-averageweight':1}
        V=c['V'].copy()
        for t,w in macro.items(): V+=target(t)*w
        for t,w in face.items():
            if t.startswith('*'): V+=target(t[1:].replace('#','l'))*w+target(t[1:].replace('#','r'))*w
            else: V+=target(t)*w
        V=conv(V)*scale; V[:,2]-=V[c['G']['body'],2].min()
        W=c['W']; s.par={b:c['rig'][b]['parent'] for b in s.names}
        J={}
        def cube(q):
            return V[c['G'][q['cube_name']]].mean(0) if q.get('strategy')=='CUBE' else V[q['vertex_index']] if q.get('strategy')=='VERTEX' else V[q['vertex_indices']].mean(0) if 'vertex_indices' in q else None
        T={}
        for b in s.names: J[b]=cube(c['rig'][b]['head']); T[b]=cube(c['rig'][b]['tail'])
        # slightly bigger head and hands = appealing, readable at phone size
        for bones,k in ((['head'],head),([b for b in s.names if b.endswith('_l') and b.split('_')[0] in('hand','index','middle','ring','pinky','thumb')],1.1),([b for b in s.names if b.endswith('_r') and b.split('_')[0] in('hand','index','middle','ring','pinky','thumb')],1.1)):
            piv=J[bones[0]].copy(); ww=W[:,[s.ix[b] for b in bones]].sum(1)[:,None]
            V=piv+(V-piv)*(1+(k-1)*ww)
            for b in bones: J[b]=piv+(J[b]-piv)*k; T[b]=piv+(T[b]-piv)*k
        s.J=J; s.V=V; s.H=V[c['G']['body'],2].max(); s.parts=[]; s.rigid=[]; s.scale=scale; s.headk=head
        s.L={k:np.linalg.norm(J[a]-J[b]) for k,a,b in(('ua','upperarm_l','lowerarm_l'),('fa','lowerarm_l','hand_l'),('th','thigh_l','calf_l'),('ca','calf_l','foot_l'))}
        G=c['G']; body=set(G['body'].tolist()); Wb=lambda *b: W[:,[s.ix[x] for x in b]].sum(1)
        s.ex={k:conv(target(UNITS+t))*scale*head for k,t in EXPR.items()}; s.expr={}
        hd=Wb('head','neck_01'); hands=sum(W[:,i] for b,i in s.ix.items() if b.split('_')[0] in('hand','index','middle','ring','pinky','thumb'))
        # --- skin
        keepv=np.array([i in body for i in range(len(V))])&((hd>.02)|(hands>.05)); 
        cols=cols or {}
        eyeL=V[G['helper-l-eye']].mean(0); eyeR=V[G['helper-r-eye']].mean(0); s.eyeL0,s.eyeR0=eyeL,eyeR
        lip=np.linalg.norm(target('mouth/mouth-upperlip-volume-incr'),axis=1); lip/=lip.max(); lo=np.linalg.norm(target('mouth/mouth-lowerlip-volume-incr'),axis=1); lip=np.maximum(lip,lo/lo.max())
        base=np.tile(np.array(skin),(len(V),1)); mid=(eyeL+eyeR)/2; es=np.linalg.norm(eyeL-eyeR)
        rel=(V-mid)/es; mix=lambda a,b,t: a*(1-t[:,None])+np.array(b)*t[:,None]
        front=ss(.9,.2,rel[:,1])
        base=mix(base,np.array(skin)*[1.12,.72,.66],np.exp(-(((np.abs(rel[:,0])-.72)/.38)**2+((rel[:,2]+.72)/.36)**2))*front*.55)      # cheeks
        base=mix(base,np.array(skin)*[1.1,.74,.68],np.exp(-((rel[:,0]/.22)**2+((rel[:,2]+.62)/.24)**2))*front*.45)       # nose
        base=mix(base,np.array(skin)*.45,np.exp(-(((np.abs(rel[:,0])-.5)/.34)**2+((rel[:,2]+.12)/.2)**2))*front*.45)       # sockets
        jaw=ss(-.85,-1.25,rel[:,2])*ss(-2.6,-2.0,rel[:,2])*ss(1.7,.9,rel[:,1])*(1-lip); base=mix(base,np.array(skin)*.45+np.array([.01,.012,.015]),jaw*stubble)
        base=mix(base,np.array(skin)*[.85,.5,.5],np.clip(lip*1.3,0,1)*.75)
        rs=np.random.RandomState(abs(hash(name))%999); 
        for _ in range(9):
            p=rs.uniform([-1.1,-.6,-1.9],[1.1,.8,.9]); base=mix(base,np.array([.09,.06,.045]),np.exp(-(((rel-p)/rs.uniform(.12,.4,3))**2).sum(1))*dirt)
        scalp=np.maximum(ss(.80,.95,rel[:,2]+.10*np.cos(rel[:,0]*2.2)*0), ss(.95,1.35,rel[:,1])*ss(-1.35,-.95,rel[:,2])); ear=ss(1.18,1.32,np.abs(rel[:,0]))*ss(.45,.2,rel[:,2])
        scalp=np.maximum(scalp,ss(.52,.66,rel[:,1])*ss(-.22,-.10,rel[:,2])*ss(.9,1.05,np.abs(rel[:,0]))); s.hairmask=scalp
        sat=base.mean(1,keepdims=True); base=np.clip(sat+(base-sat)*1.22,0,1)*1.06
        base=mix(base,hair,np.clip(scalp*(1-ear),0,1)*(.0 if outfit=='woman' else .92))
        s.add('skin',keepv,c['F'],V,mats['skin'],W,subs=lod,cols=base)
        s.rel=rel
        # --- eyes
        r=np.linalg.norm(V[G['helper-l-eye']]-eyeL,axis=1).mean()
        for sd,e in(('L',eyeL),('R',eyeR)):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=14,radius=r*1.0); o=bpy.context.object; o.data.shade_smooth(); o.name=name+'eye'+sd
            o.data.materials.append(eye_mat(iris)); s.rigid.append((o,'head',Matrix.Translation(e-J['head']),'eye'))
        # lashes + teeth
        for k in('helper-l-eyelashes-2','helper-r-eyelashes-2'): s.addg(k,mats['dark'],W,V,0)
        for k in('helper-upper-teeth','helper-lower-teeth'): s.addg(k,mats['teeth'],W,V,1)
        # --- eyebrows: strips laid on the brow ridge
        s.brows(brow,rel,eyeL,eyeR,es,V,G,mats,old)
        if mous: s.moust(hair,rel,mid,es,V,G,mats)
        # --- clothes
        TI=G['helper-tights']; SK=G['helper-skirt']; tset=np.zeros(len(V),bool); tset[TI]=1; sset=np.zeros(len(V),bool); sset[SK]=1
        N=vnormals(V,c['F']); z=V[:,2]; zp=J['pelvis'][2]; zk=J['calf_l'][2]; zt=J['thigh_l'][2]; za=J['foot_l'][2]
        arm=Wb(*[b for b in s.names if b.split('_')[0] in('upperarm','lowerarm','hand')]+[b for b in s.names if b.split('_')[0] in('index','middle','ring','pinky','thumb')])
        leg=1-arm
        zw=zp+.07*scale; s.zw=zw; nz=J['neck_01'][2]
        k=scale
        # noise for folds
        fold=np.zeros(len(V))   # smooth cartoon cloth
        thick={'tunic':(.017,.012),'quilt':(.034,.024),'suit':(.018,.012),'coat':(.026,.018),'woman':(.03,.018)}[outfit]
        up=tset&((arm>.35)|(z>zw-(.05 if outfit!='suit' else .175)*k)); a=arm.clip(0,1)
        # distance down the arm (0 shoulder .. 1 wrist)
        def along(v,sd):
            A,B=J['lowerarm_'+sd],J['hand_'+sd]; return ((v-A)@(B-A))/((B-A)@(B-A))
        fl=np.where(V[:,0]>0,along(V,'l'),along(V,'r')); up&=~((arm>.5)&(fl>1.0))
        off=thick[0]*(1-a)+thick[1]*a; off=off+.004*fold*(1-ss(.8,1,fl)*a)-ss(.93,1.02,fl)*a*.009
        # neck -> collar; belly blouse over the belt
        off=off+(1-a)*.016*ss(zw+.05*k,zw-.17*k,z)*(outfit=='suit')
        off=off*(1-ss(nz-.015*k,nz+.05*k,z)*(1-a)*.55); off+=(1-a)*.012*np.exp(-((z-zw-.055*k)/.035/k)**2)*(outfit in('tunic','quilt'))
        ncut=nz+(.05 if outfit in('tunic','quilt','coat','woman') else .02)*k
        up&=~((a<.3)&(z>ncut))
        s.add('top',up,c['F'],V+N*(off*k)[:,None],mats['top'],W,subs=lod+0)
        s.quiltq(s.parts[-1],a if False else None)
        # skirt of the tunic / coat
        zb={'tunic':zt-.16*k,'quilt':zt-.13*k,'suit':zt-.10*k,'coat':zk-.02*k,'woman':zk-.25*k}[outfit]
        sk=sset&(z<zw+.03*k)&(z>zb); flare=np.clip((zw-z)/(zw-zb),0,1); d=V-np.array([0,V[SK,1].mean(),0]); d[:,2]=0; d/=np.linalg.norm(d,axis=1,keepdims=True)+1e-9
        th=np.arctan2(d[:,1],d[:,0]); s._sk=1; outfit=='suit' or s.add('skirt',sk,c['F'],V+d*((thick[0]+(.006 if outfit!='suit' else +.016)+flare*(.035 if outfit!='woman' else .06)*(1+.35*np.sin(th*9)))*k)[:,None],mats['bottomcoat'] if outfit=='woman' else mats['top'],W,subs=lod,solid=.008); s.quiltq(s.parts[-1],None)
        # trousers (breeches) and boots
        bt=zk-.07*k; hipside=ss(zk,zk+.17*k,z)*ss(zt+.05*k,zt-.08*k,z); outx=np.clip(N[:,0]*np.sign(V[:,0]),0,1)
        tr=tset&(arm<.3)&(z<zw+(.02 if outfit!='suit' else -.10)*k)&(z>(bt-.13*k if outfit!='suit' else za+.0*k))
        po=.012+.004*fold-.008*ss(bt+.02*k,bt-.03*k,z)*(outfit!='suit')+(hipside*(.008+.012*outx) if outfit not in('suit','woman') else .012+.02*ss(zk,za,z)); s.add('pants',tr,c['F'],V+N*(po*k)[:,None],mats['pants'],W,subs=lod)
        bo=tset&(arm<.3)&(z<(bt if outfit!='suit' else za+.05*k)); V2=V+N*((.013+.016*ss(bt-.05*k,bt,z)+.004*np.sin(z*130/k)*ss(za,za+.05,z)*ss(bt,bt-.1*k,z))*k)[:,None]; V2[:,2]=np.maximum(V2[:,2],-.012)
        s.add('boots',bo,c['F'],V2,mats['boots'],W,subs=lod)
        if belt and outfit in('tunic','quilt','coat'): s.belt(mats,thick[0],k)
        if outfit in('tunic','quilt'): s.straps(mats,V,N,thick[0],k,outfit)
        if hat: s.hat(hat,mats,rel,es,mid,V,G)
        if outfit!='woman' and hat!='scarf': s.hair(mats,hair,V,G,c['F'],N,rel,es,1 if hat is None else .45 if hat=='doppa' else .05)
        if patch: s.patch(V,G,es)
        if goggles: s.goggles(goggles,V,G,es,mats)
        if braids: s.braids(braids,es)
        if collar: s.furcollar(collar,k)
        s.rest_fk()
        for o in s.objs(): rest(o.data)
    def add(s,nm,mask,F,V,mat,W,subs=1,cols=None,solid=0):
        idx=np.where(mask)[0]; mp=-np.ones(len(V),int); mp[idx]=np.arange(len(idx)); FF=[[int(mp[i]) for i in f] for f in F if all(mask[i] for i in f)]
        used=np.unique(np.concatenate([np.array(f) for f in FF])); m2=-np.ones(len(idx),int); m2[used]=np.arange(len(used)); FF=[[int(m2[i]) for i in f] for f in FF]; idx=idx[used]
        o=mesh_obj(s.name+nm,V[idx],FF,mat,0,cols[idx] if cols is not None else None)
        if solid: q=o.modifiers.new('t','SOLIDIFY'); q.thickness=solid
        if subs: q=o.modifiers.new('s','SUBSURF'); q.levels=q.render_levels=subs
        s.parts.append([o,V[idx].copy(),W[idx].copy(),idx if nm=='skin' or nm.startswith('g:') else None]); return o
    def quiltq(s,part,_):
        o,V,W,_i=part; J=s.J; q=np.where(np.abs(V[:,0])<9,V[:,0],0); ar=W[:,[s.ix[b+x] for b in('upperarm_','lowerarm_','hand_') for x in 'lr']].sum(1)
        for sd in 'lr':
            A,B=J['upperarm_'+sd],J['hand_'+sd]; d=n(B-A); p=np.cross(d,[0,1.,0]); m=(ar>.5)&((V[:,0]>0)==(sd=='l')); q=np.where(m,(V-A)@p,q)
        a=o.data.attributes.new('q','FLOAT','POINT'); a.data.foreach_set('value',q.astype('f'))
    def addg(s,k,mat,W,V,subs):
        c=_load(); m=np.zeros(len(V),bool); m[c['G'][k]]=1; s.add('g:'+k,m,c['F'],V,mat,W,subs)
    def ringpts(s,z,thick,m=48):
        """outline of the dressed torso at height z"""
        c=_load(); T=c['G']['helper-tights']; V=s.V[T]; arm=c['W'][T][:,[i for b,i in s.ix.items() if b.split('_')[0] in('upperarm','lowerarm','hand')]].sum(1)
        q=V[(np.abs(V[:,2]-z)<.035*s.scale)&(arm<.2)]; cen=np.array([0,(q[:,1].min()+q[:,1].max())/2]); rx=np.abs(q[:,0]).max()+thick; ry=(q[:,1].max()-q[:,1].min())/2+thick
        t=np.linspace(0,2*pi,m,endpoint=False); e=.86; return np.stack([rx*np.sign(np.cos(t))*np.abs(np.cos(t))**e,cen[1]+ry*np.sign(np.sin(t))*np.abs(np.sin(t))**e,np.full(m,z)],1)
    def wblend(s,z): 
        W=np.zeros((len(z),len(s.names))); t=ss(s.J['spine_01'][2]-.03,s.J['spine_01'][2]+.06,z); W[:,s.ix['pelvis']]=1-t; W[:,s.ix['spine_01']]=t; return W
    def addraw(s,nm,V,F,mat,W,subs=1): o=mesh_obj(s.name+nm,V,F,mat,subs); s.parts.append([o,V.copy(),W,None]); return o
    def belt(s,mats,th,k):
        m=48; R=[]
        for dz,dt in((-.024,.014),(-.022,.023),(.022,.023),(.024,.014)): R.append(s.ringpts(s.zw+.0*k,(th+dt)*k,m)+[0,0,dz*k])
        V=np.concatenate(R); F=[[r*m+i,r*m+(i+1)%m,(r+1)*m+(i+1)%m,(r+1)*m+i] for r in range(3) for i in range(m)]
        s.addraw('belt',V,F,mats['leather'],s.wblend(V[:,2]))
        fr=V[m:2*m]; y=fr[:,1].min(); s.beltpts=fr
        def box(nm,c,sz,mat,bev=.006): 
            bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.data.materials.append(mat); o.name=s.name+nm; o.data.transform(Matrix.Diagonal((*sz,1))); q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=2; o.data.shade_smooth()
            return o
        o=box('buckle',0,(.055*k,.012,.045*k),mats['brass'],.003); s.rigid.append((o,'pelvis',Matrix.Translation(np.array([0,y-.004,s.zw])-s.J['pelvis']),''))
        for sg in(-1,1):
            i=np.argmin(np.abs(fr[:,0]-sg*.115*k)+(fr[:,1]>0)*9); p=fr[i]; o=box('pouch',0,(.085*k,.045*k,.085*k),mats['leather'],.012)
            s.rigid.append((o,'pelvis',Matrix.Translation(p+[0,-.012*k,-.03*k]-s.J['pelvis'])@Matrix.Rotation(sg*.35,4,'Z'),''))
        i=np.argmax(fr[:,0]*-1+(fr[:,1]>.05)*.0); p=fr[i]
        bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=.062*k); o=bpy.context.object; o.scale=(.6,1,1.25); o.data.transform(Matrix.Diagonal((.6,1,1.25,1))); o.scale=(1,1,1); o.data.shade_smooth(); o.data.materials.append(mats['canvas']); s.rigid.append((o,'pelvis',Matrix.Translation(p+[-.03*k,.03*k,-.09*k]-s.J['pelvis']),''))
    def straps(s,mats,V,N,th,k,outfit):
        """button placket, collar tabs, chest pockets and a blanket roll strap following the chest surface"""
        c=_load(); T=c['G']['helper-tights']; W=c['W']; P=V[T]; NN=N[T]; WT=W[T]
        def surf(x,z,off,back=False):
            q=np.abs(P[:,0]-x)*1.+np.abs(P[:,2]-z)*1.+(np.where(P[:,1]<.0,0,9) if not back else np.where(P[:,1]>0.02,0,9)); i=np.argsort(q)[:5]; w=1/(q[i]+.004); w/=w.sum()
            p=(P[i]*w[:,None]).sum(0); nn=n((NN[i]*w[:,None]).sum(0)); p[0]=x; p[2]=z; return p+nn*(off*k),nn,(WT[i]*w[:,None]).sum(0)
        z0,z1=s.zw+.03*k,s.J['neck_01'][2]+.0*k
        def ribbon(nm,path,wd,off,mat,back=False):
            VV=[];WW=[]
            pts=[surf(x,z,off,bk) for x,z,bk in path]
            for i,(p,nn,w) in enumerate(pts):
                a=pts[max(i-1,0)][0]; b=pts[min(i+1,len(pts)-1)][0]; sd=n(np.cross(b-a,nn))*wd*k/2
                for q,e in((-1.15,-.012),(-1,0),(1,0),(1.15,-.012)): VV.append(p+sd*q+nn*e); WW.append(w)
            F=[[i*4+j,i*4+j+1,i*4+j+5,i*4+j+4] for i in range(len(pts)-1) for j in range(3)]; s.addraw(nm,np.array(VV),F,mat,np.array(WW),1)
        L=np.linspace
        ribbon('placket',[(0,z,False) for z in L(z0,z1-.01,8)],.035,th+.008,mats['top'])
        for sg in(-1,1):
            if getattr(s,'nostrap',0): continue
            x=sg*.085*k; ribbon('strap',[(x*(1-.12*t),z0+(z1-.03*k-z0)*t,False) for t in L(0,1,9)],.028,th+.013,mats['canvas'])
        for z in L(z0+.03,z1-.03,5):
            p,nn,w=surf(0,z,th+.013); bpy.ops.mesh.primitive_uv_sphere_add(segments=10,ring_count=6,radius=.0085*k); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(mats['brass']); b=s.names[int(np.argmax(w))]; s.rigid.append((o,b,Matrix.Translation(p-s.J[b]),''))
        if outfit=='tunic' and mats.get('tab'):
            for sg in(-1,1):
                p,nn,w=surf(sg*.045*k,z1-.005*k,th*.45+.012); bpy.ops.mesh.primitive_cube_add(size=1); o=bpy.context.object; o.data.transform(Matrix.Diagonal((.05*k,.006,.024*k,1))); o.data.materials.append(mats['tab']); s.rigid.append((o,'spine_03',Matrix.Translation(p-s.J['spine_03'])@Matrix.Rotation(sg*.55,4,'Z')@Matrix.Rotation(sg*.5,4,'Y'),''))
    def facehit(s,V,G,x,z):
        B=G['body']; P=V[B]; q=np.hypot(P[:,0]-x,P[:,2]-z)+np.where(P[:,1]<s.eyeL0[1]+.03,0,9); i=np.argsort(q)[:6]; w=1/(q[i]+.0008); w/=w.sum(); i=B[i]; p=(V[i]*w[:,None]).sum(0); p[0]=x;p[2]=z; return p,i,w
    def strip(s,nm,path,V,G,mat):
        VV=[];II=[]
        for x,z,wd,off in path:
            for q in(-1,-.4,.4,1):
                p,i,w=s.facehit(V,G,x,z+wd*q*.5); VV.append(p+[0,-off*(1 if abs(q)<.5 else (.8 if nm=='brow' else .25)),0]); II.append((i,w))
        F=[[i*4+j,i*4+j+1,i*4+j+5,i*4+j+4] for i in range(len(path)-1) for j in range(3)]; W=np.zeros((len(VV),len(s.names))); W[:,s.ix['head']]=1
        o=mesh_obj(s.name+nm,np.array(VV),F,mat,1); s.parts.append([o,np.array(VV),W,II])
    def patch(s,V,G,es):
        """black patch over his left eye with a strap across the forehead"""
        m=flat('epatch',(.012,.011,.012),.55); e=s.eyeL0; P=[]; c=e+np.array([0,0,-.03*es]); n1,n2=6,24; y0=min(s.facehit(V,G,c[0]+dx*es,c[2]+dz*es)[0][1] for dx in(-.2,0,.2) for dz in(-.15,.1,.25))
        for j in range(n1+1):
            q=j/n1
            for i in range(n2): a=2*pi*i/n2; x=c[0]+es*.40*q*cos(a); z=c[2]+es*(.34*q*sin(a)-(.05*q if sin(a)<0 else 0)); y=min(s.facehit(V,G,x,z)[0][1]-.004,y0+.55*es*q**3)-.006*(1-q*q); P.append((x,y,z))
        P=np.array(P); o=mesh_obj(s.name+'patch',P-s.J['head'],[[j*n2+i,j*n2+(i+1)%n2,(j+1)*n2+(i+1)%n2,(j+1)*n2+i] for j in range(n1) for i in range(n2)],m,1); s.rigid.append((o,'head',Matrix.Identity(4),''))
        for p,q in(((e[0]-.28*es,e[2]+.12*es),(-1.12*es+0*e[0],e[2]+.98*es)),((e[0]+.3*es,e[2]+.10*es),(e[0]+.80*es,e[2]+.42*es))): s.strip('pstrap',[(p[0]+(q[0]-p[0])*t,p[1]+(q[1]-p[1])*t,es*.075,es*.05) for t in np.linspace(0,1,12)],V,G,m)
    def brows(s,col,rel,eL,eR,es,V,G,mats,old):
        m=flat(s.name+'brow',col,.9)
        for e,sg in((eL,1),(eR,-1)):
            s.strip('brow',[(e[0]+sg*es*(-.27+.70*t),e[2]+es*(.33+.06*sin(pi*min(t*.8,1))),es*(.13*(1-t*t)+.045)*s.browk,es*.20) for t in np.linspace(0,1,14)],V,G,m)
    def moust(s,col,rel,mid,es,V,G,mats):
        m=flat(s.name+'mous',col,.9)
        s.strip('mous',[(mid[0]+es*x,mid[2]-es*(.99+.22*abs(x)**1.5),es*(.30 if s.isold else .2)*(1-.75*abs(x)/.5)+.001,es*(.17 if s.isold else .13)) for x in np.linspace(-.46,.46,11)],V,G,m)
    def hair(s,mats,col,V,G,F,N,rel,es,amt):
        m=np.zeros(len(V),bool); m[G['body']]=1; h=s.hairmask; m&=(h>.35)
        ear=(np.abs(rel[:,0])>1.2)&(rel[:,2]<.25)&(rel[:,1]<1.6); m&=~ear
        top=ss(.9,2.0,rel[:,2]); d=N*(es*(.10+.26*top*amt)*ss(.35,.7,h)*(1+.25*np.sin(rel[:,0]*9+rel[:,1]*3)))[:,None]; d[:,1]-=es*.12*top*amt*ss(1.2,-.3,rel[:,1])
        c=_load(); s.add('hair',m,F,V+d,flat(s.name+'hair',col,.6),c['W'],1)
    def hat(s,kind,mats,rel,es,mid,V,G):
        c=_load(); B=G['body']; h=B[c['W'][B][:,s.ix['head']]>.9]; P=V[h]; hi=P[P[:,2]>mid[2]+es*.55]; noear=hi[np.abs(hi[:,0])<np.inf]
        cx=0; cy=(hi[:,1].min()+hi[:,1].max())/2; rx=np.abs(hi[:,0]).max(); ry=(hi[:,1].max()-hi[:,1].min())/2; top=P[:,2].max(); z0=mid[2]+es*.62
        def lathe(prof,mat,m=40,yoff=0,front=0,subs=1,wave=None):
            VV=[]
            for r,z in prof:
                for i in range(m):
                    t=2*pi*i/m; f=max(0,-sin(t)); x=r*rx*cos(t); y=cy+yoff+r*ry*sin(t)*(1+front*f); zz=z0+z*(top-z0)
                    if wave: x,y,zz=wave(t,r,z,x,y,zz)
                    VV.append((x,y,zz))
            F=[[a*m+i,a*m+(i+1)%m,(a+1)*m+(i+1)%m,(a+1)*m+i] for a in range(len(prof)-1) for i in range(m)]
            VV.append((0,cy+yoff,z0+prof[-1][1]*(top-z0)+.002)); F+=[[(len(prof)-1)*m+i,(len(prof)-1)*m+(i+1)%m,len(VV)-1] for i in range(m)]
            o=mesh_obj(s.name+'hat',np.array(VV)-s.J['head'],F,mat,subs); s.rigid.append((o,'head',Matrix.Identity(4),'')); return o
        if kind=='helmet':
            tilt=lambda t,r,z,x,y,zz:(x,y,zz-(.035*max(0,r-1.1)*0)+(-sin(t))*.004)
            lathe([(1.04,-.02),(1.05,-.06),(1.42,-.20),(1.435,-.18),(1.27,.04),(1.24,.30),(1.17,.62),(1.0,.92),(.74,1.13),(.40,1.24),(.12,1.27)],mats['helmet'],front=.05,wave=tilt); s.star(mats,rx,ry,cy,z0,top,1.27)
        elif kind=='stahl':
            def w(t,r,z,x,y,zz):
                sd=abs(cos(t)); bk=max(0,sin(t)); 
                if z<.1: zz-=(.045*ss(.25,.9,sd)+.05*bk)*(1 if z<-.03 else .4)
                return x,y,zz
            lathe([(1.04,-.02),(1.05,-.06),(1.30,-.12),(1.31,-.10),(1.25,.02),(1.24,.30),(1.17,.62),(1.0,.92),(.74,1.13),(.40,1.22),(.12,1.25)],mats['helmet'],wave=w)
        elif kind=='ushanka':
            lathe([(1.10,-.10),(1.24,-.02),(1.27,.35),(1.20,.80),(1.0,1.12),(.6,1.26),(.15,1.29)],mats['top'])
            fur=lambda t,r,z,x,y,zz:(x*(1+.02*sin(t*23)),y*(1+.02*sin(t*19)),zz+.004*sin(t*17)+(.012 if -sin(t)>.6 else 0))
            lathe([(1.10,-.14),(1.36,-.16),(1.47,.05),(1.48,.45),(1.40,.68),(1.22,.66)],mats['fur'],wave=fur); s.star(mats,rx,ry,cy,z0,top,1.50,.32)
        elif kind=='pilotka':
            lathe([(1.08,-.02),(1.13,.0),(1.14,.5),(1.12,.52),(1.02,.55),(.7,1.15),(.3,1.35)],mats['top'],wave=lambda t,r,z,x,y,zz:(x*(1-.55*max(0,z-.45)),y,zz+.01*max(0,-sin(t))))
        elif kind=='brodie':
            lathe([(1.04,-.0),(1.05,-.03),(1.60,.00),(1.62,.04),(1.32,.20),(1.25,.48),(1.10,.82),(.80,1.08),(.42,1.21),(.1,1.24)],mats['helmet'],front=.03)
        elif kind=='beret':
            lathe([(1.09,-.02),(1.13,.02),(1.14,.20),(1.40,.45),(1.42,.70),(1.05,.98),(.5,1.10),(.05,1.12)],flat('beret',(.045,.060,.028),.9),wave=lambda t,r,z,x,y,zz:(x-.018*(z>.3),y,zz+(.35*x if z>.3 else 0)))
        elif kind=='star!': pass
        elif kind=='flyer':
            def w(t,r,z,x,y,zz):
                f=max(0,-sin(t)); sd=1-ss(.55,.95,f)
                if z<.2: zz-=sd*es*(1.75 if z<0 else .85)
                return x,y,zz
            s.hattop=(cy,rx,ry,z0,top); lm=flat('flyer',(.115,.048,.018),.45,spec=.5)
            lathe([(1.09,-.04),(1.16,-.03),(1.19,.1),(1.19,.5),(1.05,.95),(.62,1.19),(.1,1.23)],lm,wave=w)
        elif kind=='doppa':
            lathe([(1.08,.10),(1.13,.10),(1.13,.70),(1.10,.80),(.75,1.12),(.3,1.28),(.05,1.32)],mats['doppa'],wave=lambda t,r,z,x,y,zz:(x*(1+.05*abs(cos(2*t))),y*(1+.05*abs(cos(2*t))),zz))
        elif kind=='scarf':
            def w(t,r,z,x,y,zz):
                f=max(0,-sin(t))
                if z<.2: zz-= (1-f)**1.2*es*(1.9 if z<0 else .9)
                return x,y,zz
            lathe([(1.12,-.05),(1.2,-.02),(1.25,.1),(1.22,.5),(1.05,.95),(.6,1.2),(.1,1.24)],mats['scarf'],wave=w)
    def goggles(s,kind,V,G,es,mats):
        fr=flat('gogf',(.05,.03,.02),.4); gl=flat('goglens',(.035,.10,.13),.06,.2,spec=1.); rim=flat('brass',(.75,.5,.18),.3,.9); up=kind=='up'; gl=gl if up else flat('goglens2',(.10,.30,.36),.08,.1,spec=1.); up or gl.node_tree.nodes['Principled BSDF'].inputs['Alpha'].__setattr__('default_value',.38); e=(s.eyeL0+s.eyeR0)/2; a=np.linspace(0,2*pi,24,endpoint=False); cy,rx,ry,z0,top=getattr(s,'hattop',(e[1]+.1,.09,.1,e[2]+.05,e[2]+.15))
        up=kind=='up'; tilt=radians(-24) if up else 0; Rr=ax([1,0,0],tilt); c0=np.array([0,cy-ry*1.22,z0+.36*(top-z0)]) if up else np.array([0,min(s.facehit(V,G,sg*x*es,e[2]+dz*es)[0][1] for sg in(-1,1) for x in(.3,.5,.8) for dz in(-.3,0,.3))+.004,e[2]])
        for sg in(-1,1):
            c=np.array([sg*.50*es,0,0]); R=Rr@ax(UP,radians(sg*14)); secs=[]
            for q,y in((1.04,.030),(1.10,-.004),(1.02,-.020),(.90,-.022),(.86,-.012)): secs.append(np.stack([.44*es*q*np.cos(a),np.full(24,y),.36*es*q*np.sin(a)],1))
            VV=np.concatenate(secs); F=[[r*24+i,r*24+(i+1)%24,(r+1)*24+(i+1)%24,(r+1)*24+i] for r in range(4) for i in range(24)]; o=mesh_obj(s.name+'gog',(VV+c)@R.T+c0-s.J['head'],F,rim,1); s.rigid.append((o,'head',Matrix.Identity(4),''))
            LV=np.concatenate([secs[-1],[[0,-.022,0]]]); o=mesh_obj(s.name+'lens',(LV+c)@R.T+c0-s.J['head'],[[i,(i+1)%24,24] for i in range(24)],gl,0); s.rigid.append((o,'head',Matrix.Identity(4),''))
        m=40; VV=[]; zc=c0[2]
        for j,dz in enumerate((-.012,.012)):
            for i in range(m): t=2*pi*i/m; f=max(0,-sin(t)); VV.append((1.235*rx*cos(t),cy+1.235*ry*sin(t)*(1-.10*f*(not up)),zc+dz+(0 if up else .10*es*(1-f))))
        o=mesh_obj(s.name+'gband',np.array(VV)-s.J['head'],[[i,(i+1)%m,m+(i+1)%m,m+i] for i in range(m) if up or -sin(2*pi*(i+.5)/m)<.72],fr,1); q=o.modifiers.new('t','SOLIDIFY'); q.thickness=.006; s.rigid.append((o,'head',Matrix.Identity(4),''))
    def braids(s,col,es):
        m=flat(s.name+'braid',col,.55); rb=flat('ribbon',(.65,.02,.03),.6); e=(s.eyeL0+s.eyeR0)/2
        for sg in(-1,1):
            P=[np.array([sg*(1.22+.22*sin(u*2.4))*es,(.75-1.55*u**.8)*es,(-1.15-2.75*u)*es]) for u in np.linspace(0,1,9)]
            for i,p in enumerate(P):
                bpy.ops.mesh.primitive_uv_sphere_add(segments=14,ring_count=9,radius=1); o=bpy.context.object; o.data.shade_smooth(); r=es*(.30-.012*i); last=i==len(P)-1; bow=i==len(P)-2
                sc=(r*1.35,r*.6,r*.35) if bow else (r*.95,r*.85,r*1.05); o.data.transform(Matrix.Diagonal((*sc,1))); o.data.transform(Matrix.Rotation((.45 if i%2 else -.45)*(not bow),4,'Y')); o.data.materials.append(rb if bow else m); o.name=s.name+'braid'; s.rigid.append((o,'head',Matrix.Translation(e+p-s.J['head']),''))
        if not hasattr(s,'hattop'): s.sidehair(m,es,e)
        # fringe under the helmet edge
        for x in np.linspace(-.62,.62,6):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=12,ring_count=8,radius=1); o=bpy.context.object; o.data.shade_smooth(); o.data.transform(Matrix.Diagonal((.17*es,.10*es,.24*es,1))); o.data.transform(Matrix.Rotation(-.5*(1 if x>-.2 else -1),4,'Y')); o.data.materials.append(m); p=s.facehit(s.V,_load()['G'],x*es,e[2]+.80*es)[0]; o.name=s.name+'braid'; s.rigid.append((o,'head',Matrix.Translation(p+[0,-.03*es,.02*es]-s.J['head']),''))
    def sidehair(s,m,es,e):
        for sg in(-1,1):
            for c,r in(((1.10,.42,.52),(.20,.52,.62)),((1.14,.50,-.12),(.17,.42,.62)),((1.12,.66,-.72),(.17,.36,.50))):
                bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=1); o=bpy.context.object; o.data.shade_smooth(); o.data.transform(Matrix.Diagonal((*[q*es for q in r],1))); o.data.materials.append(m); o.name=s.name+'sideh'; s.rigid.append((o,'head',Matrix.Translation(e+np.array(c)*[sg*es,es,es]-s.J['head']),''))
    def furcollar(s,col,k):
        m=flat('furc%s'%(col,),col,1.); c=s.J['neck_01']; VV=[]; a=np.linspace(0,2*pi,30,endpoint=False); b=np.linspace(0,2*pi,10,endpoint=False)
        for i,t in enumerate(a):
            f=max(0,-sin(t)); rr=.042*(1+.10*sin(t*11))*k; ce=np.array([.092*k*cos(t),c[1]+.012*k+(.092+.012*f)*k*sin(t),c[2]+.015*k-.045*k*f]); 
            for q in b: VV.append(ce+np.array([cos(t)*cos(q),sin(t)*cos(q),sin(q)*.9])*rr)
        VV=np.array(VV); W=np.zeros((len(VV),len(s.names))); W[:,s.ix['spine_03']]=1; s.addraw('furc',VV,[[i*10+j,i*10+(j+1)%10,((i+1)%30)*10+(j+1)%10,((i+1)%30)*10+j] for i in range(30) for j in range(10)],m,W,1)
    def mount(s,M):
        """carry the whole posed figure along with a moving object"""
        M=Matrix(M)
        for p in s.parts: p[0].matrix_world=M
        for r in s.rigid: r[0].matrix_world=M@r[0].matrix_world
    def star(s,mats,rx,ry,cy,z0,top,r,z=.42):
        if not s.stars: return
        V=[(0,-.004,0)]; R=.020*s.headk*s.scale
        for i in range(10): a=pi/2+i*pi/5; q=R if i%2==0 else R*.42; V.append((q*cos(a),0,q*sin(a)))
        o=mesh_obj(s.name+'star',np.array(V),[[0,i+1,(i+1)%10+1] for i in range(10)],mats['red'],0,smooth=False); s.rigid.append((o,'head',Matrix.Translation(np.array([0,cy-ry*r-.006,z0+z*(top-z0)])-s.J['head'])@Matrix.Rotation(-.12,4,'X'),''))
    # ---------------------------------------------------------------- posing
    def rest_fk(s): s.R={b:np.eye(3) for b in s.names}
    def fk(s):
        P={}
        for b in s.names: p=s.par[b]; P[b]=(P[p]+s.R[p]@(s.J[b]-s.J[p])) if p else s.root
        s.P=P; return P
    def pose(s,root=(0,0,0),yaw=0,hips=(0,0,0),pelvis=(0,0,0),chest=(0,0,0),head=(0,0,0),lh=None,rh=None,lf=None,rf=None,expr=None,gaze=(0,0),lc=.35,rc=.35,mats=None):
        """Everything in character space (metres at scale 1, facing -Y), then turned by yaw and moved to root.
        lh/rh: dict(p=wrist, pole=dir, d=finger dir, n=palm normal) ; lf/rf: dict(p=ankle, pole=dir, d=toe dir)"""
        k=s.scale; Y=euler(yaw); Pv=euler(*pelvis); Ch=euler(*chest); Hd=euler(*head)
        if mats: Pv,Ch=euler(*pelvis)@mats[0],euler(*chest)@mats[1]
        s.R={b:np.eye(3) for b in s.names}; R=s.R
        s.root=np.zeros(3); base=s.J['pelvis']; sh=np.array(hips)*k
        R['pelvis']=Pv; R['spine_01']=slerp(Pv,Ch,.33); R['spine_02']=slerp(Pv,Ch,.7); R['spine_03']=Ch; R['neck_01']=slerp(Ch,Hd,.45); R['head']=Hd
        for q in('l','r'):
            R['clavicle_'+q]=Ch
        P={}
        def F(b): p=s.par[b]; P[b]=P[p]+R[p]@(s.J[b]-s.J[p])
        P['Root']=np.zeros(3); P['pelvis']=base+sh
        for b in('spine_01','spine_02','spine_03','neck_01','head','clavicle_l','clavicle_r','thigh_l','thigh_r'): F(b)
        for q,sg,H,cur in(('l',1,lh,lc),('r',-1,rh,rc)):
            H=dict(H) if H else dict(p=np.array([sg*.27,-.06,.86]),pole=(sg*.4,1,0),d=(0,-.15,-1),n=(-sg,-.1,0),local=True)
            p=np.asarray(H['p'],float)*(1 if H.get('raw') else k); b='upperarm_'+q
            # let the shoulder girdle help reaching
            sp=P['clavicle_'+q]+Ch@(s.J[b]-s.J['clavicle_'+q]); r=p-sp; L=s.L['ua']+s.L['fa']; over=np.linalg.norm(r)/L
            lift=np.clip((r[2]/L)*.5+.1,0,.45)+0; fw=np.clip(-(np.linalg.inv(Ch)@r)[1]/L-.35,0,.6)*.45
            R['clavicle_'+q]=Ch@ax([0,1,0],-sg*lift)@ax([0,0,1],-sg*fw); F(b)
            s.limb(P,R,'upperarm_'+q,'lowerarm_'+q,'hand_'+q,p,H.get('pole',(sg*.5,.8,-.3)),FWD)
            u=s.hand_rest(q); hr=frame(n(H['d']),H['n'])@frame(*u).T if 'd' in H else R['lowerarm_'+q]
            # share the twist with the forearm
            fa=R['lowerarm_'+q]; d=n(P['hand_'+q]-P['lowerarm_'+q]); rel=hr@fa.T; tw=np.array([rel[2,1]-rel[1,2],rel[0,2]-rel[2,0],rel[1,0]-rel[0,1]])@d/2; cs=(np.trace(rel)-1)/2; R['lowerarm_'+q]=ax(d,np.arctan2(tw,max(cs,-.3)+.25)*.5)@fa
            R['hand_'+q]=hr; s.fingers(P,R,q,cur)
        for q,sg,H in(('l',1,lf),('r',-1,rf)):
            H=H or dict(p=(sg*.12,s.J['foot_l'][1]/k,s.J['foot_l'][2]/k)); p=np.asarray(H['p'],float)*(1 if H.get('raw') else k)
            s.limb(P,R,'thigh_'+q,'calf_'+q,'foot_'+q,p,H.get('pole',(sg*.12,-1,0)),-FWD)
            rd=s.J['ball_'+q]-s.J['foot_'+q]; dd=np.array(H.get('d',(sg*.22,-1,0)),float); flat0=n([rd[0],rd[1],0]); up2=np.array(H.get('up',(0,0,1.)))
            R['foot_'+q]=frame(dd,up2)@frame(flat0,UP).T; R['ball_'+q]=ax(np.cross(UP,dd),-H.get('toe',0))@R['foot_'+q]; F('ball_'+q)
        root=np.asarray(root,float); s.P={b:Y@p+root for b,p in P.items()}; s.R={b:Y@r for b,r in R.items()}
        s.expr={'wideL':.45,'wideR':.45,**(expr or {})}
        for q in 'LR':
            if s.expr.get('blink'+q,0)>.05 or s.expr.get('slit'+q,0)>.05: s.expr['wide'+q]=0
        s.gaze=gaze; s.apply(); return s
    def hand_rest(s,q):
        J=s.J; d=n(J['middle_01_'+q]-J['hand_'+q]); w=J['index_01_'+q]-J['pinky_01_'+q]; pn=np.cross(w,d)*(1 if q=='r' else -1)
        return d,n(pn)*(1 if s.palmcheck(q,pn)>0 else -1)
    def palmcheck(s,q,pn):
        # thumb curls to the palm side: fingers at rest bend slightly towards the palm
        J=s.J; a=n(J['middle_02_'+q]-J['middle_01_'+q]); b=n(J['middle_03_'+q]-J['middle_02_'+q]); v=b-a; return float(np.dot(v,pn)) or 1
    def limb(s,P,R,a,b,c,p,pole,flex):
        A=P[a]; J=s.J; l1=np.linalg.norm(J[b]-J[a]); l2=np.linalg.norm(J[c]-J[b]); v=p-A; L=np.linalg.norm(v); Lm=(l1+l2)*.998
        if L>Lm: v=v*Lm/L; L=Lm
        L=max(L,abs(l1-l2)+.02); d=n(v); pole=np.asarray(pole,float); pv=n(pole-d*np.dot(pole,d)); x=(l1*l1-l2*l2+L*L)/(2*L); h=np.sqrt(max(l1*l1-x*x,1e-8)); K=A+d*x+pv*h; E=A+d*L
        d1,d2=n(K-A),n(E-K); nn=n(np.cross(-pv,d)); nn=n(np.cross(d1,d2)); r1,r2=n(J[b]-J[a]),n(J[c]-J[b]); f=np.asarray(flex)
        R[a]=frame(d1,nn)@frame(r1,np.cross(r1,f)).T; R[b]=frame(d2,nn)@frame(r2,np.cross(r2,f)).T; P[b]=K; P[c]=E
    def fingers(s,P,R,q,cur):
        J=s.J; d,pn=s.hand_rest(q); hr=R['hand_'+q]
        cur=cur if isinstance(cur,(tuple,list)) else (cur,)*5   # thumb,index,middle,ring,pinky
        for fi,f in enumerate(('thumb','index','middle','ring','pinky')):
            c=cur[fi]; Rr=hr
            for j in(1,2,3):
                b=f'{f}_0{j}_{q}'; dd=n(J[f'{f}_02_{q}']-J[f'{f}_01_{q}']); axis=n(np.cross(dd,pn)) if f!='thumb' else n(np.cross(dd,pn*.6+n(J['pinky_01_'+q]-J['index_01_'+q])*.8))
                ang=c*radians([0,72,88,60][j]) if f!='thumb' else c*radians([0,38,42,45][j]); Rr=Rr@ax(axis,ang); R[b]=Rr
                p=s.par[b]; P[b]=P[p]+R[p]@(J[b]-J[p])
    def bones(s): return np.array([s.R.get(b,np.eye(3)) for b in s.names]),np.array([s.P.get(b,np.zeros(3)) for b in s.names]),np.array([s.J[b] for b in s.names])
    def apply(s):
        s.P.setdefault('Root',np.zeros(3)); R,P,J=s.bones(); T=P-np.einsum('bij,bj->bi',R,J)
        ed=None
        if s.expr:
            ed=sum(s.ex[k]*w for k,w in s.expr.items() if k in s.ex)
        for o,V,W,idx in s.parts:
            if ed is not None and idx is not None:
                if isinstance(idx,list): V=V+np.array([(ed[i]*w[:,None]).sum(0) for i,w in idx])
                else: V=V+ed[idx]
            used=np.where(W.max(0)>1e-4)[0]; out=np.zeros_like(V)
            for b in used: w=W[:,b:b+1]; out+=w*(V@R[b].T+T[b])
            o.data.vertices.foreach_set('co',out.ravel().astype('f')); o.data.update()
        for o,b,M,k in s.rigid:
            i=s.ix[b]; B=Matrix.Translation(P[i])@Matrix(R[i].tolist()).to_4x4(); m=B@M
            if k=='eye': m=m@Matrix.Rotation(radians(s.gaze[0]),4,'Z')@Matrix.Rotation(radians(s.gaze[1]),4,'X')
            o.matrix_world=m
    def show(s,v):
        for o in s.objs(): o.hide_render=not v
    def objs(s): return [p[0] for p in s.parts]+[r[0] for r in s.rigid]

def vnormals(V,F):
    N=np.zeros_like(V); q=np.array([f for f in F if len(f)==4]); fn=np.cross(V[q[:,2]]-V[q[:,0]],V[q[:,3]]-V[q[:,1]])
    for i in range(4): np.add.at(N,q[:,i],fn)
    return N/(np.linalg.norm(N,axis=1,keepdims=True)+1e-12)

_m={}
def flat(name,col,rough=.8,metal=0,emit=None,es=1.,bump=None,colattr=False,sub=0,spec=.35,var=0.,fold=0):
    if name in _m: return _m[name]
    m=bpy.data.materials.new(name); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); b.inputs['Base Color'].default_value=(*col[:3],1); b.inputs['Roughness'].default_value=rough; b.inputs['Metallic'].default_value=metal; b.inputs['Specular IOR Level'].default_value=spec
    if emit: b.inputs['Emission Color'].default_value=(*emit,1); b.inputs['Emission Strength'].default_value=es
    if colattr: a=N.new('ShaderNodeVertexColor'); a.layer_name='Col'; L.new(a.outputs[0],b.inputs['Base Color'])
    if var:
        tc=N.new('ShaderNodeAttribute'); tc.attribute_name='rest'; t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=var[0]; t.inputs['Detail'].default_value=3; mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; mx.inputs[6].default_value=(*[c*(1-var[1]) for c in col[:3]],1); mx.inputs[7].default_value=(*[min(1,c*(1+var[1])) for c in col[:3]],1); L.new(tc.outputs['Vector'],t.inputs['Vector']); L.new(t.outputs[0],mx.inputs[0]); L.new(mx.outputs[2],b.inputs['Base Color'])
    if bump:
        tc=N.new('ShaderNodeAttribute'); tc.attribute_name='rest'; t=N.new('ShaderNodeTexNoise'); t.inputs['Scale'].default_value=bump[0]; t.inputs['Detail'].default_value=3; bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=bump[1]; bp.inputs['Distance'].default_value=.01; L.new(tc.outputs['Vector'],t.inputs['Vector']); L.new(t.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
        if fold:
            mp=N.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value=(1,1,2.2); L.new(tc.outputs['Vector'],mp.inputs[0]); t2=N.new('ShaderNodeTexNoise'); t2.inputs['Scale'].default_value=8; t2.inputs['Detail'].default_value=2; t2.inputs['Distortion'].default_value=1.2; L.new(mp.outputs[0],t2.inputs['Vector']); b2=N.new('ShaderNodeBump'); b2.inputs['Strength'].default_value=fold; b2.inputs['Distance'].default_value=.05; L.new(t2.outputs[0],b2.inputs['Height']); L.new(b2.outputs[0],bp.inputs['Normal'])
    if sub: b.inputs['Subsurface Weight'].default_value=sub; b.inputs['Subsurface Radius'].default_value=(.02,.008,.005); b.inputs['Subsurface Scale'].default_value=1
    _m[name]=m; return m
def eye_mat(iris):
    k='eye%s'%(iris,)
    if k in _m: return _m[k]
    m=bpy.data.materials.new(k); m.use_nodes=True; N=m.node_tree.nodes; L=m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); tc=N.new('ShaderNodeTexCoord'); vm=N.new('ShaderNodeVectorMath'); vm.operation='NORMALIZE'; sp=N.new('ShaderNodeSeparateXYZ'); ma=N.new('ShaderNodeMath'); ma.operation='MULTIPLY'; ma.inputs[1].default_value=-1; r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements
    L.new(tc.outputs['Object'],vm.inputs[0]); L.new(vm.outputs[0],sp.inputs[0]); L.new(sp.outputs['Y'],ma.inputs[0]); L.new(ma.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color'])
    e[0].position=0; e[0].color=(.75,.70,.66,1); e[1].position=1; e[1].color=(.004,.004,.004,1)
    for p,c in((.855,(.78,.74,.70)),(.872,tuple(x*.25 for x in iris)),(.90,iris),(.955,tuple(min(1,x*1.9) for x in iris)),(.968,(.004,.004,.004))): q=e.new(p); q.color=(*c,1)
    b.inputs['Roughness'].default_value=.08; _m[k]=m; return m

def uniform(kind):
    f=flat; base=dict(skin=f('skin',(1,1,1),.55,colattr=True,bump=(260,.05)),dark=f('dark',(.015,.01,.01),.8),teeth=f('teeth',(.65,.6,.5),.4),leather=f('leather',(.10,.045,.018),.5,bump=(120,.15)),brass=f('brass',(.75,.5,.18),.3,.9),canvas=f('canvas',(.46,.36,.16),.9,bump=(300,.2)),red=f('red',(.65,.02,.015),.35),boots=f('boots',(.022,.018,.016),.42,bump=(60,.12)),tab=f('tab',(.45,.04,.03),.7),fur=f('fur',(.075,.088,.045),1.,bump=(150,1.)),scarf=f('scarf',(.30,.20,.15),.9,bump=(90,.2)),doppa=doppa())
    cloth=dict(tunic=((.105,.145,.034),(.078,.110,.030),(.040,.078,.018)),quilt=((.130,.140,.045),(.085,.105,.032),(.040,.078,.018)),german=((.085,.115,.130),(.070,.090,.105),(.045,.060,.070)),canada=((.190,.130,.045),(.165,.112,.040),(.085,.095,.032)),coat=((.13,.10,.075),(.06,.055,.055),(.1,.1,.1)),woman=((.09,.10,.15),(.05,.05,.06),(.1,.1,.1)),flight=((.135,.062,.024),(.105,.078,.040),(.1,.1,.1)),dress=((.10,.17,.33),(.05,.05,.06),(.1,.1,.1)),suit=((.028,.055,.150),(.022,.040,.100),(.1,.1,.1)))[kind]
    base['top']=f(kind+'top',cloth[0],.92,var=(3,.06)) if kind!='quilt' else quilt(cloth[0]); base['pants']=f(kind+'pants',cloth[1],.92,var=(3,.06)); base['helmet']=f(kind+'helmet',cloth[2],.34,.0,spec=.6); 
    if kind=='canada': base['tab']=f('ctab',(.085,.060,.022),.8); base['canvas']=f('cstrap',(.36,.32,.17),.9)
    if kind=='german': base['tab']=f('gtab',(.03,.05,.04),.8); base['canvas']=f('gstrap',(.03,.028,.025),.6)
    base['bottomcoat']=f(kind+'sk',cloth[1],.92,var=(9,.2)); return base
def quilt(c):
    if 'quilt!' in _m: return _m['quilt!']
    m=flat('quilt!',c,.92,var=(8,.15)); N=m.node_tree.nodes; L=m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); a=N.new('ShaderNodeAttribute'); a.attribute_name='q'; mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; mu.inputs[1].default_value=62; sn=N.new('ShaderNodeMath'); sn.operation='SINE'; ab=N.new('ShaderNodeMath'); ab.operation='ABSOLUTE'; pw=N.new('ShaderNodeMath'); pw.operation='POWER'; pw.inputs[1].default_value=.4; L.new(a.outputs['Fac'],mu.inputs[0]); L.new(mu.outputs[0],sn.inputs[0]); L.new(sn.outputs[0],ab.inputs[0]); L.new(ab.outputs[0],pw.inputs[0]); bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.9; bp.inputs['Distance'].default_value=.012; L.new(pw.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal']); return m
def doppa():
    if 'doppa' in _m: return _m['doppa']
    m=flat('doppa',(.012,.012,.016),.8); N=m.node_tree.nodes; L=m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); tc=N.new('ShaderNodeTexCoord'); w=N.new('ShaderNodeTexVoronoi'); w.inputs['Scale'].default_value=44; w.inputs['Randomness'].default_value=.15; r=N.new('ShaderNodeValToRGB'); e=r.color_ramp.elements; e[0].position=.30; e[0].color=(.62,.60,.54,1); e[1].position=.34; e[1].color=(.012,.012,.016,1); L.new(tc.outputs['Object'],w.inputs['Vector']); L.new(w.outputs[0],r.inputs[0]); L.new(r.outputs[0],b.inputs['Base Color']); return m
