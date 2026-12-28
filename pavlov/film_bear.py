"""Wojtek the soldier bear: fourth film with the same pipeline, every cut and action on the clock of beats_bear.py.   python film_bear.py OUTDIR SHOT[,SHOT]|all [every_nth | f=0.5]"""
import film; from film import *
import film_witch as WI; from film_witch import FEAR,UPH,CALM,tent,truck,text,pine,CM,room_,lampp,light
from bear import Bear; import beats_bear as BB; from beats_bear import GUNS,BOOMS
SHOTS={}; film.SHOTS=SHOTS
def shot(f): SHOTS[f.__name__]=f; return f
film.BAR=BB.BAR; film.DUR=BB.DUR; BT=.5
film.NORIM=film.NORIM+('hill','abb','hull','dock','ink','paperb','stamp','bars','rock','emb','shed','road','gungr','ptire','jeep','rope','trunkb','bfur','bnose','dockp','campt')
FL=dict(k='ember',n=60,v=(.4,.6,.4),s=.011,c=(5,2.2,.6),a=.8,box=5.)
LOOK.update(
 iran=dict(skyh=.5,hor=(1.45,.86,.42),zen=(.10,.30,.66),ccol=(1.3,.85,.50),cloud=.35,sun=(.45,1,.20),scol=(1.8,1.05,.42),sp=8,disc=True,fog=.007,fcol=(1.0,.62,.34),air=[dict(k='dust',n=130,v=(.7,.1,.05),s=.007,c=(1.2,.8,.4),a=.6,box=4)],sat=1.18,exp=1.05),
 scot=dict(skyh=.5,hor=(.62,.70,.86),zen=(.16,.24,.44),ccol=(.60,.66,.80),cloud=.75,fog=.011,fcol=(.46,.54,.68),air=[dict(k='dust',n=60,v=(.2,.1,-.1),s=.006,c=(.7,.8,1.),a=.4,box=3)],sat=1.12,exp=1.08))
RIM.update(iran=((1,.82,.48),2.6),scot=((.82,.90,1),1.8)); RDIR.update(iran=(.5,.65,.5),scot=(-.4,.7,.6))
def lightb(k,key=1.,az=0):
    if k=='iran': world((.60,.52,.56),.6); sun((64,0,150+az),7.*key,(1,.72,.38)); sun((54,0,-32+az),4.4*key,(1,.88,.70),.12)
    elif k=='scot': world((.52,.60,.78),.85); sun((48,0,-32+az),2.8*key,(.95,.97,1),.25); sun((66,0,150+az),2.6*key,(.80,.88,1),.2)
    else: light(k,key,az)
# ---------------------------------------------------------------- cast
def pol(i,hat='brodie',lod=1,**k): f,sk,ir,m=VAR[i%4]; return Human('po%d%s'%(i,hat),face=f,mats=uniform('canada'),hat=hat,star=False,skin=sk,iris=ir,mous=m,lod=lod,scale=.97+.02*(i%4),brow=(.05,.028,.015),dirt=k.pop('dirt',.08),**k)
def boy(): u=dict(uniform('suit')); u['top']=flat('shep',(.34,.20,.09),.9,var=(5,.2)); u['pants']=flat('shepp',(.16,.12,.09),.9); return Human('boy',macro=AKID,mats=u,outfit='suit',hat='doppa',stubble=0,dirt=.1,skin=(.55,.31,.20),iris=(.09,.04,.015),hair=(.012,.008,.006),brow=(.012,.008,.006),head=1.1,belt=False)
AKID=film.AKID
def vet(i): 
    u=dict(uniform('suit')); u['top']=flat('vet%d'%i,[(.17,.115,.060),(.055,.080,.125),(.11,.12,.075)][i%3],.9); H=Human('vet%d'%i,macro=film.OLDK,face=VAR[i%4][0],mats=u,outfit='suit',hat='beret' if i!=1 else None,mous=i!=1,skin=(.60,.36,.26),iris=(.12,.24,.36),stubble=.05,dirt=0,hair=(.50,.48,.45),brow=(.42,.40,.37),old=True,star=False,lod=1); medals(H,((2,.0),)); return H
def woj(**k): return Bear('woj',**k)
GR_={'downL':.6,'downR':.6,'wideL':.5,'wideR':.5}; HAP={'smile':.95,'innerL':.2,'innerR':.2,'slitL':.15,'slitR':.15}; WOW={'open':.55,'wideL':1.,'wideR':1.,'innerL':.6,'innerR':.6}; SHOUT={'open':.95,'downL':.5,'downR':.5}
# ---------------------------------------------------------------- moves: one step per beat
def walk(t,v=1.,w=.21,lift=.15,fz=.115,k=1.):
    """heavy walk: the left foot lands on beats 1 and 3, the right one on 2 and 4"""
    r={}; st=.62; a=v*st/2
    for q,g,ph in(('lf',1,0.),('rf',-1,.5)):
        c=(t-ph)%1.; 
        if c<st: y=-a+2*a*c/st; z=0; d=(g*.18,-1,.0+.5*max(0,1-c/.10)); 
        else: u=(c-st)/(1-st); y=a-2*a*E(u); z=lift*sin(pi*u); d=(g*.15,-1,lerp1(-.7,.5,u))
        r[q]=dict(p=(g*w,y,fz+z),d=d,pole=(g*.3,-1,0))
    b=t%BT; th=min(1,b/.05)*np.exp(-b*7); s=sin(2*pi*t); r['hips']=(.055*s*k,-.02,-.055-.060*th); r['pelvis']=(5*cos(2*pi*t)*k,3,-3.*s*k); r['chest']=(-6*cos(2*pi*t)*k,4+4*th,2.5*s*k); return r
lerp1=lambda a,b,u: a+(b-a)*u
def hit(t,T,k=9.):
    """1 on every time of T, dying away until the next"""
    return max([np.exp(-(t-a)*k) if t>=a-1e-6 else 0 for a in T]+[0])
def bk(t,k=10.): return np.exp(-(t%BT)*k)
def put(o,root,yaw,p,R=None):
    Y=euler(yaw); m=np.eye(4); m[:3,:3]=Y@(np.eye(3) if R is None else R); m[:3,3]=Y@np.array(p,float)+np.array(root,float); o.matrix_world=Matrix(m.tolist())
def hold(c=(0,-.70,1.10),w=.34,dy=.06): return dict(lh=dict(p=(w,c[1]+dy,c[2]-.03),d=(-.35,-1,.05),n=(-1,.3,0),pole=(1.,.3,-.8)),rh=dict(p=(-w,c[1]+dy,c[2]-.03),d=(.35,-1,.05),n=(1,.3,0),pole=(-1.,.3,-.8)))
def carry(b,c,t,root,yaw=0,v=1.,z=1.10,**k):
    """bear walks with the crate against his chest"""
    W=walk(t,v); bz=W['hips'][2]+.055; p=(W['hips'][0]*.7,-.70,z+bz*.9); h=hold(p); h['lh']['p']=np.array(h['lh']['p'])+[W['hips'][0]*.7,0,0]; h['rh']['p']=np.array(h['rh']['p'])+[W['hips'][0]*.7,0,0]; W.update(h); W.update(k); b.pose(root=root,yaw=yaw,**W); put(c,root,yaw,p,euler(0,-4,W['hips'][0]*-40)); return W
def stepdust(t,P,c=(.20,.14,.10),s=.5):
    """P(t0) = place of the foot that lands at time t0"""
    for i in range(int(t/BT)+1):
        u=t-i*BT
        if u<.9:
            p=P(i*BT); r=rng(i+3)
            for j in range(5): a=r.uniform(0,6.3); q=u**.5; FX.append(dict(k='smoke',p=[p[0]+cos(a)*.5*q*s*2,p[1]+sin(a)*.5*q*s*2,p[2]+.08+.25*u],s=float(s*(.25+.7*q)),a=float(.5*(1-u/.9)),c=c,i=j,r=float(a+u)))
def booms(k,t,P,s=1.6,seed=0):
    """explosions of the beat sheet at the places P"""
    for i,((t0,g),p) in enumerate(zip(BOOMS[k],P)): 
        m=len(FX); boom(p,t,t0,s*(.6+.6*g),seed+i*3+1)
        for q in FX[m:]:
            if q['k']=='glow': q['a']*=.38; q['s']*=.8      # light the scene up, do not white it out
def flash(L,t,T,e=9000,k=11): L.data.energy=e*hit(t,T,k)
def sh(k,t,a): return a*hit(t,[x for x,_ in BOOMS.get(k,[])]+list(GUNS.get(k,[])),7)
# ---------------------------------------------------------------- props
def crate(nm='crate',open_=False):
    w=flat('crateb',(.27,.150,.052),.85,var=(7,.25)); d=flat('crated',(.14,.075,.028),.9); it=[(*box((0,0,0),(.62,.36,.30)),0)]
    for x in(-.24,.24): it+=[(*box((x,0,0),(.07,.39,.33)),1)]
    for z in(-.075,.075): it.append((*box((0,-.182,z),(.60,.012,.012)),1))
    for s in(-1,1): it.append((*tube((s*.335,-.09,.03),(s*.335,.09,.03),.016,m=8),2))
    if open_:
        for i in range(4): it+=shellg((-.16+.107*i,.0,.10),(0,0,1),3)
    o=build(nm,it,[w,d,flat('rope',(.42,.33,.18),.95),*shellm()],.006,False); tx=text('25 PDR',(0,-.1885,.0),.11,(.035,.025,.015),(pi/2,0,0)); tx.parent=o; return o
def shellm(): return [flat('brass',(.75,.5,.18),.3,.9),flat('shello',(.10,.12,.045),.45),flat('shellr',(.50,.05,.02),.5)]
def shellg(p,d,m0=0,k=1.):
    p=np.array(p,float); d=n(d); return [(*tube(p,p+d*.24*k,.046*k,.044*k,16),m0),(*tube(p+d*.24*k,p+d*.34*k,.042*k,.042*k,16),m0+1),(*tube(p+d*.34*k,p+d*.36*k,.043*k,.042*k,16),m0+2),(*tube(p+d*.36*k,p+d*.52*k,.042*k,.006*k,16),m0+1)]
