"""Night Witches (Nadezhda Popova, 588th night bomber regiment): third film with the same pipeline.   python film_witch.py OUTDIR SHOT[,SHOT]|all [every_nth | f=0.5]"""
import film; from film import *
import film_leo as LEO; from film_leo import lie,UPH,FEAR,CALM,jerry
from plane import *
SHOTS={}; film.SHOTS=SHOTS
def shot(f): SHOTS[f.__name__]=f; return f
film.NORIM=film.NORIM+('pine','camp','goglens','lens','pblur','snowg','strip','pdark','moundm','crossw','desk','paper')
SNW=dict(k='snow',n=260,v=(.6,3.,-.6),s=.012,c=(.7,.8,1.),a=.55,box=6.)
SPK=dict(k='ember',n=150,v=(.4,2.2,.5),s=.012,c=(6,2.2,.5),a=1.,box=6.)
LOOK.update(
 moon=dict(skyh=.55,hor=(.17,.115,.44),zen=(.008,.016,.095),ccol=(.12,.10,.32),cloud=.5,sun=(.26,1,.42),scol=(.42,.42,.72),sp=26,disc=True,dc=.9955,fog=.010,fcol=(.085,.065,.23),air=[SNW],exp=1.35,sat=1.25),
 bigmoon=dict(skyh=.5,hor=(.30,.16,.52),zen=(.010,.018,.11),ccol=(.20,.13,.38),cloud=.4,sun=(.0,1,.17),scol=(.70,.64,.80),sp=16,disc=True,dk=1.3,dc=.9905,fog=.006,fcol=(.20,.14,.42),air=[SNW],exp=1.3,sat=1.25),
 raid=dict(skyh=.42,hor=(1.0,.25,.11),zen=(.030,.014,.10),ccol=(.45,.12,.14),cloud=.5,sun=(.30,1,.10),scol=(1.0,.33,.12),sp=8,fog=.011,fcol=(.40,.13,.13),air=[SPK,ASH],deb=dict(DEB,n=18),exp=1.12,sat=1.2))
RIM.update(moon=((.66,.74,1),2.4),bigmoon=((.70,.74,1),2.6),raid=((1,.66,.34),3.2)); RDIR.update(moon=(.45,.65,.6),bigmoon=(.1,.8,.6),raid=(.5,.7,.45))
_light=film.light
def light(k,key=1.,az=0):
    if k in('moon','bigmoon'): world((.24,.24,.62),.62); sun((58,0,165+az),5.0*key,(.60,.66,1)); sun((56,0,-35+az),1.9*key,(.62,.62,1),.15)
    elif k=='raid': world((.34,.20,.30),.55); sun((66,0,160+az),6.*key,(1,.50,.22)); sun((56,0,-38+az),2.2*key,(1,.66,.50),.12)
    else: _light(k,key,az)
# ---------------------------------------------------------------- cast
W1={'macrodetails/caucasian-female-young':1,'macrodetails/universal-female-young-averagemuscle-averageweight':1}
NF={'head/head-oval':.5,'mouth/mouth-upperlip-volume-incr':.9,'mouth/mouth-lowerlip-volume-incr':.9,'*eyes/#-eye-height2-incr':.8,'chin/chin-width-decr':.5}
def girl(nm='nadia',goggles='up',hat='flyer',face=NF,hair=(.115,.050,.018),iris=(.08,.30,.42),kind='flight',braids=True,lod=1,skin=(.72,.42,.315),**k):
    u=uniform('tunic'); u=dict(u); top=dict(flight=(.20,.088,.030),tunic=(.105,.145,.034),dress=(.095,.20,.40))[kind]; u['top']=flat(kind+'gtop',top,.7,var=(3,.06)); 
    if kind=='flight': u['pants']=flat('gpants',(.085,.075,.045),.9)
    return Human(nm,macro=W1,face=face,mats=u,outfit='tunic' if kind!='dress' else 'coat',hat=hat,skin=skin,iris=iris,stubble=0,dirt=k.pop('dirt',.05),hair=hair,brow=tuple(h*.7 for h in hair),browk=.62,braids=hair if braids else None,goggles=goggles,collar=(.42,.33,.22) if kind=='flight' else None,star=False,lod=lod,belt=kind!='dress',**k)
nadia=girl
GV=[dict(hair=(.42,.24,.07),iris=(.10,.26,.44),face={'head/head-round':.5,'mouth/mouth-upperlip-volume-incr':.7,'*eyes/#-eye-height2-incr':.7}),dict(hair=(.035,.018,.010),iris=(.16,.08,.025),face={'head/head-triangular':.4,'mouth/mouth-lowerlip-volume-incr':.8,'*eyes/#-eye-height2-incr':.8}),dict(hair=(.30,.095,.022),iris=(.12,.32,.20),face={'head/head-oval':.7,'mouth/mouth-upperlip-volume-incr':.7,'*eyes/#-eye-height2-incr':.7})]
def pal(i,**k): return girl('pal%d'%i,**{**GV[i%3],**k})
JOY={'smile':.85,'innerL':.2,'innerR':.2}; BRAVE={'downL':.45,'downR':.45,'wideL':.6,'wideR':.6,'press':.3}; SAD={'innerL':1.,'innerR':1.,'frown':.6}
# ---------------------------------------------------------------- places
def pine(it,x,y,h,mi=0,z=0):
    for j in range(4): a=.20+.19*j; it.append((*tube((x,y,z+h*a),(x,y,z+h*(a+.33)),h*(.23-.045*j),.01,9),mi))
    it.append((*tube((x,y,z-.2),(x,y,z+h*.25),h*.03,h*.025,7),mi+1))
CM=lambda:[flat('camptent',(.115,.125,.075),.9),flat('camptruck',(.075,.085,.090),.6),flat('ptire',(.02,.02,.02),.8),flat('campbox',(.16,.095,.045),.9),flat('campglow',(1,.55,.2),.9,emit=(1,.48,.14),es=3.),flat('pine',(.030,.055,.050),.9),flat('trunk',(.05,.032,.022),.95),flat('barrel',(.30,.055,.025),.5)]
def tent(it,x,y,w=2.6,l=3.4,h=2.0,yaw=0,lit=True):
    Y=euler(yaw); q=lambda v:(np.asarray(v)@Y.T+[x,y,0]); s=lambda yy:np.array([[-w/2,yy,-.1],[w/2,yy,-.1],[.0+.04,yy,h],[-.04,yy,h]]); v,f=loft([s(-l/2),s(l/2)]); it.append((q(v),f,0))
    if lit: it.append((q([[-.32,-l/2-.02,0],[.32,-l/2-.02,0],[.02,-l/2-.02,h*.75]]),[[0,1,2]],4))
def truck(it,x,y,yaw=0):
    Y=euler(yaw); q=lambda b:(b[0]@Y.T+[x,y,0],b[1]); it+=[(*q(box((0,.8,1.55),(1.9,3.1,1.5),taper=.93)),0),(*q(box((0,-1.45,1.25),(1.7,1.2,1.2),taper=.9)),1),(*q(box((0,-2.4,.95),(1.35,1.0,.75))),1),(*q(box((0,-1.95,1.55),(1.35,.06,.42))),2)]
    for yy in(-2.2,.2,1.6):
        for sg in(-1,1): it.append((*q(tube((sg*.72,yy,.45),(sg*.98,yy,.45),.45,.45,16)),2))
def camp(seed=3,R=26,trees=46,lane=3.2,size=150,col=(.050,.055,.060),amp=.5,n_t=9):
    """enemy camp: tents, trucks, crates and a ring of pines"""
    ground(col,size=size,amp=amp,seed=seed,flatr=R*.6); r=rng(seed); it=[]
    for i in range(n_t): a=r.uniform(-R*.7,R*.7); b=r.uniform(-R*.7,R*.7); a=a if abs(a)>lane else lane*np.sign(a+.01)*1.4; tent(it,a,b,yaw=r.uniform(-40,40))
    for i in range(4): a=r.uniform(-R*.7,R*.7); truck(it,a if abs(a)>lane else lane*1.6,r.uniform(-R*.6,R*.6),r.uniform(0,360))
    for i in range(16): a=r.uniform(-R*.6,R*.6); b=r.uniform(-R*.6,R*.6); it.append((*(box((a,b,.35),(.9,.7,.7),euler(r.uniform(0,90))) if i%2 else tube((a,b,0),(a,b,.95),.32,.32,14)),3 if i%2 else 7))
    for i in range(trees): a=r.uniform(0,6.3); q=r.uniform(R*.85,R*2.2); pine(it,q*cos(a),q*sin(a),r.uniform(5,10),5)
    return build('campo',it,CM(),0,False)
