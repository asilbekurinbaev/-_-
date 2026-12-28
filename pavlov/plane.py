"""Polikarpov Po-2, slightly caricatured: nose -Y, up +Z, origin in the fuselage under the front cockpit."""
from world import *
SEAT=np.array([0,.02,-.34]); SEAT2=np.array([0,1.28,-.34])
def pmats(): return [flat('ptop',(.060,.085,.032),.55,var=(1.2,.25)),flat('pbelly',(.12,.19,.25),.6),flat('pmetal',(.055,.055,.06),.35,.6),flat('pwood',(.23,.085,.028),.4),flat('pdark',(.012,.010,.010),.8),flat('pred',(.62,.02,.015),.45),flat('ptire',(.02,.02,.02),.8),flat('pleather',(.115,.048,.018),.5),flat('pskin',(.62,.36,.25),.6)]
def rsec(y,w,h,z,m=16,e=.62):
    a=np.linspace(0,2*pi,m,endpoint=False)+pi/m; c,s=np.cos(a),np.sin(a); return np.stack([np.sign(c)*np.abs(c)**e*w/2,np.full(m,y),z+np.sign(s)*np.abs(s)**e*h/2],1)
def star5(c,R,nv,up,mi=5,t=.012):
    nv=n(nv); up=n(up); x=np.cross(up,nv); V=[np.array(c)+nv*t*2]
    for i in range(10): a=pi/2+i*pi/5; q=R if i%2==0 else R*.42; V.append(np.array(c)+x*q*cos(a)+up*q*sin(a)+nv*t)
    return np.array(V),[[0,i+1,(i+1)%10+1] for i in range(10)],mi
def wing(z,half,y0,ch,mi0,dih=0.03,tk=.15):
    xs=[-1,-.985,-.95,-.88,-.7,-.4,-.1,.1,.4,.7,.88,.95,.985,1]; secs=[]
    for u in xs:
        k=max(.05,(1-abs(u)**7))**.5; c=ch*(.35+.65*k); a=np.linspace(0,2*pi,12,endpoint=False); yy=np.cos(a)*c/2; zz=np.sin(a)*tk/2*(.45+.55*k)*np.where(np.cos(a)<0,1,.55); secs.append(np.stack([np.full(12,u*half),y0+yy+(ch-c)*.05,z+zz+abs(u)*half*dih+.02],1))
    return [(*loft(secs),mi0)]
def bomb():
    a=[(-.42,.01),(-.38,.06),(-.26,.115),(-.05,.13),(.12,.11),(.30,.05),(.42,.035)]; secs=[np.stack([np.cos(t:=np.linspace(0,2*pi,16,endpoint=False))*r,np.full(16,y),np.sin(t)*r],1) for y,r in a]; it=[(*loft(secs),0),(*tube((0,-.44,0),(0,-.38,0),.02,.05),1)]
    for q in range(4): R=ax([0,1,0],q*pi/2+pi/4); it.append((*box(R@np.array([.075,.35,0]),(.12,.18,.012),R),0))
    it.append((*tube((0,-.20,0),(0,-.16,0),.132,.132,18),1)); return build('bomb',it,[flat('bombm',(.065,.075,.055),.45,.2),flat('bombr',(.60,.08,.03),.4)],.004)