def shell(k=1.): return build('shell',shellg((0,0,-.26*k),(0,0,1),0,k),shellm(),.002)
class Gun:
    """25-pounder field gun: wheels, shield, box trail; the barrel (own object) kicks back on every shot"""
    def __init__(s,p=(0,0,0),yaw=0,el=20,seed=0):
        g=[flat('gungr',(.105,.120,.045),.5,var=(3,.12)),flat('gunmetal',(.030,.033,.042),.45,.25),flat('ptire',(.02,.02,.02),.8)]; it=[(*box((0,.0,1.02),(1.70,.05,1.10)),0),(*box((0,-.16,1.62),(1.70,.36,.05),ax([1,0,0],-.5)),0),(*box((0,0,.62),(1.5,.16,.16)),1)]
        for q in(-1,1): it+=[(*tube((q*.80,0,.62),(q*1.02,0,.62),.62,.62,28),2),(*tube((q*.79,0,.62),(q*1.035,0,.62),.40,.40,20),0),(*tube((q*1.03,0,.62),(q*1.07,0,.62),.12,.10,12),1),(*box((q*.26,1.25,.52),(.10,2.6,.16),ax([1,0,0],-.13)),0)]
        it+=[(*box((0,2.55,.28),(.75,.30,.12)),0),(*box((0,.3,.95),(.40,.8,.42)),0)]; s.o=build('gunb',it,g,.012); s.b=build('gunt',[(*tube((0,.55,.045),(0,-.55,.045),.125,.115,18),0),(*tube((0,-.4,.045),(0,-2.25,.045),.075,.062,18),0),(*box((0,-2.36,.045),(.26,.26,.17)),1),(*tube((0,-2.25,.045),(0,-2.52,.045),.07,.07,16),1),(*box((0,.62,.045),(.26,.28,.28)),1),(*tube((0,.2,-.10),(0,-1.25,-.10),.065,.060,14),0)],g,.008)
        s.p=np.array(p,float); s.yaw=yaw; s.el=el; s.seed=seed; s.L=flame_glow((0,0,0),0,(1,.62,.26),.6)
    def put(s,t,T,sz=3.4,e=5000):
        u=min([t-a for a in T if t>=a-1e-6] or [9.]); k=min(1,u/.03)*np.exp(-u*5.5) if u<3 else 0; Y=euler(s.yaw); j=.05*np.exp(-u*9)*abs(cos(u*26)); r=s.p+Y@np.array([0,.10*k,j]); s.o.matrix_world=Matrix.Translation(r)@Matrix(Y.tolist()).to_4x4()@Matrix.Rotation(-.025*k,4,'X')
        R=Y@ax([1,0,0],-radians(s.el)); q=r+Y@np.array([0,.05,1.12])+R@np.array([0,.55*k,0]); m=np.eye(4); m[:3,:3]=R; m[:3,3]=q; s.b.matrix_world=Matrix(m.tolist()); d=R@np.array([0,-1.,0]); mz=q+d*2.55; s.mz=mz; s.L.location=mz+d*.4; s.L.data.energy=e*np.exp(-u*16) if u<1 else 0
        if u<1.: muzzle(s.b,-2.55,u,sz)
        if u<.09: FX.append(dict(k='glow',p=(mz+d*.6).tolist(),s=2.8,a=.6*(1-u/.09),c=(3.6,1.8,.7)))
        if u<1.6:
            r_=rng(s.seed+int((t-u)*8)+5)
            for i in range(8): a=r_.uniform(0,6.3); w=1-np.exp(-u*4); FX.append(dict(k='smoke',p=[mz[0]+d[0]*2.6*w+cos(a)*1.3*w,mz[1]+d[1]*2.6*w+sin(a)*1.3*w,mz[2]+d[2]*2.*w+r_.uniform(-.7,.5)*w+u*.4],s=float(.4+1.5*w),a=float(.42*min(1,u*18)*(1-u/1.6)),c=(.34,.27,.22),i=i,r=float(a+u*.5)))
        return k
def hill(col=(.085,.060,.070),abbey=True,y=95,h=30,x0=0,seed=2):
    """Monte Cassino: steep ridge with the ruined abbey on top"""
    pts=np.linspace(-110,110,111); f=lambda x: h*np.exp(-(((x-x0)/34)**2))+9+4*sin(x*.07+seed)+1.6*sin(x*.31)+.7*sin(x*.9); V=[(x,y,-3) for x in pts]+[(x,y+25,f(x)) for x in pts]; F=[[i,i+1,112+i,111+i] for i in range(110)]
    mesh_obj('hill',np.array(V),F,flat('hill%s'%(col,),col,1.,var=(.08,.3)),0)
    if abbey:
        z=f(x0)-1.5; m=flat('abbey',tuple(min(1,c*2.2) for c in col),.95); it=[(*box((x0,y+24,z+3),(26,5,7)),0),(*box((x0-10,y+24,z+5),(5,5,11)),0),(*box((x0+8,y+24,z+4.4),(7,5,8.6)),0),(*tube((x0-1,y+24,z+6),(x0-1,y+24,z+9.5),2.6,2.4,12),0),(*tube((x0-1,y+24,z+9.5),(x0-1,y+24,z+11.6),2.5,.3,12),0),(*box((x0+15,y+24,z+1.),(6,5,4)),0)]
        for i in range(12):
            for j in range(2): it.append((*box((x0-12+i*2.1,y+21.3,z+1.6+j*2.4),(.7,.2,1.2)),1))
        build('abbey',it,[m,flat('abbd',(.9,.30,.08),.9,emit=(1,.33,.07),es=2.2)],0,False)
def field(look='red',seed=3,near=700,trees=((-9,16,8),(8,22,9),(13,12,7),(-15,26,9)),cr=((5,-5,1.8),(-6,3,2.2),(3.5,9,2.)),**k):
    ground((.15,.100,.066),amp=.6,seed=seed,craters=cr,flatr=5); hill(**k); rubble(near,(-14,14,-10,24),seed,(.05,.40)); [tree(x,y,h,i+seed) for i,(x,y,h) in enumerate(trees)]; light(look)
def gunner(H,root,yaw,t,k=0,e=None,ears=True):
    """crouching gun crew, hands on the ears, ducking on the shot"""
    x=.25; a=dict(lh=dict(p=(.17,-.10,1.50-.24-.06*k),pole=(1,-.2,-.2),d=(-.1,.05,1),n=(-1,0,0)),rh=dict(p=(-.17,-.10,1.50-.24-.06*k),pole=(-1,-.2,-.2),d=(.1,.05,1),n=(1,0,0))) if ears else {}
    H.pose(root=root,yaw=yaw,hips=(0,0,-.22-.08*k),chest=(0,10+9*k,0),head=(0,6+8*k,0),lf=dict(p=(.17,-.20,.075)),rf=dict(p=(-.17,.18,.075)),expr=e or {'downL':.6,'downR':.6,'grit':.7,'slitL':.5*k,'slitR':.5*k},**a)
def emblem(p,r,rot=(0,0,0),yaw=0):
    """company badge: a bear carrying a shell inside a wheel"""
    y=lambda q: -.012*q; it=[(*tube((0,0,0),(0,y(1),0),r,r,40),0),(*tube((0,y(1),0),(0,y(1.6),0),r*.88,r*.88,40),1)]; D=lambda x,z,q,m,e=1.: it.append(((lambda v:(v[0]*[1,1,1]+[0,0,0],v[1]))(tube((x*r,y(1.6),z*r),(x*r,y(2.4),z*r),q*r,q*r,20))+(m,)))
    for x,z,q in((-.12,.42,.165),(-.25,.55,.060),(-.03,.58,.060),(.04,.38,.085),(-.10,.10,.24),(-.12,-.12,.25),(-.06,-.22,.20)): D(x,z,q,2)
    L=lambda a,b,q,m: it.append((*box(((a[0]+b[0])/2*r,y(2.2),(a[1]+b[1])/2*r),(np.hypot(b[0]-a[0],b[1]-a[1])*r,.014,q*r),ax([0,1,0],-np.arctan2(b[1]-a[1],b[0]-a[0]))),m)); L((-.18,-.3),(-.28,-.66),.17,2); L((-.02,-.3),(.12,-.64),.17,2); L((-.05,.18),(.36,.12),.13,2); L((-.05,.02),(.34,-.04),.13,2); L((.36,-.22),(.36,.38),.17,3); D(.36,.38,.085,3)
    for i in range(12): a=i*pi/6; it.append((*box((cos(a)*r*1.0,y(.8),sin(a)*r*1.0),(r*.16,.016,r*.16),ax([0,1,0],-a)),0))
    o=build('emblem',it,[flat('embr',(.50,.035,.030),.6),flat('embw',(.74,.68,.52),.7),flat('embb',(.075,.035,.015),.7),flat('embs',(.55,.33,.07),.5)],0,False); o.location=p; o.rotation_euler=(0,0,radians(yaw)); return o
def bottle(milk=True): return build('bottle',[(*tube((0,0,0),(0,0,.17),.040,.040,16),0),(*tube((0,0,.17),(0,0,.22),.040,.015,16),1),(*tube((0,0,.22),(0,0,.29),.015,.014,12),1),(*tube((0,0,.285),(0,0,.31),.017,.017,12),2)],[flat('milk' if milk else 'beer',(.86,.82,.72) if milk else (.62,.26,.03),.25,spec=.7),flat('glassb',(.62,.66,.58) if milk else (.20,.08,.015),.15,spec=.9),flat('cork',(.40,.24,.10) if not milk else (.55,.20,.10),.8)],.003)
def shoot(H,root,yaw=0,**k): H.pose(root=root,yaw=yaw,**k)
def scamp(seed=3,col=(.30,.20,.10)):
    ground(col,size=120,amp=.35,seed=seed,flatr=8); it=[]; [tent(it,x,y,yaw=a,lit=False,w=3.,l=4.,h=2.3) for x,y,a in((-6,8,10),(-1.6,11,-4),(4.2,9,-14),(9,14,0),(-11,14,20))]; m=CM(); m[0]=flat('camptc',(.42,.33,.18),.9); build('campt',it,m,0,False)

