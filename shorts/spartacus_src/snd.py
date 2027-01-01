import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
src=open('../music.py').read().split('\n')
sr,m=wavfile.read('../mus2/dc.wav');SR=sr;m=m.astype(float)/32768
import sys
n='s';BT=60/142;F=1979;D=F/30;N=int(round(D*SR));MB=75
a=int(round((.471+BT*MB-.05)*SR));m=m[a:a+N].copy();m=m*(10**(-13.5/20)/np.sqrt((m**2).mean()))*.84
f0=np.minimum(1,np.arange(N)/(.008*SR))*np.minimum(1,(N-np.arange(N))/(.55*SR));m=m*f0[:,None]
rng=np.random.default_rng(7);T=lambda s:np.arange(int(s*SR))/SR
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);lp=lambda x,a:sosfilt(butter(3,a,'low',fs=SR,output='sos'),x);hp=lambda x,a:sosfilt(butter(3,a,'high',fs=SR,output='sos'),x)
i=next(k for k,l in enumerate(src) if l.startswith('def metal'));j=next(k for k,l in enumerate(src) if l.startswith('big,mid,hi'));exec('\n'.join(src[i:j]))
fx=np.zeros((N,2));tb=lambda b:.05+BT*b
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
    d=(b1-b0)*BT;t=T(d);put(tb(b0),lp(nz(d),110)*np.linspace(.15,1,len(t))**1.6*np.minimum(1,(d-t)*12),g)
def paper(d,g):
    x=T(d);return bp(nz(d),1800,7500)*np.exp(-x*5)*g
def rip(d):
    x=T(d);return bp(nz(d),900,5600)*np.minimum(1,(d-x)*14)*(.55+.45*np.sign(np.sin(2*np.pi*62*x)))
def scrib(d):
    x=T(d);return bp(nz(d),2400,6800)*np.abs(np.sin(2*np.pi*3.4*x))**2

def sea(d,g=1):
    t=T(d);return (lp(nz(d),420)*.9+bp(nz(d),600,3200)*.22)*(.55+.45*np.sin(2*np.pi*.33*t+1))*np.minimum(1,np.minimum(t*4,(d-t)*4))*g
def rainb(d):
    t=T(d);return hp(nz(d),3800)*np.minimum(1,np.minimum(t*6,(d-t)*6))
def thunder(d=2.4):
    t=T(d);return lp(nz(d),150)*np.exp(-t*1.6)*2.2*(.6+.4*np.sin(2*np.pi*3.1*t))+bp(nz(d),200,1800)*np.exp(-t*9)*.5
def hiss(d=.4):
    t=T(d);return hp(nz(d),4200)*np.sin(np.pi*np.minimum(1,t/d*1.0))**.7*(.8+.2*np.sin(2*np.pi*38*t))
def horn(d=2.2,f=98):
    t=T(d);x=sum(np.sin(2*np.pi*f*k*t*(1+.002*np.sin(2*np.pi*4*t)))/k**.9 for k in range(1,9));return x*np.minimum(1,t*7)*np.minimum(1,(d-t)*3)*.25
def S_(b,x,g,p=0):put(tb(b),x,g,p)

def amb(b0,b1,g,f=300):
    d=(b1-b0)*BT;t=T(d);S_(b0,lp(nz(d),f)*np.minimum(1,np.minimum(t*4,(d-t)*4)),g)
def W(b,d,a,c,g,q=.85,p=0):S_(b-d*q/BT,whoosh(d,a,c,q),g,p)
def jetf(b0,b1,g):
    d=(b1-b0)*BT;t=T(d);S_(b0,(bp(nz(d),120,1400)*1.1+lp(nz(d),130)*1.6)*np.minimum(1,t*25)*np.minimum(1,(d-t)*8)*(.8+.2*np.sin(2*np.pi*11*t)),g)
def roar(b,d=1.3,f=62,g=.3):
    t=T(d);fr=f*(1+.35*np.sin(np.pi*t/d));x=np.sign(np.sin(2*np.pi*np.cumsum(fr*(1+.03*np.sin(2*np.pi*23*t)))/SR));S_(b,(bp(x,90,900)+bp(x*rng.random(len(t)),300,1800)*.7)*np.sin(np.pi*t/d)**.5,g)


def hitb(b,g=1):S_(b,boom(),.5*g);S_(b,crack(.6),.35*g);S_(b,thud(),.5*g)
def step_(b,g=1):S_(b,lp(boom(),170),.5*g);S_(b,thud(),.6*g);S_(b,crack(.5),.2*g)
def spin(b0,b1,f0,f1,g):
    b=b0
    while b<b1:
        u=(b-b0)/(b1-b0);f=f0+(f1-f0)*u;S_(b,whoosh(min(.5,.55/f),700,1900,.5),g*(.6+.4*u),.5*np.sin(b*9));b+=1/f/BT*1.0