def moonclouds(t,seed=1,n_=60,z=(-16,-9),v=14,y=(-10,130),x=70,c=(.15,.14,.42),a=.5,s=(9,17)):
    r=rng(seed)
    for i in range(n_):
        q=(r.uniform()+t*v/(y[1]-y[0]))%1; FX.append(dict(k='smoke',p=[r.uniform(-x,x),y[0]+q*(y[1]-y[0]),r.uniform(*z)],s=r.uniform(*s),a=a*min(1,q*8,(1-q)*8),c=c,i=int(r.randint(8)),r=float(r.uniform(0,6))))
def beam(p,p2,s=.35,s2=3.2,a=.5,c=(1.1,1.15,1.35),fo=.7): FX.append(dict(k='beam',p=list(map(float,p)),p2=list(map(float,p2)),s=s,s2=s2,a=a,c=c,fo=fo)); FX.append(dict(k='glow',p=list(map(float,p)),s=s*5,a=min(1.,a*1.6),c=c))
def flak(p,t,t0,s=1.,seed=0):
    u=t-t0
    if u<0 or u>3: return
    r=rng(seed+77); p=np.array(p,float)
    if u<.14: FX.append(dict(k='glow',p=p.tolist(),s=4.2*s,a=1.3*(1-u/.14),c=(4,2.2,.9))); FX.append(dict(k='fire',p=p.tolist(),s=1.0*s,a=1.4*(1-u/.14),c=(4,2.,.7),i=seed%8,r=seed))
    for i in range(9): d=n(r.normal(size=3)); FX.append(dict(k='smoke',p=(p+d*s*1.0*(1-np.exp(-u*7))*r.uniform(.3,1)+[0,u*.6,0]).tolist(),s=float(s*(.45+.55*(1-np.exp(-u*5)))),a=float(.85*min(1,u*20)*max(0,1-u/2.6)),c=(.06,.05,.075),i=i%8,r=float(i+u*.3)))
    for i in range(12):
        d=n(r.normal(size=3))*r.uniform(8,16)*s; 
        if u<.4: FX.append(dict(k='line',p=(p+d*u).tolist(),p2=(p+d*max(0,u-.04)).tolist(),s=.02*s,a=1-u/.4,c=(4,1.8,.5)))
def trail(P,t,seed=0,n_=26,back=16,s0=.3,s1=2.2,c=(.05,.04,.045),fire_=True):
    """smoke and flame behind a burning plane; P(t) = position"""
    r=rng(seed)
    for i in range(n_):
        g=((t*1.6+i/n_)%1); a_=g*1.3; q=np.array(P(t-a_*.55))+r.normal(size=3)*.25*(1+g*3)+[0,g*1.5,g*.8]; FX.append(dict(k='smoke',p=q.tolist(),s=float(s0+(s1-s0)*g),a=float(.75*min(1,g*9)*(1-g)**.7),c=c,i=i%8,r=float(i+t)))
        if fire_ and g<.35: FX.append(dict(k='fire',p=(q-[0,.2,.1]).tolist(),s=float(.75*(1-g*2)),a=1.1*(1-g/.35),c=(3.2,1.2,.25),i=(i*3)%8,r=float(i*2+t*3)))
def exhaust(P,t,on=1.):
    p=np.array(P.M@Vector((.52,-1.15,-.48))); 
    for i in range(5): g=(t*7+i/5)%1; FX.append(dict(k='fire',p=(p+np.array([.03,.9,-.05])*g).tolist(),s=.12*(1-g*.6),a=.9*on*(1-g),c=(3.4,1.5,.4),i=i,r=i+t*9))
def lampp(p,e=60,c=(1,.80,.62),s=.4): return flame_glow(p,e,c,s)
def bob(t,a=1.): return np.array([.10*sin(t*2.1),0,.14*sin(t*2.7+1)])*a
def room_(w_=(.115,.14,.12)):
    w=flat('roomw',w_,.95); it=[(*box((0,3,1.6),(8,.2,3.6)),0),(*box((-3.4,0,1.6),(.2,7,3.6)),0),(*box((3.4,0,1.6),(.2,7,3.6)),0),(*box((0,0,-.1),(8,8,.2)),1),(*box((0,2.88,.55),(7,.06,1.1)),2)]; return build('rm',it,[w,flat('roomf',(.10,.06,.035),.8),flat('roomp',(.10,.055,.028),.7)],0,False)
def text(s,p,size,col,rot=(0,0,0),es=0.):
    c=bpy.data.curves.new('tx','FONT'); c.body=s; c.size=size; c.align_x='CENTER'; c.align_y='CENTER'; c.extrude=.002; o=bpy.data.objects.new('tx',c); S.collection.objects.link(o); o.data.materials.append(flat('tx%s'%(col,),col,.8)); o.location=p; o.rotation_euler=rot; return o

# ================================================================ SHOTS
@shot
def s01():
    camp(7,24,40,2.6); light('moon',1.05); flame_glow((.15,-1.0,.7),260,(1,.50,.18),.35); J=[jerry(0,lod=1),jerry(2,lod=1),jerry(1,lod=0)]; q=[(-.80,.15,24),(.88,.35,-28),(2.7,3.4,30)]; P=[Plane(True) for _ in range(2)]; D=flame_glow((0,6,3),0,(1,.6,.25),1.)
    lg=build('logs',[(*tube((.45*cos(a),-1.0+.45*sin(a),.05),(-.1*cos(a),-1.0-.1*sin(a),.30),.06,.05,8),0) for a in np.linspace(0,5.5,6)],[flat('burnt',(.025,.02,.018),.9)],0)
    def f(t,u):
        b=ss(1.10,1.22,t); up=E(np.clip((t-.25)/.45,0,1))
        for i,h in enumerate(J):
            x,y,a=q[i]; g=gz(x,y)-.02; U=UPH(); lo=dict(lh=dict(p=(.20,-.36,1.0),pole=(1,.4,-.5),d=(-.3,-1,.1),n=(0,-.3,-1)),rh=dict(p=(-.20,-.36,1.0),pole=(-1,.4,-.5),d=(.3,-1,.1),n=(0,-.3,-1))); arm={k:dict(U[k],p=lerp(lo[k]['p'],(np.array(U[k]['p'])*[1,1,.86]+[0,-.12,0]),b)) for k in('lh','rh')}
            h.pose(root=(x,y,g),yaw=a*(1-.4*up),hips=(0,0,-.20*b),chest=(0,4-10*up+30*b,0),head=(lerp(4,-8+16*i,up),lerp(14,-30,up)+34*b,0),lf=dict(p=(.18,-.10-.15*b,.075)),rf=dict(p=(-.17,.10+.15*b,.075)),expr={**FEAR,'open':.12+.55*b,'wideL':.4+.6*up,'wideR':.4+.6*up},gaze=(0,0),**arm)
        for i,p in enumerate(P): p.put((-3.5+6*i-1.*t,21-t*13+i*9,9.4+1.2*i-t*1.),yaw=4,pitch=6,roll=-7+10*i,on=False,spin=.5)
        fire((0,-1.0,.15),t,3,.42,10,1.2); 
        for k,(x,y,t0,s) in enumerate(((-3.6,8.5,1.13,1.7),(3.4,12,1.36,2.0),(-.4,16,1.62,2.4))): boom((x,y,.3),t,t0,s,k+4)
        D.data.energy=9000*max(0,1-abs(t-1.2)/.28)+3500*b*(1+.3*sin(t*31))
        cam(lerp((.10,-5.6,.72),(.05,-4.9,.80),E(u))+[0,-.35*b,0],lerp((0,0,1.55),(0,2,2.3),E(np.clip(t/1.0,0,1)))-[0,0,.45*b],54,.006+.09*b*np.exp(-max(0,t-1.15)*1.6),t)
    return 1,'moon',f
