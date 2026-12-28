"""python music_bear.py out.wav : own composition for the Wojtek film (F minor, 120 bpm, phonk drums and 808 under an orchestra) + sound effects, all on the clock of beats_bear.py"""
import sys,os,subprocess,tempfile,numpy as np,mido,soundfile as sf; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from scipy.signal import butter,sosfilt,fftconvolve
from concurrent.futures import ThreadPoolExecutor
from beats_bear import *
SR=44100; BT=.5; L=int((NB*BAR+.05)*SR); rs=np.random.RandomState(7)
bp=lambda x,a,b,o=2: sosfilt(butter(o,[a,b],'band',fs=SR,output='sos'),x,axis=0); lp=lambda x,a,o=2: sosfilt(butter(o,a,'low',fs=SR,output='sos'),x,axis=0); hp=lambda x,a,o=2: sosfilt(butter(o,a,'high',fs=SR,output='sos'),x,axis=0)
N=lambda d: rs.normal(size=int(d*SR)); T=lambda d: np.arange(int(d*SR))/SR; hz=lambda m: 440*2**((m-69)/12)
def new(): return np.zeros((L,2))
def put(X,t,x,g=1.,pan=0.):
    a=int(round(t*SR)); 
    if a<0: x=x[-a:]; a=0
    if a>=L: return
    x=x[:L-a]; X[a:a+len(x),0]+=x*g*min(1,1-pan); X[a:a+len(x),1]+=x*g*min(1,1+pan)
# ------------------------------------------------ harmony: Fm Db Ab Eb
CHD={'Fm':(29,[60,65,68]),'Db':(25,[61,65,68]),'Ab':(32,[60,63,68]),'Eb':(27,[58,63,67]),'Bbm':(34,[61,65,70]),'C':(24,[60,64,67])}
P4=['Fm','Db','Ab','Eb']
PRG=P4+['Fm','Db']+['Ab','Eb','Bbm','C']+['Fm','Db','Ab','Eb','Fm','Fm','Db','Eb','Fm']+['Db','Ab','Eb']+['Fm','Db']+['Fm','Db','Eb']   # one chord a bar, 27 bars
PRG=PRG[:27]; assert len(PRG)==27
RIFF={'Fm':[77,77,80,84,82,80,79],'Db':[77,77,80,85,84,80,77],'Ab':[75,75,80,84,87,84,82],'Eb':[79,79,82,87,85,82,79],'Bbm':[77,77,82,85,84,82,77],'C':[76,76,79,84,82,79,76]}; RT=[0,3,6,8,10,12,14]
THEME={'Fm':[(0,72,.375),(.375,77,.125),(.5,80,.25),(.75,79,.25)],'Db':[(0,77,.5),(.5,73,.25),(.75,77,.25)],'Ab':[(0,75,.375),(.375,80,.125),(.5,84,.5)],'Eb':[(0,82,.25),(.25,79,.25),(.5,75,.5)],'Bbm':[(0,77,.5),(.5,82,.5)],'C':[(0,79,.5),(.5,76,.5)]}
# ------------------------------------------------ synth voices
def kick(): t=T(.32); f=48+150*np.exp(-t*38)+420*np.exp(-t*190); x=np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t*9.5); x+=hp(N(.32),2500)*np.exp(-t*260)*.25; return np.tanh(x*2.4)*.9
def s808(m,d,gl=0):
    t=T(d); f=hz(m)*(1+.9*np.exp(-t*55))*(2**(gl*np.clip((t-d*.45)/(d*.3),0,1)/12)); p=2*np.pi*np.cumsum(f)/SR; x=np.sin(p); y=np.tanh(x*3.0+.25)-np.tanh(.25); y=.72*x+.40*y; e=np.minimum(1,t/.004)*np.exp(-t*1.25)*np.clip((d-t)/.03,0,1); return y*e
