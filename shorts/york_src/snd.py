import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
src=open('../music.py').read().split('\n')
SR,m=wavfile.read('mus.wav');m=m.astype(float)/(32768 if m.dtype==np.int16 else 1)
BT=13/30;F=1872;N=int(round(F/30*SR));m=m[:N];assert len(m)==N,len(m)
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
war(0,16);war(24,36,.07);war(36,72,.08);war(72,112,.12);war(112,122,.07);war(122,136,.045);war(136,144,.10)
hitb(0,1.0);step(0,8,.2)
for b in range(0,8):sw(b,1,.3*(-1)**b)
for b in(4,5,6,7):vol(b+.5,.22)
W(9.2,.7,300,2600,.45,.8);W(10.5,.8,1800,400,.28);hitb(12,1.7)
for b in(12,13,14,15):sw(b,1.2,.3*(-1)**b);S_(b,crack(.3),.3)
for b in(16,17,18,19,20,21,22,23):S_(b-.15,hiss(.45),.30,.5*(-1)**b);S_(b,thud(),.45)
amb(16,24,.14,260)
step(24,28,.3);rumble(25,28,1.1)
for b in(24.5,25.5,26.5):vol(b,.22)
hitb(28,2.2);S_(28,crack(1.5),1.1);cheer(2,.2,28.3)
for b in(29,30,31):sw(b,1);S_(b,crack(.3),.25)
hooves(32,36,.32);S_(32,horn(1.9,82),.55);S_(33.5,neigh(.8),.16);vol(34,.3);vol(35,.34)
for b in(36,37,38,39):sw(b,1.1,.3*(-1)**b);S_(b+.5,creak(.3,120),.14)
hitb(39,.9)
W(42,.4,900,4200,.4);hitb(42,1.6);S_(42,crack(1.1),.8);S_(42.3,creak(1.0,60),.35)
step(42.5,52,.24);rumble(43,46,.6)
for b in range(44,52):sw(b,.9,.3*(-1)**b)
vol(46,.3);vol(48.5,.3)
for b in(53,54,55,56,57,58,59):sw(b,1.1,.3*(-1)**b);S_(b,thud(),.5)
S_(52,lp(nz(3.4),900)*np.minimum(1,(3.4-T(3.4))*3),.16);hitb(52,.8)
hooves(56,64,.30);S_(61,neigh(.9),.15);sw(60,1)
step(64,67.5,.3);rumble(64,67.8,.9);S_(67,metal(.8),.3)
hitb(68,1.9);S_(68,crack(1.2),.8);W(68,.3,900,4400,.4)
for b in(69,70,71):S_(b,boom(),.4);S_(b,hiss(.35),.3);cheer(.45,.14,b)
hitb(72,2.2);S_(72,crack(1.5),1.0);rumble(72,74,1.2)
for b in(72.5,73,73.4,73.8):S_(b,thud(),.8);S_(b,crack(.5),.4)
cheer(1.8,.3,74);
for b in(74.6,75,75.4,75.8):S_(b,thud(),.6)
for b in range(76,86):sw(b,1.1,.35*(-1)**b)
W(84,.5,700,3000,.3);S_(85,metal(1),.35)
W(87.2,.6,300,2800,.45);hooves(87,92,.26);sw(88.5,1);hitb(90,1.0)
hooves(91,100,.42);rumble(92,100,.9);S_(92,horn(1.6,98),.4);S_(95.5,neigh(.9),.16)
for b in(96,97,98,99):sw(b,1.1,.3*(-1)**b)
hitb(100,2.2);S_(100,crack(1.4),1.1);S_(100.1,neigh(.8),.16)
for b in(101,102,103):S_(b,thud(),.7);S_(b,crack(.3),.3)
vol(102,.34);hooves(104,106.8,.5);rumble(104,106.9,.9)
W(107,.6,500,4400,.5);hitb(107,2.1);S_(107,metal(1.2),.5)
for b in(108,108.35,109.1,109.6):S_(b,metal(.7),.28)
S_(108,thud(),.5);S_(110,boom(),.5);S_(110,horn(1.0,73),.35);vol(111,.34)
for b in range(112,122):S_(b,metal(.25),.26,.3*(-1)**b);S_(b,thud(),.8);S_(b,crack(.35),.5)
for b in(113.2,115,117,118.6):W(b,.5,2200,500,.24);vol(b,.2)
hitb(119,.9);hitb(120.5,1.0);W(121.8,.6,400,3000,.4);hitb(122,1.2)
for b in(123,124,125):W(b,.35,700,3600,.42);S_(b,metal(1.3),.55);hitb(b,.8);roar(b-.55,.45,70,.16)
W(126,.5,500,4200,.5);hitb(126,2.0)
for b in(128,129):W(b,.3,900,3800,.35);S_(b,metal(1.1),.5);S_(b,thud(),.6)
W(130,.55,400,4600,.55);hitb(130,2.2);S_(130,metal(1.2),.4);cheer(1.6,.18,130.3)
S_(132,metal(1.6),.45);S_(132,boom(),.55);cheer(1.7,.34,132.1)
W(135.9,.85,2400,350,.42,.95);hitb(136,1.6)
step(136,144,.2)
for b in range(137,144):sw(b,1,.3*(-1)**b)
fx[-int(.01*SR):]*=np.linspace(1,0,int(.01*SR))[:,None]
out=m+fx*.27;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.27).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.12*np.tanh((np.abs(out)-.8)/.12)),out)
wavfile.write('snd.wav',SR,(out*32767).astype(np.int16))
