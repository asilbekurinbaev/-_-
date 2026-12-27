import bpy
from mathutils import Vector
from props import *
rng=np.random.RandomState
def vnoise(p,sc,seed=0):
    from mathutils import noise
    return np.array([noise.noise(Vector((x*sc+seed*7.3,y*sc-seed*3.1,z*sc+seed))) for x,y,z in p])
def wallmat(name,plaster,brick,snow=0,k=.5):
    if name in _mm: return _mm[name]
    m=flat(name,plaster,.95); N=m.node_tree.nodes; L=m.node_tree.links; b=next(x for x in N if x.type=='BSDF_PRINCIPLED'); a=N.new('ShaderNodeAttribute'); a.attribute_name='rest'; s=N.new('ShaderNodeSeparateXYZ'); ad=N.new('ShaderNodeMath'); c=N.new('ShaderNodeCombineXYZ'); L.new(a.outputs['Vector'],s.inputs[0]); L.new(s.outputs[0],ad.inputs[0]); L.new(s.outputs[1],ad.inputs[1]); L.new(ad.outputs[0],c.inputs[0]); L.new(s.outputs[2],c.inputs[1])
    bk=N.new('ShaderNodeTexBrick'); bk.inputs['Scale'].default_value=1; bk.inputs['Brick Width'].default_value=.36; bk.inputs['Row Height'].default_value=.13; bk.inputs['Mortar Size'].default_value=.014; bk.inputs['Color1'].default_value=(*brick,1); bk.inputs['Color2'].default_value=(*[x*.55 for x in brick],1); bk.inputs['Mortar'].default_value=(.16,.13,.11,1); L.new(c.outputs[0],bk.inputs['Vector'])
    n1=N.new('ShaderNodeTexNoise'); n1.inputs['Scale'].default_value=.55; n1.inputs['Detail'].default_value=5; L.new(a.outputs['Vector'],n1.inputs['Vector']); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=k; r.color_ramp.elements[1].position=k+.02; L.new(n1.outputs[0],r.inputs[0])
    n2=N.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value=1.7; n2.inputs['Detail'].default_value=6; L.new(a.outputs['Vector'],n2.inputs['Vector']); pr=N.new('ShaderNodeValToRGB'); pr.color_ramp.elements[0].position=.3; pr.color_ramp.elements[1].position=.62; pr.color_ramp.elements[0].color=(*[x*.38 for x in plaster],1); pr.color_ramp.elements[1].color=(*plaster,1); L.new(n2.outputs[0],pr.inputs[0])
    mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(r.outputs[0],mx.inputs[0]); L.new(bk.outputs[0],mx.inputs[6]); L.new(pr.outputs[0],mx.inputs[7]); out=mx.outputs[2]
    bp=N.new('ShaderNodeBump'); bp.inputs['Strength'].default_value=.6; bp.inputs['Distance'].default_value=.03; h=N.new('ShaderNodeMix'); h.data_type='FLOAT'; L.new(r.outputs[0],h.inputs[0]); L.new(bk.outputs[1],h.inputs[2]); h.inputs[3].default_value=-1.; ng=N.new('ShaderNodeMath'); ng.operation='MULTIPLY'; ng.inputs[1].default_value=-1; L.new(h.outputs[0],ng.inputs[0]); L.new(ng.outputs[0],bp.inputs['Height']); L.new(bp.outputs[0],b.inputs['Normal'])
    if snow: out=snowmix(m,out,snow)
    L.new(out,b.inputs['Base Color']); _mm[name]=m; return m
_mm={}
def snowmix(m,out,amt):
    N=m.node_tree.nodes; L=m.node_tree.links; g=N.new('ShaderNodeNewGeometry'); s=N.new('ShaderNodeSeparateXYZ'); L.new(g.outputs['Normal'],s.inputs[0]); r=N.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].position=.45; r.color_ramp.elements[1].position=.7; r.color_ramp.elements[1].color=(amt,amt,amt,1); L.new(s.outputs[2],r.inputs[0]); mx=N.new('ShaderNodeMix'); mx.data_type='RGBA'; L.new(r.outputs[0],mx.inputs[0]); L.new(out,mx.inputs[6]); mx.inputs[7].default_value=(.62,.68,.78,1); return mx.outputs[2]
def snowify(m,amt=1):
    b=next(x for x in m.node_tree.nodes if x.type=='BSDF_PRINCIPLED'); i=b.inputs['Base Color']
    if i.links: o=i.links[0].from_socket
    else: q=m.node_tree.nodes.new('ShaderNodeRGB'); q.outputs[0].default_value=i.default_value; o=q.outputs[0]
    m.node_tree.links.new(snowmix(m,o,amt),i); return m
