import sys,os,re,difflib,librosa;from cbx import *;from script import L as LL
from faster_whisper import WhisperModel
W=WhisperModel('wh',compute_type='int8',cpu_threads=2);k=int(sys.argv[1]);os.makedirs('raw',exist_ok=True)
nm=lambda s:re.sub('[^a-z ]','',s.lower()).split()
for i,(c,b,sp,t,ex) in enumerate(LL):
    if i%2!=k or os.path.exists(f'raw/{i:02d}.wav'):continue
    best=None
    for sd in range(3):
        x=tts(t,f'ref_{sp}.wav',ex,.7,sd);y=librosa.resample(x,orig_sr=24000,target_sr=16000);h=''.join(s.text for s in W.transcribe(y,language='en')[0]);r=difflib.SequenceMatcher(None,''.join(nm(t)),''.join(nm(h))).ratio()
        d=len(x)/24000
        if best is None or r>best[0]+.03:best=(r,d,h,x)
        if r>.96 and sd>=0:break
    sf.write(f'raw/{i:02d}.wav',best[3],24000);print(i,c,sp,round(best[0],2),round(best[1],2),best[2],flush=True)
