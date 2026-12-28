"""EXR + fx.json -> graded PNG: painted sky, fog, depth-tested smoke/fire/snow sprites, bloom, vignette, grain."""
import sys,os,json,glob,numpy as np,cv2,OpenEXR
from multiprocessing import Pool
W,H=720,1280
def fbm(n,seed,o=5):
    r=np.random.RandomState(seed); a=np.zeros((n,n),'f')
    for k in range(o): s=2**(k+2); g=r.rand(s,s).astype('f'); g=np.pad(g,((0,1),(0,1)),'wrap'); a+=cv2.resize(g,(n+n//s,n+n//s),interpolation=cv2.INTER_CUBIC)[:n,:n]*.55**k
    a-=a.min(); return a/a.max()
yy,xx=np.mgrid[-1:1:256j,-1:1:256j].astype('f'); RR=np.hypot(xx,yy)
SM=[np.clip((1.05-RR)*1.5+(fbm(256,i)-.55)*1.5,0,1)**1.3*np.clip((1-RR)*3,0,1) for i in range(8)]; SHD=[np.clip(.62+.55*(fbm(256,i+50)-.5)-.33*yy,0,1.3) for i in range(8)]
FI=[np.clip((1-RR)*1.3+(fbm(256,i+20)-.55)*1.5,0,1)**1.5*np.clip((1-RR)*4,0,1) for i in range(8)]; GL=np.clip(np.exp(-RR**2*5)-np.exp(-5),0,1)
CL=fbm(512,77,6)
def paste(img,z,cx,cy,rad,tex,shade,col,a,d,add,rot,soft):
    if rad<.7 or a<=.003 or rad>4000: return
    x0,x1,y0,y1=int(max(0,cx-rad)),int(min(W,cx+rad+1)),int(max(0,cy-rad)),int(min(H,cy+rad+1))
    if x1<=x0 or y1<=y0: return
    M=cv2.getRotationMatrix2D((0,0),0,1); c,s=np.cos(rot),np.sin(rot); k=127.5/rad
    M=np.array([[c*k,-s*k,127.5-(c*(cx-x0)-s*(cy-y0))*k],[s*k,c*k,127.5-(s*(cx-x0)+c*(cy-y0))*k]],'f')
    f=lambda t: cv2.warpAffine(t,M,(x1-x0,y1-y0),flags=cv2.INTER_LINEAR|cv2.WARP_INVERSE_MAP)
    t=f(tex)*a; t=t*np.clip((z[y0:y1,x0:x1]-d)/soft+.5,0,1); t=t[...,None]; R=img[y0:y1,x0:x1]; col=np.array(col,'f')
    if add: R+=t*col
    else: R*=1-t; R+=t*col*(f(shade)[...,None] if shade is not None else 1.)
def tone(x):
    x=np.maximum(x,0); a,b,c,d,e=2.51,.03,2.43,.59,.14; return np.clip(x*(a*x+b)/(x*(c*x+d)+e),0,1)
def one(p):
    out=p.replace('.exr','.png').replace('/exr/','/png/')
    if os.path.exists(out) and os.path.getmtime(out)>os.path.getmtime(p): return
    f=OpenEXR.File(p); C=None;z=None
    for q in f.parts:
        for n,c in q.channels.items():
            if 'Combined' in n or n in('RGBA',): C=np.array(c.pixels,'f')
            if n.endswith('Depth.Z') or n.endswith('Depth.V') or 'Depth' in n: z=np.array(c.pixels,'f')
    if C is None or C.ndim<3: raise Exception([list(q.channels) for q in f.parts])
    if C.shape[0]!=H: C=cv2.resize(C,(W,H)); z=cv2.resize(z.reshape(C.shape[0]//2 if 0 else z.shape[0],-1),(W,H),interpolation=cv2.INTER_NEAREST)
    z=z.reshape(H,W); X=json.load(open(p.replace('.exr','.json'))); cam=np.array(X['cam']); fl=X['f']; ip=np.linalg.inv(cam); st=X['style']; t=X['t']
    # sky
    u=(np.arange(W)-W/2+.5)/fl; v=-(np.arange(H)-H/2+.5)/fl; U,VV=np.meshgrid(u,v); D=np.stack([U,VV,-np.ones_like(U)],-1)@cam[:3,:3].T; D/=np.linalg.norm(D,axis=-1,keepdims=True); el=D[...,2]
    a=np.clip(el/st.get('skyh',.55),-.0,1)**.75; sky=np.array(st['hor'])*(1-a[...,None])+np.array(st['zen'])*a[...,None]
    az=np.arctan2(D[...,0],-D[...,1]); cu=((az*.32+t*.002)*512%512).astype('f'); cv=((el*1.1)%1*511).astype('f'); cl=cv2.remap(np.pad(CL,((0,1),(0,1)),'wrap'),cu,cv,cv2.INTER_LINEAR); cl=np.clip((cl-.42)*2.6,0,1)*st.get('cloud',.5); sky=sky*(1-cl[...,None])+np.array(st['ccol'])*cl[...,None]
    if 'sun' in st: s=np.array(st['sun'],float); s/=np.linalg.norm(s); g=np.clip(D@s,0,1); sky+=np.array(st['scol'])*(g**st.get('sp',14)*.55+g**220*1.6)[...,None]+(np.array(st['scol'])*st.get('dk',4)*(g>st.get('dc',.9988))[...,None] if st.get('disc') else 0)
    A=np.clip(C[...,3:4],0,1); fg=1-np.exp(-np.maximum(z-st.get('fnear',3),0)*st['fog']); fg=np.where(z>1e4,0,fg)[...,None]; fc=np.array(st.get('fcol',st['hor']))
    im=(C[...,:3]*(1-fg)+fc*fg*A)+sky*(1-A); im=im.astype('f'); zz=np.where(A[...,0]<.5,1e5,z)
    for S in sorted(X['fx'],key=lambda s:-s.get('_d',0) if 0 else 0) if 0 else X['fx']: 
        q=ip@np.array([*S['p'],1.]); S['_d']=-q[2]; S['_q']=q
    for S in sorted([s for s in X['fx'] if s['_d']>.15],key=lambda s:-s['_d']):
        q=S['_q'];d=S['_d']; cx=W/2+q[0]/d*fl; cy=H/2-q[1]/d*fl; r=S['s']/d*fl; k=S['k']; sd=S.get('i',0)%8; ff=1-np.exp(-max(d-3,0)*st['fog']); 
        if k=='smoke': paste(im,zz,cx,cy,r,SM[sd],SHD[sd],np.array(S['c'])*(1-ff)+fc*ff,S['a'],d,False,S.get('r',0),S['s']*.8)
        elif k=='fire': paste(im,zz,cx,cy,r,FI[sd],None,S['c'],S['a'],d,True,S.get('r',0),S['s']*.6)
        elif k=='glow': paste(im,zz,cx,cy,r,GL,None,S['c'],S['a'],d,True,0,S['s']*.5+.05)
        elif k=='fan':    # blurred propeller: stacked see-through fans, hidden behind anything nearer
            if d<.4: continue
            al=np.zeros((H,W),'f')
            for a_,P in S['L']:
                Q=np.array([ip@np.array([*w,1.]) for w in P]); dq=np.maximum(-Q[:,2],.2); m_=np.zeros((H,W),'f'); cv2.fillPoly(m_,[np.int32(np.stack([W/2+Q[:,0]/dq*fl,H/2-Q[:,1]/dq*fl],1)*8)],1.,cv2.LINE_AA,3); al+=m_*a_
            al=cv2.GaussianBlur(al,(0,0),max(.8,r*.022))*np.clip((zz-d+.12)*8,0,1); im=im*(1-al[...,None])+al[...,None]*((fc*.55+np.array([.07,.035,.015]))*(1-ff)+fc*ff).astype('f'); im=im.astype('f')
        elif k=='beam':   # searchlight: a soft cone from p (radius s) to p2 (radius s2), fading out
            q2=ip@np.array([*S['p2'],1.]); a0=q[:3].copy(); b0=q2[:3].copy()
            if -b0[2]<.3: w_=(-a0[2]-.3)/(b0[2]-a0[2]); b0=a0+(b0-a0)*w_
            d2=-b0[2]; A0=np.array([W/2+a0[0]/d*fl,H/2-a0[1]/d*fl]); B0=np.array([W/2+b0[0]/d2*fl,H/2-b0[1]/d2*fl]); ax_=B0-A0; ln=np.hypot(*ax_)+1e-6; ax_/=ln; nn=np.array([-ax_[1],ax_[0]]); r2=S['s2']/d2*fl; gx,gy=np.meshgrid(np.arange(W,dtype='f'),np.arange(H,dtype='f')); al=((gx-A0[0])*ax_[0]+(gy-A0[1])*ax_[1])/ln; pe=np.abs((gx-A0[0])*nn[0]+(gy-A0[1])*nn[1]); al_=np.clip(al,0,1); wd=r+(r2-r)*al_+1; m_=np.clip(1-(pe/wd)**2,0,1)**1.2*(al>0)*(al<1.0)*(1-al_)**S.get('fo',.7); dz=1/((1-al_)/d+al_/d2); m_*=np.clip((zz-dz)/3+.5,0,1); im+=(m_*S['a'])[...,None]*np.array(S['c'],'f')
        elif k=='line':
            q2=ip@np.array([*S['p2'],1.]); d2=-q2[2]
            if d2<.15: continue
            L=np.zeros((H,W),'f'); cv2.line(L,(int(cx*8),int(cy*8)),(int((W/2+q2[0]/d2*fl)*8),int((H/2-q2[1]/d2*fl)*8)),1.,max(1,int(r*2)),cv2.LINE_AA,3); L*=np.clip((zz-min(d,d2))*4,0,1); im+=(cv2.GaussianBlur(L,(0,0),.8)+cv2.GaussianBlur(L,(0,0),5)*1.2)[...,None]*np.array(S['c'],'f')*S['a']
    # floating particles around the camera
    for kd in st.get('air',[]):
        r=np.random.RandomState(11+len(kd['k'])); N=kd['n']; B=kd.get('box',7.); p0=r.rand(N,3)*2*B; vel=np.array(kd['v']); p=p0+vel*t+np.sin(t*r.uniform(.6,2,(N,3))+r.rand(N,3)*6)*.18; p=(p-cam[:3,3]+B)%(2*B)-B
        q=p@cam[:3,:3]; d=-q[:,2]; ok=(d>.6); q,d=q[ok],d[ok]; px=W/2+q[:,0]/d*fl; py=H/2-q[:,1]/d*fl; sz=kd['s']*(.5+r.rand(N)[ok])/d*fl; br=(.4+.6*r.rand(N)[ok])*(1 if kd['k']!='ember' else .5+.5*np.sin(t*9+np.arange(len(d))))
        for x,y,s_,b,dd in zip(px,py,sz,br,d): paste(im,zz,x,y,min(max(s_*2.2,1.6),26),GL,None,kd['c'],b*kd['a']*min(1,14/max(s_*2.2,1)),dd,kd['k']!='ash',0,.1)
    # flying rubble: tumbling low-poly shards, blurred by distance from focus
    if 'deb' in st:
        kd=st['deb']; r=np.random.RandomState(5); N=kd['n']*4; B=kd['box']; p=r.rand(N,3)*2*B+np.array(kd['v'])*r.uniform(.5,1.5,(N,1))*t; p=(p-cam[:3,3]+B)%(2*B)-B; q=p@cam[:3,:3]; sh=[(r.uniform(.6,1.,7)*(np.array([1,.7]*4)[:7]),r.uniform(0,6.3),r.uniform(-4,4),r.uniform(.4,1.7)) for _ in range(N)]
        for i in np.argsort(q[:,2]):
            d=-q[i,2]; 
            if d<1.3: continue
            x,y=W/2+q[i,0]/d*fl,H/2-q[i,1]/d*fl; rr=kd['s']*sh[i][3]/d*fl
            if y>H*.56 or not(-60<x<W+60 and y>-60) or rr<2 or rr>95 or abs(x-W/2)<W*.17 and y>H*.13: continue
            a=np.linspace(0,2*np.pi,7,endpoint=False); rt=sh[i][1]+sh[i][2]*t; P=np.stack([np.cos(a)*sh[i][0],np.sin(a)*sh[i][0]*.72],1)*rr; c_,s_=np.cos(rt),np.sin(rt); P=P@np.array([[c_,s_],[-s_,c_]]); pd=int(rr*1.5+8); x0,y0=int(x)-pd,int(y)-pd; X0,Y0,X1,Y1=max(0,x0),max(0,y0),min(W,x0+2*pd),min(H,y0+2*pd)
            if X1<=X0 or Y1<=Y0: continue
            M=np.zeros((2*pd,2*pd),'f'); K=np.zeros_like(M); cv2.fillPoly(M,[np.int32((P+pd)*8)],1.,cv2.LINE_AA,3); cv2.fillPoly(K,[np.int32((np.vstack([P[:4],P[:1]*.1])+pd)*8)],1.,cv2.LINE_AA,3); sg=.7+rr*.035+abs(1/d-.2)*7; M=cv2.GaussianBlur(M,(0,0),sg); K=cv2.GaussianBlur(K,(0,0),sg)
            sl=(slice(Y0-y0,Y1-y0),slice(X0-x0,X1-x0)); m=M[sl]*(zz[Y0:Y1,X0:X1]>d); ff=1-np.exp(-d*.05); col=(np.array([.10,.045,.028])+K[sl][...,None]*np.array(st['hor'])*.10)*(1-ff)+fc*ff; R=im[Y0:Y1,X0:X1]; R*=1-m[...,None]; R+=m[...,None]*col
    im*=st.get('exp',1)
    b=np.maximum(im-st.get('bth',1.),0); bl=cv2.GaussianBlur(cv2.resize(b,(W//4,H//4),interpolation=cv2.INTER_AREA),(0,0),5)+cv2.GaussianBlur(cv2.resize(b,(W//8,H//8),interpolation=cv2.INTER_AREA),(0,0),9).repeat(2,0).repeat(2,1); im+=cv2.resize(bl,(W,H))*st.get('bloom',.35)
    im=tone(im*.82); g=np.array(st.get('gain',(1,1,1))); im=im**(1/st.get('gam',1.0))*g
    lum=im.mean(-1,keepdims=True); im=lum+(im-lum)*st.get('sat',1.12); im=np.clip(im,0,1); im=im*im*(3-2*im)*.35+im*.65
    Y,X_=np.mgrid[-1:1:H*1j,-1:1:W*1j]; vg=1-.42*np.clip((X_**2*.6+Y**2*.8)-.25,0,1); im*=vg[...,None]
    im=np.where(im<=.0031308,im*12.92,1.055*np.maximum(im,1e-6)**(1/2.4)-.055) if st.get('lin',True) else im
    im+=np.random.RandomState(int(t*1000)%99999).normal(0,.006,(H,W,1)); 
    if X.get('fade',1)<1: im*=X['fade']
    if X.get('flash',0)>0: im=im+(1-im)*X['flash']*np.array([1,.9,.75])
    os.makedirs(os.path.dirname(out),exist_ok=True); cv2.imwrite(out,(np.clip(im[...,::-1],0,1)*255+.5).astype('u1'))
if __name__=='__main__':
    P=sorted(sum([glob.glob(a) for a in sys.argv[2:]],[]))
    with Pool(int(sys.argv[1])) as p: 
        for _ in p.imap_unordered(one,P): pass
