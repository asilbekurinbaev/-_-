import {caps,capsL,boxes,discs,cloth,flames,glows,add,sub,nrm,cross,len,mix,mix3,hash,cl,ss} from './engine.js';
const S=Math.sin,C=Math.cos,PI2=Math.PI*2,D2R=Math.PI/180;
export const WHITE=[.93,.94,1.0],STEEL=[.17,.19,.24],WOOD=[.17,.10,.055],ROBE=[.030,.032,.048],GREY=[.50,.53,.62],GOLD=[.70,.42,.10],RED=[.45,.02,.02],YEL=[.95,.62,.03];
const ik=(a,b,l1,l2,pole)=>{let d=sub(b,a),L=len(d);const m=(l1+l2)*.998;if(L>m){b=add(a,d,m/L);d=sub(b,a);L=m}if(L<.05){L=.05}const x=nrm(d);const c=(l1*l1+L*L-l2*l2)/(2*L);const h=Math.sqrt(Math.max(0,l1*l1-c*c));let p=add(pole,x,-(pole[0]*x[0]+pole[1]*x[1]+pole[2]*x[2]));p=nrm(p);return[add(add(a,x,c),p,h),b]};
export const basis=y=>({F:[S(y),0,C(y)],U:[0,1,0],R:[C(y),0,-S(y)]});   // R = character's own right mirrored consistently
const rot=(v,k,a)=>{const c=C(a),s=S(a),d=v[0]*k[0]+v[1]*k[1]+v[2]*k[2],x=cross(k,v);return[v[0]*c+x[0]*s+k[0]*d*(1-c),v[1]*c+x[1]*s+k[1]*d*(1-c),v[2]*c+x[2]*s+k[2]*d*(1-c)]};
export const spinB=(b,axis,a)=>({F:rot(b.F,axis,a),U:rot(b.U,axis,a),R:rot(b.R,axis,a)});
// o.p = ground point (pose space origin), o.B basis; if o.com the basis turns about the hip height
export function stick(o){const Q=o.lod?capsL:caps,s=o.s||1,B=o.B||basis(o.yaw||0),p=o.p,cy=o.com?.95:0;
 const g=a=>{const f=a[0]*s,u=(a[1]-cy)*s,r=a[2]*s;return[p[0]+B.F[0]*f+B.U[0]*u+B.R[0]*r,p[1]+cy*s+B.F[1]*f+B.U[1]*u+B.R[1]*r,p[2]+B.F[2]*f+B.U[2]*u+B.R[2]*r]};
 const col=o.col||WHITE,em=o.em||0,ln=o.lean||0,tw=o.tw||0,hip=[o.hf||0,o.hip||.86,0];const ct=C(tw),st=S(tw);const ch=[hip[0]+.50*S(ln),hip[1]+.50*C(ln),0],nk=[ch[0]+.09*S(ln),ch[1]+.09*C(ln),0],hl=ln*.55-(o.look||0),hd=[nk[0]+.19*S(hl),nk[1]+.19*C(hl),0];
 const w={hip:g(hip),ch:g(ch),nk:g(nk),hd:g(hd),...B,g};const r=s*(o.fat||.74);const A=(a,b,ra,rb,c,e=em)=>Q.add(a,b,ra*r,rb*r,c,e);
 A(w.hip,w.ch,.058,.066,o.tunic||col,o.tunic?0:em);A(w.ch,w.nk,.04,.036,col);A(w.hd,add(w.hd,B.U,.015*s),.198,.194,o.face||col);
 const fL=o.fL||[0,0,-.1],fR=o.fR||[0,0,.1];w.f=[];for(const[f,sd]of[[fL,-1],[fR,1]]){const a=g([hip[0],hip[1]-.02,hip[2]+.055*sd]),b=g([f[0],f[1]+.045,f[2]]);const[k,e]=ik(a,b,.43*s,.43*s,add(B.F,B.R,.10*sd));A(a,k,.046,.040,col);A(k,e,.040,.034,col);A(e,add(e,B.F,.09*s),.038,.032,col);w.f.push(e)}
 w.h=[];const hL=o.hL||[.08,.78,-.2],hR=o.hR||[.08,.78,.2];for(const[f,sd]of[[hL,-1],[hR,1]]){const sh=[ch[0]-st*.085*sd,ch[1]-.02,.085*sd*ct];const a=g(sh),b=Array.isArray(f)&&f.world?f.world:g(f);const[k,e]=ik(a,b,.32*s,.32*s,add(add([0,0,0],B.U,-.8),add([0,0,0],add(B.R,B.F,-.7*sd),.6*sd)));A(a,k,.038,.033,col);A(k,e,.033,.036,col);w.h.push(e)}
 if(o.tunic){const t=o.tunic;A(g([hip[0]-.02,hip[1]-(o.robe||.22),0]),g([ch[0],ch[1]-.05,0]),o.robe>.3?.26:.20,.128,t,0);if(!o.lod){A(g([hip[0],hip[1]+.04,0]),g([hip[0],hip[1]+.06,0]),.140,.138,[.16,.09,.04],0)}}
 return w}
