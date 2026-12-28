"""Cartoon bear: smooth union of round shapes -> marching cubes, combed fur tufts, own small rig with the same pose() call as Human."""
from props import *
import os,hashlib
LIMB={'l':1,'r':-1}
def ell(p,c,r): q=(p-c)/r; k0=np.linalg.norm(q,axis=1); k1=np.linalg.norm(q/r,axis=1)+1e-9; return k0*(k0-1)/k1
def cone(p,a,b,ra,rb): a=np.array(a,float); d=np.array(b,float)-a; h=np.clip((p-a)@d/(d@d),0,1); return np.linalg.norm(p-a-h[:,None]*d,axis=1)-(ra+(rb-ra)*h)
def smin(a,b,k): h=np.maximum(k-np.abs(a-b),0)/k; return np.minimum(a,b)-h*h*k*.25
class Bear:
    B=['pelvis','spine','chest','neck','head','jaw']+[b+'_'+q for q in 'lr' for b in('ear','ua','fa','hand','th','sh','foot')]
    PAR=dict(pelvis=None,spine='pelvis',chest='spine',neck='chest',head='neck',jaw='head',**{b+'_'+q:p for q in 'lr' for b,p in(('ear','head'),('ua','chest'),('fa','ua_'+q),('hand','fa_'+q),('th','pelvis'),('sh','th_'+q),('foot','sh_'+q))})
    def __init__(s,name='woj',scale=1.,cub=False,fur=1.,hat=None,collar=True,res=.0135,col=(.235,.098,.030),mz=(.56,.36,.19),grey=0.):
        s.name=name; s.scale=scale; s.cub=cub; hk=1.5 if cub else 1.16
        J=dict(pelvis=(0,0,.80),spine=(0,0,1.0),chest=(0,-.01,1.24),neck=(0,-.02,1.47),head=(0,-.05,1.62),jaw=(0,-.06,1.640)); 
        for q,g in LIMB.items(): J.update({'ear_'+q:(g*.150,-.02,1.86),'ua_'+q:(g*.265,.0,1.40),'fa_'+q:(g*.475,.02,1.125),'hand_'+q:(g*.675,.0,.875),'th_'+q:(g*.175,.0,.74),'sh_'+q:(g*.205,-.035,.415),'foot_'+q:(g*.205,.02,.115)})
        J={k:np.array(v,float) for k,v in J.items()}
        D=s.prims(J)
        if not cub:
            fh=lambda b,p: J['neck']+(np.array(p,float)-J['neck'])*hk if b in('head','jaw') or b.startswith('ear') else np.array(p,float)
            D=[(b,t,[fh(b,x) for x in P],[np.array(r)*(hk if b in('head','jaw') or b.startswith('ear') else 1.) for r in R]) for b,t,P,R in D]; J={b:fh(b,p) for b,p in J.items()}
        if cub:   # short legs and arms, round belly, big head
            def f(b,p):
                p=np.array(p,float)
                if b in('head','jaw','neck') or b.startswith('ear'): return J['neck']+(p-J['neck'])*hk
                if b.split('_')[0] in('ua','fa','hand'): a=J['ua_'+b[-1]]; return a*[.9,1,1]+(p-a)*.68
                if b.split('_')[0] in('th','sh','foot'): a=J['th_'+b[-1]]; return a+(p-a)*.62
                return p*[.92,.95,1]
            sc=lambda b:hk if b in('head','jaw','neck') or b.startswith('ear') else .80 if b.split('_')[0] in('ua','fa','hand','th','sh','foot') else .92
            D=[(b,t,[f(b,x) for x in P],[np.array(r)*sc(b) for r in R]) for b,t,P,R in D]; J2={b:f(b,p) for b,p in J.items()}; J=J2
        s.J=J; s.D=D; z0=min((P[0][2]-np.max(R[0][2] if np.ndim(R[0]) else R[0])) for b,t,P,R in D); 
        s.z0=z0; s.hk0=hk; s.rest_hand={q:np.array([g*.62,-.05,-.78]) for q,g in LIMB.items()}
        key=hashlib.md5(repr((cub,res,fur,[(b,t,np.round(P,4).tolist(),np.round(np.array(R[0]),4).tolist()) for b,t,P,R in D])).encode()).hexdigest()[:10]; ca='/tmp/bear_%s.npz'%key
        if os.path.exists(ca): Z=np.load(ca); V,F,VJ,FJ,TV,TF,TN,TS=[Z[k] for k in('V','F','VJ','FJ','TV','TF','TN','TS')]
        else:
            V,F=s.march([d for d in D if d[0]!='jaw'],res); VJ,FJ=s.march([d for d in D if d[0]=='jaw'],.010); TV,TF,TN,TS=s.tufts(V,F,fur); np.savez(ca+str(os.getpid())+'.npz',V=V,F=F,VJ=VJ,FJ=FJ,TV=TV,TF=TF,TN=TN,TS=TS); os.replace(ca+str(os.getpid())+'.npz',ca)
        s.ix={b:i for i,b in enumerate(s.B)}; s.parts=[]; s.rigid=[]
        c=np.array(col); mz=np.array(mz); gr=np.array([.46,.40,.34]); c=c*(1-grey*.45)+gr*grey*.45; mz=mz*(1-grey*.6)+gr*1.2*grey*.6
        fm=flat('bfur',(1,1,1),.85,colattr=True,spec=.15); tm=flat('btuft',(1,1,1),.8,colattr=True,spec=.2); s.H=J['head']; hs=hk; s.hs=hs
        def paint(P,tip=0.):
            C=np.tile(c,(len(P),1)); mix=lambda C,b,t: C*(1-t[:,None])+np.array(b)*t[:,None]; h=(P-J['neck'])/hs+np.array([0,-.02,1.47]); head=ss(1.50,1.62,h[:,2])*(1 if not cub else 1)
            C=mix(C,c*.62,ss(-.02,-.35,P[:,2]-.62)*.55); C=mix(C,c*.70,ss(.02,.22,P[:,1])*.45*(1-head)); C=mix(C,c*1.55,np.exp(-(((P[:,0])/.20)**2+((P[:,2]-1.02)/.26)**2))*ss(0,-.2,P[:,1])*.75*(1-head))
            C=mix(C,mz*.95,np.exp(-((h[:,0]/.17)**2+((h[:,2]-1.40)/.055)**2))*ss(-.05,-.2,P[:,1])*.75*(1-head))      # pale collar patch
            m=ss(-.215,-.275,h[:,1])*head; C=mix(C,mz,m); C=mix(C,mz*.9,np.exp(-(((np.abs(h[:,0])-.085)/.045)**2+((h[:,2]-1.835)/.028)**2))*ss(-.1,-.2,h[:,1])*.65)
            C=mix(C,c*.40,np.exp(-(((np.abs(h[:,0])-.088)/.055)**2+((h[:,2]-1.765)/.050)**2))*ss(-.12,-.18,h[:,1])*.85)
            ear=ss(1.83,1.87,h[:,2])*ss(.10,.12,np.abs(h[:,0])); C=mix(C,c*.55,ear*.6); C=mix(C,mz*.8,ear*ss(-.045,-.062,h[:,1])*np.exp(-(((np.abs(h[:,0])-.155)/.045)**2+((h[:,2]-1.885)/.045)**2)))
            return C*(1+tip)
        s.addp('body',V,F,fm,paint(V),0); 
        k=len(TN); r=np.random.RandomState(3); ring=np.tile(np.array([0,0,0,1,1,1,2]),k); tc=paint(np.repeat(TS,7,0)); tc*=(np.array([.80,1.03,1.28])[ring]*np.repeat(r.uniform(.86,1.16,k),7))[:,None]; 
        s.addp('tuft',TV,TF,tm,tc,0,anchor=np.repeat(TS,7,0))
        s.addp('jaw',VJ,FJ,fm,np.tile(mz*.8,(len(VJ),1)),0,bone='jaw')
        # ---- face pieces
        Hc=lambda x,y,z: J['neck']+(np.array([x,y,z])-np.array([0,-.02,1.47]))*hs
        blk=flat('bnose',(.012,.010,.011),.18,spec=.9); mou=flat('bmouth',(.085,.012,.016),.6); tg=flat('btongue',(.42,.085,.09),.45); tt=flat('teeth',(.65,.6,.5),.4); clw=flat('bclaw',(.045,.036,.030),.35,spec=.6)
        def ball(nm,p,r_,mat,bone,seg=20,rot=None):
            bpy.ops.mesh.primitive_uv_sphere_add(segments=seg,ring_count=seg*2//3,radius=1); o=bpy.context.object; o.name=name+nm; o.data.transform(Matrix.Diagonal((*[x*hs for x in r_],1))); 
            if rot is not None: o.data.transform(rot)
            o.data.shade_smooth(); o.data.materials.append(mat); s.rigid.append([o,bone,Matrix.Translation(np.asarray(p)-J[bone]),nm]); return o
        ball('nose',Hc(0,-.425,1.700),(.056,.036,.040),blk,'head'); 
        for g in(-1,1): ball('nost',Hc(g*.026,-.452,1.690),(.014,.012,.012),flat('dark',(.015,.01,.01),.8),'head',10)
        ball('mouthin',Hc(0,-.235,1.622),(.060,.140,.034),mou,'head'); ball('tongue',Hc(0,-.225,1.654),(.036,.105,.014),tg,'jaw')
        for g in(-1,1):
            for dy,z,sz in((-.355,1.622,.011),): bpy.ops.mesh.primitive_cone_add(vertices=10,radius1=sz*hs,radius2=0,depth=.036*hs,rotation=(pi,0,0)); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(tt); o.data.transform(Matrix.Rotation(pi,4,'X')); s.rigid.append([o,'head',Matrix.Translation(Hc(g*.040,dy,z-.012)-J['head']),'t'])
            bpy.ops.mesh.primitive_cone_add(vertices=10,radius1=.010*hs,radius2=0,depth=.030*hs); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(tt); s.rigid.append([o,'jaw',Matrix.Translation(Hc(g*.032,-.312,1.664)-J['jaw']),'t'])
        s.eyes=[]; er=.040*(1.10 if cub else 1.)*hs; lm=flat('blid%s'%cub,tuple(c*.50),.8)
        for q,g in LIMB.items():
            e=Hc(g*.090,0,1.772); y=V[np.argsort(np.hypot(V[:,0]-e[0],V[:,2]-e[2])+np.where(V[:,1]<J['head'][1],0,9))[:6],1].mean(); e[1]=y+er*.50
            bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,radius=er); o=bpy.context.object; o.data.shade_smooth(); o.data.materials.append(eye_mat((.20,.075,.018))); s.rigid.append([o,'head',Matrix.Translation(e-J['head']),'eye'])
            bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=16,radius=er*1.13); o=bpy.context.object; me=o.data; import bmesh; bm=bmesh.new(); bm.from_mesh(me); bmesh.ops.delete(bm,geom=[v for v in bm.verts if v.co.z<-.001],context='VERTS'); bm.to_mesh(me); me.shade_smooth(); me.materials.append(lm); so=o.modifiers.new('t','SOLIDIFY'); so.thickness=.004; s.rigid.append([o,'head',Matrix.Translation(e-J['head']),'lid'+q])
            o=ball('brow'+q,e+np.array([g*.004,-.030,.064])*hs,(.040,.017,.012),flat('bbrow',tuple(c*.26),.9),'head',14)
        for q,g in LIMB.items():
            for part,n_ in(('hand',5),('foot',5)):
                for i in range(n_):
                    a=(i-2)/2.; b=part+'_'+q
                    if part=='hand': d=n(s.rest_hand[q]); sd=np.array([0,-1.,0]); up=n(np.cross(d,sd)); p=J[b]+(d*.165+sd*a*.066+ (0)*up)*(.68 if cub else 1); dd=d
                    else: p=J[b]+np.array([a*.085,-.272+abs(a)*.03,-.060])*(.62 if cub else 1); dd=np.array([a*.2,-1,-.35])
                    v,f=tube(p,p+n(dd)*.060*(.6 if cub else 1),.0125*(.6 if cub else 1),.002,8); o=mesh_obj(name+'claw',v-J[b],f,clw,1); s.rigid.append([o,b,Matrix.Identity(4),'c'])
        if hat: s.hat(hat,V,Hc,hs)
        if collar and not cub: s.collar(V)
        for r_ in s.rigid: rest(r_[0].data) if r_[0].data.vertices else 0
        s.pose()
    def prims(s,J):
        D=[('pelvis','e',[(0,.02,.83)],[(.315,.275,.27)]),('spine','e',[(0,-.055,1.02)],[(.345,.325,.29)]),('chest','e',[(0,-.01,1.28)],[(.315,.27,.25)]),('chest','e',[(0,.075,1.43)],[(.235,.19,.15)]),('neck','c',[(0,.0,1.43),(0,-.045,1.63)],[.190,.165]),
         ('head','e',[(0,-.05,1.735)],[(.205,.190,.175)]),('head','e',[(.095,-.095,1.680)],[(.125,.115,.110)]),('head','e',[(-.095,-.095,1.680)],[(.125,.115,.110)]),('head','c',[(0,-.18,1.690),(0,-.365,1.668)],[.098,.066]),('head','e',[(0,-.18,1.745)],[(.070,.10,.055)]),
         ('jaw','e',[(0,-.205,1.628)],[(.066,.140,.036)]),('pelvis','e',[(0,.30,.86)],[(.06,.06,.06)])]
        for q,g in LIMB.items():
            a=lambda b:J[b+'_'+q]; m=lambda p:(g*p[0],p[1],p[2])
            D+=[('ear_'+q,'e',[m((.158,-.015,1.893))],[(.070,.036,.070)]),('ua_'+q,'c',[a('ua'),a('fa')],[.140,.112]),('fa_'+q,'c',[a('fa'),a('hand')],[.112,.098]),('hand_'+q,'c',[a('hand'),a('hand')+n([g*.62,-.05,-.78])*.095],[.100,.092]),
                ('th_'+q,'c',[a('th'),a('sh')],[.195,.140]),('sh_'+q,'c',[a('sh'),a('foot')],[.138,.112]),('foot_'+q,'e',[a('foot')+[0,-.095,-.035]],[(.108,.185,.080)])]
        return D
    def sd(s,p,D,k=.075):
        o=None
        for b,t,P,R in D:
            d=ell(p,np.array(P[0]),np.array(R[0])) if t=='e' else cone(p,P[0],P[1],float(R[0]),float(R[1])); o=d if o is None else smin(o,d,k if not b.startswith('ear') else .03)
        return o
    def march(s,D,h):
        from skimage.measure import marching_cubes
        A=np.array([np.array(x) for b,t,P,R in D for x in P]); m=.33; lo=A.min(0)-m; hi=A.max(0)+m; g=[np.arange(lo[i],hi[i],h) for i in range(3)]; X=np.stack(np.meshgrid(*g,indexing='ij'),-1); sh=X.shape[:3]; v=np.concatenate([s.sd(q,D) for q in np.array_split(X.reshape(-1,3),40)]).reshape(sh)
        V,F,_,_=marching_cubes(v,0,spacing=(h,)*3); return V+lo,F[:,::-1]
    def tufts(s,V,F,fur):
        r=np.random.RandomState(5); a,b,c=V[F[:,0]],V[F[:,1]],V[F[:,2]]; cr=np.cross(b-a,c-a); ar=np.linalg.norm(cr,axis=1); N=cr/(ar[:,None]+1e-12); ctr=(a+b+c)/3; J=s.J; hs=s.hk0; h=(ctr-J['neck'])/hs+np.array([0,-.02,1.47])
        head=ss(1.50,1.60,h[:,2]); muz=head*ss(-.20,-.26,h[:,1]); eye=np.exp(-(((np.abs(h[:,0])-.088)/.06)**2+((h[:,2]-1.768)/.055)**2))*(h[:,1]<-.12); ear=ss(1.85,1.88,h[:,2])*(np.abs(h[:,0])>.1)
        bot=np.zeros(len(ctr)); 
        for q in 'lr': f=J['foot_'+q]; bot=np.maximum(bot,(ctr[:,2]<f[2]-.07)*1.)
        dens=ar*(1+1.9*head)*(muz<.5)*(eye<.55)*(bot<.5); n_=int(21000*fur*(.7 if s.cub else 1)); i=r.choice(len(F),n_,p=dens/dens.sum()); w=r.dirichlet((1,1,1),n_); P=a[i]*w[:,:1]+b[i]*w[:,1:2]+c[i]*w[:,2:]; Nn=N[i]; hd=head[i]
        if (Nn*(P-np.array([0,0,1.])*[0,0,1])).sum()<0: Nn=-Nn
        # combing direction: down on the body, back from the nose on the head, along the limb on arms
        co=np.tile(np.array([0,.25,-1.]),(n_,1)); co[:]+=hd[:,None]*(n0(P-(J['head']+np.array([0,-.40,.05])*hs))*1.6-np.array([0,.25,-1.])); 
        for q,g in LIMB.items():
            A,B=J['ua_'+q],J['hand_'+q]; d=n(B-A); m=((P-A)@d>.08)&(np.abs(P[:,0])>.30)&(P[:,2]>.6); co[m]=d
        T=co-Nn*(co*Nn).sum(1,keepdims=True)+r.normal(0,.16,(n_,3)); T/=np.linalg.norm(T,axis=1,keepdims=True)+1e-9; S=np.cross(T,Nn); L=(.058-.022*hd)*(1-.45*ear[i])*r.uniform(.75,1.25,n_)*(.8 if s.cub else 1); W=L*(.21+.05*hd); L=L[:,None]; W=W[:,None]
        o=P-Nn*.006; ring=lambda c_,k: [c_+(S*cos(q)+Nn*sin(q)*.55)*W*k for q in(pi/2,pi/2+2*pi/3,pi/2+4*pi/3)]; V2=np.stack(ring(o,1.)+ring(o+T*L*.52+Nn*L*.13,.80)+[o+T*L*1.08+Nn*L*.12],1).reshape(-1,3)
        q=np.array([[0,1,4],[0,4,3],[1,2,5],[1,5,4],[2,0,3],[2,3,5],[3,4,6],[4,5,6],[5,3,6]]); F2=(q[None]+np.arange(n_)[:,None,None]*7).reshape(-1,3); return V2,F2,Nn,P
    def weights(s,P):
        W=np.zeros((len(P),len(s.B)))+9.
        for b,t,Q,R in s.D:
            if b=='jaw': continue
            d=ell(P,np.array(Q[0]),np.array(R[0])) if t=='e' else cone(P,Q[0],Q[1],float(R[0]),float(R[1])); i=s.ix[b]; W[:,i]=np.minimum(W[:,i],d)
        W=np.exp(-(W-W.min(1,keepdims=True))/.028); W[W<.02]=0; return W/W.sum(1,keepdims=True)
    def addp(s,nm,V,F,mat,cols,sub,bone=None,anchor=None):
        o=mesh_obj(s.name+nm,V,F.tolist(),mat,sub if nm!='tuft' else 0,cols); 
        if bone: W=np.zeros((len(V),len(s.B))); W[:,s.ix[bone]]=1
        else: W=s.weights(V if anchor is None else anchor)
        s.parts.append((o,V.copy(),W))
    def collar(s,V):
        J=s.J; c=np.array([0,-.055,1.500]); m=40; a=np.linspace(0,2*pi,m,endpoint=False); tl=ax([1,0,0],.35); R=[]
        for dz,rr in((-.028,.214),(-.026,.226),(.026,.226),(.028,.214)): R.append(np.stack([rr*1.02*np.cos(a),rr*.99*np.sin(a),np.full(m,dz)],1)@tl.T+c)
        Vv=np.concatenate(R); F=np.array([[r*m+i,r*m+(i+1)%m,(r+1)*m+(i+1)%m,(r+1)*m+i] for r in range(3) for i in range(m)]); o=mesh_obj(s.name+'coll',Vv-J['neck'],F.tolist(),flat('bstrap',(.15,.035,.018),.45,spec=.5),1); s.rigid.append([o,'neck',Matrix.Identity(4),'']); 
        g=flat('brass',(.75,.5,.18),.3,.9); p=c+tl@np.array([0,-.245,-.050]); o=build(s.name+'tag',[(*tube((0,.006,0),(0,-.006,0),.034,m=24),0),(*tube((0,0,.030),(0,0,.052),.008),0)],[g],.002); s.rigid.append([o,'neck',Matrix.Translation(p-J['neck']),''])
    def hat(s,kind,V,Hc,hs):
        J=s.J; m=40
        def lathe(prof,mat,c,R,wave=None,nm='hat'):
            VV=[]
            for r,z in prof:
                for i in range(m):
                    t=2*pi*i/m; x,y,zz=r*cos(t),r*sin(t),z
                    if wave: x,y,zz=wave(t,x,y,zz)
                    VV.append((x,y,zz))
            F=[[a*m+i,a*m+(i+1)%m,(a+1)*m+(i+1)%m,(a+1)*m+i] for a in range(len(prof)-1) for i in range(m)]; VV.append((0,0,prof[-1][1])); F+=[[(len(prof)-1)*m+i,(len(prof)-1)*m+(i+1)%m,len(VV)-1] for i in range(m)]
            o=mesh_obj(s.name+nm,(np.array(VV)*hs)@R.T+c-J['head'],F,mat,1); s.rigid.append([o,'head',Matrix.Identity(4),'hat'])
        if kind=='brodie': lathe([(.120,.0),(.122,-.012),(.196,-.006),(.200,.004),(.152,.026),(.142,.056),(.118,.092),(.080,.114),(.030,.122)],flat('canadahelmet',(.085,.095,.032),.34,spec=.6),Hc(0,-.075,1.898),ax([1,0,0],.10)@ax([0,1,0],.06)); s.strap(Hc,hs)
        if kind=='cap':
            mt=flat('bcap',(.165,.120,.045),.9); R=ax([1,0,0],.10)@ax([0,1,0],.16); c=Hc(.012,-.075,1.892); lathe([(.120,-.010),(.126,.0),(.128,.035),(.150,.052),(.150,.070),(.118,.086),(.05,.092)],mt,c,R,lambda t,x,y,z:((x,y,z) if z<.045 else (x*(1+.10*abs(cos(2*t))),y*(1+.10*abs(cos(2*t))),z)))
            v,f=box((0,0,0),(.15,.085,.008)); v[:,2]-=np.abs(v[:,0])*.18; o=mesh_obj(s.name+'peak',(v*hs+np.array([0,-.150,-.004])*hs)@(R@ax([1,0,0],.30)).T+c-J['head'],f,flat('bpeak',(.03,.02,.015),.3),2); s.rigid.append([o,'head',Matrix.Identity(4),'hat'])
            eg=flat('silver',(.75,.75,.78),.25,.9); o=build(s.name+'eag',[(*box((0,0,0),(.016,.008,.036)),0),(*box((-.017,0,.004),(.026,.006,.016),ax([0,1,0],.5)),0),(*box((.017,0,.004),(.026,.006,.016),ax([0,1,0],-.5)),0),(*box((0,0,.024),(.010,.008,.012)),0)],[eg],.002); s.rigid.append([o,'head',Matrix.Translation(c+R@np.array([0,-.136,.032])*hs-J['head'])@Matrix.Scale(1.25,4),'hat'])
    def strap(s,Hc,hs):
        P=[Hc(x*1.0,y,z) for x,y,z in[(.172*cos(a),-.06-.02*sin(a),1.90-.0-.33*max(0,sin(a))**.8) for a in np.linspace(0,pi,16)]]
        for a,b in zip(P,P[1:]): pass
    # ------------------------------------------------------------ posing
    def limb(s,P,R,a,b,c,p,pole,flex):
        A=P[a]; J=s.J; l1=np.linalg.norm(J[b]-J[a]); l2=np.linalg.norm(J[c]-J[b]); v=p-A; L=np.linalg.norm(v); Lm=(l1+l2)*.995
        if L>Lm: v=v*Lm/L; L=Lm
        L=max(L,abs(l1-l2)+.05); d=n(v); pole=np.asarray(pole,float); pv=n(pole-d*np.dot(pole,d)); x=(l1*l1-l2*l2+L*L)/(2*L); h=np.sqrt(max(l1*l1-x*x,1e-8)); K=A+d*x+pv*h; E=A+d*L; d1,d2=n(K-A),n(E-K); nn=n(np.cross(d1,d2)); r1,r2=n(J[b]-J[a]),n(J[c]-J[b]); f=np.asarray(flex)
        R[a]=frame(d1,nn)@frame(r1,np.cross(r1,f)).T; R[b]=frame(d2,nn)@frame(r2,np.cross(r2,f)).T; P[b]=K; P[c]=E
    def pose(s,root=(0,0,0),yaw=0,hips=(0,0,0),pelvis=(0,0,0),chest=(0,0,0),head=(0,0,0),lh=None,rh=None,lf=None,rf=None,jaw=0,brow=0,sad=0,blink=0,lid=.04,gaze=(0,0),ears=0,smile=0,world=None):
        """metres at scale 1, facing -Y; wrists and ankles are targets in character space"""
        J=s.J; Y=euler(yaw); Pv,Ch,Hd=euler(*pelvis),euler(*chest),euler(*head); R={b:np.eye(3) for b in s.B}; R['pelvis']=Pv; R['spine']=slerp(Pv,Ch,.5); R['chest']=Ch; R['neck']=slerp(Ch,Hd,.5); R['head']=Hd; R['jaw']=Hd@ax([1,0,0],-radians(-(2+jaw*21))); 
        for q,g in LIMB.items(): R['ear_'+q]=Hd@ax([1,0,0],radians(ears*-25))@ax([0,1,0],radians(-g*ears*14*-1))
        P={'pelvis':J['pelvis']+np.array(hips)}
        def F(b): p=s.PAR[b]; P[b]=P[p]+R[p]@(J[b]-J[p])
        for b in('spine','chest','neck','head','jaw','ear_l','ear_r','th_l','th_r'): F(b)
        for q,g,H in(('l',1,lh),('r',-1,rh)):
            H=dict(H) if H else dict(p=(g*.50,-.12,.84),pole=(g*.6,.8,0),d=(g*.1,-.25,-1),n=(-g,-.2,0)); F('ua_'+q); s.limb(P,R,'ua_'+q,'fa_'+q,'hand_'+q,np.array(H['p'],float),H.get('pole',(g*.6,.7,-.4)),FWD)
            if 'd' in H: d0=n(s.rest_hand[q]); R['hand_'+q]=frame(n(H['d']),H['n'])@frame(d0,n(np.cross(d0,[0,-1.,0]))*(-g if 0 else 1)*(1 if g<0 else -1)).T
            else: R['hand_'+q]=R['fa_'+q]
        for q,g,H in(('l',1,lf),('r',-1,rf)):
            H=H or dict(p=(g*.21,J['foot_l'][1],J['foot_l'][2])); s.limb(P,R,'th_'+q,'sh_'+q,'foot_'+q,np.array(H['p'],float),H.get('pole',(g*.25,-1,0)),-FWD); dd=np.array(H.get('d',(g*.22,-1,0)),float); up2=np.array(H.get('up',(0,0,1.))); R['foot_'+q]=frame(dd,up2)@frame([0,-1.,0],UP).T
        k=s.scale; rt=np.array(root,float); s.P={b:Y@(p*k)+rt for b,p in P.items()}; s.R={b:Y@r for b,r in R.items()}
        A=np.array([s.R[b] for b in s.B]); T=np.array([s.P[b] for b in s.B])-np.einsum('bij,bj->bi',A,np.array([J[b] for b in s.B]))*k
        for o,V,W in s.parts:
            out=np.zeros_like(V)
            for b in np.where(W.max(0)>1e-4)[0]: m=W[:,b]>0; out[m]+=W[m,b:b+1]*((V[m]*k)@A[b].T+T[b])
            o.data.vertices.foreach_set('co',out.ravel().astype('f')); o.data.update()
        for o,b,M,kd in s.rigid:
            m=Matrix.Translation(s.P[b])@Matrix(s.R[b].tolist()).to_4x4()@Matrix.Scale(k,4)@M
            if kd=='eye': m=m@Matrix.Rotation(radians(gaze[0]),4,'Z')@Matrix.Rotation(radians(gaze[1]),4,'X')
            elif kd[:3]=='lid': g=LIMB[kd[3]]; m=m@Matrix.Rotation(g*radians(-(26*brow-20*sad)),4,'Y')@Matrix.Rotation(radians(lerp1(-34,42,max(lid+brow*.10+sad*.10,blink))),4,'X')
            elif kd[:4]=='brow': g=LIMB[kd[4]]; m=m@Matrix.Translation((-g*.006*brow,-.004*brow,(-.016*brow+.010*sad)*s.hs))@Matrix.Rotation(g*radians(-(30*brow-26*sad)-4),4,'Y')
            elif kd=='t': o.hide_render=bool(jaw<.12)
            o.matrix_world=m
        if world is not None:
            M=Matrix(world)
            for p in s.parts: p[0].matrix_world=M
            for r in s.rigid: r[0].matrix_world=M@r[0].matrix_world
        else:
            for p in s.parts: p[0].matrix_world=Matrix.Identity(4)
        return s
    def objs(s): return [p[0] for p in s.parts]+[r[0] for r in s.rigid]
def lerp1(a,b,t): return a+(b-a)*t
def n0(v): return v/(np.linalg.norm(v,axis=1,keepdims=True)+1e-9)
