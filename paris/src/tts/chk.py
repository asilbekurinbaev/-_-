import sys,librosa,numpy as np
from faster_whisper import WhisperModel
w=WhisperModel('wh',compute_type='int8')
for f in sys.argv[1:]:
    y,sr=librosa.load(f,sr=16000);f0=librosa.pyin(y,fmin=45,fmax=300,sr=sr)[0];print(f,round(len(y)/sr,2),round(float(np.nanmedian(f0))),round(float(np.nanstd(f0))),''.join(s.text for s in w.transcribe(y,language='en')[0]),flush=True)