# ================================================================ SHOTS
@shot
def s01():   # out of the fire walks... a bear
    field('red',3,h=26); B=woj(); C=crate(); J=[pol(0),pol(2)]; L=flame_glow((0,5,2.),0,(1,.5,.18),1.); K=flame_glow((1.6,-4.6,2.0),170,(1,.70,.40),.5); V=1.45
    def f(t,u):
        y0=1.5; r=(0,y0-V*t,gz(0,y0-V*t)); W=carry(B,C,t,r,0,V,head=(0,8-4*u,0),brow=.55,jaw=.05); stepdust(t,lambda a:(.2*(1 if int(a/BT)%2==0 else -1),y0-V*a-.3,.05)); up=E(np.clip((t-.30)/.35,0,1))
        for i,(h,x,y,a) in enumerate(((J[0],-.98,-1.35,155),(J[1],1.02,-1.15,-150))): gunner(h,(x,y,gz(x,y)-.02),a,t,.5*hit(t,[0,.5,1.]),{**FEAR,'open':.6*up,'wideL':1,'wideR':1},ears=False)
        booms('s01',t,[(-3.6,7,.2),(3.8,8.,.2),(-.6,12,.3)],2.1); flash(L,t,[0,.5,1.],7000,7); fires(t,[(-2.6,5,.1,.9),(2.9,5.4,.1,1.),(-5,10,.1,1.2),(6,12,.1,1.3)]); smoke((-.4,4.4,.3),t+2,5,14,4.,(1.,-.2),.9,2.4,4.,(.30,.16,.10),.42*(1-.7*u)); smoke((.9,3.8,.3),t+1,8,12,4.,(-1.2,-.2),.9,2.2,4.,(.30,.16,.10),.42*(1-.7*u))
        cam(lerp((.30,-6.0,.80),(.10,-5.7,.95),E(u)),(0,0,1.36),42,.010+sh('s01',t,.05)+.018*bk(t),t)
    return 1,'red',f
@shot
def s02():   # face, crate, explosions
    field('red',6,h=24,x0=14); B=woj(); C=crate(); K=flame_glow((0,0,0),75,(1,.74,.46),.4); V=1.2
    def f(t,u):
        r=np.array((0,3-V*t,gz(0,3-V*t))); g=ss(.50,.64,t)*(1-ss(1.05,1.25,t)); carry(B,C,t,r,-10,V,z=1.08,head=(8-10*u,2-4*g,3*sin(6*t)),brow=.75,jaw=.05+.75*g,ears=.4*g,blink=max(0,1-abs(t-.25)/.08)); K.location=r+[.9,-2.1,1.9]
        booms('s02',t,[(-3.6,9,.3),(4.4,8,.3),(-2.6,11,.3)],2.0,5); fires(t,[(-3.,7,.1,.9),(3.4,9,.1,1.1)]); cam(r+lerp((.55,-3.1,1.30),(.40,-2.55,1.46),E(u)),r+[-.06,-.15,1.52],39,.010+sh('s02',t,.03)+.016*bk(t),t,roll=-3+3*u)
    return 1,'red',f
@shot
def s03():   # the battery fires on every beat
    field('dusk',8,h=30,x0=-6); G=[Gun((-1.55,0,0),-6,22,1),Gun((2.2,2.6,0),-6,24,2),Gun((5.6,5.6,0),-6,25,3)]; P=[pol(1),pol(3,lod=0)]; B=woj(); C=crate(); T=GUNS['s03']; [setattr(g,'yaw',172) for g in G]
    def f(t,u):
        for i,g in enumerate(G): g.put(t,[T[0],T[2]] if i==0 else [T[1]] if i==1 else [T[3]],3.6)
        gunner(P[0],(-2.75,-1.0,gz(-2.75,-1.)-.02),160,t,hit(t,T[::2],6)); gunner(P[1],(.85,.2,gz(.85,.2)-.02),200,t,hit(t,T[1::2],6)); V=1.25; r=(1.5-V*t*.7,-2.6-V*t*.72,gz(0,-3)); carry(B,C,t,(-.6+V*t*.98,-1.9,gz(0,-2)),78,V,brow=.4)
        cam(lerp((-.6,-8.2,1.7),(.4,-7.7,1.5),E(u)),(.4,1.,1.62),50,.010+sh('s03',t,.045),t); bigsmoke(t,[(-14,40,6,1.),(20,46,8,1.2)])
    return 1,'dusk',f
@shot
def s04():   # his name
    field('red',12,h=22,x0=-20); B=woj(hat='cap'); K=flame_glow((1.0,-1.9,1.9),60,(1,.76,.50),.4)
    def f(t,u):
        g=ss(.0,.10,t)*(1-ss(1.0,1.35,t)); r=(0,0,gz(0,0)); B.pose(root=r,yaw=4,hips=(0,0,-.03+.02*g),chest=(0,-8*g,0),head=(3*sin(t*23)*g,-10*g+4*(1-g),5*sin(t*3)),jaw=.04+.95*g*(.9+.1*sin(t*60)),brow=lerp1(.35,1,g),ears=.7*g,lh=dict(p=(.56,-.42,1.12+.36*g),d=(.05,-.6,.8),n=(0,-1,0),pole=(1,.3,-.6)),rh=dict(p=(-.56,-.42,1.12+.36*g),d=(-.05,-.6,.8),n=(0,-1,0),pole=(-1,.3,-.6)))
        booms('s04',t,[(-3.4,7,.2),(3.6,6,.2)],2.4,9); fires(t,[(-2.8,5,.1,1.1),(3.,5.,.1,1.2)]); cam(lerp((.10,-3.7,1.25),(.05,-3.05,1.45),1-(1-u)**3),(0,0,1.56),42,.008+.05*g*np.exp(-t*1.2)+sh('s04',t,.03),t,roll=2*sin(t*9)*g)
    return 1,'red',f
def cuddle(b,H,c,yaw,tilt=62,sc=1.):
    """lay the cub on its back against the chest of H; c = centre in H space"""
    Y=euler(H[1]); p=Y@np.array(c,float)+np.array(H[0]); return Matrix.Translation(p)@Matrix((Y@euler(yaw)@ax([1,0,0],-radians(tilt))).tolist()).to_4x4()@Matrix.Translation((0,0,-.38))
@shot
def s05():   # Iran: a shepherd boy and a cub
    ground((.42,.255,.115),amp=.5,seed=4,flatr=5); hill((.40,.21,.13),False,70,9,-20,5); hill((.52,.30,.20),False,100,14,30,9); lightb('iran'); rubble(160,(-9,9,-3,18),4,(.05,.35)); N_=boy(); A=pol(1,'beret'); P=pol(0,'beret'); Q=Bear('cub',cub=True,scale=.33); tr=[]; truck(tr,4.4,7.5,60); m=CM(); m[1]=flat('camptr2',(.18,.17,.075),.6); m[0]=flat('camptc',(.42,.33,.18),.9); build('tr',tr,m,.01)
    def f(t,u):
        s=E(np.clip(t/.9,0,1)); rb=((-.42,0,gz(-.42,0)),30); j=.02*hit(t,[0,.5,1,1.5],8); lift=.10*ss(.35,1.,t); N_.pose(root=rb[0],yaw=rb[1],chest=(0,-5,0),head=(-4,-12,0),lh=dict(p=(.17,-.34,.92+lift),pole=(1,.3,-.7),d=(-.8,-.5,.1),n=(0,-.2,1)),rh=dict(p=(-.17,-.34,.88+lift),pole=(-1,.3,-.7),d=(.8,-.5,.1),n=(0,-.2,1)),expr={'smile':.55,'innerL':.6,'innerR':.6},lf=None)
        k=N_.scale; hh=np.array(N_.P['hand_l']); hr=np.array(N_.P['hand_r']); c=(hh+hr)/2; M=Matrix.Translation((*(c+[.05,-.08,.0]),))@Matrix(euler(18).tolist()).to_4x4()@Matrix.Rotation(-.18,4,'X'); w=sin(t*2*pi)*.5
        Q.pose(world=M,root=(0,0,-.16),hips=(0,0,-.10),jaw=.10+.35*hit(t,[1.],5),sad=.45,lid=.0,blink=max(0,1-abs(t-.75)/.08),ears=.3*w,head=(14*sin(t*pi),2,8*sin(t*pi)),lh=dict(p=(.36,-.50,1.12+.05*w),d=(.1,-1,.2),n=(-1,0,0)),rh=dict(p=(-.36,-.50,1.12-.05*w),d=(-.1,-1,.2),n=(1,0,0)),lf=dict(p=(.24,-.34,.34),d=(.1,-1,.4)),rf=dict(p=(-.24,-.34,.34),d=(-.1,-1,.4)))
        for i,(h,x,y,a) in enumerate(((A,.68,.30,-48),(P,.10,1.25,-6))): h.pose(root=(x,y,gz(x,y)),yaw=a,chest=(0,10+4*s,0),head=(-6,10,8*(1-i)),expr={**HAP,'open':.25,'smile':lerp1(.2,1,s)},**(dict(rh=dict(p=(-.18,-.46,1.10),pole=(-1,.3,-.6),d=(.1,-1,.1),n=(1,0,.2))) if i==0 else {}))
        cam(lerp((.10,-4.0,1.05),(.05,-3.2,1.10),E(u)),lerp((.20,0,1.06),(.10,0,1.08),E(u)),39,.004,t)
    return 1,'iran',f
@shot
def s06():   # milk from a vodka bottle
    scamp(5,(.40,.25,.12)); hill((.40,.21,.13),False,80,10,20,5); lightb('iran'); P=pol(0,'beret'); A=pol(3,'beret'); Q=Bear('cub',cub=True,scale=.52); bt=bottle(); build('cr',[(*box((.76,.48,.22),(.6,.5,.44)),0)],[flat('campbox',(.16,.095,.045),.9)],.02)
    def f(t,u):
        k=hit(t,[0,.5,1.,1.5],6); g=gz(0,0); hd=np.array((-.12,-.24,.80)); Q.pose(root=(-.12,-.02,g),yaw=22,hips=(0,0,-.30),chest=(0,-10-4*k,0),head=(20,-20-5*k,5),jaw=.28+.12*k,lid=.10+.25*k,ears=.35*k,lh=dict(p=(.20,-.52,1.34),d=(-.4,-.6,.7),n=(-1,0,0)),rh=dict(p=(-.20,-.52,1.34),d=(.4,-.6,.7),n=(1,0,0)),lf=dict(p=(.30,-.42,.10+.03*k),d=(.3,-.8,.6)),rf=dict(p=(-.30,-.42,.10),d=(-.3,-.8,.6)))
        m=np.array(Q.P['head'])+Q.R['head']@np.array([0,-.36*1.5*.52,-.005]); d=n([.42,-.42,.62]); y=d; z=-y; e=np.eye(4); xx=n(np.cross([0,1.,0],z)); e[:3,:3]=np.stack([xx,np.cross(z,xx),z],1); e[:3,3]=m+y*.285; bt.matrix_world=Matrix(e.tolist())
        rt=np.array((.74,.46,g)); w=m+y*.33; Y=euler(-55); q=Y.T@(w-rt); P.pose(root=rt,yaw=-55,hips=(0,.10,-.46),chest=(0,24,0),head=(6,14+2*k,6),rh=dict(p=q/P.scale+np.array([-.03,.05,.02]),pole=(-1,.3,-.6),d=(.3,-1,-.2),n=(.9,.2,-.2)),rc=.8,lh=dict(p=(.20,-.34,.62),pole=(1,.2,-.4),d=(-.2,-1,-.2),n=(0,0,-1)),lf=dict(p=(.17,-.40,.075)),rf=dict(p=(-.19,-.32,.075)),expr={**HAP,**blink(t,(.9,))})
        A.pose(root=(-1.05,.75,g),yaw=42,chest=(0,20,0),head=(-4,14,-6),expr={**HAP,'open':.35},lh=dict(p=(.15,-.36,.80),pole=(1,.3,-.4),d=(-.3,-1,-.2),n=(0,0,-1)),rh=dict(p=(-.15,-.36,.80),pole=(-1,.3,-.4),d=(.3,-1,-.2),n=(0,0,-1)),hips=(0,.05,-.25),lf=dict(p=(.17,-.25,.075)),rf=dict(p=(-.17,.10,.075)))
        cam(lerp((-.35,-3.05,1.05),(-.20,-2.45,.98),E(u)),lerp((.12,.05,.86),(.12,0,.82),E(u)),40,.004,t)
    return 1,'iran',f
