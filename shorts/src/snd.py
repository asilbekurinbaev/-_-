import numpy as np
from scipy.signal import butter,sosfilt
from scipy.io import wavfile
src=open('../music.py').read().split('\n')
sr,m=wavfile.read('../ref/full.wav');SR=sr;m=m.astype(float)/32768
import sys
n=int(sys.argv[1]);BT=.7109;B={1:36,2:44,3:44,4:36}[n];D={1:768,2:940,3:940,4:768}[n]/30;N=int(round(D*SR))
def seg(mb,d):
    a=int(round((.105+BT*mb-.05)*SR));x=m[max(0,a):a+int(d*SR)];return np.pad(x,((max(0,int(d*SR)-len(x)),0) if a<0 else (0,int(d*SR)-len(x)),(0,0)))
if n in(2,3):m=seg(13,D+.01)[:N]
else:
    cut_=int((BT*12+.05-.03)*SR);x=seg(1,D+1)[:N];y=seg(31-12,D+1)[:N];w=np.clip((np.arange(N)-cut_)/(.03*SR),0,1)[:,None];m=x*np.cos(w*np.pi/2)+y*np.sin(w*np.pi/2)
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
if n==1:
    land(0,1.0);S_(0,crack(.9),.5);cheer(2.6,.10,0);sl([1,3]);land(1,.5);S_(2,boom(),.5);S_(2,crack(.6),.4);roar(1.6,1.0,58,.22)
    amb(4,12,.05);
    for b in(4,5,6,7):S_(b,thud(),.42);S_(b,lp(boom(),140),.4)
    roar(5.2,1.5,55,.26);cheer(1.6,.07,6.4);step(8,10,.16);
    for b in(10.3,10.9,11):S_(b,metal(.25) if b<11 else thud(),.14)
    W(11,.35,400,2200,.2);W(12,.6,200,1600,.34);S_(12,boom(),.5);land(13,.9);S_(13,crack(.9),.5);roar(12.2,1.0,52,.2)
    for b in(14,15):W(b,.4,250,1800,.3);S_(b,thud(),.5)
    land(16,.9);S_(16,metal(1),.3);S_(17,thud(),.5);W(18,.35,400,2400,.28);S_(18,thud(),.6);land(19,.9);S_(19,crack(.8),.5)
    amb(20,26,.06,200);S_(20.9,hoof(1),.3);W(21,.3,900,3000,.12)
    for k,b in enumerate((22,22.5,23,23.4,23.75,24)):W(b,.36,350+60*k,1500+260*k,.20+.02*k,.7,.4*(-1)**k)
    rum(24,26,.9);S_(24,crack(.3),.35);W(26,1.2,500,3200,.3,.97)
    land(26,1.1);S_(26,crack(1.1),.7);S_(26,metal(.8),.25);roar(26.3,1.4,48,.26);S_(27,thud(),.6);S_(28,creak(.7,30),.16);W(29,.9,120,900,.4);land(29,1.2);S_(29,crack(1.2),.6);S_(29,thunder(),.5)
    cheer(2.8,.15,30);S_(30,boom(),.5)
    for b in(31,32,33):S_(b,lp(boom(),140),.5);S_(b,thud(),.5)
    for b in(34,35,35.5):S_(b,boom(),.55);S_(b,thud(),.7)
    roar(34,1.3,50,.28);rum(33,35.9,.7)
if n==2:
    jetf(0,3.5,.30);S_(0,boom(),.7);S_(0,fire(2.4),.3);cheer(2.3,.10,.4)
    for b in(1,2,3):land(b,.65);S_(b,crack(.9),.4);S_(b+.2,splash(1.2),.25)
    W(3.5,.5,300,1800,.3);S_(3.5,sea(12.4),.16);S_(3.6,horn(2.4,87),.2);S_(5.6,horn(1.8,110),.16)
    for b in range(4,11):S_(b,lp(thud(),220),.34);S_(b+.1,splash(.6),.10)
    S_(8,thunder(1.4),.3);S_(8.4,creak(.8,32),.14);S_(9.6,creak(.8,36),.12);W(11,.5,300,1700,.3)
    S_(11,boom(),.5);sl(range(12,21));cheer(3.0,.08,12);cheer(3.0,.08,16)
    for b in(13,15,18):S_(b+.35,splash(1.1),.3,.4*(-1)**b)
    for b in(12.5,14.5,17.5,19.5):arrow(b,.13,.5*(rng.random()-.5))
    amb(21,26,.06,200);S_(21,sea(7.6),.15);S_(21.3,creak(.9,30),.16);S_(23.2,creak(.9,34),.14);S_(25,creak(.8,28),.14)
    for b in(22,23,24,25):S_(b,lp(thud(),150),.5);S_(b+.24,lp(thud(),150),.3)
    for b in(26,27,28,29,30,31):S_(b,lp(thud(),150),.5);S_(b+.22,lp(thud(),150),.3)
    S_(26.5,creak(.9,44),.16);S_(27.5,fire(3.1),.16);S_(29.5,hiss(1.5),.14);rum(28.5,31.95,1.1);W(32,.6,300,2400,.3,.97)
    land(32,1.2);jetf(32,41,.34);S_(32,thunder(),.5)
    for b in range(33,38):land(b,.75);S_(b,crack(1),.45);S_(b+.3,splash(1.3),.28,.5*(-1)**b);S_(b,fire(.7),.35)
    cheer(4.2,.12,33)
    for b in(38,39,40):S_(b,splash(1.5),.45);S_(b+.1,hiss(.9),.2)
    S_(41,boom(),.5);S_(41,fire(2.1),.28);S_(41,sea(2.1),.2);S_(42,lp(boom(),140),.4);S_(43,lp(boom(),140),.4)