def TR(b,a=600,c=2600,g=.28,d=.45):W(b,d,a,c,g,.9)
def rumble(b0,b1,g):rum(b0,b1,g)
amb(0,156,.045,380)
S_(0,whoosh(1.2,500,2600,.5),.4);W(1.6,1.2,900,300,.3,.6);S_(2.1,creak(.35,80),.35)
for b,g in((3,1.5),(5.5,1.0)):land(b,g);S_(b,crack(.8),.5)
S_(3.3,creak(.9,60),.2);cheer(2.6,.10,0)
TR(8)
for b in(8,11,13,14.9):cut(b,.3);S_(b,boom(),.42);S_(b,metal(1),.36);S_(b+.08,crack(.4),.3)
for i in range(12):S_(8.5+i*.62,metal(.4),.14);S_(8.5+i*.62,thud(),.28)
cheer(3.3,.15,8)
TR(16);hitb(16,1.6);S_(16,crack(1.3),.9);S_(16.1,crack(1.0),.5);S_(16,metal(.8),.3)
step(16,24,.26);cheer(3.3,.18,16.2)
for b in(19,21.5):cut(b,.3);land(b,.9);S_(b,metal(1),.3)
TR(24,2600,500)
for i in range(16):S_(24+i*.5,lp(thud(),220),.50);S_(24+i*.5,metal(.16),.05)
for b in(24,27,29.5):S_(b,lp(boom(),140),.5)
S_(25,horn(2.6,98),.4)
TR(32);S_(32.2,horn(1.6,73),.28)
for k in(34,35,37,38.5):vol(k,.32);S_(k,thud(),.5);S_(k+.06,crack(.2),.3)
TR(40);S_(40,thud(),.8);S_(40,boom(),.5);rumble(40,48,1.5)
for k in(41.3,43,44.2,45.3,46.3,47.2):S_(k,thud(),.6);S_(k,crack(.5),.4);S_(k,metal(.7),.24);S_(k,lp(boom(),170),.5)
hitb(43,1.0);cheer(3.3,.2,41)
TR(48)
for b in(48,51,56):W(b,.35,900,4200,.34,.9);S_(b,crack(.35),.5);S_(b,thud(),.45);S_(b,metal(.5),.14)
for b in(49.3,52.4,54,57.3):S_(b,creak(.5,110),.18)
for b in range(48,59,2):S_(b,lp(boom(),120),.28)
S_(57,creak(.7,70),.26)
TR(59);step(59,61.2,.34);cheer(2.0,.18,59);vol(60.3,.3);vol(61.3,.3);vol(62.4,.26);W(61.4,.6,400,2400,.42,.6);S_(61.2,thud(),.6);rum(61,64,.4)
W(64,.9,2400,400,.34,.95);S_(64,creak(.8,80),.25)
for b in(65.5,67,68.5):S_(b,creak(.4,95),.18);S_(b,lp(thud(),150),.3)
S_(70.4,crack(.5),.4);W(72,.7,2800,500,.38,.95);S_(72,thud(),.9);S_(72,boom(),.55);S_(72,creak(.7,42),.45)
TR(75);rum(75,80,.4)
for b in(76.7,78.4):S_(b,thud(),.45);S_(b,creak(.3,120),.2)
W(80,.9,2600,300,.36,.96);land(80,1.3)
for k in range(8):S_(80.8+k*.55,lp(thud(),170),.32)
TR(86,500,1500,.16)
S_(86,fire(6.6),.16)
for b in range(86,102):S_(b,lp(thud(),85),.75);S_(b+.35,lp(thud(),75),.5)
rum(95,101.9,.8);S_(100.6,metal(.3),.14);t_=T(2.4);S_(96.2,hp(nz(2.4),2600)*(t_/2.4)**2.4,.22)
hitb(102,1.9);S_(102,thunder(2.0),.6);cheer(4.6,.24,102)
for b in(102,105,107.5,110,112.4,121,123.5,126):cut(b,.3);S_(b,boom(),.45);S_(b,metal(1),.4);S_(b+.08,crack(.5),.32);W(b,.3,900,3800,.22,.9)
for b in(103,104,105,106.3,107.5,108.5,110,111.6,112.4):S_(b,rip(.35),.16);S_(b,crack(.5),.26)
for i in range(20):S_(102.6+i*.53,metal(.4),.13)
S_(102,fire(11),.26)
TR(113)
for b in(113.6,114.6,115.6,116.6):S_(b,thud(),.7);S_(b,metal(.7),.42);S_(b,lp(boom(),200),.4)
W(118.3,1.2,500,2600,.36,.55);hitb(118.5,1.7);S_(118.5,metal(1.3),.45);S_(118.6,crack(1.2),.7);cheer(3.0,.18,113)
TR(121);cheer(3.0,.2,121)
for i in range(13):S_(121.4+i*.53,metal(.4),.13)
hitb(126,1.3);S_(126.1,whoosh(.9,500,2600,.5),.3);S_(126.6,metal(1.2),.2)
TR(128);step(128,139,.3);cheer(4.6,.26,128);rum(128,139,.5)
for b in(131,133.5,136):cut(b,.3);land(b,.9);S_(b,metal(.9),.3)
TR(139,2600,500);S_(139,thud(),.7);S_(139,boom(),.5);S_(139,horn(3.0,82),.34)
for b in(140,144,148,152):cheer(1.9,.20+.02*(b-140)/2,b);S_(b,lp(boom(),130),.5)
S_(148,horn(3.0,98),.34)
fx*=f0[:,None]
out=m+fx*.36;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.36).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write(f'snd{n}.wav',SR,(out*32767).astype(np.int16))
