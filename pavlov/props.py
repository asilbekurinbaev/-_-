from human import *
def join(name,items,mat=None):
    """merge (verts,faces,matindex) tuples into one object"""
    V=[];F=[];M=[];n0=0
    for v,f,m in items: V.append(np.asarray(v,float)); F+=[[i+n0 for i in q] for q in f]; M+=[m]*len(f); n0+=len(v)
    me=bpy.data.meshes.new(name); me.from_pydata(np.concatenate(V).tolist(),[],F); 
    return me,M
def box(c,s,R=None,taper=1.):
    x=np.array([[-1,-1,-1],[1,-1,-1],[1,1,-1],[-1,1,-1],[-1,-1,1],[1,-1,1],[1,1,1],[-1,1,1]])*.5; x[4:,:2]*=taper; x=x*np.array(s); 
    if R is not None: x=x@np.asarray(R).T
    return x+np.array(c),[[0,3,2,1],[4,5,6,7],[0,1,5,4],[1,2,6,5],[2,3,7,6],[3,0,4,7]]
def tube(a,b,r,r2=None,m=12):
    a,b=np.array(a,float),np.array(b,float); d=n(b-a); u=n(np.cross(d,[0,0,1] if abs(d[2])<.9 else [1,0,0])); v=np.cross(d,u); r2=r if r2 is None else r2; t=np.linspace(0,2*pi,m,endpoint=False)
    c=np.outer(np.cos(t),u)+np.outer(np.sin(t),v); return np.concatenate([a+c*r,b+c*r2]),[[i,(i+1)%m,m+(i+1)%m,m+i] for i in range(m)]+[list(range(m))[::-1],list(range(m,2*m))]
def loft(secs,m=None):
    V=np.concatenate(secs); m=len(secs[0]); return V,[[r*m+i,r*m+(i+1)%m,(r+1)*m+(i+1)%m,(r+1)*m+i] for r in range(len(secs)-1) for i in range(m)]+[list(range(m))[::-1],[(len(secs)-1)*m+i for i in range(m)]]
def build(name,items,mats,bev=.003,smooth=True):
    me,M=join(name,items); 
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index',M); me.update(); rest(me)
    if smooth: me.shade_smooth()
    o=bpy.data.objects.new(name,me); bpy.context.scene.collection.objects.link(o)
    if bev: q=o.modifiers.new('b','BEVEL'); q.width=bev; q.segments=2; q.limit_method='ANGLE'; q.harden_normals=True
    return o
def gunm(): return [flat('gunmetal',(.030,.033,.042),.45,.25,bump=(80,.1)),flat('wood',(.20,.075,.025),.5,bump=(60,.2),var=(18,.35)),flat('wrap',(.3,.26,.16),.95)]
def rect(y,z,w,h): return np.array([[-w/2,y,z-h/2],[w/2,y,z-h/2],[w/2,y,z+h/2],[-w/2,y,z+h/2]])
# weapons: barrel along -Y, up +Z, origin at the trigger hand grip
def ptrd():
    it=[(*tube((0,.02,.045),(0,-1.36,.045),.017,.013),0),(*tube((0,-1.30,.045),(0,-1.42,.045),.027),0),(*tube((0,.14,.045),(0,-.16,.045),.028),0),(*loft([rect(.02,-.01,.04,.06),rect(.03,-.09,.038,.05)]),1),
        (*box((0,.36,.02),(.045,.06,.15)),2),(*tube((0,.34,.04),(0,.12,.045),.02),0),(*box((0,.2,.095),(.045,.16,.03)),1),(*tube((.03,.05,.05),(.085,.07,.02),.008),0),(*tube((0,-.42,.0),(0,-.55,.0),.018),1),(*box((0,-1.2,.075),(.006,.02,.04)),0)]
    for s in(-1,1): it.append((*tube((s*.02,-.80,.03),(s*.17,-.87,-.27),.009),0)); it.append((*box((s*.175,-.875,-.275),(.05,.04,.012)),0))
    it.append((*tube((0,-.80,.045),(0,-.84,.045),.026),0)); return build('ptrd',it,gunm())
def ppsh():
    it=[(*loft([rect(-.02,.03,.05,.06),rect(.10,.015,.045,.055),rect(.30,-.03,.045,.10),rect(.40,-.045,.045,.135)]),1),(*loft([rect(.0,.045,.045,.05),rect(-.26,.045,.045,.05)]),0),(*box((0,-.10,.01),(.048,.24,.045)),1),(*box((0,-.42,.045),(.036,.32,.045)),0),(*tube((0,-.56,.045),(0,-.62,.045),.011),0),
        (*tube((0,-.215,-.045),(0,-.155,-.045),.078,m=24),0),(*tube((0,-.22,-.045),(0,-.15,-.045),.03,m=16),0),(*box((0,-.55,.08),(.006,.015,.03)),0),(*box((0,-.05,.08),(.02,.03,.02)),0)]
    return build('ppsh',it,gunm())