if n==3:
    S_(0,boom(),.6);W(1.2,1.2,250,1900,.34,.5);S_(0,creak(.7,46),.22)
    for b in(.6,1.3,1.8,2.4):S_(b,crack(.35),.18,.5*(rng.random()-.5))
    S_(2,thud(),.7);S_(2,crack(.7),.45);W(3,.7,300,2000,.34,.95);S_(3,creak(.5,58),.35);S_(3,boom(),.7);S_(3,thud(),.8)
    S_(4,crack(.8),.5);S_(4,boom(),.5);sl(range(4,9));cheer(3.0,.11,4)
    amb(8.3,16,.04)
    b=8.5
    while b<12:S_(b,thud(),.42);S_(b,metal(.2),.06);b+=.5
    S_(8.6,horn(1.8,98),.2);S_(12,boom(),.45);S_(12.3,horn(1.4,87),.10);W(12.2,.8,150,900,.16,.5);rum(13,15,.25)
    sl([16,17,18]);
    for b in(16,17,18):S_(b,crack(.5),.4)
    for b in(19,20):S_(b,creak(.6,50),.28);S_(b,thud(),.4)
    amb(21,26,.05,200)
    for b in(21.5,22,22.5,23,23.5):S_(b,thud(),.26);S_(b,creak(.3,44),.13)
    S_(23.75,crack(.5),.4);W(24,.5,300,1800,.34,.95);S_(24,creak(.5,60),.34);S_(24,boom(),.55);S_(24,thud(),.6);S_(24.4,crack(.6),.16);S_(25,crack(.4),.09)
    S_(26,fire(4.2),.10)
    for b in range(26,32):S_(b,lp(thud(),150),.48);S_(b+.22,lp(thud(),150),.3)
    for b in(27.3,28.1,28.9,29.7,30.4):S_(b,hoof(.5),.12)
    rum(29,31.95,1.0);S_(31.5,metal(.5),.18);W(32,.6,300,2600,.32,.97)
    land(32,1.15);cheer(5.6,.17,32);sl(range(32,40));S_(32,fire(5.6),.2)
    for b in(33,34,36,38):S_(b,boom(),.5);S_(b,crack(.8),.35)
    S_(39,boom(),.6);land(40,.7);cheer(2.9,.20,40);S_(40.1,horn(2.2,98),.2)
    for b in(41,42,43):S_(b,boom(),.42);S_(b,metal(.5),.12)
if n==4:
    land(0,1.15);S_(0,crack(1.1),.7);S_(.2,creak(.8,40),.24);W(1,.55,300,1800,.3,.95);land(1,.7);sl([2,3]);S_(2,crack(.5),.3);S_(3,boom(),.5);cheer(2.6,.13,.8);S_(3.5,thud(),.4)
    amb(4,12,.05);S_(4,horn(1.6,98),.2);cheer(2.6,.08,4)
    for b in(5,6,7,7.5):W(b,.8,900,260,.26,.97);land(b,.75 if b<7.5 else .45);S_(b,crack(.9),.45)
    for b in(4.3,4.7,5.3,5.7,6.3,6.6):arrow(b+.9,.09,.8*(rng.random()-.5))
    W(8,.5,300,1500,.25);S_(8,boom(),.45);S_(8,sea(2.8),.14);S_(8.6,creak(1.1,26),.15);S_(10.3,creak(1.0,30),.13);S_(10,lp(boom(),140),.3)
    S_(12,boom(),.5);cheer(2.9,.17,12)
    for b in(12,13,14,15):S_(b,thud(),.7);S_(b,creak(.7,30),.26);S_(b,lp(boom(),160),.4)
    amb(16,20,.05,200);S_(16.2,creak(.6,26),.15)
    for b in(17,19):W(b,.2,900,4000,.25,.9);S_(b,thud(),.9);S_(b,crack(.6),.6);S_(b,metal(.8),.28);S_(b+.15,creak(.4,60),.16)
    for b in(16,16.5,17.7,18.2,18.7,19.6):S_(b,lp(thud(),150),.5);S_(b+.2,lp(thud(),150),.3)
    amb(20,26,.045,220);S_(20,creak(.9,34),.18);S_(20.7,creak(1.0,52),.10);S_(22.4,hoof(.8),.22);S_(23.3,creak(.9,30),.22);S_(24.1,thud(),.3);S_(24.85,thud(),.8);S_(24.85,boom(),.4)
    S_(25,creak(.68,22),.34);rum(24.6,25.95,1.1);W(26,.6,300,2400,.3,.97)
    land(26,1.2);S_(26,crack(1.2),.7);S_(26,fire(4.2),.24);cheer(4.2,.19,26);sl(range(27,32));step(26,32,.14)
    for b in(28,30):S_(b,boom(),.55);S_(b,crack(.7),.4)
    land(32,.7);S_(32,fire(2.8),.42);S_(32,thunder(),.4);cheer(2.4,.08,32)
    for b in(33,34,35):S_(b,boom(),.45);S_(b,crack(.7),.3)
fx*=f0[:,None]
out=m+fx*.48;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.48).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write(f'snd{n}.wav',SR,(out*32767).astype(np.int16))
