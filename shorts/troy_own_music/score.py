# an original score for the Troy Short, written for its own beats (E minor, 84.4 bpm, 95 beats)
import numpy as np,mido,subprocess
from scipy.signal import fftconvolve,butter,sosfilt
from scipy.io import wavfile
SR=44100;BT=.7109;OFF=.05;F=2028;N=int(round(F/30*SR));X=N+SR*4;rng=np.random.default_rng(23)
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
lp=lambda x,a:sosfilt(butter(3,a,'low',fs=SR,output='sos'),x);hp=lambda x,a:sosfilt(butter(3,a,'high',fs=SR,output='sos'),x)
T=lambda s:np.arange(int(s*SR))/SR;src=open('../../music.py').read().split('\n')
i=next(k for k,l in enumerate(src) if l.startswith('def taiko'));j=next(k for k,l in enumerate(src) if l.startswith('big,mid,hi'));exec('\n'.join(src[i:j+1]))
stems={}
def stem(name,prog,notes):
    m=mido.MidiFile(ticks_per_beat=480);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.MetaMessage('set_tempo',tempo=int(round(BT*1e6))));t.append(mido.Message('program_change',program=prog));ev=[]
    for b,d,p,v in notes:ev+=[(b,1,p,int(max(1,min(127,v)))),(b+d,0,p,0)]
    ev.sort(key=lambda e:(e[0],e[1]));last=0
    for b,on,p,v in ev:
        k=int(round(b*480));t.append(mido.Message('note_on' if on else 'note_off',note=int(p),velocity=v,time=k-last));last=k
    t.append(mido.MetaMessage('end_of_track',time=1920));m.save(name+'.mid')
    subprocess.run(['fluidsynth','-ni','-q','-g','0.7','-R','0','-C','0','-r',str(SR),'-F',name+'.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',name+'.mid'],check=True,capture_output=True)
    _,a=wavfile.read(name+'.wav');a=a/32768;o=np.zeros((X,2));s=int(OFF*SR);n=min(len(a),X-s);o[s:s+n]=a[:n];stems[name]=o
Em=[52,55,59];C=[48,52,55];G=[43,47,50];Dd=[50,54,57];Am=[45,48,52];B7=[47,51,54];Fj=[53,57,60]
# one chord for every two beats
CH={};
def prog(b0,b1,seq,each=2):
    k=0;b=b0
    while b<b1:
        for x in range(each):CH[b+x]=seq[k%len(seq)]
        b+=each;k+=1
prog(0,8,[Em,C,Am,B7]);prog(8,16,[Em,Fj,Em,B7]);prog(16,18,[Em]);prog(18,25,[Em,Em,C,B7]);prog(25,34,[Em,Em,Am,C,B7],2);prog(34,39,[Em],5)
prog(39,53,[Em,C,Am,B7,Em,Am,B7]);prog(53,60,[Em,Fj,Em,Em,Fj,B7,B7],1);prog(60,63,[B7],3);prog(63,71,[Em,C,Am,B7]);prog(71,75,[C,B7]);prog(75,83,[Em,G,Dd,B7]);prog(83,89,[C,Dd,Em]);prog(89,96,[Em,C,Am,B7]);CH[94]=B7;CH[95]=B7
ch=lambda b:CH[min(95,int(b))]
hot=[(0,8,100),(8,16,86),(39,53,104),(53,60,92),(60,63,88),(63,71,108),(71,75,90),(75,83,112)]
# strings : a galloping figure, three notes up and a fall
ost=[]
for a,e,v in hot:
    b=a
    while b<e:
        c=ch(b);f=int(round((b%1)*4));p=[c[0],c[2],c[0]+12,c[1]+12][f] if int(b)%2==0 else [c[0]+12,c[1]+12,c[2],c[1]][f]
        ost+=[(b,.18,p+12,v*(1.15 if f==0 else .8)),(b,.18,p,v*(1.05 if f==0 else .7))];b+=.25
for b in np.arange(18,25,.5):c=ch(b);ost+=[(b,.2,c[int(b*2)%3]+12,62+5*(b-18)),(b,.2,c[0],60+5*(b-18))]
for b in np.arange(29,34,.5):c=ch(b);ost+=[(b,.3,c[0],84),(b,.3,c[0]+12,76)]
for b in np.arange(37,39,.25):ost.append((b,.16,[52,53,55,56,57,58,59,59][int((b-37)*4)]+12,60+30*(b-37)))
stem('ost',48,ost);stem('ost2',44,[(b,d,p,v*.8) for b,d,p,v in ost])
bass=[]
for a,e,v in hot+[(18,25,80),(29,34,92),(83,89,88)]:
    for b in range(a,e):r=ch(b)[0]-12;r=r if r<40 else r-12;bass+=[(b,.45,r,v),(b+.5,.2,r,v*.8),(b+.75,.2,r,v*.85)]
