import {caps,capsL,cloth,add,sub,nrm,cross,len,mix,mix3,hash,cl,ss} from './engine.js';
import {basis,stick,saxon,WHITE,STEEL,GOLD,ROBE,WOOD,RED} from './rig.js';
const S=Math.sin,C=Math.cos,PI=Math.PI,PI2=PI*2;
export const pitchB=(B,a)=>({F:add(B.F.map(x=>x*C(a)),B.U,S(a)),U:add(B.U.map(x=>x*C(a)),B.F,-S(a)),R:B.R});
export const rollB=(B,a)=>({F:B.F,U:add(B.U.map(x=>x*C(a)),B.R,S(a)),R:add(B.R.map(x=>x*C(a)),B.U,-S(a))});
const ik=(a,b,l1,l2,pole)=>{let d=sub(b,a),L=len(d);const m=(l1+l2)*.995;if(L>m){b=add(a,d,m/L);d=sub(b,a);L=m}if(L<.08)L=.08;const x=nrm(d);const c=(l1*l1+L*L-l2*l2)/(2*L);const h=Math.sqrt(Math.max(0,l1*l1-c*c));let p=add(pole,x,-(pole[0]*x[0]+pole[1]*x[1]+pole[2]*x[2]));p=nrm(p);return[add(add(a,x,c),p,h),b]};
const gl=(ph,st,li)=>{ph-=Math.floor(ph);const D=.30;if(ph<D)return[st*(.5-ph/D),0];const k=(ph-D)/(1-D);return[st*(-.5+k*k*(3-2*k)),li*Math.pow(S(k*PI),.8)]};
export const HC={pale:[.36,.385,.47],dark:[.050,.042,.045],bay:[.085,.050,.034],blk:[.030,.030,.038]};
// o: p ground point, yaw / B, pit, roll, ph gallop phase, k gallop amount, feet:[[f,u,r]x4 FL FR HL HR] body-space, nk neck lift, col, lod, t
export function horse(o){const Q=o.lod?capsL:caps,B0=o.B||basis(o.yaw||0),ph=o.ph||0,k=o.k??1,t=o.t||0;const pit=(o.pit||0)+(o.feet?0:.10*S(ph*PI2+.6)*k),bob=o.feet?0:.09*S(ph*PI2-.9)*k+.02*k;
 let B=pitchB(B0,pit);if(o.roll)B=rollB(B,o.roll);const p=o.c?add(o.c,B.U,-1.25):add(o.p,B0.U,bob);const pv=o.pv||0;
 const X=o.c||add(add(p,B0.F,pv),B0.U,1.2);const g=a=>add(add(add(X,B.F,a[0]-pv),B.U,a[1]-1.2),B.R,a[2]||0);
 const g0=a=>add(add(add(o.p||p,B0.F,a[0]),B0.U,a[1]),B0.R,a[2]);const col=o.col||HC.dark,em=o.em||0,dk=col.map(x=>x*.62),A=(a,b,ra,rb,c=col,e=em)=>Q.add(a,b,ra,rb,c,e);
 // body : deep chest, tucked belly, round croup
 A(g([.50,1.20]),g([-.02,1.23]),.265,.245);A(g([-.02,1.23]),g([-.52,1.29]),.245,.265);if(!o.lod){A(g([.60,1.28]),g([.48,1.02]),.20,.17);A(g([-.62,1.24]),g([-.66,1.12]),.21,.16)}
 const nl=(o.nk||0)+(o.feet?0:.10*S(ph*PI2+2.2)*k);const n0=[.60,1.36],n1=[n0[0]+.62*C(.72+nl),n0[1]+.62*S(.72+nl)],hd=nl*.8-.72+(o.hd||0),n2=[n1[0]+.42*C(hd),n1[1]+.42*S(hd)];
 A(g(n0),g(n1),.200,.112);A(g([n1[0]+.02,n1[1]+.02]),g([n1[0]+.20*C(hd),n1[1]+.20*S(hd)]),.125,.095);A(g([n1[0]+.18*C(hd),n1[1]+.18*S(hd)]),g(n2),.092,.066);
 for(const s of[-1,1])A(g([n1[0]-.03,n1[1]+.09,.055*s]),g([n1[0]-.02,n1[1]+.24,.075*s]),.034,.008);
 // legs
 const w=[];const LG=[[.50,1.12,-.13,.02],[.50,1.12,.13,.14],[-.56,1.18,-.15,.56],[-.56,1.18,.15,.68]];for(let i=0;i<4;i++){const l=LG[i],fr=i<2;let ft;if(o.feet){const f=o.feet[i];ft=f.world?f.world:g([f[0],f[1],f[2]??l[2]])}else{const q=gl(ph+l[3],1.35*k,(fr?.46:.40)*k);ft=g0([(fr?.52:-.62)+q[0]+(fr?.12:-.02)*k,q[1]+.05,l[2]*.9])}
  const a=g([l[0],l[1],l[2]]);const[kn,e]=ik(a,ft,fr?.54:.60,fr?.56:.60,fr?B.F:B.F.map(x=>-x));A(a,kn,fr?.115:.150,fr?.058:.062);A(kn,e,.056,.036);const d=nrm(add(B.U.map(x=>-x),nrm(sub(e,kn)),1.2));A(add(e,d,-.02),add(e,d,.05),.046,.062,[.03,.027,.03],0);w.push(e)}
 // mane + tail
 const mc=o.mane||dk,wv=o.wind||B0.F.map(x=>-x*.55*Math.max(.25,k));const nm=o.lod?3:8;for(let i=0;i<nm;i++){const u=(i+.3)/nm,a=g([mix(n0[0],n1[0],u)-.10*(1-u)-.06,mix(n0[1],n1[1],u)+.13*(1-.4*u)]);const e=add(add(a,wv,.34),[0,.02+.09*S(t*9+i*1.3),.07*S(t*7+i)]);A(a,e,.050,.012,mc)}
 if(o.lod){const a=g([-.76,1.36]);A(a,add(add(a,wv,.9),[0,-.35+.1*S(t*8),0]),.065,.02,mc)}else for(let j=0;j<5;j++){let a=g([-.76,1.38,(j-2)*.018]);for(let i=1;i<=6;i++){const u=i/6;const b=add(g([-.76,1.38,(j-2)*.018]),[wv[0]*u*1.55,wv[1]*u-.50*u*u+(.05+.10*u)*S(t*9-i*.9+j*.5),wv[2]*u*1.55+(j-2)*.05*u+.10*u*S(t*7-i*.8+j)]);A(a,b,.050*(1-.6*u)+.006,.050*(1-.6*u),mc);a=b}}
 // tack
 if(!o.lod||o.cl){const cc=o.cl||[.14,.02,.02];const n=5,m=6,rows=[];for(let i=0;i<=n;i++){const r=[];for(let j=0;j<=m;j++){const a=(j/m*2-1)*1.75;r.push(g([.22-.52*i/n-.05*Math.abs(a)*(i/n),1.235+C(a)*.285-(Math.abs(a)>1.5?.05:0),S(a)*.285]))}rows.push(r)}cloth.grid(rows,cc,.06);
  if(!o.lod){A(g([-.28,1.50]),g([-.30,1.62]),.10,.05,[.10,.06,.03],0);A(g([.18,1.50]),g([.22,1.62]),.05,.035,[.10,.06,.03],0);const m2=[mix(n1[0],n2[0],.72),mix(n1[1],n2[1],.72)];for(const s of[-1,1]){A(g([m2[0],m2[1],.085*s]),g([.24,1.60,.07*s]),.010,.010,[.12,.05,.03],0);A(g([n1[0]+.02,n1[1]+.08,.10*s]),g([m2[0],m2[1]-.02,.088*s]),.012,.012,GOLD,.05)}}}
 return{g,B,B0,feet:w,sad:g([-.06,1.545]),head:g(n2),rein:g([.42,1.72,-.05]),pit}}
