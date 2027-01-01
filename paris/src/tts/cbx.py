import numpy as np,onnxruntime as ort,librosa,soundfile as sf
from tokenizers import Tokenizer
so=ort.SessionOptions();so.intra_op_num_threads=2
L=lambda f:ort.InferenceSession('cb/'+f+'.onnx',so)
EM,LM,SE,CD=L('embed_tokens'),L('language_model_q4'),L('speech_encoder'),L('conditional_decoder');TK=Tokenizer.from_file('cb/tokenizer.json');_v={}
def voice(p):
    if p not in _v:_v[p]=SE.run(None,{'audio_values':librosa.load(p,sr=24000)[0][None].astype(np.float32)})
    return _v[p]
def tts(text,ref,ex=.7,temp=.0,seed=0,mx=420,rp=1.2):
    rng=np.random.default_rng(seed);ids=np.array([TK.encode(text).ids],np.int64);pos=np.where(ids>=6561,0,np.arange(ids.shape[1])[None]-1).astype(np.int64)
    ce,pt,xv,pf=voice(ref);inp=dict(input_ids=ids,position_ids=pos,exaggeration=np.array([ex],np.float32));gen=[6561]
    pk={f'past_key_values.{l}.{k}':np.zeros((1,16,0,64),np.float32) for l in range(30) for k in('key','value')};am=None
    for i in range(mx):
        e=EM.run(None,inp)[0]
        if i==0:e=np.concatenate((ce,e),1);am=np.ones((1,e.shape[1]),np.int64)
        lo,*pr=LM.run(None,dict(inputs_embeds=e,attention_mask=am,**pk));s=lo[0,-1].astype(np.float64)
        u=np.unique(gen);s[u]=np.where(s[u]<0,s[u]*rp,s[u]/rp)
        if temp>0:
            q=s/temp;q-=q.max();p=np.exp(q);p[p<.05]=0;p/=p.sum();n=int(rng.choice(len(p),p=p))
        else:n=int(s.argmax())
        gen.append(n)
        if n==6562:break
        inp['input_ids']=np.array([[n]],np.int64);inp['position_ids']=np.array([[i+1]],np.int64);am=np.concatenate([am,np.ones((1,1),np.int64)],1)
        for k,v in zip(pk,pr):pk[k]=v
    t=np.concatenate([pt,np.array([gen[1:-1]],np.int64)],1)
    return CD.run(None,dict(speech_tokens=t,speaker_embeddings=xv,speaker_features=pf))[0].squeeze()
