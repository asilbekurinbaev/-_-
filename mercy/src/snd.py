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
def clang(b,g=1):put(tb(b),metal(1),.36*g);put(tb(b),thud(),.4*g)
def sl(bs):
    for b in bs:cut(b,.3*(-1)**int(b));put(tb(b),crack(.35),.18)
def rum(b0,b1,g):
    d=(b1-b0)*.7109;t=T(d);put(tb(b0),lp(nz(d),110)*np.linspace(.15,1,len(t))**1.6*np.minimum(1,(d-t)*12),g)
put(tb(0),whoosh(.9,400,1800,.4),.34);put(tb(0),fire(2.4),.30);put(tb(0),crack(),.3);put(tb(.1),neigh(),.10)
for b in(.4,1.4,2.5,3.5):vol(b,.14)
sl([1,3,4,5]);land(2,.8);put(tb(4),boom(),.4);gal(2.2,5.4,.18);cheer(1.6,.07,3.6)
for b in(6,7,8,9):cheer(.5,.16,b-.1);put(tb(b),thud(),.35)
put(tb(10.02),metal(.8),.22);put(tb(10.02),thud(),.6)
put(tb(11.2)-.05,bp(nz(.42),900,5200)*np.exp(-T(.42)*7)*(.6+.4*np.sign(np.sin(2*np.pi*55*T(.42)))),.75)
cheer(1.0,.12,12.1)
put(tb(13),boom(),.5);sl(range(13,20))
for b in(14.5,16.5,18.5):vol(b,.10)
put(tb(20),creak(.72,38),.24);put(tb(20.35),crack(.4),.3);put(tb(21),crack(.9),.6);put(tb(21),boom(),.42);put(tb(21.1),crack(.6),.35,-.5);put(tb(21.2),crack(.6),.35,.5);put(tb(22),thud(),.6)
gal(22.2,28.6,.22);sl(range(23,29));put(tb(22.3),neigh(),.12)
for b in(23.5,25.5,27.5,28.7):vol(b,.14)
put(tb(28.75),neigh(1),.18);put(tb(28.8),whoosh(.9,300,1600,.6),.26);land(30,.8)
sl(range(31,38));put(tb(36),boom(),.45);clang(38,1.5);put(tb(38),crack(.6),.5)
for k in range(6):put(tb(38.4)+k*.13,metal(.3),.07*(.8**k),.4*(rng.random()-.5))
for b in(39.5,40.3,41.1,41.9):put(tb(b),lp(thud(),160),.55);put(tb(b)+.16,lp(thud(),160),.38)
rum(42.0,45,1.5);put(tb(43),boom(),.34);put(tb(44),boom(),.42)
tt=T(1.6);f=196*(1+.02*np.sin(2*np.pi*5*tt));ph=2*np.pi*np.cumsum(f)/SR;put(tb(43.0),lp(sum(np.sin(k*ph)/k for k in range(1,9)),1500)*np.minimum(1,tt*8)*np.minimum(1,(1.6-tt)*3),.10)
land(45,1.0);cheer(4.4,.14,45);rum(45,46.2,.7)
for q in(0,.13,.31):gal(45+q,53.9,.17,.5*(rng.random()-.5))
sl([48,49,50,51,52,53])
for b in(48.3,49.5):put(tb(b)-.3,whoosh(.7,300,1700,.5),.3)
t=T(4.2);put(tb(54),bp(nz(4.2),180,700)*np.sin(np.pi*t/4.2)**2,.05)
for k in range(5):put(tb(54.2)+k*.42,lp(thud(),260),.22)
put(tb(60),boom(),.4);cheer(3.4,.15,60);put(tb(63.62),neigh(1),.14);put(tb(63.8),neigh(.9),.10,.4);clang(64);put(tb(64),boom(),.4);cheer(1.6,.12,64)
gal(66,75.9,.2);gal(66.13,72,.15);put(tb(66)-.3,whoosh(.7,500,2500,.5),.22)
sl([69,70,71,72,73,74,75])
out=m+fx*.48;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.48).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write('snd.wav',SR,(out*32767).astype(np.int16))