@shot
def s07():   # wrestling: two throws on beats 1 and 3
    scamp(7,(.36,.24,.11)); lightb('garden'); B=woj(collar=True); H=pol(2,'beret'); X=[pol(1,'beret'),pol(3,'beret',lod=0),pol(0,None,lod=0)]
    def f(t,u):
        g=gz(0,0); a=min(1,t/.10) if t<1 else 1; j=t-1.; k0=np.exp(-t*7) if t<1 else np.exp(-j*7); lift=E(np.clip((t-.35)/.5,0,1)) if t<1 else 1-ss(0,.10,j); z=.95*lift; r=np.array((.15,0,g)); q=n([0,-1,.0]); sq=.10*k0
        B.pose(root=(0,.10,g),yaw=-8+6*sin(t*6),hips=(0,0,-.10-.10*k0-.12*(1-lift)),chest=(4*sin(t*9),20-26*lift,0),head=(0,-2+8*(1-lift),6*sin(t*5)),jaw=.45+.3*k0,brow=-.1,ears=.2,lh=dict(p=(.30,-.52,max(.74,.10+z*.98)),d=(-.6,-1,.1),n=(0,0,1),pole=(1,.2,-.4)),rh=dict(p=(-.30,-.52,max(.74,.10+z*.98)),d=(.6,-1,.1),n=(0,0,1),pole=(-1,.2,-.4)),lf=dict(p=(.30,-.12,.115)),rf=dict(p=(-.30,.10,.115)))
        cv=ss(1.36,1.50,t)
        if cv>0: B.pose(root=(0,.10,g),yaw=-8+6*sin(t*6),hips=(0,0,-.10+.07*cv),chest=(0,lerp1(20,-8,cv),0),head=(0,lerp1(6,-12,cv),6*sin(t*5)),jaw=.45+.45*cv,brow=-.1+.4*cv,ears=.2,lh=dict(p=lerp((.30,-.52,.74),(.58,-.22,1.95),cv),d=lerp((-.6,-1,.1),(.1,-.2,1),cv),n=lerp((0,0,1),(0,-1,0),cv),pole=(1,.2,-.4)),rh=dict(p=lerp((-.30,-.52,.74),(-.58,-.22,1.95),cv),d=lerp((.6,-1,.1),(-.1,-.2,1),cv),n=lerp((0,0,1),(0,-1,0),cv),pole=(-1,.2,-.4)),lf=dict(p=(.30,-.12,.115)),rf=dict(p=(-.30,.10,.115)))
        ro=ax(UP,radians(90))@ax([1,0,0],radians(-86)); m=np.eye(4); m[:3,:3]=ro; w=t*2*pi*2; U=dict(lh=dict(p=(.55,-.25,1.50+.1*sin(w)),pole=(1,.3,0),d=(.5,-.2,1),n=(0,-1,0)),rh=dict(p=(-.55,-.25,1.45-.1*sin(w)),pole=(-1,.3,0),d=(-.5,-.2,1),n=(0,-1,0))); H.pose(root=(0,0,0),yaw=0,chest=(0,14,0),head=(0,16,0),lf=dict(p=(.20,-.22+.12*sin(w),.22)),rf=dict(p=(-.20,-.05-.12*sin(w),.16)),expr={'smile':1.,'open':.9,'slitL':.5*k0,'slitR':.5*k0},**U)
        m[:3,3]=np.array((.88,-.60,g+.10+.05*sq+z*1.04)); H.mount(Matrix(m.tolist()))
        for i,(h,x,y,a_) in enumerate(((X[0],-1.12,1.1,30),(X[1],1.12,1.15,-30),(X[2],.62,2.3,-8))): c=abs(sin((t+.25)*2*pi)); h.pose(root=(x,y,gz(x,y)+.05*k0),yaw=a_,chest=(0,4-6*k0,0),expr={**HAP,'open':.6},lh=dict(p=(.10+.14*c,-.40,1.28),pole=(1,.2,-.6),d=(-.2,-.5,1),n=(-1,0,0)),rh=dict(p=(-.10-.14*c,-.40,1.28),pole=(-1,.2,-.6),d=(.2,-.5,1),n=(1,0,0)))
        for t0 in(0,1.): 
            v=t-t0
            if 0<=v<.9: [FX.append(dict(k='smoke',p=[cos(b_)*1.3*v**.4,-.45+sin(b_)*.7*v**.4,g+.1+.3*v],s=float(.25+.8*v**.5),a=float(.30*(1-v/.9)),c=(.55,.38,.20),i=int(b_*3)%8,r=b_+v)) for b_ in np.linspace(0,6,14)]
        cam(lerp((.4,-5.9,1.10),(.15,-5.3,1.15),E(u)),(0,0,1.10),41,.004+.05*k0,t)
    return 1,'garden',f
@shot
def s08():   # rides in the truck, drinks beer
    lightb('iran',1.,14); ground((.40,.25,.12),amp=.25,seed=9,flatr=10); hill((.44,.24,.15),False,85,11,10,5); B=woj(hat=None); D=pol(1,'beret'); bt=bottle(False); bk_=1.35; g=[flat('jeep',(.095,.105,.036),.95,spec=.1),flat('ptire',(.02,.02,.02),.8),flat('jseat',(.10,.055,.025),.8),flat('gunmetal',(.030,.033,.042),.45,.25),flat('lampj',(1,.9,.7),.2,emit=(1,.85,.6),es=.6)]
    it=[(*box((0,.35,.62),(1.95,2.7,.22)),0),(*box((0,-1.35,.88),(1.75,1.15,.46)),0),(*box((0,-1.94,.86),(1.30,.06,.46)),3),(*box((0,-.76,1.14),(1.85,.05,.08)),0),(*box((-.93,.35,.90),(.07,2.4,.46)),0),(*box((.93,.35,.90),(.07,2.4,.46)),0),(*box((0,1.68,.95),(1.95,.08,.6)),0),(*box((-.46,.75,.95),(.75,.16,.6)),2),(*box((.46,.75,.95),(.75,.16,.6)),2),(*box((0,-2.02,.52),(1.9,.14,.16)),3)]
    for q in(-1,1): it+=[(*tube((q*.62,-1.95,.92),(q*.62,-2.02,.92),.10,.10,18),4)]
    it+=[(*tube((.46-.0,-.42,1.22),(.46,-.46,1.24),.20,.20,20),3)]; J=build('jeep',it,g,.02); Wh=[]
    for q in(-1,1):
        for y in(-1.35,1.05): o=build('wh',[(*tube((q*-.12,0,0),(q*.12,0,0),.42,.42,22),0),(*tube((q*.11,0,0),(q*.14,0,0),.22,.2,14),1)]+[(*box((0,.42*cos(a),.42*sin(a)),(.25,.06,.05),ax([1,0,0],a)),0) for a in np.linspace(0,2*pi,12,endpoint=False)],[g[1],g[0]],.004); Wh.append((o,q*.92,y))
    po=[]; m=[flat('campbox',(.16,.095,.045),.9),flat('pinei',(.10,.13,.045),.9)]
    for i in range(10): x=(-1)**i*(4.2+(i*1.7)%4); o=build('post',[(*tube((0,0,0),(0,0,2.8),.06,.05,7),0),(*box((0,0,2.5),(.9,.06,.08)),0)] if i%3 else [(*tube((0,0,0),(0,0,.9),.8,.1,9),1)],m,0); po.append((o,x,i*4.))
    def f(t,u):
        j=.06*bk(t,8)+.008*sin(t*40); rl=.8*sin(t*6); M=Matrix.Translation((0,0,.02+j))@Matrix.Rotation(radians(rl),4,'Y'); J.matrix_world=M; [setattr(o,'matrix_world',Matrix.Translation((x,y,.42))@Matrix.Rotation(-t*24,4,'X')) for o,x,y in Wh]; [setattr(o,'location',(x,-6+(y+t*13)%40,-.05)) for o,x,y in po]
        s=ss(.70,.98,t); dr=s; h=dict(rh=dict(p=lerp((-.42,-.62,1.12),(-.18,-.68,1.46),dr),d=(.45,-.7,.5),n=(1,0,.2),pole=(-1,.2,-.6)),lh=dict(p=(.40,-.50,1.08),d=(-.1,-1,.0),n=(0,0,-1),pole=(1,.2,-.4))); rt=np.array((-.46,.40,-.02+j))
        B.pose(root=rt,yaw=0,hips=(0,0,.26-.30),chest=(0,-6*dr,rl*2),head=(-12*(1-dr),4-24*dr,4*sin(t*2*pi)),jaw=.12+.30*dr,lid=.05+.55*dr,brow=-.1,ears=.2*bk(t),lf=dict(p=(.24,-.50,.62)),rf=dict(p=(-.24,-.50,.62)),**h); hw=np.array(B.P['hand_r'])+B.R['hand_r']@n(B.rest_hand['r'])*.13; mo=np.array(B.P['head'])+B.R['head']@np.array([0,-.44,-.02]); d=n(lerp((0,-.1,1.),mo-hw+[0,0,.02],dr)); xx=n(np.cross([0,1.,0],d)); e=np.eye(4); e[:3,:3]=np.stack([xx,np.cross(d,xx),d],1)*bk_; e[:3,3]=hw-d*.10+[0,-.05,0]; bt.matrix_world=Matrix(e.tolist())
        D.pose(root=(.46,.52,.30+j),hips=(0,0,-.30),chest=(0,4,0),head=(lerp1(-34,-8,ss(1.2,1.6,t)),2,0),lh=dict(p=(.17,-.52,1.14),pole=(1,.2,-.6),d=(-.2,-.6,.7),n=(-.5,-.8,0)),rh=dict(p=(-.17,-.52,1.14),pole=(-1,.2,-.6),d=(.2,-.6,.7),n=(.5,-.8,0)),lc=.9,rc=.9,lf=dict(p=(.15,-.55,.42)),rf=dict(p=(-.15,-.55,.42)),expr={**HAP,'open':.5})
        for i in range(14): q=((t*1.6+i/14)%1); FX.append(dict(k='smoke',p=[(-1)**i*(1.1+q*1.2),1.6+q*9,.3+q*1.2],s=float(.4+1.6*q),a=float(.45*(1-q)*min(1,q*8)),c=(.62,.42,.22),i=i%8,r=float(i+t)))
        cam(lerp((-1.25,-4.5,2.05),(-.85,-3.7,2.10),E(u)),(-.10,.2,1.36),42,.006,t,roll=1.2*sin(t*3))
    return 1,'iran',f