stem('cel',43,bass);stem('cel2',42,[(b,d,p+12,v*.8) for b,d,p,v in bass])
pad=[];cho=[]
for a,e,v,cv in[(0,8,70,92),(8,16,60,0),(25,34,44,0),(34,38.8,38,0),(39,53,74,80),(53,60,66,70),(60,63,76,90),(63,71,84,108),(71,75,70,80),(75,83,88,110),(83,89,90,112),(89,95,62,72)]:
    b=a
    while b<e:
        d=1 if 53<=b<60 or b>=93 else min(2,e-b);c=ch(b)
        for n in c:
            pad+=[(b,d*.98,n,v),(b,d*.98,n+12,v*.85)]
            if cv:cho.append((b,d*.97,n+12,cv))
        b+=d
stem('pad',49,pad);stem('choir',52,cho)
# the theme : a horn call that climbs a fifth and falls by step
th=[(0,1.5,64),(1.5,.5,71),(2,1,72),(3,1,71),(4,1.5,69),(5.5,.5,72),(6,1,71),(7,.5,66),(7.5,.5,63)]
th2=[(0,1,71),(1,.5,74),(1.5,.5,76),(2,1.5,74),(3.5,.5,71),(4,1,69),(5,.5,66),(5.5,.5,69),(6,2,71)]
mel=[(b,d,p,112) for b,d,p in th]+[(39+b,d,p,110) for b,d,p in th]+[(47,1.5,67,112),(48.5,.5,71,108),(49,1,72,114),(50,1,69,108),(51,1,66,112),(52,1,71,118)]
mel+=[(53,1,64,118),(54,1,65,118),(55,1,64,112),(56,1,71,120),(57.5,1,65,116),(58.5,1.4,63,122),(60,1,66,104),(61,1,69,112),(62,1,71,120)]
mel+=[(63+b,d,p+(0),122) for b,d,p in th]+[(71,2,72,110),(73,2,66,104)]+[(75+b,d,p,124) for b,d,p in th2]+[(83,2,72,112),(85,2,74,114),(87,2,76,118),(89,1.5,64,84),(90.5,.5,71,80),(91,2,67,84),(93,1,69,88),(94,1,63,92)]
stem('horn',60,[(b,d*.95,p-12,v) for b,d,p,v in mel]);stem('horn2',61,[(b,d*.95,p,v*.66) for b,d,p,v in mel])
stem('vln',48,[(b,d*.97,p+12,v*.8) for b,d,p,v in mel if b>=63])
low=[]
for b in[0,2,4,6,8,12,16,29,31,33,39,41,43,45,47,49,51,53,54,56,57.5,58.5,60,63,65,67,69,71,75,77,79,81,83,85,87,93]:r=CH[int(b)][0]-12;r=r if r<41 else r-12;low+=[(b,1.5,r,118),(b,1.5,r+12,108),(b,1.5,r+19,92)]
stem('brass',57,low);stem('tuba',58,low)
harp=[(25+k*.5,.5,p,70) for k,p in enumerate([64,71,76,71,64,71,76,79])]+[(34+k,1,p,62) for k,p in enumerate([64,67,71])]+[(89+k*.5,.5,p,74) for k,p in enumerate([64,71,76,79,72,76,79,76,69,72,76,72])]
stem('harp',46,harp)
dr=np.zeros((X,2));lo=np.zeros((X,2));fx=np.zeros((X,2))
def put(buf,b,x,g=1,pan=0):
    i=int(round((OFF+b*BT)*SR));
    if i<0:x=x[-i:];i=0
    x=x[:X-i];buf[i:i+len(x),0]+=x*g*(1-max(0,pan));buf[i:i+len(x),1]+=x*g*(1+min(0,pan))
cym=lambda d=2.4:hp(rng.normal(size=int(d*SR)),2600)*np.exp(-T(d)*2.1)
def war(a,e,g=1,sn=1):
    for b in range(a,e):
        put(dr,b,big,1.05*g);put(lo,b,sub(41 if b%2==0 else 46),.9*g);put(dr,b+.5,mid,.55*g,.35);put(dr,b+.75,mid,.70*g,-.35)
        if sn and b%2==1:put(dr,b,snare(),.85*g);put(dr,b,hi,.5*g)
        if b%4==3:
            for o in(.25,.5,.75,.875):put(dr,b+o,hi,.5*g,.5)