def bell(m,d=.30):   # 808-style cowbell lead
    t=T(d); f=hz(m); sq=lambda f: np.sign(np.sin(2*np.pi*f*t))*.5+np.sin(2*np.pi*f*t)*.5; x=sq(f)+sq(f*1.4983)*.62+.25*np.sin(2*np.pi*f*2.71*t); x=bp(x,420,5200); e=np.exp(-t*24)*.7+np.exp(-t*7.5)*.45; return np.tanh(x*e*1.5)*np.minimum(1,t/.001)
def clap(): 
    d=.26; t=T(d); x=bp(N(d),900,5200); e=sum(np.where(t>=o,np.exp(-(t-o)*c),0)*g for o,c,g in((0,180,.6),(.011,180,.6),(.022,24,1.))); return np.tanh(x*e*1.6)*.7
def snare(): t=T(.22); return np.tanh(bp(N(.22),700,7000)*np.exp(-t*19)*1.2+np.sin(2*np.pi*(185*t+30*(1-np.exp(-t*40))/40))*np.exp(-t*24)*.8)
def hat(o=0): t=T(.26 if o else .055); return hp(N(len(t)/SR+.001)[:len(t)],7600,4)*np.exp(-t*(13 if o else 85))*.8
def riser(d): t=T(d)/d; x=N(d)[:len(t)]; y=np.zeros(len(t)); n_=24; 
def sweep(d,up=True):
    x=N(d); n_=len(x); k=28; y=np.zeros(n_); w=n_//k
    for i in range(k):
        a=i*w; z=min(n_,a+2*w); f=300*(26**((i if up else k-i)/k)); s=bp(x[max(0,a-800):z],f*.6,min(f*1.7,18000))[a-max(0,a-800):]; h=np.hanning(len(s)+2)[1:-1]; y[a:z]+=s*h
    t=np.linspace(0,1,n_); return y*(t**2.2 if up else (1-t)**2.2)
def impact(d=2.6):
    t=T(d); x=np.sin(2*np.pi*(34*t+46*(1-np.exp(-t*11))/11))*np.exp(-t*2.1)*1.5+lp(N(d),240)*np.exp(-t*3)*4+bp(N(d),300,5000)*np.exp(-t*9)*.7; return np.tanh(x)*np.minimum(1,t/.002)
# ------------------------------------------------ sections
FULL=[0,1,2,3,10,11,12,13,14,16,17,18,24,25,26]; DR,B8,CB,HT,CL,FXM=[new() for _ in range(6)]; K=kick(); KT=[]
for b in FULL:
    t0=b*BAR; r=CHD[PRG[b]][0]; r=r+12 if r<27 else r; last=(b==26)
    for i in range(4):
        if last and i==3: continue
        put(DR,t0+i*BT,K,1.); KT.append(t0+i*BT)
    if b in(12,14,17,25): put(DR,t0+1.75,K,.75); KT.append(t0+1.75)
    for q,d,g,gl in ((0,.75,1.,0),(.75,.25,.8,0),(1.0,.5,1.,0),(1.5,.25,.9,0),(1.75,.25,.85,3 if b%2 else 0)):
        if last and q>=1.5: continue
        put(B8,t0+q,s808(r if q!=1.5 else r+(7 if b%4==3 else 0),d,gl),g)
    for x,m in zip(RT,RIFF[PRG[b]]): 
        if last and x>=12: continue
        put(CB,t0+x*.125,bell(m),.95 if x in(0,8) else .72,.12*(1 if x%4 else -1)); put(CB,t0+x*.125,bell(m-12,.2),.42)
    for i in(1,3): 
        if not(last and i==3): put(CL,t0+i*BT,clap(),1.); put(CL,t0+i*BT,snare(),.55)
    for i in range(16):
        if last and i>=12: continue
        if i%2==0 or (b+i)%5==0: put(HT,t0+i*.125,hat(),.55 if i%4 else .32,.25)
        if i%4==2: put(HT,t0+i*.125,hat(1),.50,-.2)
    if b%4==3 or b==14: [put(HT,t0+1.5+j*.0625,hat(),.22+.05*j,.3) for j in range(8)]
