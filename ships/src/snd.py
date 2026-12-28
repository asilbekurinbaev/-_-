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
put(tb(0),boom(),.42);put(tb(0),crack(),.45);put(tb(0),thud(),.5)
for b in(1,2,3):put(tb(b),thud(),.45);put(tb(b),crack(.4),.28)
put(tb(1)-.05,whoosh(.35,900,4000,.3),.3,.3);put(tb(.2),creak(1.2,38),.10);put(tb(2.2),creak(1.4,31),.09,-.3)
for bi in(6,7,8,9,10.6,11.5,12,12.5):put(tb(bi)-.95,boom(1.4),.10,.6);put(tb(bi)-.6,whoosh(.6,1800,500,.9),.10,.4);put(tb(bi),splash(1.5),.22 if bi!=11.5 else .4)
for k in range(12):put(tb(5.5)+k*.42,lp(splash(.7),900),.07,rng.random()-.5)
put(tb(10.02),boom(),.36,-.3);put(tb(10.02),crack(.8),.42,-.3);t=T(3.4);put(tb(10.02),fire(3.4)*np.exp(-t*.5),.22,-.4)
put(tb(13),boom(),.5);put(tb(13),crack(1),.5);put(tb(13),splash(1.8),.4)
for k in range(9):put(tb(13)+k*.05,metal(1),.14*(.8**k),.3*(-1)**k)
for b in(16,17,18,19,20):put(tb(b)-.12,whoosh(.25,900,4000,.4),.22,.2);put(tb(b),metal(1),.26);put(tb(b),thud(),.28)
t=T(5);put(tb(15.6),fire(5),.10,.3);put(tb(21)-.5,whoosh(.5,1800,500,.9),.2);put(tb(21),boom(),.42);put(tb(21),crack(.8),.4);put(tb(22.33),splash(1.8),.4)
for k in range(9):put(tb(23)+k*.5,lp(splash(1),700),.06,rng.random()-.5)
for b in(30,31,32,33):put(tb(b),crack(.4),.42);put(tb(b),thud(),.4);put(tb(b)+.45,creak(.6,44),.10,.4)
for b in(33.5,34.2,37,38,39,40):put(tb(b),creak(.7,30+rng.random()*12),.13,rng.random()-.5);put(tb(b),thud(),.2)
put(tb(35),crack(.5),.5);put(tb(35),whoosh(.4,900,4000,.3),.3,.3);put(tb(35.1),creak(.6,60),.16);put(tb(36),thud(),.6);put(tb(36),crack(.7),.5);put(tb(36),boom(),.25)
for k in range(5):put(tb(41)+k*.55,lp(splash(1),600),.04,rng.random()-.5)
for i,b in enumerate((45,46,47,48)):put(tb(b),splash(2),.5 if i==0 else .34,(-1)**i*.3);put(tb(b),boom(),.4 if i==0 else .2);put(tb(b),thud(),.35)
for b in(49,50,51,52,53):put(tb(b),boom(),.30,.2);put(tb(b),crack(.6),.28,.2);put(tb(b)+.35,boom(1.2),.16,-.4);put(tb(b)+.35,crack(.5),.16,-.4)
for b in(56,58):put(tb(b),boom(),.4);put(tb(b),crack(.8),.34)
put(tb(59.5),boom(),.5);put(tb(59.5),crack(.9),.42);put(tb(60),boom(),.55);put(tb(60),crack(1),.5)
for k in range(22):put(tb(60)+.15+k*.09+rng.random()*.06,thud(),.32*(.92**k),rng.random()-.5)
for b in(62,63,64,65):put(tb(b)-.12,whoosh(.25,900,4000,.4),.22,.2);put(tb(b),metal(1),.24);put(tb(b),thud(),.32)
put(tb(72.4),whoosh(.6,900,3000,.5),.12);out=m+fx*.6;pk=np.abs(out).max();print('music rms',20*np.log10(m.std()),'fx rms',20*np.log10((fx*.6).std()),'peak',pk)
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out)
wavfile.write('snd.wav',SR,(out*32767).astype(np.int16))