@shot
def s09():   # the ship: no animals
    lightb('dawn'); build('dock',[(*box((0,6,-.15),(40,24,.3)),0)]+[(*box((x,6,.02),(.05,24,.03)),1) for x in np.arange(-19,20,1.2)],[flat('dockw',(.17,.125,.095),.9,var=(1.5,.25)),flat('dockd',(.05,.035,.03),.9)],0,False)
    hv=[]; xs=np.linspace(-34,30,40); V=[(x,19-1.2*(max(z,0)/9)**1.5,z+(2.2*((x+2)/30)**2)*(z>8)) for z in(-1,2.6,2.8,9) for x in xs]; F=[[r*40+i,r*40+i+1,(r+1)*40+i+1,(r+1)*40+i] for r in range(3) for i in range(39)]; o=mesh_obj('hull',np.array(V),F,flat('hullg',(.17,.19,.235),.5),0)
    it=[(*box((-4,22,12),(18,5,4)),0),(*box((-6,22,16),(10,4,4)),0),(*tube((-2,22,17),(-1.4,22,25),1.5,1.4,20),1),(*tube((-9,22,17),(-8.4,22,24),1.5,1.4,20),1),(*tube((14,22,9),(14,22,28),.2,.1),2)]+[(*tube((-30+i*3.2,17.6,6.6),(-30+i*3.2,17.4,6.6),.32,.32,14),2) for i in range(18)]+[(*box((3.1,12.5,3.3),(1.6,11.5,.12),ax([1,0,0],.52)),3)]; build('ship',it,[flat('hullw',(.42,.40,.38),.6),flat('hullf',(.42,.06,.035),.5),flat('hulld',(.03,.03,.04),.5),flat('dockp',(.26,.17,.10),.9)],.02)
    B=woj(); P=pol(0,'beret'); O=pol(3,'pilotka'); u=uniform('canada'); q=build('sgn',[(*box((0,0,1.62),(1.15,.05,.62)),0),(*tube((0,.04,-.7),(0,.04,1.4),.04),1)],[flat('signw',(.62,.58,.48),.8),flat('campbox',(.16,.095,.045),.9)],.01); q.location=(.30,2.2,.62); t1=text('NO',(.30,2.168,2.36),.24,(.55,.03,.03),(pi/2,0,0)); t2=text('ANIMALS',(.30,2.168,2.12),.22,(.03,.03,.04),(pi/2,0,0))
    def f(t,u):
        h=1-(1-np.clip(t/.10,0,1))**2; s=ss(.95,1.3,t); O.pose(root=(.72,-.10,0),yaw=-78,chest=(0,-3,0),head=(4,-10,5*sin(t*2*pi)),lh=dict(p=(.14,-.18-.36*h,1.32),pole=(1,.3,-.6),d=(-.1,-.25,1),n=(0,-1,0)),lc=.05,rh=dict(p=(-.24,-.10,.98),pole=(-1,.4,0),d=(.8,-.2,-.3),n=(1,0,0)),expr={'downL':.9,'downR':.9,'open':.35*hit(t,[0,1.],3),'frown':.5}); B.pose(root=(-.62,.15,0),yaw=40-12*s,hips=(0,0,-.05),chest=(0,4*s,0),head=(lerp1(28,-20,s),4+10*s,8*s),sad=.15+.85*s,brow=0,ears=.8*s,lid=.05,jaw=.02,blink=max(0,1-abs(t-.8)/.09)); P.pose(root=(-1.10,1.05,0),yaw=24,head=(lerp1(20,-28,0)+34*ss(1.,1.3,t),4,0),expr={'innerL':.8,'innerR':.8,'open':.2*s},rh=None)
        for i in range(10): g=(t*.35+i/10)%1; FX.append(dict(k='smoke',p=[-1.4+g*9,22,25+g*9],s=1.4+4*g,a=.6*(1-g),c=(.14,.10,.12),i=i%8,r=i+g))
        cam(lerp((.15,-5.6,1.25),(.0,-5.0,1.32),E(u)),(.05,0,1.42),41,.004+.02*np.exp(-t*8),t)
    return 1,'dawn',f
@shot
def s10():   # so they made him a soldier: the stamp falls at .5, the paw at 1.5
    room_(); light('room'); world((.50,.42,.36),.5); lampp((.7,-1.4,2.3),130,(1,.80,.56),.5); lampp((-1.4,.4,2.2),50,(1,.62,.34),.4); sun((40,0,-30),1.6,(1,.84,.66),.2); wd=flat('desk',(.20,.080,.028),.5,var=(5,.3)); build('desk',[(*box((0,-.55,.74),(2.6,1.3,.07)),0),(*box((0,-.45,.37),(2.4,.9,.70)),0)],[wd],.01); B=woj(hat=None); O=pol(3,'pilotka')
    build('paperb',[(*box((0,-.72,.780),(.56,.72,.006)),0),(*box((-.17,-.52,.785),(.15,.18,.003)),2)]+[(*box((.08,-.50-.05*i,.785),(.26,.010,.002)),1) for i in range(3)]+[(*box((.0,-.74-.05*i,.785),(.44,.008,.002)),1) for i in range(3)],[flat('paperb',(.80,.77,.66),.9),flat('ink',(.10,.10,.12),.9),flat('inkp',(.30,.17,.08),.9)],0); text('SOLDIER’S BOOK',(0,-.405,.786),.052,(.05,.05,.07)); text('PTE. WOJTEK',(0,-.665,.786),.062,(.05,.05,.07)); rj=text('ENLISTED',(-.0,-.845,.792),.098,(.62,.02,.03),(0,0,radians(9)))
    pp=build('paw',[(*tube((.16,-.965,.784),(.16,-.965,.787),.050,.050,20),0)]+[(*tube((.16+.062*sin(a),-.965+.075*cos(a),.784),(.16+.062*sin(a),-.965+.075*cos(a),.787),.018,.018,12),0) for a in(-1.,-.5,0,.5,1.)],[flat('inkb',(.05,.03,.12),.8)],0); st=build('stampo',[(*box((0,0,.02),(.26,.12,.04)),0),(*tube((0,0,.04),(0,0,.15),.024,.036,12),1)],[flat('gunmetal',(.03,.033,.042),.45),wd],.004)
    def f(t,u):
        dn=ss(.36,.50,t); up=ss(.60,.85,t); z=.80+.62*(1-dn)+.62*up; sx=.55*up; sp=np.array((sx,-.845-.0*up,z)); st.matrix_world=Matrix.Translation(sp)@Matrix.Rotation(radians(9),4,'Z'); rj.hide_render=bool(t<.499); O.pose(root=(.95,.35,0),yaw=-38,chest=(0,22,0),head=(8,22,0),rh=dict(p=(euler(-38).T@(sp+[0.02,.05,.17]-[.95,.35,0]))/O.scale,pole=(-1,.4,-.2),d=(-.1,-.45,-.8),n=(0,-.3,-1)),rc=.8,expr={'smile':.6,'downL':.3,'downR':.3})
        a=ss(1.34,1.50,t); b=ss(1.68,1.9,t); pz=lerp1(1.35,.895,a)+.42*b; pp.hide_render=bool(t<1.499); py=lerp1(-.55,-.93,a)+.15*b; r0=np.array((-.12,.42,0)); Y=euler(-4); B.pose(root=r0,yaw=-4,hips=(0,0,-.06),chest=(0,18+10*a*(1-b),0),head=(-4,14+6*a*(1-b),4),jaw=.10+.3*b,ears=.2,brow=-.1,rh=dict(p=(-.42,-.62,.93),d=(.2,-1,-.1),n=(0,0,-1)),lh=dict(p=Y.T@(np.array((.18,py,pz))-r0),d=(-.0,-.75,-.55),n=(0,-.3,-1),pole=(1,.4,.2)))
        s=E(np.clip((t-.95)/.35,0,1)); k=np.exp(-(t-.5)*9)*(t>=.5)+np.exp(-(t-1.5)*9)*(t>=1.5); cam(lerp((0,-2.0,2.12),(.05,-2.45,1.72),s),lerp((0,-.70,.80),(0,-.20,1.22),s),lerp1(34,48,s),.003+.03*k,t)
    return 1,'room',f
@shot
def s11():   # the gun in profile, two shots
    field('red',14,h=30,x0=10); G=Gun((-.55,0,0),74,14,4); P=pol(1); T=GUNS['s11']
    def f(t,u):
        k=G.put(t,T,4.2); gunner(P,(-1.45,-1.25,gz(-1.45,-1.25)-.02),110,t,hit(t,T,6)); cam(lerp((-.1,-7.9,1.15),(.1,-7.4,1.2),u),(-.05,0,1.45),52,.010+sh('s11',t,.07),t); fires(t,[(-4,9,.1,1.)])
        FX.append(dict(k='smoke',p=[1.5,-.4,.3],s=1.2,a=.3*hit(t,T,3),c=(.4,.28,.2),i=2,r=t))
    return .5,'red',f