def mosin():
    it=[(*loft([rect(.36,-.06,.04,.12),rect(.10,-.012,.036,.055),rect(0,.012,.034,.05),rect(-.25,.022,.042,.055),rect(-.72,.03,.032,.036)]),1),(*tube((0,.05,.05),(0,-.92,.05),.010,.0085),0),(*tube((.01,.02,.055),(.07,.03,.03),.007),0),(*tube((0,-.86,.03),(0,-1.28,.03),.006,.001),0),(*box((0,-.16,-.02),(.022,.10,.05)),0)]
    return build('mosin',it,gunm())
def enfield():
    it=[(*loft([rect(.36,-.06,.04,.12),rect(.10,-.012,.036,.055),rect(0,.012,.034,.05),rect(-.25,.022,.042,.058),rect(-.76,.03,.036,.046)]),1),(*tube((0,.05,.05),(0,-.82,.05),.012,.011),0),(*tube((.01,.02,.055),(.07,.03,.03),.007),0),(*box((0,-.13,-.025),(.026,.11,.07)),0),(*box((0,-.80,.05),(.034,.05,.05)),0),(*box((0,-.82,.085),(.006,.02,.03)),0)]
    return build('enfield',it,gunm())
def sten():
    it=[(*tube((0,.10,.045),(0,-.34,.045),.021),0),(*tube((0,-.34,.045),(0,-.50,.045),.012),0),(*tube((0,-.22,.045),(0,-.36,.045),.025),0),(*box((.115,-.12,.045),(.20,.034,.022)),0),(*box((.03,-.12,.045),(.05,.055,.045)),0),(*box((0,-.0,.0),(.022,.11,.05)),0),(*loft([rect(.0,-.03,.026,.05),rect(.045,-.09,.03,.05)]),1),(*tube((0,.10,.04),(0,.36,.03),.009),0),(*tube((0,.12,.0),(0,.34,-.06),.009),0),(*box((0,.36,-.02),(.022,.014,.13)),0),(*box((0,-.48,.07),(.005,.012,.025)),0)]
    return build('sten',it,gunm())
def nade():
    it=[(*tube((0,0,-.045),(0,0,.045),.032,.032,14),0),(*tube((0,0,.045),(0,0,.065),.018,.014,10),1)]; return build('nade',it,[flat('nadem',(.06,.07,.025),.6),flat('gunmetal',(.030,.033,.042),.45,.25,bump=(80,.1))],.008)
def mp40():
    it=[(*loft([rect(.02,.0,.03,.04),rect(.05,-.09,.03,.045)]),1),(*box((0,-.05,.035),(.04,.30,.05)),0),(*tube((0,-.2,.045),(0,-.48,.045),.011),0),(*box((0,-.235,-.09),(.022,.035,.21)),0),(*tube((0,.09,.03),(0,.33,.0),.007),0),(*box((0,.335,-.01),(.03,.015,.10)),0)]
    return build('mp40',it,gunm())
def maxim():
    g=gunm()+[flat('mgreen',(.09,.115,.045),.5,.2,bump=(60,.12))]
    it=[(*tube((0,-.02,.0),(0,-.62,.0),.055,m=20),3),(*tube((0,-.60,.0),(0,-.72,.0),.02),0),(*box((0,.13,.0),(.10,.30,.13)),3),(*box((0,-.12,.055),(.56,.012,.25)),3),(*tube((0,.1,-.05),(0,.02,-.32),.05,.09),3),(*tube((-.26,-.05,-.30),(.26,-.05,-.30),.018),0),(*tube((0,.05,-.32),(-.05,.62,-.42),.018),3),(*tube((0,.05,-.32),(.05,.62,-.42),.018),3)]
    for s in(-1,1): it+= [(*tube((s*.24,-.05,-.30),(s*.29,-.05,-.30),.17,m=24),0),(*tube((s*.05,.28,.03),(s*.05,.34,.03),.016),1)]
    return build('maxim',it,g)
