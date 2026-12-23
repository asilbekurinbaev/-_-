"""subs.py PICKS.json LINES OUT.ass : big two-tone captions, a few words at a time, timed from the narration."""
import json,re,subprocess,sys
from narration_ru import L
P=json.load(open(sys.argv[1]));T=[list(map(float,l.split())) for l in open(sys.argv[2])]
KEY=('дом.','дереве.','возражает.','чертёж','мелочь:','разговаривает.','столбы','сквозь','стены.','дождь','окном.','дверь','металлом,','кресло,','гирлянду.','свет,','белки.')
def ts(x): return f'0:{int(x//60):02d}:{x%60:05.2f}'
ev=[]
for (t,_,_),(a,b),(_,_,s),nx in zip(P,T,L,[x[0] for x in T[1:]]+[99]):
    w=s.replace('\u0301','').split(); g=[];c=[]
    for x in w:
        if c and len(' '.join(c+[x]))>17:
            k=[]
            while len(c)>1 and len(c[-1])<=3 and c[-1].isalpha(): k.insert(0,c.pop())
            g.append(c);c=k
        c.append(x)
        if x[-1] in '.:!?' or x[-1]==',' and len(' '.join(c))>7: g.append(c);c=[]
    if c: g.append(c)
    wt=lambda ws: sum(len(x)+1+(5 if x[-1] in '.:' else 2 if x[-1]==',' else 0) for x in ws)
    tot=sum(map(wt,g))-(5);u=a
    for k,ws in enumerate(g):
        e=min(b,u+(b-a)*wt(ws)/tot); 
        if k==len(g)-1: e=min(b+.15,nx)
        txt=' '.join(ws).upper().rstrip('.:,'); hot=any(x in KEY for x in ws)
        ev.append(f"Dialogue: 0,{ts(u)},{ts(e)},{'H' if hot else 'W'},,0,0,0,,{{\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}}{txt}"); u=e
st='Oswald,124,{},&H000000FF,&H00101010,&H90000000,-1,0,0,0,100,100,1,0,1,7,4,2,40,40,460,1'
open(sys.argv[3],'w').write('[Script Info]\nScriptType: v4.00+\nPlayResX: 1080\nPlayResY: 1920\nWrapStyle: 2\n\n[V4+ Styles]\nFormat: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding\n'
 +'Style: W,'+st.format('&H00FFFFFF')+'\nStyle: H,'+st.format('&H0049D8FF')+'\n\n[Events]\nFormat: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text\n'+'\n'.join(ev)+'\n')
