import {caps,capsL,boxes,cloth,flames,glows,add,sub,nrm,cross,len,mix,mix3,hash,cl,ss} from './engine.js';
const S=Math.sin,C=Math.cos,PI2=Math.PI*2;
export const WHITE=[.95,.95,.97],RED=[.62,.03,.035],TEAL=[.02,.27,.26],GOLD=[.75,.45,.10],STEEL=[.10,.11,.14],WOOD=[.20,.11,.05],DARK=[.05,.05,.07],SKIN=[.80,.80,.84];
const ik=(a,b,l1,l2,pole)=>{let d=sub(b,a),L=len(d);const m=(l1+l2)*.999;if(L>m){b=add(a,d,m/L);d=sub(b,a);L=m}const x=nrm(d);const c=(l1*l1+L*L-l2*l2)/(2*L);const h=Math.sqrt(Math.max(0,l1*l1-c*c));let p=add(pole,x,-(pole[0]*x[0]+pole[1]*x[1]+pole[2]*x[2]));p=nrm(p);return[add(add(a,x,c),p,h),b]};
export const gait=(ph,st,lift)=>{ph=ph-Math.floor(ph);if(ph<.5)return[st*(.5-2*ph),0];const k=(ph-.5)*2;return[st*(-.5+k*k*(3-2*k)),lift*S(k*Math.PI)]};
// p ground, yaw heading; all offsets [forward,up,side(right)]
export function stick(o){const B=o.lod?capsL:caps,s=o.s||1,y=o.yaw||0,F=[S(y),0,C(y)],Rr=[C(y),0,-S(y)],p=o.p,g=(a)=>[p[0]+(F[0]*a[0]+Rr[0]*a[2])*s,p[1]+a[1]*s,p[2]+(F[2]*a[0]+Rr[2]*a[2])*s];
 const col=o.col||WHITE,ln=o.lean||0,hip=[o.hf||0,o.hip||.88,o.hs||0];const ch=[hip[0]+.52*S(ln),hip[1]+.52*C(ln),hip[2]+(o.roll||0)*.3],nk=[ch[0]+.10*S(ln),ch[1]+.10*C(ln),ch[2]+(o.roll||0)*.06],hl=ln*.6-(o.look||0),hd=[nk[0]+.20*S(hl),nk[1]+.20*C(hl),nk[2]+(o.tilt||0)*.1];
 const w={hip:g(hip),ch:g(ch),nk:g(nk),hd:g(hd),F,R:Rr,g};const r=s*(o.fat||1);
 B.add(w.hip,w.ch,.075*r,.085*r,o.tunic||col);B.add(w.ch,w.nk,.05*r,.045*r,col);B.add(w.hd,add(w.hd,[0,.02*s,0]),.17*r,.165*r,col);
 const fl=o.fL||[0,0,-.11],fr=o.fR||[0,0,.11];for(const[f,sd]of[[fl,-1],[fr,1]]){const a=g([hip[0],hip[1]-.02,hip[2]+.07*sd]),b=g([f[0],f[1]+.06,f[2]]);const[k,e]=ik(a,b,.44*s,.44*s,add(F,Rr,.12*sd));B.add(a,k,.058*r,.05*r,col);B.add(k,e,.05*r,.045*r,col);if(!o.lod)B.add(e,add(e,F,.10*s),.05*r,.042*r,col)}
 w.h=[];const hL=o.hL||[.08,.78,-.24],hR=o.hR||[.08,.78,.24];for(const[f,sd]of[[hL,-1],[hR,1]]){const a=g([ch[0],ch[1]-.02,ch[2]+.10*sd]),b=g(f);const[k,e]=ik(a,b,.33*s,.33*s,add(add([0,-.6,0],F,-.6),Rr,.5*sd));B.add(a,k,.048*r,.042*r,col);B.add(k,e,.042*r,.045*r,col);w.h.push(e)}
 if(o.tunic&&!o.lod)B.add(add(w.hip,[0,-.10*s,0]),add(w.ch,[0,-.08*s,0]),.165*r,.115*r,o.tunic);else if(o.tunic)B.add(add(w.hip,[0,-.10*s,0]),add(w.ch,[0,-.05*s,0]),.16*r,.11*r,o.tunic);
 return w}
