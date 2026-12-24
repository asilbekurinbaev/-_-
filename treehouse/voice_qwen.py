# Narration takes with Qwen3-TTS CustomVoice (Apache 2.0), speaker Ryan. usage: voice_qwen.py 0|1  (odd/even lines, run both side by side)
# needs lines6.py (start, slot, text), the model in v7/m17 and an output folder v8/vo
import os,sys,time,torch,soundfile as sf
sys.path.insert(0,'v8'); torch.set_num_threads(2)
from lines6 import L
from qwen_tts import Qwen3TTSModel
m=Qwen3TTSModel.from_pretrained('v7/m17',device_map='cpu',dtype=torch.bfloat16)
I="Весёлый живой рассказчик на YouTube: энергично, с юмором, яркая интонация, с лёгкой иронией."
p=int(sys.argv[1])
for k in range(3):
    for i,(_,r,s) in enumerate(L,1):
        f=f'v8/vo/{i:02d}_{k}.wav'
        if i%2!=p or os.path.exists(f): continue
        t=time.time();torch.manual_seed(10*k+i)
        w,sr=m.generate_custom_voice(text=s.replace('\u0301',''),language='Russian',speaker='Ryan',instruct=I,max_new_tokens=int(r*12.5*1.9)+10)
        sf.write(f,w[0],sr);print(i,k,f'{len(w[0])/sr:.1f}/{r}',round(time.time()-t),flush=True)
