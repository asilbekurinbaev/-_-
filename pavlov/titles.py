"""python titles.py PNGDIR lang(en|uz) out.mp4 audio.wav : big animated captions over the graded frames"""
import sys,os,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
W,H,FPS=720,1280,24; BAR=60/108*4; HERE=os.path.dirname(os.path.abspath(__file__)); F=os.environ.get('INTER',HERE+'/Inter.ttf')
w,r,b=(255,255,255),(236,52,72),(176,214,255)
# shot, beat offset in bars, end offset, [(text,colour,size)] en / uz
T=[('s01',0,.52,[('STALINGRAD,',w,86),('1942.',r,120)],[('СТАЛИНГРАД,',w,86),('1942-ЙИЛ.',r,110)]),('s01',.52,1,[('ONE',w,120),('HOUSE.',r,140)],[('БИТТА',w,120),('УЙ.',r,140)]),
('s02',.05,1,[('ABOUT',w,80),('30 MEN.',r,132)],[('30 ГА ЯҚИН',r,104),('АСКАР.',w,104)]),
('s03',0,.33,[('TANKS.',w,136)],[('ТАНКЛАР.',w,120)]),('s03',.33,.66,[('ARTILLERY.',b,112)],[('АРТИЛЛЕРИЯ.',b,100)]),('s03',.66,1,[('INFANTRY.',r,120)],[('ПИЁДАЛАР.',r,110)]),
('s04',.05,1,[('THEY HELD IT',w,82),('FOR 58 DAYS.',r,96)],[('УЙНИ 58 КУН',r,96),('ҲИМОЯ ҚИЛИШДИ.',w,74)]),
('s05',0,1,[('SEPTEMBER 1942',b,56),('4 SCOUTS',w,108),('SLIPPED INSIDE.',w,76)],[('1942-ЙИЛ, СЕНТЯБРЬ',b,50),('4 РАЗВЕДКАЧИ',w,84),('ИЧКАРИГА КИРДИ.',w,72)]),
('s06',.05,1,[('SGT. PAVLOV',r,98),('TOOK THE HOUSE.',w,72)],[('СЕРЖАНТ ПАВЛОВ',r,74),('УЙНИ ЭГАЛЛАДИ.',w,76)]),
('s07',.05,1,[('FAMILIES WERE',w,78),('HIDING IN',w,78),('THE BASEMENT.',b,80)],[('ЕРТЎЛАДА',b,96),('ОИЛАЛАР',w,96),('ЯШИРИНГАН ЭДИ.',w,72)]),
('s08',.05,1,[('THEN',w,96),('HELP CAME.',b,112)],[('КЕЙИН',w,96),('ЁРДАМ КЕЛДИ.',b,92)]),
('s09',.08,1,[('KAMOLJON',w,104),('TURGUNOV',w,104),('FROM UZBEKISTAN',r,64)],[('КОМОЛЖОН',w,100),('ТУРҒУНОВ',w,104),('ЎЗБЕКИСТОНДАН',r,68)]),
('s10',0,1,[('MINES.',w,140)],[('МИНАЛАР.',w,118)]),('s11',0,1,[('MACHINE',r,108),('GUNS.',r,124)],[('ПУЛЕМЁТЛАР.',r,96)]),
('s12',.05,1,[('AT DAWN',b,88),('THE TANKS CAME.',w,74)],[('ТОНГДА',b,92),('ТАНКЛАР КЕЛДИ.',w,76)]),
('s13',.3,1,[('HE WAITED.',w,108)],[('У КУТДИ.',w,122)]),('s14',.18,1,[('FIRE!',r,190)],[('ЎТ ОЧ!',r,168)]),
('s16',.05,1,[('THE TANKS',w,96),('BURNED.',r,132)],[('ТАНКЛАР',w,108),('ЁНДИ.',r,140)]),
('s17',0,1,[('DAY',w,84),('9',r,230)],[('9-КУН',r,176)]),('s18',0,1,[('DAY',w,84),('23',r,230)],[('23-КУН',r,158)]),('s19',0,1,[('DAY',w,84),('41',b,230)],[('41-КУН',b,158)]),('s20',0,1,[('DAY',w,84),('57',r,230)],[('57-КУН',r,158)]),
('s21',.0,.5,[('DAY AND',b,104),('NIGHT.',b,124)],[('КЕЧА-',b,120),('КУНДУЗ',b,120)]),('s21',.5,1,[('UNDER',w,120),('FIRE.',r,150)],[('ЎТ',r,150),('ОСТИДА.',w,120)]),
('s22',.0,.42,[('DAY 58.',r,136)],[('58-КУН.',r,136)]),('s22',.42,1,[('THE HOUSE',w,96),('STOOD.',r,140)],[('УЙ ЖОЙИДА',w,92),('ТУРАРДИ.',r,112)]),
('s23',.1,1,[('3 DEFENDERS',w,88),('NEVER LEFT.',b,92)],[('3 ҲИМОЯЧИ',w,96),('ҚАЙТМАДИ.',b,98)]),
('s24',.03,.5,[('KAMOLJON',w,102),('WENT HOME.',b,92)],[('КОМОЛЖОН',w,98),('УЙИГА ҚАЙТДИ.',b,78)]),('s24',.5,1,[('HE RAISED',w,84),('14 CHILDREN.',r,90)],[('14 ФАРЗАНД',r,92),('ТАРБИЯЛАДИ.',w,86)]),
('s25',.1,1,[('THE LAST',w,96),('DEFENDER.',r,112)],[('ОХИРГИ',w,104),('ҲИМОЯЧИ.',r,110)]),
('s26',.02,.40,[('ONE HOUSE.',w,108)],[('БИТТА УЙ.',w,116)]),('s26',.40,1,[('THEY NEVER',w,92),('GAVE IT UP.',r,96)],[('ҲЕЧ ҚАЧОН',w,92),('ТАСЛИМ БЎЛМАДИ.',r,70)])]
SX=.86
def word(tx,col,sz):
    f=ImageFont.truetype(F,sz); f.set_variation_by_axes([32,900]) ; bb=f.getbbox(tx); p=30; im=Image.new('L',(int((bb[2]-bb[0])*1.05)+2*p,int(sz*1.1)+2*p),0); d=ImageDraw.Draw(im); x=p-bb[0]
    x=float(x)
    for c in tx: d.text((x,p-sz*.12),c,font=f,fill=255); x+=f.getlength(c)-sz*.035+(sz*.09 if c==' ' else 0)
    im=im.crop((0,0,int(x+p),im.height)); W2=min(int(im.width*SX),W-20+2*p); im=im.resize((W2,im.height),Image.LANCZOS); return np.asarray(im,'f')/255,np.array(col,'f'),p
