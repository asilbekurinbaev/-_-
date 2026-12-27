"""Leo Major, Zwolle 1945: second film with the same pipeline.   python film_leo.py OUTDIR SHOT[,SHOT]|all [every_nth | f=0.5]"""
import film; from film import *
SHOTS={}; film.SHOTS=SHOTS
def shot(f): SHOTS[f.__name__]=f; return f
film.NORIM=film.NORIM+('cob','fr','win','stuc')
# ---------------------------------------------------------------- cast
LF={'chin/chin-prominent-incr':.5,'chin/chin-width-incr':.45,'head/head-rectangular':.5,'nose/nose-hump-incr':.25,'cheek/l-cheek-bones-incr':.4,'cheek/r-cheek-bones-incr':.4}
def leo(patch=True,hat='brodie',**k): return Human('leo',face=LF,mats=uniform('canada'),hat=hat,patch=patch,star=False,skin=(.64,.36,.245),iris=(.10,.24,.34),stubble=.20,brow=(.035,.018,.010),hair=(.045,.024,.012),**k)
def willy(hat='brodie',**k): return Human('willy',face={'head/head-round':.4,'nose/nose-volume-incr':.4},mats=uniform('canada'),hat=hat,star=False,skin=(.64,.38,.27),iris=(.14,.26,.18),stubble=.10,brow=(.10,.05,.02),hair=(.14,.07,.03),**k)
def canuck(i,lod=0): f,sk,ir,m=VAR[i%4]; return Human('ca%d'%i,face=f,mats=uniform('canada'),hat='brodie',star=False,skin=sk,iris=ir,lod=lod,scale=.97+.02*(i%4),brow=(.05,.028,.015))
def jerry(i,hat='stahl',lod=0,**k): f,sk,ir,m=VAR[i%4]; return Human('je%d'%i,face=f,mats=uniform('german'),hat=hat,star=False,skin=sk,iris=ir,lod=lod,scale=.97+.02*(i%4),brow=(.05,.028,.015),**k)
CV=[(.42,.08,.05),(.10,.22,.42),(.50,.34,.09),(.12,.26,.12),(.46,.42,.36),(.36,.14,.24)]
def civ(i,lod=0):
    f,sk,ir,m=VAR[i%4]; w=i%2==1; u=dict(uniform('suit')); u['top']=flat('civ%d'%i,CV[i%6],.9)
    return Human('cv%d'%i,face={} if w else f,macro=film.W_YOUNG if w else None,mats=u,outfit='coat',hat=None,stubble=0 if w else .1,dirt=0,skin=sk,iris=ir,lod=lod,scale=.93 if w else 1.,belt=False,star=False,hair=[(.20,.10,.03),(.34,.20,.07),(.05,.03,.02)][i%3],brow=(.09,.05,.02))
