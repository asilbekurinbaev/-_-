import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfiltfilt
SR,S0=wavfile.read('../ref5/full.wav');S0=S0.astype(float)/32768
BT=13/30;SB=.4330;S1=.283   # source: beat k starts (attack) at S1+SB*k
T0=0.0;NB=144;F=NB*13;N=int(F/30*SR)
# (source beat from, to) ; all joins on a drum stroke
ARR=[(0,8),(8,32),(0,8),(16,32),(8,16),(24,32),(0,8),(16,32),(8,24),(0,8),(24,32),(16,32)]
assert sum(b-a for a,b in ARR)==NB,sum(b-a for a,b in ARR)
m=np.zeros((N+SR,2));x=int(.010*SR);o=0
def rms(a,b):
    s=S0[int((S1+SB*a)*SR):int((S1+SB*b)*SR)];return np.sqrt((s**2).mean())
for a,b in ARR:
    i0=int((S1+SB*a)*SR)-x;i1=int((S1+SB*b)*SR)+x   # .01 s fades just ahead of the stroke
    s=S0[max(0,i0):i1].copy();w=np.linspace(0,1,2*x)[:,None]
    s[:2*x]*=np.sin(w*np.pi/2);s[-2*x:]*=np.cos(w*np.pi/2)
    s*=.17/rms(a,b)
    p=int((T0+BT*o)*SR)-x
    if p<0:s=s[-p:];p=0
    m[p:p+len(s)]+=s;o+=b-a
m=m[:N]
if __name__=='__main__':
    wavfile.write('mus.wav',SR,(np.clip(m/np.abs(m).max()*.9,-1,1)*32767).astype(np.int16))
    y=np.abs(sosfiltfilt(butter(2,[30,140],'band',fs=SR,output='sos'),m.mean(1)));k=int(.006*SR);e=np.convolve(y,np.ones(k)/k,'same');h=int(.02*SR)
    d=np.maximum(0,e[h:]-e[:-h]);off=[]
    for b in range(NB):
        c=int((T0+BT*b)*SR);a=max(0,c-int(.09*SR));q=d[a:c+int(.12*SR)];off.append((a+np.argmax(q)+h/2)/SR-(T0+BT*b))
    off=np.array(off)*1000;print('offset ms: median %.0f'%np.median(off),'p10 %.0f p90 %.0f'%(np.percentile(off,10),np.percentile(off,90)),N/SR)
    j=np.cumsum([b-a for a,b in ARR])[:-1]
    for q in j:
        c=int((T0+BT*q)*SR);print(q,'jump',round(float(np.abs(np.diff(m.mean(1)[c-900:c+200])).max()),3),end=' | ')
