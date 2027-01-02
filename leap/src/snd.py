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
put(tb(0),boom(),.42);put(tb(0),crack(),.35);put(tb(0),thud(),.45);put(tb(.1),neigh(),.10)
for b in(1,2,3,4,5):vol(b,.17)
put(tb(1.35),crack(.4),.2,-.4);put(tb(2.1),crack(.4),.2,-.4);put(tb(3),whoosh(1.6,300,1200,.8),.14)
t=T(3);put(tb(5.6),fire(3),.10)
put(tb(10.02)-.05,whoosh(.4,1500,5000,.3),.34);put(tb(10.02),metal(1),.34);put(tb(10.02),boom(),.25);put(tb(11.15),neigh(),.16,.1);put(tb(12.02),thud(),.45);gal(12.2,20,.16)
put(tb(13),boom(),.5);put(tb(13),crack(.8),.4)
for b in(13,14,15,16,17,18,19):cut(b,.3*(-1)**b);put(tb(b),crack(.35),.20)
for b in(14.5,16.5,18.5):vol(b,.10)
put(tb(16.1),neigh(.7),.07,.5);put(tb(18.1),neigh(.7),.07,-.5)
put(tb(20),boom(),.40);put(tb(20),crack(.8),.36);put(tb(20.05),neigh(1),.13);put(tb(21),thud(),.6)
for b in(22,23,24,25,26,27):cut(b,.3*(-1)**b)
gal(28.6,31.5,.16);put(tb(30),thud(),.6);put(tb(30),crack(.5),.4);put(tb(31.5),whoosh(.7,400,1800,.5),.25);put(tb(32.7),thud(),.6);put(tb(32.7),boom(),.25);cut(33);cut(34,-.2);gal(32.7,37.6,.18)
for b in(35,36,37,38):
    vol(b,.17);put(tb(b),thud(),.35)
put(tb(37.6),lp(nz(.8),900)*np.linspace(1,0,len(T(.8)))**2,.22);put(tb(38.6),neigh(1),.13)
for k in range(9):put(tb(39.1)+k*.17+.05*rng.random(),crack(.14),.10*(.88**k),.5*(rng.random()-.5))
t=T(2.6);put(tb(39.2),bp(nz(2.6),250,900)*np.sin(np.pi*t/2.6)**2,.06)
put(tb(43),thud(),.45);put(tb(43)-.2,whoosh(.3,600,2500,.6),.18);gal(43.6,45,.24);vol(44,.15)
put(tb(45),boom(),.55);put(tb(45),crack(.8),.4);put(tb(45.1),whoosh(2.2,250,900,.8),.2)
for b in(46,47,48):vol(b,.18)
put(tb(49),splash(2.2),.7);put(tb(49),boom(),.5)
t=T(1.35);put(tb(49.4),lp(nz(1.35),320)*np.sin(np.pi*t/1.35),.30)
for k in range(16):
    f=400+500*rng.random();q=T(.07);put(tb(49.5)+k*.065,np.sin(2*np.pi*(f*q+f*4*q*q))*np.sin(np.pi*q/.07),.06,rng.random()-.5)
put(tb(51),splash(1.8),.5)
for b in(51.5,52,52.5,53,53.5,54):vol(b,.12);put(tb(b),splash(.7),.16,rng.random()-.5)
put(tb(56)-.15,whoosh(.3,600,2500,.6),.2);put(tb(56),thud(),.5);put(tb(56),boom(),.3)
for k in range(7):put(tb(58.4)+k*.4,lp(splash(1),900),.05,rng.random()-.5)
put(tb(62),splash(2),.42);put(tb(62.7),splash(1.2),.25);put(tb(63.62),neigh(1),.14);put(tb(64),metal(1),.26);put(tb(64),boom(),.4)
gal(66.2,75.9,.18)
put(tb(66)-.3,whoosh(.7,500,2500,.5),.22)
for b in(69,70,71,72):cut(b,.3*(-1)**b);put(tb(b),crack(.35),.18)
for b in(73,74,75):vol(b,.15)
out=m+fx*.6;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.6).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write('snd.wav',SR,(out*32767).astype(np.int16))
