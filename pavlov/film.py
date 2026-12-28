"""python film.py OUTDIR SHOT[,SHOT] [every_nth | f=0.5]"""
import sys,os,json,time; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from world import *; from mocap import Clip; import world as WW
import human
FPS=24; BAR=60/108*4; S=bpy.context.scene
# ---------------------------------------------------------------- cast
ASIAN={'macrodetails/asian-male-young':.36,'macrodetails/caucasian-male-young':.44,'macrodetails/asian-male-old':.10,'macrodetails/caucasian-male-old':.10,'macrodetails/universal-male-young-averagemuscle-averageweight':.7,'macrodetails/universal-male-young-maxmuscle-averageweight':.3}
def kam(winter=False,hat=None,**k): 
    return Human('kam',macro=ASIAN,face={'chin/chin-width-incr':.45,'chin/chin-prominent-incr':.4,'chin/chin-height-incr':.35,'nose/nose-hump-incr':.35,'nose/nose-scale-vert-incr':.3,'head/head-rectangular':.45,'*eyes/#-eye-height2-incr':.9,'cheek/l-cheek-bones-incr':.5,'cheek/r-cheek-bones-incr':.5},mats=uniform('quilt' if winter else 'tunic'),outfit='quilt' if winter else 'tunic',hat=hat or('ushanka' if winter else 'helmet'),skin=(.62,.29,.175),iris=(.26,.115,.030),stubble=.16+.1*winter,dirt=.15,brow=(.012,.008,.006),**k)
def pavlov(winter=False,**k): return Human('pav',face={'chin/chin-prominent-incr':.4,'nose/nose-scale-horiz-incr':.4,'head/head-rectangular':.35},mats=uniform('tunic'),hat='helmet',iris=(.10,.26,.42),stubble=.15,brow=(.06,.03,.015),hair=(.07,.035,.015),**k)
VAR=[({'head/head-round':.6,'nose/nose-volume-incr':.5},(.60,.35,.24),(.14,.30,.24),True),({'head/head-rectangular':.6,'chin/chin-height-incr':.5},(.63,.38,.27),(.12,.28,.46),False),({'head/head-triangular':.5,'nose/nose-hump-incr':.6},(.55,.31,.19),(.22,.10,.03),True),({'head/head-oval':.6,'mouth/mouth-scale-horiz-incr':.6},(.64,.40,.29),(.12,.30,.42),False)]
def sold(i,kind='tunic',hat=None,lod=1):
    f,sk,ir,m=VAR[i%4]; return Human('s%d%s'%(i,kind[0]),face=f,mats=uniform(kind),outfit=kind if kind!='german' else 'tunic',hat=hat or {'tunic':'helmet','quilt':'ushanka','german':'stahl'}[kind],skin=sk,iris=ir,mous=m and kind!='german',lod=lod,scale=.97+.02*(i%4),brow=(.05,.028,.015))
# ---------------------------------------------------------------- looks
EMB=dict(k='ember',n=170,v=(.5,.25,.55),s=.011,c=(6,2.2,.5),a=1.,box=5.); ASH=dict(k='ash',n=120,v=(.4,.2,-.25),s=.013,c=(.10,.085,.075),a=.8,box=5.); SNOW=dict(k='snow',n=900,v=(.9,-.4,-1.15),s=.016,c=(.75,.82,.95),a=.85,box=7.)
DEB=dict(n=26,v=(1.6,.5,-1.5),s=.085,box=5.5)
LOOK=dict(
 dusk=dict(skyh=.45,hor=(1.35,.50,.15),zen=(.10,.045,.060),ccol=(.42,.17,.07),cloud=.45,sun=(.30,1,.13),scol=(1.7,.80,.28),sp=8,fog=.0095,fcol=(.55,.235,.11),air=[EMB,ASH],deb=DEB,sat=1.15,exp=1.0),
 red=dict(skyh=.36,hor=(1.40,.42,.12),zen=(.34,.016,.050),ccol=(.62,.10,.08),cloud=.4,sun=(.30,1,.12),scol=(1.7,.65,.2),sp=8,fog=.0095,fcol=(.55,.165,.095),air=[EMB,ASH],deb=DEB,sat=1.15,exp=1.0),
 night=dict(hor=(.42,.20,.52),zen=(.030,.030,.13),ccol=(.20,.12,.34),cloud=.45,sun=(.34,1,.42),scol=(.55,.5,1.),sp=20,disc=True,fog=.012,fcol=(.17,.105,.30),air=[ASH],exp=1.35,sat=1.2),
 dawn=dict(hor=(1.30,.55,.30),zen=(.17,.085,.26),ccol=(.75,.28,.30),cloud=.45,sun=(.30,1,.12),scol=(1.7,.8,.35),sp=9,fog=.0095,fcol=(.66,.28,.24),air=[ASH],deb=dict(DEB,n=14),sat=1.18,exp=1.1),
 winter=dict(hor=(.80,.78,1.05),zen=(.10,.14,.40),ccol=(.50,.50,.78),cloud=.6,fog=.020,fcol=(.48,.50,.80),air=[SNOW],deb=dict(DEB,n=14),sat=1.15,exp=1.08),
 sunrise=dict(hor=(1.55,.80,.34),zen=(.16,.18,.46),ccol=(1.05,.50,.40),cloud=.45,sun=(.06,1,.13),scol=(2.0,1.05,.42),sp=8,disc=True,fog=.012,fcol=(.95,.55,.40),air=[dict(SNOW,n=260,a=.7)],sat=1.18,exp=1.08),
 room=dict(hor=(1.4,.62,.20),zen=(.35,.12,.12),ccol=(.7,.3,.2),cloud=.4,fog=.006,fcol=(.6,.30,.12),air=[dict(k='dust',n=130,v=(.05,.03,.03),s=.006,c=(1.1,.75,.4),a=.45,box=2.5)],sat=1.18,exp=1.2),
 cellar=dict(hor=(.05,.035,.05),zen=(.02,.015,.03),ccol=(0,0,0),cloud=0,fog=.01,fcol=(.05,.03,.05),air=[dict(k='dust',n=130,v=(.03,.02,.02),s=.005,c=(1.,.6,.25),a=.4,box=2.5)],exp=1.3,sat=1.18),
 garden=dict(hor=(1.05,.85,.55),zen=(.10,.36,.80),ccol=(1.25,.95,.70),cloud=.45,sun=(.45,1,.22),scol=(1.7,1.1,.5),sp=8,disc=True,fog=.007,fcol=(.75,.68,.50),air=[dict(k='petal',n=60,v=(.35,-.1,-.3),s=.012,c=(1.,.72,.70),a=.8,box=4)],sat=1.18,exp=1.1))
RIM=dict(dusk=((1,.80,.42),3.2),red=((1,.74,.42),3.4),night=((.62,.70,1),1.7),dawn=((1,.76,.50),2.8),winter=((.85,.92,1),1.8),sunrise=((1,.80,.50),2.8),room=((1,.74,.38),1.9),cellar=((1,.62,.28),1.0),garden=((1,.88,.58),2.2)); RDIR=dict(dusk=(.5,.62,.56),red=(.6,.6,.5),night=(.55,.65,.5),dawn=(.5,.65,.56),room=(.5,.75,.42),cellar=(-.3,.8,.5))
NORIM=('ground','hw','rw','cw','cfl','floor','ruinm','rb','hd','hg','trim','clay','roof','leaf','blossom','grass','mount','trunk','lampg','sky','eye','teeth','btuft')
def light(k,key=1.,az=0):
    if k in('dusk','red'): world((.42,.27,.24),.62); sun((68,0,155+az),7.0*key,(1,.60,.24)); sun((56,0,-38+az),2.9*key,(1,.74,.48),.12)
    if k=='night': world((.24,.20,.58),.55); sun((55,0,160+az),4.2*key,(.55,.60,1)); sun((58,0,-40+az),1.5*key,(.62,.56,1),.15)
    if k=='dawn': world((.46,.34,.46),.62); sun((74,0,160+az),6*key,(1,.62,.34)); sun((55,0,-40+az),2.5*key,(1,.78,.60),.15)
    if k=='winter': world((.52,.58,.90),.75); sun((50,0,-35+az),2.8*key,(.95,.95,1),.15); sun((70,0,160+az),3.*key,(.75,.82,1),.2)
    if k=='sunrise': world((.50,.44,.70),.6); sun((74,0,175+az),7*key,(1,.66,.32)); sun((55,0,-35+az),2.6*key,(1,.84,.66),.15)
    if k=='garden': world((.55,.62,.88),.55); sun((66,0,150+az),7.*key,(1,.76,.42)); sun((54,0,-32+az),4.6*key,(1,.90,.76),.12)
def toonify(look):
    """clean cartoon shading: no surface noise, soft colour fields and a bright painted rim on people and props"""
    col,es=RIM[look]; dr=n(RDIR.get(look,(.4,.65,.6)))
    for m in bpy.data.materials:
        if not m.use_nodes: continue
        N=m.node_tree.nodes; L=m.node_tree.links; b=next((x for x in N if x.type=='BSDF_PRINCIPLED'),None)
        if b is None or 'rimmed' in m: continue
        m['rimmed']=1; quilted=m.name.startswith('quilt!')
        if not quilted: [L.remove(q) for q in list(b.inputs['Normal'].links)]
        for x in N:
            if x.type=='TEX_NOISE': x.inputs['Detail'].default_value=min(x.inputs['Detail'].default_value,.6)
        if m.name.startswith(NORIM) or b.inputs['Emission Strength'].default_value>0 and b.inputs['Emission Color'].default_value[0]<.999: continue
        lw=N.new('ShaderNodeLayerWeight'); lw.inputs[0].default_value=.5; r=N.new('ShaderNodeMapRange'); r.interpolation_type='SMOOTHSTEP'; r.inputs[1].default_value=.60; r.inputs[2].default_value=.80; L.new(lw.outputs['Facing'],r.inputs[0])
        g=N.new('ShaderNodeNewGeometry'); d=N.new('ShaderNodeVectorMath'); d.operation='DOT_PRODUCT'; d.inputs[1].default_value=dr; L.new(g.outputs['Normal'],d.inputs[0]); r2=N.new('ShaderNodeMapRange'); r2.interpolation_type='SMOOTHSTEP'; r2.inputs[1].default_value=.02; r2.inputs[2].default_value=.40; L.new(d.outputs['Value'],r2.inputs[0])
        mu=N.new('ShaderNodeMath'); mu.operation='MULTIPLY'; L.new(r.outputs[0],mu.inputs[0]); L.new(r2.outputs[0],mu.inputs[1]); mb=N.new('ShaderNodeMath'); mb.operation='MULTIPLY'; mb.inputs[1].default_value=es*(1.5 if m.name.startswith('skin') else .06 if m.name.startswith(('panzer','sack','crate','wrap','wood','fur','mine')) else .18 if m.name.startswith(('ptop','pbelly','pmetal','pwood','bomb')) else .25 if b.inputs['Metallic'].default_value>.4 else 1); L.new(mu.outputs[0],mb.inputs[0]); L.new(mb.outputs[0],b.inputs['Emission Strength']); b.inputs['Emission Color'].default_value=(*col,1)
        if m.name.startswith('skin'): L.new(b.inputs['Base Color'].links[0].from_socket,b.inputs['Emission Color'])
