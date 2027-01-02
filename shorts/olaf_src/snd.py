import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
src=open('../music.py').read().split('\n')
SR,m=wavfile.read('mus.wav');m=m.astype(float)/(32768 if m.dtype==np.int16 else 1)
BT=.6;F=1944;N=int(round(F/30*SR));m=m[:N];assert len(m)==N,len(m)
m=m*(10**(-15.6/20)/np.sqrt((m**2).mean()))
f0=np.ones(N)
rng=np.random.default_rng(7);T=lambda s:np.arange(int(s*SR))/SR
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);lp=lambda x,a:sosfilt(butter(3,a,'low',fs=SR,output='sos'),x);hp=lambda x,a:sosfilt(butter(3,a,'high',fs=SR,output='sos'),x)
i=next(k for k,l in enumerate(src) if l.startswith('def metal'));j=next(k for k,l in enumerate(src) if l.startswith('big,mid,hi'));exec('\n'.join(src[i:j]))
fx=np.zeros((N,2));tb=lambda b:BT*b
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

def chain(b0,b1,g):
    b=b0
    while b<b1:S_(b,metal(.12),g*(.6+.5*rng.random()),.3);b+=.11

def sw(b,g=1,p=0):W(b,.26,800,3600,.30*g,.8,p);put(tb(b),metal(.5),.20*g,p);put(tb(b),thud(),.42*g,p)
def war(b0,b1,g=.10):
    d=(b1-b0)*BT;t=T(d);e=np.minimum(1,np.minimum(t*5,(d-t)*5));S_(b0,sum(bp(nz(d),f,f*1.3) for f in(380,640,1050))*(.7+.3*lp(nz(d),5)*8)*e,g)
    for b in np.arange(b0+.3,b1,.8):S_(b+.3*rng.random(),metal(.2),g*.55,1.2*(rng.random()-.5))
def hooves(b0,b1,g):
    gal(b0,b1,g,-.3);gal(b0+.13,b1,g*.8,.3)

K=lambda a,b:[q+d for q in range(a,b,4) for d in(0,.75,1.5,3) if q+d<b]
def crash(b,g=1):hitb(b,1.9*g);S_(b,crack(1.4),1.0*g);S_(b+.05,splash(1.3),.5*g);S_(b+.15,creak(1.0,70),.22*g)
war(2,8,.09);war(8,16,.07);war(24,48,.10);war(60,72,.12);war(72,96,.10);war(96,100.5,.12)
amb(0,108,.10,380);S_(0,sea(6),.10);S_(48*1.0,sea(7),.16);S_(100,sea(4.7),.18)
S_(-.1,splash(1.8),1.1);W(1.3,.7,500,3200,.40);crash(1.5,1.0);cheer(1.2,.14,1.7);sw(3,1.2)
for b in K(4,8):sw(b,1.1,.3);S_(b,crack(.35),.3)
S_(8.1,horn(2.0,82),.55);vol(9.5,.3);vol(10.25,.3);vol(11,.34);S_(10.2,horn(1.6,98),.35)
W(13.5,.45,500,4200,.55);vol(12.75,.25);W(14.9,.7,1800,500,.3);crash(15,1.0)
for b in K(16,24):sw(b,.9,.3*(-1)**int(b*4));S_(b,thud(),.35)
step(16,24,.34)
for b in np.arange(16.3,24,.5):S_(b,splash(.35),.16,.4*(-1)**int(b*2))
for b in np.arange(20,23.5,.44):W(b,.3,1200,3600,.16,.8,.5*(-1)**int(b*3));S_(b,metal(.3),.10)
W(23,.5,700,4400,.5);sw(23.9,1)
for b in(24,24.75,25.5,27):crash(b,1.0)
for b in K(28,32):sw(b,1.2,.3);S_(b,crack(.35),.35)
vol(29.5,.28);vol(31,.28);cheer(1.6,.16,29)
for a,b in((32,33.5),(35.2,36.75),(37.8,39)):W(a+.5,.6,400,3000,.4);crash(b,.95)
sw(35,1.2);sw(37.5,1.2)
for b in K(40,44):sw(b,1.2,.3);S_(b,crack(.35),.35)
S_(40,fire(3.0),.35)
for b in(44,44.75,45.5):W(b,.3,700,3000,.3);S_(b,crack(.6),.9);S_(b,thud(),.9)
S_(45.55,creak(1.0,45),.6);W(46.9,.9,1600,260,.4);crash(47,1.15)
S_(48,fire(7.0),.30);S_(48.3,creak(1.4,38),.18)
S_(52.0,horn(2.4,55),.8);rumble(51.5,54,.9);hitb(54,1.4);S_(54,crack(1.2),.8);S_(54.2,creak(1.1,40),.4);rumble(54,55.4,.9);hitb(55.4,1.5);S_(55.4,crack(1.2),.9)
S_(56.3,creak(.75,150),.30);S_(58,crack(.5),1.3);S_(58,metal(.2),.15);rumble(57.8,60,1.5)
crash(60,1.5);S_(60,boom(),1.0);S_(60.3,creak(1.6,32),.5);cheer(1.6,.2,60.8);sw(61.5,1.2);sw(63,1.3)
for b in K(64,72):sw(b,1.25,.3*(-1)**int(b));S_(b,crack(.35),.35)
S_(71.6,creak(1.0,40),.5);W(73.4,1.0,1700,240,.5);crash(73.5,1.45);cheer(1.4,.18,74)
step(76,78.1,.4);sw(76.75,1.2);sw(77.5,1.2);W(78.6,.6,400,3000,.4);crash(79,1.0);S_(79.2,horn(1.2,73),.4)
for b in K(80,88):W(b,.3,800,3600,.34);S_(b,metal(1.2),.62);S_(b,thud(),.7)
hitb(83,.8);hitb(87,1.8);W(87,.5,500,4200,.5);cheer(1.2,.16,87.3)
for b in(88.75,89.5,90.25,91):vol(b,.34)
S_(89.5,thud(),.7);W(91,.4,700,4400,.55);hitb(91.5,1.1);sw(91.5,1)
for b in(92.75,93.5,95):vol(b,.34)
cheer(2.2,.26,92.2);rumble(92.5,96,1.0)
for b in K(96,100):sw(b,1.3,.3);S_(b,crack(.35),.4);hitb(b,.5)
step(96,100.4,.3);W(100.9,1.0,300,2600,.5);vol(101.5,.28);vol(102.5,.28);W(102.9,.9,2200,300,.35);S_(103,splash(2.0),1.4);S_(103,boom(),.5)
for b in(104.75,105.5):vol(b,.3);S_(b,splash(.6),.4)
S_(106.3,splash(.5),.2);S_(106.9,splash(.5),.24);S_(107.4,splash(.6),.28);W(107.9,.8,250,1500,.3,.95)
fx[-int(.01*SR):]*=np.linspace(1,0,int(.01*SR))[:,None]
out=m+fx*.22;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.22).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.12*np.tanh((np.abs(out)-.8)/.12)),out)
wavfile.write('snd.wav',SR,(out*32767).astype(np.int16))
