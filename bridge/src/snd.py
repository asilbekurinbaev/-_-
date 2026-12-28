import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
src=open('../music.py').read().split('\n')
sr,m=wavfile.read('../ref/full.wav');SR=sr;m=m.astype(float)/32768
N=54*SR;m=np.pad(m,((0,max(0,N-len(m))),(0,0)))[:N]
rng=np.random.default_rng(7);T=lambda s:np.arange(int(s*SR))/SR
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);lp=lambda x,a:sosfilt(butter(3,a,'low',fs=SR,output='sos'),x);hp=lambda x,a:sosfilt(butter(3,a,'high',fs=SR,output='sos'),x)
i=next(k for k,l in enumerate(src) if l.startswith('def metal'));j=next(k for k,l in enumerate(src) if l.startswith('big,mid,hi'));exec('\n'.join(src[i:j]))
fx=np.zeros((N,2));tb=lambda b:.105+.7109*b
def put(t,x,g,p=0):
    i=int(t*SR)
    if i<0:x=x[-i:];i=0
    x=x[:max(0,N-i)];fx[i:i+len(x),0]+=x*g*(1-max(0,p));fx[i:i+len(x),1]+=x*g*(1+min(0,p))
nz=lambda d:rng.normal(size=len(T(d)))
def splash(s=1):
    t=T(1.1*s);return (bp(nz(1.1*s),350,2600)*np.minimum(1,t*60)*np.exp(-t*4.5/s)+hp(nz(1.1*s),4000)*np.exp(-t*6)*.25)
def thud():
    t=T(.35);return np.sin(2*np.pi*70*t)*np.exp(-t*16)+bp(nz(.35),200,1200)*np.exp(-t*40)
def crack(d=.6):
    t=T(d);return bp(nz(d),500,5000)*(np.exp(-t*14)+.5*np.exp(-np.maximum(0,t-.07)*20)*(t>.07))
def fire(d):
    t=T(d);x=lp(nz(d),500)*.5
    for k in range(int(d*22)):
        i=rng.integers(0,len(t)-900);x[i:i+800]+=hp(rng.normal(size=800),1500)*np.exp(-np.arange(800)/90)*rng.random()*.6
    return x
st=[0,1,2,3]+list(range(13,23))
for n,b in enumerate(st):
    put(tb(b)-.26,whoosh(.4,300,2600,.65),.22,-.1);put(tb(b),thud(),.32,.15)
    if b not in(3,16,21):put(tb(b),metal(.8),.10,.2)
    put(tb(b)+1.25,splash(),.10,.4*(-1)**n);put(tb(b)+1.4,splash(),.07,-.4*(-1)**n)
put(tb(11),thud(),.35)
for k in range(60):put(tb(24)+rng.random()*.3,whoosh(.25,900,3500,.3),.03,rng.random()*1.6-.8)
for k in range(110):put(tb(26)+rng.random()**1.3*1.5,thud()[:6000],.10*rng.random()+.02,rng.random()*1.6-.8)
t=T(4.2);put(tb(29.6),fire(4.2)*np.minimum(1,t/3.6),.34,.3);put(tb(34.3),whoosh(.55,250,2400,.85),.35)
put(tb(35),boom(),.30);put(tb(35),crack(),.40);put(tb(35)+.03,crack(.9),.2);t=T(3.2);put(tb(35),fire(3.2)*np.exp(-t*1.1),.45);put(tb(36.7),splash(1.6),.22,-.4);put(tb(36.75),splash(1.6),.22,.4)
for k in range(9):put(tb(41)+k*.33,lp(splash(.6),900),.07,rng.random()-.5)
put(tb(45),crack(),.45);put(tb(45),thud(),.45);put(tb(48),thud(),.30);put(tb(48),metal(.7),.12);put(tb(48.35),splash(1.2),.14)
for k in range(150):put(tb(49)+k*.024+rng.random()*.02,thud()[:4000],.05,rng.random()*1.6-.8)
for b in range(55,60):put(tb(b),thud(),.32);put(tb(b),crack(.25),.14)
put(tb(60),boom(),.28)
for k in range(90):
    q=tb(60)+rng.random()*4.3;put(q,metal(.5+.5*rng.random()),.035,rng.random()*1.6-.8);put(q+.1,thud()[:7000],.07,rng.random()-.5)
put(53.55,whoosh(.45,300,2400,.9),.22)
out=m+fx*.6;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.6).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write('snd.wav',SR,(out*32767).astype(np.int16))