@shot
def s02():
    light('raid',1.05); P=Plane(); N_=nadia(goggles='down'); G=pal(0,goggles='down',lod=0); Q=[Plane(True,wires=False,ribs=False) for _ in range(2)]; L=lampp((0,0,0),90)
    def f(t,u):
        w=E(np.clip(t/2.0,0,1)); p=lerp((4.2,18,4.0),(-.6,-2.6,.05),w)+bob(t); P.put(p,yaw=lerp(-15,14,w),pitch=lerp(13,5,w),roll=lerp(-30,16,w),spin=t*40); P.pilot(N_,t=t,head=(-6,2,0),expr=BRAVE); P.pilot(G,SEAT2,head=(14*sin(t*2),0,0)); P.scarf(N_,t); exhaust(P,t); L.location=np.array(p)+[1.6,-4.2,.4]
        for i,q in enumerate(Q): q.put((-6+11*i,34+8*i-t*5,8.5-3.5*i),yaw=-5,roll=-10+16*i,pitch=5,spin=t*40)
        moonclouds(t,3,34,(-19,-12),18,c=(.55,.17,.12),a=.42)
        for i,(x,y,z,t0,s) in enumerate(((-6,24,5,.10,1.5),(6.5,30,9,.62,1.8),(-4.5,15,7.5,1.12,1.3),(4.6,12,-1.5,1.55,1.2))): flak((x,y,z),t,t0,s,i)
        tracers(t,3,9,[(-16,16),(40,70),(-26,-22)],[(-14,14),(10,26),(12,22)],.8,s=.05); [fires(t,[(x,y,-26,5.)],False) for x,y in((-22,70),(16,84),(2,95))]
        cam((-.2,-9.4,1.35),(p[0]*.55,p[1],p[2]*.75+.45),50,.03,t,roll=-5+9*w)
    return 1,'raid',f
@shot
def s03():
    light('moon',.9); P=Plane(); N_=nadia(); G=pal(0,lod=0); L=lampp((0,0,0),26,(1,.62,.36),.3); L2=lampp((0,0,0),34,(.62,.70,1),.3)
    def f(t,u):
        P.put(bob(t,.5),roll=5*sin(t*1.7),pitch=1.5*sin(t*2.2),spin=t*40); s=E(np.clip((t-.5)/.5,0,1)); P.pilot(N_,t=t,head=(lerp(34,4,s),lerp(6,1,s),3),expr={**BRAVE,'smile':.55*ss(1.1,1.7,t),**blink(t,(.55,))},gaze=(0,0)); P.pilot(G,SEAT2,head=(-22,0,0),expr=BRAVE); P.scarf(N_,t); L.location=(1.0,-1.5,.65); L2.location=(-1.2,-.9,1.3)
        moonclouds(t,5,40,(-14,-8),16); h=np.array(P.M@Vector(N_.P['head']))+[0,0,.075]
        for i,(x,y,z,t0) in enumerate(((-7,26,3,.35),(6,32,6,1.2))): flak((x,y,z),t,t0,1.6,i+5)
        cam(lerp((.46,-1.95,.98),(.30,-1.42,1.06),E(u)),h-[0,0,.10*(1-u)+.035],37,.008,t,roll=3*sin(t*1.3))
    return 1,'moon',f
@shot
def s04():
    light('bigmoon',1.); P=[Plane(True,wires=i<2,ribs=False) for i in range(6)]; q=[(0,0,0),(-6.4,5,1.9),(6.6,6,-1.5),(-13,12,.3),(12.5,13,2.6),(1,17,4.4)]
    def f(t,u):
        for i,p in enumerate(P): x,y,z=q[i]; p.put((x+6.0-t*6.5,24+y,7.2+z+.25*sin(t*2+i)),yaw=-68,pitch=2,roll=-9+4*sin(t*1.4+i),spin=t*40)
        moonclouds(t,8,64,(-7,-1),7,y=(14,130),x=62,a=.55,s=(6,12)); moonclouds(t,18,10,(9,14),10,y=(60,130),x=60,a=.25)
        cam(lerp((0,-6,1.4),(0,-3.4,1.9),u),(0,30,7.0),50,.006,t)
    return 1,'bigmoon',f
@shot
def s05():
    room_(); light('room') ; world((.50,.42,.36),.55); lampp((.9,-1.8,2.5),150,(1,.80,.56),.5); lampp((-1.6,.6,2.4),60,(1,.62,.34),.4); sun((52,0,-40),1.5,(1,.84,.66),.2)
    N_=nadia(kind='dress',hat=None,goggles=None); O=sold(0,hat='pilotka',lod=1); wd=flat('desk',(.20,.080,.028),.5,var=(5,.3)); build('desk',[(*box((0,-.62,.74),(2.6,.95,.07)),0),(*box((0,-.62,.37),(2.4,.80,.70)),0)],[wd],.01)
    build('map',[(*box((.9,2.86,2.0),(2.3,.03,1.5)),0),(*box((.9,2.84,2.0),(2.1,.03,1.3)),1)]+[(*box((.3+.4*i,2.82,1.75+.35*(i%3)),(.45,.02,.30)),2) for i in range(4)],[wd,flat('mapp',(.55,.50,.36),.9),flat('mapl',(.22,.34,.22),.9)],0)
    pp=build('paper',[(*box((.10,-.72,.783),(.42,.50,.006),euler(4)),0)]+[(*box((.10+.0,-.62-.045*i,.788),(.30,.010,.002),euler(4)),1) for i in range(5)],[flat('paper',(.80,.77,.66),.9),flat('ink',(.10,.10,.12),.9)],0); rj=text('REJECTED',(.10,-.76,.793),.095,(.62,.02,.03),(0,0,radians(14))); st=build('stampo',[(*box((0,0,.02),(.20,.10,.04)),0),(*tube((0,0,.04),(0,0,.14),.022,.035,12),1)],[flat('gunmetal',(.03,.033,.042),.45),wd],.004)
    def f(t,u):
        d=np.clip((t-.62)/.13,0,1)**2; bk=E(np.clip((t-1.0)/.5,0,1)); z=.80+.42*(1-d)+.20*bk; hit=t>=.75; rj.hide_render=not hit
        N_.pose(root=(.30,.18,0),yaw=-4,chest=(0,6+breathe(t)*.4,0),head=(4,lerp(12,20,d)-22*bk,0),expr={**(SAD if hit else {'innerL':.5,'innerR':.5}),'downL':.7*bk,'downR':.7*bk,'press':.6*bk,**blink(t,(.45,.80))},lh=dict(p=(.20,-.30,.86),pole=(1,.4,-.3),d=(-.1,-1,-.05),n=(0,0,-1)),rh=dict(p=(-.20,-.30,.86),pole=(-1,.4,-.3),d=(.1,-1,-.05),n=(0,0,-1)))
        w=np.array([.10,-.76,z+.13]); O.pose(root=(-.52,-.50,0),yaw=75,chest=(0,10+6*d,0),head=(16,14,0),expr={'downL':.8,'downR':.8,'frown':.7},lh=dict(p=(.25,-.22,.90),pole=(1,.3,-.2),d=(0,-1,-.1),n=(0,0,-1)),rh=dict(p=tuple(euler(-75)@(w+np.array([0,.0,.05])-np.array([-.52,-.50,0])-np.array([.10,0,0]))),pole=(-1,.5,.1),d=(0,-1,-.35),n=(0,-.2,-1)),rc=(.6,.8,.8,.8,.8)); st.matrix_world=Matrix.Translation(w-[0,0,.13])
        cam(lerp((.42,-2.55,1.74),(.26,-2.10,1.68),E(u)),lerp((-.02,-.3,1.10),(.10,-.2,1.16),E(u)),41,.004+.05*max(0,1-abs(t-.79)/.12),t)
    return 1,'room',f
