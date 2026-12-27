"""python music.py out.wav : orchestral cue (own composition, FluidR3 soundfont) + synthesised sound effects, 108 bpm"""
import sys,os,subprocess,numpy as np,mido,tempfile,soundfile as sf
from scipy.signal import butter,sosfilt,fftconvolve
SR=44100; BEAT=60/108; BAR=4*BEAT; NB=26; L=int((NB*BAR+.1)*SR); rs=np.random.RandomState(7)
DUR={'s10':.5,'s11':.5,'s14':.5,'s15':.5,'s17':.5,'s18':.5,'s19':.5,'s20':.5,'s24':2,'s25':2,'s26':3}; ST={}; q=0
for i in range(1,27): k='s%02d'%i; ST[k]=q*BAR; q+=DUR.get(k,1)
# ---------------------------------------------------------------- score
ev={}
def note(ch,bar,p,dur,vel): 
    a=bar*4*480; ev.setdefault(ch,[]).extend([(int(a),1,p,int(np.clip(vel,1,127))),(int(a+dur*4*480)-6,0,p,0)])
CH={'spic':(0,48),'low':(1,48),'pad':(2,49),'choir':(3,52),'horn':(4,60),'bone':(5,57),'cello':(6,42),'piano':(7,0),'lute':(8,24),'perc':(9,0),'taiko':(10,116),'timp':(11,47),'pizz':(12,45),'vln':(13,40),'cb':(14,43)}
c={k:v[0] for k,v in CH.items()}
Dm,Bb,Fm,C_,Gm,A_=(38,[62,65,69]),(34,[62,65,70]),(41,[60,65,69]),(36,[60,64,67]),(43,[62,67,70]),(33,[61,64,69])
D_=(38,[62,66,69])
prog=[Dm,Dm,Bb,C_, Dm,Dm,Gm,Bb, Fm, Dm, Bb,A_, Dm,Bb, Fm,C_, Dm, Bb, Gm, Fm,C_,Bb, Bb,C_,Dm]
prog[22]=Bb; prog[23]=C_; prog[24]=D_
def ost(b,v,d=16,part=1.):
    root,ch=prog[b]; pat=[0,0,2,0,1,0,2,0,0,0,2,0,1,2,1,0]; n_=int(16*part)
    for i in range(0,n_,16//d): p=[root+12,ch[1]-12,ch[2]-12][pat[i]]; note(c['spic'],b+i/16,p,.055,v+(16 if i%4==0 else 0)); note(c['cb'],b+i/16,root+(0 if i%4 else 0),.055,v-6) if i%2==0 else 0
def pad(b,v,oct_=0,d=1.,ch='pad'): [note(c[ch],b,p+oct_,d,v) for p in prog[int(b)][1]]; note(c['low'],b,prog[int(b)][0],d,v)
def hit(b,v=120): note(c['taiko'],b,36,.2,v); note(c['taiko'],b,41,.2,v-8); note(c['timp'],b,prog[int(b)][0]+(12 if prog[int(b)][0]<36 else 0),.25,v); note(c['perc'],b,36,.1,v)
def brass(b,v=112,d=.4): r=prog[int(b)][0]; [note(c['bone'],b,r+x,d,v) for x in(0,7,12)]; [note(c['horn'],b,r+x,d,v) for x in(12,19,24)]
def drums(b,v=100,dense=1): 
    for i,p in enumerate([1,0,.4,.7,0,.5,.8,0, 1,.4,0,.7,.5,.8,.6,.9]):
        if p and (dense or i%4==0): note(c['taiko'],b+i/16,[36,41,43,38][i%4],.06,v*p)
for b in(0,1,2,3): hit(b); brass(b,104 if b else 118,.45); ost(b,66+b*7); pad(b,58+b*6); drums(b,72+b*10,b>0)
for i in range(3): hit(2+i/3,112)
for b in(4,5,6): ost(b,50,8); pad(b,48); note(c['pizz'],b,prog[b][0]+12,.1,90); note(c['timp'],b,38,.2,60); note(c['timp'],b+.5,38,.2,48)
hit(5,96); 
for i,(p,d) in enumerate([(62,.5),(65,.25),(64,.25),(62,.5),(58,.5)]): note(c['cello'],6+[0,.5,.75,1,1.5][i],p-12+(0),d,92)
pad(7,66); ost(7,58,8); 
for x,p,d in[(0,65,.375),(.375,67,.125),(.5,69,.5)]: note(c['horn'],7+x,p-12,d,86)
pad(8,82); pad(8,60,12,1,'choir'); hit(8,108); drums(8,80,0)   # hero theme
for x,p,d in[(0,72,.375),(.375,70,.125),(.5,69,.25),(.75,67,.25)]: note(c['horn'],8+x,p-12,d,108); note(c['vln'],8+x,p,d,86)
for b in(9,9.5): hit(b,116); brass(b,100,.2)
ost(9,78); drums(9,92); pad(10,76); ost(10,84); drums(10,100); hit(10,118); brass(10,112,.7)
# bar 11 : he waits. heartbeat, a high held note
for x in(0,.08,.5,.58): note(c['timp'],11+x,33,.08,74 if x in(0,.5) else 52)
note(c['vln'],11,81,1.05,46); note(c['low'],11,33,1.05,40)
for b in(12,13,14,15,16): ost(b,92); drums(b,112); pad(b,92); pad(b,84,12 if b<15 else 12,1,'choir'); hit(b,124)
hit(12.09,127); brass(12.09,120,.5); hit(12.6,127); brass(13,116,.7)
for b in(14,14.5,15,15.5): hit(b,122); brass(b,112,.22)
for b,x,p,d in[(13,0,77,.5),(13,.5,74,.5),(14,0,72,.5),(14,.5,77,.5),(15,0,76,.5),(15,.5,79,.5),(16,0,81,.75),(16,.75,79,.25)]: note(c['vln'],b+x,p,d,104); note(c['horn'],b+x,p-12,d,104)
brass(16,118,.8); hit(16.5,118)
pad(17,96,0); pad(17,90,12,1.05,'choir'); hit(17,118); hit(17.42,110)
for x,p,d in[(0,77,.42),(.42,82,.6)]: note(c['vln'],17+x,p,d,104); note(c['horn'],17+x,p-12,d,104)
pad(18,44); 
for x,p,d in[(0,70,.375),(.375,69,.125),(.5,67,.5)]: note(c['cello'],18+x,p-12,d,96); 
note(c['piano'],18,43,1,60); note(c['piano'],18,55,1,50)
for b in(19,20,21):  # home
    r,ch=prog[b]; pad(b,56); seq=[r+12,ch[0],ch[1],ch[2],ch[1]+12,ch[2],ch[1],ch[0]]; [note(c['lute'],b+i/8,p,.2,74+8*(i==0)) for i,p in enumerate(seq)]; note(c['piano'],b,r+12,.9,58)
for b,x,p,d in[(19,0,72,.375),(19,.375,74,.125),(19,.5,77,.5),(20,0,76,.375),(20,.375,77,.125),(20,.5,79,.5),(21,0,77,.5),(21,.5,74,.25),(21,.75,72,.25)]: note(c['vln'],b+x,p,d,82); note(c['cello'],b+x,p-24,d,74); note(c['lute'],b+x,p,.2,88)
pad(22,64); pad(22,50,12,1,'choir'); 
for i in range(8): note(c['taiko'],22+.5+i/16,[36,41][i%2],.06,46+i*9)
hit(22.5,122); brass(22.5,104,.5); ost(22,78,16) ; ost(23,92); drums(23,106); hit(23,120); hit(23.5,127); brass(23.5,120,.5); pad(23,96); pad(23,92,12,1,'choir')
for b,x,p,d in[(22,.5,74,.25),(22,.75,77,.25),(23,0,79,.5),(23,.5,76,.5),(24,0,78,1.)]: note(c['vln'],b+x,p,d,108); note(c['horn'],b+x,p-12,d,108)
hit(24,127); brass(24,118,.95); pad(24,98,0,.98); pad(24,94,12,.98,'choir')
def render(keys,gain):
    m=mido.MidiFile(ticks_per_beat=480); t=mido.MidiTrack(); m.tracks.append(t); t.append(mido.MetaMessage('set_tempo',tempo=int(60e6/108)))
    A=[]
    for k in keys:
        ch,pr=CH[k]
        if ch!=9: t.append(mido.Message('program_change',channel=ch,program=pr))
        t.append(mido.Message('control_change',channel=ch,control=91,value=70)); A+=[(a,on,ch,p,v) for a,on,p,v in ev.get(ch,[])]
    last=0
    for a,on,ch,p,v in sorted(A): t.append(mido.Message('note_on' if on else 'note_off',channel=ch,note=p,velocity=v,time=max(0,a-last))); last=max(a,last)
    d=tempfile.mkdtemp(); m.save(d+'/a.mid'); subprocess.run(['fluidsynth','-ni','-q','-g','.5','-r',str(SR),'-F',d+'/a.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',d+'/a.mid'],check=True,capture_output=True); x,_=sf.read(d+'/a.wav'); y=np.zeros((L,2)); n_=min(L,len(x)); y[:n_]=x[:n_]; pk=np.abs(y).max()+1e-9; return y/pk*gain
mus=render(['spic','cb','pizz'],.42)+render(['pad','low'],.36)+render(['choir'],.26)+render(['horn','bone'],.40)+render(['cello','vln'],.30)+render(['piano','lute'],.26)+render(['taiko','timp','perc'],.62)
ir=rs.normal(size=(int(2.6*SR),2))*np.exp(-np.arange(int(2.6*SR))/SR*2.4)[:,None]; ir=sosfilt(butter(2,[180,5200],'band',fs=SR,output='sos'),ir,axis=0); ir/=np.sqrt((ir**2).sum(0)); wet=np.stack([fftconvolve(mus[:,i],ir[:,i])[:L] for i in(0,1)],1); mus=mus+.22*wet
# ---------------------------------------------------------------- sound effects
fx=np.zeros((L,2))
def put(t,x,g=1.,pan=0.):
    a=int(t*SR); 
    if a>=L: return
    x=x[:L-a]; fx[a:a+len(x),0]+=x*g*min(1,1-pan); fx[a:a+len(x),1]+=x*g*min(1,1+pan)
N=lambda d: rs.normal(size=int(d*SR)); T=lambda d: np.arange(int(d*SR))/SR
def bp(x,a,b): return sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x)
def lp(x,a): return sosfilt(butter(2,a,'low',fs=SR,output='sos'),x)
def boom(d=2.4,far=0):
    t=T(d); x=lp(N(d),2600 if not far else 380)*np.exp(-t*(3.2 if not far else 2.))*1.6+lp(N(d),180)*np.exp(-t*1.7)*5+np.sin(2*np.pi*(38*t+30*(1-np.exp(-t*9))/9))*np.exp(-t*3)*1.2; 
    deb=np.zeros(len(t)); 
    for _ in range(40): a=int(rs.uniform(.25,1.7)*SR); n_=min(900,len(t)-a); deb[a:a+n_]+=bp(N(900/SR+.001)[:900],700,5000)[:n_]*np.exp(-np.arange(n_)/160)*rs.uniform(.05,.3)*np.exp(-a/SR)
    x=np.tanh(x*.9)+(0 if far else deb); x[:40]*=np.linspace(0,1,40); return x/np.abs(x).max()