@shot
def s12():   # shells fall on every eighth
    field('red',17,h=24,x0=-12); P=[pol(0),pol(2),pol(3,lod=0)]; C=Clip('16_35')
    def f(t,u):
        booms('s12',t,[(-3.2,5.5,.1),(3.2,5.,.1),(-1.2,10.,.1),(3.8,10,.1)],1.35,3)
        for i,(h,x) in enumerate(zip(P,(-.62,.58,.05))): y=(-.2,.7,2.6)[i]-t*3.2; h.pose(**C.play(h,(t+.3*i)%1.2+.1,travel=False,root=(x,y,gz(x,y)-.02),yaw=(-6,6,0)[i],lean=14,expr={**FEAR,'open':.6}))
        cam(lerp((.2,-5.4,.75),(.1,-5.2,.85),u),(0,0,1.20),44,.012+sh('s12',t,.07),t); fires(t,[(-5,10,.1,1.2),(5.6,11,.1,1.2)])
    return .5,'red',f
@shot
def s13():   # at first he hid in a tree
    field('dusk',19,trees=((-8,18,8),(9,20,9)),h=26,x0=18); w=flat('trunkb',(.095,.055,.036),.95,var=(6,.3)); it=[]; p=np.array((0,0,-.2))
    for i in range(7): q=np.array((.10*sin(i*1.3),.05*cos(i),.75*(i+1)-.2)); it.append((*tube(p,q,.25-.022*i,.25-.022*(i+1),12),0)); p=q
    for z,a,l in((1.55,.3,1.5),(1.7,2.9,1.3),(3.6,.7,1.7),(3.9,2.4,1.6),(4.6,1.4,1.2)): it.append((*tube((0,0,z),(cos(a)*l,sin(a)*l*.7,z+l*.45),.10,.025,8),0))
    build('treeb',it,[w],0); B=woj(); P=pol(1); L=flame_glow((2,-3.4,3.2),160,(1,.72,.44),.5)
    def f(t,u):
        k=hit(t,[0,1.],5); tr=.010*sin(t*70)*(.4+k); r=(.60+tr,-.10,1.62-.05*k); B.pose(root=r,yaw=-72,hips=(0,0,-.16),chest=(0,8+5*k,0),head=(lerp1(62,38,ss(.55,.85,t)),6+10*k,0),sad=.9,ears=1.,lid=-.1,jaw=.10+.25*k,lh=dict(p=(.20,-.72,1.42),d=(-.8,-.5,.2),n=(-.4,.8,0),pole=(1,0,-.3)),rh=dict(p=(-.20,-.72,1.30),d=(.8,-.5,.2),n=(.4,.8,0),pole=(-1,0,-.3)),lf=dict(p=(.26,-.40,.34),d=(-.2,-1,.4),pole=(1,-.4,.3)),rf=dict(p=(-.26,-.40,.26),d=(.2,-1,.4),pole=(-1,-.4,.3)))
        P.pose(root=(-.95,-1.2,gz(-.95,-1.2)-.02),yaw=140,chest=(0,-10,0),head=(6,-26,0),lh=dict(p=(.42,-.40,1.62),pole=(1,.3,-.5),d=(0,-.5,1),n=(0,-1,0)),rh=dict(p=(-.38,-.34,1.50),pole=(-1,.3,-.5),d=(0,-.5,1),n=(0,-1,0)),expr=SHOUT); booms('s13',t,[(-4.6,7,.1),(4.4,6.,.1)],2.,7); fires(t,[(-5.6,9,.1,1.),(5.4,9,.1,1.1)])
        cam(lerp((.6,-7.0,1.6),(.4,-6.2,2.2),E(u)),lerp((.10,0,2.0),(.18,0,2.6),E(u)),44,.008+sh('s13',t,.045),t)
    return 1,'dusk',f
@shot
def s14():   # then he picked up a crate: the lift is on beat 3
    field('red',21,h=28,x0=-8); B=woj(); C=crate(); S2=[crate('c%d'%i) for i in range(5)]; P=pol(2); K=flame_glow((1.4,-3.,2.2),110,(1,.72,.44),.5)
    for o,(x,y,z,a) in zip(S2,((-1.05,.2,.16,8),(-1.75,.25,.16,-6),(-1.38,.2,.49,3),(1.35,.7,.16,-20),(1.45,.7,.49,-8))): o.matrix_world=Matrix.Translation((x,y,z+gz(x,y)))@Matrix.Rotation(radians(a),4,'Z')
    def f(t,u):
        g=gz(0,0); V=1.1; w=t<.5; y=1.35-V*min(t,.75); ws=walk(min(t,.75),V); a=ss(.62,.96,t); b=ss(1.0,1.28,t); o=1.06*sin(pi*0)+.06*np.exp(-max(0,t-1.)*6)*(t>1.); cz=lerp1(.16,1.12,b)-.05*o; cy=lerp1(-.80,-.70,b); W=dict(ws) if t<.75 else dict(lf=dict(p=(.30,-.10,.115),pole=(.4,-1,0)),rf=dict(p=(-.30,.06,.115),pole=(-.4,-1,0)))
        cr=a*(1-b); W.update(hips=np.array(ws['hips'])*(1-a)+[0,.10*cr,-.34*cr-.05*b*np.exp(-max(0,t-1.2)*5)],chest=(0,lerp1(4,46,a)*(1-b)-4*b,0),pelvis=(0,18*cr,0)); h=hold((0,cy,cz+.03)); h0={'lh':np.array((.50,-.20,.85)),'rh':np.array((-.50,-.20,.85))}
        for k in h: h[k]['p']=lerp(h0[k],h[k]['p'],a)
        W.update(h); B.pose(root=(0,y,g),head=(0,lerp1(6,24,a)*(1-b)-4*b,0),jaw=.05+.7*ss(.88,1.02,t)*(1-ss(1.35,1.6,t)),brow=.4+.6*a,**W); y1=1.35-V*.75; put(C,(0,y1,g),0,(0,cy,cz)); 
        P.pose(root=(1.30,-.35,gz(1.3,-.35)-.02),yaw=-60+0,chest=(0,-6*b,0),head=(0,4-8*b,0),expr={**WOW,'open':.15+.55*b},hips=(0,0,-.04)); booms('s14',t,[(-4.,9,.1),(4.4,8,.1)],1.8,2); fires(t,[(-4.6,8,.1,1.),(4.9,9,.1,1.)]); 
        if t<.75: stepdust(t,lambda q:(.2,1.0-V*q,.05))
        cam(lerp((-.30,-4.7,.95),(.0,-3.7,1.0),E(u)),lerp((0,.2,.95),(0,.2,1.30),E(np.clip((t-.6)/.6,0,1))),44,.008+sh('s14',t,.02)+.04*hit(t,[1.],7),t)
    return 1,'red',f
def runby(nm,look,seed,A,yaw,V,camf,P,s=2.,x0=0,ph=0.,extra=None,h=26):
    """one half-bar shot of him carrying a crate past the camera"""
    field(look,seed,h=h,x0=x0); B=woj(); C=crate(); K=flame_glow((0,0,0),90,(1,.72,.44),.5); D=euler(yaw)@np.array([0,-1.,0]); ex=extra() if extra else None
    def f(t,u):
        p=np.array(A,float)+D*V*t; p[2]=gz(p[0],p[1]); carry(B,C,t+ph,p,yaw,V,brow=.8,jaw=.06,head=(0,2,0)); K.location=p+euler(yaw)@np.array([.9,-2.2,2.]); booms(nm,t,P,s,seed); stepdust(t,lambda a:np.array(A)+D*V*a); fires(t,[(-5,10,.1,1.1),(5.5,11,.1,1.2)]); 
        if ex: ex(t,u,p)
        a,b,fv=camf(t,u,p); cam(a,b,fv,.010+sh(nm,t,.05)+.02*bk(t),t)
    return BB.DUR.get(nm,1),look,f
@shot
def s15(): return runby('s15','raid',23,(1.6,0,0),-88,1.5,lambda t,u,p:((p[0]-.4,-4.6,1.0),(p[0]-.1,0,1.25),44),[(-3.8,8,.1),(3.4,9,.1)],1.35,14)
@shot
def s16(): return runby('s16','red',27,(0,2.4,0),0,1.6,lambda t,u,p:((.80,p[1]-3.5,.45),(0,p[1],1.42),46),[(-3.2,7,.1),(3.,6.5,.1)],1.6,-15,1.)
@shot
def s17():   # hands it over on beat 2
    field('night',29,h=26,x0=-14); B=woj(); C=crate(); P=pol(1); G=Gun((3.0,2.4,0),160,22,3); K=flame_glow((.2,-2.8,2.2),120,(1,.74,.46),.5)
    def f(t,u):
        s=ss(.28,.50,t); g=gz(0,0); d=ss(.50,.62,t); c=np.array((lerp1(-.18,.16,s),-.05,1.10-.09*np.exp(-max(0,t-.5)*8)*(t>=.5))); B.pose(root=(-.86,0,g),yaw=90,chest=(0,4+10*s,0),head=(0,4,0),brow=.6,jaw=.1,hips=(0,0,-.05),lf=dict(p=(.22,-.22,.115)),rf=dict(p=(-.22,.16,.115)),**{k:v for k,v in hold((0,-(c[0]+.86),c[2]),.24,.10).items()}); C.matrix_world=Matrix.Translation(c+[0,0,g])@Matrix.Rotation(radians(90),4,'Z'); q=euler(-90).T@(c-[.86,0,0]); P.pose(root=(.86,0,g-.02),yaw=-90,hips=(0,0,-.04-.12*np.exp(-max(0,t-.5)*6)*(t>=.5)),chest=(0,8-14*d,0),head=(0,-6,0),lh=dict(p=(q[0]+.20,q[1]+.02,q[2]-.12),pole=(1,.2,-.8),d=(-.2,-1,.1),n=(-.6,0,1)),rh=dict(p=(q[0]-.20,q[1]+.02,q[2]-.12),pole=(-1,.2,-.8),d=(.2,-1,.1),n=(.6,0,1)),expr={**WOW,'grit':.8*d,'open':.3*(1-d)}); G.put(t,[],3.); booms('s17',t,[(-3.6,9,.1)],1.4,4); fires(t,[(-4,9,.1,1.)]); cam(lerp((.15,-5.3,1.12),(.05,-4.9,1.2),u),(0,0,1.30),42,.008+.05*hit(t,[.5],7),t)
    return .5,'night',f
@shot
def s18():   # straight into the muzzle
    field('red',31,h=22,x0=16); G=[Gun((.0,2.6,0),14,15,5),Gun((-3.6,5.,0),14,18,6)]; P=pol(0,lod=0); T=GUNS['s18']
    def f(t,u):
        G[0].put(t,[T[0],T[1]],3.0,2200); G[1].put(t,[T[1]],3.); gunner(P,(-1.25,3.6,gz(-1.2,3.6)),10,t,hit(t,T,6)); cam(lerp((-1.9,-5.8,.9),(-1.7,-5.3,.95),u),(.15,1,1.75),50,.010+sh('s18',t,.09),t)
    return .5,'red',f
