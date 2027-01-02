import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
src=open('../music.py').read().split('\n')
sr,m=wavfile.read('mus.wav');SR=sr;m=m.astype(float)/32768
import sys
n='f';BT=60/135;F=1975;D=F/30;N=int(round(D*SR));MB=1
a=int(round((.47+BT*MB-.05)*SR));m=m[a:a+N].copy();m=m*(10**(-13.5/20)/np.sqrt((m**2).mean()))*.84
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

amb(0,148,.05,420);S_(0,sea(65.5),.10)
jetf(0,8,.30);S_(0,fire(3.5),.18)
for b in(0,2,4,6):hitb(b,1.15);S_(b,crack(1),.4);W(b,.5,300,1500,.25,.9);cheer(1.1,.12,b+.2)
W(8,.5,600,2600,.28,.9);cheer(3.4,.15,8)
for b in(8,10,12,14):S_(b,lp(boom(),150),.5);S_(b+1,lp(thud(),150),.5)
S_(9,horn(3.0,82),.34);S_(12,horn(2.0,110),.24)
W(16,.5,600,2600,.28,.9)
for b in range(16,40,2):S_(b,lp(boom(),140),.35)
for b in(18,22):S_(b,splash(1.5),.34)
for b in range(16,33,2):S_(b,creak(.5,50),.12);S_(b+1,splash(.8),.14)
W(20,.3,900,2600,.2);S_(20,metal(1),.34)
W(24,.5,600,2600,.28,.9);cheer(3.4,.14,24)
vol(26,.3);vol(30,.3)
for b in(26,30):S_(b,thud(),.5);S_(b+.05,crack(.25),.3)
W(28,.7,300,1700,.35,.97);hitb(28,1.6);S_(28,crack(1.3),.8);S_(28.1,crack(1.0),.5);S_(28,splash(2),.5);S_(28.3,creak(.9,34),.3);cheer(1.6,.16,28.2)
W(32,.5,600,2600,.28,.9);S_(32,creak(1.2,70),.22);W(34.5,1.5,300,1500,.34,.55);S_(34,creak(.9,90),.16)
W(36.6,.4,900,2800,.3);W(38,.45,2600,400,.34,.97);land(38,1.1);S_(38,metal(1.1),.35);cheer(1.6,.16,38)
for b in(40,42,44,46,48,50,52,54):cut(b,.35*(-1)**(b//2));S_(b,boom(),.36);S_(b,metal(.9),.34);S_(b+.1,crack(.4),.28);W(b,.3,900,3800,.24,.9)
for b in range(41,56,2):S_(b,metal(.5),.20);S_(b,thud(),.35);W(b,.22,1200,3800,.14,.9)
cheer(7.2,.13,40)
W(56,.5,600,2600,.28,.9)
for b in range(56,65):
    if 58.2<b<60:continue
    S_(b,thud(),.45);S_(b+.5,hoof(1.1),.5);S_(b,crack(.2),.25);S_(b+.5,splash(.5),.14);S_(b+.25,metal(.35),.10)
W(59.1,.8,500,2400,.34,.5);S_(60,thud(),.6)
vol(58,.26);vol(60,.26);vol(62,.26);cheer(3.5,.13,56)
W(64,.6,2600,500,.3,.9)
for b in(64,66,68,70,72,74):S_(b,lp(boom(),130),.55);S_(b+1,lp(thud(),130),.45);S_(b,splash(1),.16)
S_(65,horn(2.6,82),.3);S_(70,horn(2.6,98),.34)
W(76,.5,600,2000,.2,.9)
for b in(78,80,82):vol(b,.30);S_(b,thud(),.6);S_(b+.06,crack(.2),.35);S_(b+.15,thud(),.4)
for b in(76,77,78,79,80,81,82,83):S_(b,lp(thud(),90),.7);S_(b+.35,lp(thud(),80),.45)
S_(84,creak(1.4,40),.2);S_(85,fire(4.2),.16)
for b in range(84,96):S_(b,lp(thud(),90),.75);S_(b+.35,lp(thud(),80),.5)
for b in(86,88,90,92,94):S_(b,metal(.35),.10);S_(b+.5,bp(nz(.05),1200,4200)*np.exp(-T(.05)*80),.2)
rum(88,95.9,.9)
W(88,.4,2600,600,.26,.9);cheer(1.9,.2,88);S_(88,horn(1.8,82),.22);W(92,.5,600,2000,.2,.9)
for b in(88,90):S_(b,boom(),.35);t_=T(3.2);S_(88.7,hp(nz(3.2),2600)*(t_/3.2)**2.4,.22)
hitb(96,1.9);S_(96,thunder(2.4),.8);roar(96,1.6,48,.4);jetf(96,112,.42);S_(96,fire(7),.2)
W(98,.4,600,2600,.24,.9)
for b in(98,100,102,104,106,108,110):hitb(b,1.25);S_(b,crack(1.1),.5);W(b,.45,300,1600,.26,.95);cheer(1.0,.14,b+.2)
W(112,.5,2600,600,.28,.9);S_(112,fire(3.5),.28);cheer(3.5,.24,112);S_(112,sea(3.5),.3)
for b in(114,116,118):hitb(b,1);S_(b,crack(1),.4)
for q in range(9):S_(113.9+q*.75,splash(1.2),.38,.5*(-1)**q)
W(120,.5,600,2600,.28,.9);S_(120,fire(5.3),.28)
for b in range(120,140,2):S_(b,lp(boom(),140),.4);S_(b+1,splash(.7),.12)
for b in(124,128):S_(b-1.7,creak(.75,45),.34);W(b,.6,800,200,.36,.96);land(b,1.1);S_(b,splash(2),.55)
W(132,.5,600,2000,.28,.9);S_(132,horn(3.0,62),.5);roar(133,1.0,44,.16)
vol(136,.34);cheer(3.4,.15,132);rum(134,139.9,1.0)
for b in(133,135,137,139):S_(b,thud(),.5)
W(140,.9,300,3200,.4,.98);hitb(140,2.0);S_(140,thunder(2.6),.9);S_(140.15,crack(1.3),.7);S_(140.5,boom(),.6);S_(141.2,boom(),.5);S_(142,boom(),.45);jetf(140,142,.45);S_(140,fire(3.4),.3)
S_(142.5,splash(2),.3);S_(143.5,creak(1.4,28),.28);S_(144.5,splash(2),.25)
fx*=f0[:,None]
out=m+fx*.36;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.36).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write(f'snd{n}.wav',SR,(out*32767).astype(np.int16))