// seated pose origin for stick()
export const seat=(h,o={})=>{const B=o.B||h.B;return{p:add(h.sad,h.B.U,-.86+(o.up||0)),B,fL:[.10,.17,-.36],fR:[.10,.17,.36],hip:.86}};
export function mongol(h,o={}){const st=seat(h,{B:o.B});return saxon({...st,lean:.18,hL:[.42,1.10,-.10],hR:[.25,1.18,.32],wp:null,...o,tunic:o.tunic||[[.055,.040,.036],[.032,.034,.050],[.070,.032,.026]][(o.i||0)%3],robe:.24})}
export function miniRider(p,yaw,ph,k,i,t,o={}){const F=[S(yaw),0,C(yaw)],R=[C(yaw),0,-S(yaw)];const c=o.c||(i%4?HC.blk:HC.bay),y=.07*S(ph*PI2)*k;const P=(f,u,r=0)=>[p[0]+F[0]*f+R[0]*r,p[1]+u+y,p[2]+F[2]*f+R[2]*r];capsL.add(P(.5,1.2),P(-.55,1.26),.26,.26,c);capsL.add(P(.6,1.36),P(1.05,1.80),.19,.11,c);capsL.add(P(1.06,1.82),P(1.38,1.58),.11,.06,c);
 for(let j=0;j<4;j++){const fr=j<2;const a=S((ph+[.02,.14,.56,.68][j])*PI2)*.62*k;capsL.add(P(fr?.5:-.55,1.1,j%2?.13:-.13),[...P((fr?.5:-.55)+a,.05+.28*Math.max(0,C((ph+[.02,.14,.56,.68][j])*PI2))*k,j%2?.13:-.13)],.09,.04,c)}
 const w=P(0+.08*k,2.16);capsL.add(P(-.05,1.55),w,.20,.11,o.r||ROBE);const h=P(.05+.12*k,2.40);capsL.add(h,h,.145,.145,o.hd||[.50,.53,.62]);capsL.add([h[0],h[1]+(o.r?-.2:.06),h[2]],[h[0],h[1]+(o.r?-.14:.24),h[2]],o.r?.12:.155,o.r?.12:.014,o.r?[.95,.62,.03]:STEEL);if(i%3==0){const a=P(.2,1.9,.3);capsL.add(P(.0,1.0,.32),P(.3+.5*k,3.6-.5*k,.32),.016,.012,WOOD)}return h}
export function bow(h,d,up,pull,Q=caps){const n=10,P=[];for(let i=0;i<=n;i++){const u=i/n*2-1;P.push(add(add(h,up,u*.60),d,-.24*u*u-.10*pull*u*u+(Math.abs(u)>.85?.05:0)))}for(let i=0;i<n;i++)Q.add(P[i],P[i+1],.018,.018,[.24,.13,.06]);const s=add(h,d,-.24-.46*pull);Q.add(P[0],s,.005,.005,[.6,.6,.6]);Q.add(s,P[n],.005,.005,[.6,.6,.6]);return s}
export function arrow(p,d,Q=capsL,s=1,em=.12){Q.add(add(p,d,-.45*s),add(p,d,.40*s),.013*s,.013*s,[.34,.24,.15],em);Q.add(add(p,d,.40*s),add(p,d,.52*s),.028*s,.003,[.5,.55,.65],em);Q.add(add(p,d,-.45*s),add(p,d,-.30*s),.034*s,.016*s,[.50,.46,.42],em)}
