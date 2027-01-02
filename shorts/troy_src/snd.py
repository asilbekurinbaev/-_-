import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
src=open('../music.py').read().split('\n')
sr,m=wavfile.read('../ref/full.wav');SR=sr;m=m.astype(float)/32768
import sys
n=4;BT=.7109;F=2028;D=F/30;N=int(round(D*SR))
def seg(mb,d):
    a=int(round((.105+BT*mb-.05)*SR));x=m[max(0,a):a+int(d*SR)];return np.pad(x,((max(0,int(d*SR)-len(x)),0) if a<0 else (0,int(d*SR)-len(x)),(0,0)))
MP=[(0,8,44),(8,34,13),(34,39,39),(39,71,44),(71,95.2,48)]
m0=m;m=np.zeros((N,2));FD=.03
for i,(a,b,mb) in enumerate(MP):
    s=.05+BT*a;e=.05+BT*b;i0=int(round((s-FD)*SR)) if i else 0;i1=min(N,int(round((e if i<len(MP)-1 else D)*SR)))
    j0=int(round((.105+BT*mb)*SR))-int(round(s*SR))+i0;idx=np.arange(i0,i1)+(j0-i0);x=np.where(((idx>=0)&(idx<len(m0)))[:,None],m0[np.clip(idx,0,len(m0)-1)],0.)
    w=np.ones(len(x));f=int(FD*SR)
    if i:w[:f]=np.sin(np.linspace(0,np.pi/2,f))
    if i<len(MP)-1:w[-f:]=np.cos(np.linspace(0,np.pi/2,f))
    m[i0:i1]+=x*w[:,None]
f0=np.minimum(1,np.arange(N)/(.008*SR))*np.minimum(1,(N-np.arange(N))/(.10*SR));m=m*f0[:,None]
rng=np.random.default_rng(7);T=lambda s:np.arange(int(s*SR))/SR
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);lp=lambda x,a:sosfilt(butter(3,a,'low',fs=SR,output='sos'),x);hp=lambda x,a:sosfilt(butter(3,a,'high',fs=SR,output='sos'),x)
i=next(k for k,l in enumerate(src) if l.startswith('def metal'));j=next(k for k,l in enumerate(src) if l.startswith('big,mid,hi'));exec('\n'.join(src[i:j]))
fx=np.zeros((N,2));tb=lambda b:.05+.7109*b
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

def amb(b0,b1,g,f=300):
    d=(b1-b0)*BT;t=T(d);S_(b0,lp(nz(d),f)*np.minimum(1,np.minimum(t*4,(d-t)*4)),g)
def W(b,d,a,c,g,q=.85,p=0):S_(b-d*q/BT,whoosh(d,a,c,q),g,p)
def jetf(b0,b1,g):
    d=(b1-b0)*BT;t=T(d);S_(b0,(bp(nz(d),120,1400)*1.1+lp(nz(d),130)*1.6)*np.minimum(1,t*25)*np.minimum(1,(d-t)*8)*(.8+.2*np.sin(2*np.pi*11*t)),g)
def roar(b,d=1.3,f=62,g=.3):
    t=T(d);fr=f*(1+.35*np.sin(np.pi*t/d));x=np.sign(np.sin(2*np.pi*np.cumsum(fr*(1+.03*np.sin(2*np.pi*23*t)))/SR));S_(b,(bp(x,90,900)+bp(x*rng.random(len(t)),300,1800)*.7)*np.sin(np.pi*t/d)**.5,g)