export function walkPose(ph,k=1){const a=gait(ph,.75*k,.16*k),b=gait(ph+.5,.75*k,.16*k),sw=C(ph*PI2)*.32*k;return{fL:[a[0],a[1],-.09],fR:[b[0],b[1],.09],hip:.85+.025*C(ph*PI2*2+2),lean:.07,hL:[-sw+.05,.84,-.24],hR:[sw+.05,.84,.24]}}
export function runPose(ph){const a=gait(ph,1.15,.38),b=gait(ph+.5,1.15,.38),sw=C(ph*PI2)*.42;return{fL:[a[0]-.12,a[1],-.08],fR:[b[0]-.12,b[1],.08],hip:.80+.05*S(ph*PI2*2),lean:.33,hL:[-sw+.25,1.05+.1*sw,-.24],hR:[sw+.25,1.05-.1*sw,.24]}}
export function cape(w,col,t,wind,o={}){const L=o.L||1.05,n=9,m=7,rows=[];const bk=[-w.F[0],0,-w.F[2]];const sd=o.seed||0;for(let i=0;i<=n;i++){const k=i/n,row=[];for(let j=0;j<=m;j++){const u=j/m*2-1;const wd=mix(.15,(o.w||.42),Math.pow(k,.7));
  let p=add(w.ch,[0,.07-Math.abs(u)*.05,0]);p=add(p,w.R,u*wd);p=add(p,bk,.12+.06*(1-u*u)+k*.13+.21*Math.sin(Math.min(1,k*1.6)*Math.PI)*(1-u*u*.6));p=add(p,bk,Math.max(0,(w.ch[0]-w.hip[0])*w.F[0]+(w.ch[2]-w.hip[2])*w.F[2])*1.5*Math.min(1,k*1.5));const wv=S(t*5.2-k*5+u*1.6+sd)*.09*k+S(t*8.3-k*7+u*2.7+sd)*.035*k;
  const wl=len(wind);const dr=1/(1+wl*1.1*k);p=add(p,[0,-k*L*dr,0]);p=add(p,wind,k*k*.55+k*.25);p=add(p,bk,wv);p=add(p,[0,wv*.5*wl,0]);if(o.floor!=null)p[1]=Math.max(p[1],o.floor+.03);row.push(p)}rows.push(row)}cloth.grid(rows,col,o.em||.06)}
export function hero(o,t,wind=[0,0,0]){const w=stick({...o,col:WHITE});cape(w,[.95,.035,.03],t,wind,{em:.22,floor:o.floor??o.p[1],L:o.capeL||1.0});
 // eye patch: strap round the head + patch on the face
 const F=w.F,Rr=w.R,h=w.hd,s=o.s||1;const f2=nrm(add(F,Rr,-.45));caps.add(add(h,f2,.135*s),add(h,f2,.15*s),.06*s,.05*s,[.012,.012,.016]);for(let i=0;i<14;i++){const a=i/14*PI2,b=(i+1)/14*PI2;const P=a=>add(add(add(h,F,C(a)*.172*s),Rr,S(a)*.172*s),[0,(.02+.075*S(a))*s,0]);caps.add(P(a),P(b),.014*s,.014*s,[.012,.012,.016])}
 // gold clasp
 caps.add(add(w.ch,F,.09*s),add(w.ch,F,.10*s),.045*s,.04*s,GOLD);return w}