export const gait=(ph,st,lift)=>{ph=ph-Math.floor(ph);if(ph<.5)return[st*(.5-2*ph),0];const k=(ph-.5)*2;return[st*(-.5+k*k*(3-2*k)),lift*S(k*Math.PI)]};
export function walkPose(ph,k=1){const a=gait(ph,.72*k,.15*k),b=gait(ph+.5,.72*k,.15*k),sw=C(ph*PI2)*.28*k;return{fL:[a[0],a[1],-.08],fR:[b[0],b[1],.08],hip:.83+.02*C(ph*PI2*2+2),lean:.08,hL:[-sw+.05,.84,-.2],hR:[sw+.05,.84,.2]}}
export function runPose(ph,k=1){const a=gait(ph,1.2*k,.42),b=gait(ph+.5,1.2*k,.42),sw=C(ph*PI2)*.4;return{fL:[a[0]-.12,a[1],-.07],fR:[b[0]-.12,b[1],.07],hip:.79+.06*S(ph*PI2*2),lean:.36,hL:[-sw+.25,1.05+.1*sw,-.2],hR:[sw+.25,1.05-.1*sw,.2]}}
// ribbon scarf: follows neck history. neck(t)->pos ; wind vec
export function scarf(neck,t,wind,o={}){const n=22,L=o.L||1.9,rows=[];let prev=null;const base=neck(t);const sp=o.seed||0;const pts=[];for(let i=0;i<=n;i++){const k=i/n;const h=neck(t-k*(o.lag??.42));let p=[h[0],h[1],h[2]];p=add(p,wind,k*L);p[1]-=k*k*(o.g??.35);const a=(.05+.20*k)*(o.amp||1);p[1]+=S(t*7.5-k*7.5+sp)*a;p[2]+=C(t*6.1-k*6.2+sp)*a*.8;p[0]+=S(t*4.3-k*5+1+sp)*a*.45;if(o.floor!=null)p[1]=Math.max(p[1],o.floor+.03);pts.push(p)}
 for(let i=0;i<=n;i++){const k=i/n,d=nrm(sub(pts[Math.min(n,i+1)],pts[Math.max(0,i-1)]));let u=nrm(add([0,1,0],d,-d[1]));u=rot(u,d,S(t*3.1-k*4+sp)*.8*k);const w=(.075+.05*k)*(1-.25*Math.pow(k,6))*(o.w||1);rows.push([-1,-.33,.33,1].map(q=>add(pts[i],u,q*w)))}
 cloth.grid(rows,o.col||YEL,o.em??.30);// fringe
 const e=rows[n],d=nrm(sub(pts[n],pts[n-1]));for(let j=0;j<5;j++){const a=mix3(e[0],e[3],j/4);caps.add(a,add(add(a,d,.11+.05*hash(j)),[0,-.03,0]),.012,.004,o.col||YEL,o.em??.30)}
 for(let i=0;i<9;i++){const a=i/9*PI2,b=(i+1)/9*PI2;const P=a=>add(base,[C(a)*.066,.01+.015*S(a*2),S(a)*.066]);caps.add(P(a),P(b),.036,.036,o.col||YEL,o.em??.30)}}
export function cape(w,col,t,wind,o={}){const n=9,m=7,rows=[],bk=w.F.map(x=>-x);for(let i=0;i<=n;i++){const k=i/n,row=[];for(let j=0;j<=m;j++){const u=j/m*2-1,wd=mix(.12,.40,Math.pow(k,.7));let p=add(w.ch,[0,.06-Math.abs(u)*.05,0]);p=add(p,w.R,u*wd);p=add(p,bk,.09+.04*(1-u*u)+k*.16);const wv=S(t*5.2-k*5+u*1.6)*.09*k;p=add(p,[0,-k*1.12/(1+len(wind)*k),0]);p=add(p,wind,k*k*.55+k*.25);p=add(p,bk,wv);row.push(p)}rows.push(row)}cloth.grid(rows,col,.05)}
export function axe(c,d,e,s=1,o={}){ // c grip centre, d haft direction to the head, e cutting-edge direction
 const a=add(c,d,-.62*s),b=add(c,d,.98*s);caps.add(a,b,.020*s,.021*s,[.24,.135,.07]);for(const k of[-.28,-.2,.1,.18])caps.add(add(c,d,k*s),add(c,d,(k+.04)*s),.027*s,.027*s,[.09,.05,.03]);
 const H=add(c,d,.86*s),nn=nrm(cross(d,e));for(const sd of[-1,1]){const rows=[[],[],[]];const N=10;for(let i=0;i<=N;i++){const u=i/N*2-1;const inr=add(add(H,d,u*.050*s),nn,sd*.020*s);const rad=.30*s,ar=u*.95;const out=add(add(H,e,(.03+rad*C(ar)*1.0)*s*1.05),d,(rad*S(ar)*.98+(u>0?.03*u:-.05*u*u))*s);const md=add(add(add(H,e,.15*s),d,u*.085*s),nn,sd*.012*s);rows[0].push(inr);rows[1].push(md);rows[2].push(out)}
  if(sd>0)rows.reverse();cloth.grid(rows.slice(sd>0?1:0,sd>0?3:2),[.30,.34,.43],.16);cloth.grid(sd>0?rows.slice(0,2):rows.slice(1,3),[.46,.53,.68],.24)}
 caps.add(add(H,e,-.06*s),add(H,e,.02*s),.034*s,.036*s,STEEL);return add(H,e,.28*s)}