# ---------------------------------------------------------------- fx (sprites resolved in post)
FX=[]
def smoke(p,t,seed=0,n_=14,rise=9,wind=(2.5,.6),s0=.7,s1=3.2,life=7.,c=(.10,.08,.075),a=.55):
    r=rng(seed)
    for i in range(n_):
        o=r.uniform(); g=(t/life+i/n_+o*.03)%1; j=r.normal(size=3)*.35; q=np.array(p)+np.array([wind[0]*g**1.4,wind[1]*g,rise*g**.85])+j*(.4+g*2)*s0; FX.append(dict(k='smoke',p=q.tolist(),s=float(s0+(s1-s0)*g),a=float(a*min(1,g*7)*(1-g)**.8),c=c,i=int(r.randint(8)),r=float(o*6+g*1.2)))
def fire(p,t,seed=0,s=.6,n_=9,h=1.6,k=1.):
    r=rng(seed+500); FX.append(dict(k='glow',p=[p[0],p[1],p[2]+h*.35],s=s*4.2,a=.28*k*(1+.15*sin(t*17+seed)),c=(1.5,.5,.12)))
    for i in range(n_):
        o=r.uniform(); g=(t/(.55+.35*r.uniform())+o)%1; q=np.array(p)+[r.normal()*s*.45*(1-g*.6),r.normal()*s*.3,h*g]; FX.append(dict(k='fire',p=q.tolist(),s=float(s*(1.05-.75*g)),a=float(k*min(1,g*6)*(1-g)**.7),c=(2.6*(1-g*.2),1.05*(1-g*.65),.22*(1-g*.8)),i=int(r.randint(8)),r=float(o*6+t*2)))
def boom(p,t,t0,s=1.,seed=0,snow=False):
    u=t-t0
    if u<0 or u>4: return 0
    r=rng(seed+900); p=np.array(p,float)
    if u<.35: FX.append(dict(k='glow',p=(p+[0,0,s]).tolist(),s=8*s,a=float((1-u/.35)**1.5*1.6),c=(3.4,1.8,.7)))
    for i in range(16):
        d=n(r.normal(size=3)*[1,1,.7]+[0,0,.7]); q=p+d*s*2.6*(1-np.exp(-u*5))*r.uniform(.3,1); g=u/.65
        if g<1: FX.append(dict(k='fire',p=q.tolist(),s=float(s*(.7+1.1*g)),a=float((1-g)**1.2*1.2),c=(3.4,1.4*(1-g*.5),.35*(1-g)),i=i%8,r=float(i+u)))
        q2=p+d*s*3.4*(1-np.exp(-u*3))*r.uniform(.3,1)+[u*.8,0,u*s*.8]; FX.append(dict(k='smoke',p=q2.tolist(),s=float(s*(.7+1.5*(1-np.exp(-u*2)))),a=float(.75*min(1,u*7)*max(0,1-u/3.4)),c=(.34,.36,.40) if snow else (.13,.095,.075),i=(i+3)%8,r=float(i*2+u*.4)))
    for i in range(34):
        d=n(r.normal(size=3)*[1,1,.6]+[0,0,1.1])*r.uniform(5,13)*s**.5; f=lambda w:p+d*w-np.array([0,0,4.9])*w*w; 
        if f(u)[2]>-.2 and u<1.3: FX.append(dict(k='line',p=f(u).tolist(),p2=f(max(0,u-.045)).tolist(),s=.018*s,a=float(1-u/1.3),c=(4,1.6,.4)))
        d2=n(r.normal(size=3)*[1,1,.5]+[0,0,1.3])*r.uniform(3,9)*s**.5; q=p+d2*u-np.array([0,0,4.9])*u*u
        if q[2]>0: FX.append(dict(k='smoke',p=q.tolist(),s=float(.10*s*r.uniform(.4,1.6)),a=1.,c=(.05,.04,.035),i=i%8,r=float(u*9+i)))
    return max(0,1-u/.3)
def tracer(a,b,t,t0,sp=90,c=(5,2.2,.6),s=.012):
    a,b=np.array(a,float),np.array(b,float); L=np.linalg.norm(b-a); u=(t-t0)*sp
    if 0<u<L+4: d=(b-a)/L; FX.append(dict(k='line',p=(a+d*min(u,L)).tolist(),p2=(a+d*max(0,min(u-3.5,L))).tolist(),s=s,a=1.,c=c))
def tracers(t,seed,n_,A,B,rate=1.6,**k):
    r=rng(seed)
    for i in range(n_): a=[r.uniform(*q) for q in A]; b=[r.uniform(*q) for q in B]; tracer(a,b,(t+r.uniform(0,rate))%rate,0,**k)
def muzzle(o,y,u,s=1.):
    """flash at the muzzle of weapon object, u seconds after the shot"""
    if not 0<=u<1.2: return 0
    p=np.array(o.matrix_world@Vector((0,y,.045))); d=n(np.array(o.matrix_world@Vector((0,y-1,.045)))-p)
    if u<.11:
        k=1-u/.11; FX.append(dict(k='glow',p=(p+d*.1).tolist(),s=1.0*s,a=.6*k,c=(3.2,1.6,.6)))
        for i in range(6): FX.append(dict(k='fire',p=(p+d*(.07+i*.11)*s).tolist(),s=.19*s*(1-i*.11),a=1.5*k,c=(4,2.2,.8),i=i,r=i*1.3+u*30))
        for sg in(-1,1): 
            sd=np.cross(d,UP)*sg; [FX.append(dict(k='fire',p=(p+sd*(.08+j*.09)*s).tolist(),s=.10*s,a=1.2*k,c=(4,2,.7),i=j,r=j+u*20)) for j in range(3)]
    for i in range(5): FX.append(dict(k='smoke',p=(p+d*(.2+i*.16+u*.5)*s+UP*u*.25).tolist(),s=float((.10+.30*u+.03*i)*s),a=float(.34*max(0,1-u/1.2)*min(1,u*14)),c=(.42,.38,.34),i=i,r=i+u))
    return max(0,1-u/.09)
# ---------------------------------------------------------------- camera
CAM=None
def cam(p,t,fov=38,shake=0.,tt=0,roll=0):
    global CAM
    if CAM is None or CAM.name not in S.objects: c=bpy.data.cameras.new('c'); c.sensor_fit='VERTICAL'; c.sensor_height=36; c.clip_end=600; c.clip_start=.03; CAM=bpy.data.objects.new('c',c); S.collection.objects.link(CAM); S.camera=CAM
    p=np.array(p,float); t=np.array(t,float); q=lambda s: np.array([sin(tt*a+s)*.6+sin(tt*b+s*2)*.4 for a,b in((7.1,13.3),(8.3,17.9),(9.7,15.1))]); idle=np.array([sin(tt*.9),sin(tt*.7+1),sin(tt*1.1+2)])*.004
    p=p+q(1)*shake*.35+idle; t=t+q(4)*shake; CAM.location=p; CAM.matrix_world=Matrix.Translation(p)@((Vector(t)-Vector(p)).to_track_quat('-Z','Y').to_matrix().to_4x4())@Matrix.Rotation(radians(roll),4,'Z'); CAM.data.lens=18/np.tan(radians(fov/2))
E=lambda u: u*u*(3-2*u)
lerp=lambda a,b,u: np.array(a,float)+(np.array(b,float)-np.array(a,float))*u
GRIM={'downL':.35,'downR':.35,'wideL':.7,'wideR':.7}; FIERCE={'downL':.75,'downR':.75,'grit':.7,'wideL':.3,'wideR':.3}
def blink(t,at=(1.1,)): 
    k=max([max(0,1-abs(t-a)/.09) for a in at]); return {'blinkL':k,'blinkR':k} if k>0 else {}
def breathe(t,s=1.): return sin(t*2.1)*.9*s
# weapon carried across the chest
def port(H,W,**k): 
    b=breathe(k.pop('t',0)); aim(H,W,(.62,-.12,.66),(-.13,-.27,1.10+b*.003),-.44,**k)
def stand(H,W,root,yaw=0,lean=4,x=-.34,y=-.20,gh=1.13,**k):
    """anti-tank rifle standing on its butt beside him, right hand round the barrel"""
    k_=H.scale; y3=-n([sin(radians(lean))*.6,sin(radians(lean)),1]); xx=n(np.cross(y3,[0,1.,0])); zz=np.cross(xx,y3); M=np.stack([xx,y3,zz],1)  # barrel (-Y) points up
    o=np.array([x*k_,y*k_,.41]); g=o+M@np.array([0,-(gh*k_-.41),.045]); p,d,nn=grip(H,'r',((.25,-.95,.10),(-.95,-.25,0)),g)
    H.pose(root=root,yaw=yaw,rh=dict(p=p,d=d,n=nn,pole=(-1,.6,-.7),raw=True),rc=(.7,.85,.9,.9,.9),**k)
    Y=euler(yaw); m=np.eye(4); m[:3,:3]=Y@M; m[:3,3]=Y@o+np.array(root); W.matrix_world=Matrix(m.tolist())