def blur(a,s):
    import cv2; return cv2.GaussianBlur(a,(0,0),s)
def main(png,lang,out,wav):
    import cv2; sys.path.insert(0,HERE); TL={}; ORDER=['s%02d'%i for i in range(1,27)]; D={'s10':.5,'s11':.5,'s14':.5,'s15':.5,'s17':.5,'s18':.5,'s19':.5,'s20':.5,'s24':2,'s25':1.5,'s26':2.5}; q=0
    for k in ORDER: d=D.get(k,1); a,z=round(q*BAR*FPS),round((q+d)*BAR*FPS); TL[k]=(a,z-a); q+=d
    N=sum(v[1] for v in TL.values()); ev=[]
    for k,a,z,en,uz in T:
        s,n=TL[k]; L=[word(*x) for x in (en if lang=='en' else uz)]; hs=[int(x[2]*.94) for x in (en if lang=='en' else uz)]; ev.append((s+int(a*n),s+int(round(z*n)),L,hs))
    g=np.zeros((H,1,1),'f'); g[:,0,0]=np.clip((np.arange(H)-H*.50)/(H*.34),0,1)**1.3*.50
    still=out.endswith('.png'); pick={e[1]-3 for e in ev}; SH=[]
    enc=None if still else subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-i',wav,'-vf','scale=1080:1920:flags=lanczos,unsharp=5:5:.35','-c:v','libx264','-crf','19','-preset','medium','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:a','aac','-b:a','192k','-movflags','+faststart','-t',str(N/FPS),out],stdin=subprocess.PIPE)
    last=None; miss=0
    for k in ORDER:
        s0,n=TL[k]
        for i in range(n):
            if still and s0+i not in pick: continue
            f=f'{png}/{k}_{i:03d}.png'; im=cv2.imread(f) if os.path.exists(f) else None
            if im is None and still: im=cv2.imread(f'{png}/{k}_{i//3*3:03d}.png')
            if im is None: miss+=1; im=last if last is not None else np.zeros((H,W,3),'u1')
            last=im; t=s0+i; x=im.astype('f')
            act=[e for e in ev if e[0]<=t<e[1]]
            if act:
                a,z,L,hs=act[0]; x*=1-g*min(1,(t-a+2)/4 if t-a<3 and not any(e[1]==a for e in ev) else 1); y=H*.755-sum(hs)/2
                for j,((m,c,p),h) in enumerate(zip(L,hs)):
                    u=np.clip((t-a-j*2.5+1)/4,0,1); 
                    if u>0:
                        e=1-(1-u)**3; sc=1.22-.22*e+.0008*(t-a); al=e*(np.clip((z-t)/2,0,1) if z-a>12 else 1); mm=cv2.resize(m,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA if sc<1 else cv2.INTER_LINEAR); hh,ww=mm.shape; x0=int(W/2-ww/2); y0=int(y+h/2-hh/2); X0,Y0=max(0,x0),max(0,y0); X1,Y1=min(W,x0+ww),min(H,y0+hh); mm=mm[Y0-y0:Y1-y0,X0-x0:X1-x0]; sh=blur(mm,7)
                        R=x[Y0:Y1,X0:X1]; R*=(1-np.clip(sh*1.1,0,.75)*al)[...,None]; R[:]=R*(1-mm*al)[...,None]+c[::-1]*(mm*al)[...,None]
                    y+=h
            if t<5: x*=(t+1)/6
            if t>=N-14: x*=max(0,(N-1-t)/14)
            if still: SH.append(cv2.resize(np.clip(x,0,255).astype('u1'),(190,338),interpolation=cv2.INTER_AREA)); continue
            enc.stdin.write(np.clip(x,0,255).astype('u1').tobytes())
    if still:
        while len(SH)%13: SH.append(SH[0]*0)
        cv2.imwrite(out,np.vstack([np.hstack(SH[i:i+13]) for i in range(0,len(SH),13)])); return
    enc.stdin.close(); enc.wait(); print(out,N,'frames, missing',miss)
if __name__=='__main__': main(*sys.argv[1:5])