export function spear(a,b,Q=caps,c=WOOD){Q.add(a,b,.016,.016,c);const d=nrm(sub(b,a));Q.add(b,add(b,d,.22),.034,.004,[.45,.5,.60])}
export function sword(h,d,Q=caps){const u=nrm(cross(d,[.2,.3,1]));Q.add(add(h,u,-.09),add(h,u,.09),.018,.018,GOLD);Q.add(h,add(h,d,.72),.028,.010,[.45,.50,.62])}
export function shield(c,B,r,col,edge){const X=B.R.map(x=>x*r),Y=B.U.map(x=>x*r);discs.add(c,X,Y,.028,col)}
export const SC=[[.15,.022,.022],[.035,.05,.10],[.13,.10,.045],[.04,.075,.07],[.10,.10,.11]];
export function saxon(o){const w=stick({col:GREY,face:[.72,.75,.84],tunic:ROBE,robe:.34,...o});const Q=o.lod?capsL:caps,s=o.s||1,U=w.U;if(o.helm!==false){Q.add(add(w.hd,U,.055*s),add(w.hd,U,.24*s),.158*s,.012*s,STEEL);if(!o.lod){for(let i=0;i<10;i++){const a=i/10*PI2,b=(i+1)/10*PI2;const P=a=>add(add(add(w.hd,U,.05*s),w.F,C(a)*.150*s),w.R,S(a)*.150*s);Q.add(P(a),P(b),.018*s,.018*s,[.30,.24,.13])}Q.add(add(add(w.hd,U,.05*s),w.F,.155*s),add(add(w.hd,U,-.05*s),w.F,.160*s),.018*s,.014*s,STEEL)}}
 if(o.wp=='spear'){const h=w.h[1],d=o.wd||nrm(add(add([0,0,0],w.F,.95),w.U,.25));spear(add(h,d,-.7*s),add(h,d,1.15*s),Q)}else if(o.wp=='sword'){sword(w.h[1],o.wd||nrm(add(w.U,w.F,.4)),Q)}
 if(o.sh!=null){const B={F:w.F,R:w.R,U:w.U};shield(o.shp||add(add(w.h[0],w.F,.05),w.U,.03),B,.36*s,SC[o.sh%5])}return w}
export function mini(p,yaw,ph,o={}){const F=[S(yaw),0,C(yaw)],R=[C(yaw),0,-S(yaw)];const m=o.run?.30:.0;const a=S(ph*PI2)*m;capsL.add(add(p,F,a),add(add(p,[0,.75,0]),R,-.05),.045,.05,ROBE);capsL.add(add(p,F,-a),add(add(p,[0,.75,0]),R,.05),.045,.05,ROBE);const l=o.run?.22:0;const c=add(add(p,[0,1.35,0]),F,l);capsL.add(add(p,[0,.62,0]),c,.19,.10,o.col||ROBE);const h=add(add(p,[0,1.60,0]),F,l*1.3);capsL.add(h,h,.145,.145,[.55,.58,.67]);capsL.add(add(h,[0,.06,0]),add(h,[0,.23,0]),.15,.015,STEEL);return{hd:h,c,F,R}}
export function flame(p,s,sd,lean=0,k=1,gl=1,it=1){flames.add(p,s*k,[sd,lean,k*it,0]);if(gl)glows.add(add(p,[0,s*.7,0]),s*3.6*gl,[hash(sd),0,.42*k,1.6])}
export function torch(a,b,s,sd,lean=0,k=1,Q=caps){Q.add(a,b,.018,.024,WOOD);Q.add(b,add(b,nrm(sub(b,a)),.07),.045,.04,[.06,.04,.025]);flame(add(b,[0,.05,0]),s,sd,lean,k)}