def wall(W,H,cell=.5,storey=3.4,seed=1,dmg=.5,holes=(),win=(3.2,1.3,1.8),door=None,top=None):
    """box runs (x0,x1,z0,z1) of a ruined facade"""
    r=rng(seed); nx,nz=int(W/cell),int(H/cell); x=(np.arange(nx)+.5)*cell-W/2; z=(np.arange(nz)+.5)*cell; X,Z=np.meshgrid(x,z); S=np.ones((nz,nx),bool)
    pw,ww,wh=win; wx=((X+W/2)%pw)-pw/2; wz=(Z%storey)-1.0; S&=~((np.abs(wx)<ww/2)&(wz>0)&(wz<wh))
    prof=np.interp(x,np.linspace(-W/2,W/2,9),r.uniform(0,1,9)); prof=prof*dmg*H*.55+np.repeat(r.uniform(0,dmg*1.6,nx//2+1),2)[:nx]
    if top is not None: prof=np.array([top(v) for v in x])+np.repeat(r.uniform(0,.8,nx//2+1),2)[:nx]
    S&=Z<(H-prof)[None]
    for hx,hz,hr in holes: S&=np.hypot(X-hx,(Z-hz))>hr*(1+.35*np.sin(5*np.arctan2(Z-hz,X-hx)+hx)+r.uniform(-.12,.12,X.shape))
    if door: S&=~((np.abs(X-door)<.8)&(Z<2.5))
    out=[]
    for j in range(nz):
        i=0
        while i<nx:
            if S[j,i]:
                k=i
                while k<nx and S[j,k]: k+=1
                out.append((i*cell-W/2,k*cell-W/2,j*cell,(j+1)*cell)); i=k
            else: i+=1
    return out,S
def facade(runs,y,t,axis='x',mi=0,off=0):
    it=[]
    for a,b,c,d in runs:
        ctr=((a+b)/2+off,y,(c+d)/2) if axis=='x' else (y,(a+b)/2+off,(c+d)/2); sz=(b-a,t,d-c+.002) if axis=='x' else (t,b-a,d-c+.002); it.append((*box(ctr,sz),mi))
    return it
def house(winter=False,glow=True,seed=3):
    """Pavlov's House: a four-storey brick block, 9 January Square"""
    W,Dp,H=32,11,14.2; w=wallmat('hw'+str(winter),(.46,.33,.19),(.30,.085,.045),.9 if winter else 0,.47); d=flat('hd',(.05,.04,.035),.95); g=flat('hg',(.9,.35,.08),.9,emit=(1,.33,.06),es=3.); tr=flat('trim',(.40,.33,.24),.9)
    top=lambda x: 5.5*np.exp(-((x-11)/3.2)**2)+2.2*np.exp(-((x+3)/2.2)**2)+3.6*np.exp(-((x+15)/2.5)**2)
    f,S=wall(W,H,.4,3.5,seed,0,[(4,7.5,1.5),(-9,10.4,1.2),(12.5,4.4,1.3),(-4.5,3.6,.8)],door=0,top=top); it=facade(f,0,.5)
    b,_=wall(W,H,.8,3.5,seed+1,.35); it+=facade(b,Dp,.5)
    for s,sd in((-1,5),(1,6)): q,_=wall(Dp,H,.8,3.5,sd,.35 if s<0 else .6); it+=facade(q,s*W/2,.5,'y',off=Dp/2)
    for i,z in enumerate((3.5,7.0,10.5)):
        for x in np.arange(-W/2+1,W/2,2.): 
            if rng(int(x*7+z*3)+99).uniform()>.16: it.append((*box((x,Dp/2,z),(2.0,Dp-.6,.22)),1))
    for x in np.arange(-W/2+6.4,W/2-3,6.4): it.append((*box((x,Dp/2,4.9),(.3,Dp-.6,9.8)),0))
    for z in(3.45,): 
        for a,bb in((-15.9,-5),(-3.4,11),(13.9,15.9)): it.append((*box(((a+bb)/2,-.30,z),(bb-a,.22,.22)),3))
    r=rng(seed+8)
    if glow:
        for x,z in((-6.2,4.6),(5.,1.6),(9.4,8.4)): it.append((*box((x,3.,z),(2.6,.1,2.4)),2))
    o=build('house',it,[w,d,g,tr],0,False); 
    # broken roof beams
    bt=[]
    for i in range(16):
        x=r.uniform(-14,14); a=np.array([x,r.uniform(1,9),H-2.2-top(x)*.8]); bt.append((*tube(a,a+[r.uniform(-2,2),r.uniform(-1,1),r.uniform(1.4,3.4)],.08,.06,6),0))
    build('beams',bt,[flat('burnt',(.025,.02,.018),.9)],0); return o
def ruin(x,y,W,H,seed,yaw=0,mat=None,cell=1.):
    a,_=wall(W,H,cell,3.6,seed,.85,win=(4,2,2)); it=facade(a,0,.7); b,_=wall(W*.6,H,cell,3.6,seed+7,1.,win=(4,2,2)); it+=facade(b,-W/2 if seed%2 else W/2,.7,'y',off=W*.3)
    o=build('ruin',it,[mat or flat('ruinm',(.13,.10,.085),.95,var=(.5,.4))],0,False); o.location=(x,y,0); o.rotation_euler=(0,0,yaw); return o
GR=None
def ground(col=(.17,.115,.07),size=140,n_=120,amp=.5,seed=1,flatr=6,craters=(),snow=0,near=None,mound=0):
    g=np.linspace(-1,1,n_); g=np.sign(g)*np.abs(g)**1.7*size/2; X,Y=np.meshgrid(g,g); p=np.stack([X.ravel(),Y.ravel(),0*X.ravel()],1); z=vnoise(p,.13,seed)*amp+vnoise(p,.7,seed+3)*amp*.22+vnoise(p,2.3,seed+5)*.05
    z*=ss(flatr*.4,flatr*1.6,np.hypot(p[:,0],p[:,1]))*.94+.06
    for cx,cy,cr in craters: d=np.hypot(p[:,0]-cx,p[:,1]-cy)/cr; z+=cr*(-.32*np.exp(-(d*1.5)**2)+.16*np.exp(-((d-1.05)/.28)**2))
    if mound: z+=mound*np.clip(1+p[:,1]/5.,0,1)**1.6*(p[:,1]<8)*(np.abs(p[:,0])<24)*(.7+.6*vnoise(p,.9,seed+9))
    p[:,2]=z; global GR; GR=(p.copy(),0); F=[[j*n_+i,j*n_+i+1,(j+1)*n_+i+1,(j+1)*n_+i] for j in range(n_-1) for i in range(n_-1)]
    m=flat('ground%s'%(col,),col,1.,var=(1.1,.42),bump=(5,.8)); 
    if snow: snowify(m,snow)
    return mesh_obj('ground',p,F,m,1)
def gzz(x,y):
    """exact height of the subdivided ground"""
    global BV
    o=bpy.context.scene.objects.get('ground')
    if o is None: return 0
    if BV is None or BV[0]!=o.name_full+str(id(GR)): 
        from mathutils.bvhtree import BVHTree
        BV=(o.name_full+str(id(GR)),BVHTree.FromObject(o,bpy.context.evaluated_depsgraph_get()))
    h=BV[1].ray_cast(Vector((x-o.location.x,y-o.location.y,50)),Vector((0,0,-1)))[0]; return h.z+o.location.z if h else 0
BV=None
def rubble(n_,area,seed=1,sz=(.08,.5),mats=None,hole=None,pile=None,snow=0):
    r=rng(seed); it=[]; n_=max(n_,1)
    for i in range(n_):
        x=r.uniform(area[0],area[1]); y=r.uniform(area[2],area[3])
        if hole and hole(x,y): continue
        s=sz[0]+(sz[1]-sz[0])*r.uniform()**3; q=ax(n(r.normal(size=3)),r.uniform(0,6)); z=s*.08+gzz(x,y)+(pile(x,y) if pile else 0); v,f=box((x,y,z),(s,s*r.uniform(.5,1),s*r.uniform(.35,.8)),q); v+=r.uniform(-.13,.13,v.shape)*s; it.append((v,f,r.randint(3)))
    ms=[flat('rb1',(.23,.075,.045),.95,var=(3,.3)),flat('rb2',(.21,.17,.135),.95,var=(3,.3)),flat('rb3',(.075,.06,.052),.95)]
    if snow and 'rbs' not in _mm: _mm['rbs']=1; [snowify(m,snow) for m in ms]
    return build('rubble',it,ms,0,False)
def tree(x,y,h=6,seed=1):
    r=rng(seed); it=[]; p=np.zeros(3); d=np.array([0,0,1.]); 
    for i in range(6):
        q=p+n(d+r.uniform(-.12,.12,3))*h/6; it.append((*tube(p,q,.24*(1-i/7),.24*(1-(i+1)/7),8),0))
        if i>2: a=r.uniform(0,6.3); it.append((*tube(q,q+np.array([cos(a),sin(a),r.uniform(.3,1)])*h*.13,.06,.015,5),0))
        p=q
    o=build('tree',it,[flat('burnt',(.025,.02,.018),.9)],0); o.location=(x,y,-.1); return o
def sandbags(c,n_,rows,yaw=0,seed=1):
    r=rng(seed); it=[]; Y=euler(yaw)
    for j in range(rows):
        for i in range(n_-(j%2)):
            m=12; th=np.linspace(0,2*pi,m,endpoint=False); secs=[]
            for u in(-1,-.93,-.6,0,.6,.93,1): w=(1-abs(u)**3.2)**.5*.97+.05; secs.append(np.stack([np.full(m,u*.27),np.cos(th)*.15*w,np.sin(th)*.085*w],1))
            v,f=loft(secs); v=v@ax(UP,r.uniform(-.12,.12)).T+[(i-(n_-1)/2+(j%2)*.5)*.50,r.uniform(-.03,.03),.075+j*.145]; it.append((v@Y.T+np.array(c),f,0))
    return build('bags',it,[flat('sack',(.27,.215,.125),.95,bump=(160,.3),var=(4,.25),fold=.35)],0)
def wire(x0,x1,y,seed=1):
    it=[]; r=rng(seed)
    for x in np.arange(x0,x1+.1,2.): it+=[(*tube((x-.35,y,0),(x+.35,y,1.05),.035,.035,6),1),(*tube((x+.35,y,0),(x-.35,y,1.05),.035,.035,6),1)]
    P=[]; N_=int((x1-x0)*18)
    for i in range(N_+1): a=i*2*pi/18*1.0; P.append(np.array([x0+(x1-x0)*i/N_+.12*cos(a*3),y+.42*cos(a),.55+.42*sin(a)]))
    for a,b in zip(P,P[1:]): it.append((*tube(a,b,.009,.009,4),0))
    for i in range(0,N_,3): d=r.normal(size=3)*.045; it.append((*tube(P[i]-d,P[i]+d,.006,.001,3),0))
    return build('wire',it,[flat('wirem',(.11,.09,.08),.45,.8),flat('stake',(.10,.06,.035),.95)],0)
def room(winter=False,wx=0.,ww=1.25,sill=1.0,wh=1.45,W=6,Dp=5,H=3.1):
    """interior behind a street window. wall on y=0, outside is -Y"""
    w=wallmat('rw',(.34,.26,.17),(.26,.075,.04),0,.50); fl=flat('floor',(.10,.07,.045),.9,var=(2,.4),bump=(8,.4)); it=[]
    r=rng(4); jag=lambda: r.uniform(-.0,.14)
    it+=[(*box((wx-ww/2-(W/2+wx-ww/2)/2,0,H/2),((W/2+wx-ww/2),.45,H)),0),(*box((wx+ww/2+(W/2-wx-ww/2)/2,0,H/2),((W/2-wx-ww/2),.45,H)),0),(*box((wx,0,sill/2),(ww,.45,sill)),0),(*box((wx,0,(sill+wh+H)/2),(ww,.45,H-sill-wh)),0)]
    it+=[(*box((-W/2,Dp/2,H/2),(.3,Dp,H)),0),(*box((W/2,Dp/2,H/2),(.3,Dp,H)),0),(*box((0,Dp,H/2),(W,.3,H)),0),(*box((0,Dp/2,-.1),(W,Dp+.4,.2)),1),(*box((-1.2,Dp/2,H+.1),(W-2.4,Dp,.2)),1)]
    for i in range(10): s=1 if i%2 else -1; it.append((*box((wx+s*(ww/2+.02+jag()*.2),-.0,sill+.15*i),(.16+jag(),.47,.13)),0))
    build('room',it,[w,fl],0,False); rubble(70,(-W/2+.2,W/2-.2,.3,Dp-.3),5,(.04,.22)); return
def flame_glow(p,e=300,col=(1,.42,.12),size=.6):
    l=bpy.data.lights.new('fl','POINT'); l.energy=e; l.color=col; l.shadow_soft_size=size; o=bpy.data.objects.new('fl',l); o.location=p; bpy.context.scene.collection.objects.link(o); return o
def sun(rot,e,col,ang=.06):
    l=bpy.data.lights.new('sun','SUN'); l.energy=e; l.color=col; l.angle=ang; o=bpy.data.objects.new('sun',l); o.rotation_euler=[radians(x) for x in rot]; bpy.context.scene.collection.objects.link(o); return o
def world(col,e=1.):
    S=bpy.context.scene; w=bpy.data.worlds.new('w'); S.world=w; w.use_nodes=True; b=w.node_tree.nodes['Background']; b.inputs[0].default_value=(*col,1); b.inputs[1].default_value=e