# ---------------------------------------------------------------- the town
def gable(it,x,y,yaw,w,h,c,r,lit,depth=8.,shop=False):
    """tall narrow Dutch house, front towards -Y before the turn; c = brick material index, 4 trim, 5 roof, 6 lit pane, 7 dark pane, 8 door"""
    A=[]; b=lambda p,s,m: A.append((*box(p,s),m)); b((0,depth/2,h/2),(w,depth,h),c); st=int(r.randint(4,6)); sh=.55
    for i in range(st): ww=w*(1-(i+0.)/st); b((0,.22,h+sh*(i+.5)),(ww,.45,sh),c); b((0,.20,h+sh*(i+1)),(ww+.10,.56,.09),4)
    rz=h+st*sh-.5; V=np.array([[-w/2,.4,h],[w/2,.4,h],[0,.4,rz],[-w/2,depth,h],[w/2,depth,h],[0,depth,rz]]); A.append((V,[[0,3,5,2],[1,2,5,4],[3,4,5]],5))
    n_=2 if w<4.6 else 3; fl=int((h-3.0)//2.6)+1
    for f_ in range(fl+1):
        z=3.0+2.6*(f_-1)+1.35 if f_ else 1.55
        for i in range(n_):
            x0=(i-(n_-1)/2)*w/n_; door=(f_==0 and i==0); on=r.uniform()<lit
            if door: b((x0,-.03,1.15),(1.0,.12,2.3),8); b((x0,-.05,2.42),(1.2,.16,.14),4); continue
            if z>h-.7: continue
            hh=1.55 if f_ else 1.7; b((x0,-.02,z),(1.02,.10,hh),4); 
            for sx in(-1,1):
                for sz in(-1,1): b((x0+sx*.225,-.06,z+sz*hh*.235),(.38,.06,hh*.42),6 if on else 7)
            b((x0,-.10,z-hh/2-.05),(1.2,.26,.09),4)
    b((0,.05,2.85),(w+.02,.30,.10),4); b((w*.28,depth*.45,rz+.1),(.6,.6,1.6),c)
    R=euler(yaw)
    for v,f,m in A: it.append((np.asarray(v)@R.T+np.array([x,y,0]),f,m))
def tmats(): return [flat('clayr',(.34,.085,.045),.9,var=(1.2,.14)),flat('clayo',(.44,.22,.075),.9,var=(1.2,.14)),flat('clayb',(.17,.062,.045),.9,var=(1.2,.14)),flat('stuc',(.50,.40,.27),.9,var=(1.2,.10)),flat('trimw',(.60,.54,.43),.8),flat('roofd',(.075,.045,.050),.9),flat('winl',(1,.6,.2),.4,emit=(1,.50,.14),es=3.2),flat('wind',(.030,.035,.060),.25,spec=.6),flat('trimg',(.035,.095,.065),.6)]
def rowx(it,y,x0,x1,seed,lit=.3,flip=False,gap=None):
    r=rng(seed); x=x0; p=-1
    while x<x1:
        w=r.uniform(3.7,5.6); c=r.randint(4); c=c if c!=p else (c+1)%4; p=c
        if not(gap and gap[0]<x+w/2<gap[1]): gable(it,x+w/2,y,180 if flip else 0,w,r.choice([5.8,7.4,8.6,10.6]),c,r,lit)
        x+=w+.03
def tower(it,x,y,k=1.,hh=4,mm=30):
    """church tower with a clock; the clock face looks to -Y"""
    b=lambda p,s,m,t=1.: it.append((box((0,0,0),s,None,t)[0]*k+np.array([x+p[0]*k,y+p[1]*k,p[2]*k]),box((0,0,0),s)[1],m)); b((0,0,11),(6,6,22),2); b((0,0,22.2),(6.8,6.8,.5),4); b((0,0,25.5),(4.6,4.6,6.4),0); b((0,0,28.8),(5.4,5.4,.4),4); b((0,0,33.5),(4.4,4.4,9),5,.02); b((0,-14,0),(0.01,.01,.01),4)
    for z in(8,14): b((0,-3.02,z),(1.2,.2,3.2),7)
    for s in(-1,1): b((s*1.2,-2.32,25.4),(.9,.15,3.4),7)
    o=np.array([x,y-3.02*k,19*k]); it.append((*tube(o+[0,.05,0],o-[0,.18,0],2.05*k,m=40),4)); it.append((*tube(o,o-[0,.22,0],1.85*k,m=40),6))
    for i in range(12): a=i*pi/6; p=o+np.array([sin(a)*1.55*k,-.24,cos(a)*1.55*k]); it.append((*box(p,(.12*k,.05,.36*k),ax([0,1,0],a)),7))
    for ang,l,w in((2*pi*(hh+mm/60)/12,.95,.22),(2*pi*mm/60,1.45,.14)): d=np.array([sin(ang),0,cos(ang)]); it.append((*box(o+d*l*k*.42-[0,.30,0],(w*k,.06,l*k),ax([0,1,0],ang)),7))
def street(lit=.3,seed=1,clock=(1,10),y0=-16,y1=46,half=5.2,end=True,rub=60,lamps=True,col=(.105,.085,.080)):
    """a street along Y between two rows of gabled houses, church tower at the far end"""
    ground(col,amp=.03,seed=seed,flatr=80); it=[]; r=rng(seed); p=-1
    for s in(-1,1):
        y=y0+r.uniform(0,2)
        while y<y1:
            w=r.uniform(3.7,5.6); c=r.randint(4); c=c if c!=p else (c+1)%4; p=c; gable(it,s*half,y+w/2,-90 if s>0 else 90,w,r.choice([5.8,7.4,8.6,10.6]),c,r,lit); y+=w+.03
        it.append((*box((s*(half-.75),(y0+y1)/2,.08),(1.5,y1-y0,.16)),4 if 0 else 3))
    if end: rowx(it,y1+8,-26,26,seed+3,lit,gap=(-4,4)); tower(it,2.,y1+14,1.25,*clock)
    o=build('town',it,tmats(),0,False); m=flat('cob',(.075,.062,.062),.8); q=[]
    for y in np.arange(y0,min(y1,18),.55):
        for i in range(12): q.append((*box(((i-5.5)*.60+(.3 if int(y/.55)%2 else 0),y,.05),(.54,.49,.05+.02*r.uniform())),0))
    build('cobbles',q,[m],.02,False)
    if lamps:
        for s,y in((-1,-6),(1,2),(-1,10),(1,19)): x=s*(half-1.6); build('lp',[(*tube((x,y,0),(x,y,3.3),.06,.045),0),(*box((x,y,3.55),(.30,.30,.45),None,1.3),1),(*box((x,y,3.84),(.46,.46,.10)),0)],[flat('gunmetal',(.030,.033,.042),.45,.25,bump=(80,.1)),flat('lampg',(1,.6,.2),.3,emit=(1,.55,.18),es=6 if lit>.1 else .02)],0)
    if rub: rubble(rub,(-half+.4,half-.4,y0+2,26),seed,(.05,.34))
def onground(H,x,y): return (x,y,.075)
def flag(w=1.15,h=.72,cols=((.55,.03,.03),(.78,.74,.66),(.035,.10,.40)),nx=14):
    """tricolour on a stick, returns f(base, tilt, t)"""
    ms=[flat('flag%d%s'%(i,c),c,.8) for i,c in enumerate(cols)]; n=len(cols)*2; V=np.zeros(((nx+1)*(n+1),3)); F=[[j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i] for j in range(n) for i in range(nx)]
    me=bpy.data.meshes.new('flag'); me.from_pydata(V.tolist(),[],F); [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index',[j//2 for j in range(n) for i in range(nx)]); me.shade_smooth(); o=bpy.data.objects.new('flag',me); S.collection.objects.link(o); st=build('stick',[(*tube((0,0,-.25),(0,0,1.),.014,.012,8),0)],[flat('wood',(.20,.075,.025),.5,bump=(60,.2),var=(18,.35))],0)
    def f(b,tilt=(0,0,1),t=0,ph=0.,sd=1):
        z=n_(tilt); sx=n_(np.cross([0,-1.,0],z))*sd; yy=np.cross(z,sx); P=[]
        for j in range(n+1):
            for i in range(nx+1): u=i/nx; P.append(np.array(b)+z*(1.-h*j/n)+sx*w*u+yy*(.11*u*sin(u*7-t*9+ph))-z*.10*u*u)
        me.vertices.foreach_set('co',np.array(P).ravel()); me.update(); m=np.eye(4); m[:3,:3]=np.stack([sx,yy,z],1); m[:3,3]=b; st.matrix_world=Matrix(m.tolist())
    return f
n_=film.n
UPH=lambda k=0.: dict(lh=dict(p=(.30,-.10,1.78+k),pole=(1,.2,-.2),d=(-.1,-.05,1),n=(0,-1,0)),rh=dict(p=(-.30,-.10,1.78-k),pole=(-1,.2,-.2),d=(.1,-.05,1),n=(0,-1,0)),lc=.15,rc=.15)
FEAR={'wideL':.9,'wideR':.9,'innerL':.8,'innerR':.8,'open':.25}
CALM={'frown':.35,'downR':.35}
def hip(H,W,yawm=0,**k): aim(H,W,(.06+yawm,-1,-.02),(-.17,-.24,1.10),-.27,**k)
def cellarlight(): world((.26,.19,.17),.7)
# ================================================================ SHOTS
@shot
def s01():
    it=[]; r=rng(2); rowx(it,0,-34,34,11,.42); rowx(it,14,-44,44,12,.3); rowx(it,27,-52,52,15,.3); tower(it,3.5,20,1.15,10,10); build('town',it,tmats(),0,False); ground((.13,.10,.085),amp=.25,seed=2,flatr=1); light('night',1.25); flame_glow((-12,-5,4),1500); flame_glow((11,-4,4),1300,(1,.55,.25))
    def f(t,u):
        cam(lerp((-3,-36,2.4),(-1.0,-29,2.8),E(u)),lerp((1.,0,9.6),(1.6,0,9.2),u),52,.02,t); fires(t,[(-16,-3,.2,.8),(15,-2.5,.2,.7)]); bigsmoke(t,[(-22,34,8,1.),(24,38,9,1.2)],(.05,.04,.065),.5); boom((-26,50,6),t,.5,2.6,3); boom((27,52,6),t,1.45,2.6,5); tracers(t,3,5,[(-30,-20),(30,40),(8,12)],[(24,40),(30,40),(22,34)],1.2,c=(1.2,4,1.6),s=.03)
    return 1,'night',f
@shot
def s02():
    street(.12,4,clock=(9,50),rub=90); light('red'); T=film.tanks(2); G=[jerry(i) for i in range(5)]; M=[mp40() if i%2 else mosin() for i in range(5)]; C=Clip('02_01'); pos=[(.1,15.5),(.3,25.)]; gp=[(-2.3,8.6,.1),(2.4,8.9,.6),(-2.6,11.6,.35),(2.7,12.2,.8),(-2.5,14.8,.2)]
    def f(t,u):
        d=t*1.7
        for i,(h,tu) in enumerate(T): x,y=pos[i]; h.location=(x,y-d,.08+.02*sin(t*9+i*2)); h.rotation_euler=(radians(.7*sin(t*7.3+i)),0,0); tu.rotation_euler=(0,0,.10*sin(t*.9+i*2)); [smoke((x+s*1.2,y+1-d,.1),t*2,i*9+7+s,6,1.2,(s*.5,1.5),.3,1.2,3.,(.30,.17,.12),.3) for s in(-1,1)]
        for i,H in enumerate(G): x,y,o=gp[i]; aim(H,M[i],(.55,-.6,.5),(-.15,-.25,1.08),-.3,**C.play(H,t*1.05+o*.5,travel=False,root=(x,y-t*1.7,.075),arms=False,lean=4,head=(0,3,0),expr=GRIM))
        cam(lerp((-.9,-.6,.62),(-.5,.2,.70),u),lerp((.2,11,2.1),(.1,9,1.85),u),47,.03,t); bigsmoke(t,[(-14,60,8,1.),(13,64,9,1.1)]); fires(t,[(-4.0,20,.2,.8),(4.2,28,.2,.9)])
    return 1,'red',f
def walkin(K,W,C,t,x,y,sp=1.,**k):
    q=dict(C.play(K,(t*sp)%C.per,travel=False,root=(x,y,.075),yaw=0,arms=False)); q.update(k); hip(K,W,**q)
@shot
def s03():
    street(.35,7,rub=70); light('night',1.1); flame_glow((3.2,3,3),700); flame_glow((-2.2,-11.6,2.6),70,(1,.72,.5),.5); K=leo(); W=sten(); C=Clip('35_01').loop(); SP=C.sp*(K.L['th']+K.L['ca'])*.985*.92
    HL=flame_glow((0,0,0),45,(1,.80,.66),.5)
    def f(t,u):
        y=-3.5-t*SP; walkin(K,W,C,t,0,y,.92,head=(4*sin(t*1.3),3,0),expr={**CALM})
        HL.location=(.9,y-2.6,1.9)
        cam(lerp((.75,-9.6,.75),(.5,-9.2,.95),u),(0,y,1.22),42,.012,t); fires(t,[(3.6,7,.2,1.),(-3.8,12,.2,1.2)]); bigsmoke(t,[(-10,54,8,1.),(13,58,9,1.1)],(.05,.04,.065),.55); boom((-3.5,22,3),t,1.05,1.3,4)
    return 1,'night',f
@shot
def s04():
    street(.2,9,rub=0,lamps=False); light('red',.95); fill((.7,-16.7,1.55),20); K=leo()
    def f(t,u):
        K.pose(root=(0,-15,.05),yaw=-4,chest=(-4,-2+breathe(t)*.5,0),head=(8-9*E(u),5-4*E(u),2),expr={**CALM,**blink(t,(.75,))},gaze=(0,-2))
        cam(lerp((.36,-17.20,1.56),(.12,-16.55,1.60),E(u)),(0.02,-15,1.60),31,.006,t); fires(t,[(-3.0,-4,.2,.8),(3.4,0,.2,1.)]); bigsmoke(t,[(-8,54,8,1.),(9,52,10,1.1)]); boom((2.6,4,2),t,.95,1.1,9)
    return 1,'red',f
@shot
def s05():
    # Juno beach
    ground((.36,.25,.13),amp=.5,seed=5,flatr=2,craters=[(3,-10,1.8),(-4,-6,1.6)]); sea=mesh_obj('sea',np.array([[-160,16,.25],[160,16,.25],[160,220,.25],[-160,220,.25]],float),[[0,1,2,3]],flat('floorsea',(.045,.10,.14),.25,spec=.6),0); light('dawn'); it=[]
    for x,y,a in((-3.6,-3,.3),(3.9,1.,1.1),(-6,7,.8),(1.1,10,.2),(7.5,9,1.4)):
        for d in((1,.3,1),(-1,.4,1),(.2,-1,1)): e=n_(ax(UP,a)@np.array(d,float)); c=np.array([x,y,gz(x,y)+.65]); it.append((*tube(c-e*1.05,c+e*1.05,.075,.075,4),0))
    for x,y in((-15,34),(9,40),(27,52)): it+=[(*box((x,y,1.4),(6,13,2.4)),1),(*box((x,y-7.,.9),(4.4,2.6,.2),ax([1,0,0],.45)),1),(*box((x,y+4,3.4),(3,3,2.2)),1)]
    build('hedge',it,[flat('burnt',(.055,.04,.035),.9),flat('trunkship',(.12,.13,.15),.8)],0); K=leo(False); G=[canuck(i) for i in range(3)]; W=[enfield() for _ in range(4)]; C=Clip('16_35'); q=[(-1.5,3.0,.35),(1.55,2.0,.75),(.6,5.6,.1)]
    def f(t,u):
        h=ss(1.12,1.32,t); y=-9.4-min(t,1.2)*2.5; k=C.play(K,(min(t,1.2)*.95)%1.2+.1,travel=False,root=(.1,y,gz(.1,y)-.02),arms=False,lean=14-34*h,head=(0,4-22*h,0),expr={**GRIM,**({'blinkL':1,'blinkR':1,'grit':1} if h>.4 else {})}); aim(K,W[3],(.45+.4*h,-1,-.1+.18*h),(-.17,-.26,1.10+.04*h),-.38,**k)
        for i,H in enumerate(G): x,yy,o=q[i]; a=yy-9.4-t*2.4; aim(H,W[i],(.5,-1,-.15),(-.17,-.26,1.05),-.38,**C.play(H,(t*.95+o)%1.2+.1,travel=False,root=(x,a,gz(x,a)-.02),arms=False,lean=16,crouch=.06))
        cam(lerp((.7,-17.6,1.0),(.5,-16.2,1.25),u),lerp((0,-8,1.3),(.1,-12,1.45),u),44,.03+.12*h*np.exp(-(t-1.15)*3) if t>1.1 else .03,t); bigsmoke(t,[(-22,50,3,1.),(20,60,3,1.2)],(.28,.20,.20),.5); boom((-5.5,-1,0),t,.3,1.0,3); boom((1.35,-12.0,.9),t,1.12,.62,8); tracers(t,3,5,[(-12,12),(-30,-26),(3,5)],[(-9,9),(6,20),(0,1)],.8)
    return 1,'dawn',f
@shot
def s06():
    film.cellar(); cellarlight(); lantern((-1.15,.35,.80)); it=[(*box((-1.15,.35,.74),(.8,.55,.06)),0)]+[(*box((-1.15+a,.35+b,.36),(.05,.05,.72)),0) for a in(-.34,.34) for b in(-.22,.22)]+[(*box((.42,.75,.22),(.60,.50,.44)),0)]; build('crate',it,[flat('crate',(.2,.12,.06),.9,var=(9,.3))],.01); L=flame_glow((-.6,-1.3,1.7),120,(1,.66,.36),.3); flame_glow((1.6,-2.0,2.2),90,(1,.70,.45),.6); flame_glow((0,2.4,2.2),45,(1,.5,.2),.4)
    K=leo(True,None); u_=dict(uniform('coat')); u_['top']=flat('whitec',(.62,.60,.56),.9); D=Human('doc',macro=film.OLDM,mats=u_,outfit='coat',hat=None,skin=(.62,.40,.29),iris=(.12,.22,.30),stubble=.05,dirt=0,hair=(.36,.33,.30),brow=(.26,.23,.20),mous=True,old=True,star=False,belt=False)
    def f(t,u):
        p=ss(.15,.5,t); s=ss(1.0,1.25,t)
        D.pose(root=(-.52,.55,0),yaw=42,chest=(0,6,0),head=(6,6+3*sin(t*5)*(t<1.1),0),lh=dict(p=(.16,-.18,.86),pole=(1,.4,-.3),d=(-.3,-.6,-.6),n=(-1,0,0)),rh=dict(p=lerp((-.22,-.12,.86),(-.44,-.34,1.34),p),pole=(-1,.2,-.6),d=lerp((0,-.5,-1),(-.9,-.5,.05),p),n=(0,-.3,-1)),rc=(.05,.05,1,1,1),expr={'frown':.7,'open':.35*abs(sin(t*9))*(t<1.1),**blink(t,(.7,))},gaze=(0,-4))
        K.pose(root=(.42,.98,0),yaw=-24,hips=(0,.02,-.50),chest=(0,4,0),head=(-20+16*sin((t-1.0)*9)*s*(t<2.0),0,0),lf=dict(p=(.15,-.46,.075),pole=(.35,-1,.8)),rf=dict(p=(-.15,-.44,.075),pole=(-.35,-1,.8)),lh=dict(p=(.17,-.40,.60),pole=(1,.3,-.2),d=(0,-1,-.4),n=(0,-.2,-1)),rh=dict(p=(-.17,-.40,.60),pole=(-1,.3,-.2),d=(0,-1,-.4),n=(0,-.2,-1)),expr={**CALM,'smile':.45*s},gaze=(-10,4))
        L.data.energy=120*(1+.07*sin(t*11)+.05*sin(t*23)); cam(lerp((.15,-2.75,1.35),(.10,-2.35,1.34),E(u)),(-.02,.7,1.24),43,.004,t)
    return 1,'cellar',f
@shot
def s07():
    room(wx=0,ww=1.35,sill=.95,wh=1.5); sandbags((0,.0,.95),3,2,0,2); K=leo(True,'beret'); W=enfield(); light('dusk',.8,25); key(55); square(ruins=False,seed=12,nr=60)
    def f(t,u):
        aimpose(K,W,t,ex={'downR':.8,'frown':.4,'smile':.35*ss(1.1,1.6,t),**{a:b for a,b in blink(t,(.6,)).items()}}); cam(lerp((.16,-1.50,1.66),(.06,-.95,1.64),E(u)),film.eye(K)-[.0,0,.08],36,.004,t)
    return 1,'room',f
@shot
def s08():
    # two scouts walk towards the sleeping town
    it=[]; rowx(it,34,-34,34,11,.45); rowx(it,44,-44,44,12,.35); tower(it,2.2,48,1.05,11,5); build('town',it,tmats(),0,False); ground((.075,.085,.045),amp=.4,seed=8,flatr=2); light('night',1.3); flame_glow((4,-8,3.),500,(.6,.65,1),.8); A=leo(); B=willy(); Wa=sten(); Wb=sten(); Ca=Clip('35_01').loop(); Cb=Clip('02_01'); 
    for i in range(12): x=(-1)**i*rng(i).uniform(3.2,11); y=rng(i+50).uniform(-2,24); tree(x,y,rng(i+9).uniform(4,7),i)
    def f(t,u):
        for H,W,x,o in((A,Wa,.48,.1),(B,Wb,-.52,.55)):
            y=-3+t*1.2; C=Ca; hip(H,W,**C.play(H,(t*.92+o)%C.per,travel=False,root=(x,y,gz(x,y)-.02),yaw=180,arms=False,lean=5,head=((-24 if H is A else 22)*ss(.5,1.,t)*(1-ss(1.5,1.9,t)),2,0)))
        cam(lerp((.25,-8.0,1.0),(.1,-6.8,1.2),u),lerp((0,4,1.75),(0,6,1.9),u),42,.010,t); bigsmoke(t,[(-22,60,8,1.),(24,64,9,1.2)],(.05,.04,.065),.45); boom((-30,70,6),t,1.2,2.4,3)
    return 1,'night',f
def lie(H,x,y,z,yaw,hd=(14,-74,0)):
    """lying on his back, head away from the camera side"""
    H.pose(root=(x,y,z),yaw=yaw,hips=(0,0,-.84),pelvis=(0,-88,0),chest=(0,-84,0),head=hd,lf=dict(p=(.13,-.82,.12),pole=(.2,0,1),d=(.25,-.3,1)),rf=dict(p=(-.12,-.80,.12),pole=(-.2,0,1),d=(-.25,-.3,1)),lh=dict(p=(.46,.12,.07),pole=(1,0,.2),d=(.4,-1,0),n=(0,0,-1)),rh=dict(p=(-.05,.22,.27),pole=(-1,0,.4),d=(.7,-.4,-.2),n=(0,0,-1)),expr={'blinkL':1,'blinkR':1})
@shot
def s09():
    street(.12,13,clock=(12,20),rub=40); light('night',1.2); flame_glow((2.6,-13.2,2.2),110,(1,.60,.32),.5); flame_glow((-2.4,-12.,2.0),60,(.6,.68,1),.6); K=leo(); B=willy(None); hl=build('hatlost',[(*tube((0,0,0),(0,0,.02),.19,.17,28),0),(*tube((0,0,.02),(0,0,.10),.15,.07,28),0)],[flat('canadahelmet',(.085,.095,.032),.34,spec=.6)],.01); hl.location=(1.05,-10.6,.19); hl.rotation_euler=(2.6,.3,0)
    def f(t,u):
        lie(B,-.12,-9.72,.06,-74); up=E(np.clip((t-1.15)/.7,0,1))
        K.pose(root=(-.10,-9.05,.05),yaw=8,hips=(0,.05,-.50),pelvis=(0,16,0),chest=(0,26-22*up,0),head=(0,30-34*up,0),lf=dict(p=(.20,-.22,.075),pole=(.3,-1,.3)),rf=dict(p=(-.15,.42,.13),pole=(-.2,-1,-.2),d=(0,-1,-.9)),lh=dict(p=(.26,-.52,.42),pole=(1,.3,.1),d=(0,-.7,-.6),n=(0,-.3,-1)),rh=dict(p=(-.02,-.56,.36),pole=(-1,.3,.1),d=(.2,-.8,-.5),n=(0,-.3,-1)),expr={**({'innerL':1,'innerR':1} if up<.5 else FIERCE),**blink(t,(.6,))})
        cam(lerp((.55,-13.4,1.15),(.35,-12.8,1.05),E(u)),lerp((.05,-9.4,.62),(-.02,-9.2,.92),up),40,.004,t); fires(t,[(3.4,3,.2,.8)]); bigsmoke(t,[(-10,54,8,1.)],(.05,.04,.065),.5)
    return 1,'night',f
def run_hero(key_=None): return leo(),sten(),Clip('16_35')
@shot
def s10():
    street(.2,5,rub=80); light('red'); fill((.6,-10.,1.6),30); K,W,C=run_hero(); L=flame_glow((0,-8,1.3),0,(1,.7,.35),.3)
    HL=flame_glow((0,0,0),45,(1,.80,.66),.5)
    def f(t,u):
        y=-3.2-t*3.0; hip(K,W,.25*sin(t*4),**C.play(K,(t*.95)%1.2+.1,travel=False,root=(0,y,.06),arms=False,lean=14,expr={**FIERCE,'open':.5})); bpy.context.view_layer.update(); c=(t*12)%1
        if c<.5: muzzle(W,-.50,c/12,.42)
        L.location=(0,y-1,1.2); L.data.energy=22*(c<.5); a=boom((-3.0,4,.3),t,.10,1.5,4); boom((3.2,9,.5),t,.55,1.4,6)
        HL.location=(.9,y-2.6,1.9)
        cam(lerp((.7,-9.0,.62),(.5,-8.6,.72),u),(0,y,1.25),46,.05,t); fires(t,[(3.8,2,.2,1.)]); bigsmoke(t,[(-10,54,8,1.),(12,56,9,1.1)])
    return .5,'red',f
@shot
def s11():
    street(.2,15,rub=0); light('dusk',.9); key(26,(.9,-16.6,2.3)); K=leo(); W=sten(); L=flame_glow((-.05,-16.4,1.5),0,(1,.7,.35),.3)
    def f(t,u):
        c=(t*13)%1; rec=.35*(1-c); aim(K,W,(.14*sin(t*3),-1,-.02),(-.14,-.24+.02*rec,1.24),-.27,root=(0,-15,.05),hips=(0,.03,-.08),chest=(-18,9+rec*2,0),head=(6,4,-3),lf=dict(p=(.17,-.24,.075)),rf=dict(p=(-.2,.26,.075)),expr={**FIERCE,'grit':1.}); bpy.context.view_layer.update(); L.data.energy=16*(c<.5)
        if c<.5: muzzle(W,-.50,c/13,.42)
        for i in range(5): e=((t*13+i)%5)/13; q=np.array([-.16-1.3*e,-15.4+.3*e,1.32+1.7*e-4.9*e*e]); FX.append(dict(k='glow',p=q.tolist(),s=.018,a=1.,c=(1.8,1.1,.4)))
        cam(lerp((.80,-17.35,1.42),(.66,-17.1,1.44),u),(-.02,-15.1,1.40),40,.014,t); fires(t,[(-3.4,-5,.2,.9),(3.7,2,.2,1.)]); bigsmoke(t,[(-10,54,8,1.),(12,56,9,1.1)])
    return .5,'dusk',f
@shot
def s12():
    street(.25,17,rub=80); light('red'); G=[jerry(i) for i in range(5)]; C=Clip('16_35'); q=[(-1.5,-1.5,.1),(.9,-.4,.55),(-.2,2.4,.3),(2.2,2.9,.8),(-2.4,4.4,.0)]; L=flame_glow((0,8,3),0,(1,.6,.25),.6)
    def f(t,u):
        for i,H in enumerate(G): x,y,o=q[i]; y=y-t*2.7; H.pose(**C.play(H,(t*1.0+o)%1.2+.1,travel=False,root=(x,y,.06),yaw=6*(1-x),lean=16,head=(34*sin(t*3+i*2),0,0),expr={**FEAR,'open':.6}))
        a=boom((1.8,9.5,.6),t,.12,1.7,41); b=boom((-3.0,5.5,.4),t,.75,1.5,42); c=boom((3.2,2.5,.4),t,1.4,1.3,43); L.data.energy=9000*max(a,b,c)
        cam(lerp((.5,-9.6,.75),(.2,-9.8,.95),u),lerp((0,0,1.55),(0,-3,1.45),u),46,.05+.10*max(a,b,c),t); fires(t,[(-3.8,10,.2,1.1),(3.9,16,.2,1.2)]); tracers(t,4,8,[(-2,2),(20,24),(1,2)],[(-4,4),(-16,-12),(.5,3)],.7)
    return 1,'red',f
@shot
def s13():
    street(.4,19,clock=(2,40),rub=20); light('night',1.15); flame_glow((1.8,-13.4,2.4),80,(1,.68,.42),.4); flame_glow((-1.8,-12.,2.2),60,(.65,.70,1),.5); K=leo(); W=sten(); O=jerry(1,'beret',1); O2=jerry(3)
    [o.data.materials.__setitem__(0,flat('gcap',(.05,.065,.075),.9)) for o,b,M,k in O.rigid if 'hat' in o.name]
    def f(t,u):
        up=ss(.95,1.25,t); hip(K,W,root=(.42,-10.2,.05),yaw=-66,chest=(0,3+breathe(t)*.4,0),head=(6,2,0),lf=dict(p=(.17,-.20,.075)),rf=dict(p=(-.17,.20,.075)),expr={**CALM,'frown':.6,'open':.35*abs(sin(t*8))*(t<1.)})
        U=UPH(); d=lambda a,b: dict(U[a],p=lerp(b,U[a]['p'],up)); O.pose(root=(-.56,-10.0,.05),yaw=50,chest=(0,-3*up,0),head=(-4,-2-4*up,0),lh=d('lh',(.30,-.06,.85)),rh=d('rh',(-.30,-.06,.85)),lc=.2,rc=.2,expr={**FEAR,'open':.4*up+.1,**blink(t,(.5,))})
        O2.pose(root=(-.10,-7.6,.05),yaw=4,**{**UPH(.03)},head=(0,0,0),expr=FEAR)
        cam(lerp((.03,-14.1,1.46),(-.04,-13.75,1.48),E(u)),(-.08,-10.1,1.36),36,.004,t); fires(t,[(3.4,3,.2,.8)])
    return 1,'night',f
@shot
def s14():
    street(.2,21,clock=(3,5),rub=30); light('dusk'); key(26,(.9,-16.8,2.3)); K=leo(); g=nade(); W=sten(); W.location=(0,0,-9)
    def f(t,u):
        a=ss(.0,.22,t); b=ss(.26,.44,t); p=lerp(lerp((-.30,-.05,1.35),(-.42,.34,1.72),a),(-.20,-.62,1.62),b); d=lerp((0,.3,1),(.1,-1,.1),b)
        K.pose(root=(0,-14.6-.25*b,.05),yaw=lerp(-26,16,b),hips=(0,.0,-.08),chest=(lerp(-26,22,b),lerp(-10,16,b),0),head=(lerp(20,-8,b),2,0),lf=dict(p=(.18,-.34,.075)),rf=dict(p=(-.18,.30,.075)),lh=dict(p=lerp((.30,-.52,1.36),(.30,.02,1.0),b),pole=(1,.3,-.5),d=(0,-1,.1),n=(0,0,-1)),rh=dict(p=p,pole=(-1,.3,-.1),d=d,n=(.2,-.8,.4)),rc=.7 if b<.5 else .15,expr={**FIERCE,'open':.7*b,'grit':0})
        q=t-.36; h=K.P['hand_r']+K.R['hand_r']@(K.J['middle_01_r']-K.J['hand_r']); g.location=h if q<0 else (-.1+.10*q,-15.4-3.6*q,1.75+.9*q-4.*q*q); g.rotation_euler=(q*14 if q>0 else 0,.4,0)
        cam(lerp((.75,-18.3,1.15),(.62,-18.0,1.18),u),(-.02,-14.8,1.32),42,.012,t); fires(t,[(-3.4,-4,.2,.9),(3.7,2,.2,1.)]); bigsmoke(t,[(-10,54,8,1.),(12,56,9,1.1)])
    return .5,'dusk',f
@shot
def s15():
    street(.4,23,clock=(3,5),rub=120); light('night',1.2); L=flame_glow((-2.6,2,4),0,(1,.6,.25),.6)
    def f(t,u):
        q=t-.06; a=boom((-3.9,3.0,3.8),t,.06,1.9,21); boom((-3.0,2.4,.6),t,.16,1.2,22); L.data.energy=14000*max(0,1-q/.55) if q>0 else 0
        cam(lerp((2.6,-9.6,.95),(2.3,-9.2,1.05),u),(-1.6,3,3.2),50,.17*np.exp(-max(q,0)*4)*(q>0)+.01,t); fires(t,[(-4.0,3,4.2,1.),(-3.9,2.,1.2,.9)] if q>.2 else [],False)
    return .5,'night',f
@shot
def s16():
    # the Gestapo headquarters burns, he walks away
    ground((.13,.095,.075),amp=.03,seed=3,flatr=80); it=[]; b=lambda p,s,m: it.append((*box(p,s),m)); b((0,8,6),(17,9,12),2); b((0,3.45,12.2),(17.8,1.,.6),4); b((0,3.42,1.5),(3.2,.5,3.),7); b((0,3.2,3.3),(4.4,1.,.35),4); [b((s*1.9,3.0,1.6),(.4,.4,3.2),4) for s in(-1,1)]
    for z in(2.0,5.6,9.2):
        for i in range(7):
            x=(i-3)*2.35
            if z<3 and abs(x)<2: continue
            b((x,3.46,z),(1.35,.16,2.1),4); b((x,3.38,z),(1.08,.14,1.82),6 if rng(int(i*7+z*3)).uniform()<.72 else 7)
    rowx(it,4,-34,-9,5,.2); rowx(it,4,9.2,36,6,.2); build('hq',it,tmats(),0,False); rubble(80,(-8,8,-8,2.6),4,(.05,.4)); light('red'); LL=[flame_glow((x,1.2,z),900) for x,z in((-5,6),(4,9),(1,3))]; fill((.7,-13,1.7),34); K=leo(); W=sten(); C=Clip('35_01').loop(); SP=C.sp*(K.L['th']+K.L['ca'])*.985*.92
    HL=flame_glow((0,0,0),30,(1,.80,.66),.5)
    def f(t,u):
        y=-7.-t*SP; walkin(K,W,C,t,.1,y,.92,expr=CALM); [l.data.__setattr__('energy',900*(1+.2*sin(t*13+i*2))) for i,l in enumerate(LL)]
        fires(t,[(-4.7,3.,6.2,1.2),(2.35,3.,9.8,1.2),(-7.,3.,2.4,1.),(4.7,3.,5.9,1.1),(0,2.8,3.,1.),(-2.35,3.,9.9,1.1),(7,3,9.6,1.)],False); bigsmoke(t,[(-5,8,12,1.),(4,9,12,1.1)]); boom((4.7,3,6),t,.55,1.5,31)
        HL.location=(.9,y-2.6,1.9)
        cam(lerp((.9,-13.6,.70),(.7,-13.2,.82),u),(0.05,-4,2.75),52,.02,t)
    return 1,'red',f
@shot
def s17():
    street(.15,25,clock=(3,20),rub=30); light('dusk'); key(22,(-.9,-16.8,2.3)); K=leo(); W=sten(); G=[jerry(0,lod=1),jerry(2,lod=1),jerry(3)]
    def f(t,u):
        hip(K,W,root=(.50,-14.9,.05),yaw=172,chest=(0,3,0),head=(0,2,0),lf=dict(p=(.17,-.20,.075)),rf=dict(p=(-.17,.2,.075)))
        for i,(H,x,y,a) in enumerate(zip(G,(-.70,.02,-.42),(-12.9,-12.4,-10.9),(8,-6,2))): s=ss(.02+.08*i,.24+.08*i,t); U=UPH(.02*sin(i)); H.pose(root=(x,y,.05),yaw=a,chest=(0,-4*s,0),head=(4*sin(t*3+i),-3,0),lh=dict(U['lh'],p=lerp((.36,-.2,1.0),U['lh']['p'],s)),rh=dict(U['rh'],p=lerp((-.36,-.2,1.0),U['rh']['p'],s)),lc=.15,rc=.15,expr=FEAR)
        cam(lerp((.05,-17.6,1.72),(-.02,-17.2,1.70),u),(-.05,-12.8,1.36),40,.008,t); fires(t,[(-3.4,-4,.2,.9)]); bigsmoke(t,[(-10,54,8,1.)])
    return .5,'dusk',f
def column(N,t,x0,y0,sp,yaw,C,G,dy=1.25,dx=.95):
    for i,H in enumerate(G):
        r,c=divmod(i,2); R=euler(yaw); p=np.array([x0,y0,0])+R@np.array([(c-.5)*dx+.10*sin(i*3),r*dy+.2*(i%2)-t*sp,0]); k=C.play(H,(t*.92+.23*i)%C.per,travel=False,root=(p[0],p[1],.06),yaw=yaw,arms=False,lean=3,head=(6*sin(t*2+i*2),6,0),expr=FEAR); k.update(UPH(.03*sin(t*5+i))); H.pose(**k)
@shot
def s18():
    street(.35,27,clock=(3,35),rub=20); light('night',1.2); flame_glow((1.6,-13,2.6),90,(1,.66,.40),.5); G=[jerry(i) for i in range(7)]; [setattr(h,'name',h.name) for h in G]; C=Clip('35_01').loop(); K=leo(); W=sten()
    def f(t,u):
        column(7,t,-.55,-10.4,1.15,0,C,G); y=-6.0-t*1.15; walkin(K,W,C,t,1.05,y-1.6,.92,expr=CALM)
        cam(lerp((1.0,-15.0,1.05),(.85,-14.9,1.15),u),(0,-9.6,1.36),44,.010,t); fires(t,[(3.4,5,.2,1.)])
    return .5,'night',f
@shot
def s19():
    film.wallmat; w=wallmat('rw',(.34,.26,.17),(.26,.075,.04),0,.50); fl=flat('floor',(.10,.07,.045),.9,var=(2,.4),bump=(8,.4)); it=[(*box((-2.2,0,1.6),(3.2,.4,3.2)),0),(*box((2.2,0,1.6),(3.2,.4,3.2)),0),(*box((0,0,2.75),(1.3,.4,.9)),0),(*box((0,-3,-.1),(8,8,.2)),1),(*box((-3.4,-3,1.6),(.3,7,3.2)),0),(*box((3.4,-3,1.6),(.3,7,3.2)),0)]; build('door',it,[w,fl],.01,False); t2=[]; rowx(t2,12,-16,16,3,.3); build('town',t2,tmats(),0,False); ground((.105,.085,.08),amp=.03,seed=4,flatr=60).location=(0,2,-.12)
    dl=build('leaf',[(*box((.55,0,1.1),(1.1,.06,2.2)),0),(*box((.55,-.04,.5),(1.0,.04,.14)),0),(*box((.55,-.04,1.6),(1.0,.04,.14)),0)],[flat('doorw',(.13,.075,.04),.8,var=(6,.4),bump=(30,.3))],.006); dl.location=(-.56,-.1,.02); light('night',1.4); flame_glow((1.9,-2.7,2.3),75,(1,.62,.3),.5); flame_glow((-1.2,-2.6,2.0),40,(1,.7,.5),.5); K=leo(); W=sten(); C=Clip('16_35')
    def f(t,u):
        a=ss(.04,.20,t); dl.rotation_euler=(0,0,-radians(5+112*a+4*sin(t*14)*np.exp(-t*3)*a)); s=E(np.clip((t-.0)/.75,0,1)); st=ss(.6,.8,t); k=C.play(K,.12+min(t+.1,.85)*.95,travel=False,root=(.02,1.2-1.8*s,.02),yaw=0,arms=False,lean=8,crouch=.03)
        aim(K,W,(-.05+.35*sin(t*2+1)*st,-1,-.04),(-.17,-.27,1.18),-.27,head=(-10*sin(t*2+1)*st,3,0),expr={**FIERCE,'open':.5},**k)
        for i in range(7): smoke((rng(i).uniform(-.5,.5),-.35,.2+i*.3),max(0,t-.05)+.01,i+70,2,.5,(.2,-1.2),.25,.9,2.4,(.30,.25,.21),.28*np.exp(-max(0,t-.1)*1.1)*(t>.05)) 
        cam(lerp((.75,-3.6,1.0),(.5,-3.15,1.25),E(u)),lerp((0,0,1.25),(0,-.6,1.36),E(u)),43,.05*np.exp(-t*2.5)+.006,t)
    return .5,'night',f
@shot
def s20():
    street(.1,29,clock=(4,5),rub=30); light('dawn'); G=[jerry(i) for i in range(10)]; C=Clip('35_01').loop(); K=leo(); W=sten()
    def f(t,u):
        column(10,t,-.2,-9.2,1.15,-16,C,G,1.2,1.0); y=-3.2-t*1.15; walkin(K,W,C,t,2.35,y-2.2,.92,yaw=-10,expr=CALM)
        cam(lerp((-2.3,-14.4,2.5),(-2.1,-14.2,2.35),u),(.35,-7.0,.95),46,.008,t); bigsmoke(t,[(-14,60,8,1.),(13,64,9,1.1)],(.22,.15,.14),.5)
    return .5,'dawn',f
@shot
def s21():
    street(.03,31,clock=(4,30),rub=70,y1=26,lamps=True); light('dawn'); hl=build('hatlost',[(*tube((0,0,0),(0,0,.02),.19,.17,28),0),(*tube((0,0,.02),(0,0,.12),.165,.08,28),0)],[flat('germanhelmet',(.045,.060,.070),.34,spec=.6)],.01); hl.location=(.35,-11.5,.10); hl.rotation_euler=(.25,.15,0)
    def f(t,u):
        cam(lerp((-.3,-15.2,.55),(-.3,-13.6,1.9),E(u)),lerp((1.2,20,7.5),(2.2,20,15.0),E(u)),46,.004,t); bigsmoke(t,[(-18,70,8,1.),(22,74,9,1.1)],(.30,.20,.19),.4); smoke((-3.2,4,.3),t,5,8,5,(.6,.2),.3,1.4,6,(.30,.21,.19),.3)
    return 1,'dawn',f
@shot
def s22():
    street(.55,33,clock=(10,10),rub=0,y0=-12); light('sunrise'); G=[civ(i,0) for i in range(9)]; q=[(-.75,-9.4),(.35,-9.7),(1.25,-8.9),(-1.6,-8.6),(-.25,-8.1),(1.1,-7.3),(-1.35,-6.9),(2.6,-7.2),(-2.9,-6.5)]; FL={i:flag() for i in(1,3,4,7)}; hang=[flag(2.4,1.5) for _ in range(4)]
    def f(t,u):
        for i,H in enumerate(G):
            x,y=q[i]; j=abs(sin(t*7+i*1.7))*.07; w=.12*sin(t*9+i*2); U=UPH(); U['rh']=dict(U['rh'],p=(-.30+w,-.14,1.80)); U['lh']=dict(U['lh'],p=(.30+w,-.14,1.80)) if i%3 else dict(p=(.26,-.05,.80),pole=(1,.4,-.2),d=(.1,-.3,-1),n=(-1,0,0)); H.pose(root=(x,y,.05+j),yaw=-x*5,chest=(0,-4,0),head=(5*sin(t*4+i),-7,0),expr={'smile':1.,'open':.55,'innerL':.4,'innerR':.4},**U); 
            if i in FL: h=H.P['hand_r']+H.R['hand_r']@(H.J['middle_01_r']-H.J['hand_r']); FL[i](h,(.25*sin(t*5+i),-.1,1),t,i)
        for i,h in enumerate(hang): s=1 if i%2 else -1; h((s*4.9,-3+i*3.6,4.3+.4*(i%3)),(-s*.8,-.15,.75),t,i*2,-s)
        cam(lerp((0,-14.6,1.15),(0,-15.4,1.65),E(u)),lerp((0,-8,1.45),(0,-8,1.75),u),47,.008,t)
    return 1,'sunrise',f
@shot
def s23():
    street(.1,35,clock=(5,20),rub=30); light('dawn'); fill((.8,-13.2,1.8),30); K=leo(); B=willy(None); C=Clip('35_01').loop(); SP=C.sp*(K.L['th']+K.L['ca'])*.985*.72
    HL=flame_glow((0,0,0),45,(1,.80,.66),.5)
    def f(t,u):
        y=-7.-t*SP; k=C.play(K,(t*.72)%C.per,travel=False,root=(0,y,.06),yaw=0,arms=False,lean=-3,head=(0,8,0),expr={'innerL':.9,'innerR':.9,'frown':.3,**blink(t,(1.2,))}); k.update(lh=dict(p=(.30,-.42,1.02),pole=(1,.4,-.6),d=(-.6,-.5,.1),n=(0,-.1,1)),rh=dict(p=(-.30,-.42,1.02),pole=(-1,.4,-.6),d=(.6,-.5,.1),n=(0,-.1,1)),lc=.4,rc=.4); K.pose(**k); b=.012*sin(t*6)
        B.pose(root=(-.12,y-.42,1.08+b),yaw=-90,hips=(0,0,-.86),pelvis=(0,-72,0),chest=(0,-66,0),head=(14,-100,0),lf=dict(p=(.09,-.74,-.34),pole=(0,-.4,1),d=(0,-.7,-.7)),rf=dict(p=(-.09,-.70,-.38),pole=(0,-.4,1),d=(0,-.7,-.7)),rh=dict(p=(-.02,.18,.30),pole=(-1,0,.4),d=(.5,-.6,-.1),n=(0,0,-1)),lh=dict(p=(.26,.46,-.28),pole=(.5,.3,.2),d=(.05,0,-1),n=(-1,0,0)),expr={'blinkL':1,'blinkR':1})
        HL.location=(.9,y-2.6,1.9)
        cam(lerp((.55,-12.6,1.05),(.35,-12.2,1.15),u),(0,y-.1,1.18),42,.006,t); bigsmoke(t,[(-14,60,8,1.),(13,64,9,1.1)],(.30,.20,.19),.4)
    return 1,'dawn',f
def meadow():
    ground((.055,.10,.026),seed=3,amp=.25,flatr=8); it=[]; rowx(it,13,-30,30,41,.0); tower(it,3.4,24,.9,2,10); build('town',it,tmats(),0,False); r=rng(5); lf=flat('leaf',(.075,.16,.03),.8,var=(3,.4)); tk=flat('trunk',(.13,.075,.045),.95)
    for x,y in((-4.8,7.5),(5.2,8.2),(-9,9),(9.5,9)):
        build('tr',[(*tube((x,y,-.1),(x+.1,y,2.2),.17,.11),0)],[tk],0); cc=np.array([[x+cos(a)*q,y+sin(a)*q,3.2+h] for a,q,h in zip(r.uniform(0,6.3,14),r.uniform(0,1.2,14),r.uniform(-.4,1.6,14))]); N=4200; d=r.normal(size=(N,3)); d/=np.linalg.norm(d,axis=1)[:,None]; c=cc[r.randint(0,14,N)]+d*(r.uniform(.25,1,N)**.4*.66)[:,None]; a=r.normal(size=(N,3))+d*.6; a/=np.linalg.norm(a,axis=1)[:,None]; b=np.cross(a,r.normal(size=(N,3))); b/=np.linalg.norm(b,axis=1)[:,None]; e=np.cross(a,b); w=(.085*r.uniform(.6,1.4,N))[:,None]; Q=np.stack([c-b*w,c-e*w*.55,c+b*w,c+e*w*.55],1).reshape(-1,3); mesh_obj('leaves',Q,(np.arange(N*4).reshape(-1,4)).tolist(),lf,0,smooth=False)
    N=24000; xy=np.stack([r.uniform(-4.5,4.5,N),r.uniform(-4.6,7,N)],1); h=r.uniform(.03,.10,N); a=r.uniform(0,6.3,N); q=np.array([gz(*p) for p in xy]); b0=np.stack([xy[:,0]-np.cos(a)*.006,xy[:,1]-np.sin(a)*.006,q],1); b1=np.stack([xy[:,0]+np.cos(a)*.006,xy[:,1]+np.sin(a)*.006,q],1); tp=np.stack([xy[:,0]+r.normal(0,.025,N),xy[:,1]+r.normal(0,.025,N),q+h],1); mesh_obj('grass',np.stack([b0,b1,tp],1).reshape(-1,3),np.arange(N*3).reshape(-1,3).tolist(),flat('grass',(.10,.19,.035),.9,var=(1.5,.35)),0,smooth=False)
    tu=[]; 
    for i in range(170): x=r.uniform(-4.5,4.5); y=r.uniform(1.6,6.5); z=gz(x,y); tu.append((*tube((x,y,z),(x,y,z+.26),.007,.006,5),0)); tu.append((*tube((x,y,z+.25),(x,y,z+.35),.026,.034,7),1+i%3))
    build('tulip',tu,[lf,flat('tulr',(.62,.04,.04),.6),flat('tuly',(.80,.50,.04),.6),flat('tulo',(.80,.22,.03),.6)],0)
@shot
def s24():
    meadow(); light('garden'); O=Human('oleo',macro=film.OLDM,face=LF,mats=uniform('suit'),outfit='suit',hat='beret',patch=True,star=False,skin=(.60,.36,.26),iris=(.10,.24,.34),stubble=.05,dirt=0,hair=(.45,.43,.40),brow=(.34,.31,.28),old=True); film.jacket(O); film.medals(O,((3,.0),(2,-.055))); K=[]
    for i,(c,g_) in enumerate((((.50,.12,.04),0),((.10,.24,.46),0),((.62,.40,.07),1),((.52,.50,.45),0))): u=dict(uniform('suit')); u['top']=flat('kid%d'%i,c,.9); K.append(Human('kid%d'%i,macro=film.KID,mats=u,outfit='suit',hat=None,stubble=0,dirt=0,skin=(.68,.44,.33),iris=(.10,.24,.40),hair=[(.36,.21,.07),(.16,.08,.03)][i%2],brow=(.16,.09,.04),head=1.1,scale=1-.05*i,belt=False,star=False))
    C=Clip('16_35'); q=[(-.80,.10,24),(.82,.06,-24),(-.38,-.24,10),(.40,-.20,-12)]; st=[(-3.8,2.5),(3.6,2.2),(-2.6,-2.4),(3.2,-1.6)]; FL=[flag(.55,.36) for _ in range(2)]
    def f(t,u):
        O.pose(root=(0,.35,.03),yaw=4*sin(t*.8),chest=(0,4+breathe(t)*.4,0),head=(10*sin(t*1.0),10,3),lh=dict(p=(.33,-.36,1.03),pole=(1,.4,-.5),d=(.15,-1,-.35),n=(.1,-.3,-1)),rh=dict(p=(-.33,-.38,1.03),pole=(-1,.4,-.5),d=(-.15,-1,-.35),n=(-.1,-.3,-1)),lc=.3,rc=.3,expr={'smile':1.,'innerL':.4,'innerR':.4,'slitR':.35})
        for i,h in enumerate(K):
            x,y,a=q[i]; w=E(np.clip((t+.30)/(1.00+.10*i),0,1)); sx,sy=st[i]; px,py=sx+(x-sx)*w,sy+(y-sy)*w; hd=np.degrees(np.arctan2(x-sx,-(y-sy))); sg=-1 if i%2==0 else 1; hh=dict(p=(sg*.24,-.12,1.10+.03*sin(t*8+i)),pole=(sg,.3,-.4),d=(0,-.1,1),n=(0,-1,0)); oth=dict(p=(-sg*.17,-.10,.62),pole=(-sg,.5,-.3),d=(0,-.2,-1),n=(sg,0,0)); hands=dict(rh=hh,lh=oth) if sg<0 else dict(lh=hh,rh=oth)
            if w<.97: k=C.play(h,(t+i*.3)%1.2+.1,travel=False,root=(px,py,.03),yaw=hd,arms=False,expr={'smile':1,'open':.6}); k.update(hands); h.pose(**k)
            else: j=abs(sin(t*6+i))*.05; h.pose(root=(x,y,.03+j),yaw=a,head=(0,-6,5*sin(t*3+i)),expr={'smile':1.,'open':.10,**blink(t,(1.4+i*.1,))},**hands)
            s='l' if sg>0 else 'r'; g=h.P['hand_'+s]+h.R['hand_'+s]@(h.J['middle_01_'+s]-h.J['hand_'+s]); i<2 and FL[i](g-np.array([0,0,.30]),(.12*sin(t*6+i)+.15*sg,-.1,1),t,i,sg)
        cam(lerp((.35,-5.6,1.25),(.1,-4.9,1.2),E(u)),(0,0,1.08),40,.005,t)
    return 2,'garden',f
@shot
def s25():
    street(.2,37,clock=(9,15),rub=0,lamps=False); light('sunrise',.95); fill((.7,-16.7,1.7),24); K=leo(True,'beret'); film.medals(K,((1,.0),),1); fl=[flag(2.6,1.6) for _ in range(4)]
    def f(t,u):
        s=E(np.clip((t-2.2)/.7,0,1)); K.pose(root=(0,-15,.05),yaw=-6,chest=(0,-2+breathe(t)*.4,0),head=(lerp(24,2,E(np.clip(t/1.4,0,1))),1-2*s,0),expr={**CALM,'smile':.7*s,**blink(t,(.7,2.3,3.6))},gaze=(0,0)); [h((sd*4.9,y,4.4),(-sd*.8,-.15,.75),t,i*2,-sd) for i,(h,sd,y) in enumerate(zip(fl,(-1,1,-1,1),(-9,-6.5,-3,0)))]
        cam(lerp((.45,-17.55,1.40),(.16,-16.85,1.47),E(u)),lerp((0,-15,1.33),(0,-15,1.42),u),36,.003,t)
    return 2,'sunrise',f
@shot
def s26():
    street(.25,39,clock=(6,10),rub=40); light('sunrise'); K=leo(); W=sten(); C=Clip('35_01').loop(); SP=C.sp*(K.L['th']+K.L['ca'])*.985*.92; fl=[flag(2.2,1.4) for _ in range(3)]
    HL=flame_glow((0,0,0),60,(1,.80,.66),.5)
    def f(t,u):
        y=6-t*SP; walkin(K,W,C,t,0,y,.92,head=(0,2,0),expr={**CALM,**blink(t,(1.2,3.,4.6))}); [h((sd*4.9,yy,4.4),(-sd*.8,-.15,.75),t,i*2,-sd) for i,(h,sd,yy) in enumerate(zip(fl,(-1,1,-1),(4,9,14)))]
        HL.location=(.9,y-2.6,1.9)
        cam((.5-.2*u,.0-t*SP*.62,.72+.2*u),(0.,y,1.42+.10*u),46,.008,t); bigsmoke(t,[(-16,60,8,1.),(17,64,11,1.1)],(.42,.33,.33),.35)
    return 3,'sunrise',f
if __name__=='__main__': film.run()
