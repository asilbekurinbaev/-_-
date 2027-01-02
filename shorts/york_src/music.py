import numpy as np,mido,subprocess,os
from scipy.signal import fftconvolve,butter,sosfilt
from scipy.io import wavfile
SR=44100;BPM=84.375;B=60/BPM;TOT=72*B;N=int(round(TOT*SR));rng=np.random.default_rng(7)
os.makedirs('mus',exist_ok=True)
def bp(x,a,b):return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a):return sosfilt(butter(3,a,'low',fs=SR,output='sos'),x)
def hp(x,a):return sosfilt(butter(3,a,'high',fs=SR,output='sos'),x)
stems={}
def stem(name,prog,notes,bank=0):  # notes: (beat,dur,pitch,vel)
    m=mido.MidiFile(ticks_per_beat=480);t=mido.MidiTrack();m.tracks.append(t);t.append(mido.MetaMessage('set_tempo',tempo=int(round(B*1e6))));t.append(mido.Message('program_change',program=prog))
    ev=[]
    for b,d,p,v in notes:ev+= [(b,1,p,int(min(127,v))),(b+d,0,p,0)]
    ev.sort(key=lambda e:(e[0],e[1]));last=0
    for b,on,p,v in ev:
        k=int(round(b*480));t.append(mido.Message('note_on' if on else 'note_off',note=int(p),velocity=v,time=k-last));last=k
    t.append(mido.MetaMessage('end_of_track',time=1920));m.save(f'mus/{name}.mid')
    subprocess.run(['fluidsynth','-ni','-q','-g','0.7','-R','0','-C','0','-r',str(SR),'-F',f'mus/{name}.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',f'mus/{name}.mid'],check=True,capture_output=True)
    _,a=wavfile.read(f'mus/{name}.wav');a=a.astype(float)/32768;o=np.zeros((N+SR*4,2));n=min(len(a),len(o));o[:n]=a[:n];stems[name]=o
