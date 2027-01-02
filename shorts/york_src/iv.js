// nobody stands between the camera and the hero
let FOC=null;const blk=(p,r=.95)=>{if(!FOC)return false;const c=[cam.position.x,cam.position.y,cam.position.z],q=[p[0],p[1]+1.1,p[2]],d=sub(FOC,c),L=len(d),n=d.map(x=>x/L),e=sub(q,c),u=dot(e,n);if(u<.2||u>L-.7)return false;const w=sub(e,n.map(x=>x*u));return Math.hypot(w[0],w[1]*.55,w[2])<r};
// ================= Ivar on his shield
const LEG=[.34,.35,.42],ROP=[.50,.34,.16];
const axeD=(B,a,h)=>nrm(add(add(B.F.map(q=>q*C(a)*C(h)),B.U,S(a)),B.R,C(a)*S(h)));
// swings : list [beat, side -1|1, kind]  -> blade angle a (up), h (round)
function swing(b,L,kind){let p=null,n=null;for(const h of L){if(h[0]<=b)p=h;else{n=h;break}}const W=.34;const rest=s=>[1.25,.9*s];
 if(n&&n[0]-b<W){const u=1-(n[0]-b)/W,s=n[1];const e=u*u*u;return[mix(.75,-.42,e),mix(2.0*s,.25*s,e)]}
 if(p&&b-p[0]<.22){const u=1-(1-(b-p[0])/.22)**2,s=p[1];return[mix(-.42,-.15,u),mix(.25*s,-1.5*s,u)]}
 const t0=p?p[0]+.22:b-1,t1=n?n[0]-W:b+1;const u=ss(t0,Math.max(t0+.05,t1),b);const a0=p?[-.15,-1.5*p[1]]:rest(1),a1=n?[.75,2.0*n[1]]:rest(p?p[1]:1);return[mix(a0[0],a1[0],u)+.9*S(u*PI),mix(a0[1],a1[1],u)]}
const SITP={hip:.17,hf:-.30,lean:.10,fL:[.52,.06,-.07],fR:[.53,.06,.09]};
// o.ps body pose, o.sw [a,h] or direction, o.B ; p = where he sits
function ivar(p,B,t,o={}){if(o.foc!==0)FOC=add(p,B.U,.7);const ps={...SITP,...o.ps};let d=null;if(o.sw)d=o.sw.length==3?nrm(o.sw):axeD(B,...o.sw);const s=1.10;
 let hR=ps.hR,hL=ps.hL;if(d&&!o.keepH){const ch=add(add(p,B.U,((ps.hip)+.50*C(ps.lean))*s),B.F,(ps.hf+.50*S(ps.lean))*s);const a=Math.asin(cl(dot(d,B.U),-1,1));const c=add(add(add(ch,d,.30),B.F,.16),B.U,-.10+.12*Math.max(0,S(a)));hR=mk(add(c,d,.10));hL=o.one?(hL||[.2,.45,-.42]):mk(add(c,d,-.24))}
 const w=stick({p,B,com:o.com,col:WHITE,em:.30,...ps,hL:hL||[.15,.30,-.40],hR:hR||[.15,.34,.42],s});
 // the dead legs : bound together with rope
 if(o.bind!==0){const a=w.hip,m=mix3(w.f[0],w.f[1],.5);for(const k of[.38,.62,.86]){const q=mix3(a,m,k),r=.105*(1.1-.35*k);const e1=B.R,e2=nrm(cross(nrm(sub(m,a)),e1));const P=i=>{const an=i/8*PI2;return add(add(q,e1,C(an)*r*1.25),e2,S(an)*r)};const kn=mix3(w.f[0],w.f[1],.5);for(let i=0;i<8;i++)caps.add(P(i),P(i+1),.030,.030,ROP,.08)}}
 if(d)axe(add(w.h[1],d,o.ax??.06),d,nrm(cross(B.R,d).map((x,i)=>-x*(o.flip||1)+ .0)),o.axs||1.42);
 if(o.scarf!==0)scarf(o.nk||(()=>w.nk),t,o.wind||B.F.map((x,i)=>-x*.85+(i==1?.16:0)),{seed:1.3,L:o.L||2.0,lag:.18,floor:o.floor??-99});
 return{...w,d}}
function board(c,B,r=.98,o={}){const X=B.F,Z=B.R;E.discs.add(c,X.map(q=>q*r),Z.map(q=>q*r),.045,[.34,.045,.035]);const n=22;for(let i=0;i<n;i++){const a=i/n*PI2,b=(i+1)/n*PI2,P=a=>add(add(c,X,C(a)*r),Z,S(a)*r);caps.add(P(a),P(b),.050,.050,[.42,.43,.50],.08)}
 for(let i=0;i<4;i++){const a=i*PI/2+.4,P=(k)=>add(add(add(c,X,C(a)*r*k),Z,S(a)*r*k),B.U,.045);caps.add(P(.25),P(.95),.035,.030,[.78,.52,.10],.12)}caps.add(add(c,B.U,-.03),add(c,B.U,-.17),.20,.10,[.42,.43,.50],.06)}