def tank():
    """generic 1942 German medium tank, metres, nose -Y"""
    g=[flat('panzer',(.10,.115,.115),.55,.25,bump=(7,.25),var=(1.6,.3)),flat('track',(.03,.027,.025),.7,.4,bump=(20,.3)),flat('wheel',(.075,.085,.085),.6,.2),flat('dark',(.01,.01,.01),.8)]
    it=[]; P=lambda pts,w: loft([np.array([[-w/2,y,z] for y,z in pts]),np.array([[w/2,y,z] for y,z in pts])])
    it.append((*P([(-2.7,.75),(-2.35,.45),(2.5,.45),(2.7,1.0),(2.5,1.25),(-1.5,1.25),(-2.0,1.1)],1.9),0)); it.append((*P([(-1.75,1.2),(-1.55,1.72),(2.35,1.62),(2.55,1.2)],2.75),0))
    it+=[(*box((s*1.17,0,1.18),(.62,5.7,.04)),0) for s in(-1,1)]
    oct_=lambda y0,y1,w,z: np.array([[-w*.55,y0,z],[w*.55,y0,z],[w,y0+.55,z],[w*.92,y1-.45,z],[w*.5,y1,z],[-w*.5,y1,z],[-w*.92,y1-.45,z],[-w,y0+.55,z]])
    it2=[(*loft([oct_(-1.0,1.35,1.0,1.70),oct_(-.80,1.25,.86,2.28)]),0),(*box((0,1.55,2.0),(1.3,.6,.42)),0),(*tube((0,.75,2.25),(0,.75,2.55),.36,.34,18),0),(*tube((0,.75,2.55),(0,.75,2.59),.30,.28,18),3),(*box((0,-1.0,2.0),(1.0,.36,.42)),0),(*tube((0,-1.1,2.0),(0,-1.75,2.0),.11,.09),0),(*tube((0,-1.75,2.0),(0,-3.4,2.0),.062,.055),0),(*tube((0,-3.35,2.0),(0,-3.62,2.0),.10,.10),0),(*tube((.38,-1.1,2.0),(.38,-1.42,2.0),.03),3)]
    for s in(-1,1):
        x=s*1.17
        path=[(-2.55,.95),(-2.75,.72),(-2.6,.45),(-2.0,.06),(2.0,.06),(2.6,.42),(2.75,.75),(2.5,1.0)]
        pp=[]
        for i in range(len(path)):
            a,b=np.array(path[i]),np.array(path[(i+1)%len(path)]); k=max(1,int(np.linalg.norm(b-a)/.17)); pp+=[a+(b-a)*j/k for j in range(k)]
        for i,p in enumerate(pp):
            q=pp[(i+1)%len(pp)]; d=n([0,*(q-p)]); up=np.cross([1,0,0],d); it.append((*box((x,(p[0]+q[0])/2,(p[1]+q[1])/2),(.42,.15,.05),np.stack([[1,0,0],d,up],1)),1))
        for i in range(8): y=-1.95+i*.56; it+=[(*tube((x-s*.02,y,.33),(x+s*.20,y,.33),.24,m=20),2),(*tube((x+s*.20,y,.33),(x+s*.23,y,.33),.09,m=12),1)]
        it+=[(*tube((x,-2.5,.7),(x+s*.2,-2.5,.7),.27,m=16),2),(*tube((x,2.45,.72),(x+s*.2,2.45,.72),.27,m=16),2)]
        it+=[(*tube((s*.9,-1.75,1.3),(s*.9,-1.9,1.3),.09),0)]
    it+=[(*tube((-.6,-1.62,1.45),(-.6,-2.0,1.45),.03),3),(*box((.55,-1.68,1.48),(.5,.12,.14)),3),(*box((0,2.72,.95),(1.4,.16,.3)),1)]
    h=build('tank',it,g,.012); t=build('turret',it2,g,.02); t.parent=h; return h,t
# ---- holding a two-handed weapon
def grip(H,q,R,G,palm=.085):
    """wrist position so that point G lies in the palm; R = (finger dir, palm normal)"""
    d,pn=n(R[0]),n(R[1]); pn=n(pn-d*np.dot(pn,d)); return np.asarray(G)-d*palm*1.15*H.scale-pn*.028*H.scale,d,pn
def aim(H,W,muzzle,at,fore,**kw):
    """W weapon object, `at` trigger-grip position (character space, scaled m), muzzle direction, fore = y offset of left hand"""
    y=-n(muzzle); x=n(np.cross(y,UP)); z=np.cross(x,y); roll=kw.pop('wroll',0); 
    if roll: q=ax(y,roll); x=q@x; z=q@z
    Mx=np.stack([x,y,z],1); at=np.asarray(at,float)
    rp,rd,rn=grip(H,'r',(-y*.75-z*.55-x*(-.10),x*(-1)*-1),at+Mx@np.array([-.012,.015,-.035])); lp,ld,ln=grip(H,'l',(-y*.55+x*-.0+z*.15+x*(-.8)*1,z),at+Mx@np.array([0,fore,kw.pop('fz',-.0)]))
    H.pose(rh=dict(p=rp,d=rd,n=rn,pole=kw.pop('rpole',(-1,.35,-.6)),raw=True),lh=dict(p=lp,d=ld,n=ln,pole=kw.pop('lpole',(.5,.1,-1)),raw=True),rc=(.6,.35,.95,1,1),lc=(.5,.75,.8,.85,.85),**kw)
    Y=euler(kw.get('yaw',0)); m=np.eye(4); m[:3,:3]=Y@Mx; m[:3,3]=Y@at+np.array(kw.get('root',(0,0,0))); W.matrix_world=Matrix(m.tolist())