export function roman(o,t){const w=stick({col:SKIN,tunic:o.cmd?[.10,.12,.16]:[.07,.10,.13],...o});const B=o.lod?capsL:caps,s=o.s||1,h=w.hd;if(o.helm!==false){const m=o.cmd?GOLD:STEEL;const hp=o.helmAt||h;B.add(add(hp,[0,.045*s,0]),add(hp,[0,.075*s,0]),.19*s,.17*s,m);if(!o.lod){B.add(add(add(hp,w.F,.17*s),[0,.05*s,0]),add(add(hp,w.F,.205*s),[0,.045*s,0]),.03*s,.03*s,m)}
  if(o.cmd)for(let i=0;i<11;i++){const a=(i/10-.5)*2.3;const d=add([0,C(a),0],w.F,S(a)*-1);const jig=S(t*6+i*.7)*.02;B.add(add(add(hp,[0,.06*s,0]),d,.19*s),add(add(add(hp,[0,.06*s,0]),d,(.36+jig)*s),w.F,-.05*s),.035*s,.025*s,[.02,.55,.50],.15)}}
 if(o.cmd)cape(w,[.03,.42,.38],t,o.wind||[0,0,0],{em:.12,floor:o.p[1],w:.46});
 if(o.shield){const c=o.shAt?w.g(o.shAt):add(add(w.g([.30,.86,-.10]),[0,0,0]),[0,0,0]);const f=w.F;boxes.add(c,[w.R[0]*.34*s,0,w.R[2]*.34*s],[0,.56*s,0],.03*s,[.02,.13,.19])}
 if(o.spear){const b=w.h[1];spear(add(b,[0,-1.0*s,0]),add(b,[0,1.35*s,0]),B)}return w}
