# split narration from music/effects (MDX-Net, n_fft 7680): sep.py model in.f32 voice.f32 rest.f32
import sys,time,numpy as np,onnxruntime as ort
N,H,F,D=7680,1024,3072,256
o=ort.SessionOptions();o.intra_op_num_threads=4
s=ort.InferenceSession(sys.argv[1],o,providers=['CPUExecutionProvider']);i0=s.get_inputs()[0];print(i0.name,i0.shape)
x=np.fromfile(sys.argv[2],np.float32).reshape(-1,2).T;L=x.shape[1]
W=np.hanning(N+1)[:-1].astype(np.float32);C=H*(D-1);T=N//2;G=C-2*T
def st(a):
    p=np.pad(a,((0,0),(T,T)),'reflect');f=np.stack([np.fft.rfft(p[:,k*H:k*H+N]*W,axis=1) for k in range(D)],2)
    return np.stack([f[0].real,f[0].imag,f[1].real,f[1].imag]).astype(np.float32)[:,:F]
def ist(q):
    f=np.zeros((2,N//2+1,D),np.complex64);f[0,:F]=q[0]+1j*q[1];f[1,:F]=q[2]+1j*q[3]
    y=np.zeros((2,C+N));w=np.zeros(C+N)
    for k in range(D): y[:,k*H:k*H+N]+=np.fft.irfft(f[:,:,k],N,axis=1)*W;w[k*H:k*H+N]+=W*W
    return (y/np.maximum(w,1e-8))[:,T:T+C]
P=np.pad(x,((0,0),(T,T+C)));step=int(G*.72);out=np.zeros((2,L+C));ww=np.zeros(L+C);fd=np.hanning(G+2)[1:-1]
t0=time.time()
for a in range(-step,L,step):
    b=np.zeros((2,C),np.float32);lo=max(0,a);sg=P[:,lo:a+C];b[:,lo-a:lo-a+sg.shape[1]]=sg
    q=st(b);q[:,:3]=0;r=ist(s.run(None,{i0.name:q[None]})[0][0])[:,T:T+G]
    c=max(0,-a);out[:,a+c:a+G]+=r[:,c:]*fd[c:];ww[a+c:a+G]+=fd[c:]
v=(out/np.maximum(ww,1e-6))[:,:L]*1.009
v.T.astype(np.float32).tofile(sys.argv[3]);(x-v).T.astype(np.float32).tofile(sys.argv[4])
d=lambda z:round(20*np.log10(np.sqrt((z**2).mean())+1e-9),1);print('mix',d(x),'voice',d(v),'rest',d(x-v),'s',round(time.time()-t0))