@shot
def s19():   # one very close hit, then silence
    field('raid',33,h=24,x0=6); P=[pol(0),pol(2)]; C=[crate(),crate('c2')]; L=flame_glow((0,4,2.4),0,(1,.5,.2),1.4); K=flame_glow((0,-2.9,1.4),45,(1,.62,.36),.4); [setattr(o,'location',(x,y,z)) for o,(x,y,z) in zip(C,((-1.9,.6,.2),(1.95,.4,.2)))]
    def f(t,u):
        d=np.exp(-t*2.6); s=ss(.55,1.3,t)
        for i,(h,x,a) in enumerate(((P[0],-.62,20),(P[1],.66,-22))):
            sl=lerp1(1,0,s); h.pose(root=(x,-.2+.1*i,gz(x,0)-.02),yaw=a+lerp1(0,120 if i==0 else -120,s),hips=(0,.05,-.46+.06*s),chest=(0,34-18*s,0),head=(lerp1(0,(30,-30)[i],s),20-22*s,0),lf=dict(p=(.19,-.34,.075)),rf=dict(p=(-.19,.26,.075)),expr={**FEAR,'open':.2+.3*s,'slitL':.8*(1-s),'slitR':.8*(1-s),'innerL':1,'innerR':1},**(dict(lh=dict(p=(.13,.02,1.36-.20),pole=(1,-.3,-.2),d=(-.6,.3,.7),n=(-.5,0,-1)),rh=dict(p=(-.13,.02,1.36-.20),pole=(-1,-.3,-.2),d=(.6,.3,.7),n=(.5,0,-1))) if s<.5 else {}))
        boom((0,5.,.3),t,0,3.2,3); boom((-1.4,6.4,.3),t,.03,2.4,7); L.data.energy=16000*np.exp(-t*5)+500*(1+.3*sin(t*20)); smoke((-1.2,3.6,.2),t+3,4,16,4.,(1.,0),1.2,3.2,5.,(.16,.075,.060),.75*min(1,t*2)); smoke((1.2,3.6,.2),t+3,14,16,4.,(-1.,0),1.2,3.2,5.,(.16,.075,.060),.75*min(1,t*2)); fires(t,[(-3.,5,.1,.8),(3.2,5.4,.1,.9)],False)
        cam(lerp((.05,-4.3,.95),(.0,-3.8,1.05),E(u)),(0,1,1.28),46,.004+.12*np.exp(-t*4),t)
    return 1,'raid',f
@shot
def s20():   # and he keeps walking
    field('raid',33,h=24,x0=6); B=woj(); C=crate(); P=[pol(0),pol(2)]; K=flame_glow((1.3,-3.2,2.1),130,(1,.70,.42),.5); L=flame_glow((0,5,2.2),500,(1,.45,.16),1.2); V=1.25
    def f(t,u):
        y0=2.7; r=(0,y0-V*t,gz(0,y0-V*t)); g=ss(.98,1.10,t)*(1-ss(1.6,1.8,t)); carry(B,C,t,r,0,V,head=(0,4-6*g,0),brow=.95,jaw=.04+.75*g,ears=.4*g); stepdust(t,lambda a:(.2*(1 if int(a/BT)%2==0 else -1),y0-V*a-.3,.05),(.30,.14,.09),.6)
        for i,(h,x,y,a) in enumerate(((P[0],-1.02,-.35,150),(P[1],1.05,-.25,-148))): h.pose(root=(x,y,gz(x,y)-.02),yaw=a,hips=(0,0,-.36+.24*u),chest=(0,14-10*u,0),head=(0,-6,0),lf=dict(p=(.19,-.24,.075)),rf=dict(p=(-.19,.20,.075)),expr={**WOW,'open':.5})
        fires(t,[(-2.4,5,.1,1.1),(2.5,5.2,.1,1.2),(-.4,7,.1,1.4)]); smoke((-.9,3.7,.2),t+2,5,14,4.,(.9,-.1),1.,2.6,4.,(.26,.11,.08),.6*(1-.8*u)); smoke((1.,3.7,.2),t+1,8,14,4.,(-.9,-.1),1.,2.6,4.,(.26,.11,.08),.6*(1-.8*u)); booms('s20',t,[(-3.6,8,.1)],1.8,3)
        cam(lerp((.0,-5.5,.55),(.0,-4.9,.70),E(u)),(0,r[1]*.6,1.40),44,.008+.03*bk(t,9),t)
    return 1,'raid',f
@shot
def s21():   # chain: crate in, shot out, on every beat
    field('raid',37,h=30,x0=12); G=[Gun((2.0,4.2,0),168,20,1),Gun((-1.9,5.2,0),176,22,2)]; T=GUNS['s21']; B=woj(); C=[crate('q%d'%i) for i in range(3)]; P=[pol(1),pol(3)]; K=flame_glow((-.2,-3.2,2.2),130,(1,.74,.46),.5)
    def f(t,u):
        G[0].put(t,T[::2],3.8); G[1].put(t,T[1::2],3.4); g=gz(0,0); q=(t+.5)%1.; s=ss(.10,.48,q)*(1-ss(.62,.98,q)); yw=lerp1(-58,58,s); hs=hold((0,-.68,1.10)); B.pose(root=(0,0,g),yaw=yw,hips=(0,0,-.05-.05*bk(t,7)),chest=(6*sin(2*pi*t),5,0),head=(0,4,0),brow=.6,jaw=.12+.25*bk(t,6),lf=dict(p=(.27,-.10,.115)),rf=dict(p=(-.27,.08,.115)),**hs)
        n_=int(t+.5); 
        for i,o in enumerate(C):   # crate i travels: from the left man to the bear to the right man
            a=t+.5-i
            if a<0: p=np.array((-1.02,-.42,1.06)); y=62
            elif a<.5: Y=euler(yw); p=Y@np.array((0,-.70,1.10)); y=yw; k=ss(0,.10,a); p=lerp((-1.0,-.42,1.06),p,ss(0,.16,a))
            elif a<1.: p=lerp(euler(58)@np.array((0,-.70,1.10)),(1.02,-.46,1.04),ss(.5,.62,a)); y=58
            else: p=np.array((1.30,-.50,.16)); y=40
            o.hide_render=bool(i>n_+0 or (a>=1.45)); [setattr(c_,'hide_render',o.hide_render) for c_ in o.children]; o.matrix_world=Matrix.Translation(p+[0,0,g])@Matrix.Rotation(radians(y),4,'Z')
        for h,x,y,a,sd in((P[0],-1.42,-.25,76,1),(P[1],1.44,-.30,-76,0)): kk=bk(t,6); h.pose(root=(x,y,gz(x,y)-.02),yaw=a,hips=(0,0,-.06-.05*kk),chest=(0,8+6*kk,0),head=(0,0,0),lh=dict(p=(.22,-.42,1.02),pole=(1,.2,-.8),d=(-.2,-1,.1),n=(-.6,0,1)),rh=dict(p=(-.22,-.42,1.02),pole=(-1,.2,-.8),d=(.2,-1,.1),n=(.6,0,1)),expr={**SHOUT,'open':.6*kk+.1})
        booms('s21',t,[(-.2,14,.1)],1.8,4); cam(lerp((.2,-7.0,1.35),(.05,-6.3,1.4),E(u)),(0,0,1.36),45,.008+sh('s21',t,.045),t)
    return 1,'raid',f
@shot
def s22():   # emblem and corporal
    scamp(11,(.17,.17,.065)); light('garden'); it=[]; truck(it,0,3.6,90); m=CM(); m[0]=flat('camptc3',(.20,.21,.085),.9); m[1]=flat('camptr3',(.17,.18,.07),.6); build('tr',it,m,.01); emblem((1.0,2.50,2.30),.60); B=woj(hat='cap'); O=pol(1,'beret'); P=pol(3,'beret'); st=build('stripe',[(*loft([np.stack([.166*np.cos(a_),.166*np.sin(a_),np.full(28,z)],1) for a_ in [np.linspace(0,2*pi,28,endpoint=False)] for z in(-.075,.075)]),1)]+[(*box((sg*.043,-.168,.012+z),(.11,.016,.028),ax([0,1,0],sg*.6)),0) for z in(-.03,.022) for sg in(-1,1)],[flat('stripe',(.85,.80,.66),.8),flat('band',(.17,.115,.040),.9)],.002)
    def f(t,u):
        s=ss(.0,.0+.08,t) if t>0 else 1; k=np.exp(-t*7); g=gz(0,0); sa=ss(.82,1.0,t); B.pose(root=(0,.3,g),yaw=0,hips=(0,0,-.02-.03*k),chest=(0,-5,0),head=(0,-3-3*k,0),brow=.05,jaw=.02+.35*ss(1.05,1.2,t),lid=.08,rh=dict(p=lerp((-.50,-.14,.84),(-.27,-.24,1.80),sa),d=lerp((-.1,-.25,-1),(.75,.1,.55),sa),n=(0,-.6,-.6),pole=(-1,.1,-.2)))
        a_=np.array(B.P['ua_l']); d_=n(a_-np.array(B.P['fa_l'])); fr=n(np.array([.25,-1,0])-d_*np.dot([.25,-1,0],d_)); m_=np.eye(4); m_[:3,:3]=np.stack([np.cross(-fr,d_),-fr,d_],1); m_[:3,3]=a_-d_*.20; st.matrix_world=Matrix(m_.tolist())
        for h,x,a in((O,-1.0,30),(P,.95,-30)): y=.35 if x<0 else 1.6; h.pose(root=(x,y,gz(x,y)-.02),yaw=a*.7,chest=(0,-3,0),head=(-a*.0,-2,0),rh=dict(p=lerp((-.24,-.05,.86),(-.20,-.20,1.62),sa),pole=(-1,.2,-.1),d=lerp((0,-.2,-1),(.75,.0,.65),sa),n=(.3,-.7,-.5)),rc=.05,expr={'smile':.55,**blink(t,(.6,))})
        cam(lerp((-.30,-5.1,1.25),(-.12,-4.5,1.35),E(u)),(.02,.3,1.50),42,.004+.03*k,t)
    return 1,'garden',f
