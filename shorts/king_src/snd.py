import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
src=open('../music.py').read().split('\n')
sr,S0=wavfile.read('../ref4/full.wav');SR=sr;S0=S0.astype(float)/32768
import sys
n='k';BT=.59394;F=1995;D=F/30;N=int(round(D*SR))
# the music : source beats 31-75 , then 3-71 ; joined once, on a bar line
sp=lambda s:int(round((.02+BT*s)*SR))
x=int(.03*SR);J=int(round((.02+BT*44)*SR));m=np.zeros((N,2));a0=sp(31)-int(.02*SR);b0_=sp(3)-J
w=np.linspace(0,1,2*x)[:,None];A=S0[a0:a0+J+x].copy();A[-2*x:]*=np.cos(w*np.pi/2);m[:J+x]+=A
B=S0[b0_+J-x:b0_+N].copy();B[:2*x]*=np.sin(w*np.pi/2);m[J-x:J-x+len(B)]+=B
m=m*(10**(-13.5/20)/np.sqrt((m**2).mean()))*.84
f0=np.minimum(1,np.arange(N)/(.004*SR))*np.minimum(1,(N-np.arange(N))/(.12*SR));m=m*f0[:,None]
rng=np.random.default_rng(7);T=lambda s:np.arange(int(s*SR))/SR
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);lp=lambda x,a:sosfilt(butter(3,a,'low',fs=SR,output='sos'),x);hp=lambda x,a:sosfilt(butter(3,a,'high',fs=SR,output='sos'),x)
i=next(k for k,l in enumerate(src) if l.startswith('def metal'));j=next(k for k,l in enumerate(src) if l.startswith('big,mid,hi'));exec('\n'.join(src[i:j]))
fx=np.zeros((N,2));tb=lambda b:.02+BT*b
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
amb(0,112,.04,380)
hitb(0,1.6);S_(0,crack(1.2),.8);roar(.3,1.6,58,.42);step(0,5.8,.26);rumble(0,5,.5)
for b in(1.4,3,4.5):S_(b,thud(),.6);S_(b,crack(.3),.35);S_(b,metal(.2),.12)
for b in(7,9,11):
    vol(b,.34)
    for k in range(5):S_(b+.04*k,thud(),.3);S_(b+.05*k,crack(.15),.22)
    S_(b,metal(.3),.16)
W(13,.4,900,3200,.3);step(12.2,14,.3);hitb(14,1.9);S_(14,metal(1),.4);cheer(1.6,.16,14)
for b in(14.9,15.3,15.7):S_(b,thud(),.45)
step(15.4,18.5,.24);amb(15,33,.34,420);S_(15,fire(10),.22)
W(20,.5,900,3000,.3);W(20.6,1.0,500,2400,.34,.7);S_(20.7,thud(),.7);chain(20.4,21.3,.16);hitb(21.3,1.1);S_(21.5,creak(.5,90),.2)
for k in range(9):S_(21.8+k*.5,creak(.22,140),.10)
rumble(23.5,26,1.0);hitb(26,1.7);roar(25.9,1.7,52,.5);S_(26.05,crack(1.2),.9);W(27.6,.5,2600,600,.3);S_(28,thud(),.9);S_(28,boom(),.5);S_(28.2,creak(.5,80),.2)
step(30.4,34,.24)
for b in(32,34,38,40):W(b,.7,300,1400,.36,.6)
S_(36,metal(1.4),.75);S_(36,metal(1.0),.5);hitb(36,1.6);W(36.3,.6,900,300,.3)
for k in range(12):S_(36.6+k*.38,creak(.18,260),.09)
W(42,.35,900,4200,.36);S_(42,metal(1),.5);chain(42.1,42.9,.2);land(43,1.0)
step(43.4,46,.2);S_(45.7,thud(),.4);S_(45.9,thud(),.35);S_(49.5,thud(),.7);W(49.5,.3,700,2200,.24);S_(51.5,thud(),.25)
step(52.6,55.8,.22);rumble(53,56,1.5);roar(54.2,1.0,46,.18)
hitb(56,2.0);S_(56,crack(1.4),1.0);roar(56.2,1.7,55,.55);step(56,65.5,.34);rumble(56.5,65,.6)
for b in(57.3,58.2,59,59.8,60.6,61.4,62.2,63,63.8):S_(b,crack(.6),.45);S_(b,lp(boom(),170),.42)
for b in(59,61,63):S_(b,thud(),.9);S_(b,metal(.25),.16);roar(b-.5,.7,64,.30)
chain(65.5,66.1,.2);hitb(66.1,1.3);S_(66.1,metal(1.2),.55);S_(66,metal(.9),.4)
for k in range(6):S_(66.6+k*.5,metal(.3),.14);S_(66.6+k*.5,thud(),.3)
for k in range(8):S_(66.4+k*.5,creak(.25,70),.16)
roar(66.3,1.0,50,.35);jetf(67.1,70.6,.85);hitb(70.9,1.3);S_(70.9,metal(1.3),.6)
step(72.2,75.6,.28);S_(75.9,thud(),.5)
for b in(76,78,80,82):S_(b,boom(),.45);S_(b,creak(.6,48),.34);S_(b,lp(thud(),200),.6);cheer(.5,.12,b)
for b in(77,79,81,83):S_(b,thud(),.28)
hitb(80,1.0);roar(79.8,1.3,54,.28);rumble(80,86.5,.9)
S_(83.9,creak(.7,42),.4);hitb(84.9,1.5);cheer(1.4,.18,84.6)

for b in(82,83.2,84.6):S_(b,thud(),.7);S_(b,metal(.25),.14);roar(b-.5,.7,64,.3)
roar(85.6,1.0,56,.45);land(86.6,1.5);S_(86.7,crack(1.3),.8);W(87.9,.6,2600,500,.36)
S_(88,thud(),1.1);S_(88,boom(),.7);amb(87.4,93,.34,420);S_(87.5,fire(3.4),.22)
for b in(89,90,91):cheer(.4,.10,b);S_(b,creak(.3,90),.14)
step(91.8,94.6,.28);rumble(91.5,93.7,1.3);hitb(93.75,2.1);S_(93.75,crack(1.5),1.1);roar(94,2.3,48,.6)
for k in range(6):S_(95.1+k*.13,metal(.35),.20);S_(95.1+k*.13,thud(),.35)
S_(96.3,metal(.9),.22);S_(96.9,metal(.5),.12);jetf(96.9,101.2,1.0);rumble(97,101,.7)
for k in range(3):S_(101.6+k*.15,metal(.3),.16)
for b in(103.25,103.6,103.95):S_(b,metal(.35),.26);S_(b,thud(),.6)
W(105.6,1.4,400,2600,.42,.7);roar(104.6,.9,60,.35)
S_(106,metal(1.5),.7);hitb(106,2.0);W(106,.3,900,4600,.4);roar(106.2,1.4,44,.5)
hitb(108.5,2.0);S_(108.5,crack(1.4),.8);cheer(1.9,.24,108.8)
rumble(109.5,112,1.3);roar(110.4,.95,40,.55);jetf(111.2,112,.9)
fx*=f0[:,None]
out=m+fx*.30;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.30).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write(f'snd{n}.wav',SR,(out*32767).astype(np.int16))
