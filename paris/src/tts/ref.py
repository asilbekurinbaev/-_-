from k import *;import librosa
txt="Listen to me, brothers! The river is ours tonight. We row, we fight, and we do not turn back. Tell the king that the North is here."
for n,v,sp,r in[('ragnar',{'am_fenrir':.6,'am_onyx':.4},.95,.84),('skald',{'bm_lewis':.6,'am_onyx':.4},.98,.86),('bjorn',{'am_michael':.5,'am_fenrir':.5},1,.95)]:
    x,_=say(txt,v,sp/r*.92,2);y=librosa.resample(x,orig_sr=24000,target_sr=int(24000/r));sf.write(f'ref_{n}.wav',y/abs(y).max()*.8,24000);print(n,len(y)/24000)
for n,v,sp,r,t in[('king',{'bm_fable':.6,'bm_george':.4},.95,1.0,-1),('captain',{'bm_daniel':.7,'am_eric':.3},1.0,.94,-1)]:
    x,_=say("I am the king of the Franks, and this is holy ground. My soldiers will stand on the walls until the last man. Do you hear me? Until the last man!",v,sp/r,t);y=librosa.resample(x,orig_sr=24000,target_sr=int(24000/r));sf.write(f'ref_{n}.wav',y/abs(y).max()*.8,24000)
