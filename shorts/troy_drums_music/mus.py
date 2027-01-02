import numpy as np,subprocess
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
BT=.7109;H=BT/2;SB0=.4330;R=SB0/H;OFF=.05;F=2028
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','../../ref6/full.wav','-af',f'atrim=0:15.3,rubberband=tempo={R:.6f}:transients=crisp:detector=percussive:window=short:pitchq=quality','-ar','44100','fast.wav'],check=True)
SR,S0=wavfile.read('fast.wav');S0=S0/32768;N=int(round(F/30*SR));print('speed',round(R,3),'len',len(S0)/SR)
bd=lambda z:np.abs(sosfiltfilt(butter(2,[30,140],'band',fs=SR,output='sos'),z))
def onset(z,c,w=.09):
    k=int(.006*SR);h=int(.02*SR);a=max(0,int((c-w)*SR));y=np.convolve(bd(z[a:int((c+w+.03)*SR)]),np.ones(k)/k,'same');d=np.maximum(0,y[h:]-y[:-h]);return a/SR+(np.argmax(d)+h/2)/SR
g=S0.mean(1);S1=.283/R;S1+=np.median([onset(g,S1+H*k)-(S1+H*k) for k in range(1,32)])-.012;print('first stroke',round(S1,3))
# (source strokes, gain, muffled) ; two strokes for each beat of the film
ARR=[((0,8),1,0),((24,32),1,0),((8,24),.85,0),((24,28),.85,0),((8,22),.66,0),((0,8),.5,420),((8,18),.8,0),((0,8),.42,300),((6,8),.5,500),
((16,32),1.06,0),((8,16),1.06,0),((24,28),1.06,0),((0,8),1.08,0),((24,30),1.08,0),((26,32),1.0,0),((16,32),1.12,0),((0,8),1.05,0),((8,16),1.12,0),((24,32),1.12,0),((0,8),1.1,0),((28,32),1.05,0),((8,20),.8,0),((20,22),.8,0)]
m=np.zeros((N+SR*2,2));x=int(.008*SR);o=0;J=[]
for (a,b),gn,lpf in ARR:
    i0=int((S1+H*a)*SR)-x;i1=int((S1+H*b)*SR)+x;s=S0[max(0,i0):i1].copy()
    if i0<0:s=np.pad(s,((-i0,0),(0,0)))
    s*=.19*gn/np.sqrt((s**2).mean())
    if lpf:s=sosfiltfilt(butter(2,lpf,'low',fs=SR,output='sos'),s,axis=0)
    w=np.linspace(0,1,2*x)[:,None];s[:2*x]*=np.sin(w*np.pi/2);s[-2*x:]*=np.cos(w*np.pi/2)
    p=int((OFF+H*o)*SR)-x;s=s[max(0,-p):];p=max(0,p);m[p:p+len(s)]+=s;J.append(o/2);o+=b-a
print('joins at beats',J,'total',o/2);m=m[:N]
pk=np.percentile(np.abs(m),99.95);m=m/pk*.9;m=np.where(np.abs(m)>.8,np.sign(m)*(.8+.18*np.tanh((np.abs(m)-.8)/.18)),m);wavfile.write('score.wav',SR,(m*32767).astype(np.int16))
off=np.array([onset(m.mean(1),OFF+H*k,.07)-(OFF+H*k) for k in range(1,188)])*1000;print('drum vs film beat ms: median %.0f p10 %.0f p90 %.0f'%(np.median(off),*np.percentile(off,[10,90])))