SHOTS={}
def shot(f): SHOTS[f.__name__]=f; return f
HS=[0]
_house=house
def house(*a,**k): HS[0]=1; return _house(*a,**k)
gz=gzz
def fill(p,e=22,c=(1,.80,.70)): return flame_glow(p,e,c,.5)
def square(winter=False,seed=1,nr=1100,ruins=True):
    ground((.17,.115,.07) if not winter else (.15,.12,.10),amp=.45,seed=seed,craters=[(6,-9,2.2),(-8,-14,2.8),(3,-22,2.4),(-3,-6.5,1.4)],snow=.93 if winter else 0,mound=1.1*HS[0])
    rubble(nr,(-20,20,-26,-.6),seed,(.06,.55),snow=.9 if winter else 0,pile=None)
    if ruins:
        m=flat('ruinm',(.13,.10,.085),.95,var=(.5,.4)); 
        if winter and 'rs' not in human._m: human._m['rs']=1; snowify(m,.8)
        for i,(x,y,w,h,a) in enumerate([(-34,16,16,13,.3),(32,20,18,16,-.2),(-52,40,22,20,.1),(8,52,26,18,0),(50,46,20,22,.2),(-22,64,24,24,0),(30,75,30,26,.1)]): ruin(x,y,w,h,i+3,a,m)
def fires(t,L,sm=True):
    for i,(x,y,z,s) in enumerate(L): 
        fire((x,y,z),t,i*3,s,9,s*2.6)
        if sm: smoke((x,y,z+s*2),t,i*5+1,14,13*s**.4,(5,1),s*1.1,s*4.6)
def bigsmoke(t,L,c=(.075,.055,.055),a=.6):
    for i,(x,y,z,s) in enumerate(L): smoke((x,y,z),t+i*2.3,40+i,16,20*s,(10*s,0),2.2*s,8*s,11.,c,a)

# ================================================================ SHOTS
@shot
def s01():
    house(); square(); light('dusk'); flame_glow((-6,-1.5,5),900); L=flame_glow((5,-2,2),700); D=1
    def f(t,u):
        cam(lerp((-4,-41,1.5),(-1.0,-33,2.0),E(u)),lerp((0,0,9.6),(0,0,8.6),u),58,.05,t); fires(t,[(-6.2,-.6,4.6,1.),(5,-.6,1.5,.9),(9.4,-.5,8.3,.8),(-12,-8,.2,.5)]); bigsmoke(t,[(-14,14,8,1.),(13,12,11,1.1),(34,40,14,1.6)]); tracers(t,1,7,[(-40,-30),(-10,-4),(1,3)],[(-6,14),(-1,0),(3,12)]); boom((-10,-11,0),t,.55,1.1,1); boom((11,5,13.5),t,1.35,1.3,2)
    return 1,'dusk',f
@shot
def s02():
    house(); square(ruins=False); light('dusk'); K=kam(); W=ptrd(); G0=gz(0,-15)-.02; fill((.9,-17.6,1.7),38)
    def f(t,u):
        port(K,W,root=(0,-15,G0),yaw=-6,t=t,chest=(-6,-2+breathe(t)*.4,0),head=(3-4*E(u),2,0),lf=dict(p=(.17,-.06,.075),pole=(.3,-1,0)),rf=dict(p=(-.17,.10,.075),pole=(-.3,-1,0)),hips=(0,0,-.02),expr={**GRIM,**blink(t,(.5,))},gaze=(0,0))
        cam(lerp((.5,-19.6,1.05),(.22,-18.7,1.18),E(u)),lerp((0,-15,1.22),(0,-15,1.20),u),40,.012,t); fires(t,[(-6.2,-.6,4.6,1.),(5,-.6,1.5,.9),(4.2,-9,.2,.45)]); bigsmoke(t,[(-10,14,8,1.),(12,12,10,1.1)]); tracers(t,3,5,[(-20,-16),(-12,-6),(2,5)],[(16,20),(-10,-3),(2,7)],1.1); boom((-7,-7,0),t,.9,.9,4)
    return 1,'dusk',f
def tanks(n_=3):
    T=[tank()]
    for i in range(n_-1): T.append(tank())
    return T
@shot
def s03():
    square(seed=2,nr=300); light('dusk'); T=tanks(3); G=[sold(i,'german',lod=0) for i in range(4)]; M=[mp40() if i%2 else mosin() for i in range(4)]; C=Clip('16_35'); 
    pos=[(1.0,14,0),(-5.6,20,.0),(7.0,22,0)]; gp=[(-1.9,11.5,.1),(3.9,12.5,.6),(-3.0,14,.35),(5.2,15,.8)]
    def f(t,u):
        d=t*1.7
        for i,(h,tu) in enumerate(T): x,y,z=pos[i]; h.location=(x,y-d,gz(x,y-d)+.02+.03*sin(t*9+i*2)); h.rotation_euler=(radians(.9*sin(t*7.3+i)),radians(.5*sin(t*6+i)),.05*(i-1)); tu.rotation_euler=(0,0,.25*sin(t*.9+i*2)-.1); [smoke((x+.8,y+2.9-d,.6),t*2,i*9+7,7,1.6,(.5,1.5),.3,1.,3.,(.2,.15,.12),.35)]
        for i,H in enumerate(G):
            x,y,o=gp[i]; k=C.play(H,(t*.9+o)%1.2+.1,travel=False,root=(x,y-t*2.2,gz(x,y-t*2.2)-.02),yaw=0,arms=False,lean=10); aim(H,M[i],(.45,-1,-.2),(-.17,-.24,1.10),-.25,**k)
        cam(lerp((-.6,-1.2,.75),(-.3,-.4,.8),u),lerp((.6,12,2.0),(.5,10,1.75),u),46,.05,t); bigsmoke(t,[(-14,40,3,1.),(13,44,3,1.1),(0,60,3,1.4)]); boom((-4.6,9,0),t,.35,.9,7); boom((6.0,17,0),t,1.4,1.2,8); 
        if 1.0<=t<1.12: FX.append(dict(k='glow',p=[1.0,14-d-3.9,2.1],s=1.8,a=.7*(1-(t-1.)/.12),c=(3.4,1.8,.7))); 
        [FX.append(dict(k='fire',p=[1.0+.15*sin(i),14-d-3.8-i*.25,2.1],s=.55-.05*i,a=1.4*(1-(t-1.)/.16),c=(4,2,.7),i=i,r=i)) for i in range(5) if 1.0<=t<1.16]
    return 1,'dusk',f
@shot
def s04():
    square(seed=2,nr=300); light('red',.9); K=kam(); G0=gz(0,-15)-.02; fill((.7,-16.7,1.55),20)
    def f(t,u):
        K.pose(root=(0,-15,G0),yaw=-4,chest=(-4,-2+breathe(t)*.5,0),head=(4*(1-u),4-3*E(u),2),expr={**GRIM,**blink(t,(.75,))},gaze=(0,-2))
        cam(lerp((.30,-17.15,1.50),(.12,-16.62,1.545),E(u)),(0.0,-15,1.565),31,.006,t); fires(t,[(-3.6,-8,.3,.8),(5.4,-4,.3,1.)]); bigsmoke(t,[(-8,14,8,1.),(9,12,10,1.1)]); boom((3.0,-5,0),t,.9,1.0,9)
    return 1,'red',f
@shot
def s05():
    house(glow=False); square(seed=5); light('night',1.5); flame_glow((6,-16,4),1100,(1,.5,.2),.8); P=[pavlov(),sold(1),sold(2),sold(3)]; W=[ppsh(),mosin(),ppsh(),mosin()]; C=Clip('16_35'); q=[(.75,1.6,0),(-1.2,.3,.35),(-.15,-.9,.75),(1.15,-2.3,.15)]
    def f(t,u):
        for i,H in enumerate(P):
            x,y,o=q[i]; k=C.play(H,(t*.95+o)%1.2+.1,travel=False,root=(-1+x+t*.3,-14.4+y+t*2.5,gz(-1+x+t*.3,-14.4+y+t*2.5)-.02),yaw=180-8,arms=False,lean=20,crouch=.16,head=(12*sin(t*2+i),-2,0)); aim(H,W[i],(.5,-1,-.25),(-.17,-.26,1.0),-.26 if i%2==0 else -.38,**k)
        cam(lerp((-1.6,-22.6,.9),(-1.0,-20.6,1.15),u),lerp((.25,-12,1.0),(.35,-9,1.0),u),42,.035,t); bigsmoke(t,[(-14,14,8,1.),(13,12,11,1.1)],(.03,.035,.055),.5); boom((22,40,5),t,.5,2.2,3); boom((-30,44,5),t,1.5,2.4,5)
        FL=max(0,1-abs(t-.55)/.12); 
    return 1,'night',f
def cellar(door=False):
    w=wallmat('cw',(.24,.19,.14),(.22,.07,.04),0,.6); fl=flat('cfl',(.09,.07,.05),.95,var=(2,.4),bump=(8,.4)); it=[(*box((0,3.2,1.4),(7,.3,2.8)),0),(*box((-3.2,0,1.4),(.3,7,2.8)),0),(*box((3.2,0,1.4),(.3,7,2.8)),0),(*box((0,0,-.1),(7,7,.2)),1)]
    for x in(-2,2): it.append((*box((x,2.9,1.4),(.5,.5,2.8)),0))
    for i in range(9): a=pi*i/8; it.append((*box((2.*cos(a),2.92,2.05+.62*sin(a)),(.5,.45,.28),ax([0,1,0],-(a-pi/2))),0))
    for i in range(7): it.append((*box((0,-3+i,2.85),(6.6,.22,.24)),1))
    build('cellar',it,[w,fl],.01,False); rubble(60,(-3,3,-1.5,3),6,(.04,.2))
def lantern(p):
    it=[(*tube((0,0,0),(0,0,.05),.07,.075),0),(*tube((0,0,.05),(0,0,.19),.05,.045),1),(*tube((0,0,.19),(0,0,.25),.065,.03),0)]; o=build('lamp',it,[flat('lampm',(.05,.045,.04),.4,.7),flat('lampg',(1,.6,.2),.3,emit=(1,.55,.18),es=9)],0); o.location=p; return o
