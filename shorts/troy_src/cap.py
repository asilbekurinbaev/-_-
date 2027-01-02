# captions on every frame that is not part of a join: python3 cap.py nocap_dir caps_dir trans_dir out_dir cuts.json first last
import cv2,numpy as np,json,sys,os
from multiprocessing import Pool
sys.argv,A=sys.argv[:6],sys.argv
import trans
def init():
    sys.argv=['x',A[1],A[1],A[2],A[4],A[5]];trans.init()
def one(f):
    o=f'{A[4]}/{f:04d}.jpg';t=f'{A[3]}/{f:04d}.jpg';s=f'{A[1]}/{f:04d}.jpg'
    if os.path.exists(o):return 0
    if os.path.exists(t):os.link(t,o);return 1
    b=(f/30-trans.T0)/trans.BT
    if not any(c[0]<=b<c[1] for c in trans.CAPS):os.link(s,o);return 1
    im=trans.capov(cv2.imread(s).astype(np.float32)/255,f);cv2.imwrite(o,(np.clip(im,0,1)*255+.5).astype(np.uint8),[cv2.IMWRITE_JPEG_QUALITY,95]);return 1
if __name__=='__main__':
    os.makedirs(A[4],exist_ok=True)
    with Pool(int(os.environ.get('P',4)),initializer=init) as p:print(sum(p.map(one,range(int(A[6]),int(A[7])+1),chunksize=8)))
