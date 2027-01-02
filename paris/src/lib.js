// ================= speech : loudness envelope of every spoken line, captions from the lines
const CAP=[];for(const l of VO)for(const c of l.cap)CAP.push(c);
const vo=(sp,b)=>{for(const l of VO)if(l.sp==sp&&b>=l.b0&&b<l.b1){const i=Math.floor((b-l.b0)*BT*30);return l.e[i]||0}return 0};
const says=(sp,b)=>{let k=0;for(const l of VO)if(l.sp==sp)k=Math.max(k,ss(l.b0-.5,l.b0,b)*(1-ss(l.b1,l.b1+.6,b)));return k};
// a speaking body : the head and one hand move with the voice
const speak=(sp,b,t,pose)=>{const e=vo(sp,b),s=says(sp,b);return{...pose,lean:(pose.lean||0)+.10*e,look:(pose.look||0)+.16*e-.03*s,...(pose.hLt?{hL:mix3(pose.hL,add(pose.hLt,[.05*S(t*5),.10*e+.04*S(t*3.1),0]),ss(0,1,s))}:{}),hR:pose.hRt?mix3(pose.hR,add(pose.hRt,[.05*S(t*5),.10*e+.04*S(t*3.1),0]),s):pose.hR}};
// ================= fight track of a chapter.  [beat,yaw,type,x,z,floor(0 = terrain),foes]
let HF=[],UY=[];
const FIGHT=list=>{HF=list;hk.length=0;key(-9,'guard',0);for(const[b,,ty]of HF)strike(b,ty,.45);for(let i=0;i<HF.length;i++){const B=HF[i+1];if(!B||B[0]-HF[i][0]>3){key(HF[i][0]+1.0,'guard',.4);if(B)key(B[0]-1.2,'guard',.4)}}key(99,'guard',.4);hk.sort((a,b)=>a[0]-b[0]);UY=[HF[0][1]];for(let i=1;i<HF.length;i++){let d=HF[i][1]-HF[i-1][1];while(d>PI)d-=PI2;while(d<-PI)d+=PI2;UY.push(UY[i-1]+d)}};
const fi=b=>{let i=0;while(i<HF.length-1&&b>HF[i+1][0])i++;return i};
const mYaw=b=>{if(b<HF[0][0])return UY[0];const i=fi(b);if(i==HF.length-1)return UY[i];const A=HF[i],B=HF[i+1];if(B[0]-A[0]>3)return b<A[0]+1.6?UY[i]:UY[i+1];return mix(UY[i],UY[i+1],ss(A[0]+.35,B[0]-.30,b))};
const mPos=b=>{const f=(A,x,z)=>[x,A[5]||hT(x,z),z];if(b<HF[0][0])return f(HF[0],HF[0][3],HF[0][4]);const i=fi(b),A=HF[i],B=HF[Math.min(i+1,HF.length-1)];if(B[0]-A[0]>3){const Q=b<A[0]+1.6?A:B;return f(Q,Q[3],Q[4])}const u=ss(A[0]+.3,A[0]+.85,b);return f(A,mix(A[3],B[3],u),mix(A[4],B[4],u))};
const FM={hy:mYaw,at:(x,b)=>{const y=mYaw(b),p=mPos(b);return[p[0]+S(y)*(x-.45)*.5,p[1],p[2]+C(y)*(x-.45)*.5]},floor:-99,axe:1};
function foes(t,b0,b1,o={}){HF.forEach(([bi,y,ty,hx,hz,fy0,n],i)=>{if(bi<b0||bi>b1||!n)return;const fy=fy0||hT(hx,hz);const D=[S(y),0,C(y)];const hp=[hx+D[0]*1.55,fy,hz+D[2]*1.55];const a=t-Tb(bi);if(a>2.4)return;for(let q=0;q<n;q++){const w=fy0?.55:1.05,sd=q?(q%2?1:-1)*w:0,side=[D[2]*sd,0,-D[0]*sd],t0=a-q*.05;
   if(t0<0){const x=Math.max(0,-t0-.06)*4.3;if(x>7)continue;const p=add(add(hp,D,x),side);if(!fy0)p[1]=hT(p[0],p[2]);if(cd(p)<(o.near||2.6))continue;const r=runPose(t*1.8+hash(i+q)),up=ss(.55,.2,-t0);saxon({p,yaw:y+PI,i,tunic:FRK,...r,hR:mix3(r.hR,[-.05,1.75,.25],up),hL:[.34,1.05,-.12],lean:mix(r.lean,-.05,up),wp:(i+q)%2?'sword':'spear',sh:(i+q)%2?i+q:null},t)}
   else tossed(add(hp,side),[D[0]*(4.5+3*hash(i+q))+side[0]*3+(o.push?o.push[0]*(2+3*hash(i*2+q)):0),5+3.8*hash(i*3+q),D[2]*(4.5+3*hash(i+q))+side[2]*3],bi+q*.05/BT,t,i*2.3+q*5)}
  if(a>=0){burst(50,add(hp,[0,1.2,0]),a,i*5,7,1.2);puff(4,hp,a,i,.9,.30,.8);if(o.wet)splash(hp[0]-.3,hp[2],Tb(bi),.75,t);if(a<.25)light(add(hp,[0,1.6,0]),FI(1.1*(1-a/.25)),.2)}})}