KT.append(26*BAR+1.5); put(DR,26*BAR+1.5,K,1.)
for b in(0,3,10,12,16,18,24,25,26): put(FXM,b*BAR,impact(),.85 if b in(10,16,24) else .55)
put(FXM,26*BAR+1.5,impact(1.2),1.0); put(FXM,15*BAR,impact(3.),1.15); put(FXM,19*BAR,impact(3.),.5)
for z,d in((3*BAR,.9),(4*BAR,.5),(10*BAR-.12,1.9),(16*BAR,1.5),(24*BAR,2.),(12*BAR,.5)): put(FXM,z-d,sweep(d),.55)
for a in(0,10*BAR,16*BAR,24*BAR): t=T(2.2); put(FXM,a,hp(N(2.2),4200)*np.exp(-t*2.4)*np.minimum(1,t/.002),.20)    # crash
for i in range(24): put(CL,9*BAR+.5+i*.0585 if 0 else 9*BAR+i*(1.375/24),snare(),.08+.45*(i/24)**2)
for i in range(16): put(CL,23*BAR+i*.125,snare(),.05+.42*(i/16)**2)
for b in(6,7,8):    # light verse groove: finger snaps
    for i in(1,3): put(CL,b*BAR+i*BT,bp(N(.09),1700,4200)*np.exp(-T(.09)*55),.55)
    for i in range(8): put(HT,b*BAR+i*.25,hat(),.16 if i%2 else .08)
for b in(4,5): [put(DR,b*BAR+x*.125,np.sin(2*np.pi*np.cumsum(f0+60*np.exp(-T(.22)*40))/SR)*np.exp(-T(.22)*18),g) for x,f0,g in((0,92,.55),(3,170,.25),(4,170,.30),(6,92,.40),(8,92,.5),(10,170,.25),(11,170,.22),(12,170,.32),(14,170,.25))]
for b in(6,7,8): [put(DR,b*BAR+i*BT,np.sin(2*np.pi*np.cumsum(70+80*np.exp(-T(.2)*45))/SR)*np.exp(-T(.2)*15),.55 if i%2==0 else .0) for i in range(4)]
put(FXM,15*BAR+.02,np.sin(2*np.pi*5200*T(1.9))*np.exp(-T(1.9)*1.1),.035); 
for i in range(3): h=T(.25); y=np.sin(2*np.pi*(44*h+20*(1-np.exp(-h*30))/30))*np.exp(-h*16); put(FXM,15*BAR+.5+i*.5,y,.9); put(FXM,15*BAR+.5+i*.5+.16,y,.55)
for i in range(4): put(DR,22*BAR+i*1.0,impact(1.4),.35)
# ------------------------------------------------ orchestra (FluidR3)
ev={}; CH=dict(spic=(0,48),low=(1,48),pad=(2,49),choir=(3,52),horn=(4,60),bone=(5,57),cello=(6,42),piano=(7,0),sant=(8,15),perc=(9,0),taiko=(10,116),timp=(11,47),pizz=(12,45),vln=(13,40),acc=(14,21),tuba=(15,58))
def note(nm,bar,p,d,v): ch=CH[nm][0]; ev.setdefault(ch,[]).extend([(int(bar*1920),1,p,int(np.clip(v,1,127))),(int((bar+d)*1920)-8,0,p,0)])
def pad(b,v,o=0,d=1.,nm='pad'): [note(nm,b,p+o,d,v) for p in CHD[PRG[int(b)]][1]]
def bassn(b,v,d=1.): r=CHD[PRG[int(b)]][0]+12; note('low',b,r,d,v); note('low',b,r+12,d,v-10)
def ost(b,v): r,c=CHD[PRG[b]]; [note('spic',b+i/16,[c[0],c[2],c[1],c[2]][i%4]-(0 if i%8 else 12),.05,v+(18 if i%4==0 else 0)) for i in range(16)]
def brass(b,v,d=.2): r=CHD[PRG[int(b)]][0]; [note('bone',b,r+x,d,v) for x in(12,19,24)]; [note('horn',b,p-12,d,v) for p in CHD[PRG[int(b)]][1]]
def taik(b,v): [note('taiko',b+i/16,[36,41,43,38][i%4],.06,v*g) for i,g in enumerate([1,0,0,.6,.8,0,.6,0,1,0,.5,.7,.9,.5,.7,.8]) if g]
def theme(nm,b,o,v): [note(nm,b+x,p+o,d*.98,v) for x,p,d in THEME[PRG[b]]]
for b in FULL:
    ost(b,86); taik(b,96 if b>=10 else 78); bassn(b,70); note('timp',b,CHD[PRG[b]][0]+12,.2,110)
    if b>=10: pad(b,84,12,1,'choir'); theme('horn',b,-12,104); 
    if b in(0,2,10,12,13,16,17,24,25): brass(b,116); brass(b+.5,104)
    if b>=16: theme('vln',b,0,96); pad(b,80)
