import sys,json,re,os;CH=int(sys.argv[1]);exec(open('sfx.py').read())
sys.path.insert(0,'tts');from script import L as LN;import soundfile as sf
BT_=.7109;vox=np.zeros((N,2));V=[]
def chunks(t):
    ps=[p.strip() for p in re.findall(r'[^.!?]+[.!?]+',t)] or [t];out=[]
    for p in ps:
        if out and len(out[-1])+len(p)<44:out[-1]+=' '+p
        elif len(p)>58:
            q=p.split(', ');a='';
            for k,x in enumerate(q):
                x=x+(',' if k<len(q)-1 else '')
                if a and len(a)+len(x)>50:out.append(a);a=x
                else:a=(a+' '+x).strip()
            out.append(a)
        else:out.append(p)
    return out
dur0=lambda y:max(np.nonzero(np.abs(y[:,0])>.02)[0])/SR
last=-9
for i,(c,b,sp,t,ex) in enumerate(LN):
    if c!=CH or not os.path.exists(f'vox/{i:02d}.wav'):continue
    y,_=sf.read(f'vox/{i:02d}.wav');d=dur0(y);b=max(b,last+.35);j=int(tb(b)*SR);n=min(len(y),N-j);vox[j:j+n]+=y[:n]
    e=[float(np.sqrt((y[int(k*SR/30):int((k+1)*SR/30),0]**2).mean())) for k in range(int(d*30)+1)];mx=max(e);e=[round(min(1,x/mx*1.2),2) for x in e]
    b1=b+d/BT_;last=b1;cs=chunks(t.replace('Ragnar told his men, to','Ragnar told his men to').replace('called him, Ragnar','called him Ragnar'));tot=sum(len(q)+4 for q in cs);x=b;cap=[]
    for q in cs:
        w=(len(q)+4)/tot*(b1-b);cap.append([round(x,2),round(x+w+(.5 if q is cs[-1] else 0),2),('' if sp=='skald' else '“')+q+('' if sp=='skald' else '”')]);x+=w
    V.append(dict(b0=round(b,3),b1=round(b1,3),sp=sp,e=e,cap=cap));print(i,sp,round(b,1),round(b1,1),t[:50])
json.dump(V,open(f'vo{CH}.json','w'))
exec(open(f'ev{CH}.py').read())
env=np.abs(vox).max(1);k=int(.05*SR);env=np.convolve(env,np.ones(k)/k,'same');g=np.minimum(1,env/.05);from scipy.ndimage import maximum_filter1d,uniform_filter1d
g=uniform_filter1d(maximum_filter1d(g,int(.45*SR)),int(.22*SR))[:,None]
# the music is taken down under the words, and its middle a little more, so the words stay clear
mb=np.stack([bp(m[:,c],350,3200) for c in(0,1)],1);mus=m*(1-.62*g)-mb*(.18*g)
out=mus*.86+fx*.40*(1-.5*g)+vox*1.12;pk=np.abs(out).max()
sp_=g[:,0]>.9;r=lambda x,q:round(20*np.log10(x[q].std()+1e-9),1)
print('under words: voice',r(vox*1.12,sp_),'music',r(mus*.86,sp_),'fx',r(fx*.4,sp_),'| elsewhere music',r(mus*.86,~sp_),'fx',r(fx*.4,~sp_),'peak',pk.round(2))
out=np.where(np.abs(out)>.8,np.sign(out)*(.8+.17*np.tanh((np.abs(out)-.8)/.17)),out);wavfile.write(f'snd{CH}.wav',SR,(out*32767).astype(np.int16))