def zoo(seed=3):
    ground((.075,.105,.045),amp=.4,seed=seed,flatr=7); hill((.12,.17,.15),False,80,12,-20,3); hill((.17,.22,.24),False,110,20,25,6); r=rng(4); it=[]
    for x,y,s in((-3.4,3.2,1.5),(-2.1,4.0,1.9),(0,4.6,2.2),(2.3,4.0,1.8),(3.6,3.0,1.4),(-.9,5.4,2.6),(1.4,5.6,2.4)): v,f=box((x,y,s*.42),(s*1.25,s,s*1.05),euler(r.uniform(-30,30)),.62); it.append((v+r.uniform(-.10,.10,v.shape),f,0))
    build('rocks',it,[flat('rock',(.25,.25,.27),.95,var=(2,.25))],.09); it=[]; [pine(it,x,y,h,0) for x,y,h in((-9,14,8),(-6,18,10),(8,15,9),(12,20,11),(4,22,9),(-13,20,10))]; build('pines',it,[flat('pine2',(.030,.075,.045),.9),flat('trunk',(.05,.032,.022),.95)],0,False)
def railing(y,x0=-5,x1=5,h=1.05,gap=.22,z=0): return build('railb',[(*tube((x,y,z),(x,y,z+h),.014,.014,8),0) for x in np.arange(x0,x1,gap)]+[(*tube((x0,y,z+q),(x1,y,z+q),.024,.024,8),0) for q in(.14,h)],[flat('bars',(.030,.045,.040),.5)],0)
SIT=dict(hips=(0,0,-.50),lf=dict(p=(.30,-.56,.17),d=(.25,-.45,.9),pole=(.6,-.3,.7)),rf=dict(p=(-.30,-.56,.17),d=(-.25,-.45,.9),pole=(-.6,-.3,.7)),lh=dict(p=(.24,-.46,.62),d=(-.2,-.7,-.7),n=(0,0,-1),pole=(1,.3,-.2)),rh=dict(p=(-.24,-.46,.62),d=(.2,-.7,-.7),n=(0,0,-1),pole=(-1,.3,-.2)))
@shot
def s23():   # the war ends, the soldiers go, he stays
    zoo(); lightb('scot'); B=woj(grey=.35); P=pol(0,'beret'); railing(-1.35,-7,7,2.5,.26); C=Clip('35_01').loop(); SP=C.sp*(P.L['th']+P.L['ca'])*.985*.8
    def f(t,u):
        g=gz(0,.4); B.pose(root=(0,.4,g),yaw=-14,chest=(0,12,0),head=(20-6*u,14,7),sad=1.,ears=.6,lid=.18,jaw=0,blink=max(0,1-abs(t-1.2)/.12),**SIT); y=-1.9-t*SP; x=.52; P.pose(**C.play(P,(t*.8)%C.per,travel=False,root=(x+.1*t,y,gz(x,y)),yaw=8,head=(-4,16,0),expr={'innerL':1,'innerR':1,'frown':.7}))
        cam(lerp((-.45,-7.6,1.15),(-.42,-7.3,1.15),E(u)),(.10,0,1.08),36,.003,t)
    return 1,'scot',f
@shot
def s24():   # years later: old friends at the fence
    zoo(); lightb('scot',1.05); B=woj(grey=1.,hat=None,collar=False); V=[vet(0),vet(1),vet(2)]; railing(-1.9,-7,7,1.05); q=build('plate',[(*box((0,0,0),(.70,.03,.22)),0)],[flat('signd',(.04,.09,.06),.6)],.01); q.location=(-.12,-1.94,.60); text('WOJTEK',(-.12,-1.958,.60),.13,(.75,.65,.35),(pi/2,0,0)); C=Clip('35_01').loop(); K=lampp((0,-5.2,2.2),60,(1,.86,.70),.5)
    def f(t,u):
        g=gz(0,1.3); B.pose(root=(0,1.3,g),yaw=12,chest=(0,14+2*sin(t*2),0),head=(-24+44*ss(3.0,3.5,t),18-8*ss(2.9,3.4,t),6*(1-ss(3,3.4,t))),sad=.8,ears=.6-.9*ss(2.9,3.1,t),lid=.35-.33*ss(2.9,3.1,t),jaw=.0,blink=max(0,1-abs(t-1.4)/.12),**SIT)
        for i,(h,x) in enumerate(zip(V,(-.86,.66,1.18))):
            w=E(np.clip(t/(1.7+.25*i),0,1)); y=lerp1(-5.6,-2.75-.05*i,w); wl=w<.985; a=C.play(h,(t*.85+i*.35)%C.per,travel=False,root=(x,y,gz(x,y)),yaw=180) if wl else dict(root=(x,y,gz(x,y)),yaw=180+(-24,14,22)[i]); wv=ss(2.2,2.5,t)*(i==0); 
            if not wl: a.update(head=((20,-16,-24)[i],-2,0),rh=dict(p=lerp((-.24,-.10,.86),(-.36,-.24,1.70+.05*sin(t*12)),wv),pole=(-1,.2,-.4),d=lerp((0,-.2,-1),(-.1+.3*sin(t*12),-.2,1),wv),n=(0,-1,0)))
            h.pose(expr={**HAP,'smile':.7},**a)
        cam(lerp((-.12,-8.6,1.55),(-.08,-7.6,1.50),E(u)),lerp((0,-1,1.12),(0,0,1.05),E(u)),36,.003,t)
    return 2,'scot',f
@shot
def s25():   # they call him in Polish and he stands up: on the first beat of the second bar
    zoo(); lightb('garden',.95); B=woj(grey=1.,hat=None,collar=False); V=[vet(0),vet(2)]; K=lampp((.9,-1.9,2.1),70,(1,.86,.66),.5)
    def f(t,u):
        g=gz(0,.6); s=E(np.clip((t-1.55)/.50,0,1)); a=ss(.15,.45,t); w=ss(2.3,2.6,t); wv=sin((t-2.5)*2*pi)*w; L={}
        for k,q in(('lf',1),('rf',-1)): L[k]=dict(p=lerp((q*.30,-.56,.17),(q*.23,-.05,.115),s),d=lerp((q*.25,-.45,.9),(q*.2,-1,0),s),pole=lerp((q*.6,-.3,.7),(q*.3,-1,0),s))
        L['lh']=dict(p=lerp((.24,-.46,.62),(.50,-.20,.86),s),d=(-.1,-.6,-.8),n=(-.3,0,-1),pole=(1,.3,-.2)); L['rh']=dict(p=lerp(lerp((-.24,-.46,.62),(-.50,-.20,.86),s),(-.55+.07*wv,-.24,1.86),w),d=lerp((.2,-.7,-.7),(.25*wv,-.15,1),w),n=lerp((0,0,-1),(0,-1,0),w),pole=lerp((-1,.3,-.2),(-1,.2,-.6),w))
        B.pose(root=(0,.6,g),yaw=6,hips=(0,-.10*sin(pi*s),-.50*(1-s)),chest=(0,14+16*sin(pi*s)-18*s,0),head=(-10*(1-a),lerp1(18,2,a)-6*s,5*wv),sad=.8*(1-a)+.25*(1-s),ears=lerp1(.6,-.1,a),lid=lerp1(.35,.02,a),brow=-.1*s,jaw=.03+.35*s,blink=max([0]+[1-abs(t-x)/.09 for x in(.30,2.2,3.3)]),**L)
        for i,(h,x,a_) in enumerate(((V[0],-.95,152),(V[1],.95,-150))): x+=.55*(1-s)*np.sign(x); wq=sin(t*2*pi*2+i); h.pose(root=(x,-.55,gz(x,-.55)),yaw=a_,chest=(0,-5,0),head=(0,-6-6*s,0),**{('rh' if i==0 else 'lh'):dict(p=((-1 if i==0 else 1)*.42,-.26,lerp1(1.0,1.66,s)+.05*wq*s),pole=((-1 if i==0 else 1),.2,-.4),d=(.25*wq,-.1,1),n=(0,-1,0))},expr={**HAP,'open':.55*hit(t,[0,.5,2.,2.5],3)})
        cam(lerp(lerp((-.05,-3.5,1.02),(-.02,-3.1,1.05),np.clip(t/1.5,0,1)),(.0,-5.7,1.30),E(np.clip((t-1.45)/.7,0,1))),lerp((0,.5,.98),(0,.5,1.42),s),42,.003+.03*hit(t,[2.],7),t)
    return 2,'garden',f
@shot
def s26():   # he marches out of the war, guns on every beat
    field('sunrise',41,h=34,x0=0,trees=((-9,16,8),(9,18,9))); B=woj(hat='cap'); C=crate(); G=[Gun((-2.4,2.6,0),186,24,1),Gun((2.5,3.2,0),174,24,2),Gun((-2.5,7.,0),186,24,3),Gun((2.7,7.6,0),174,24,4)]; P=[pol(i,lod=1) for i in range(4)]; K=flame_glow((0,0,0),120,(1,.80,.54),.5); W=Clip('35_01').loop(); V=1.12; sp=W.sp*(P[0].L['th']+P[0].L['ca'])*.985; T=GUNS['s26']
    def f(t,u):
        y0=3.; r=np.array((0,y0-V*t,gz(0,y0-V*t))); g=hit(t,[5.],3); carry(B,C,t,r,0,V,head=(5*sin(t*1.1),2-6*g,0),brow=.45,jaw=.05+.5*ss(4.95,5.05,t),blink=max([0]+[1-abs(t-x)/.09 for x in(1.7,3.6)])); K.location=r+[1.1,-2.5,2.1]; stepdust(t,lambda a:(.2*(1 if int(a/BT)%2==0 else -1),y0-V*a-.3,.05))
        for i,q in enumerate(G): q.put(t,[x for j,x in enumerate(T) if j%4==i],3.6)
        for i,(h,x,d) in enumerate(zip(P,(-.98,1.0,-1.35,1.4),(.9,1.0,2.7,2.8))): y=r[1]+d; ph=(t*W.per/1.+i%2*0)%W.per; h.pose(**W.play(h,ph,travel=False,root=(x,y,gz(x,y)-.02),yaw=0,expr=GR_))
        booms('s26',t,[(-7,13,.2),(6.4,12,.2),(-2.6,17,.2)],2.6,5); bigsmoke(t,[(-16,38,6,1.),(17,42,8,1.2)],(.45,.30,.28),.35); cam((lerp1(.9,-.35,E(u)),r[1]-lerp1(6.2,3.7,E(u)),lerp1(.60,1.15,E(u))),(0,r[1],lerp1(1.32,1.50,E(u))),44,.006+sh('s26',t,.02)+.018*bk(t),t)
    return 3,'sunrise',f
if __name__=='__main__': run()