@shot
def s06():
    # Pavlov bursts through a doorway
    w=wallmat('rw',(.34,.26,.17),(.26,.075,.04),0,.50); fl=flat('floor',(.10,.07,.045),.9,var=(2,.4),bump=(8,.4)); it=[(*box((-2.2,0,1.6),(3.2,.4,3.2)),0),(*box((2.2,0,1.6),(3.2,.4,3.2)),0),(*box((0,0,2.75),(1.3,.4,.9)),0),(*box((0,-3,-.1),(8,8,.2)),1),(*box((-3.4,-3,1.6),(.3,7,3.2)),0),(*box((3.4,-3,1.6),(.3,7,3.2)),0)]
    build('door',it,[w,fl],.01,False); rubble(80,(-3,3,-3,-.3),9,(.04,.24)); ground(seed=4,flatr=3).location=(0,2,-.25); ruin(-12,24,12,12,5); ruin(9,28,14,14,4)
    dl=build('leaf',[(*box((.55,0,1.1),(1.1,.06,2.2)),0),(*box((.55,-.04,.5),(1.0,.04,.14)),0),(*box((.55,-.04,1.6),(1.0,.04,.14)),0)],[flat('doorw',(.13,.075,.04),.8,var=(6,.4),bump=(30,.3))],.006); dl.location=(-.56,-.1,.02)
    light('night',1.4); flame_glow((1.9,-2.7,2.3),75,(1,.62,.3),.5); P=pavlov(); W=ppsh(); R=sold(1); W2=mosin(); C=Clip('16_35')
    def f(t,u):
        a=ss(.10,.30,t); dl.rotation_euler=(0,0,-radians(5+112*a+4*sin(t*14)*np.exp(-t*3)*a)); s=E(np.clip((t-.12)/1.0,0,1)); y=1.35-1.95*s
        k=C.play(P,.12+min(t,1.05)*.95,travel=False,root=(0.02,y,.02),yaw=0,arms=False,lean=8,crouch=.03); st=ss(.85,1.15,t)
        if st>0: k.update(mats=(slerp(k['mats'][0],np.eye(3),st),slerp(k['mats'][1],euler(-22,8,0),st)),hips=lerp(k['hips'],(0,0,-.07),st)); 
        if st>0:
            for q,tg in(('lf',(.17,-.26,.075)),('rf',(-.16,.24,.075))): k[q]=dict(k[q],p=lerp(np.array(k[q]['p']),np.array(tg)*P.scale,st),d=lerp(k[q]['d'],(.03 if q=='lf' else -.05,-.12,0),st))
        aim(P,W,(-.05+.45*sin(t*1.7+2)*(st),-1,-.04),(-.17,-.27,1.24),-.26,head=(-14*sin(t*1.7+2)*st,3,0),expr={**FIERCE,'grit':.4},**k)
        y2=3.6-2.1*E(np.clip((t-.45)/1.6,0,1)); aim(R,W2,(.4,-1,.1),(-.16,-.25,1.14),-.38,**C.play(R,(t*.9)%1.2+.1,travel=False,root=(.15,y2,-.05),arms=False,lean=10))
        for i in range(7): smoke((rng(i).uniform(-.5,.5),-.35,.2+i*.3),max(0,t-.12)+.01,i+70,2,.5,(.2,-1.2),.25,.9,2.4,(.30,.25,.21),.28*np.exp(-max(0,t-.2)*1.1)*(t>.12)) 
        cam(lerp((.75,-3.7,1.0),(.45,-3.0,1.30),E(u)),lerp((0,0,1.25),(0,-.6,1.36),E(u)),43,.03*np.exp(-t*1.5)+.006,t)
    return 1,'night',f
W_YOUNG={'macrodetails/caucasian-female-young':1,'macrodetails/universal-female-young-averagemuscle-averageweight':1}; KID={'macrodetails/caucasian-male-child':1,'macrodetails/universal-male-child-averagemuscle-averageweight':1}; OLDM={'macrodetails/caucasian-male-old':1,'macrodetails/universal-male-old-averagemuscle-averageweight':1}
@shot
def s07():
    cellar(); world((.22,.17,.17),.6); lantern((.42,-.83,.42)); it=[(*box((0,0,.2),(.55,.4,.4)),0)]; c=build('crate',it,[flat('crate',(.2,.12,.06),.9,var=(9,.3))],.01); c.location=(.42,-.80,.02); L=flame_glow((.70,-1.05,1.05),95,(1,.58,.26),.12); flame_glow((-.7,-2.4,1.9),85,(1,.62,.34),.6); flame_glow((0,2.4,2.2),40,(1,.5,.2),.4); sun((60,0,150),.9,(.4,.55,1))
    M=Human('mum',macro=W_YOUNG,mats=uniform('woman'),outfit='woman',hat='scarf',stubble=0,skin=(.64,.40,.29),dirt=.35,iris=(.1,.15,.2)); O=Human('grandpa',macro=OLDM,mats=uniform('coat'),outfit='coat',hat='ushanka',mous=True,hair=(.30,.27,.24),brow=(.26,.24,.21),old=True,stubble=.1,belt=False,star=False); B=Human('boy',macro=KID,mats=uniform('coat'),outfit='coat',hat='ushanka',stubble=0,skin=(.66,.42,.31),belt=False,star=False,head=1.12,dirt=.4,face={})
    # bundled baby
    secs=[]; 
    for u in np.linspace(-1,1,9): w=(1-abs(u)**2.6)**.5+.04; a=np.linspace(0,2*pi,14,endpoint=False); secs.append(np.stack([np.full(14,u*.25),np.cos(a)*.105*w,np.sin(a)*.10*w],1))
    bb=build('baby',[(*loft(secs),0)],[flat('blanket',(.55,.50,.42),.95,bump=(60,.3),var=(7,.2),fold=.8)],0); bpy.ops.mesh.primitive_uv_sphere_add(radius=.062,segments=20,ring_count=12); hd=bpy.context.object; hd.data.shade_smooth(); hd.data.materials.append(flat('babys',(.70,.42,.32),.6)); hd.parent=bb; hd.location=(.165,-.045,.045)
    sit=lambda sg,w=.13,y=-.42: dict(p=(sg*w,y,.075),pole=(sg*.35,-1,.8))
    def f(t,u):
        r=sin(t*1.6)*2.2; M.pose(root=(-.12,.45,0),yaw=8,hips=(0,.02,-.60),pelvis=(0,-6,0),chest=(4,13+r*.4,r*.6),head=(16-8*E(np.clip(t-.7,0,1)),24-26*E(np.clip((t-.75)/.7,0,1)),6),lf=sit(1),rf=sit(-1),lh=dict(p=(.10,-.35,.55),pole=(1,.2,-.4),d=(-1,-.12,.1),n=(0,.3,1)),rh=dict(p=(-.17,-.32,.54),pole=(-1,.2,-.4),d=(.95,-.25,-.1),n=(0,.3,1)),lc=.45,rc=.45,expr={'innerL':.9,'innerR':.9,'frown':.25,**blink(t,(1.0,))},gaze=(0,-5+8*u))
        Yw=euler(8+0); mm=np.eye(4); mm[:3,:3]=Yw@ax([0,1,0],-.30+.03*sin(t*1.6))@ax([1,0,0],-.5); mm[:3,3]=np.array([-.12,.45,0])+Yw@np.array([.0,-.29,.655]); bb.matrix_world=Matrix(mm.tolist())
        O.pose(root=(-.70,1.05,0),yaw=16,hips=(0,.02,-.58),chest=(0,14,0),head=(-6,8+3*sin(t),0),lf=sit(1,.15),rf=sit(-1,.15),lh=dict(p=(.17,-.38,.56),pole=(1,.3,-.2),d=(0,-1,-.4),n=(0,-.2,-1)),rh=dict(p=(-.17,-.38,.56),pole=(-1,.3,-.2),d=(0,-1,-.4),n=(0,-.2,-1)),expr={'innerL':.7,'innerR':.7})
        k=B.H/M.H; B.pose(root=(.52,.70,0),yaw=-18,hips=(0,.02,-.36),chest=(6,10,-6),head=(10,-2+2*sin(t*1.4),-4),lf=dict(p=(.09,-.24,.075),pole=(.3,-1,.8)),rf=dict(p=(-.09,-.25,.075),pole=(-.3,-1,.8)),lh=dict(p=(.07,-.28,.40),pole=(1,.3,-.2),d=(-.6,-.7,-.2),n=(0,0,-1)),rh=dict(p=(-.07,-.28,.42),pole=(-1,.3,-.2),d=(.6,-.7,-.2),n=(0,0,-1)),expr={'innerL':1,'innerR':1,'wideL':.8,'wideR':.8,**blink(t,(.4,))},gaze=(4,6))
        L.data.energy=95*(1+.10*sin(t*11)+.07*sin(t*23)); FX.append(dict(k='glow',p=[.42,-.83,.55],s=.5,a=.28,c=(1.6,.75,.22)))
        cam(lerp((.35,-3.3,1.25),(.10,-2.9,1.15),E(u)),(-.10,.5,.86),45,.004,t)
    return 1,'cellar',f
@shot
def s08():
    square(seed=8,nr=350); light('night'); flame_glow((-6,8,3),1500); H=[sold(0),kam(),sold(1),sold(3),sold(2)]; W=[mosin(),ptrd(),ppsh(),mosin(),mosin()]; C=[Clip('02_01'),Clip('35_01'),Clip('02_01'),Clip('35_01'),Clip('02_01')]; q=[(-1.35,-1.4,.0),(.10,-.6,.4),(1.35,.9,.7),(-.75,2.1,.25),(.75,3.4,.55)]
    def f(t,u):
        for i,h in enumerate(H):
            x,y,o=q[i]; k=C[i].play(h,(t+o)%C[i].dur() if 0 else min(t*1.0+o*.6,C[i].nf/24-.05),travel=False,root=(x,y-t*1.25,gz(x,y-t*1.25)-.02),yaw=0,arms=False,lean=5,head=(8*sin(t+i*2),2,0))
            if i==1: # long rifle carried on the shoulder
                aim(h,W[i],(.10,.93,.40),(-.20,-.36,1.27),.02,rpole=(-1,0,-1),lpole=(.6,0,-1),**k); 
            else: aim(h,W[i],(.62,-.25,.6) if i!=2 else (.6,-1,-.3),(-.13,-.25,1.06),-.38 if i!=2 else -.26,**k)
        cam(lerp((.9,-6.6,.95),(.6,-6.5,1.15),u),lerp((0,0,1.35),(0,-1.2,1.35),u),42,.012,t); fires(t,[(-6,9,.2,1.),(5,14,.2,1.2),(12,24,.2,1.6)]); bigsmoke(t,[(-14,30,3,1.),(13,34,3,1.1)],(.05,.04,.05),.5); tracers(t,3,4,[(-40,-30),(40,50),(10,16)],[(30,40),(40,50),(18,30)],1.4)
    return 1,'night',f