export function spear(a,b,B=caps){B.add(a,b,.018,.018,WOOD);const d=nrm(sub(b,a));B.add(b,add(b,d,.2),.035,.004,[.45,.5,.58])}
const CC=[[.36,.17,.075],[.52,.36,.20],[.15,.085,.055],[.60,.54,.47],[.27,.12,.05]];
// cow: p, yaw, ph (gait phase), mode run|walk|stand, chew, headP(pitch down+), bundle 0..1, lit 0..1
export function cow(o,t){const B=o.lod?capsL:caps,s=o.s||1,y=o.yaw||0,F=[S(y),0,C(y)],Rr=[C(y),0,-S(y)],sd=o.seed||0;const run=o.mode=='run',wk=o.mode=='walk';const ph=o.ph||0;const bob=run?.10*S(ph*PI2):wk?.02*S(ph*PI2*2):.008*S(t*2+sd*9),pit=run?.10*S(ph*PI2+1.1):0;
 const g=a=>{const f=a[0]*C(pit)-(a[1]-1.05)*S(pit)*1,u=(a[1]-1.05)*C(pit)+a[0]*S(pit)+1.05;const q=a[3]?[a[0],a[1]]:[f,u+bob];return[o.p[0]+(F[0]*q[0]+Rr[0]*a[2])*s,o.p[1]+q[1]*s,o.p[2]+(F[2]*q[0]+Rr[2]*a[2])*s]};
 const ci=Math.floor(hash(sd+2.2)*5),c=o.col||CC[ci],dk=c.map(x=>x*.55),sp=!o.lod&&hash(sd+5)>.45?2+hash(sd)*9:0,P=(a,b,ra,rb,k,e=0)=>B.add(a,b,ra*s,rb*s,k,e);
 P(g([-.68,1.06,0]),g([.42,1.05,0]),.40,.40,c,sp);if(!o.lod){P(g([.45,1.15,0]),g([.62,1.02,0]),.37,.33,c,sp);P(g([-.45,.90,0]),g([.2,.88,0]),.33,.33,dk.map(x=>x*1.4));}
 const hp=(o.headP||0)+(run?.12*S(ph*PI2+2):.03*S(t*1.3+sd*5)),hy=o.headY||0;const nk=[.72,1.22,0],hx=.62;const hc=[nk[0]+hx*C(.35-hp),nk[1]+hx*S(.35-hp),hy*.35];const hdF=[C(-.62-hp*.6),S(-.62-hp*.6),hy*.7];const H=(f,u,r)=>{const up=[-hdF[1],hdF[0],0];return g([hc[0]+hdF[0]*f+up[0]*u,hc[1]+hdF[1]*f+up[1]*u,hc[2]+hdF[2]*f+r])};
 P(g(nk),g(hc),.29,.20,c,sp);P(H(-.04,0,0),H(.22,-.01,0),.20,.145,c);const cw=(o.chew||0);P(H(.36,.0,cw*.03),H(.40,0,cw*.03),.135,.125,[.62,.44,.38]);
 if(!o.lod){P(H(.30,-.11,cw*.07),H(.40,-.11,cw*.07),.085,.08,[.50,.34,.30]);for(const k of[-1,1]){P(H(.49,.05,.055*k),H(.50,.05,.055*k),.026,.024,[.05,.02,.02]);
   const bl=(Math.sin(t*1.7+sd*20)>.985)?.35:1;P(H(.10,.10,.150*k),H(.115,.11,.158*k),.062,.062*bl+.01,[1,1,1],.12);P(H(.145,.125,.178*k),H(.150,.125,.180*k),.036,.036,[.01,.01,.01]);
   P(H(-.08,.05,.18*k),H(-.12,-.02+.03*S(t*3+sd*7+k),.42*k),.055,.085,dk);}P(H(.05,.17,0),H(.10,.13,0),.07,.05,[.75,.70,.62])}
 const tips=[];for(const k of[-1,1]){const a=H(-.07,.15,.10*k),b=H(-.10,.27,.36*k),e=H(-.06,.52,.44*k);const hc2=[.80,.76,.66];P(a,b,.055,.045,hc2);P(b,e,.045,.014,hc2);tips.push(b)}
 const mid=add(tips[0],sub(tips[1],tips[0]),.5);const top=add(mid,[0,.16*s,0]);
 if(o.bundle>0){const n=o.lod?2:7;for(let i=0;i<n;i++){const a=(i/n-.5)*.17,b2=hash(i+sd)*.1;const q=add(top,F,a*s);P(add(add(q,Rr,-.50*s*o.bundle),[0,b2*s,0]),add(add(q,Rr,.50*s*o.bundle),[0,(.1-b2)*s,0]),.032,.028,[.26+.1*hash(i),.16,.07])}if(!o.lod)for(const k of[-.24,.24])P(add(top,Rr,k*s),add(add(top,Rr,k*s),[0,.06*s,0]),.095*o.bundle,.09*o.bundle,[.30,.21,.09])}
 for(const[k,f,off]of[[-1,.48,0],[1,.48,.13],[-1,-.72,.5],[1,-.72,.63]]){let q=[0,0];if(run)q=gait(ph+off,1.0,.34);else if(wk)q=gait(ph+off+(k>0&&f>0?.4:0)+(k>0&&f<0?.4:0),.6,.12);const a=g([f,.88,.2*k]),e=g([f+q[0],.09+q[1],.2*k,1]);const[kn,ee]=ik(a,e,.44*s,.42*s,f>0?F:F.map(x=>-x));if(o.lod)P(a,ee,.10,.055,dk);else{P(a,kn,.13,.075,c);P(kn,ee,.068,.06,dk);P(ee,add(ee,[0,-.03*s,0]),.07,.085,[.03,.025,.02])}}
 if(!o.lod){const tw=S(t*(run?9:2.2)+sd*8);const r=g([-1.05,1.2,0]);const a=add(add(r,F,-.12*s),[0,run?.1:-.25*s,0]),a1=add(a,Rr,tw*.08),b=add(add(a1,F,run?-.35:-.03),add([0,run?.05:-.38,0],Rr,tw*.16));P(r,a1,.04,.03,c);P(a1,b,.03,.022,c);P(b,add(b,[0,-.12,0]),.055,.02,dk)}
 const lit=o.lit||0;const fp=add(top,[0,.06*s,0]);if(lit>0){const wd=run?-1.0:.0;const lean=o.lean??wd;const n=o.lod?1:3;for(let i=0;i<n;i++){const r=n>1?(i-1)*.30:0;flames.add(add(fp,Rr,r*s),(o.lod?.52:.42+.12*hash(sd+i))*s*lit,[hash(sd*3+i)*9,lean,lit,0])}glows.add(add(fp,[0,.3*s,0]),(o.glow||1.25)*s*lit,[hash(sd),0,.55*lit,3])}
 return{top:fp,F,R:Rr,H,back:g([-.05,1.45,0])}}
export function torch(a,b,t,sd=0,s=.32,lean=0,k=1){caps.add(a,b,.022,.03,WOOD);caps.add(b,add(b,nrm(sub(b,a)),.08),.055,.05,[.08,.05,.03]);flames.add(add(b,[0,.06,0]),s*k,[sd,lean,k,0]);glows.add(add(b,[0,.25,0]),1.2*k,[hash(sd),0,.6*k,3])}
