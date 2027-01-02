# seamless joins: python3 trans.py base_dir nocap_dir caps_dir out_dir cuts.json   ; base = finished frames, nocap = caption-free frames near the joins
import cv2,numpy as np,json,sys,os
from multiprocessing import Pool
cv2.setNumThreads(1)
BT=.7109;T0=.05
def init():
    global base,noc,capd,out,C,CAPS,IM
    base,noc,capd,out=sys.argv[1:5];C=json.load(open(sys.argv[5]));BT_=C.get('bt');
    globals()['BT']=BT_ or BT;globals()['T0']=C.get('t0',T0);CAPS=json.load(open(capd+'/caps.json'));IM={}
def rd(f):
    im=cv2.imread(f'{noc}/{f:04d}.jpg')
    if im is None:im=cv2.imread(f'{base}/{f:04d}.jpg')
    assert im is not None,f
    return (im.astype(np.float32)/255)**2
def s_(x,p=3.0):
    x=np.clip(x,-1,1);return .5*(1+x)**p if x<0 else 1-.5*(1-x)**p
def smooth(a,b,x):x=np.clip((x-a)/(b-a),0,1);return x*x*(3-2*x)
def whip(A,B,tau,NA,NB,ang,D=1.45,n=26):
    h,w=A.shape[:2];vx,vy=np.cos(ang),np.sin(ang);ext=w*abs(vx)+h*abs(vy)*.62
    acc=np.zeros_like(A);yy,xx=np.mgrid[0:h,0:w].astype(np.float32);pj=((xx-w/2)*vx+(yy-h/2)*vy)/ext
    for i in range(n):
        q=tau+(i+.5)/n-.5;s=s_(q/(NA if q<0 else NB));d=s*D
        m=smooth(D*.5-.28,D*.5+.28,d+pj) if 0 else None
        if d<D*.5+.9:a=cv2.warpAffine(A,np.float32([[1,0,-d*ext*vx],[0,1,-d*ext*vy]]),(w,h),borderMode=cv2.BORDER_REFLECT_101)
        else:a=0
        e=(d-D)*ext
        b=cv2.warpAffine(B,np.float32([[1,0,-e*vx],[0,1,-e*vy]]),(w,h),borderMode=cv2.BORDER_REFLECT_101) if d>D*.5-.9 else 0
        mm=np.clip((d+pj-(D*.5-.26))/.52,0,1);mm=(mm*mm*(3-2*mm))[...,None];acc+=a*(1-mm)+b*mm
    return acc/n
def zoom(A,B,tau,NA,NB,sg=1,k=1.25,n=26,rot=.10,cx=.5,cy=.5):
    h,w=A.shape[:2];acc=np.zeros_like(A)
    for i in range(n):
        q=tau+(i+.5)/n-.5;s=s_(q/(NA if q<0 else NB));m=float(smooth(-1.6,1.6,q))
        for I,ss_,wt in((A,sg*k*s,1-m),(B,sg*k*(s-1),m)):
            if wt<=0:continue
            a=np.exp(ss_);r=rot*ss_*57.3;M=cv2.getRotationMatrix2D((w*cx,h*cy),r,a);acc+=wt*cv2.warpAffine(I,np.float32(M),(w,h),borderMode=cv2.BORDER_REFLECT_101)
    return acc/n
def capov(im,f):
    b=(f/30-T0)/BT
    for i,c in enumerate(CAPS):
        if c[0]<=b<c[1]:
            a=min(1,(b-c[0])/.35,(c[1]-b)/.4)
            p=cv2.imread(f'{capd}/c{i:02d}.png',cv2.IMREAD_UNCHANGED).astype(np.float32)/255;k=p[...,3:]*a;return im*(1-k)+p[...,:3]*k
    return im
DIR={'L':np.pi,'R':0,'U':-np.pi/2,'D':np.pi/2,'UR':-np.pi/4,'UL':-3*np.pi/4,'DR':np.pi/4,'DL':3*np.pi/4}
def one(job):
    c,ty,NA,NB,f=job
    A=rd(min(f,c-2));B=rd(max(f,c));tau=f-c+.5
    if ty in('I','O'):r=zoom(A,B,tau,NA,NB,1 if ty=='I' else -1)
    elif ty=='S':r=zoom(A,B,tau,NA,NB,1,.9,rot=.55)
    else:r=whip(A,B,tau,NA,NB,DIR[ty],1.45 if ty in'LR' else 1.15)
    im=capov(np.sqrt(np.clip(r,0,1)),f);cv2.imwrite(f'{out}/{f:04d}.jpg',(np.clip(im,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95]);return f
if __name__=='__main__':
    init();os.makedirs(out,exist_ok=True);J=[]
    for c,ty,*n in C['cuts']:
        NA,NB=(n+[7,7])[:2] if n else(7,7)
        J+=[(c,ty,NA,NB,f) for f in range(c-NA,c+NB)]
    with Pool(int(os.environ.get('P',4)),initializer=init) as p:print(len(p.map(one,J,chunksize=2)))