for b in(26,26.25,26.5): brass(b,122,.12)
brass(26.75,126,.25); pad(26,96,12,.98,'choir')
for b in(4,5): 
    for x,m in zip(RT,RIFF[PRG[b]]): note('sant',b+x/16,m-12,.2,96 if x in(0,8) else 78); note('sant',b+x/16+1/32,m,.1,44) if x in(0,8) else 0
    note('low',b,CHD[PRG[b]][0]+24,1,46); note('low',b,CHD[PRG[b]][0]+31,1,40)
for b in(6,7,8):   # polka: tuba, accordion
    r,c=CHD[PRG[b]]; 
    for i in(0,2): note('tuba',b+i/4,r+12+(7 if i else 0),.16,104); note('pizz',b+i/4,r+24,.1,90)
    for i in(1,3): [note('acc',b+i/4,p,.10,82) for p in c]
    [note('acc',b+x,p,d*.9,92) for x,p,d in THEME[PRG[b]]]; theme('pizz',b,0,84)
pad(9,62); [note('spic',9+i/16,[60,64,67,72][i%4]+(12 if i>7 else 0),.05,56+i*5) for i in range(11)]; brass(9.25,120,.1); [note('timp',9+i/16,36,.05,50+i*6) for i in range(11)]
for b in(19,20,21): 
    r,c=CHD[PRG[b]]; [note('piano',b+i/8,p,.35,64+10*(i==0)) for i,p in enumerate([r+24,c[0],c[1],c[2],c[1]+12,c[2],c[1],c[0]])]; note('piano',b,r+12,1,58); theme('cello',b,-12,100); note('low',b,r+24,1,44)
    if b>19: theme('vln',b,0,70); pad(b,46)
for b in(22,23): 
    pad(b,82); pad(b,82,12,1,'choir'); theme('horn',b,-12,106); theme('vln',b,0,104); bassn(b,84); r,c=CHD[PRG[b]]; [note('spic',b+i/8,[c[0],c[1],c[2],c[1]][i%4],.1,70+i*2+10*(b-22)) for i in range(8)]
    [note('timp',b+i/4,r+12,.15,84+i*6) for i in range(4)]
def ren(nm):
    m=mido.MidiFile(ticks_per_beat=480); t=mido.MidiTrack(); m.tracks.append(t); t.append(mido.MetaMessage('set_tempo',tempo=500000)); ch,pr=CH[nm]; 
    if ch!=9: t.append(mido.Message('program_change',channel=ch,program=pr))
    t.append(mido.Message('control_change',channel=ch,control=91,value=50)); last=0
    for a,on,p,v in sorted(ev.get(ch,[])): t.append(mido.Message('note_on' if on else 'note_off',channel=ch,note=p,velocity=v,time=max(0,a-last))); last=max(a,last)
    d=tempfile.mkdtemp(); m.save(d+'/a.mid'); subprocess.run(['fluidsynth','-ni','-q','-g','.5','-r',str(SR),'-F',d+'/a.wav','/usr/share/sounds/sf2/FluidR3_GM.sf2',d+'/a.mid'],check=True,capture_output=True); x,_=sf.read(d+'/a.wav'); y=new(); n_=min(L,len(x)); y[:n_]=x[:n_]; return y/(np.percentile(np.abs(y[np.abs(y).max(1)>1e-4]),99)+1e-9) if y.any() else y
