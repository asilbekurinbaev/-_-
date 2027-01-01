import numpy as np,json,onnxruntime as ort,espeakng_loader,re,soundfile as sf
from phonemizer.backend.espeak.wrapper import EspeakWrapper
from phonemizer import phonemize
EspeakWrapper.set_library(espeakng_loader.get_library_path())
try: EspeakWrapper.set_data_path(espeakng_loader.get_data_path())
except AttributeError: EspeakWrapper.data_path=espeakng_loader.get_data_path()
V=json.load(open('tok.json'))['model']['vocab'];S=ort.InferenceSession('kokoro.onnx')
def norse(p,k=1):
    p=p.replace('ɹ','r').replace('ɚ','ər').replace('ɝ','ɜr').replace('ɾ','t')
    if k: p=p.replace('w','v').replace('ð','d')
    if k>1:p=p.replace('θ','t').replace('z','s').replace('ɪŋ','ɪnɡ')
    return p.replace('oʊ','oː').replace('eɪ','eː').replace('əʊ','oː')
def ph(t,lang='en-us'):return phonemize(t,language=lang,backend='espeak',preserve_punctuation=True,with_stress=True).strip()
def say(t,voice,speed=1,k=1,raw=None):
    p=raw or norse(ph(t),k) if k>=0 else ph(t);ids=[V[c] for c in p if c in V]
    if isinstance(voice,str):voice={voice:1}
    st=sum(np.fromfile(v+'.bin',np.float32).reshape(-1,1,256)*w for v,w in voice.items())
    return S.run(None,{'input_ids':np.array([[0]+ids+[0]],np.int64),'style':st[len(ids)].astype(np.float32),'speed':np.array([speed],np.float32)})[0].ravel(),p
