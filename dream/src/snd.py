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
put(tb(0),whoosh(.9,400,1800,.4),.34);put(tb(0),fire(2.4),.24);put(tb(0),crack(),.3);put(tb(.1),neigh(),.10)
def paper(d,g):
    x=T(d);return bp(nz(d),1800,7500)*np.exp(-x*5)*g
def rip(d):
    x=T(d);return bp(nz(d),900,5600)*np.minimum(1,(d-x)*14)*(.55+.45*np.sign(np.sin(2*np.pi*62*x)))
def scrib(d):
    x=T(d);return bp(nz(d),2400,6800)*np.abs(np.sin(2*np.pi*3.4*x))**2
sl([1,3,4]);land(2,.8);gal(2.2,3.7,.18);cheer(1.6,.05,3);put(tb(3.75),whoosh(.7,400,1800,.4),.24);land(5,.6);cut(5,.3)
put(tb(5.5),paper(.3,1),.3);put(tb(5.7),scrib(1.7),.14)
for b in(7.7,8.3,8.9,9.4):put(tb(b),lp(thud(),220),.34)
put(tb(9.4),creak(.6,60),.06);put(tb(9.95),paper(.25,1),.35)
put(tb(11.2)-.03,rip(.42),.85);put(tb(11.2),thud(),.35);put(tb(11.6),paper(.4,1),.2)
rum(12.0,13,.9);put(tb(13),boom(),.55);sl([13,14,15]);cheer(1.2,.08,13)
cut(16,.2);put(tb(16.05),scrib(1.35),.16);put(tb(17),lp(thud(),260),.25);sl([18,19])
put(tb(20.35),crack(.5),.35);put(tb(20.3),creak(.7,38),.24);put(tb(21),crack(.9),.6);put(tb(21.15),creak(.6,30),.25);put(tb(21.3),whoosh(.6,250,1200,.75),.35);put(tb(22),boom(),.62);put(tb(22),crack(.9),.5);put(tb(22.06),thud(),.8);cheer(.8,.12,22)
gal(22.6,28.6,.24);sl(range(23,29));put(tb(22.7),neigh(),.10)
put(tb(28.75),neigh(1),.18);put(tb(28.8),whoosh(.9,300,1600,.6),.26);land(30,.8)
for b in(28.7,30.2):vol(b,.12)
sl(range(31,38));put(tb(36),boom(),.45);clang(38,1.5);put(tb(38),crack(.6),.5)
for k in range(6):put(tb(38.4)+k*.13,metal(.3),.07*(.8**k),.4*(rng.random()-.5))
for b in(39.2,40.2,41.2):put(tb(b),lp(boom(),130),.30)
for b in(39.7,40.5,41.3,42.1):put(tb(b),lp(thud(),150),.45);put(tb(b)+.16,lp(thud(),150),.30)
rum(42.6,45,1.3)
def ping(f,g):
    x=T(.9);return (np.sin(2*np.pi*f*x)+.4*np.sin(2*np.pi*f*2*x))*np.exp(-x*6)*np.minimum(1,x*400)*g
put(tb(43),ping(784,1),.12);put(tb(43),boom(),.30);put(tb(44),ping(988,1),.12);put(tb(44),boom(),.4);put(tb(44.35),ping(1175,1),.10);put(tb(44.7),ping(1319,1),.10)
land(45,1.0);put(tb(45),crack(1),.4);cheer(4.4,.15,45);rum(45,46.2,.7);put(tb(45),whoosh(1.1,300,2600,.3),.35)
for q in(0,.13,.31):gal(45.4+q,53.9,.16,.5*(rng.random()-.5))
sl([48,49,50,51,52])
for b in(48.3,49.6,52.6):put(tb(b)-.3,whoosh(.7,300,1700,.5),.3)
put(tb(53),boom(),.6);put(tb(53),crack(1),.55);cheer(1.4,.12,53)
for k in range(5):put(tb(54.1)+k*.33,lp(thud(),320),.16)
put(tb(56.8),paper(.35,1),.16);put(tb(58.5),paper(.45,1),.24);put(tb(60),thud(),.5);put(tb(60),paper(.2,1),.3);put(tb(60.02),ping(784,1),.05)
gal(62,63.4,.10);put(tb(63.62),neigh(1),.14);put(tb(63.8),neigh(.9),.10,.4);clang(64);put(tb(64),boom(),.4);cheer(1.8,.14,64)
gal(66,75.9,.2);gal(66.13,72,.15);put(tb(66)-.3,whoosh(.7,500,2500,.5),.22)
sl([69,70,71,72,73,74,75])
out=m+fx*.48;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.48).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write('snd.wav',SR,(out*32767).astype(np.int16))