@shot
def s09():
    square(seed=2,nr=500); light('red'); K=kam(); W=ptrd(); G0=gz(0,-15)-.02; fill((.9,-17.6,1.7),38)
    def f(t,u):
        stand(K,W,root=(0,-15,G0),yaw=lerp(-38,-10,E(np.clip(t/1.1,0,1))),chest=(0,-2+breathe(t)*.4,0),head=(lerp(-34,-2,E(np.clip(t/1.0,0,1))),2,0),lf=dict(p=(.15,-.03,.075)),rf=dict(p=(-.15,.05,.075)),expr={'downL':.3,'downR':.3,'smile':.45*ss(1.,1.6,t),**blink(t,(.45,))},gaze=(0,0)); 
        cam(lerp((.55,-17.9,1.32),(.30,-17.35,1.42),E(u)),(.02,-15,1.42),38,.008,t); fires(t,[(-3.6,-8,.3,.8),(4.6,-5,.3,.9)]); bigsmoke(t,[(-10,14,8,1.),(12,12,10,1.1)])
    return 1,'red',f
@shot
def s10():
    square(seed=6,nr=0); wire(-5,5,0.,3); wire(-6,6,2.6,5); rubble(140,(-5,5,-2,6),6,(.05,.35)); light('dusk'); g=[flat('mine',(.12,.13,.075),.5,.3,bump=(60,.2)),flat('minet',(.05,.05,.045),.4,.6)]; ms=[]
    for x,y in((-.45,-1.3),(.75,-.75),(-1.2,.9),(1.4,1.5)): o=build('mine',[(*tube((0,0,0),(0,0,.09),.17,.16,28),0),(*tube((0,0,.09),(0,0,.12),.10,.09,24),1),(*tube((0,0,.12),(0,0,.145),.025,.02,10),1)],g,.006); o.location=(x,y,.07); ms.append(o)
    K=sold(2)
    def f(t,u):
        K.pose(root=(-.62,-.45,.05),yaw=18,hips=(0,.10,-.52),pelvis=(0,30,0),chest=(0,55,0),head=(0,38,0),lf=dict(p=(.17,-.20,.075),pole=(.3,-1,.3)),rf=dict(p=(-.14,.46,.13),pole=(-.2,-1,-.2),d=(0,-1,-.9)),lh=dict(p=(.19,-.70,.27),pole=(1,.3,.1),d=(-.55,-.35,-.75),n=(-1,0,.1)),rh=dict(p=(-.12,-.74+.01*sin(t*9),.27+.008*sin(t*7)),pole=(-1,.3,.1),d=(.55,-.25,-.75),n=(1,0,.1)),expr=GRIM,gaze=(0,-14),lc=.4,rc=.4)
        cam(lerp((.95,-3.5,.62),(.75,-3.2,.66),u),lerp((-.38,-.4,.66),(-.40,-.4,.64),u),50,.01,t); fires(t,[(4,14,.2,1.2),(-6,18,.2,1.4)]); bigsmoke(t,[(-10,24,3,1.),(8,30,3,1.1)]); tracers(t,3,4,[(-30,-20),(14,24),(2,4)],[(20,30),(14,24),(2,7)],1.1)
    return .5,'dusk',f
@shot
def s11():
    room(wx=0,ww=1.7,sill=.85,wh=1.6); sandbags((0,-.05,.85),4,2,0,2); light('dusk',1.,20); key(50); flame_glow((1.8,2.2,2.3),60,(1,.6,.3),.5); G=sold(0); A=sold(3); M=maxim(); M.location=(0,.18,1.27); square(ruins=False,seed=12,nr=60)
    def f(t,u):
        j=.012*sin(t*62)*(1); M.location=(0,.18+j,1.27); yaw=.10*sin(t*2.2); M.rotation_euler=(0,0,yaw); B=euler(np.degrees(yaw)); o=np.array([0,.18+j,1.27])
        gl=o+B@np.array([.05,.31,.03]); gr=o+B@np.array([-.05,.31,.03]); root=np.array([0,.98,.0]); 
        G.pose(root=root,yaw=0,hips=(0,.02,-.10+.0),pelvis=(0,8,0),chest=(0,14+j*60,0),head=(np.degrees(yaw)*.6,6+j*80,0),lf=dict(p=(.2,-.16,.075)),rf=dict(p=(-.2,.22,.075)),lh=dict(p=gl-root+[.03,.10,.03],pole=(1,.2,-.5),d=(-.25,-1,-.25),n=(-.2,-.2,-1),raw=True),rh=dict(p=gr-root+[-.03,.10,.03],pole=(-1,.2,-.5),d=(.25,-1,-.25),n=(.2,-.2,-1),raw=True),lc=.8,rc=.8,expr=FIERCE)
        A.pose(root=(-.95,.75,0),yaw=-25,hips=(0,0,-.16),chest=(0,14,0),head=(-8,0,0),lf=dict(p=(.18,-.2,.075)),rf=dict(p=(-.18,.2,.075)),lh=dict(p=(.42,-.42,1.12),pole=(.5,.3,-1),d=(.7,-.6,.1),n=(0,.2,1)),rh=dict(p=(.05,-.45,1.0),pole=(-1,.3,-1),d=(.8,-.5,.1),n=(0,.2,1)),expr=GRIM)
        c=(t*11)%1; p=o+B@np.array([0,-.74,0]); 
        if c<.6: FX.extend([dict(k='glow',p=p.tolist(),s=.4,a=.35*(1-c),c=(3,1.5,.5))]+[dict(k='fire',p=(p+B@np.array([0,-.08*i-.05,0])).tolist(),s=.10-.013*i,a=.9,c=(4,2,.7),i=i+int(t*24)%4,r=t*40+i) for i in range(5)])
        cam(lerp((.62,-1.75,1.86),(.52,-1.6,1.84),u),(-.10,.7,1.46),45,.014,t)
        for i in range(4): e=(t*11+i)%4/11*1.; q=o+B@np.array([-.08-.9*e,.1,-.05+1.2*e-4.9*e*e]); FX.append(dict(k='glow',p=q.tolist(),s=.02,a=1.,c=(1.6,1.0,.35)))
    return .5,'room',f
@shot
def s12():
    square(seed=12,nr=300); light('dawn'); T=tanks(3); pos=[(-.3,17,0),(-6.8,25,0),(6.6,27,0)]; G=[sold(i,'german',lod=0) for i in range(3)]; M=[mosin(),mp40(),mosin()]; C=Clip('02_01'); gp=[(-3.3,16,.1),(2.7,16.5,.5),(4.4,19,.9)]
    def f(t,u):
        d=t*2.6
        for i,(h,tu) in enumerate(T): x,y,z=pos[i]; h.location=(x,y-d,gz(x,y-d)+.03*sin(t*9+i*2)); h.rotation_euler=(radians(1.2*sin(t*6.3+i)),0,0); tu.rotation_euler=(0,0,.12*sin(t*1.2+i)); [smoke((x+s*1.3,y+1-d,.1),t*2.,i*9+s+7,7,1.3,(s*.8,2.),.4,1.5,3.,(.42,.30,.23),.35) for s in(-1,1)]
        for i,H in enumerate(G): x,y,o=gp[i]; aim(H,M[i],(.5,-1,-.1),(-.16,-.25,1.08),-.3,**C.play(H,t*1.05+o*.5,travel=False,root=(x,y-t*1.6,gz(x,y-t*1.6)-.02),arms=False,lean=6))
        cam(lerp((.9,.5,.35),(.7,.9,.42),u),lerp((-.2,14,2.1),(-.2,10,1.75),u),38,.03+.05*u,t); bigsmoke(t,[(-14,44,3,1.),(13,50,3,1.1)],(.22,.15,.14),.5)
    return 1,'dawn',f
def gunner(winter=False):
    room(wx=0,ww=1.35,sill=.95,wh=1.5); sandbags((0,.0,.95),3,2,0,2); K=kam(winter); W=ptrd(); return K,W
def _k(): pass
def key(e=70,p=(1.1,-1.9,2.3),c=(1,.66,.40)): flame_glow(p,e*2.2,c,.35); flame_glow((-1.4,1.9,2.6),e*.9,(1,.55,.28),.4)
def eye(H,dx=0,dz=0): return H.P['head']+H.R['head']@np.array([dx,-.09,.10+dz])
def aimpose(K,W,t,rec=0,yaw=0,ex=None,**k):
    aim(K,W,(0,-1,-.012+rec*.05),(-.115,-.18+rec*.09,1.31+breathe(t)*.002),-.50,root=(.0,1.02,0),yaw=yaw,hips=(0,.05+rec*.05,-.14),pelvis=(-20,6,0),chest=(-30,13-rec*7,0),head=(-4,7-rec*3,-9),rpole=(-1,.25,-.55),lf=dict(p=(.17,-.30,.075),pole=(.3,-1,0)),rf=dict(p=(-.20,.30,.075),pole=(-.4,-1,0),d=(-.4,-1,0)),expr=ex or FIERCE,**k)
@shot
def s13():
    K,W=gunner(); light('dusk',.8,25); key(55); square(ruins=False,seed=12,nr=60)
    def f(t,u):
        aimpose(K,W,t,ex={'downL':.9,'downR':.9,'frown':.3,'slitL':.55,'slitR':.25,**blink(t,(.6,))}); cam(lerp((.66,-1.35,1.66),(.42,-.85,1.62),E(u)),eye(K)-[.02,0,.10],36,.004,t)
    return 1,'room',f