@shot
def s06():
    ground((.10,.075,.055),amp=.45,seed=6,flatr=5); rubble(40,(-8,8,-3,12),5,(.05,.3)); light('dusk',.95); r=rng(3); it=[]
    for i in range(9): x=-7+i*1.9+r.uniform(-.4,.4); y=3.2+(i%3)*2.6; it+=[(*box((x,y,.42),(.10,.10,1.3),ax([0,1,0],r.uniform(-.12,.12))),0),(*box((x,y,.75),(.62,.07,.09),ax([0,1,0],r.uniform(-.1,.1))),0)]
    build('crosses',it,[flat('crossw',(.085,.050,.030),.9)],.01); mk=build('mark',[(*box((0,0,.52),(.12,.10,1.25)),0),(*box((0,-.01,.80),(.72,.08,.11)),0)],[flat('crossw',(.085,.050,.030),.9)],.01); mk.location=(-.42,-.35,gz(-.42,-.35)); g0=gz(-.42,-.35)
    H0=Human('hm',mats=uniform('tunic'),hat='helmet'); hel=[(o,M) for o,b,M,k in H0.rigid if 'hat' in o.name or 'star' in o.name]; [bpy.data.objects.remove(o) for o in [p[0] for p in H0.parts]+[x[0] for x in H0.rigid if not('hat' in x[0].name or 'star' in x[0].name)]]
    for o,M in hel: o.matrix_world=Matrix.Translation((-.42,-.37,g0+1.10))@Matrix.Rotation(.12,4,'Y')@Matrix.Rotation(.10,4,'X')@M
    hill,_=mesh_obj('mound',np.array([[-.42+1.0*cos(a)*q*.75,-1.15+1.15*sin(a)*q,g0+.20*(1-q**2)] for q in(0,.3,.6,.85,1.) for a in np.linspace(0,2*pi,20,endpoint=False)]),[[j*20+i,j*20+(i+1)%20,(j+1)*20+(i+1)%20,(j+1)*20+i] for j in range(4) for i in range(20)],flat('moundm',(.095,.060,.040),.95),1),0
    N_=nadia(kind='dress',hat=None,goggles=None); fill((1.0,-2.6,1.3),26); T=[tree(-5,6,7,3),tree(6,9,8,5)]
    def f(t,u):
        lk=E(np.clip((t-1.05)/.6,0,1)); N_.pose(root=(.42,-.55,g0),yaw=-42,hips=(0,.05,-.52),pelvis=(0,10,0),chest=(4,16-10*lk,0),head=(lerp(-10,20,lk),lerp(30,-6,lk),lerp(8,0,lk)),lf=dict(p=(.17,-.20,.075),pole=(.3,-1,.3)),rf=dict(p=(-.13,.40,.13),pole=(-.2,-1,-.2),d=(0,-1,-.9)),rh=dict(p=tuple(euler(42)@np.array([-.62,-.02,1.02])),pole=(-1,.2,-.3),d=tuple(euler(42)@np.array([-1,.1,.25])),n=(.0,-.2,-1)),lh=dict(p=(.06,-.30,.62),pole=(1,.3,-.4),d=(-.6,-.6,-.4),n=(0,0,-1)),expr={**({k:v*(1-lk) for k,v in SAD.items()}),'downL':.8*lk,'downR':.8*lk,'press':.5*lk,**blink(t,(.5,1.05))})
        cam(lerp((.85,-3.6,.85),(.50,-2.85,.98),E(u)),lerp((-.05,-.5,.78),(.18,-.5,.92),E(u)),43,.004,t); bigsmoke(t,[(-13,34,2,1.),(12,40,2,1.2)]); fires(t,[(-9,22,.3,1.4),(8,26,.3,1.6)])
    return 1,'dusk',f
@shot
def s07():
    ground((.075,.055,.050),amp=.3,seed=8,flatr=9); light('raid',.95); w=flat('hutw',(.52,.46,.38),.95); d=flat('hutd',(.10,.045,.025),.8); th=flat('hutr',(.23,.13,.055),.95); gl=flat('hutg',(1,.6,.2),.9,emit=(1,.50,.16),es=4.); it=[(*box((0,3,1.35),(7.4,4,2.7)),0),(*box((0,.96,1.05),(1.05,.10,2.1)),1),(*box((0,.93,1.05),(.80,.10,1.92)),3)]
    for x in(-2.3,2.3): it+=[(*box((x,.97,1.45),(1.05,.08,1.05)),1),(*box((x,.94,1.45),(.85,.08,.85)),3),(*box((x,.91,1.45),(.05,.08,.85)),1),(*box((x,.91,1.45),(.85,.08,.05)),1)]
    v,ff=loft([np.array([[-4.3,.25,2.45],[4.3,.25,2.45],[4.3,5.8,2.45],[-4.3,5.8,2.45]]),np.array([[-3.2,2.7,4.5],[3.2,2.7,4.5],[3.2,3.3,4.5],[-3.2,3.3,4.5]])]); it.append((v,ff,2)); build('hut',it,[w,d,th,gl],.02,False)
    tr=[]; truck(tr,4.1,-1.3,155); pine(tr,-6.5,8,8,5); pine(tr,6.8,9,9,5); build('cmp',tr,CM(),0,False); fn=[(*box((x,-.9,.45),(.10,.05,.9)),0) for x in np.arange(-6,-1.2,.42)]; build('fence',fn,[d],0)
    J=[jerry(1,'beret'),jerry(0),jerry(3)]; [o.data.materials.__setitem__(0,flat('gcap',(.02,.022,.026),.6)) for o,b,M,k in J[0].rigid if 'hat' in o.name]; W=[mp40(),mp40()]; flame_glow((0,.2,1.8),90,(1,.6,.25),.4); fill((.7,-5.4,1.7),60)
    def f(t,u):
        C=CK; y=-.4-t*1.05; J[0].pose(**C.play(J[0],(t*.85+.2)%C.per,travel=False,root=(0,y,gz(0,y)-.02),yaw=2,arms=False,head=(6*sin(t*2),-4,0),expr={'downL':.8,'downR':.8,'smile':.35,'press':.3},lh=dict(p=(.14,.20,.98),pole=(1,.6,-.2),d=(-1,.1,-.2),n=(0,1,0)),rh=dict(p=(-.14,.20,.98),pole=(-1,.6,-.2),d=(1,.1,-.2),n=(0,1,0))))
        for i,x in((1,-1.35),(2,1.35)): port(J[i],W[i-1],root=(x,-.25,gz(x,-.25)-.02),yaw=-6*x,t=t,head=(5*sin(t+i),2,0),lf=dict(p=(.17,-.02,.075)),rf=dict(p=(-.17,.02,.075)))
        cam(lerp((.5,-6.6,.75),(.3,-5.6,.85),E(u)),(0,-.6,1.42+.1*u),45,.006,t); bigsmoke(t,[(-13,24,2,1.),(12,30,2,1.2)]); fires(t,[(-9,15,.3,1.2),(10,18,.3,1.3)])
    return 1,'raid',f
CK=None
def ck():
    global CK
    if CK is None: CK=Clip('35_01').loop()
    return CK
