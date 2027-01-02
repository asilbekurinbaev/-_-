import sys,re,difflib,librosa;from cbx import *;from script import L as LL
from faster_whisper import WhisperModel
W=WhisperModel('wh',compute_type='int8',cpu_threads=2);nm=lambda s:re.sub('[^a-z]','',s.lower())
for a in sys.argv[1:]:
    i=int(a);c,b,sp,t,ex=LL[i];best=None
    for sd in range(5,9):
        x=tts(t,f'ref_{sp}.wav',ex,.7,sd);h=''.join(s.text for s in W.transcribe(librosa.resample(x,orig_sr=24000,target_sr=16000),language='en')[0]);r=difflib.SequenceMatcher(None,nm(t),nm(h)).ratio();print(i,sd,round(r,2),round(len(x)/24000,2),h,flush=True)
        if best is None or r>best[0]:best=(r,x)
        if r>.97:break
    sf.write(f'raw/{i:02d}.wav',best[1],24000)