// ================= looks
const NIGHT={moon:1,fire:[.10,.030,.007],fh:6,fd:.0050,hk:.16,amT:[.030,.046,.098],amB:[.010,.012,.022]};
const look=(b,o={},hs=[])=>{let f=o.flash||0;for(const h of hs)f+=.32*hit(b,h,7);mood('night','night',0,{...NIGHT,...o,flash:f});K.moonR.value=o.mR??.10};
const CAMP=(b,P,roll=.02)=>{const c=camH(P(b));camera(c,roll*S(b*1.3));return c};
const rg=(p,yaw,pose,t,o={})=>heroAt(p,o.B||basis(yaw),pose,t,{neck:o.nk||(()=>add(p,[(pose.lean||0)*.7*S(yaw),(pose.hip||.8)+.6,(pose.lean||0)*.7*C(yaw)])),wind:o.wind||[-.8,.25,.35],so:{L:2.2,amp:1.1},...o});
// fleet : k ships, index from i0 ; f(k)-> [x,z]
const FLT=[];for(let i=0;i<54;i++){const r=i/4|0,q=i%4;FLT.push([-r*22-7*(q%2)-4*hash(i),(q-1.5)*9.5+3*(hash(i*3)-.5)])}
const armada=(t,x0,n,o={})=>{for(let i=0;i<n;i++){const X=x0+FLT[i][0],z=FLT[i][1]*(o.w||1);const d=Math.hypot(X-cam.position.x,z-cam.position.z);if(d<(o.near??7)||d>190)continue;const det=d<34&&nDet<6;const id=det?nDet++:6+(nLod++%54);const s=floatS(id,X,z,t,{p:.02*S(t+i)});if(d<80)oars(s,t*(o.v||1),i,8,E.capsL,1);if(d<60)crew(s,t*(o.v||1),14,{up:o.up||0});if(d<60)shipTorch(s,t,i*3+1,.9);else E.glows.add(s.g([6.6,4.2,0]),1.6,[hash(i),0,1.0,1.8]);if(o.wake&&d<70)for(let k=0;k<4;k++){const u=nm(t*1.3+k/4+hash(i));E.smoke.add([X+8-u*3,WL+.35+.8*u,z+(k%2?1:-1)*(.8+2*u)],.5+1.2*u,[hash(k+i),.30*(1-u),2,0])}}};
let nDet=0,nLod=0;const shipsReset=()=>{nDet=0;nLod=0};
const mist=(n,c,s,t,a=.25,br=.9)=>{for(let i=0;i<n;i++){const x=c[0]+(hash(i*1.7)-.5)*s[0]+S(t*.12+i)*3,z=c[2]+(hash(i*2.9)-.5)*s[2];const p=[x,c[1]+hash(i*3.7)*s[1],z];const d=cd(p);if(d<9)continue;E.smoke.add(p,5+5*hash(i),[hash(i*5),a*ss(9,20,d),br,0])}};
// small stick people of the two courts
const captainM=(p,yaw,t,o={})=>{const w=saxon({p,yaw,i:2,tunic:[.10,.03,.035],wp:null,sh:null,s:1.0,...o});for(let i=0;i<5;i++)caps.add(add(add(w.hd,w.U,.22+.015*i),w.F,.06-.03*i),add(add(w.hd,w.U,.40),w.F,-.10-.06*i),.028,.012,[.55,.06,.04],.05);cape(w,[.05,.08,.22],t,o.wind||[-S(yaw)*.3,.05,-C(yaw)*.3]);return w};
const kingC=(p,yaw,t,o={})=>king(p,yaw,t,o);