ck()
def airfield(seed=4,sn=False):
    ground((.070,.085,.040),amp=.25,seed=seed,flatr=14); r=rng(seed); it=[]
    for i in range(34): a=r.uniform(-50,50); pine(it,a,r.uniform(26,48),r.uniform(6,11),5)
    tent(it,-9,14,4,5,2.6,20); tent(it,10,16,4,5,2.6,-15); truck(it,7.8,6,-30)
    for i in range(7): it.append((*tube((-4.6-.75*(i%3),4+.8*(i//3),0),(-4.6-.75*(i%3),4+.8*(i//3),.95),.32,.32,14),7))
    build('af',it,CM(),0,False)
def walkers(H,t,ys,xs,sp,look=(0,0,0),**k):
    for i,h in enumerate(H): h.pose(**CK.play(h,(t*.98+i*.31)%CK.per,travel=False,root=(xs[i],ys[i]-t*sp,gz(xs[i],ys[i]-t*sp)-.02),yaw=0,arms=True,head=look,**k))
@shot
def s08():
    airfield(); light('sunrise'); P=Plane(bombs=4); P.put((0,3.6,1.62),yaw=0,pitch=-9,on=False,spin=.7); P2=Plane(True); P2.put((-9.5,9,1.6),yaw=25,pitch=-9,on=False); H=[nadia(),pal(0),pal(1)]; SP=CK.sp*(H[0].L['th']+H[0].L['ca'])*.985; fill((.8,-6.4,1.7),34)
    def f(t,u):
        walkers(H,t,(-1.0,-.1,.1),(0,-1.15,1.15),SP,(0,0,0),expr={**BRAVE}); 
        cam(lerp((.45,-5.9-0*t,.55),(.25,-5.6,.75),u),(0,-1.0-t*SP,1.40),43,.007,t); bigsmoke(t,[(-22,60,3,1.)],(.42,.30,.32),.3)
    return 1,'sunrise',f
@shot
def s09():
    light('moon',1.); P=Plane(); N_=nadia(goggles='down'); G=pal(0,goggles='down',lod=0); L=lampp((0,0,0),46,(.70,.76,1),.4); L2=lampp((0,0,0),34,(1,.62,.36),.3)
    def f(t,u):
        k=np.clip((t-.70)/.75,0,1); an=40*min(t,.70)+40*.75*(k-k*k/2)*1.0 if t>.7 else 40*t; 
        P.put(bob(t,.6),pitch=1+7*E(k),roll=4*sin(t*1.6),spin=an*.93,on=k<.45); P.pilot(N_,head=(0,4+3*k,0),expr={**BRAVE,'press':.6}); P.pilot(G,SEAT2,head=(0,0,0)); P.scarf(N_,t); exhaust(P,t,1-k); ul=np.clip((u-.42)/.58,0,1); L.location=lerp((-1.5,-4.4,1.3),(-.9,-1.8,.95),E(ul)); L2.location=lerp((1.3,-4.2,-.3),(1.0,-1.7,.75),E(ul)); moonclouds(t,6,44,(-15,-9),15)
        u=np.clip((u-.42)/.58,0,1); cam(lerp((.75,-7.8,1.15),(.30,-3.0,1.20),E(u)),lerp((0,-1.,.70),(0,-.1,1.14),E(u)),37,.02*(1-k)+.002,t,roll=2*sin(t))
    return 1,'moon',f
@shot
def s10():
    camp(11,30,70,2.,190); light('moon',1.); P=Plane(); N_=nadia(goggles='down',lod=0); G=pal(0,goggles='down',lod=0); fl=[flame_glow((x,y,3),1500,(1,.5,.2),.5) for x,y in((5,6),(-9,-3))]
    def f(t,u):
        p=np.array([.4*sin(t),4-t*7,30.]); P.put(p,pitch=5,roll=5-10*u,on=False,spin=.3); P.pilot(N_,head=(20,14,0)); P.pilot(G,SEAT2,head=(-30,20,0)); P.scarf(N_,t)
        for i,b in enumerate(P.b): q=max(0,t-.12-.13*i); b.location=((-1)**i*(1.3+.7*(i//2)),-.35-q*1.2,-.74-q*3-14*q*q); b.rotation_euler=(min(1.3,q*2.4),0,0)
        fires(t,[(5,6,.3,1.2),(-9,-3,.3,1.1)],False); cam((3.2-1.0*u,p[1]+3.2,43.5),(-.2,p[1]-1.0,26),44,.02,t,roll=-14+10*u)
    return .5,'moon',f
@shot
def s11():
    camp(7,24,40,2.6); light('raid',1.); J=[jerry(0),jerry(2),jerry(1)]; q=[(-.75,-1.6,.1),(.8,-.6,.6),(-.1,1.6,.35)]; C=Clip('16_35'); D=flame_glow((0,6,4),0,(1,.6,.25),1.5)
    def f(t,u):
        for i,h in enumerate(J): x,y,o=q[i]; U=UPH(); h.pose(**C.play(h,(t*1.05+o)%1.2+.1,travel=False,root=(x,y-t*5,gz(x,y-t*5)-.02),arms=False,lean=16,expr={**FEAR,'open':.8},head=(0,-6,0),**({k:dict(U[k],p=np.array(U[k]['p'])*[1.1,1,.95]) for k in('lh','rh')} if i!=1 else {'arms':True} if 0 else {})) if i!=1 else C.play(h,(t*1.05+o)%1.2+.1,travel=False,root=(x,y-t*5,gz(x,y-t*5)-.02),lean=16,expr={**FEAR,'open':.8}))
        boom((-2.2,8,.4),t,.02,3.0,5); boom((3.2,11,.4),t,.26,3.0,6); boom((0,18,.4),t,.55,3.4,7); fires(t,[(-4,7,.3,1.5),(5,9,.3,1.6)]); D.data.energy=26000*np.exp(-t*3)+9000
        cam((.2,-9.6,.55),(0,-1,1.9),50,.10*np.exp(-t*2)+.02,t,roll=4-8*u)
    return .5,'raid',f
@shot
def s12():
    light('moon',1.2); P=Plane(); N_=nadia(goggles='down',lod=0); G=pal(0,goggles='down',lod=0); L=lampp((0,0,0),0,(.85,.92,1),1.); it=[]; ground((.03,.035,.05),size=300,amp=2.,seed=4); r=rng(2); [pine(it,r.uniform(-60,60),r.uniform(20,90),r.uniform(6,11),5) for _ in range(70)]; build('af',it,CM(),0,False)
    B=[(-17,30),(-6,40),(8,44),(19,33),(1,56)]
    def f(t,u):
        p=np.array([3.4-3.4*t+1.*sin(t*2),20-t*3.4,24+1.6*sin(t*2.6)]); P.put(p,yaw=-28,pitch=-4,roll=22*sin(t*3.2+.4),spin=t*40); P.pilot(N_,head=(20*sin(t*4),6,0)); P.pilot(G,SEAT2,head=(-30*sin(t*3),0,0)); P.scarf(N_,t); L.location=p+[1.,-4,-5]; lk=ss(.35,.7,t); L.data.energy=900+3800*lk
        for i,(x,y) in enumerate(B): miss=np.array([9*sin(t*2.1+i*2),0,6*cos(t*1.7+i)])*(1-lk*(i in(0,1,3)))+np.array([(i-2)*2.4,0,0])*(i in(2,4)); d=n(p+miss-np.array([x,y,1.])); beam((x,y,1.),np.array([x,y,1.])+d*62,.6,2.5,.20,fo=.4)
        for i,(x,z,t0,s) in enumerate(((-5,27,.12,1.7),(5.5,20,.42,1.9),(-3.6,19,.80,1.5),(4.4,28.5,1.08,1.9),(-5.8,23,1.38,2.),(3.2,18,1.72,1.7))): flak((x+p[0]*.4,p[1]+2+i%3*3,z),t,t0,s,i+3)
        tracers(t,9,14,[(-20,20),(26,50),(0,2)],[(-9,9),(4,18),(30,44)],.7,s=.05,sp=75)
        cam((.0,-3.5,11.5),p*[.55,1,1]+[0,0,-.4],lerp(44,35,u),.05,t,roll=6*sin(t*1.8))
    return 1,'moon',f
@shot
def s13():
    light('moon',.7); P=Plane(); N_=nadia(goggles='down'); G=pal(0,goggles='down',lod=0); L=lampp((0,0,0),90,(.88,.94,1),.25)
    def f(t,u):
        dv=E(np.clip((t-1.0)/.8,0,1)); wh=ss(.05,.2,t)*(1-ss(.85,1.15,t)); P.put(bob(t),pitch=38*dv,roll=-58*dv+6*sin(t*9)*(1-dv),spin=t*40)
        a=np.array(P.M@Vector((.44,-1.75,1.02)))
        P.pilot(N_,head=(-16*wh,6-10*wh,8*wh),chest=(-6*wh,-2+8*dv,0),expr={'grit':.8,'downL':1,'downR':1,'open':.3*dv}); P.pilot(G,SEAT2,head=(24,8,0),expr=FEAR); P.scarf(N_,t); h=np.array(P.M@Vector(N_.P['head']))+[0,0,.05]; L.location=np.array(P.M@Vector((-1.1,-1.9,.75))); L.data.energy=30+330*wh
        if wh>0: FX.append(dict(k='glow',p=(h+[-1.6,2.5,.6]).tolist(),s=5.5,a=.95*wh,c=(2.4,2.6,3.))); beam(h+[-9,20,-14],h+[2,2.6,2.],2.,2.6,.6*wh,fo=.2)
        moonclouds(t,6,40,(-15,-6),20+50*dv); [flak((x,y,z),t,t0,1.6,i+9) for i,(x,y,z,t0) in enumerate(((5,18,4,.5),(-6,16,-3,1.25),(4,14,-5,1.6)))]
        cam(a,h,42,.03,t,roll=24*dv)
    return 1,'moon',f
@shot
def s14():
    ground((.035,.04,.055),size=200,amp=.8,seed=9); light('moon',1.15); it=[]; r=rng(6)
    for i in range(80): x=r.uniform(-34,34); y=r.uniform(4,60); x+=np.sign(x)*(3.4 if abs(x)<3.5 else 0); pine(it,x,y,r.uniform(4.5,8.5),5)
    build('af',it,CM(),0,False); P=Plane(); N_=nadia(goggles='down'); G=pal(0,goggles='down',lod=0); L=lampp((0,0,0),200,(.75,.82,1),.6)
    def f(t,u):
        w=t/1.1; p=lerp((1.2,34,8.0),(-.2,-3,4.6),w)+[0,0,-1.9*sin(pi*min(1,w))]; P.put(p,yaw=2,pitch=5-11*w,roll=26-40*w,spin=t*40); P.pilot(N_,expr={'grit':.7,'downL':.8,'downR':.8}); P.pilot(G,SEAT2); P.scarf(N_,t); L.location=p+[.5,-5,-2]; exhaust(P,t)
        for i,x in enumerate((-16,17)): b=np.array([x,48,1.]); beam(b,b+n([-x*.5+8*sin(t*3+i),-10,40])*60,.6,4,.4)
        for i in range(8): g=(t*2+i/8)%1; FX.append(dict(k='smoke',p=[p[0]+rng(i).uniform(-3,3),p[1]+3+g*6,2.+g],s=.5+g*1.6,a=.25*(1-g),c=(.35,.38,.6),i=i,r=i))
        cam((.5,-8.5,2.0),lerp(p*[.6,1,1],(0,-2,4.7),w),50,.05+.06*w,t,roll=8-14*w)
    return .5,'moon',f
@shot
def s15():
    camp(9,30,60,2.,170); light('raid',1.); P=[Plane(True)]; D=flame_glow((0,16,6),0,(1,.6,.25),2.)
    def f(t,u):
        P[0].put((-5.4+t*9,2.5-t*2,5.4+t*1.4),yaw=80,roll=-24,pitch=-6,spin=t*40); boom((0,17,1),t,.04,3.6,3); boom((-6,21,1),t,.26,3.4,4); boom((6,19,1),t,.48,3.6,5); fires(t,[(-7,13,.3,3.),(0,15,.3,3.4),(7,14,.3,3.2)],False); D.data.energy=60000*np.exp(-t*2.5)+12000
        cam((.3,-11,2.0),(0,4,5.2),54,.10*np.exp(-t*1.5),t,roll=-4+6*u)
    return .5,'raid',f
@shot
def s16():
    airfield(5); light('night',1.2); P=Plane(bombs=3); P.put((-.9,1.5,1.62),yaw=-24,pitch=-9,on=False,spin=.9); H=[nadia(),pal(0),pal(1)]; b=bomb(); lampp((1.2,-1.8,2.1),120,(1,.66,.34),.4); lampp((-1.8,-1.4,1.6),50,(.6,.7,1),.4); b2=bomb(); lt=lantern((1.25,-.55,.02)); flame_glow((1.25,-.75,.45),30,(1,.6,.25),.1)
    def f(t,u):
        l=E(np.clip((t-.15)/1.0,0,1)); st=1+.05*sin(t*7)*(1-l); z=lerp(.52,1.20,l); c=np.array([0,-1.35,z])
        for h,sg in((H[0],1),(H[1],-1)):
            cr=.34*(1-l); r_=np.array([sg*.62,-1.30,.0]); Y=euler(-sg*82+0); inv=Y.T
            tg=lambda dx,dy,dz: tuple(inv@(c+np.array([sg*dx,dy,dz])-r_)); h.pose(root=tuple(r_),yaw=-sg*82,hips=(0,.10*(1-l),-cr),pelvis=(0,16*(1-l),0),chest=(0,26*(1-l)-4*l,0),head=(sg*8*l,-4,0),lf=dict(p=(.18,-.10,.075),pole=(.4,-1,.2)),rf=dict(p=(-.18,.12,.075),pole=(-.4,-1,.2)),lh=dict(p=tg(.20,sg*(.16),-.12),pole=(1,.4,-.6),d=(-.1,-1,.0),n=(0,-.2,1)),rh=dict(p=tg(.20,-sg*(.16),-.12),pole=(-1,.4,-.6),d=(.1,-1,.0),n=(0,-.2,1)),expr={'grit':.75*(1-l*.6),'downL':.5,'downR':.5,**blink(t,(.7,))},lc=.35,rc=.35)
        b.matrix_world=Matrix.Translation(c)@Matrix.Rotation(.04*sin(t*5),4,'X')
        k=CK.play(H[2],(t+.2)%CK.per,travel=False,root=(1.9-t*.55,1.2-t*.9,0),yaw=-26,arms=False,lean=-6); H[2].pose(**{**k,**dict(lh=dict(p=(.12,-.40,.98),pole=(1,.4,-.6),d=(-1,-.3,.2),n=(0,-.1,1)),rh=dict(p=(-.12,-.40,1.02),pole=(-1,.4,-.6),d=(1,-.3,.2),n=(0,-.1,1)),lc=.4,rc=.4,expr=BRAVE)}); b2.matrix_world=Matrix.Translation((1.9-t*.55,1.2-t*.9,0))@Matrix(euler(-26).tolist()).to_4x4()@Matrix.Translation((0,-.36,1.12))@Matrix.Rotation(pi/2,4,'Z')
        cam(lerp((.25,-5.5,.80),(.12,-5.0,1.0),E(u)),lerp((0,-1.2,.92),(0,-1.2,1.18),E(u)),46,.006,t)
    return 1,'night',f
@shot
def s17():
    airfield(6); light('moon',1.2); P=Plane(); N_=nadia(goggles='down'); G=pal(0,goggles='down',lod=0); LA=[lantern((sg*3.2,y,.02)) for sg in(-1,1) for y in(-6,-1,4,9)]; [flame_glow((sg*3.2,y,.5),60,(1,.6,.25),.1) for sg in(-1,1) for y in(-6,-1,4)]; L=lampp((0,0,0),170,(.85,.88,1),.6)
    def f(t,u):
        w=t/1.1; p=np.array([.2,13-19*w,1.62+max(0,w-.25)**1.5*5.4]); P.put(p,pitch=-3-9*ss(.2,.6,w),roll=3*sin(t*9),spin=t*40); P.pilot(N_,expr=BRAVE); P.pilot(G,SEAT2); P.scarf(N_,t); L.location=p+[1.,-5,-.6]; exhaust(P,t)
        for i in range(12): g=(t*2.5+i/12)%1; FX.append(dict(k='smoke',p=[rng(i).uniform(-2,2),p[1]+2+g*7,.3+g*.8],s=.4+g*1.5,a=.35*(1-g),c=(.22,.20,.34),i=i%8,r=i))
        cam((-.7,-8.6,.55),lerp((0,p[1],2.0),(0,p[1],p[2]+.3),w),50,.03+.09*ss(.5,1,w),t,roll=-6)
    return .5,'moon',f
@shot
def s18():
    camp(12,34,80,1.,210,amp=.8); light('moon',1.1); P=Plane(True,bombs=0); b=[bomb() for _ in range(3)]; fl=[flame_glow((x,y,3),2500,(1,.5,.2),.5) for x,y in((6,8),(-10,-2),(3,-12))]
    def f(t,u):
        z=58-34*t**1.4; c=np.array([0,-t*9,z]); 
        for i,o in enumerate(b): q=c+np.array([(-1.0,1.05,.1)[i],(0,-1.8,-4.2)[i],(0,-2.6,-4.)[i]]); o.matrix_world=Matrix.Translation(q)@Matrix.Rotation(1.25+.1*sin(t*5+i),4,'X')@Matrix.Rotation(t*4+i,4,'Y')@Matrix.Scale(2.0,4)
        P.put((3,-14,74),roll=20,yaw=10); fires(t,[(6,8,.3,1.5),(-10,-2,.3,1.4),(3,-12,.3,1.5)],False); [boom((x,y,.4),t,t0,3.,i) for i,(x,y,t0) in enumerate(((-7,-24,.15),(6,-19,.5),(-3,-13,.8)))]
        cam(c+[.3,2.9,5.4],c+[0,-1.6,-4],52,.05,t,roll=-10+24*u)
    return .5,'moon',f
@shot
def s19():
    light('moon',1.1); P=Plane(); N_=nadia(goggles='down',lod=0); G=pal(0,goggles='down',lod=0); it=[]; ground((.03,.035,.05),size=300,amp=2.,seed=4); r=rng(2); [pine(it,r.uniform(-60,60),r.uniform(-90,-14),r.uniform(6,11),5) for _ in range(70)]; o=build('af',it,CM(),0,False); L=lampp((0,0,0),900,(.85,.92,1),1.)
    def f(t,u):
        p=np.array([2.6*sin(t*5.2),0,18+.9*cos(t*5)]); P.put(p,yaw=180,pitch=2,roll=34*cos(t*5.2),spin=t*40); P.pilot(N_,seat=SEAT); P.pilot(G,SEAT2,head=(150,0,0) if 0 else (30,0,0)); P.scarf(N_,t); L.location=p+[2,-5,-2]; exhaust(P,t); o.location.y=0
        for i,(x,y) in enumerate(((-15,44),(-7,30),(6,36),(16,48),(0,62),(24,60))): b=np.array([x,y-t*8,1.]); beam(b,b+n([-x*.35+14*sin(t*2.6+i*1.9),-6,34])*58,.6,3.8,.28,fo=.4)
        for i,(x,z,t0) in enumerate(((-5,21,.08),(5.4,16,.35),(-4,14.5,.62),(4.2,22,.85))): flak((x,10+i*3,z),t,t0,1.7,i+30)
        tracers(t,5,10,[(-18,18),(40,60),(0,2)],[(-7,7),(-4,8),(20,32)],.6,s=.05)
        cam((p[0]*.35,-9.8,20.2),(p[0]*.6,8,17.4),50,.04,t,roll=-9*cos(t*5.2))
    return .5,'moon',f
@shot
def s20():
    light('raid',.85); P=Plane(); N_=nadia(goggles='down',dirt=.3); G=pal(0,goggles='down',lod=0); L=lampp((0,0,0),60,(1,.55,.22),.25)
    def f(t,u):
        P.put(bob(t),roll=-16+8*sin(t*5),pitch=6,spin=t*40); P.pilot(N_,head=(-24+10*u,8,0),chest=(0,6,0),expr={'grit':.9,'downL':1,'downR':1,'open':.45}); P.pilot(G,SEAT2,head=(20,8,0),expr=FEAR); P.scarf(N_,t); h=np.array(P.M@Vector(N_.P['head']))+[0,0,.05]; L.location=np.array(P.M@Vector((-.9,-1.5,.35))); L.data.energy=70*(1+.6*sin(t*33)*sin(t*21))
        moonclouds(t,6,30,(-15,-9),22,c=(.6,.18,.12)); [flak((x,y,z),t,t0,1.7,i+9) for i,(x,y,z,t0) in enumerate(((5,14,3,.05),(-4,16,4,.4),(4,12,0,.75)))]; tracers(t,4,8,[(-12,12),(20,40),(-20,-15)],[(-8,8),(2,14),(8,16)],.5,s=.03)
        cam(np.array(P.M@Vector((-.30,-1.72,.92)))-[0,.25*(1-u),0],h-[0,0,.03],39,.02,t,roll=8)
    return .5,'raid',f
@shot
def s21():
    airfield(4); light('sunrise'); P=Plane(bombs=0); P.put((0,0,1.62),pitch=-9,on=False,spin=.35); N_=nadia(dirt=.45); Q=[Plane(True,wires=False) for _ in range(2)]; Q[0].put((8,8,1.6),yaw=-20,pitch=-9,on=False); Q[1].put((-9,11,1.6),yaw=15,pitch=-9,on=False); L=lampp((1.0,-1.9,2.7),40,(1,.80,.60),.4)
    def f(t,u):
        d=E(np.clip((t-.35)/.9,0,1)); P.pilot(N_,head=(14*d,4+44*d,16*d),chest=(0,2+30*d,4*d),hips=(0,.05,-.22+.10*d),lh=dict(p=(.24,-.40,1.12),pole=(1,.3,-.4),d=(-1,-.2,0),n=(0,-.1,-1)),rh=dict(p=(-.24,-.40,1.13),pole=(-1,.3,-.4),d=(1,-.2,0),n=(0,-.1,-1)),lc=.3,rc=.3,expr={'innerL':.7,'innerR':.7,'blinkL':d,'blinkR':d,'smile':.25*d})
        h=np.array(P.M@Vector((0,-.12,1.10))); cam(np.array(P.M@Vector(lerp((.34,-1.95,1.20),(.12,-1.50,1.18),E(u)))),h-[0,0,.02],42,.003,t); bigsmoke(t,[(-22,60,3,1.)],(.42,.30,.32),.3)
    return 1,'sunrise',f
@shot
def s22():
    ground((.075,.05,.045),size=260,amp=1.5,seed=4); light('raid',1.1); it=[]; r=rng(2); [pine(it,r.uniform(-60,60),r.uniform(18,90),r.uniform(6,11),5) for _ in range(60)]; build('af',it,CM(),0,False); P=Plane(bombs=0); N_=nadia(goggles='down',lod=0); G=pal(0,goggles='down',lod=0); L=lampp((0,0,0),500,(1,.55,.2),.8)
    pos=lambda t: np.array([-6.5+6.0*t,17-5.5*t,15.5-4.3*t-.7*t*t])
    def f(t,u):
        p=pos(t); P.put(p,yaw=34,pitch=22+6*sin(t*5),roll=-24+18*sin(t*4.3),spin=t*9,on=False); P.pilot(N_,head=(-20,0,0)); P.pilot(G,SEAT2,head=(20,0,0)); P.scarf(N_,t); trail(pos,t); L.location=p+[-.5,-2.5,.8]
        [FX.append(dict(k='fire',p=(p+np.array([0,.5*j-1.2,.5+.25*sin(t*20+j)])).tolist(),s=.75-.1*j,a=1.2,c=(3.2,1.25,.3),i=j,r=j+t*8)) for j in range(4)]
        for i,(x,z,t0) in enumerate(((-3,17,.0),(5,12,.55),(-6,10,1.1),(3,16,1.6))): flak((x,20,z),t,t0,2.,i+40)
        tracers(t,5,9,[(-18,18),(40,60),(0,2)],[(-9,9),(10,18),(12,24)],.7,s=.05); fires(t,[(-14,40,1,2.),(13,46,1,2.2)])
        cam((.4,-5.5,3.2),p*[.75,1,1]-[0,0,.3],50,.05,t,roll=-7+10*u)
    return 1,'raid',f
@shot
def s23():
    ground((.075,.05,.045),size=160,amp=.6,seed=5,craters=((.3,5,2.6),)); light('raid',1.1); P=Plane(bombs=0); P.put((.8,5.6,.75),yaw=-38,pitch=30,roll=-20,on=False,spin=1.2); rubble(80,(-7,7,-3,9),4,(.05,.35)); it=[]; r=rng(3); [pine(it,r.uniform(-40,40),r.uniform(20,60),r.uniform(6,11),5) for _ in range(34)]; build('af',it,CM(),0,False); N_=nadia(dirt=.5); SP=CK.sp*(N_.L['th']+N_.L['ca'])*.985; flame_glow((.5,4.4,2.2),1500,(1,.5,.18),.8); fill((.8,-4.6,1.6),30)
    def f(t,u):
        y=1.6-t*SP; N_.pose(**CK.play(N_,(t*.98)%CK.per,travel=False,root=(-.05,y,gz(-.05,y)-.02),head=(0,2-3*u,0),expr={**BRAVE,'smile':.3*ss(1.2,1.9,t),**blink(t,(.6,1.7))}))
        fires(t,[(.6,4.7,1.2,1.3),(1.7,6.4,.8,1.1),(-1.4,5.2,.3,.7)]); bigsmoke(t,[(-13,34,2,1.),(14,40,2,1.2)])
        for i in range(10): g=(t*.35+i/10)%1; FX.append(dict(k='smoke',p=[rng(i).uniform(-2.4,2.4),2.8+g*1.0,.3+g*1.6],s=.8+g*1.2,a=.35*(1-g)*min(1,g*6),c=(.16,.10,.09),i=i%8,r=i+g))
        cam(lerp((.45,-4.4,.80),(.25,-4.15,1.0),E(u)),(0,y,1.34),43,.008,t)
    return 1,'raid',f
@shot
def s24():
    airfield(4); light('garden',.95); P=Plane(bombs=0); P.put((1.0,3.4,1.62),yaw=16,pitch=-9,on=False,spin=.8); N_=nadia(kind='tunic'); O=sold(3,hat='pilotka'); film.medals(O,((4,.0),)); H=[pal(0,kind='tunic',lod=0),pal(1,kind='tunic',lod=0),pal(2,kind='tunic',lod=0)]
    g=flat('gold',(.95,.60,.12),.25,.85); V,F,_=star5((0,0,0),.060,(0,-1,0),(0,0,1),0,.006); md=build('goldstar',[(V,F,0),(*box((0,.0,.085),(.055,.008,.040)),1)],[g,flat('pred',(.62,.02,.015),.45)],0); fill((.5,-3.6,1.7),24)
    # old Nadia, sixty metres to the right
    X=60.; OW={'macrodetails/caucasian-female-old':1,'macrodetails/universal-female-old-averagemuscle-averageweight':1}; u_=dict(uniform('coat')); u_['top']=flat('ocoat',(.16,.045,.060),.9); OL=Human('oldn',macro=OW,face={'mouth/mouth-upperlip-volume-incr':.4},mats=u_,outfit='coat',hat=None,stubble=0,dirt=0,skin=(.66,.40,.31),iris=(.08,.30,.42),hair=(.62,.60,.57),brow=(.40,.38,.35),browk=.6,old=True,belt=False,star=False); OL.sidehair(flat('oldh',(.62,.60,.57),.6),np.linalg.norm(OL.eyeL0-OL.eyeR0),(OL.eyeL0+OL.eyeR0)/2); OL.pose(root=(X,40,0)); film.medals(OL,((3,.0),(3,-.055))); bn=build('bench',[(*box((X,.45,.46),(1.9,.42,.06)),0),(*box((X,.68,.80),(1.9,.05,.30)),0)]+[(*box((X+sg*.8,.45,.22),(.08,.40,.44)),0) for sg in(-1,1)],[flat('bench',(.16,.075,.032),.8)],.01); fill((X+.8,-2.2,1.7),18); q=[Plane(True,wires=False) for _ in range(3)]
    def f(t,u):
        [p.put((X-30,60,30)) for p in q]; t<BAR and OL.pose(root=(X,40,0))
        if t<BAR:
            a=E(np.clip((t-.10)/.55,0,1)); s=ss(1.0,1.5,t); N_.pose(root=(.30,-.1,gz(.3,-.1)-.02),yaw=-24,chest=(0,-3+breathe(t)*.3,0),head=(-6+18*s,1,0),expr={'smile':.25+.6*s,'innerL':.5,'innerR':.5,**blink(t,(.7,))}); c=np.array(N_.P['spine_03']+N_.R['spine_03']@np.array([.060,-.165,.09])); m=lerp(c+[-.20,-.30,-.10],c,a); g_=gz(-.48,-.45)-.02; r_=np.array([-.48,-.45,g_]); Y=euler(78); w=euler(78).T@(m+np.array([-.15,-.06,-.02])-r_)
            O.pose(root=tuple(r_),yaw=78,chest=(0,5,0),head=(-4,8,0),expr={'smile':.6},rh=dict(p=tuple(w),pole=(-1,.4,-.7),d=(.15,-1,.05),n=(1,0,-.2)),lh=dict(p=tuple(w+np.array([.10,.05,-.03])),pole=(1,.4,-.7),d=(-.15,-1,.05),n=(-1,0,-.2)),lc=.5,rc=(.5,.4,.6,.7,.7)); md.matrix_world=Matrix.Translation(m)@Matrix(euler(-24).tolist()).to_4x4()
            for i,h in enumerate(H):
                w_=.05*abs(sin(t*9+i)); h.pose(root=((-1.5,1.55,2.45)[i],(1.9,1.5,2.4)[i],0),yaw=(16,-20,-26)[i],lh=dict(p=(.05+w_,-.32,1.24),pole=(1,.3,-.7),d=(-.3,-.5,1),n=(-1,0,0)),rh=dict(p=(-.05-w_,-.32,1.24),pole=(-1,.3,-.7),d=(.3,-.5,1),n=(1,0,0)),lc=.1,rc=.1,expr={**JOY,'open':.3})
            cam(lerp((.55,-3.5,1.45),(.40,-2.7,1.42),E(t/BAR)),(.02,-.1,1.26),42,.004,t)
        else:
            t2=t-BAR; v=t2/BAR; OL.pose(root=(X,.28,-.02),yaw=8,hips=(0,.10,-.45),chest=(0,2+breathe(t)*.4,0),head=(lerp(4,-14,E(min(1,v*1.4))),lerp(8,-20,E(min(1,v*1.4))),0),lf=dict(p=(.12,-.42,.075),pole=(.2,-1,.6)),rf=dict(p=(-.12,-.44,.075),pole=(-.2,-1,.6)),lh=dict(p=(.07,-.34,.62),pole=(1,.3,-.3),d=(-.7,-.6,-.1),n=(0,0,-1)),rh=dict(p=(-.05,-.36,.66),pole=(-1,.3,-.3),d=(.7,-.6,-.1),n=(0,0,-1)),expr={'smile':.55*ss(.4,1.4,t2),'innerL':.7,'innerR':.7,**blink(t2,(.5,1.6))},gaze=(0,-6))
            for i,p in enumerate(q): p.put((X-9+t2*3.4+i*3.2,38+i*3,17.5+(1.4 if i==1 else 0)),yaw=78,roll=-4,on=True,spin=t*40)
            cam(lerp((X+.65,-2.9,1.0),(X+.35,-1.9,1.06),E(v)),(X,.3,lerp(1.16,1.20,v)),44,.003,t)
    return 2,'garden',f
@shot
def s25():
    airfield(4); light('sunrise',.95); P=Plane(bombs=0); P.put((.0,1.9,1.62),pitch=-9,on=False,spin=.55); N_=nadia(); g=flat('gold',(.95,.60,.12),.25,.85); V,F,_=star5((0,0,0),.060,(0,-1,0),(0,0,1),0,.006); md=build('goldstar',[(V,F,0),(*box((0,.0,.085),(.055,.008,.040)),1)],[g,flat('pred',(.62,.02,.015),.45)],0); G0=gz(0,-2.6)-.02; fill((.75,-4.7,1.7),26)
    def f(t,u):
        s=E(np.clip((t-2.1)/.7,0,1)); N_.pose(root=(0,-2.6,G0),yaw=-6,chest=(0,-3+breathe(t)*.4,0),head=(lerp(30,2,E(np.clip(t/1.3,0,1))),1-3*s,3*s),expr={**{k:v*(1-s) for k,v in BRAVE.items()},'wideL':.45,'wideR':.45,'smile':.15+.7*s,**blink(t,(.75,2.2,3.5))},lh=dict(p=(.23,-.02,.95),pole=(1,.5,0),d=(-.6,-.5,-.4),n=(-.6,.4,-.5)),rh=dict(p=(-.23,-.02,.95),pole=(-1,.5,0),d=(.6,-.5,-.4),n=(.6,.4,-.5)))
        md.matrix_world=Matrix((np.array([[*N_.R['spine_03'][i],(N_.P['spine_03']+N_.R['spine_03']@np.array([.060,-.168,.09]))[i]] for i in range(3)]+[[0,0,0,1]])).tolist())
        cam(lerp((.42,-5.25,1.36),(.14,-4.35,1.44),E(u)),lerp((0,-2.6,1.24),(0,-2.6,1.38),u),37,.003,t)
    return 2,'sunrise',f
@shot
def s26():
    light('bigmoon',1.1); P=Plane(); N_=nadia(goggles='down'); G=pal(0,goggles='down',lod=0); Q=[Plane(True,wires=i<2,ribs=i<2) for i in range(4)]; L=lampp((0,0,0),200,(.80,.84,1),.5); q=[(-7.2,8,1.6),(7.4,9.5,-1.2),(-13,18,3.6),(13.5,20,2.0)]
    def f(t,u):
        w=.35*u+.65*E(u); y=lerp(30,-1.0,w); p=np.array([1.6*(1-w)+.25*sin(t*1.3)*(1-w),y,lerp(5.0,-.55,w)])+bob(t); P.put(p,yaw=-6+6*w,pitch=4-4*w,roll=10*sin(t*1.1+.6),spin=t*40); P.pilot(N_,head=(6*sin(t),1,0),expr={**BRAVE,'smile':.7*ss(3.6,5,t)}); P.pilot(G,SEAT2,head=(12*sin(t*1.3),0,0)); P.scarf(N_,t); exhaust(P,t); L.location=p+[1.3,-4.6,.5]
        for i,h in enumerate(Q): x,yy,z=q[i]; h.put((x+p[0]*.5,y+yy,p[2]+z+.3*sin(t*1.7+i*2)),yaw=-4,roll=6*sin(t*1.2+i),pitch=2,spin=t*40)
        moonclouds(t,8,64,(-13,-6),13,y=(-4,130),x=60,a=.55,s=(7,14)); cam((.35,-8.3,.95),(p[0]*.4,p[1],p[2]*.7+.95*w+.3*(1-w)),lerp(48,25,w),.010,t,roll=3*sin(t*.8))
    return 3,'bigmoon',f
if __name__=='__main__': film.run()
