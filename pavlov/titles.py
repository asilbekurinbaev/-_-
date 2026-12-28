"""python titles.py PNGDIR lang(en|uz) out.mp4 audio.wav : big animated captions over the graded frames"""
import sys,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=720,1280,24; BAR=60/108*4; HERE=os.path.dirname(os.path.abspath(__file__)); F=os.environ.get('INTER',HERE+'/Inter.ttf')
w,r,b=(255,255,255),(228,48,88),(200,214,248)
# shot, start, end (parts of the shot), en lines, uz lines ; a line may carry its own onset (part of the caption) as 4th item ; '#a-b' = running counter
D1=lambda a,b_:([('ONE MORE DAY.',r,62),('#%d-%d'%(a,b_),w,210)],[('ЯНА БИР КУН.',r,62),('#%d-%d'%(a,b_),w,210)])
T=[('s01',0,.5,[('STALINGRAD, 1942',b,60),('ONE HOUSE.',w,104,0.)],[('СТАЛИНГРАД, 1942-ЙИЛ',b,54),('БИТТА УЙ.',w,108,0.)]),('s01',.5,1,[('ABOUT 30 MEN.',r,92)],[('30 ГА ЯҚИН АСКАР.',r,76)]),
('s02',.0,1,[('AN ARMY',w,104),('IN FRONT OF THEM.',r,76)],[('ҚАРШИСИДА',w,96),('БУТУН ҚЎШИН.',r,90)]),
('s03',0,.5,[('TANKS.',w,128)],[('ТАНКЛАР.',w,116)]),('s03',.5,1,[('TANKS.',w,128,0.),('INFANTRY.',r,112,0.)],[('ТАНКЛАР.',w,116,0.),('ПИЁДАЛАР.',r,108,0.)]),
('s04',0,1,[('AND STILL',w,88),('THEY HELD IT',w,88,.25),('FOR 58 DAYS.',r,100,.5)],[('УЛАР УЙНИ',w,88),('58 КУН',r,130,.25),('ҲИМОЯ ҚИЛДИ.',w,84,.5)]),
('s05',0,1,[('SEPTEMBER 1942',b,60),('4 SCOUTS',w,100,.25),('SLIPPED INSIDE.',r,82,.5)],[('1942-ЙИЛ, СЕНТЯБРЬ',b,54),('4 РАЗВЕДКАЧИ',w,82,.25),('ИЧКАРИГА КИРДИ.',r,72,.5)]),
('s06',0,1,[('SERGEANT PAVLOV',w,74),('TOOK THE HOUSE.',r,80)],[('СЕРЖАНТ ПАВЛОВ',w,74),('УЙНИ ЭГАЛЛАДИ.',r,78)]),
('s07',0,1,[('FAMILIES WERE',w,82),('HIDING IN',w,82,.25),('THE BASEMENT.',r,86,.5)],[('ЕРТЎЛАДА',w,96),('ОИЛАЛАР',w,96,.25),('ЯШИРИНГАН ЭДИ.',r,74,.5)]),
('s08',0,1,[('THEN',b,72),('HELP CAME.',w,106,.3)],[('КЕЙИН',b,72),('ЁРДАМ КЕЛДИ.',w,88,.3)]),
('s09',0,1,[('ONE OF THEM',b,80),('CAME FROM',w,86,.3),('UZBEKISTAN.',r,102,.5)],[('УЛАРДАН БИРИ',b,78),('ЎЗБЕК',w,112,.3),('ЙИГИТИ ЭДИ.',r,94,.5)]),
('s10',0,1,[('MINES.',w,130)],[('МИНАЛАР.',w,112)]),('s11',0,1,[('MACHINE GUNS.',r,88)],[('ПУЛЕМЁТЛАР.',r,92)]),
('s12',0,1,[('AT DAWN',b,80),('THE TANKS CAME.',w,76,.4)],[('ТОНГДА',b,80),('ТАНКЛАР КЕЛДИ.',w,76,.4)]),
('s13',0,1,[('HE LET THEM',w,88),('COME CLOSER.',r,88)],[('У ЯҚИНРОҚ',w,90),('КЕЛИШИНИ КУТДИ.',r,72)]),('s14',.18,1,[('FIRE!',r,180)],[('ЎТ ОЧ!',r,160)]),
('s16',0,1,[('THE TANKS',w,96),('BURNED.',r,126)],[('ТАНКЛАР',w,104),('ЁНДИ.',r,130)]),
('s17',0,1)+D1(9,14),('s18',0,1)+D1(23,28),('s19',0,1)+D1(41,46),('s20',0,1)+D1(52,57),
('s21',0,1,[('DAY AND NIGHT.',w,82),('UNDER FIRE.',r,104)],[('КЕЧАЮ КУНДУЗ.',w,82),('ЎТ ОСТИДА.',r,104)]),
('s22',0,1,[('DAY',w,76),('58',r,210,0.),('THE HOUSE STOOD.',w,72,.5)],[('58-КУН.',r,150),('УЙ ЖОЙИДА ТУРАРДИ.',w,66,.5)]),
('s23',0,1,[('3 DEFENDERS',w,88),('NEVER CAME HOME.',b,70)],[('3 ҲИМОЯЧИ',w,94),('УЙИГА ҚАЙТМАДИ.',b,72)]),
('s24',0,.5,[('BUT HE',w,96),('WENT HOME.',b,96)],[('У ЭСА',w,96),('УЙИГА ҚАЙТДИ.',b,80)]),('s24',.5,1,[('AND RAISED',w,88),('14 CHILDREN.',r,96)],[('14 ФАРЗАНД',r,94),('ТАРБИЯЛАДИ.',w,86)]),
('s25',0,1,[('KAMOLJON',r,104),('TURGUNOV',r,104,.12),('THE LAST DEFENDER.',w,68,.5)],[('КОМОЛЖОН',r,100),('ТУРҒУНОВ',r,102,.12),('ОХИРГИ ҲИМОЯЧИ.',w,74,.5)]),
('s26',.0,1,[('ONE HOUSE.',w,98),('58 DAYS.',w,98,.3333),('NEVER SURRENDERED.',r,68,.6667)],[('БИТТА УЙ.',w,98),('58 КУН.',w,98,.3333),('ТАСЛИМ БЎЛМАДИ.',r,76,.6667)])]
if os.environ.get('STORY'): sys.path.insert(0,HERE); CM_=__import__('captions_'+os.environ['STORY']); T=CM_.T; BAR=getattr(CM_,'BAR',BAR)   # another film's captions
SX=.86
def word(tx,col,sz):
    f=ImageFont.truetype(F,sz); f.set_variation_by_axes([32,760]) ; bb=f.getbbox(tx); p=30; im=Image.new('L',(int((bb[2]-bb[0])*1.05)+2*p,int(sz*1.1)+2*p),0); d=ImageDraw.Draw(im); x=p-bb[0]
    x=float(x)
    for c in tx: d.text((x,p-sz*.12),c,font=f,fill=255); x+=f.getlength(c)-sz*.03+(sz*.09 if c==' ' else 0)
    im=im.crop((0,0,int(x+p),im.height)); W2=min(int(im.width*SX),W-20+2*p); im=im.resize((W2,im.height),Image.LANCZOS); return np.asarray(im,'f')/255,np.array(col,'f'),p
