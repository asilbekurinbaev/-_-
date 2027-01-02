import time;from cbx import *
for n,t in[('ragnar',"Good. Then he has cut it in half for us."),('skald',"This is Paris. And this is the man who broke it."),('bjorn',"Father! The king has an army on both banks.")]:
    a=time.time();x=tts(t,f'ref_{n}.wav',.8,.7);sf.write(f'c_{n}.wav',x,24000);print(n,len(x)/24000,time.time()-a,flush=True)
from faster_whisper import WhisperModel
import librosa,glob
w=WhisperModel('small.en',compute_type='int8')
for f in ['c_ragnar.wav','c_skald.wav','c_bjorn.wav','am_onyx.wav','ref_ragnar.wav','ref_skald.wav']:
    y,sr=librosa.load(f,sr=16000);f0=librosa.pyin(y,fmin=45,fmax=300,sr=sr)[0];print(f,round(float(np.nanmedian(f0))),''.join(s.text for s in w.transcribe(y)[0]),flush=True)