D=dict(Dm=[50,53,57],Bb=[46,50,53],F=[53,57,60],C=[48,52,55],Gm=[43,46,50],A=[45,49,52],D=[50,54,57],G=[43,47,50])
bars=['Dm','Dm','Bb','Dm','Bb','A', 'Dm','Bb','Gm','A', 'Dm','Dm', 'Dm','Dm', 'F','C','Dm','Dm'] # 18 bars
bars[14]='Bb';bars[15]='F'
def ch(b):
    if 57<=b<59:return D['Bb']
    if 59<=b<61:return D['F']
    if 61<=b<63:return D['C']
    if 63<=b<65:return D['Dm']
    if 65<=b<67:return D['Bb']
    if 67<=b<69:return D['C']
    return D[bars[min(17,int(b//4))]]
# --- ostinato strings
ost=[];cel=[]
def os_(b0,b1,v,oct=12,gal=False):
    b=b0
    while b<b1-1e-6:
        c=ch(b);f=b%1;st=int(round(f*4));pat=[0,2,1,2] if int(b)%2==0 else [0,1,2,1]
        if not(gal and st==1):
            acc=1.25 if st==0 else .85;p=c[pat[st]]+oct
            ost.append((b,.17,p,v*acc));ost.append((b,.17,p+12,v*acc*.75))
        b+=.25
os_(12,20,74);os_(20,24,88);os_(24,42,100,gal=True);os_(57,65,92);os_(65,69,70)
for i,b in enumerate(np.arange(0,12,.25)):ost.append((b,.15,ch(b)[[0,2,1,2][i%4]]+24,(62 if i%4==0 else 46)+2.2*b));
stem('ost',48,ost);stem('ost2',45,[(b,d,p,v*.8) for b,d,p,v in ost])
# cellos/bass low pulses
for b in range(12,42):
    r=ch(b)[0];cel+= [(b,.4,r-12,100),(b+.5,.2,r-12,78),(b+.75,.2,r-12,84)]
for b in range(57,69):r=ch(b)[0];cel+=[(b,.45,r-12,96),(b+.5,.4,r-12,74)]
stem('cel',43,cel);stem('cel2',42,[(b,d,p+12,v*.8) for b,d,p,v in cel])
# --- pads
pad=[(0,8,38,60),(0,8,50,46),(4,8,57,40),(8,4,46,58),(8,4,58,44)]
for br in range(3,11):
    for n in D[bars[br]]:pad.append((br*4,3.95,n+12,62 if br<6 else 78))
pad=[p for p in pad if p[0]<42 or p[0]>=48];pad=[(b,min(d,42-b) if b<42 else d,p,v) for b,d,p,v in pad]
pad+=[(42,5.8,74,34),(42,5.8,75,20),(48,4,38,110),(48,4,50,105),(48,4,57,95),(48,4,62,95)]
for b in range(57,69,2):
    for n in ch(b):pad.append((b,1.98,n+12,80));pad.append((b,1.98,n+24,60))
pad+=[(69,3,50,60),(69,3,57,52),(69,3,62,52),(69,3,38,60)]
stem('pad',49,pad)
stem('choir',52,[(b,d,p,v) for b,d,p,v in [(24,4,62,92),(24,4,69,80),(28,4,65,96),(28,4,70,84),(32,4,67,84),(32,4,70,76),(36,4,69,90),(36,4,73,80),(40,2,69,92),(40,2,74,84),(48,4,62,120),(48,4,69,115),(48,4,74,110),(48,4,50,110),(57,2,65,84),(59,2,69,88),(61,2,67,88),(63,2,69,92)]])
# --- horns / trombone melody
mel=[(24,1.5,62),(25.5,.5,65),(26,2,69),(28,1.5,70),(29.5,.5,69),(30,1,65),(31,1,67),(32,1.5,67),(33.5,.5,70),(34,2,74),(36,1,73),(37,1,69),(38,1,76),(39,1,73),(40,1.8,74)]
mel2=[(57,1.5,65),(58.5,.5,70),(59,1.5,72),(60.5,.5,69),(61,1.5,67),(62.5,.5,72),(63,2,74),(65,1.5,70),(66.5,.5,69),(67,1,67),(68,1,64),(69,2.6,62)]
hn=[(b,d*.96,p-12,112) for b,d,p in mel]+[(b,d*.96,p-12,106) for b,d,p in mel2]
stem('horn',60,hn);stem('horn2',61,[(b,d,p+12,v*.62) for b,d,p,v in hn if b>=28])
br=[(b,.9,D['Dm'][0]-12,115) for b in (12,)]+[(b*4,1.6,D[bars[b]][0]-12,116) for b in range(4,10)]+[(b*4,1.6,D[bars[b]][0]-5,104) for b in range(4,10)]+[(48,3.6,26,127),(48,3.6,38,127),(48,3.6,45,120),(50,1.8,27,120),(50,1.8,39,120)]
stem('brass',57,br);stem('tuba',58,br)
# --- plucked opening theme + comic pizzicato
harp=[(.0,1,62),(1,.5,65),(1.5,.5,69),(2,1,74),(3,1,69),(4,1,70),(5,.5,69),(5.5,.5,65),(6,2,62),(8,1,58),(9,.5,62),(9.5,.5,65),(10,1,70),(11,1,69)]
end=[(69,1,69),(70,.5,65),(70.5,.5,64),(71,1,57)]
stem('harp',46,[(b,d,p+12,118) for b,d,p in harp+end]+[(b,d,p,96) for b,d,p in harp+end])
cm=[(52,50),(53,57),(54,50),(55,57),(56,50)];top=[(52.5,62),(52.75,65),(53.5,69),(54.5,68),(54.75,69),(55.5,65),(55.75,64),(56.5,62)]
stem('pizz',45,[(b,.2,p,112) for b,p in cm]+[(b,.15,p,104) for b,p in top]);stem('bsn',70,[(b,.28,p-12,105) for b,p in cm]+[(b,.2,p,70) for b,p in top])
stem('snare',0,[]) if 0 else None
# --- synth drums
dr=np.zeros((N+SR*4,2));fx=np.zeros((N+SR*4,2));lo=np.zeros((N+SR*4,2))
def put(buf,b,x,g=1,pan=0):
    i=int(round(b*B*SR));
    if i<0:x=x[-i:];i=0
    x=x[:len(buf)-i];buf[i:i+len(x),0]+=x*g*(1-max(0,pan));buf[i:i+len(x),1]+=x*g*(1+min(0,pan))
T=lambda s:np.arange(int(s*SR))/SR
def taiko(f=62,d=1.1,sn=.5):
    t=T(d);ph=2*np.pi*np.cumsum(f*(1+1.1*np.exp(-t*38)))/SR;x=np.sin(ph)*np.exp(-t*4.6)+.45*np.sin(ph*1.58)*np.exp(-t*9);x+=sn*bp(rng.normal(size=len(t)),180,1900)*np.exp(-t*42)*2.2;return np.tanh(x*1.7)*.8
def sub(f=41,d=1.6):
    t=T(d);return np.tanh(1.5*np.sin(2*np.pi*np.cumsum(f*(1+1.6*np.exp(-t*22)))/SR)*np.exp(-t*2.6))
def snare(v=1):
    t=T(.28);return (hp(rng.normal(size=len(t)),1400)*np.exp(-t*24)*.35+np.sin(2*np.pi*190*t)*np.exp(-t*34)*.5)*v
def metal(v=1):
    t=T(1.2);x=sum(np.sin(2*np.pi*f*t+rng.random()*6)*np.exp(-t*(6+i*2.2))/(i+1.5) for i,f in enumerate([523,811,1290,1873,2711,3920,5113]));return (x*.35+hp(rng.normal(size=len(t)),3000)*np.exp(-t*45)*.4)*v
def whoosh(d,f0,f1,pk=.7):
    t=T(d);n=rng.normal(size=len(t));k=t/d;env=np.where(k<pk,(k/pk)**2.4,np.maximum(0,(1-k)/(1-pk))**1.6);o=np.zeros(len(t));H=2048;w=np.hanning(H)
    for s in range(0,len(t)-H,H//2):
        fc=f0*(f1/f0)**(s/len(t));F=np.fft.rfft(n[s:s+H]);fr=np.fft.rfftfreq(H,1/SR);o[s:s+H]+=np.fft.irfft(F*np.exp(-(np.log((fr+1)/fc))**2*1.6))*w
    return o/np.abs(o).max()*env
def boom(d=3.2):
    t=T(d);return np.tanh(2.2*(np.sin(2*np.pi*np.cumsum(33*(1+2.2*np.exp(-t*9)))/SR)*np.exp(-t*1.35)+lp(rng.normal(size=len(t)),220)*np.exp(-t*3)*2.2))
big,mid,hi=taiko(54,1.4,.55),taiko(82,.8,.6),taiko(128,.5,.8)
# opening accents
put(lo,0,boom(3),.55);put(dr,0,big,.5)
for b in(4,8):put(dr,b,big,.55);put(lo,b,sub(),.4)
for i,b in enumerate(np.arange(10,12,.25)):put(dr,b,mid,.12+.05*i,(-1)**i*.3)
for i,b in enumerate(np.arange(0,12,.25)):put(fx,b,hp(rng.normal(size=int(.09*SR)),4200)*np.exp(-T(.09)*60),(.20 if i%4==0 else .10)+.008*b,(-1)**i*.4)
for b in range(1,12):put(dr,b,mid,.16+.015*b)
for b in range(12,16):put(dr,b,big,.9);put(lo,b,sub(),.75);put(fx,b,metal(),.34);put(dr,b+.5,mid,.35,.3);put(dr,b+.75,mid,.45,-.3)
for b in range(16,24):
    put(dr,b,big,.9);put(lo,b,sub(),.75);put(dr,b+.5,mid,.45,.3);put(dr,b+.75,mid,.5,-.3)
    if b<20:put(fx,b,bp(rng.normal(size=int(.12*SR)),700,2600)*np.exp(-T(.12)*40),.5)
for i,b in enumerate(np.arange(23,24,.125)):put(dr,b,hi,.25+.08*i,(-1)**i*.4)
for b in range(24,42):
    put(dr,b,big,1.05);put(lo,b,sub(39 if b%2==0 else 44),.95)
    for o,g,p in((.5,.62,.35),(.75,.72,-.35)):put(dr,b+o,mid,g,p)
    if b%2==1:put(dr,b,snare(),.9);put(dr,b,hi,.6)
    if b%4==3:
        for o in(.25,.5,.75):put(dr,b+o,hi,.55,.5)
for b in(24,28,32,37):put(fx,b,hp(rng.normal(size=int(2.4*SR)),2600)*np.exp(-T(2.4)*2.1),.16)
# break: heartbeat
for i in range(5):b=43+i;put(lo,b,sub(46,.6),.62);put(lo,b+.28,sub(42,.5),.40)
t=T(4*B);r=np.zeros(len(t));k=t/t[-1]
for d in(0,.007,-.006):r+=np.sin(2*np.pi*np.cumsum(73.4*(1+d)*2**(k**2*2))/SR)
put(fx,43.75,(r*.16+hp(rng.normal(size=len(t)),2000)*.11)*k**2.6*(1-np.maximum(0,(k-.985)/.015)),1.1)
# drop
put(lo,48,boom(4.2),1.25);put(dr,48,big,1.3);put(dr,48,mid,.8);put(fx,48,hp(rng.normal(size=int(3.5*SR)),1800)*np.exp(-T(3.5)*1.5),.24)
t=T(4*B);saw=sum(2*((f*t*(1+dd))%1)-1 for f in(36.7,73.4,73.4,110,146.8) for dd in(.004,-.004));braam=np.tanh(lp(saw*.3,700)*1.6)*np.minimum(1,t*30)*np.exp(-t*.55);put(fx,48,braam,.55);put(fx,50,np.tanh(lp(sum(2*((f*t[:int(2*B*SR)]*(1+dd))%1)-1 for f in(38.9,77.8,116.5) for dd in(.005,-.005))*.4,600))*np.exp(-t[:int(2*B*SR)]*.9),.5)
for b in(49,50,51):put(dr,b,big,1.0);put(lo,b,sub(38),.9)
for i,b in enumerate(np.arange(51,52,.25)):put(dr,b,mid,.5+.1*i)
for b in range(52,57):put(dr,b,taiko(90,.35,.3),.28);
for b in range(57,69):
    s=.95 if b<65 else .7;put(dr,b,big,s);put(lo,b,sub(41),.8*s);put(dr,b+.5,mid,.4*s,.3)
    for o,g in((0,.55),(.5,.4),(.75,.32),(.875,.25)):put(dr,b+o,snare(),g*s,.15)
    put(fx,b,bp(rng.normal(size=int(.2*SR)),120,900)*np.exp(-T(.2)*26),.55*s);put(fx,b+.5,bp(rng.normal(size=int(.2*SR)),120,900)*np.exp(-T(.2)*26),.3*s)
put(dr,57,big,.6);put(fx,57,hp(rng.normal(size=int(2.4*SR)),2600)*np.exp(-T(2.4)*2.1),.18)
put(lo,69,boom(2.4),.5);put(dr,69,big,.45)
# --- sfx
def moo(d=1.15,f=118):
    t=T(d);k=t/d;fr=f*(1+.32*np.sin(np.pi*np.minimum(1,k*1.15))**1.2-.18*k)*(1+.012*np.sin(2*np.pi*5.5*t));ph=np.cumsum(fr)/SR;s=2*(ph%1)-1+.12*rng.normal(size=len(t))
    op=np.sin(np.pi*np.clip((k-.12)/.88,0,1))**.7;x=bp(s,170,340)*1.4+bp(s,480,820)*op*1.5+bp(s,1900,2700)*op*.35;return np.tanh(x*1.5)*np.minimum(1,t*14)*np.minimum(1,(d-t)*7)
put(fx,1.0,moo(1.0,112),.17,.3);put(fx,53.05,moo(1.35,104),.80);put(fx,67.0,moo(.7,140),.42)
def lick():t=T(.42);return bp(rng.normal(size=len(t)),900,2600)*np.sin(np.pi*t/.42)**2*.8+np.sin(2*np.pi*np.cumsum(500+1500*(t/.42)**2)/SR)*np.sin(np.pi*t/.42)*.22
put(fx,53.75,lick(),.75);t=T(.4);put(fx,67.0,np.sin(2*np.pi*np.cumsum(180+700*np.exp(-((t-.12)/.09)**2))/SR)*np.exp(-t*7),.35)
put(fx,20.0,whoosh(1.2*B,300,900,.85),.35);put(fx,20.75,whoosh(3.4*B,250,2600,.12),.75);put(fx,22.2,whoosh(1.9*B,200,3000,.92),.6)
for b in(41.4,56.4,68.4):put(fx,b,whoosh(1.2*B,2400,300,.5),.5)
put(fx,46.6,whoosh(1.4*B,200,4200,.97),.5)
fire=bp(rng.normal(size=int(48*B*SR)),90,900);cr=np.zeros(len(fire))
for i in rng.integers(0,len(fire)-900,900):cr[i:i+400]+=rng.normal(size=400)*np.exp(-np.arange(400)/60)*rng.random()**2
tt=np.arange(len(fire))/SR/B+21;env=np.interp(tt,[21,21.3,24,32,33,42,44,48,48.2,52,57,57.5,66,69],[0,.5,1,.9,.35,.35,.08,.08,1,.45,.45,.15,.12,0]);put(fx,21,(fire*.09+hp(cr,1500)*.10)*env,1)
for i in range(560):
    b=24+rng.random()*8;x=bp(rng.normal(size=int(.09*SR)),90,520)*np.exp(-T(.09)*55);put(fx,round(b*4)/4+rng.normal()*.03,x,.16+.16*rng.random(),rng.random()*1.6-.8)
for i in range(260):b=37.3+rng.random()*4.5;put(fx,b,metal()[:int(.16*SR)],.028,rng.random()*1.6-.8);put(fx,b,bp(rng.normal(size=int(.07*SR)),150,900)*np.exp(-T(.07)*60),.16,rng.random()*1.6-.8)
wind=bp(rng.normal(size=N),180,700);tb=np.arange(N)/SR/B;put(fx,0,wind*np.interp(tb,[0,8,12,41,43,47.8,48,68,70,72],[.05,.05,0,0,.10,.12,0,0,.05,.05])*(.7+.3*np.sin(tb*.9)),1)
# --- mix
ir=rng.normal(size=(int(2.6*SR),2))*np.exp(-T(2.6)*2.9)[:,None];ir=np.stack([lp(hp(ir[:,i],180),5200) for i in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rev=lambda x,g:np.stack([fftconvolve(x[:,i],ir[:,i])[:len(x)] for i in(0,1)],1)*g
lv=dict(ost=1.0,ost2=.55,cel=1.1,cel2=.8,pad=.75,choir=.85,horn=1.05,horn2=.55,brass=.95,tuba=.8,harp=1.7,pizz=1.5,bsn=1.0)
orch=sum(stems[k]*g for k,g in lv.items());rms=lambda x:np.sqrt((x**2).mean())
orch*=.13/rms(orch[int(24*B*SR):int(40*B*SR)]);
env=np.ones(len(orch));tb=np.arange(len(orch))/SR/B
for b in list(range(12,42))+list(range(48,52))+list(range(57,69)):   # orchestra ducks under each bass hit
    m=(tb>=b)&(tb<b+1);env[m]*=1-.42*np.exp(-(tb[m]-b)*7)
orch*=env[:,None]
orch=orch+.9*np.stack([hp(orch[:,i],1800) for i in(0,1)],1)
mixd=orch*1.45+rev(orch,.36)+dr*.27+rev(dr,.08)+lo*.20+fx*.72+rev(fx,.14)
mixd=mixd+.8*np.stack([hp(mixd[:,i],2600) for i in(0,1)],1)-.30*np.stack([lp(mixd[:,i],110) for i in(0,1)],1)
sil=int(47.86*B*SR);s2=int(48*B*SR);mixd[sil:s2]*=np.linspace(1,0,s2-sil)[:,None]**.3*.25
mixd[:N][:SR*0+1]*=1;tail=mixd[N:N+SR*2];mixd[:len(tail)]+=tail*np.linspace(1,0,len(tail))[:,None]*.6   # tail wraps to the head: seamless loop
m=mixd[:N];m=m/np.percentile(np.abs(m),99.7)*.86;m=np.tanh(m*1.12)/np.tanh(1.12*1.05);m=np.clip(m,-.98,.98)*.94
wavfile.write('music.wav',SR,(m*32767).astype(np.int16));print('ok',N/SR,rms(m))