@shot
def s14():
    K,W=gunner(); light('dusk',.8,25); key(50); L=flame_glow((-.1,-1.3,1.9),0,(1,.7,.35),.3); square(ruins=False,seed=12,nr=60)
    def f(t,u):
        q=t-.20; rec=(np.exp(-max(q,0)*7)*ss(0,.045,q)) if q>0 else 0; aimpose(K,W,t,rec,ex=FIERCE); bpy.context.view_layer.update(); L.data.energy=150*muzzle(W,-1.42,q,1.1); cam(lerp((1.30,-2.55,1.62),(1.16,-2.25,1.60),u),(-.12,.2,1.40),35,.05*rec,t)
        if q>0: [smoke((rng(i).uniform(-.6,.6),-.1,1.0),q+.05,i+80,2,.5,(.1,-.3),.12,.5,1.8,(.42,.33,.25),.3) for i in range(5)]
    return .5,'room',f
@shot
def s15():
    square(seed=12,nr=300); light('dawn'); h,tu=tank(); Z=gz(0,1.6); h.location=(0,2,Z); h.rotation_euler=(0,0,.42); L=flame_glow((-.8,-1.5,3),0,(1,.6,.25),.6)
    def f(t,u):
        h.location=(-.35*min(t,.3),2-.8*min(t,.3),Z-.05*np.exp(-max(0,t-.22)*5)*(t>.22)); q=t-.20
        tracer((14,-22,3),(-.2,.2,1.6),t,.0,130,s=.05); tu.rotation_euler=(0,0,.1-.25*ss(0,.4,q)); tu.location=(0,0,.22*np.exp(-max(q,0)*4)*sin(min(max(q,0)*9,pi)) if q>0 else 0); boom((-.1,.6,1.9),t,.22,1.25,21); L.data.energy=9000*max(0,1-q/.5) if q>0 else 0
        if q>.1: fires(t,[(0,2.2,2.2,.8)],False)
        cam(lerp((3.4,-7.6,1.0),(3.1,-7.2,1.1),u),(-.1,1.5,1.7),46,.16*np.exp(-max(q,0)*4)*(q>0)+.01,t)
    return .5,'dawn',f
@shot
def s16():
    square(seed=12,nr=350); light('red'); T=tanks(3); P=[(1.6,3.,.7),(-5.0,10,.2),(6.4,14,-.4)]; L=[]
    for i,(h,tu) in enumerate(T): x,y,a=P[i]; h.location=(x,y,gz(x,y)-.05); h.rotation_euler=(radians(2),radians(2.5*(i-1)),a); tu.rotation_euler=(radians(3),0,.5-i*.5); L.append(flame_glow((x,y-1.2,3.4),900))
    [m.node_tree.nodes['Principled BSDF'].inputs.__getitem__('Roughness').__setattr__('default_value',.9) for m in [human._m['panzer']]]
    G=[sold(i,'german',lod=0) for i in range(3)]; C=Clip('16_35'); gp=[(-2.1,2.6,.1),(-3.6,5.,.6),(4.6,7.,.9)]
    def f(t,u):
        for i,H in enumerate(G): x,y,o=gp[i]; H.pose(**C.play(H,(t*.9+o)%1.2+.1,travel=False,root=(x-t*.6,y+t*2.4,gz(x-t*.6,y+t*2.4)-.02),yaw=180-14,lean=14))
        for i,l in enumerate(L): l.data.energy=900*(1+.2*sin(t*13+i*2))
        fires(t,[(P[0][0],P[0][1]+.3,2.3,1.),(P[0][0]+.4,P[0][1]+2,1.7,.8),(P[1][0],P[1][1],2.2,1.1),(P[2][0],P[2][1],2.2,1.1)]); bigsmoke(t,[(-14,40,3,1.),(13,44,3,1.1)]); boom((-6.5,16,0),t,.7,1.4,31)
        cam(lerp((-2.2,-9.6,1.0),(-1.4,-9.2,1.7),E(u)),lerp((1.2,4,2.2),(1.25,4,2.5),u),50,.02,t)
    return 1,'red',f
@shot
def s17():
    room(wx=0,ww=1.35,sill=.95,wh=1.5); sandbags((0,.0,.95),3,2,0,2); light('dusk',1.,25); L=flame_glow((-.05,-.9,1.6),0,(1,.7,.35),.3); key(50); P=pavlov(); W=ppsh(); square(ruins=False,seed=12,nr=60)
    def f(t,u):
        c=(t*13)%1; rec=.35*(1-c); aim(P,W,(.10*sin(t*3),-1,-.02),(-.11,-.24+.02*rec,1.29),-.26,root=(0,1.0,0),hips=(0,.03,-.13),chest=(-24,13+rec*2,0),head=(0,7,-6),lf=dict(p=(.17,-.28,.075)),rf=dict(p=(-.2,.3,.075)),expr=FIERCE); bpy.context.view_layer.update(); L.data.energy=16*(c<.5); 
        if c<.5: muzzle(W,-.62,c/13,.38)
        for i in range(5): e=((t*13+i)%5)/13*1.; q=np.array([-.12-1.3*e,.62+.3*e,1.42+1.7*e-4.9*e*e]); FX.append(dict(k='glow',p=q.tolist(),s=.018,a=1.,c=(1.8,1.1,.4)))
        cam(lerp((.92,-1.45,1.62),(.80,-1.25,1.62),u),(-.02,.6,1.38),42,.012,t)
    return .5,'room',f
@shot
def s18():
    house(glow=True,seed=3); square(seed=5); light('night'); flame_glow((-6,-1.5,5),900); flame_glow((5,-2,2),700)
    def f(t,u):
        a=boom((-3,-1.2,9.5),t,.12,2.,41); boom((9,-5,0),t,.6,1.5,42); cam(lerp((5,-29,1.6),(4.4,-28,1.7),u),(0,0,7.6),50,.10*np.exp(-abs(t-.15)*3),t); fires(t,[(-6.2,-.6,4.6,1.2),(5,-.6,1.5,1.),(9.4,-.5,8.3,1.),(-10,-8,.2,.6)]); bigsmoke(t,[(-14,14,8,1.),(13,12,11,1.1)],(.05,.04,.055)); tracers(t,8,16,[(-40,-20),(-24,-14),(1,3)],[(-13,14),(-1,0),(2,12)],.5); tracers(t,9,9,[(-12,12),(-1,0),(3,11)],[(-40,-10),(-40,-24),(0,1)],.6,c=(1.2,4,1.6))
    return .5,'night',f
@shot
def s19():
    room(wx=1.2,ww=1.2,sill=.95,wh=1.5); light('winter',.45,20); flame_glow((.1,-1.0,2.2),45,(.6,.72,1),.6); flame_glow((.1,.95,.55),42,(1,.55,.22),.2); K=kam(True); P=sold(0,'quilt'); 
    build('sticks',[(*tube((.1+.2*cos(i),1.05+.2*sin(i),.04),(.1-.1*cos(i),1.05-.1*sin(i),.20),.025,.02,7),0) for i in range(6)],[flat('burnt',(.025,.02,.018),.9)],0); br=build('bread',[(*box((0,0,0),(.15,.09,.075)),0)],[flat('bread',(.16,.075,.03),.95,bump=(70,.4))],.02); sit=lambda sg: dict(p=(sg*.15,-.44,.075),pole=(sg*.4,-1,1))
    def f(t,u):
        r=E(np.clip(t/.8,0,1)); K.pose(root=(-.55,1.75,0),yaw=30,hips=(0,.05,-.72),chest=(8,10,0),head=(22,4,0),lf=sit(1),rf=sit(-1),lh=dict(p=(.33,-.42-.04*r,.62),pole=(1,.2,-.6),d=(.75,-.6,.1),n=(0,0,1)),rh=dict(p=(-.13,-.36,.50),pole=(-1,.2,-.4),d=(.3,-1,-.2),n=(0,0,-1)),lc=.5,expr={'smile':.75,'innerL':.4,'innerR':.4},gaze=(8,0))
        P.pose(root=(.72,1.75,0),yaw=-30,hips=(0,.05,-.72),chest=(-8,10,0),head=(-20,5,0),lf=sit(1),rf=sit(-1),rh=dict(p=(-.28,-.38,.52+.05*r),pole=(-1,.2,-.6),d=(-.6,-.7,.2),n=(0,0,1)),lh=dict(p=(.13,-.36,.50),pole=(1,.2,-.4),d=(-.3,-1,-.2),n=(0,0,-1)),rc=.3,expr={'smile':.6,'innerL':.5,'innerR':.5},gaze=(-8,0)); h=K.P['hand_l']+K.R['hand_l']@(K.J['middle_01_l']-K.J['hand_l']); br.location=(h[0],h[1],h[2]+.055)
        fire((.1,1.05,.08),t,3,.13,9,.42); cam(lerp((.1,-1.9,.98),(.1,-1.7,.96),u),(.08,1.75,.74),42,.004,t)
    # front wall would hide them: shoot from inside the ruined facade
    for o in list(S.objects):
        if o.name.startswith('room'): o.location=(0,3.0,0); o.scale=(1,1,1); o.rotation_euler=(0,0,0)
    ground(seed=9,flatr=9)
    return .5,'cellar',f
@shot
def s20():
    K,W=gunner(True); light('winter',1.,20); key(45,(-1.1,-2.0,2.3),(.85,.92,1)); flame_glow((1.6,2.4,2.),40,(1,.62,.32),.5); L=flame_glow((-.1,-1.1,1.6),0,(1,.7,.35),.3); square(True,ruins=False,seed=12,nr=60)
    def f(t,u):
        q=t-.45; rec=(np.exp(-max(q,0)*7)*ss(0,.045,q)) if q>0 else 0; aimpose(K,W,t,rec,ex=FIERCE); bpy.context.view_layer.update(); L.data.energy=130*muzzle(W,-1.42,q,1.); cam(lerp((.95,-2.05,1.70),(.85,-1.85,1.70),u),(-.06,.4,1.42),38,.04*rec,t); smoke((-.05,.35,1.58),t,3,4,.15,(.0,-.4),.03,.14,1.1,(.8,.85,.95),.25)
    return .5,'winter',f