const BH=1.93;const CO=[[.56,-.46],[.56,.46],[-.50,-.46],[-.50,.46]];
const tiltB=(y,pi,ro)=>rollB(pitchB(basis(y),pi),ro);
// carriers + shield + Ivar.  P(b) ground point (path) ; o.hits swings ; o.yaw
function carry(P,b,t,o={}){const v=VEL(P,b),sp=Math.hypot(v[0],v[2])/BT;const yaw=o.yaw??(sp>.3?Math.atan2(v[0],v[2]):(o.y0??PX));const F=basis(yaw),p=P(b);const run=ss(.4,2.5,sp);const ph=t*(o.cad||2.35);
 const bob=run*.045*S(ph*PI2*2);const h=o.h??BH;const c=[p[0],p[1]+h+bob,p[2]];const B=tiltB(yaw,(o.pi||0)+run*.05*S(ph*PI2+1),(o.ro||0)+run*.05*S(ph*PI2));
 if(o.men!==0)for(let i=0;i<4;i++){if(o.gone&&b>o.gone[i])continue;const[f,r]=CO[i];let q=add(add(p,F.F,f),F.R,r);q[1]=(o.gy?o.gy(q):p[1]);if(cd(q)<1.25)continue;const rp=runPose(ph+i*.27),id={...Q_,fL:[.16,0,-.1],fR:[-.14,0,.1],hip:.86,lean:.02};const m=mixPo(id,{...Q_,...rp,lean:.20},run);const g=(s)=>mk(add(add(add(c,B.F,f+.10),B.R,r+s*.16),B.U,-.07));viking({p:q,yaw,i:i+(o.id||0),...m,hL:g(-1),hR:g(1),s:.96,wp:null,lod:cd(q)>11},t)}
 if(o.bd!==0)board(c,B);let w=null;if(o.iv!==0){const sw=o.sw||swing(b,o.hits||[]);const IB=o.iy!=null?tiltB(yaw+o.iy,(o.pi||0),(o.ro||0)):B;const seat=add(c,B.U,.05);w=ivar(seat,IB,t,{sw,ps:{lean:.10+.18*cl(-sw[0]*2+.2)},wind:sp>1?add(nrm(v).map(x=>-x*.95),[0,.16,0]):[-S(yaw)*.5+.2,.1,-C(yaw)*.5+.3],nk:tt=>{const q=P(tb(tt));return[q[0]+IB.F[0]*-.1,q[1]+h+.95+bob,q[2]+IB.F[2]*-.1]},...o.ivo});
  if(o.trail!==0&&o.hits)swordTrail(bb=>{const s=swing(bb,o.hits),q=P(bb),d=axeD(IB,...s);const ch=[q[0]+IB.F[0]*.05,q[1]+h+.72,q[2]+IB.F[2]*.05];return[add(ch,d,.95),add(ch,d,1.95)]},b,[.62,.72,1.1])}
 return{c,B,w,yaw,p}}
// foes that wait ahead and are mown on the beat  hits : [bi,side,n]
function mow(P,b,t,hits,o={}){for(const[bi,s,n=2]of hits){const a=(b-bi)*BT;if(a<-2.4||a>2.2)continue;const q=P(bi),v=VEL(P,bi),F=Math.hypot(v[0],v[2])>.2?nrm([v[0],0,v[2]]):basis(o.yaw??PX).F,R=[F[2],0,-F[0]];
  for(let k=0;k<n;k++){const e=add(add(q,F,1.55+.35*k),R,-s*(.95-.85*k)*(o.w||1));e[1]=hT(e[0],e[2])+(o.up||0);const id=Math.abs(bi*7+k*3|0);if(a<0){if(cd(e)<2.8||blk(e))continue;saxon({p:e,yaw:Math.atan2(-F[0],-F[2]),i:id,hip:.76,lean:.12+.1*S(t*8+k),fL:[.28,0,-.15],fR:[-.26,0,.15],hL:[.42,1.12,-.16],hR:[.02,1.72+.1*S(t*9+k),.26],wp:k%2?'spear':'sword',sh:k%2?null:id,lod:cd(e)>10},t)}
   else flung(add(e,[0,.3,0]),[F[0]*(2.6+2*hash(id))-R[0]*(k==1?-s:s)*(3.8+3*hash(id+1)),5.5+4*hash(id+2),F[2]*(2.6+2*hash(id))-R[2]*(k==1?-s:s)*(3.8+3*hash(id+1))],Tb(bi)+.02*k,t,id*1.7+2,{sax:1,floor:e[1]-.3})}
  const hp=add(q,F,1.5);hp[1]=hT(hp[0],hp[2])+1.5;burst(60,hp,a,bi,8,1.3);if(a>=0&&a<.25)light(add(hp,[0,.5,0]),FI(1.3*(1-a/.25)),.2)}}
