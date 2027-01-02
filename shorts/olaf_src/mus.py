import numpy as np,subprocess
from scipy.io import wavfile
SR=44100;BAR=2.4742;TB=2.4
# tempo 97 -> 100 bpm, pitch kept
subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-i','../ref7/full.wav','-af','rubberband=tempo=%.6f:transients=crisp:pitchq=quality'%(BAR/TB),'st.wav'],check=True)
sr,S0=wavfile.read('st.wav');S0=S0.astype(float)/32768;k=TB/BAR
# refine the downbeat of the drop on the stretched file
from scipy.signal import butter,sosfiltfilt
y=np.abs(sosfiltfilt(butter(2,[30,140],'band',fs=SR,output='sos'),S0.mean(1)));e=np.convolve(y,np.ones(260)/260,'same');h=int(.012*SR);d=np.maximum(0,e[h:]-e[:-h])
best=max(((sum(d[int((t0+TB*(n+q/16))*SR)-h//2] for n in range(6) for q in(0,3,6))),t0) for t0 in np.arange(17.965*k-.09,17.965*k+.09,.001));D0=best[1];print('D0',D0,'expected',17.965*k)
D=lambda n:D0+TB*n
I=lambda n:D0-TB*(4-n)   # I1..I3 : the quiet bars before the drop
ARR=[D(0),D(1),D(2),D(3),D(4),D(5),D(6),D(3),D(0),D(1),D(2),D(3),I(1),I(2),I(3),D(0),D(1),D(2),D(3),D(4),D(5),D(6),D(3),D(0),D(1),D(2),D(3)]
NB=27;assert len(ARR)==NB;N=int(NB*TB*SR);m=np.zeros((N+SR,2));x=int(.008*SR);pre=int(.012*SR)
# merge neighbours that are contiguous in the source, cross-fade just ahead of the stroke elsewhere
i=0
while i<NB:
    j=i
    while j+1<NB and abs(ARR[j+1]-ARR[j]-TB)<1e-6:j+=1
    a=int(ARR[i]*SR)-pre-x;b=int((ARR[j]+TB)*SR)-pre+x
    s=S0[max(0,a):b].copy();w=np.sin(np.linspace(0,1,2*x)*np.pi/2)[:,None];s[:2*x]*=w;s[-2*x:]*=w[::-1]
    p=int(i*TB*SR)-pre-x
    if p<0:s=s[-p:];p=0
    m[p:p+len(s)]+=s;print('bars',i,'-',j,'src %.2f-%.2f'%(ARR[i],ARR[j]+TB));i=j+1
# tail wraps onto the head so the loop is closed
m=m[:N]
wavfile.write('mus.wav',SR,(np.clip(m/np.abs(m).max()*.9,-1,1)*32767).astype(np.int16))
y=np.abs(sosfiltfilt(butter(2,[30,140],'band',fs=SR,output='sos'),m.mean(1)));e=np.convolve(y,np.ones(260)/260,'same');d=np.maximum(0,e[h:]-e[:-h]);off=[]
for n in range(NB):
    if 12<=n<=14:continue
    for q in(0,3,6):
        c=int(TB*(n+q/16)*SR);a=max(0,c-int(.06*SR));off.append((a+np.argmax(d[a:c+int(.07*SR)])+h/2)/SR-c/SR)
off=np.array(off)*1000;print('kick offset ms median %.0f p10 %.0f p90 %.0f'%(np.median(off),*np.percentile(off,[10,90])),N/SR)
print('rms',' '.join('%.2f'%m[int(n*TB*SR):int((n+1)*TB*SR)].std() for n in range(NB)))