@shot
def s21():
    house(True); square(True,seed=5); light('winter'); flame_glow((-6,-1.5,5),700)
    def f(t,u):
        cam(lerp((-6.5,-27,1.4),(-4.5,-26,1.9),u),(0,0,7.2),50,.05*np.exp(-abs(t-.3)*3)+.05*np.exp(-abs(t-1.25)*3)+.01,t); boom((3,-9,0),t,.25,1.5,51,True); boom((-9,-6,0),t,1.2,1.6,52,True); boom((9,-1,8),t,.8,1.2,53,True); fires(t,[(-6.2,-.6,4.6,1.1),(9.4,-.5,8.3,.9)]); bigsmoke(t,[(-14,14,8,1.),(13,12,11,1.1)],(.13,.14,.17)); tracers(t,8,10,[(-40,-20),(-24,-14),(1,3)],[(-13,14),(-1,0),(2,12)],.8)
    return 1,'winter',f
@shot
def s22():
    house(True,glow=False); square(True,seed=5); light('sunrise'); H=[kam(True),sold(0,'quilt'),sold(1,'quilt'),sold(2,'quilt'),sold(3,'quilt')]; W=[ptrd(),mosin(),ppsh(),mosin(),ppsh()]; q=[(0,-15.,0),(-1.08,-14.4,8),(1.08,-14.5,-8),(-2.6,-13.3,12),(2.6,-13.4,-12)]
    def f(t,u):
        for i,h in enumerate(H):
            x,y,a=q[i]; up=E(np.clip((t-.35-.12*i)/.55,0,1)) if i else 0; b=breathe(t+i)
            if i==0: stand(h,W[0],root=(x,y,gz(x,y)-.02),yaw=0,chest=(0,b*.5,0),head=(0,-3,0),expr={'smile':.7,'innerL':.3,'innerR':.3,**blink(t,(.9,))})
            else:
                k=dict(root=(x,y,gz(x,y)-.02),yaw=a,chest=(0,-6*up,0),head=(0,-9*up,0),expr={'smile':.8*up,'open':.5*up},lf=dict(p=(.15,-.03,.075)),rf=dict(p=(-.15,.05,.075)))
                aim(h,W[i],(.25,.15,.95),lerp((-.20,-.34,1.05),(-.24,-.12,2.02),up),lerp(-.2,.02,up),rpole=(-1,-.3,-.6),lpole=(1,-.3,-.4),**k)
        cam(lerp((0,-20.0,1.0),(0,-22.0,1.15),E(u)),lerp((0,-14,1.15),(0,-14,1.45),E(u)),46,.008,t); bigsmoke(t,[(-16,18,8,1.),(17,22,11,1.1)],(.42,.33,.33),.35)
    return 1,'sunrise',f
@shot
def s23():
    square(True,seed=9,nr=160); light('sunrise',.95); G=[]
    for x,y,s in((0,0,0),(-1.35,1.7,1),(1.45,2.1,2)):
        W=mosin(); W.matrix_world=Matrix.Translation((x,y,.92))@Matrix.Rotation(radians(90+2*s),4,'X')@Matrix.Rotation(.4*s,4,'Y'); H=Human('h%d'%s,mats=uniform('tunic'),lod=1); hat=[r for r in H.rigid if 'hat' in r[0].name or 'star' in r[0].name]
        for o in H.objs():
            if o not in [r[0] for r in hat]: bpy.data.objects.remove(o)
        B=Matrix.Translation((x+.02,y,1.20))@Matrix.Rotation(.16,4,'Y')@Matrix.Rotation(-.06,4,'X'); zc=np.array([0,-.03,.13])
        for o,b,M,k in hat: o.matrix_world=B@Matrix.Translation(-zc)@M
        rubble(26,(x-.45,x+.45,y-.35,y+.35),30+s,(.12,.34),snow=.9,pile=lambda a,b:.05)
    def f(t,u): cam(lerp((.55,-3.1,.85),(.30,-2.65,.95),E(u)),(.0,.2,1.0),40,.004,t)
    return 1,'sunrise',f
OLDK={'macrodetails/asian-male-old':.5,'macrodetails/caucasian-male-old':.5,'macrodetails/universal-male-old-averagemuscle-averageweight':1}; AKID={'macrodetails/asian-male-child':.6,'macrodetails/caucasian-male-child':.4,'macrodetails/universal-male-child-averagemuscle-averageweight':1}; AGIRL={'macrodetails/asian-female-child':.6,'macrodetails/caucasian-female-child':.4,'macrodetails/universal-female-child-averagemuscle-averageweight':1}
def garden():
    ground((.055,.085,.022),seed=3,amp=.35,flatr=8); r=rng(5); mw=flat('clay',(.46,.33,.20),.95,var=(1.5,.2),bump=(6,.5)); build('wallc',[(*box((-6+i*2,7.5,.95),(2.02,.45,1.9+.08*sin(i*2))),0) for i in range(9)],[mw],.05); build('hs',[(*box((7.5,11,1.8),(7,5,3.6)),0),(*box((7.5,10.6,3.75),(8,6.4,.25)),1),(*box((5.9,8.45,1.2),(1.1,.1,2.3)),1),(*box((8.6,8.45,1.8),(1.2,.1,1.1)),2)],[mw,flat('roof',(.20,.11,.06),.9),flat('wblue',(.08,.22,.38),.5)],.02)
    lf=flat('leaf',(.075,.16,.03),.8,var=(3,.4),bump=(12,1.)); bl=flat('blossom',(.80,.52,.52),.8,var=(4,.2),bump=(14,1.)); tk=flat('trunk',(.13,.075,.045),.95,bump=(20,.5))
    for x,y,k in((-3.4,3.6,1),(3.5,4.2,0),(-6.5,6,0),(.4,9.5,1),(-1.6,11,0),(7,5,1)):
        it=[(*tube((0,0,-.1),(.1,0,1.5),.15,.10),0)]+[(*tube((.1,0,1.4),(r.uniform(-1,1),r.uniform(-1,1),2.6),.08,.03),0) for _ in range(5)]; o=build('tr',it,[tk],0); o.location=(x,y,0)
        cc=np.array([[cos(a)*q,sin(a)*q,2.7+h] for a,q,h in zip(r.uniform(0,6.3,16),r.uniform(0,1.35,16),r.uniform(-.25,1.35,16))])
        for mt,N,sz in((lf,5200,.075),(bl,3600 if k else 500,.05)):
            d=r.normal(size=(N,3)); d/=np.linalg.norm(d,axis=1)[:,None]; c=cc[r.randint(0,16,N)]+d*(r.uniform(.25,1,N)**.4*.62)[:,None]; a=r.normal(size=(N,3))+d*.6; a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(a,r.normal(size=(N,3))); b/=np.linalg.norm(b,axis=1)[:,None]; e=np.cross(a,b); w=(sz*r.uniform(.6,1.4,N))[:,None]
            Q=np.stack([c-b*w,c-e*w*.55,c+b*w,c+e*w*.55],1).reshape(-1,3); o=mesh_obj('leaves',Q,(np.arange(N*4).reshape(-1,4)).tolist(),mt,0,smooth=False); o.location=(x,y,0)
    N=26000; xy=np.stack([r.uniform(-4.5,4.5,N),r.uniform(-4.6,7,N)],1); GV=WW.GR[0]; h=r.uniform(.03,.10,N); a=r.uniform(0,6.3,N); q=np.array([gzz(*p) for p in xy]); b0=np.stack([xy[:,0]-np.cos(a)*.006,xy[:,1]-np.sin(a)*.006,q],1); b1=np.stack([xy[:,0]+np.cos(a)*.006,xy[:,1]+np.sin(a)*.006,q],1); tp=np.stack([xy[:,0]+r.normal(0,.025,N),xy[:,1]+r.normal(0,.025,N),q+h],1)
    mesh_obj('grass',np.stack([b0,b1,tp],1).reshape(-1,3),np.arange(N*3).reshape(-1,3).tolist(),flat('grass',(.10,.17,.035),.9,var=(1.5,.35)),0,smooth=False)
    pts=np.linspace(-70,70,80); V=[];F=[]
    for j,(y,h,sd) in enumerate(((60,0,0),(60,1,1))): V+=[(x,y+(2 if h else 0),0 if not h else 9+5*sin(x*.09)+3.5*sin(x*.23+1)+1.2*sin(x*.7)) for x in pts]
    mesh_obj('mount',np.array(V),[[i,i+1,81+i,80+i] for i in range(79)],flat('mount',(.30,.38,.52),1.),0)
def medals(H,rows=((3,.0),(2,-.055)),sd=1):
    g=flat('gold',(.85,.55,.14),.3,.9); rb=[flat('rib%d'%i,c,.8) for i,c in enumerate([(.5,.03,.02),(.75,.35,.03),(.06,.16,.05),(.10,.10,.35),(.5,.03,.02)])]; c=human._load(); T=c['G']['helper-tights']; V=H.V[T]; k=0
    for n_,dz in rows:
        for i in range(n_):
            x=sd*(.082+i*.036); z=H.J['spine_03'][2]+.175+dz; q=np.hypot(V[:,0]-x,V[:,2]-z)+np.where(V[:,1]<0,0,9); y=V[np.argmin(q),1]-.030
            for ob,M in((box((0,0,0),(.026,.006,.030)),rb[k%5]),): o=build('rb',[(*ob,0)],[M],0); H.rigid.append((o,'spine_03',Matrix.Translation(np.array([x,y,z])-H.J['spine_03']),''))
            o=build('md',[(*tube((0,-.004,-.034),(0,.004,-.034),.0165,m=20),0)],[g],.001); H.rigid.append((o,'spine_03',Matrix.Translation(np.array([x,y,z])-H.J['spine_03']),'')); k+=1
