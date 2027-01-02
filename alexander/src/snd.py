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
put(tb(-.15),whoosh(.5,200,1800,.9)[:8000],.3)
def creak(d,f):
    t=T(d);return bp(np.sign(np.sin(2*np.pi*np.cumsum(f*(1+.5*np.sin(t*7)))/SR))*rng.random(len(t)),250,1800)*np.sin(np.pi*t/d)
def hoof(k=1):
    t=T(.10);return (np.sin(2*np.pi*(95+30*rng.random())*t)*np.exp(-t*45)+bp(nz(.10),300,1500)*np.exp(-t*70)*.7)*k
def gal(b0,b1,g,p=0):
    b=b0
    while b<b1:
        for o,v in((0,1),(.07,.7),(.20,.9),(.27,.6)):put(tb(b+o),hoof(v),g,p+.2*(rng.random()-.5))
        b+=.5
def arrow(b,g,p=0):put(tb(b)-.22,whoosh(.26,3800,1500,.7),g,p)
def vol(b,g):
    for k in range(6):arrow(b+(rng.random()-.4)*.16,g*(.6+.5*rng.random()),1.4*(rng.random()-.5))
def neigh(d=.9):
    t=T(d);f=(900+500*np.sin(np.pi*t/d))*(1+.06*np.sin(2*np.pi*11*t));ph=2*np.pi*np.cumsum(f)/SR;return (np.sin(ph)+.5*np.sin(2*ph)+.3*np.sin(3*ph)+.25*rng.normal(size=len(t)))*np.sin(np.pi*t/d)**.7*(.7+.3*np.sin(2*np.pi*11*t))*.35
def cut(b,p=.2):put(tb(b)-.12,whoosh(.25,900,4000,.4),.22,p);put(tb(b),metal(1),.25,p);put(tb(b),thud(),.30,p)
def step(b0,b1,g):
    b=b0
    while b<b1:put(tb(b),hoof(.7),g,.2*(rng.random()-.5));b+=.24
def cheer(d,g,b):
    t=T(d);x=sum(bp(nz(d),f,f*1.35) for f in(420,700,1150))*(.7+.3*lp(nz(d),6)*8);put(tb(b),x*np.sin(np.pi*t/d)**.6,g)
def land(b,g=1):
    put(tb(b),boom(),.6*g);put(tb(b),crack(.8),.45*g);put(tb(b),thud(),.6*g)
def ram(b):
    put(tb(b),boom(),.42);put(tb(b),thud(),.7);put(tb(b),crack(.5),.4)
put(tb(0),whoosh(.6,400,1800,.4),.34);put(tb(0),thud(),.4);put(tb(0),crack(.4),.25)
for b in(.3,1,2,3):vol(b,.17)
put(tb(1.6),whoosh(1.7,250,1500,.85),.26);land(4);put(tb(4.1),metal(1),.16);cheer(1.6,.06,4.2)
put(tb(5.6),fire(3),.10)
for b in(6,7,8,9):vol(b,.14)
put(tb(10.02),metal(.8),.20);put(tb(10.02),thud(),.5);step(10.1,11.4,.24);put(tb(11.5),thud(),.65);put(tb(11.5),crack(.4),.35)
for k in range(7):put(tb(11.7)+k*.14,crack(.10),.13)
for b in(10.6,11.2,12,12.6):vol(b,.13)
put(tb(13),boom(),.5)
for b in range(13,20):cut(b,.3*(-1)**b);put(tb(b),crack(.35),.18)
for b in(14.5,16.5,18.5):vol(b,.10)
put(tb(20),creak(.72,38),.24);put(tb(21),crack(.9),.6);put(tb(21),boom(),.42);put(tb(21.1),crack(.6),.35,-.5);put(tb(21.2),crack(.6),.35,.5);put(tb(21.3),whoosh(.8,300,1500,.5),.2);put(tb(22),thud(),.6)
for b in(23,24,25,26):vol(b,.16);cut(b,.3*(-1)**b)
cheer(2.2,.07,23.6)
put(tb(28),whoosh(.5,400,1800,.4),.34);put(tb(28.5),whoosh(1.2,250,1500,.85),.26);land(30);step(27.1,27.8,.2)
for b in range(31,39):cut(b,.3*(-1)**b)
put(tb(36),boom(),.5);put(tb(36),crack(.7),.35)
put(tb(39.02),whoosh(.7,3800,1400,.95),.34);put(tb(40),thud(),.75);put(tb(40),boom(),.3)
for b in(40.8,41.5,42.1):put(tb(b),lp(thud(),160),.6);put(tb(b)+.16,lp(thud(),160),.4)
ram(43);ram(44);cheer(2.0,.10,42.4);put(tb(44.2),creak(.55,30),.2)
land(45,1.1);put(tb(45.05),crack(1.2),.4);cheer(4.4,.13,45.1);step(45.2,51,.18)
for b in(46,47,48,49,50):put(tb(b),crack(.4),.26);cut(b,.3*(-1)**b)
for b in(51,52,53):vol(b,.2);put(tb(b),metal(1),.34);put(tb(b),thud(),.5)
t=T(5.2);put(tb(54),bp(nz(5.2),180,700)*np.sin(np.pi*t/5.2)**2,.07)
for k in range(9):put(tb(54.3)+k*.355,lp(thud(),200),.35)
put(tb(60),boom(),.4);cheer(3.6,.15,60);put(tb(63.62),neigh(1),.14);put(tb(64),metal(1),.26);put(tb(64),boom(),.4);cheer(1.6,.12,64)
gal(66,72,.18);put(tb(66)-.3,whoosh(.7,500,2500,.5),.22)
for b in(69,70,71,72):cut(b,.3*(-1)**b);put(tb(b),crack(.35),.18)
step(72,75.9,.2)
for b in(73,74,75):cut(b,.3*(-1)**b)
out=m+fx*.48;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.48).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write('snd.wav',SR,(out*32767).astype(np.int16))