def blur(a,s):
    import cv2; return cv2.GaussianBlur(a,(0,0),s)
def pump(track,N,off=.085):
    """per-frame screen kick (zoom, dx, dy, angle) from the bass hits of the music: hard on the hit, gone before the next one"""
    import soundfile as sf; from scipy.signal import butter,sosfiltfilt,find_peaks
    if os.path.exists(track+'.kicks.json'):   # exact hits written by the composer
        import json; K=np.zeros((N,4)); r=np.random.RandomState(4)
        for j,(t0,a) in enumerate(json.load(open(track+'.kicks.json'))):
            sg=1 if j%2 else -1; an=r.uniform(-.5,.5); f0=int(round(t0*FPS))
            for i in range(f0,min(N,f0+9)): u=(i-f0)/FPS; k=a*np.exp(-u*11); K[i]=[max(K[i,0],.042*k),sg*7*k*np.cos(u*44),9*k*np.cos(u*50+an),sg*.45*k*np.cos(u*40)]
        return K
    x,sr=sf.read(track); x=(x.mean(1) if x.ndim>1 else x)[int(off*sr):]; y=sosfiltfilt(butter(3,[30,75],'band',fs=sr,output='sos'),x); h=sr//96; n=len(y)//h; e=np.sqrt((y[:n*h].reshape(n,h)**2).mean(1)); e=np.convolve(e,np.ones(4)/4,'same'); e/=np.percentile(e,99)
    d=np.maximum(0,e-np.concatenate([np.zeros(5),e[:-5]])); p,_=find_peaks(d,height=.25,distance=20); K=np.zeros((N,4)); r=np.random.RandomState(4)
    for j,q in enumerate(p):
        t0=q*h/sr-.02; a=min(1.,d[q]/.6); sg=1 if j%2 else -1; an=r.uniform(-.5,.5)
        for i in range(max(0,int(np.ceil(t0*FPS-.5))),min(N,int(t0*FPS)+10)):
            u=max(0,i/FPS-t0); k=a*np.exp(-u*11); K[i]=np.maximum(K[i,0],.042*k),sg*7*k*np.cos(u*44),(9*k*np.cos(u*50+an)),sg*.45*k*np.cos(u*40)
    return K