def shot(big=0): d=1.3 if big else .28; t=T(d); x=N(d)*np.exp(-t*(26 if big else 60))*1.2+lp(N(d),900)*np.exp(-t*(9 if big else 30))*1.4+np.sin(2*np.pi*(60 if big else 120)*t)*np.exp(-t*14)*.8; x=np.tanh(x*1.5); x[:12]*=np.linspace(0,1,12); return x/np.abs(x).max()
def rumble(d): t=T(d); x=lp(N(d),120)*4*(1+.5*np.sign(np.sin(2*np.pi*23*t))*.6)+bp(N(d),500,1800)*.25*(np.sin(2*np.pi*11*t)>.6); e=np.minimum(1,np.minimum(t/.15,(d-t)/.15)); return x*e/np.abs(x).max()
STORY=os.environ.get('STORY')
if STORY: exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'sfx_%s.py'%STORY)).read())
else:
    for k,b,g,p,far in[('s01',.55,.5,-.4,0),('s01',1.35,.6,.3,0),('s02',.9,.45,-.4,0),('s03',.35,.55,-.3,0),('s03',1.0,.6,0,0),('s03',1.4,.55,.4,0),('s04',.9,.4,.3,0),('s05',.5,.35,.4,1),('s05',1.5,.35,-.4,1),('s15',.21,.95,0,0),('s16',.7,.5,-.4,0),('s18',.12,.85,-.1,0),('s18',.6,.6,.4,0),('s21',.25,.7,.1,0),('s21',.8,.5,.4,0),('s21',1.2,.7,-.4,0)]: put(ST[k]+b,boom(far=far),g,p)
    put(ST['s14']+.2,shot(1),.95); put(ST['s20']+.45,shot(1),.85)
    for i in range(12): put(ST['s11']+i/11,shot(),.42,-.1)
    for i in range(14): put(ST['s17']+i/13,shot(),.36,.1)
    for k in('s02','s08','s18','s21','s01'): [put(ST[k]+a,lp(shot(),1800),.09,rs.uniform(-.7,.7)) for a in np.sort(rs.uniform(0,2 if k!='s18' else 1,16 if k!='s18' else 9))]
    put(ST['s03'],rumble(BAR),.42); put(ST['s12'],rumble(BAR),.5); put(ST['s15'],rumble(.5),.4)
    def bed(a,z,x,g): d=z-a; x=x(d+.3); t=T(d+.3); e=np.minimum(1,np.minimum(t/.12,np.maximum(0,d+.3-t)/.28)); put(a,x[:len(e)]*e,g)
    fire=lambda d: bp(N(d),90,700)*.6+bp(N(d),1500,7000)*(rs.rand(int(d*SR))>.9992).astype(float).cumsum()*0+np.convolve((rs.rand(int(d*SR))>.99965)*rs.uniform(.3,1,int(d*SR)),np.exp(-np.arange(300)/40)*rs.normal(size=300),'same')*1.2
    wind=lambda d: bp(N(d),180,900)*(.6+.4*np.sin(2*np.pi*.35*T(d)))
    bed(0,4*BAR,fire,.10); bed(8*BAR,10*BAR,fire,.10); bed(13*BAR,14*BAR,fire,.18); bed(ST['s19'],ST['s20'],fire,.12); bed(ST['s05'],ST['s09'],wind,.07); bed(ST['s13'],ST['s14'],wind,.10); bed(ST['s21'],ST['s24'],wind,.13); bed(ST['s26'],25*BAR,wind,.08)
    step=lambda: (lp(N(.12),900)*np.exp(-T(.12)*45)); 
    for i in range(9): put(ST['s08']+i*.26,step(),.35,rs.uniform(-.4,.4)); put(ST['s05']+i*.18,step(),.28,rs.uniform(-.4,.4))
    put(ST['s06']+.12,lp(shot(1),700),.6)
    for i in range(11): put(ST['s26']+.2+i*.5,step()*1.,.32)
    for i in range(16):  # birds
        a=rs.uniform(ST['s24'],ST['s26']-.4); d=.09; t=T(d); f0=rs.uniform(3000,4600)
        for j in range(rs.randint(2,5)): put(a+j*.12,np.sin(2*np.pi*(f0*t+rs.uniform(-6000,6000)*t*t))*np.sin(np.pi*t/d)**2,.035,rs.uniform(-.8,.8))