def jacket(H):
    """white shirt, lapels and buttons laid on the suit"""
    c=human._load(); V=H.V[c['G']['helper-tights']]; J=H.J['spine_03']; z0=J[2]
    def Yf(x,z): q=np.hypot(V[:,0]-x,V[:,2]-z)+np.where(V[:,1]<0,0,9); i=np.argsort(q)[:5]; return V[i,1].mean()
    def sheet(nm,rows,mat,off,th=.004):
        P=np.array([[x,Yf(x,z)-off,z] for row in rows for x,z in row]); m=len(rows[0]); o=mesh_obj(nm,P,[[i*m+j,i*m+j+1,(i+1)*m+j+1,(i+1)*m+j] for i in range(len(rows)-1) for j in range(m-1)],mat,1); d=o.modifiers.new('so','SOLIDIFY'); d.thickness=th; d.offset=0; H.rigid.append((o,'spine_03',Matrix.Translation(-J),''))
    zt,zb=z0+.262,z0+.055; hw=lambda t:.062*(1-t)**.85
    sheet('shirt',[[(q*(hw(t)+.012),zt+(zb-zt)*t) for q in np.linspace(-1,1,7)] for t in np.linspace(0,1,9)],flat('shirt',(.72,.70,.64),.9,bump=(200,.1)),.026)
    lm=flat('lapel',(.032,.040,.062),.9,bump=(240,.12))
    for sg in(-1,1): sheet('lap',[[(sg*(hw(t)+w*(.010+.052*sin(pi*min(t*1.15,1))**.8*(1-t*.35))),zt+.004+(zb-zt)*t+w*.012) for w in np.linspace(0,1,4)] for t in np.linspace(0,1,12)],lm,.034,.006)
    for i in range(3): z=zb-.03-.085*i; o=build('btn',[(*tube((0,-.004,0),(0,.004,0),.009,m=14),0)],[flat('btn',(.02,.018,.016),.4)],.001); H.rigid.append((o,'spine_03',Matrix.Translation(np.array([.006,Yf(0,z)-.030,z])-J),''))
def oldkam(): 
    H=Human('okam',macro=OLDK,face={'chin/chin-width-incr':.3,'cheek/l-cheek-bones-incr':.5,'cheek/r-cheek-bones-incr':.5},mats=uniform('suit'),outfit='suit',hat='doppa',mous=True,skin=(.47,.255,.155),iris=(.07,.03,.012),stubble=.05,dirt=0,hair=(.42,.39,.35),brow=(.36,.33,.29),old=True); jacket(H); medals(H); medals(H,((2,.0),),-1); return H
@shot
def s24():
    garden(); light('garden'); O=oldkam(); K=[]; cl=[((.30,.07,.05),AKID,'doppa'),((.09,.17,.29),AKID,'doppa'),((.38,.24,.08),AGIRL,None),((.45,.43,.38),AKID,'doppa')]
    for i,(c,m,h) in enumerate(cl): u=dict(uniform('suit')); u['top']=flat('kid%d'%i,c,.9,bump=(200,.1),fold=.4); K.append(Human('kid%d'%i,macro=m,mats=u,outfit='suit',hat=h,stubble=0,dirt=0,skin=(.58,.33,.21),iris=(.07,.03,.012),hair=(.012,.008,.006),brow=(.012,.008,.006),head=1.1,scale=1-.05*i,belt=False))
    C=Clip('16_35'); q=[(-.78,.10,24),(.80,.06,-24),(-.36,-.22,10),(.38,-.18,-12)]; st=[(-3.8,2.5),(3.6,2.2),(-2.6,-2.4),(3.2,-1.6)]
    def f(t,u):
        O.pose(root=(0,.35,.03),yaw=4*sin(t*.8),chest=(0,4+breathe(t)*.4,0),head=(10*sin(t*1.0),10,3),lh=dict(p=(.33,-.36,1.03),pole=(1,.4,-.5),d=(.15,-1,-.35),n=(.1,-.3,-1)),rh=dict(p=(-.33,-.38,1.03),pole=(-1,.4,-.5),d=(-.15,-1,-.35),n=(-.1,-.3,-1)),lc=.3,rc=.3,expr={'smile':1.,'innerL':.4,'innerR':.4,'slitL':.35,'slitR':.35})
        for i,h in enumerate(K):
            x,y,a=q[i]; w=E(np.clip((t+.25)/(1.05+.12*i),0,1)); sx,sy=st[i]; px,py=sx+(x-sx)*w,sy+(y-sy)*w; hd=np.degrees(np.arctan2(x-sx,-(y-sy)))
            if w<.97: h.pose(**C.play(h,(t+i*.3)%1.2+.1,travel=False,root=(px,py,.03),yaw=hd,expr={'smile':1,'open':.6}))
            else: j=abs(sin(t*6+i))*.05; h.pose(root=(x,y,.03+j),yaw=a,head=(0,-6,5*sin(t*3+i)),expr={'smile':1.,'open':.10,**blink(t,(1.4+i*.1,))},lh=dict(p=(.17,-.10,.62),pole=(1,.5,-.3),d=(.1,-.2,-1),n=(-1,0,0)),rh=dict(p=(-.17,-.10,.62),pole=(-1,.5,-.3),d=(-.1,-.2,-1),n=(1,0,0)))
        cam(lerp((.35,-5.6,1.25),(.1,-4.9,1.2),E(u)),(0,0,1.08),40,.005,t)
    return 2,'garden',f
@shot
def s25():
    garden(); light('garden',.95); O=oldkam()
    def f(t,u):
        s=E(np.clip((t-1.5)/.6,0,1)); O.pose(root=(0,.35,.03),yaw=-6,chest=(0,1+breathe(t)*.4,0),head=(lerp(16,0,E(np.clip(t/1.2,0,1))),1,0),expr={'smile':.35+.45*s,'innerL':.35,'innerR':.35,'slitL':.15+.2*s,'slitR':.15+.2*s,**blink(t,(.6,2.2))},gaze=(0,0)); cam(lerp((.42,-2.25,1.42),(.18,-1.78,1.475),E(u)),lerp((.0,.35,1.36),(0,.35,1.42),u),36,.003,t)
    return 2,'garden',f
@shot
def s26():
    house(True,glow=False,seed=3); square(True,seed=5); light('sunrise'); K=kam(True); W=ptrd(); C=Clip('35_01').loop(); SPD=C.sp*(K.L['th']+K.L['ca'])*.985*.92
    def f(t,u):
        k=C.play(K,(t*.92)%C.per,travel=False,root=(19.5,-3-t*SPD,gz(19.5,-3-t*SPD)-.02),yaw=0,arms=False,head=(0,2,0)); aim(K,W,(.10,.93,.36),(-.20,-.36,1.27),.02,rpole=(-1,0,-1),lpole=(.6,0,-1),expr={**GRIM,**blink(t,(1.2,3.))},**k)
        cam((19.9-.2*u,-9.2-t*SPD*.58,.72+.2*u),(19.35,-3-t*SPD,1.45+.12*u),46,.008,t); bigsmoke(t,[(-16,18,8,1.),(17,22,11,1.1)],(.42,.33,.33),.35)
    return 3,'sunrise',f
ORDER=['s%02d'%i for i in range(1,27)]
DUR={'s10':.5,'s11':.5,'s14':.5,'s15':.5,'s17':.5,'s18':.5,'s19':.5,'s20':.5,'s24':2,'s25':2,'s26':3}
def timeline():
    b=0; T={}
    for k in ORDER: d=DUR.get(k,1); a,z=round(b*BAR*FPS),round((b+d)*BAR*FPS); T[k]=(a,z-a); b+=d
    return T
def reset():
    global CAM
    for o in list(S.objects): bpy.data.objects.remove(o)
    HS[0]=0; human._m.clear(); import world as WW; WW._mm.clear(); WW.GR=None; WW.BV=None; bpy.ops.outliner.orphans_purge(do_recursive=True); CAM=None
def setup(spp=8):
    S.render.engine='CYCLES'; c=S.cycles; c.device='CPU'; c.samples=spp; c.use_denoising=True; c.denoiser='OPENIMAGEDENOISE'; c.max_bounces=3; c.diffuse_bounces=2; c.glossy_bounces=1; c.transmission_bounces=0; c.use_adaptive_sampling=False; c.sample_clamp_indirect=3; c.caustics_reflective=c.caustics_refractive=False; c.seed=1
    try: c.denoising_prefilter='FAST'
    except Exception: pass
    r=S.render; r.resolution_x,r.resolution_y,r.resolution_percentage=720,1280,100; r.film_transparent=True
    if os.environ.get('PREV'): r.resolution_percentage=50; c.samples=4
    r.fps=FPS; S.view_layers[0].use_pass_z=True; im=r.image_settings
    try: im.media_type='MULTI_LAYER_IMAGE'
    except Exception: pass
    im.file_format='OPEN_EXR_MULTILAYER'; im.color_depth='16'; im.exr_codec='DWAA'
def run():
    out,names,mode=sys.argv[1],sys.argv[2],(sys.argv[3] if len(sys.argv)>3 else '1'); T=timeline(); setup(); os.makedirs(out+'/exr',exist_ok=True)
    for k in (ORDER if names=='all' else names.split(',')):
        a,N=T[k]; fr=[int(float(x)*(N-1)) for x in mode[2:].split('/')] if mode.startswith('f=') else range(0,N,int(mode)); fr=[i for i in fr if mode.startswith('f=') or not os.path.exists(f'{out}/exr/{k}_{i:03d}.json')]
        if not fr: continue
        t0=time.time(); reset(); d,look,f=SHOTS[k](); toonify(look); assert abs(d-DUR.get(k,1))<1e-6,k; t1=time.time()
        for i in fr:
            FX.clear(); t=i/FPS; f(t,i/max(1,N-1)); bpy.context.view_layer.update(); p=f'{out}/exr/{k}_{i:03d}'; S.render.filepath=p+'.exr'; bpy.ops.render.render(write_still=True)
            json.dump(dict(cam=[list(q) for q in CAM.matrix_world],f=CAM.data.lens/36*1280,fx=[{a:(b if not isinstance(b,(np.floating,np.integer)) else float(b)) for a,b in s.items()} for s in FX],style=LOOK[look],t=t+a/FPS),open(p+'.json','w'),default=float)
        print(k,'build %.1f'%(t1-t0),'per frame %.2f'%((time.time()-t1)/len(fr)),flush=True)

if __name__=='__main__': run()