def main(png,lang,out,wav,track=None):
    import cv2; sys.path.insert(0,HERE); TL={}; ORDER=['s%02d'%i for i in range(1,27)]; D={'s10':.5,'s11':.5,'s14':.5,'s15':.5,'s17':.5,'s18':.5,'s19':.5,'s20':.5,'s24':2,'s25':2,'s26':3}; D=getattr(globals().get('CM_'),'DUR',D); calm=getattr(globals().get('CM_'),'CALM',(9*BAR*FPS-150,int(9*BAR*FPS))); q=0
    for k in ORDER: d=D.get(k,1); a,z=round(q*BAR*FPS),round((q+d)*BAR*FPS); TL[k]=(a,z-a); q+=d
    N=sum(v[1] for v in TL.values()); ev=[]
    for k,a,z,en,uz in T:
        s,n=TL[k]; tt=en if lang=='en' else uz; f0,f1=s+int(a*n),s+int(round(z*n)); hs=[int(x[2]*.94) for x in tt]; L=[]
        for j,x in enumerate(tt):
            on=int((x[3] if len(x)>3 else j*.5 if len(tt)<3 else j*.3)*(f1-f0)) if x[0][0]!='#' else 0
            if x[0][0]=='#': p,q=map(int,x[0][1:].split('-')); L.append(([word(str(v),x[1],x[2]) for v in range(p,q+1)],on))
            else: L.append(([word(*x[:3])],on))
        ev.append((f0,f1,L,hs))
    g=np.zeros((H,1,1),'f'); g[:,0,0]=np.clip((np.arange(H)-H*.52)/(H*.36),0,1)**1.1*.90
    still=out.endswith('.png'); pick={e[1]-3 for e in ev}; SH=[]
    enc=None if still else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:.35','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(N/FPS),out],stdin=subprocess.PIPE)
    last=None; miss=0; PU=pump(track,N) if track else None
    for k in ORDER:
        s0,n=TL[k]
        for i in range(n):
            if still and s0+i not in pick: continue
            f=f'{png}/{k}_{i:03d}.png'; im=cv2.imread(f) if os.path.exists(f) else None
            if im is None and still: im=cv2.imread(f'{png}/{k}_{i//3*3:03d}.png')
            if im is None: miss+=1; im=last if last is not None else np.zeros((H,W,3),'u1')
            last=im; t=s0+i; x=im.astype('f')
            if i<4 and (t<calm[0] or t>=calm[1]) and k not in('s23','s24','s25','s26') :   # zoom punch with ghosts on the cut
                z_=[.075,.045,.022,.009][i]; x=sum(cv2.warpAffine(x,np.float32([[1+z_*q,0,-W/2*z_*q],[0,1+z_*q,-H*.4*z_*q]]),(W,H),borderMode=cv2.BORDER_REPLICATE) for q in(.4,.8,1.2,1.6))/4
            act=[e for e in ev if e[0]<=t<e[1]]
            if act:
                a,z,L,hs=act[0]; x*=1-g*min(1,(t-a+2)/4 if t-a<3 and not any(e[1]==a for e in ev) else 1); y=H*.745-sum(hs)/2
                for j,((ws,on),h) in enumerate(zip(L,hs)):
                    m,c,p=ws[min(len(ws)-1,int((t-a)*len(ws)/(z-a)))]; u=np.clip((t-a-on+1)/3,0,1); 
                    if u>0:
                        e=1-(1-u)**3; sc=1.16-.16*e; al=e*(np.clip((z-t)/2,0,1) if z-a>12 else 1); mm=cv2.resize(m,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR); hh,ww=mm.shape; x0=int(W/2-ww/2); y0=int(y+h/2-hh/2); X0,Y0=max(0,x0),max(0,y0); X1,Y1=min(W,x0+ww),min(H,y0+hh); mm=mm[Y0-y0:Y1-y0,X0-x0:X1-x0]; sh=blur(mm,7)
                        R=x[Y0:Y1,X0:X1]; R*=(1-np.clip(sh*1.1,0,.75)*al)[...,None]; R[:]=R*(1-mm*al)[...,None]+c[::-1]*(mm*al)[...,None]
                    y+=h
            if PU is not None and PU[t,0]>.001:   # the screen jumps with the bass
                z,dx,dy,an=PU[t]; M=cv2.getRotationMatrix2D((W/2,H/2),an,1+z+.004); M[0,2]+=dx; M[1,2]+=dy; x=cv2.warpAffine(x,M,(W,H),flags=cv2.INTER_LINEAR,borderMode=cv2.BORDER_REFLECT)*(1+z*1.6)
            if t<5: x*=(t+1)/6
            if t>=N-14: x*=max(0,(N-1-t)/14)
            if still: SH.append(cv2.resize(np.clip(x,0,255).astype('u1'),(190,338),interpolation=cv2.INTER_AREA)); continue
            enc.stdin.write(np.clip(x,0,255).astype('u1').tobytes())
    if still:
        while len(SH)%13: SH.append(SH[0]*0)
        cv2.imwrite(out,np.vstack([np.hstack(SH[i:i+13]) for i in range(0,len(SH),13)])); return
    enc.stdin.close(); enc.wait(); print(out,N,'frames, missing',miss)
if __name__=='__main__': main(*sys.argv[1:6])