// crowds
const mass=(kind,t,n,f,o={})=>{for(let i=0;i<n;i++){const q=f(i);if(!q)continue;if(blk([q[0],q[3]??hT(q[0],q[1]),q[1]]))continue;man(kind,[q[0],q[3]??hT(q[0],q[1]),q[1]],q[2],i+(o.sd||0),t,{near:1.9,torch:i%(o.tk||7)==3,...o.m,...(q[4]||{})})}};
const rpt=p=>add(p,[0,0,0]);
const ROYAL={A:{tunic:[.11,.03,.135],cape:[.12,.02,.15]},O:{tunic:[.05,.10,.24],cape:[.05,.14,.42]}};
// Anglian king : big grey man, crown, long cape
function royal(k,p,yaw,ps,t,o={}){const R=ROYAL[k];const w=stick({p,yaw,B:o.B,com:o.com,col:[.52,.53,.62],face:[.60,.61,.70],em:.08,tunic:R.tunic,robe:.30,...Q_,...ps,s:o.s||1.16});if(o.crown!==0)crownOf(w,1);caps.add(add(add(w.hd,w.U,-.13),w.F,.10),add(add(w.hd,w.U,-.36),w.F,.13),.095,.02,k=='A'?[.10,.09,.10]:[.50,.46,.40]);if(o.cape!==0)cape(w,R.cape,t,o.wind||[-S(yaw)*.6,.10,-C(yaw)*.6+.12]);if(o.sw){const d=nrm(o.sw);const h=w.h[1],u=nrm(cross(d,[.2,.3,1]));caps.add(add(h,u,-.15),add(h,u,.15),.026,.026,GOLD,.1);caps.add(add(h,d,-.2),h,.024,.024,[.10,.05,.03]);const n=nrm(cross(d,u));cloth.grid([[add(add(h,d,.03),u,-.060),add(add(h,d,.03),n,.014),add(add(h,d,.03),u,.060)],[add(add(h,d,.95),u,-.045),add(add(h,d,.95),n,.010),add(add(h,d,.95),u,.045)],[add(h,d,1.18),add(h,d,1.18),add(h,d,1.18)]],[.60,.68,.86],.26);cloth.grid([[add(add(h,d,.03),u,.060),add(add(h,d,.03),n,-.014),add(add(h,d,.03),u,-.060)],[add(add(h,d,.95),u,.045),add(add(h,d,.95),n,-.010),add(add(h,d,.95),u,-.045)],[add(h,d,1.18),add(h,d,1.18),add(h,d,1.18)]],[.60,.68,.86],.26)}return w}
const fireAt=(t,L,s=1)=>{for(const[x,z,k=1]of L){const p=[x,hT(x,z),z];if(cd(p)<3||cd(p)>120)continue;for(let i=0;i<5;i++)flame([p[0]+(hash(i+x)-.5)*1.2*k*s,p[1]+.1,p[2]+(hash(i*3+z)-.5)*1.2*k*s],(1.0+.9*hash(i*5+x))*k*s,i*1.7+x,.18,1,.6)}};
const roofFire=(t,ids,s=1,up=1)=>{for(const i of ids){const r=ROOF[i];if(!r)continue;const q=[r[0],r[1],r[2]];if(cd(q)<4)continue;for(let k=0;k<7;k++){const u=(k/6-.5)*2*r[5]*.8,e=(hash(k+i)-.5)*1.6;flame(r[3]?[r[0]+u,r[1]-.5-Math.abs(e)*.8,r[2]+e]:[r[0]+e,r[1]-.5-Math.abs(e)*.8,r[2]+u],(1.5+1.2*hash(k*3+i))*s,k*1.9+i,.22,1,.5)}for(let k=0;k<4;k++){const a=nm(t*.35+k/4+i*.3);E.smoke.add([q[0]-2.5*a,q[1]+1.5+6*a,q[2]+a],(1.2+2.6*a)*s,[hash(k+i),.34*(1-a),.5,0])}}};
const embers=(c,t,k=1)=>sparks(Math.round(120*k),[c[0],c[1]-1,c[2]],[22,9,16],t,2.2,[-1.5,0,.3],0,1,.026);
