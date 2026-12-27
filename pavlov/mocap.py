import subprocess, numpy as np
from human import *
R0='/tmp/claude-0/s/609410298896/scratchpad/mh/cmu-mocap'
class Clip:
    """CMU mocap BVH -> joint positions, played onto a Human through its IK"""
    def __init__(s,nm,a=0,b=None,step=5):
        d='data/%03d/%s.bvh'%(int(nm.split('_')[0]),nm); t=subprocess.check_output(['git','-C',R0,'show','HEAD:'+d],text=True).split('\n')
        J=[];st=[];ch=0
        for i,l in enumerate(t):
            w=l.split()
            if not w: continue
            if w[0] in('ROOT','JOINT'): J.append(dict(n=w[1],p=st[-1] if st else -1,o=None,c=None)); cur=len(J)-1
            elif w[0]=='End': J.append(dict(n=J[cur]['n']+'_e',p=cur,o=None,c=[])); cur=len(J)-1
            elif w[0]=='{': st.append(cur)
            elif w[0]=='}': st.pop(); cur=st[-1] if st else 0
            elif w[0]=='OFFSET': J[st[-1]]['o']=np.array([float(x) for x in w[1:]])
            elif w[0]=='CHANNELS': J[st[-1]]['c']=[(ch+k,c) for k,c in enumerate(w[2:])]; ch+=int(w[1])
            elif w[0]=='MOTION': break
        fr=np.array([[float(x) for x in l.split()] for l in t[i+3:] if l.strip()])[a:b:step]; s.X={}; s.nf=len(fr)
        def rm(A,d): z=np.zeros_like(d);o=z+1;c,q=np.cos(d),np.sin(d); return np.moveaxis(np.array({'X':[[o,z,z],[z,c,-q],[z,q,c]],'Y':[[c,z,q],[z,o,z],[-q,z,c]],'Z':[[c,-q,z],[q,c,z],[z,z,o]]}[A]),2,0)
        G=[];P=[]
        for j in J:
            R=np.tile(np.eye(3),(len(fr),1,1)); o=np.tile(j['o'],(len(fr),1))
            for k,c in j['c'] or []:
                if 'pos' in c: 
                    if j['p']<0: o['XYZ'.index(c[0])] if 0 else None; o[:,'XYZ'.index(c[0])]=fr[:,k]
                else: R=R@rm(c[0],np.radians(fr[:,k]))
            if j['p']<0: G.append(R);P.append(o)
            else: P.append(P[j['p']]+np.einsum('fij,fj->fi',G[j['p']],o)); G.append(G[j['p']]@R)
            s.X[j['n']]=np.stack([P[-1][:,0],-P[-1][:,2],P[-1][:,1]],1)
        X=s.X; leg=np.linalg.norm(X['LeftUpLeg']-X['LeftLeg'],axis=1).mean()+np.linalg.norm(X['LeftLeg']-X['LeftFoot'],axis=1).mean(); s.leg=leg
        z=min(X['LeftFoot'][:,2].min(),X['RightFoot'][:,2].min()); v=X['Hips'][-1]-X['Hips'][0]; s.yaw=np.arctan2(v[0],-v[1]) if np.hypot(v[0],v[1])>leg else 0; Q=ax(UP,-s.yaw); h=X['Hips'][0]*[1,1,0]+[0,0,z]
        for k in X: X[k]=(X[k]-h)@Q.T
    def loop(s):
        """cut one clean stride cycle out of the clip; s.per seconds, s.sp metres per second for leg length 1"""
        K=['LeftLeg','LeftFoot','RightLeg','RightFoot','LeftArm','RightArm','Hips']; hp=s.X['Hips']*[1,1,0]; Q=np.concatenate([s.X[k]-hp for k in K],1); best=min((np.abs(Q[a:a+3]-Q[a+p:a+p+3]).mean(),a,p) for a in range(2,s.nf-26) for p in range(20,min(40,s.nf-a-9)))
        _,a,p=best; d=(hp[a+p]-hp[a]); X={}
        for k,v in s.X.items():
            c=v[a:a+p+1].copy(); 
            for j in range(6): w=ss(0,1,(j+1)/6.); c[p-5+j]=c[p-5+j]*(1-w)+(v[a-5+j if a>=5 else a]+d if a>=5 else c[p-5+j])*w
            X[k]=c
        X={k:v for k,v in X.items()}; s.X=X; s.nf=p+1; s.per=p/24; s.sp=np.linalg.norm(d)/s.leg/s.per; return s
    def play(s,H,t,root=(0,0,0),yaw=0,travel=True,fps=24,arms=True,lean=0,crouch=0,**kw):
        """t in seconds; returns pose kwargs (so arms can be overridden)"""
        f=np.clip(t*fps,0,s.nf-1.001); i=int(f); a=f-i; g=lambda k:(s.X[k][i]*(1-a)+s.X[k][i+1]*a); k=(H.L['th']+H.L['ca'])/s.leg*.985
        hp=g('Hips'); o=hp*[1,1,0] if not travel else np.zeros(3); T=lambda q:(g(q)-o)*k
        def fr(x,up): x=n(x); up=n(up-x*np.dot(up,x)); return np.stack([x,np.cross(up,x),up],1)
        Pv=fr(T('LeftUpLeg')-T('RightUpLeg'),T('Spine1')-T('Hips')); Ch=fr(T('LeftArm')-T('RightArm'),T('Neck1')-T('Spine')); Ch=euler(0,lean,0)@Ch
        z0=H.J['foot_l'][2]; hj=(T('LeftUpLeg')+T('RightUpLeg'))/2; mid=(H.J['thigh_l']+H.J['thigh_r'])/2-H.J['pelvis']; pel=hj-Pv@mid; pel[2]+=z0-crouch
        def foot(sd): p=T(sd+'Foot')+[0,0,z0-.0]; d=T(sd+'ToeBase')-T(sd+'Foot'); d=d+[0,0,.055*1.0]; q=dict(p=p,pole=T(sd+'Leg')-(T(sd+'UpLeg')+T(sd+'Foot'))/2+[0,-.05,0],d=d,raw=True); return q
        def hand(sd): 
            d=T(sd+'Hand')-T(sd+'ForeArm'); return dict(p=T(sd+'Hand')+[0,0,z0-crouch],pole=T(sd+'ForeArm')-(T(sd+'Arm')+T(sd+'Hand'))/2+[0,.03,0],d=n(d)+[0,0,-.1],n=(-1 if sd=='Left' else 1,0,-.2),raw=True)
        r=dict(root=root,yaw=yaw,hips=(pel-H.J['pelvis'])/H.scale,lf=foot('Left'),rf=foot('Right'),mats=(Pv,Ch)); 
        if arms: r.update(lh=hand('Left'),rh=hand('Right'),lc=.6,rc=.6)
        r.update(kw); return r
