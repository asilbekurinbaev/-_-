import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
src=open('../music.py').read().split('\n')
sr,m=wavfile.read('mus.wav');SR=sr;m=m.astype(float)/32768
import sys
n='g';BT=60/102;F=2013;D=F/30;N=int(round(D*SR));MB=64
a=int(round((.32+BT*MB-.05)*SR));m=m[a:a+N].copy();m=m*(10**(-13.5/20)/np.sqrt((m**2).mean()))*.84
f0=np.minimum(1,np.arange(N)/(.008*SR))*np.minimum(1,(N-np.arange(N))/(.10*SR));m=m*f0[:,None]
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
amb(0,114,.03,260)
for b in(0,1,2,3):W(b,.35,900,260,.3,.9);hitb(b);S_(b,metal(.8),.16)
cheer(2.3,.16,0);S_(0,fire(4.6),.16);step(0,4,.1)
for b in(4,5,6,7):step_(b,1);
cheer(2.3,.14,4);step(4,8,.16);S_(7.7,lp(horn(.1),300),0)
roar(8,.5);W(9,.3,900,260,.3);hitb(9,.9);W(10,.35,900,260,.3);hitb(10,.9);S_(10,metal(1),.3);W(11,.4,900,260,.34);land(11,1);cheer(2.3,.1,8)
step(12,16,.14);S_(13,metal(.9),.3);S_(13.5,thud(),.3);S_(14,metal(.7),.26);S_(14,thud(),.5);S_(14.6,crack(.3),.2);S_(15,thud(),.7);S_(15,crack(.4),.3);cheer(2.2,.05,12)
for b in(16.35,17,17.65,18.35,19):S_(b,crack(.18),.5);S_(b,hoof(1),.5)
for b in(16,17,18,19):S_(b,lp(boom(),120),.28)
step(20,22,.3);W(21.55,.5,500,2600,.3,.9);W(22,.3,2600,500,.34,.95);land(22,.9);S_(22,creak(.5,60),.25);W(22.6,.4,500,1800,.22);W(24,.45,900,240,.34,.95);land(24,1.05)
for b in(26,28):W(b,.45,900,240,.34,.95);land(b,1.05);S_(b,metal(1),.25)
b=28.5
while b<30.4:S_(b,metal(.4),.16);S_(b,hoof(1),.35);b+=.27
W(30.9,.7,400,1800,.3,.5);roar(31.1,.5);W(32,.45,900,240,.34,.95);S_(31.9,thud(),.5)
for b in(33.85,35.85,37.85,39.9):W(b,.4,900,240,.34,.95);land(b,.95);S_(b+.1,crack(1.1),.6);S_(b+.45,crack(.9),.4);S_(b+.5,thud(),.7)
for b in(32.9,34.5,36.4,38.3):S_(b,hoof(1.2),.5);W(b-.1,.3,600,1600,.16)
S_(39.9,metal(1.2),.3);S_(40,boom(),.7);W(41.5,.8,600,2600,.3,.9);land(41.5,.9);S_(41.6,bp(nz(.7),200,1500)*np.linspace(1,0,len(T(.7)))**1.4,.3);cheer(2,.12,40.4)
for b in(40.3,40.7,41.1,41.9,42.2):S_(b,thud(),.45)
for b in range(44,50):step_(b,.6+.12*(b-44));S_(b+.5,thud(),.25)
cheer(3.5,.16,44);step(44,50,.14);roar(46,1.0,58,.2)
for b in range(50,56):S_(b,lp(boom(),140),.5+.06*(b-50));S_(b+.05,crack(.3),.10)
S_(53,creak(.25,90),.15);spin(54,56,1.0,1.8,.16);spin(56,65.8,2.2,5.2,.24);rum(61,65.9,1.0)
for b in(56,58,60,61,62,63,64,65):S_(b,lp(thud(),120),.55);S_(b+.28,lp(thud(),110),.35)
S_(66,whoosh(.5,3800,1200,.15),.5);S_(66,crack(.35),.5);S_(66,boom(),.35);W(68,1.1,500,3600,.44,.98)
land(68,1.35);S_(68,metal(1.3),.5);S_(68,crack(1.2),.7);roar(68.3,1.3,52,.34);S_(69.6,creak(1.0,26),.3);W(72,.7,700,150,.4,.96);land(72,1.5);S_(72,thunder(),.7);S_(72.05,metal(1),.22);S_(72.3,crack(1.2),.4)
S_(74.2,lp(thud(),120),.4)
cheer(3.5,.24,76);step(76,82,.28);S_(77.7,metal(.9),.3)
for b in range(76,82):S_(b,thud(),.55);S_(b,lp(boom(),160),.3)
sl(range(82,90));cheer(4.6,.14,82)
for b in range(82,90):S_(b,metal(.7),.18);S_(b,thud(),.4)
for b in(82,84,86,88):S_(b,boom(),.45)
for b in(90,91,92,93):S_(b,thunder(),.8);S_(b,crack(.5),.6);S_(b,boom(),.5);S_(b+.5,lp(thud(),150),.5)
S_(94,thunder(1.4),.4);S_(95,thunder(1.4),.5);roar(94,1.1,48,.26)
for b in range(96,102):step_(b,.55)
for k in range(4):S_(96.25+k*.75,crack(.15),.4)
spin(99.9,102,1.6,3.5,.2);rum(99.5,101.9,.8)
spin(102,109.5,3.2,4.2,.16);step(102,110,.2)
for b in(104,106,108,110):S_(b-.45,whoosh(.28,1800,3600,.9),.4);land(b,1.15);S_(b,metal(1),.35);W(b-1,.35,900,240,.3,.95);hitb(b-1,.8);roar(b+.2,.7,54,.22)
for b in(105.6,107.6,109.6,111.6):land(b,.95)
S_(111.6,thunder(),.5);cheer(1.5,.2,111.7);S_(110,fire(2.3),.15)
W(113.95,.5,300,2400,.25,.97)
fx*=f0[:,None]
out=m+fx*.36;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.36).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write(f'snd{n}.wav',SR,(out*32767).astype(np.int16))