class Plane:
    def __init__(s,dummy=False,bombs=4,wires=True,ribs=True):
        it=[]; S_=[(-2.35,.62,.62,-.02),(-2.15,.86,.86,-.02),(-1.3,1.0,1.06,0),(.3,1.02,1.12,0),(1.5,.92,1.02,.03),(3.0,.50,.66,.10),(4.35,.12,.34,.18)]
        it.append((*loft([rsec(*q) for q in S_]),0)); it.append((*loft([rsec(y,w*.93,h*.5,z-h*.27) for y,w,h,z in S_[1:6]]),1))
        # engine: drum, five finned cylinders, exhaust, hub
        it+=[(*tube((0,-2.62,0),(0,-2.3,0),.27,.34,20),2),(*tube((0,-2.80,0),(0,-2.62,0),.13,.2,16),2),(*tube((0,-3.0,0),(0,-2.78,0),.05,.10,14),2)]
        for i in range(5):
            a=pi/2+i*2*pi/5; d=np.array([cos(a),0,sin(a)]); it.append((*tube(d*.22+[0,-2.48,0],d*.66+[0,-2.48,0],.10,.10,12),2)); it+=[(*tube(d*(.36+j*.085)+[0,-2.48,0],d*(.385+j*.085)+[0,-2.48,0],.145,.145,14),2) for j in range(4)]
        it.append((*tube((.42,-2.2,-.36),(.50,-1.3,-.46),.05,.05),3))
        # cockpits
        for y in(.02,1.28):
            a=np.linspace(0,2*pi,24,endpoint=False); ring=[np.stack([np.cos(a)*(.36+.045*cos(b)),y+np.sin(a)*(.42+.045*cos(b)),np.full(24,.565)-.10*np.cos(a)**2+.045*np.sin(b)],1) for b in np.linspace(0,2*pi,8)]; it.append((*loft(ring),7)); it.append((np.concatenate([ring[0]*[.99,1,1]-[0,0,.004],[[0,y,.56]]]),[[i,(i+1)%24,24] for i in range(24)],4))
            for sg in(-1,1): it.append((*tube((sg*.24,y-.44,.55),(sg*.20,y-.50,.74),.011,.011,6),2))
            it.append((*tube((-.20,y-.50,.74),(.20,y-.50,.74),.011,.011,6),2))
        # wings
        it+=wing(1.42,4.7,-.95,1.45,0); it+=wing(-.50,4.4,-.35,1.40,0); it+=[(q[0]-[0,0,.035],q[1],1) for q in wing(1.42,4.66,-.95,1.38,1,tk=.10)+wing(-.50,4.36,-.35,1.33,1,tk=.10)]
        if ribs:
            for u in np.linspace(-.9,.9,17):
                for z,h,y0,c in((1.42,4.7,-.95,1.3),(-.50,4.4,-.35,1.26)): x=u*h; zz=z+abs(x)*.03+.02; P=[(x,y0-c/2+.02,zz+.03),(x,y0-c*.25,zz+.074),(x,y0+c*.1,zz+.050),(x,y0+c/2-.05,zz+.012)]; it+=[(*tube(a,b,.013,.013,4),0) for a,b in zip(P,P[1:])]
        for sg in(-1,1):
            for x in(2.9,): 
                a,b=(sg*x,-1.35,1.42+x*.03),(sg*x,-.75,-.40+x*.03); c,d=(sg*x,-.55,1.42+x*.03),(sg*x,.05,-.40+x*.03); it+=[(*tube(a,b,.035,.035,8),3),(*tube(c,d,.035,.035,8),3),(*tube(c,b,.022,.022,8),3)]
            it+=[(*tube((sg*.40,-1.35,.48),(sg*.55,-1.35,1.42),.028,.028,8),2),(*tube((sg*.40,-.75,.52),(sg*.55,-.55,1.42),.028,.028,8),2)]
            if wires: it+=[(*tube((sg*.45,-1.0,.45),(sg*2.9,-.95,1.48),.008,.008,4),2),(*tube((sg*.45,-.45,-.45),(sg*2.9,-.95,1.48),.008,.008,4),2),(*tube((sg*.5,-.95,1.42),(sg*2.9,-.35,-.38),.008,.008,4),2)]
            it.append(star5((sg*3.4,-.95,1.42+3.4*.03+.095),.42,(0,0,1),(0,-1,0))); it.append(star5((sg*3.2,-.35,-.50+3.2*.03-.075),.42,(0,0,-1),(0,-1,0))); it.append(star5((sg*.395,2.35,.06),.27,(sg,0.18,0),(0,0,1)))
            # wheels
            it+=[(*tube((sg*.38,-1.35,-.48),(sg*.80,-1.25,-1.22),.035,.035,8),2),(*tube((sg*.38,-.45,-.48),(sg*.80,-1.2,-1.22),.03,.03,8),2),(*tube((sg*.80,-1.22,-1.22),(sg*.94,-1.22,-1.22),.36,.36,24),6),(*tube((sg*.79,-1.22,-1.22),(sg*.95,-1.22,-1.22),.17,.17,16),2),(*tube((sg*.45,3.95,.30),(sg*.06,4.05,.85),.012,.012,5),2)]
            it.append((*box((sg*2.0,-.35,-.545),(.07,.55,.10)),2)); it.append((*box((sg*1.3,-.35,-.56),(.07,.55,.10)),2))
        it.append((*tube((-.8,-1.22,-1.22),(.8,-1.22,-1.22),.03,.03,8),2))
        pl=lambda pts,t,ax_: loft([np.array([[(-t if ax_=='x' else p),(q),(r)] if ax_=='x' else [p,q,r-t] for p,q,r in pts]),np.array([[t if ax_=='x' else p,q,r] if ax_=='x' else [p,q,r+t] for p,q,r in pts])])
        it.append((*pl([(-1.55,4.1,.28),(-1.45,3.75,.28),(-.3,3.45,.28),(.3,3.45,.28),(1.45,3.75,.28),(1.55,4.1,.28),(1.35,4.55,.28),(-1.35,4.55,.28)],.03,'z'),0)); it.append((*pl([(0,3.55,.30),(0,3.95,.95),(0,4.25,1.12),(0,4.62,1.02),(0,4.80,.55),(0,4.70,.0),(0,4.35,.10)],.03,'x'),0)); it.append((*pl([(0,4.30,.32),(0,4.32,1.04),(0,4.62,.98),(0,4.76,.55),(0,4.68,.32)],.033,'x'),5)); it.append((*tube((0,4.1,.05),(0,4.4,-.28),.03,.02,8),2))
        if dummy:
            for y in(.02,1.28):
                t=np.linspace(0,2*pi,16,endpoint=False); e=lambda c,r:loft([np.stack([c[0]+np.cos(t)*r[0]*cos(b),c[1]+np.sin(t)*r[1]*cos(b),np.full(16,c[2]+r[2]*sin(b))],1) for b in np.linspace(-1.5,1.5,9)])
                it+=[(*e((0,y,.98),(.155,.17,.19)),7),(*e((0,y-.05,.95),(.115,.14,.14)),8),(*e((0,y,.66),(.27,.18,.24)),7),(*box((0,y-.165,1.02),(.20,.06,.075)),2)]
        s.o=build('po2',it,pmats(),.006); P=[]
        for sg in(-1,1): 
            secs=[]
            for r,w,t_,tw in((.06,.10,.09,1.1),(.3,.15,.07,.8),(.7,.19,.045,.5),(1.05,.16,.03,.35),(1.16,.05,.015,.3)): c,q=cos(tw),sin(tw); a=np.linspace(0,2*pi,10,endpoint=False); x,z_=np.cos(a)*w/2*2,np.sin(a)*t_/2; secs.append(np.stack([x*c-z_*q,(x*q+z_*c)*.6,np.full(10,r*sg)],1))
            P.append((*loft(secs),3))
        s.prop=build('prop',P,pmats(),0); s.prop.parent=s.o; s.prop.location=(0,-2.86,0)
        s.b=[]
        for i in range(bombs): b=bomb(); b.parent=s.o; b.location=((-1)**i*(1.3+.7*(i//2)),-.35,-.74); s.b.append(b)
        s.crew=[]; s.sc=None; s.M=Matrix.Identity(4)
    def put(s,p,yaw=0,pitch=0,roll=0,spin=0.,on=True):
        """pitch + = nose down, roll + = to its left; spin = propeller angle, on = blurred disc"""
        on=bool(on); R=np.eye(4); R[:3,:3]=euler(yaw,pitch,roll); R[:3,3]=p; s.M=Matrix(R.tolist()); s.o.matrix_world=s.M; s.prop.rotation_euler=(0,spin,0); s.prop.hide_render=on
        if on:   # the turning propeller is drawn by post.py as see-through fans, so it has no render noise
            import film; w=lambda a,r: list(map(float,s.M@Vector((cos(a)*r,-2.865,sin(a)*r)))); L=[[.10,[w(q,1.16) for q in np.linspace(0,2*pi,40,endpoint=False)]]]
            for sg in(0,pi):
                for hw in(1.0,.72,.46,.24): q=np.linspace(-hw/2,hw/2,9)-spin+sg; L.append([.13,[w(e,.10) for e in q]+[w(e,1.16) for e in q[::-1]]])
            film.FX.append(dict(k='fan',p=w(0,0),s=1.16,L=L))
        return s.M
    def pilot(s,H,seat=SEAT,t=0,lean=0,**k):
        kw=dict(root=tuple(seat),yaw=0,hips=(0,.05,-.22),chest=(0,-2+lean,0),lf=dict(p=(.12,-.50,.36),pole=(.1,-.4,1),d=(0,-1,.2)),rf=dict(p=(-.12,-.50,.36),pole=(-.1,-.4,1),d=(0,-1,.2)),lh=dict(p=(.10,-.26,.80),pole=(1,.4,-.8),d=(-.2,-1,0),n=(-1,0,0)),rh=dict(p=(-.06,-.27,.80),pole=(-1,.4,-.8),d=(.2,-1,0),n=(1,0,0)),lc=.8,rc=.8); kw.update(k); H.pose(**kw); H.mount(s.M)
    def scarf(s,H,t,col=(.80,.78,.72),L=1.15,wd=.075,amp=1.):
        """white silk scarf streaming behind the pilot"""
        m=14
        if s.sc is None: s.sc=mesh_obj('scarf',np.zeros((m*2,3)),[[i*2,i*2+1,i*2+3,i*2+2] for i in range(m-1)],flat('silk',col,.7),1)
        c=H.P['neck_01']+np.array([.02,.10,.035]); V=[]
        for i in range(m): u=i/(m-1); w=amp*u*.22; q=c+np.array([.06+sin(t*13-u*7)*w+.62*u,u*L,cos(t*11-u*6)*w*.6+.16*u]); r=n([cos(t*9-u*5)*.5,0,1]); V+=[q-r*wd*(.5+.3*u),q+r*wd*(.5+.3*u)]
        s.sc.data.vertices.foreach_set('co',np.array(V).ravel().astype('f')); s.sc.data.update(); s.sc.matrix_world=s.M