w2=np.stack([fftconvolve(fx[:,i],ir[:,i])[:L] for i in(0,1)],1); fx=fx+.10*w2
if len(sys.argv)>2:   # use a given track (wav) instead of the score: python music.py out.wav track.wav
    from scipy.signal import resample_poly
    m,sr=sf.read(sys.argv[2]); m=resample_poly(m,SR,sr,axis=0) if sr!=SR else m; o=int(.085*SR); m=m[o:o+L]; mm=np.zeros((L,2)); mm[:len(m)]=m; fx/=np.abs(fx).max(); g=np.ones(L)*.20; q0,q1=int(4*BAR*SR),int(9*BAR*SR); g[q0:q1]=.30; x=mm+sosfilt(butter(2,45,'high',fs=SR,output='sos'),fx,axis=0)*g[:,None]
    f=int(.35*SR); x[-f:]*=np.linspace(1,0,f)[:,None]; x*=.80/max(.80,np.abs(x).max()); sf.write(sys.argv[1],x,SR); print('ok track',len(x)/SR); sys.exit()
# duck music under the big shot and mix
x=mus*1.05+fx*.62; x=sosfilt(butter(2,28,'high',fs=SR,output='sos'),x,axis=0); x/=np.percentile(np.abs(x),99.7); x=np.tanh(x*.95); f=int(.6*SR); x[-f:]*=np.linspace(1,0,f)[:,None]**1.5; x*=.89/np.abs(x).max(); sf.write(sys.argv[1],x,SR); print('ok',len(x)/SR)