for b in(0,1,2,3):S_(b,boom(),.55);S_(b,crack(.6),.35);S_(b,thud(),.5)
S_(0,fire(5.6),.34);cheer(5.4,.17,0);S_(.1,creak(1.0,40),.2);rum(0,4,.5);W(4,.6,300,2400,.3,.95)
land(5,1.0);sl([6,7])
cheer(2.9,.12,8);S_(8,horn(1.8,98),.2);step(8,12,.2)
for b in(8.5,9,9.5,10,10.5,11,11.5):W(b,.9,900,260,.26,.97);land(b,.55);S_(b,crack(.9),.35)
step(12,16,.10);cheer(4.2,.08,12)
for b in(13,14,15):W(b,.5,900,260,.22,.97);S_(b,thud(),.7);S_(b,crack(.6),.45)
cut(16);cut(16.1);S_(16.5,thud(),1.0);S_(16.5,boom(),.5);S_(16.5,creak(.9,34),.3);S_(16.7,neigh(.01),.0);S_(16.6,whoosh(1.0,1800,260,.5),.34);cheer(1.4,.1,16.4)
for b in range(18,22):S_(b,thud(),.8);S_(b,lp(boom(),160),.5);S_(b,crack(.5),.25)
b=18.25
while b<22:S_(b,thud(),.20);S_(b,hoof(.8),.2);b+=.25
amb(18,25,.05);W(23.9,.75,700,3200,.34,.98);S_(24,thud(),1.0);S_(24,crack(.9),.6);S_(24.05,creak(.7,60),.25);S_(24,lp(boom(),140),.5)
amb(25,29,.05,200);S_(25.2,creak(.6,26),.15)
for b in(26,28):W(b,.2,900,4000,.25,.9);S_(b,thud(),.9);S_(b,crack(.6),.6);S_(b,metal(.8),.28);S_(b+.15,creak(.4,60),.16)
for b in(25,25.5,26.7,27.2,27.7,28.6):S_(b,lp(thud(),150),.5);S_(b+.2,lp(thud(),150),.3)
cheer(3.5,.15,29)
for b in range(29,34):S_(b,thud(),.7);S_(b,creak(.6,30),.26);S_(b,lp(boom(),160),.4)
amb(34,39,.05,220);S_(34,creak(.9,34),.16);S_(34.7,creak(1.0,52),.10);S_(36.4,hoof(.8),.22);S_(37.1,creak(.7,30),.22);S_(37.85,thud(),.8);S_(37.85,boom(),.4);rum(37.4,38.95,1.1);W(39,.6,300,2400,.32,.97)
land(39,1.2);S_(39,crack(1.2),.7);cheer(5.6,.18,39);sl(range(40,47));step(39,47,.13)
for b in(40,42,44,46):S_(b,boom(),.45)
S_(39,fire(5.6),.16);S_(47,fire(4.2),.18);step(47,53,.3);vol(47.5,.08);vol(49.5,.08);vol(51,.08)
for b in(47.25,48.25,49.25,50.25,51.25,52.25):cut(b,.2);S_(b,crack(.4),.25)
S_(50.3,creak(1.0,24),.3);rum(50.2,51.7,.9);land(51.72,.9)
land(53,.8);W(54,.35,900,240,.34,.95);land(54,1.1);W(55,.3,1400,500,.34,.8);W(56,.25,900,300,.25,.8);S_(56,metal(1.2),.5);S_(56,boom(),.5);land(57.5,1.0);W(58.5,.5,700,3600,.34,.97);cut(58.5);S_(58.5,boom(),.7);S_(58.5,metal(1.3),.4);S_(58.6,horn(.8,62),.24);land(59.2,1.15)
cheer(4.2,.17,60);step(60,63,.22);rum(60.5,62.95,.9);S_(62.5,fire(.6),.3);W(63,.6,300,2400,.3,.97)
S_(63,fire(8.5),.36);cheer(5.7,.15,63);rum(63,71,.55);S_(63,creak(1.0,40),.2);S_(67,creak(1.0,34),.2)
for b in range(63,71):S_(b,boom(),.55);S_(b,crack(.7),.4);S_(b,thud(),.6);S_(b+.5,thud(),.35)
W(71,.6,300,2600,.36,.98);land(71,1.3);S_(71,crack(1.3),.8);S_(71,thunder(),.5)
for b in(71.5,71.9,72.2,72.5,72.9,73.3):S_(b,thud(),.7);S_(b,crack(.6),.3)
S_(73,boom(),.5);S_(73.6,metal(.8),.14)
S_(75,fire(5.7),.18);cheer(5.6,.16,75);step(75,83,.12);sl(range(76,83))
for b in(76.5,77.5,78.5,79.5,80.5,81.5):S_(b,metal(.5),.14);S_(b,thud(),.3)
for b in(76,79,82):S_(b,boom(),.5)
S_(83,fire(4.2),.3);cheer(4.2,.13,83)
for b in range(84,89):S_(b,boom(),.42);S_(b,crack(.9),.25)
S_(89,fire(4.4),.26);S_(91.7,creak(1.0,24),.34);rum(91.5,92.95,.9);land(93,1.2);S_(93,crack(1.2),.5)
b=89
while b<94.3:S_(b,hoof(.7),.16);b+=1
W(95.15,.5,300,2400,.25,.97)
fx*=f0[:,None]
out=m+fx*.48;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.48).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write(f'snd{n}.wav',SR,(out*32767).astype(np.int16))