G=dict(spic=.17,low=.15,pad=.13,choir=.20,horn=.24,bone=.24,cello=.34,piano=.30,sant=.36,taiko=.26,timp=.20,pizz=.20,vln=.17,acc=.24,tuba=.30)
with ThreadPoolExecutor(3) as ex: ST_=dict(zip(G,ex.map(ren,G)))
orc=sum(ST_[k]*g for k,g in G.items()); orc=hp(orc,70)
ir=rs.normal(size=(int(2.2*SR),2))*np.exp(-np.arange(int(2.2*SR))/SR*2.9)[:,None]; ir=bp(ir,250,6000); ir/=np.sqrt((ir**2).sum(0)); rev=lambda x:np.stack([fftconvolve(x[:,i],ir[:,i])[:L] for i in(0,1)],1)
# side-chain: everything breathes with the kick
sc=np.ones(L); e=1-.62*np.exp(-T(.4)*11)
for k in KT: a=int(k*SR); m=min(len(e),L-a); sc[a:a+m]=np.minimum(sc[a:a+m],e[:m])
sc=sc[:,None]; ge=np.interp(np.arange(L)/SR,[0,7.95,8,19.9,20,37.95,38,47.9,48,54],[1,1,1.4,1.4,1,1,1.4,1.4,1,1])[:,None]; orc=orc*ge; mus=DR*.62+B8*.42*(.35+.65*sc)+lp(CB,9000)*.31*sc+HT*.34+CL*.58+FXM*.42+orc*(.25+.75*sc)+.16*rev(orc+CB*.16+CL*.18)*sc
# ------------------------------------------------ sound effects on the same clock
fx=new(); pt=lambda k,t,x,g=1.,p=0.: put(fx,ST[k]+t,x,g,p)
def boom(d=1.8,far=0): t=T(d); x=lp(N(d),2400 if not far else 420)*np.exp(-t*(4.2 if not far else 2.4))*1.6+lp(N(d),180)*np.exp(-t*2.4)*4+np.sin(2*np.pi*(40*t+30*(1-np.exp(-t*9))/9))*np.exp(-t*4); x=np.tanh(x*.9); x[:30]*=np.linspace(0,1,30); return x/np.abs(x).max()
def cannon(): d=1.1; t=T(d); x=N(d)*np.exp(-t*34)*1.3+lp(N(d),1200)*np.exp(-t*8)*1.8+np.sin(2*np.pi*(52*t+90*(1-np.exp(-t*24))/24))*np.exp(-t*9)*1.3; x=np.tanh(x*1.6); x[:8]*=np.linspace(0,1,8); return x/np.abs(x).max()
def step(h=1.): d=.22; t=T(d); return (lp(N(d),420)*np.exp(-t*26)*3+np.sin(2*np.pi*58*t)*np.exp(-t*22))*h
def growl(d=.9,f=62): t=T(d); fm=f*(1+.12*np.sin(2*np.pi*3*t))*(1+.25*np.sin(np.pi*t/d)); s=np.cumsum(fm)/SR; x=(2*(s%1)-1)*(1+.7*np.sin(2*np.pi*27*t)); x=bp(x,120,520)*2+bp(x,700,1500)*.8+bp(N(d),300,2200)*.25*(1+np.sin(2*np.pi*27*t)); return np.tanh(x*2)*np.sin(np.pi*t/d)**.6
def thud(f=120,d=.25): t=T(d); x=np.sin(2*np.pi*(f*t+f*(1-np.exp(-t*30))/30))*np.exp(-t*20)+bp(N(d),400,3000)*np.exp(-t*60)*.8; return np.tanh(x*1.5)
def bed(a,z,x,g): d=z-a; x=x(d+.3); t=T(d+.3); e=np.minimum(1,np.minimum(t/.08,np.maximum(0,d+.3-t)/.28)); put(fx,a,x[:len(e)]*e,g)
wind=lambda d: bp(N(d),180,900)*(.6+.4*np.sin(2*np.pi*.35*T(d))); fire=lambda d: bp(N(d),90,700)*.6
def motor(d): t=T(d); return lp(N(d),500)*np.maximum(0,np.sin(2*np.pi*24*t))**3*2+.4*np.sin(2*np.pi*48*t)*np.maximum(0,np.sin(2*np.pi*24*t))
for k,l in BOOMS.items(): [pt(k,t,boom(far=g<.55),.75*g,rs.uniform(-.35,.35)) for t,g in l]
for k,l in GUNS.items(): [pt(k,t,cannon(),.95 if k!='s26' else .5,[-.3,.25,-.1,.35][i%4]) for i,t in enumerate(l)]
for k in('s01','s14','s15','s16','s20','s26'): [pt(k,i*.5,step(),.7) for i in range(int(DUR.get(k,1)*4))]
pt('s04',.0,growl(1.3,58),.55); pt('s02',.55,growl(.6,70),.30); pt('s14',.9,growl(.7,64),.45); pt('s20',1.0,growl(.8,58),.5); pt('s24',2.9,growl(.6,84),.22)
pt('s07',0,thud(90),.4); pt('s07',1.,thud(80),.5); pt('s10',.5,thud(110,.4),1.2); pt('s10',.5,boom(.8),.35); pt('s10',1.5,thud(180),.4); pt('s14',1.,thud(140),.5); pt('s17',.5,thud(150),.6); pt('s22',0,thud(200),.4)
bed(ST['s05'],ST['s06'],wind,.16); bed(ST['s08'],ST['s09'],motor,.30); bed(ST['s09'],ST['s10'],wind,.14); bed(ST['s23'],ST['s25'],wind,.17); bed(ST['s19'],ST['s20'],fire,.25); bed(ST['s13'],ST['s15'],fire,.10); bed(0,ST['s05'],fire,.08); bed(ST['s25'],ST['s26'],wind,.07)
t=T(1.6); pt('s09',.25,(np.sin(2*np.pi*116*t)+np.sin(2*np.pi*146*t)*.8+.4*np.sin(2*np.pi*232*t))*np.minimum(1,t/.12)*np.clip((1.6-t)/.4,0,1),.10)   # ship's horn
fx=hp(fx+.10*rev(fx),40)
if len(sys.argv)>2 and sys.argv[2]=='stems': sf.write(sys.argv[1]+'.fx.wav',fx,SR); sf.write(sys.argv[1]+'.mus.wav',mus,SR)
x=mus*(1-.0)+fx*.34; x=hp(x,26); x/=np.percentile(np.abs(x),99.8); x=np.tanh(x*1.05); f=int(.08*SR); x[-f:]*=np.linspace(1,0,f)[:,None]; x*=.80/np.abs(x).max(); sf.write(sys.argv[1],x,SR)
import json; KT=sorted([[t,1.] for t in KT]+[[ST['s07'],.6],[ST['s07']+1,.8],[ST['s10']+.5,1.],[ST['s10']+1.5,.7],[ST['s15'] and 15*BAR,1.4],[15*BAR+.5,.35],[15*BAR+1.,.35],[15*BAR+1.5,.35],[ST['s25']+2.,.6]]); json.dump(KT,open(sys.argv[1]+'.kicks.json','w')); print('ok',len(x)/SR)