war(0,8);war(8,16,.85,0);war(39,53,1.05);war(60,63,.9);war(63,71,1.1);war(75,83,1.15)
for b in range(18,25):put(dr,b,big,.55+.05*(b-18));put(lo,b,sub(),.5);put(dr,b+.5,mid,.4,.3);put(dr,b+.25,hi,.22,-.4);put(dr,b+.75,hi,.26,.4)
for i,b in enumerate(np.arange(24,25,.125)):put(dr,b,mid,.2+.06*i)
for b in np.arange(25,29,1):put(lo,b,sub(48,.6),.55);put(lo,b+.28,sub(44,.5),.36)
for b in range(29,34):put(dr,b,big,1.0);put(lo,b,sub(40),.85);put(dr,b+.5,mid,.45)
for b in(34,35,36,37,38):put(lo,b,sub(48,.6),.55);put(lo,b+.28,sub(44,.5),.36)
for b in(53,54,56,57.5,58.5):put(dr,b,big,1.3);put(lo,b,boom(2.4),.8)
for b in(53.5,54.5,55,55.5,56.5,57,58,59,59.5):put(dr,b,mid,.55,.3)
for i,b in enumerate(np.arange(62,63,.125)):put(dr,b,hi,.3+.08*i,(-1)**i*.4)
for b in(71,71.5,72,73,74):put(dr,b,big,1.0);put(lo,b,sub(),.8)
for b in range(83,89,2):put(dr,b,big,1.2);put(lo,b,sub(38),1.0);put(dr,b+1,snare(),.9);put(dr,b+1.5,mid,.5);put(dr,b+1.75,mid,.55)
for b in(89,91,93):put(dr,b,big,.7);put(lo,b,sub(),.6)
for i,b in enumerate(np.arange(94,95,.125)):put(dr,b,mid,.15+.06*i,(-1)**i*.3)
for b in(0,39,47,63,71,75,83):put(fx,b,cym(),.20);put(lo,b,boom(3),.6)
def rise(b0,b1,g):
    d=(b1-b0)*BT;t=T(d);k=t/d;put(fx,b0,(hp(rng.normal(size=len(t)),1800)*.16+.14*np.sin(2*np.pi*np.cumsum(82.4*2**(2*k**2))/SR))*k**2.4*np.minimum(1,(1-k)*60),g)
rise(35.5,39,1.2);rise(61,63,.9);rise(73.5,75,.7);rise(93.2,95.09,.6)
t=T(3*BT);br=sum(2*((f*t*(1+dd))%1)-1 for f in(41.2,82.4,82.4,123.5) for dd in(.004,-.004));br=np.tanh(lp(br*.3,650)*1.6)*np.minimum(1,t*30)*np.exp(-t*.8)
for b in(39,63,71):put(fx,b,br,.45)
# mix
ir=rng.normal(size=(int(2.4*SR),2))*np.exp(-T(2.4)*3.1)[:,None];ir=np.stack([lp(hp(ir[:,i],200),5600) for i in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rev=lambda x,g:np.stack([fftconvolve(x[:,i],ir[:,i])[:len(x)] for i in(0,1)],1)*g
lv=dict(ost=1.0,ost2=.6,cel=1.1,cel2=.9,pad=.62,choir=.85,horn=1.15,horn2=.6,vln=.6,brass=.9,tuba=.75,harp=1.5)
o=sum(stems[k]*g for k,g in lv.items());rms=lambda x:np.sqrt((x**2).mean());q=lambda b:int((OFF+b*BT)*SR)
o*=.13/rms(o[q(39):q(53)]);tb=(np.arange(X)/SR-OFF)/BT;env=np.ones(X)
for a,e,_ in hot+[(29,34,0)]:
    m=(tb>=a)&(tb<e);env[m]*=1-.38*np.exp(-(tb[m]%1)*7)
o*=env[:,None];o=o+.9*np.stack([hp(o[:,i],1800) for i in(0,1)],1)
m=o*1.5+rev(o,.34)+dr*.27+rev(dr,.08)+lo*.19+fx*.7+rev(fx,.13)
m=m+.7*np.stack([hp(m[:,i],2600) for i in(0,1)],1)-.25*np.stack([lp(m[:,i],100) for i in(0,1)],1)
tail=m[N:N+SR*2].copy();m=m[:N];m[:len(tail)]+=tail*np.linspace(1,0,len(tail))[:,None]*.6
m=m/np.percentile(np.abs(m),99.7)*.86;m=np.tanh(m*1.12)/np.tanh(1.18);wavfile.write('score.wav',SR,(np.clip(m,-.98,.98)*.92*32767).astype(np.int16));print(len(m)/SR,20*np.log10(rms(m)))

bad=[]
for b,d,p,v in mel:
    for x in np.arange(b,b+d,.5):
        c={n%12 for n in ch(x)}
        if d>=1 and any((p-n)%12 in(1,11) for n in c) and p%12 not in c:bad.append((b,d,p))
print('clashes',sorted(set(bad)))
