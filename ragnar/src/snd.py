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
S_(0,sea(4.2),.20);S_(0,rainb(3.9),.035);S_(0,thunder(),.35);S_(-.05,whoosh(1.3,300,1700,.45),.34);S_(0,splash(1),.28)
for b in(.3,.7,1.1,1.5):arrow(b,.10,.6*(rng.random()-.5))
S_(1,splash(1.3),.55);S_(1,crack(.8),.40);S_(1,boom(),.42);land(2,.95);cheer(1.3,.09,2);sl([3,4]);land(5,.5);cut(5,.3)
S_(5.5,sea(5.0),.30);S_(5.5,rainb(4.8),.055)
for b in(6,8):S_(b,thunder(),.45);S_(b,crack(.4),.22)
for b in(7,9):S_(b,splash(1.2),.42)
for b in(5.9,7.4,8.6):S_(b,creak(.9,34),.13)
rum(8.6,10.02,1.0);S_(9.2,whoosh(.65,150,1100,.8),.40);land(10.02,.8);S_(10.02,splash(1.6),.8);S_(10.1,creak(.6,30),.2);S_(10.5,whoosh(.55,150,1300,.85),.45);land(11.2,.95);S_(11.2,crack(1),.6);S_(11.2,splash(1.8),1.0)
S_(12.1,splash(1),.35);S_(12.3,lp(sea(1.1),300),.3)
S_(12.2,sea(6.8),.14);S_(13,rainb(6),.028)
S_(13,boom(),.5);sl(range(13,20))
for b in(13,14,15,16):S_(b,splash(.8),.32,.2*(-1)**b)
cheer(2.0,.08,17)
S_(20.3,whoosh(.65,500,2400,.75),.32);S_(21,thud(),.6);S_(21,crack(.35),.25)
for b in(21.2,21.5,21.75):S_(b,creak(.35,48),.16)
S_(22,boom(),.62);S_(22,thud(),.8);cheer(1.2,.13,22)
for b in range(23,29):S_(b-.45,whoosh(.42,500,2600,.75),.26,.4*(-1)**b);S_(b,metal(1),.33);S_(b,thud(),.45);S_(b,crack(.3),.16)
b=22.4
while b<28.3:S_(b,metal(.25),.045*(.6+.8*rng.random()),.6*(rng.random()-.5));b+=.19
S_(28.7,boom(),.55);S_(28.7,crack(.6),.5);S_(28.75,whoosh(.88,1800,250,.8),.36);land(30,.95);cheer(1.5,.05,29)
b=29.4
while b<42:S_(b,hiss(.25+.35*rng.random()),.035+.03*rng.random(),1.4*(rng.random()-.5));b+=.33
S_(30.6,fire(5.2),.26)
for b in range(31,39):S_(b-.3,hiss(.3),.16,.3*(-1)**b);S_(b-.12,whoosh(.32,250,1600,.4),.30);S_(b,thud(),.42);S_(b,lp(crack(.3),2200),.28)
rum(34.3,36,.9);S_(35.3,hiss(.6),.30);S_(36,boom(),.62);S_(36,fire(.7),.5);S_(37.5,hiss(.5),.28);S_(38,boom(),.55);S_(38,hiss(1.3),.16)
for b in(39.2,40.2,41.2):S_(b,lp(boom(),130),.28)
for b in(39.7,40.5,41.3,42.0):S_(b,lp(thud(),150),.42);S_(b+.22,lp(thud(),150),.28)
S_(42.3,sea(1.9),.18);S_(43,thunder(),.55);S_(44,thunder(),.7);S_(43,boom(),.30);S_(44,boom(),.42);S_(43.0,horn(1.9,87),.17);S_(44.0,horn(1.5,110),.17);rum(42.8,45,1.2)
land(45,1.0);S_(45,crack(1),.5);S_(45,splash(1.6),.8);cheer(4.6,.17,45)
for b,p in((45.55,.5),(46.05,-.5),(46.5,.7),(47,-.7)):S_(b,splash(1.2),.42,p);S_(b,crack(.6),.30,p);S_(b,thud(),.45,p)
sl([48,49,50]);S_(48,boom(),.6);S_(48,crack(.7),.45)
for b in(48.5,49.5,50.5):cut(b,.4)
step(47.5,50.9,.16)
for b in(51,52):S_(b,boom(),.6);S_(b,crack(.7),.5);S_(b,thud(),.8);S_(b+.1,creak(.5,36),.2)
S_(52.4,whoosh(.4,200,1300,.85),.3);land(53,1.0);S_(53,crack(1.2),.7);cheer(1.4,.17,53);S_(53,fire(1),.3)
S_(54.3,lp(nz(4.0),260)*np.minimum(1,np.minimum(T(4.0)*2,(4.0-T(4.0))*2)),.05)
S_(56.9,paper(.6,1),.18)
S_(60,boom(),.5);cheer(1.7,.24,60);S_(60,metal(.6),.12);S_(60.02,horn(1.6,98),.12)
for b in(62.3,62.9,63.5):S_(b,lp(thud(),260),.30)
S_(63.7,whoosh(.3,600,3000,.85),.32);S_(64,boom(),.5);S_(64,metal(1),.42);S_(64,crack(.5),.35)
S_(65.15,metal(.9),.34)
for k in range(5):S_(65.45+k*.16,metal(.3),.12*(.62**k),.2)
S_(65.5,hiss(.6),.10)
S_(65.7,whoosh(.6,400,2400,.5),.24);cheer(4.0,.13,66);S_(66,fire(4.2),.22);step(66,72,.16);sl([69,70,71,72]);S_(69,boom(),.4)
for b in(69.5,70.5,71.5):cut(b,-.3)
S_(72,thunder(),.4);S_(72,sea(2.8),.26);S_(72,rainb(2.7),.045)
for b in(73,74,75):S_(b,splash(1.3),.48);S_(b,thunder(1.4),.32);S_(b,creak(.4,34),.10)
out=m+fx*.48;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.48).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write('snd.wav',SR,(out*32767).astype(np.int16))
