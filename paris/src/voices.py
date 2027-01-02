# post-production of the voices: lower, bigger, rougher. raw/NN.wav -> vox/NN.wav (44100)
import os,numpy as np,parselmouth,soundfile as sf,librosa
from parselmouth.praat import call
from pedalboard import *
import sys;sys.path.insert(0,'tts')
from script import L
P=dict(ragnar=(98,.86,1.0,9),skald=(90,.88,.95,3),bjorn=(128,.94,1.0,5),king=(142,1.0,1.05,1),captain=(150,1.0,1.0,2))
def proc(i,sp):
    y,sr=librosa.load(f'tts/raw/{i:02d}.wav',sr=44100);y,_=librosa.effects.trim(y,top_db=38);m,fr,rg,dr=P[sp]
    s=parselmouth.Sound(y.astype(np.float64),sr);s=call(s,'Change gender',60,400,fr,m,rg,1.0);y=np.array(s.values[0],np.float32)
    ch=[HighpassFilter(65),LowShelfFilter(170,4.5 if sp in('ragnar','skald') else 1.5),PeakFilter(420,-2.0,1),PeakFilter(2900,3.5,.8),Compressor(-24,3.5,4,90)]
    y=Pedalboard(ch)(y,44100)
    y=y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.13
    d=Pedalboard([Distortion(dr)])(y,44100);d=d/np.abs(d).max()*np.abs(y).max();mixk={'ragnar':.38,'bjorn':.22,'skald':.14}.get(sp,.08);y=y*(1-mixk)+d*mixk
    y=np.concatenate([y,np.zeros(int(.7*44100),np.float32)]);y=Pedalboard([Reverb(room_size=.32,damping=.6,wet_level=.10,dry_level=.95,width=.8)])(np.stack([y,y]),44100)
    y=y/np.sqrt((y[np.abs(y)>.02]**2).mean())*.14;return np.tanh(y*1.1).T
os.makedirs('vox',exist_ok=True)
for i,(c,b,sp,t,ex) in enumerate(L):
    r=f'tts/raw/{i:02d}.wav'
    if os.path.exists(r) and (not os.path.exists(f'vox/{i:02d}.wav') or os.path.getmtime(r)>os.path.getmtime(f'vox/{i:02d}.wav')):sf.write(f'vox/{i:02d}.wav',proc(i,sp),44100)
