import * as T from 'three';
import * as E from './engine.js';
import {stick,walkPose,runPose,hero,roman,cow,torch,spear,cape,gait,WHITE,SKIN,WOOD,GOLD,DARK,STEEL} from './chars.js';
const {U,K,G,cam,cl,ss,mix,mix3,add,sub,nrm,hash,fbm,vn,light,shadow,SB,scene}=E;const S=Math.sin,C=Math.cos,PI2=Math.PI*2;
export const BT=64/90; // 84.375 bpm
const FR=1536,FPS=30;
// ---------------- terrains
const pathV=(x,z)=>Math.exp(-x*x/18);
const hV=(x,z)=>{const d=Math.hypot(x*1.15,z);return (fbm(x*.09+3,z*.09,3)-.45)*1.1*ss(2,14,d)+(26*ss(75,190,d)+ (fbm(x*.02+9,z*.02+4,3)-.2)*34*ss(80,170,d))};
const gapx=z=>3*S(z*.045);
const hP=(x,z)=>{const u=Math.abs(x-gapx(z));const e=Math.exp(-((z/34)**2));return (46*ss(6.5,58,u)*(.72+.6*fbm(x*.03+5,z*.03+1,3))+4*ss(6,12,u)*fbm(x*.15,z*.15,2))*e+(fbm(x*.08,z*.08,3)-.45)*.9*ss(3,12,u)+16*ss(120,260,Math.abs(z))*fbm(x*.02,z*.02+8,2)};
const hB=(x,z)=>(fbm(x*.11+30,z*.11,3)-.45)*1.3*ss(1.5,9,Math.hypot(x,z))+72*ss(28,120,z)*(1-.45*ss(20,95,Math.abs(x)))+4*ss(30,60,z)*(fbm(x*.05,z*.05,3)-.5);
const sets={};
function cyp(sb,p,h,sd){sb.log(p,add(p,[0,h*.2,0]),.09*h/5,[.07,.045,.03]);for(let i=0;i<70;i++){const k=Math.pow(hash(i+sd),.8),a=hash(i*3+sd)*PI2,r=h*.11*Math.sin(Math.PI*Math.pow(1-k,.65)*.93+.1)+.05;const b=add(p,[C(a)*r,h*(.12+k*.8),S(a)*r]);const w=h*.055;sb.tri(add(b,[S(a)*w,0,-C(a)*w]),add(b,[-S(a)*w,0,C(a)*w]),add(b,[-C(a)*r*.35,h*.2,-S(a)*r*.35]),[.022+.02*hash(i),.045+.03*hash(i+9),.022])}}
function grass(sb,hf,cx,cz,rad,n,sd,clear){for(let i=0;i<n;i++){const r=rad*Math.pow(hash(i*2.1+sd),.75),a=hash(i*5.3+sd)*PI2,x=cx+C(a)*r,z=cz+S(a)*r;if(clear&&clear(x,z))continue;if(vn(x*.5+sd,z*.5)<.32)continue;const h=.10+.26*hash(i*7.7);const k=hash(i*1.9);for(let j=0;j<3;j++)sb.blade([x+j*.05-.05,hf(x,z)-.02,z+hash(i+j)*.08],h*(.7+.5*hash(i+j*3)),.012+r*.0005,[(hash(i+j)-.35)*.2,(hash(i*3+j)-.5)*.15],hash(i+j)*3,mix3([.17,.13,.045],[.09,.115,.04],k))}}
function build(){const mk=(hf,f,a)=>{const g=new T.Group();g.add(E.terrain(hf,...a));const sb=new SB();f(sb);g.add(sb.mesh());g.visible=false;scene.add(g);return g};
 sets.V=mk(hV,sb=>{grass(sb,hV,0,2,26,15000,1);grass(sb,hV,0,40,60,6000,8);for(let i=0;i<130;i++){const r=4+Math.pow(hash(i),.6)*60,a=hash(i+40)*PI2,x=C(a)*r,z=S(a)*r;if(Math.abs(x)<3.4&&z<8)continue;if(x>0&&x<6.5&&z>0)continue;sb.rock([x,hV(x,z),z],.12+.45*hash(i+80)**2,i,[.24,.22,.21])}
   for(let i=0;i<46;i++){const x=(i%2?-1:1)*(9+hash(i)*45),z=12+hash(i+7)*70;cyp(sb,[x,hV(x,z)-.1,z],4.5+4*hash(i+3),i*77)}},[-230,230,-230,230,260,260,1]);
 sets.R=mk((x,z)=>hR(x,z),sb=>{grass(sb,hR,0,0,30,17000,3);for(let i=0;i<60;i++)sb.rock([(hash(i)-.5)*60,0,(hash(i+5)>.5?1:-1)*(4.2+hash(i+9)*14)],.15+.4*hash(i+2),i+300,[.22,.2,.2])},[-120,120,-60,60,240,120,1]);
 sets.P=mk(hP,sb=>{grass(sb,hP,0,-34,34,9000,5,(x,z)=>Math.abs(x-gapx(z))<2.6);grass(sb,hP,-25,-8,16,7000,6);for(let i=0;i<150;i++){const z=-70+hash(i)*120,sd=hash(i+3)>.5?1:-1,x=gapx(z)+sd*(5.4+hash(i+5)*9);sb.rock([x,hP(x,z),z],.3+1.1*hash(i+6)**2,i+99,[.24,.22,.22])}
   for(let i=0;i<60;i++){const sd=i%2?-1:1,z=-68+hash(i+1)*75,x=gapx(z)+sd*(11+hash(i+4)*34);if(x<-14&&x>-42&&z>-26)continue;cyp(sb,[x,hP(x,z)-.2,z],5+4*hash(i+8),i*31+5)}
 },[-150,150,-190,190,260,300,1]);
 const pal=new SB();for(let i=0;i<34;i++){const x=-7.6+i*.46;if(Math.abs(x)<2.9)continue;pal.log([x,-.3,.6*hash(i)],[x+.06*(hash(i)-.5),2.6+.35*hash(i+2),.6*hash(i)],.21,[.19+.07*hash(i+5),.115,.06],.42)}
 for(const sx of[-5.6,5.6]){for(const[a,b]of[[-1,-1],[1,-1],[-1,1],[1,1]])pal.log([sx+a*1.1,0,2.6+b*1.1],[sx+a*.85,6.2,2.6+b*.85],.13,[.17,.10,.055]);for(let i=0;i<9;i++)pal.log([sx-1.3+i*.32,4.5,1.3],[sx-1.3+i*.32,4.5,3.9],.13,[.2,.12,.06]);for(let i=0;i<9;i++)pal.log([sx-1.25+i*.31,4.5,1.35],[sx-1.25+i*.31,5.4,1.35],.10,[.19,.11,.06],.12);pal.log([sx-1,.2,1.6],[sx+1,4.4,1.6],.07,[.16,.1,.05]);pal.log([sx+1,.2,1.6],[sx-1,4.4,1.6],.07,[.16,.1,.05]);
   const y=6.2,r=1.7,pk=[sx,7.6,2.6];const c=[[-r,-r],[r,-r],[r,r],[-r,r]].map(([a,b])=>[sx+a,y,2.6+b]);for(let i=0;i<4;i++)pal.tri(c[i],c[(i+1)%4],pk,[.16,.07,.045])}
 // tents
 for(let i=0;i<10;i++){const x=(i%2?-1:1)*(1.8+hash(i)*3.4),z=9+i*2.6;const a=[x-1.4,0,z-1.6],b=[x+1.4,0,z-1.6],c=[x+1.4,0,z+1.6],d=[x-1.4,0,z+1.6],p=[x,2.3,z-1.6],q=[x,2.3,z+1.6],k=[.42,.36,.27];pal.quad(a,p,q,d,k);pal.quad(b,c,q,p,k);pal.tri(a,b,p,[.2,.16,.12]);pal.tri(d,q,c,k)}
 sets.pal=pal.mesh();sets.pal.visible=false;scene.add(sets.pal);
 sets.B=mk(hB,sb=>{grass(sb,hB,0,2,24,14000,12);for(let i=0;i<90;i++){const x=(hash(i)-.5)*46,z=-8+hash(i+4)*46;if(Math.abs(x)<2.6&&z<14)continue;sb.rock([x,hB(x,z),z],.2+.8*hash(i+6)**2,i+500,[.2,.19,.2])}for(let i=0;i<14;i++){const x=(i%2?-1:1)*(8+hash(i)*20),z=8+hash(i+3)*24;cyp(sb,[x,hB(x,z)-.1,z],5+3*hash(i),i*13)}},[-150,150,-40,190,240,240,0]);
}
const hR=(x,z)=>(fbm(x*.16+11,z*.16+4,3)-.45)*.5*ss(2.2,6,Math.abs(z));
const show=n=>{for(const k in sets)sets[k].visible=k==n||(k=='pal'&&n=='P')};
// ---------------- moods
const V3=(u,a,k=1)=>u.value.set(a[0]*k,a[1]*k,a[2]*k);
const M={
 sunset:{top:[.055,.10,.24],hor:[.80,.24,.07],amT:[.30,.26,.40],amB:[.22,.12,.10],key:[2.3,1.15,.5],kd:[-.62,.36,-.45],rim:[.55,.25,.12],fog:[.40,.15,.085],fd:.0048,g1:[.30,.20,.07],g2:[.17,.19,.065],cl:.9,cc:[.50,.16,.13],star:0,sun:.55,sunD:[-.12,.10,1],fire:[0,0,0],fh:3},
 dusk:{top:[.022,.022,.095],hor:[.42,.115,.20],amT:[.19,.15,.34],amB:[.10,.06,.10],key:[.75,.42,.62],kd:[-.6,.5,-.5],rim:[.22,.12,.28],fog:[.17,.065,.14],fd:.0085,g1:[.21,.15,.07],g2:[.12,.13,.06],cl:.95,cc:[.24,.07,.15],star:.5,sun:0,sunD:[-.12,.02,1],fire:[.0,.0,0],fh:3},
 night:{top:[.006,.014,.030],hor:[.045,.055,.075],amT:[.055,.095,.15],amB:[.030,.032,.045],key:[.24,.36,.50],kd:[-.55,.62,-.4],rim:[.075,.09,.12],fog:[.030,.036,.050],fd:.0085,g1:[.17,.13,.06],g2:[.09,.11,.05],cl:.9,cc:[.028,.036,.05],star:1,sun:0,sunD:[0,.02,1],fire:[.35,.10,.02],fh:4},
 dawn:{top:[.10,.20,.42],hor:[.90,.33,.24],amT:[.36,.33,.46],amB:[.24,.15,.14],key:[2.2,1.25,.85],kd:[.6,.34,-.45],rim:[.5,.28,.24],fog:[.36,.17,.17],fd:.0042,g1:[.29,.21,.08],g2:[.16,.20,.075],cl:.8,cc:[.60,.22,.22],star:0,sun:.5,sunD:[.1,.06,1],fire:[0,0,0],fh:3}};
function mood(a,b,k=0,o={}){a=M[a];b=M[b||'night'];const f=q=>Array.isArray(a[q])?mix3(a[q],b[q],k):mix(a[q],b[q],k);const g=q=>o[q]??f(q);V3(K.top,g('top'));V3(K.hor,g('hor'));V3(U.uAmbT,g('amT'));V3(U.uAmbB,g('amB'));V3(U.uKeyCol,g('key'));V3(U.uKeyDir,nrm(g('kd')));V3(U.uRim,g('rim'));V3(U.uFog,g('fog'));U.uFogD.value=g('fd');V3(U.uG1,g('g1'));V3(U.uG2,g('g2'));K.cloud.value=g('cl');V3(K.cCol,g('cc'));K.star.value=g('star');K.sun.value=g('sun');V3(K.sunD,nrm(g('sunD')));V3(K.fire,g('fire'));K.fireH.value=g('fh');K.moon.value=0;K.sha.value=0;U.uFogHK.value=o.hk||0;U.uFogH.value=o.fh0||0}
function camera(p,l,fov=40,roll=0){cam.fov=fov;cam.position.set(...p);cam.up.set(S(roll),C(roll),0);cam.lookAt(...l);cam.updateProjectionMatrix()}
const sh=(c,r)=>{shadow.c=c;shadow.r=r};
const ez=(a,b,x)=>ss(a,b,x),pulse=(b,k=5)=>Math.exp(-(b-Math.floor(b))*k),hit=(b,at,k=4)=>b<at?0:Math.exp(-(b-at)*k);
const lerpK=(ks,b)=>{let i=0;while(i<ks.length-2&&b>ks[i+1][0])i++;const A=ks[i],B=ks[i+1];const k=ss(A[0],B[0],b);return A.slice(1).map((a,j)=>mix3(a,B[j+1],k))};
const FIRE=[4.6,1.75,.42];const fl=(t,s=0)=>.82+.18*S(t*17+s)*S(t*11.3+s*2);
function sparks(n,ctr,spread,t,up=2.2,wind=[0,0,0],sd=0,k=1){for(let i=0;i<n;i++){const T0=1.2+hash(i+sd)*1.4,a=(t/T0+hash(i*3+sd))%1;const p=[ctr[0]+(hash(i*7+sd)-.5)*spread[0]+wind[0]*a*T0+S(t*3+i)*.15,ctr[1]+(hash(i*5+sd))*spread[1]+up*a*T0,ctr[2]+(hash(i*11+sd)-.5)*spread[2]+wind[2]*a*T0+C(t*2.6+i)*.15];E.glows.add(p,.045,[hash(i),0,(1-a)*1.3*k,2.2])}}
function dust(n,c,sp,s,al,t,vx=0,sd=0,br=1){for(let i=0;i<n;i++){const u=(t*.12+hash(i*3.3+sd))%1;E.smoke.add([c[0]+(hash(i+sd)-.5)*sp[0]+vx*u,c[1]+hash(i*2+sd)*sp[1],c[2]+(hash(i*5+sd)-.5)*sp[2]],s*(.7+.7*hash(i*9+sd)),[hash(i*13+sd),al*S(u*Math.PI),br,0])}}
let hill=null;function hillLights(k,t,col=1){if(!hill){hill=[];for(let i=0;i<5200;i++){const a=hash(i*1.1)*PI2,r=95+hash(i*2.3)*75;const x=C(a)*r,z=S(a)*r;if(vn(x*.045,z*.045)<.40)continue;hill.push([x,hV(x,z)+1.2,z])}}for(let i=0;i<hill.length;i++)E.glows.add(hill[i],.42,[hash(i),0,k*(.5+.6*hash(i*3)),1.6])}
// herd layout in V: rows stretching away
const herd=[];for(let i=0;i<900;i++){const z=9+Math.pow(hash(i*1.7),.7)*78,x=(hash(i*2.9)-.5)*(16+z*.75);herd.push([x,z,hash(i*4.1)*PI2,i])}
function herdStand(t,lit=0){for(const[x,z,y,i]of herd){if(Math.hypot(x-1,z)<6)continue;const p=[x,hV(x,z),z];if(z<24)cow({p,yaw:y,seed:i,headP:hash(i)>.5?1.15:.1,mode:'stand',lod:z>17},t);else{const F=[S(y)*.7,0,C(y)*.7];const hk=.35+.65*hash(i),c=hash(i+1)>.7?[.42*hk,.38*hk,.33*hk]:[.34*hk,.17*hk,.085*hk];const q=add(p,[0,1.0,0]);E.capsL.add(add(q,F,-1),add(q,F),.42,.38,c);E.capsL.add(add(q,F,1.3),add(add(q,F,1.9),[0,.2,0]),.2,.16,c);E.capsL.add(add(p,F,-.9),add(q,F,-.9),.12,.16,c);E.capsL.add(add(p,F,.8),add(q,F,.8),.12,.16,c)}}}
const nm=b=>(b%1+1)%1;
// ================= SHOTS =================  b = beat (0..72)
const shots=[
[0,8,(t,b)=>{ // hook: hero and a cow at sunset, then reveal
 show('V');const k=ez(3,8,b);mood('sunset','dusk',k*.75,{hk:.35,fh0:-.5});sh([0,0,3],mix(9,20,k));
 const [p,l]=lerpK([[0,[0,1.35,-13.6],[0,3.1,0]],[3,[.0,1.30,-12.4],[0,2.9,0]],[8,[-1.5,9.5,-15],[0,6.0,20]]],b);camera(p,l,40);
 const pat=ss(.8,1,nm(b))*(b<4?1:0);const turn=ss(3.6,4.6,b);
 hero({p:[-1.35,0,0],yaw:mix(Math.PI/2,0,turn),lean:.02,hR:mix3([.62,1.26+.06*pat,-.02],[.05,.8,.24],turn),hL:[.02,.92,-.2],look:.1},t,[-.55,0,-.15+turn*.0]);
 cow({p:[1.35,0,0],yaw:-Math.PI/2,seed:3.3,col:[.42,.20,.08],headP:.22-.1*pat,mode:'stand',chew:S(b*Math.PI)},t);herdStand(t);hillLights(ss(3.5,7,b)*1.6,t);
 }],
[8,12,(t,b)=>{ // the only way out
 show('P');mood('dusk','night',.25,{hk:.5,fh0:0});sh([0,0,-50],16);const k=ez(8,12,b);
 const [p,l]=lerpK([[8,[.55,2.5,-62.5],[-.1,5.2,-10]],[10,[.6,2.35,-60.5],[-.1,5.2,-10]],[12,[1.1,2.3,-36],[0,3.2,0]]],b);camera(p,l,42);
 hero({p:[-.7,hP(-.7,-54),-54],yaw:0,...{fL:[.05,0,-.2],fR:[-.05,0,.2],hip:.86},hL:[.1,.98,-.22],hR:[.1,.98,.22]},t,[.5,.05,-.35]);
 romansWall(t,b,0);campLights(t,1);
 }],
[12,16,(t,b)=>{ // shield wall
 show('P');mood('dusk','night',.55,{hk:.3});sh([0,0,-4],12);const q=(b-12)/4;camera([mix(-2.6,1.6,q),1.35,-12.6+q*1.6],[mix(-1.2,.6,q),2.1,0],40,.0);
 romansWall(t,b,1);campLights(t,.7);const w=walkPose((b-12)/2+.25);const x=mix(-3.4,1.4,q);const p=[x,hP(x,-6.4),-6.4];const e=ss(15,15.4,b);roman({p,yaw:mix(Math.PI/2,Math.PI*.85,e),cmd:1,s:1.12,...w,...(e>0?{fL:mix3(w.fL,[0,0,-.18],e),fR:mix3(w.fR,[0,0,.18],e),hR:mix3(w.hR,[.55,1.65,.35],e)}:{}),wind:[-.35,0,-.1]},t);
 torch([-4.6,0,-7],[-4.6,2.1,-7],t,3);torch([4.4,0,-6.6],[4.4,2.1,-6.6],t,5);light([-4.6,2.5,-7.2],FIRE.map(x=>x*1.3*fl(t)),.13);light([4.4,2.5,-6.8],FIRE.map(x=>x*1.3*fl(t,3)),.13);sparks(30,[0,.5,-6],[12,2,3],t);
 }],
[16,20,(t,b)=>{ // tying wood
 show('V');mood('dusk','night',.55,{hk:.4,fh0:-.4});sh([1,0,8],15);const q=b-16;const [p,l]=lerpK([[16,[-3.0,1.75,-6.6],[.55,1.75,1.5]],[20,[-3.9,2.6,-8.0],[.6,2.5,6]]],b);camera(p,l,42);row(t,b,'tie');hillLights(1.2,t);
 }],
[20,24,(t,b)=>{ // ignition wave
 show('V');const f=ss(21,24,b);mood('dusk','night',.75+.25*ss(20,21,b),{hk:.45,fh0:-.4,fire:[.5*f,.16*f,.03*f]});sh([1,0,8],16);const [p,l]=lerpK([[20,[-2.6,1.7,-6.0],[.5,2.0,1.5]],[21.4,[-2.9,1.9,-6.8],[.6,2.2,3]],[24,[-6.5,9.5,-13],[1.5,3.0,26]]],b);camera(p,l,42);row(t,b,'lit');hillLights(1.1,t);sparks(90,[1,1.8,8],[4,1,22],t,2.4,[.3,0,0],4,f);
 }],
[24,28,(t,b)=>run(t,b,0)],[28,32,(t,b)=>run(t,b,1)],
[32,37,(t,b)=>{ // far view: the hill is moving
 show('P');const q=(b-32)/5;mood('night','night',0,{hk:.35,fire:[.22,.06,.012],fh:5});sh([4,0,-34],12);camera([mix(9.9,9.0,q),hP(9.5,-44)+2.3,mix(-45,-43.6,q)],[mix(-15.2,-15.8,q),11.5,-12],53);
 climb(t,b,1);const gy=hP(5.3,-36.2);roman({p:[5.3,gy,-36.2],yaw:-.75,cmd:1,s:1.12,hR:mix3([.1,.8,.24],[.35,1.95,.1],ss(33,33.4,b)),hL:[.0,.95,-.25],look:.25,wind:[.4,0,-.25]},t);
 for(const[x,z,i]of[[3.4,-37.4,1],[4.6,-33.6,2],[1.6,-36.4,3]]){roman({p:[x,hP(x,z),z],yaw:-.8,shield:1,spear:1,hR:[.1,1.1,.3],look:.2,lean:-.05*ss(32+i*.5,33+i*.5,b)},t)}
 torch([2.9,hP(2.9,-35.2),-35.2],[2.9,hP(2.9,-35.2)+2.3,-35.2],t,2);light([3.6,2.7+gy,-36.8],FIRE.map(x=>x*1.1*fl(t)),.13);campLights(t,.6);
 }],
[37,42,(t,b)=>{ // romans leave the pass
 show('P');mood('night','night',0,{hk:.35,fire:[.22,.06,.012],fh:5});sh([-5,0,-10],18);const [p,l]=lerpK([[37,[3.5,3.2,-25],[-1,2.2,0]],[42,[9,15,-40],[-15,8.5,-8]]],b);camera(p,l,44);
 climb(t,b,1);campLights(t,.8);for(let i=0;i<230;i++){const d0=hash(i)*13,go=37.0+hash(i+3)*1.7,s=Math.max(0,(b-go)*BT*6.6);const u=d0*.9+s;const sx=-6+hash(i+7)*12,sz=-1.5-hash(i+9)*3.5;let x,z;const k=ss(0,9,s);const lane=(hash(i+11)-.5)*6;const tx=-3-s*.72,tz=-10+lane-s*.10;x=mix(sx,tx,k);z=mix(sz,tz,k);const y=hP(x,z);const mv=s>.05;const yaw=mv?mix(Math.PI,-Math.PI/2-.12,k):Math.PI;const d=Math.hypot(x-p[0],z-p[2]);roman({p:[x,y,z],yaw,...(mv?runPose(s/2.3+hash(i)):{}),shield:d<48,shAt:[.25,1.0,-.28],lod:d>17},t);if(i%5==0){const tp=[x,y+2.3,z];E.flames.add(tp,.26,[hash(i)*9,mv?.6:0,1,0]);E.glows.add(add(tp,[0,.2,0]),1.0,[hash(i),0,.5,2]);E.capsL.add([x,y+1.2,z],tp,.025,.03,WOOD)}}
 const gy=hP(3.0,-15);roman({p:[3.0,gy,-15],yaw:-1.9+.0*b,cmd:1,s:1.12,hR:[.62,1.62+.12*hit(b,37)+.12*hit(b,39),.15],hL:[0,.9,-.3],lean:.08,wind:[.4,0,0]},t);light([-3,2.6,-11],FIRE.map(x=>x*1.4*fl(t)),.08);light([-9,5,-11],FIRE.map(x=>x*1.4*fl(t,2)),.08);light([2,2.6,-6],FIRE.map(x=>x*fl(t,4)),.1);dust(14,[-7,1,-10],[16,2,6],2.6,.20,t);
 }],
[42,48,(t,b)=>{ // silence on the ridge
 show('B');const q=(b-42)/6;mood('night','night',0,{hk:1.25,fh0:1.0,fd:.018,star:.5});sh([0,0,0],11);camera([mix(1.7,.9,q),mix(1.5,1.25,q),mix(-7.6,-5.8,q)],[0,mix(2.3,3.2,q),3],42,.02*S(b));creep(t,b,0);bull(t,b,ss(43.5,47,b)*.10);dust(26,[0,1,8],[22,3,14],4.2,.42,t,2);
 }],
[48,52,(t,b)=>{ // the mountain opens its eyes
 show('B');const f=1;mood('night','night',0,{hk:.5,fh0:.4,fd:.0035,fire:[.5,.14,.025],fh:2.6,star:.6,kd:[.05,.42,.9],key:[3.0,1.15,.28],rim:[.9,.34,.08]});sh([0,0,0],11);const q=(b-48)/4;camera([mix(.9,.5,q),mix(1.0,.8,q),mix(-7.4,-9.6,q)],[0,mix(6.6,7.6,q),10],mix(50,58,q),.02*S(b*2));creep(t,b,1);bull(t,b,ss(48,48.35,b)*(1+.35*hit(b,48)+.2*pulse(b)));light([-3,3,6],[7,2.4,.5],.1);dust(12,[0,1,9],[24,2,10],4,.28,t,2);sparks(120,[0,1,8],[22,12,16],t,3,[0,0,0],7,1);
 }],
[52,57,(t,b)=>{ // it was cows
 show('R');const q=(b-52)/5;mood('night','night',.0,{hk:.45,fire:[.35,.10,.02]});sh([0,0,1],9);const push=ss(52,52.35,b);camera([mix(.35,.25,q),mix(1.75,1.7,q),mix(-9.6,-8.6,q)],[mix(.15,.08,q),2.25,0],40);
 const jab=hit(b,54.0,2.4)*ss(54,54.06,b)*1.4;const lk=ss(53.6,54,b)*(1-ss(54.5,55,b));
 const cw=cow({p:[1.62-.15*lk,0,.9],yaw:-Math.PI/2-.55,seed:3.3,col:[.42,.20,.08],headP:-.02-.1*lk,mode:'stand',bundle:1,lit:1,chew:S(b*Math.PI)*1.3,lean:.12},t);
 const c0=[-.98,0,0];const he=ss(54.1,54.7,b);const w=roman({p:c0,yaw:Math.PI/2,cmd:1,s:1.1,hip:.86,lean:-.10-.12*jab,look:.05,hL:[.05,.8,-.25],hR:[.1,.82,.25],helm:true,helmAt:null,wind:[-.15,0,0]},t);
 if(lk>0){const a=cw.H(.40,-.07,0);E.caps.add(a,mix3(a,[-.74,1.88+.09*S(b*18),-.10],lk),.05,.07,[.75,.22,.25])}
 torch(add(w.h[1],[0,-.35,0]),add(w.h[1],[.12,.55,0]),t,3,.26);
 for(let i=0;i<34;i++){const x=(i%9-4)*1.75+hash(i)*.9+.6,z=2.8+Math.floor(i/9)*2.3+hash(i+5);cow({p:[x,hR(x,z),z],yaw:Math.PI+(hash(i+3)-.5)*.7,seed:i+20,headP:.05,bundle:1,lit:1,chew:S((b+(i%2))*Math.PI),mode:'stand',lod:z>8.5,lean:.12,glow:.9},t)}
 light([1.0,2.9,-1.2],FIRE.map(x=>x*1.0*fl(t)),.16);light([-2.5,2.9,2.4],FIRE.map(x=>x*1.0*fl(t,2)),.16);light([3.4,3,2.4],FIRE.map(x=>x*fl(t,5)),.16);light([-.4,2.4,-3],[2.2,1.2,.6],.2);sparks(50,[0,2,3],[13,1,6],t);dust(8,[0,.4,6],[18,1.4,5],3.2,.25,t,1);
 }],
[57,65,(t,b)=>{ // the army walks out
 show('P');mood('night','dawn',.0+.28*ss(60,65,b),{hk:.45,fh0:0});const adv=(b-57)*BT*1.055*1.4;const hz=-5.5+adv;sh([0,0,hz-7],17);
 const [o,l]=lerpK([[57,[1.5,1.15,5.2],[0,1.9,0]],[60,[1.2,1.5,6.2],[0,2.3,-3]],[65,[-1.5,13.5,15],[0,1.5,-14]]],b);const zc=hz;camera([o[0]+gapx(zc+o[2]),o[1],zc+o[2]],[l[0]+gapx(zc+l[2]),l[1],zc+l[2]],42);
 const cx=z=>gapx(z);hero({p:[cx(hz),hP(cx(hz),hz),hz],yaw:0,s:1.08,...walkPose((b-57)/2,1.32),look:.05},t,[.25*S(t*2),0,-.42]);
 for(let i=0;i<420;i++){const r=Math.floor(i/6),c=i%6-2.5;const z=hz-2.6-r*1.35-hash(i)*.25,x=cx(z)+c*.85+(hash(i+2)-.5)*.2;const d=r;const h=stick({p:[x,hP(x,z),z],yaw:0,...walkPose((b-57)/2,1.4),col:[.62,.64,.70],tunic:[[.20,.05,.045],[.13,.11,.10],[.22,.15,.08]][i%3],hR:[.12,1.12,.26],lod:d>9});const q=h.h[1];if(i%6!=2)spear(add(q,[0,-1,0]),add(q,[0,1.3,0]),d>9?E.capsL:E.caps);if(i%19==4||i==2){const tp=add(q,[0,1.0,0]);E.capsL.add(q,tp,.025,.03,WOOD);E.flames.add(tp,.27,[hash(i)*9,-.0,1,0]);E.glows.add(add(tp,[0,.2,0]),1.1,[hash(i),0,.5,2.4])}}
 light([cx(hz)+1.4,2.7,hz-2.2],FIRE.map(x=>x*1.1*fl(t)),.12);light([cx(hz)-1.8,2.8,hz-6],FIRE.map(x=>x*1.1*fl(t,3)),.12);light([cx(hz),2.8,hz+2.6],[2.6,1.7,1.1],.14);dust(10,[cx(hz),.3,hz-6],[7,.8,16],1.9,.22,t);
 }],
[65,69,(t,b)=>{ // commander finds out
 show('P');mood('night','dawn',.45+.25*ss(65,69,b),{hk:.25});const X=-24,Z=-7,Y=hP(X,Z);sh([X,Y,Z],9);const q=(b-65)/4;const CX=X-6.0-.4*q,CZ=Z-4.3;camera([CX,Math.max(hP(CX,CZ)+1.7,Y+2.4),CZ],[X+9.5,Y-2.4,Z+5.2],44);
 const bt=hit(b,67,2.2)*ss(67,67.05,b);const up=.55*S(Math.min(1,Math.max(0,(b-67)/.8))*Math.PI)*(b>67?1:0);const mv=.8*ss(67,67.8,b);
 const px=X+1.4+mv,pz=Z+.5+mv*.3;roman({p:[px,hP(px,pz)+up,pz],yaw:1.35,cmd:1,s:1.1,hL:mix3([.12,1.62,-.22],[.3,1.75,-.6],bt),hR:mix3([.12,1.62,.22],[.3,1.75,.6],bt),lean:.12+.3*bt,wind:[.1,0,0]},t);
 cow({p:[X-.75+.55*ss(66.8,67.02,b)*(1-ss(67.2,68,b)),hP(X-.75,Z)-.02,Z],yaw:1.35,seed:3.3,col:[.42,.20,.08],headP:.35-.4*bt,mode:'stand',bundle:1,lit:.8,chew:S(b*Math.PI),lean:.1},t);for(const[dx,dz,i]of[[-.6,2.6,5],[2.6,4.2,6],[-2.6,4.4,7],[3.8,-2.2,9]]){const x=X+dx,z=Z+dz;cow({p:[x,hP(x,z)-.05,z],yaw:hash(i)*6,seed:i+20,headP:1.1,bundle:1,lit:.7,mode:'stand',lean:.1},t)}
 light([X-.4,Y+2.6,Z-.8],FIRE.map(x=>x*.9*fl(t)),.16);light([X+.6,Y+2.8,Z+2.6],FIRE.map(x=>x*.8*fl(t,3)),.16);
 // tiny column far below
 const hz=14+(b-65)*1.6;for(let i=0;i<520;i++){const z=hz-Math.floor(i/5)*1.1,x=gapx(z)+(i%5-2)*.8;const y=hP(x,z);E.capsL.add([x,y+.5,z],[x,y+1.25,z],.17,.13,[.30,.10,.09]);E.capsL.add([x,y+1.6,z],[x,y+1.65,z],.19,.19,[.75,.76,.8]);if(i%14==3){E.glows.add([x,y+2.3,z],.9,[hash(i),0,.85,2.4])}}
 hero({p:[gapx(hz+3),hP(gapx(hz+3),hz+3),hz+3],yaw:0,s:1.35,...walkPose((b-65)/2)},t,[.3,0,-.5]);
 }],
[69,72,(t,b)=>{ // dawn becomes sunset: loop
 U.uT.value=t-72*BT;show('V');const k=ss(69.2,71.6,b);mood('dawn','sunset',k,{hk:.35,fh0:-.5});K.sunD.value.set(-.12,.10,1).normalize();const kk=1-k;sh([0,0,3],mix(9,13,kk));const [p,l]=lerpK([[69,[-1.6,3.4,-17.5],[0,3.9,0]],[72,[0,1.35,-13.6],[0,3.1,0]]],b);camera(p,l,40);
 const w=walkPose((b-69)/2),e=ss(70.4,71,b);const x=mix(-3.1,-1.35,ss(68.5,71,b));const tt=t-72*BT;const pat=ss(.8,1,nm(b))*e;
 hero({p:[x,0,0],yaw:Math.PI/2,lean:mix(.07,.02,e),fL:mix3(w.fL,[0,0,-.11],e),fR:mix3(w.fR,[0,0,.11],e),hip:mix(w.hip,.88,e),hR:mix3(w.hR,[.62,1.26+.06*pat,-.02],e),hL:mix3(w.hL,[.02,.92,-.2],e),look:.1},tt,[-.55,0,-.15]);
 cow({p:[1.35,0,0],yaw:-Math.PI/2,seed:3.3,col:[.42,.20,.08],headP:.22-.1*pat,mode:'stand',chew:S(b*Math.PI),bundle:1-ss(70,70.6,b)},tt);herdStand(tt);
 }]];
// ---------- shared pieces
function romansWall(t,b,near){for(let r=0;r<(near?4:3);r++)for(let i=0;i<19;i++){const x=-6.3+i*.70+(r%2)*.35,z=-3.4+r*.95;const sl=near&&r<1?hit(b,Math.floor(b),6):0,pre=near?ss(.72,.95,nm(b)):0;const lod=r>1||!near;roman({p:[x,hP(x,z),z],yaw:Math.PI,shield:r<2,shAt:[.32,.80+.16*pre+.0*sl,0],spear:near?r<3:1,hR:[.18,1.05+.10*pre,.28],hip:.87-.03*sl,lod},t)}
 for(const sx of[-5.6,5.6])for(const d of[-.6,.6])roman({p:[sx+d,4.62,2.3],yaw:Math.PI,spear:1,hR:[.15,1.1,.28],lod:!near},t)}
function campLights(t,k){for(const sx of[-5.6,5.6]){E.flames.add([sx+(sx>0?1.3:-1.3),5.9,1.4],.42,[sx,.2,k>0?1:0,0]);E.glows.add([sx+(sx>0?1.3:-1.3),6.2,1.4],2.4,[.3,0,.6,3])}light([-4.2,4.6,-1.4],FIRE.map(x=>x*1.5*fl(t,1)),.06);light([4.2,4.6,-1.4],FIRE.map(x=>x*1.5*fl(t,7)),.06);for(let i=0;i<130;i++){const s=i%2?1:-1,z=-14+hash(i)*26,x=gapx(z)+s*(8+hash(i+3)*20);if(s<0&&x<-13)continue;E.glows.add([x,hP(x,z)+1.6,z],.7,[hash(i),0,.9*k,2.2])}}
function row(t,b,mode){const N=34;const ig=k=>mode=='lit'?ss(0,.35,b-(21+(k?Math.pow(k,.62)*.36:0))):0;for(let k=0;k<N;k++){const z=.2+k*1.95,x=1.55,y=hV(x,z);const bn=mode=='tie'?ss(0,.22,b-(16+(k==0?.0:(k%4)+Math.floor(k/4)*.12))):1;const L=ig(k);cow({p:[x,y,z],yaw:-Math.PI/2,seed:k+(k?40:3.3),col:k?null:[.42,.20,.08],headP:.12-.2*hit(b,21,3)*(mode=='lit'),mode:'stand',bundle:bn,lit:L,chew:S((b+k%2)*Math.PI),lod:k>8,lean:.12},t);
   if(k>0){const pl=mode=='tie'?nm(b+k*.5):0;const hh=[.42,1.72+.06*S(pl*PI2),.12];stick({p:[x-1.55,y,z+.35],yaw:Math.PI/2,col:[.66,.68,.74],tunic:[[.24,.055,.05],[.14,.12,.10],[.24,.16,.08]][k%3],lean:.1+.04*S(pl*PI2),hL:mode=='tie'?[hh[0],hh[1],-.15]:[.1,.9,-.25],hR:mode=='tie'?hh:[.45,1.65,.1],lod:k>7});if(mode=='lit'&&k<26){const q=[x-1.02,y+1.95,z+.3];E.flames.add(q,.17,[k,.1,1,0]);E.caps.add([x-1.12,y+1.45,z+.3],q,.02,.025,WOOD)}}}
 const p=[-.02,0,-.12];if(mode=='tie'){const pl=nm(b);const pull=ss(.0,.25,pl)*(1-ss(.5,1,pl));const w=hero({p,yaw:Math.PI/2,lean:.12-.16*pull,hL:[.55-.28*pull,1.72-.12*pull,-.18],hR:[.55-.30*pull,1.72-.1*pull,.16],fL:[.2,0,-.12],fR:[-.18,0,.12],hip:.85},t,[-.5,0,-.2]);for(const h of w.h)E.caps.add(h,[.78,2.02,0],.014,.014,[.55,.42,.2])
  }else{const up=ss(20.2,20.8,b)*(1-ss(20.85,21,b)),to=ss(20.8,21,b)*(1-ss(21.4,22,b)),aft=ss(21.6,22.2,b);let h=mix3([.35,1.15,.2],[.1,2.0,.25],up);h=mix3(h,[.50,1.62,.05],to);h=mix3(h,[.05,2.05,.3],aft);const w=hero({p,yaw:Math.PI/2,hR:h,hL:[.05,.92,-.25],fL:[.12,0,-.14],fR:[-.14,0,.14],hip:.86,lean:.04+.1*to-.08*aft},t,[-.6,0,-.2]);const d=nrm([mix(.15,.85,to),1,0]);const e=add(w.h[1],d,.5);torch(add(w.h[1],d,-.15),e,t,1,.28);light(add(e,[-.1,.3,-.4]),FIRE.map(x=>x*.75*fl(t)),.16);}
 if(mode=='lit'){light([1.0,2.9,-1.0],FIRE.map(x=>x*1.1*ig(0)*fl(t,1)),.13);light([.4,3.2,5],FIRE.map(x=>x*1.4*ig(3)*fl(t,2)),.10);light([.4,3.2,12],FIRE.map(x=>x*1.6*ig(7)*fl(t,3)),.08);light([.4,3.4,24],FIRE.map(x=>x*2*ig(13)*fl(t,4)),.05)
  // whole herd behind catches fire on 22.5..24
  for(const[x,z,y,i]of herd){if(x>-3.5&&x<4.5)continue;const L=ss(0,.3,b-(22+Math.hypot(x,z)*.018));const p=[x,hV(x,z),z];if(z<30)cow({p,yaw:y,seed:i,mode:'stand',lod:1,bundle:1,lit:L,headP:.1,lean:.1},t);else if(L>0){E.glows.add(add(p,[0,2,0]),1.1,[hash(i),0,L,2.2]);E.flames.add(add(p,[0,1.8,0]),.5,[i,.1,L,0])}}}
 else{light([-1.2,2.4,-1.6],[3.4,1.9,1.0],.14);light([-.9,2.6,5],[3.2,1.4,.7],.14)}}
function run(t,b,m){show('V');const sp=7.4,v=(b-24)*BT*sp;mood('night','night',0,{hk:.35,fire:[.42,.11,.02],fh:3.2});const X=0;
 // the world scrolls: herd stays near the origin of a moving frame running along -x..; wrap terrain by moving frame
 const ox=-26+v; const Y=(x,z)=>hV(x,z);const cz=2;
 if(!m){sh([ox,0,cz+2],12);const q=(b-24)/4;camera([ox+mix(3.2,.4,q),1.1+.05*S(b*PI2),cz-10.0+q*.8],[ox+mix(.35,.55,q),2.15,cz],42,.02)}else{sh([ox-1,0,cz],12);const q=(b-28)/4;camera([ox+mix(6.8,9.0,q),mix(.8,2.7,q),cz+mix(-2.6,-1.5,q)],[ox-3,mix(2.45,2.4,q),cz+.1],46,.03*S(b*Math.PI))}
 const riding=m;for(let i=0;i<120;i++){let dx,dz;if(i==0){dx=.6;dz=0}else{dx=1.2-Math.pow(hash(i*1.3),.8)*30-(m?1.4:0)+(m?0:3*(hash(i)>.8));dz=(i%2?1:-1)*(1.15+Math.floor(i/2)%8*1.35)+hash(i+3)*.6;if(!m)dz=1.3+Math.abs(dz)*1.0}
  const x=ox+dx+.4*S(b*.8+i),z=cz+dz;const near=m?dx>-7:dz<6&&Math.abs(dx)<6;cow({p:[x,Y(x,z),z],yaw:Math.PI/2+.06*S(b+i),seed:i?i+60:3.3,col:i?null:[.42,.20,.08],mode:'run',ph:b+(i?hash(i)*.35:0),bundle:m&&!i?0:1,lit:m&&!i?0:1,headP:.15,lod:!near,lean:m?(-.15+.3*(hash(i)-.5)):-1.0},t)}
 const bob=.10*S(b*PI2);const hx=ox+.45;if(riding){const w=hero({p:[hx-.1,Y(ox,cz)+.62+bob,cz],yaw:Math.PI/2,hip:.86,lean:.2+.06*S(b*PI2),fL:[.15,.25,-.46],fR:[.15,.25,.46],hL:[.6,1.15,-.12],hR:[.15,2.05+.05*S(b*PI2),.35],capeL:1.15},t,[-1.6,.35,.1]);torch(add(w.h[1],[0,-.2,0]),add(w.h[1],[.08,.55,0]),t,1,.34,-.4)}
 else{const x=ox-.9;const w=hero({p:[x,Y(x,cz-1.3),cz-1.3],yaw:Math.PI/2,...runPose(b),hR:[.35,1.95,.25],capeL:1.15},t,[-1.6,.3,.0]);torch(add(w.h[1],[-.05,-.2,0]),add(w.h[1],[.1,.55,0]),t,1,.32,-.9)}
 const LX=m?[1,-1.5,-5,-10]:[1.5,-1.5,4,-5];LX.forEach((d,i)=>light([ox+d,2.9,cz+(m?[-1.4,1.8,-1,1][i]:[-.6,1.2,2.2,2][i])],FIRE.map(x=>x*1.15*fl(t,i)),.12));light([ox+(m?4:1),1.6,cz-(m?2:5)],[2.8,1.1,.35],.13);
 dust(30,[ox-3,.2,cz+1],[20,.9,12],1.7,.34,t,-6,3,1);sparks(170,[ox-2,1.4,cz+1],[22,1.8,12],t,1.4,[-3,0,0]);hillLights(.8,t)}
let climbP=null;function climb(t,b,k){if(!climbP){climbP=[];for(let i=0;i<1500;i++)climbP.push([hash(i*1.13),(hash(i*2.7)-.5),hash(i*3.1)])}for(let i=0;i<climbP.length;i++){const[a,l,s]=climbP[i];const u=((a+(b-32)*.012*(.7+.6*s))%1);const lane=Math.floor(s*3.999)-1.5;const x=-10-u*50-l*2,z=-21+lane*6.5*(.5+u*.6)+u*13+S(u*8+lane*1.7)*3.4+l*6.5*(.6+.4*S(u*23+lane));const y=hP(x,z);const jig=.12*Math.abs(S((b+s)*Math.PI*2));E.glows.add([x,y+1.6+jig,z],.55,[s,0,.62*k,2.0]);if(i%5==0)E.flames.add([x,y+1.4+jig,z],.36,[s*9,.4,k,0])}
 for(let i=0;i<6;i++){const u=.1+i*.15;const x=-11-u*47,z=-24+u*15;if(i<2)light([x,hP(x,z)+3,z],FIRE.map(x=>x*3*fl(t,i)),.03)}}
function creep(t,b,scare){const jump=scare?ss(48.1,48.7,b):0;const st=(b-42)*BT;const adv=Math.min(st,4.2)*.62;const mv=scare?0:1-ss(46.5,47,b);const w=walkPose((b-42)/3,.62);
 const zc=-2.2+adv-(scare?1.0*jump:0);const P=(x,z)=>[x,hB(x,z),z];const still={fL:[.1,0,-.16],fR:[-.12,0,.16],hip:.80};const pose=mv>0?{...w,hip:.80,lean:.24}:still;
 const c=roman({p:P(0,zc),yaw:0,cmd:1,s:1.1,...pose,lean:mix(.22,-.32,jump),look:mix(0,.4,jump),hip:mix(.8,.72,jump),hR:mix3([.42,1.72,.22],[.1,1.95,.5],jump),hL:mix3([.3,1.0,-.2],[.35,1.75,-.45],jump),wind:[.12,0,-.1-.3*jump]},t);torch(add(c.h[1],[0,-.25,0]),add(c.h[1],[.05,.5,.05]),t,3,.28);light(add(c.h[1],[0,.9,-.3]),FIRE.map(x=>x*.95*fl(t)),.12);
 for(let i=0;i<8;i++){const x=(i%2?-1:1)*(1.25+Math.floor(i/2)*.95),z=zc-.5-Math.floor(i/2)*.35;const j=scare?ss(48.1+i*.05,48.7+i*.05,b):0;const s=.045*S(t*28+i)*j;roman({p:P(x+s,z-j*.5),yaw:0,...(mv>0?{...walkPose((b-42)/3+i*.13,.62),hip:.78,lean:.26}:still),lean:mix(.25,-.28,j),shield:1,shAt:[.36,mix(.92,1.25,j),-.05],spear:!j,hR:mix3([.15,1.1,.3],[.2,1.7,.4],j),look:.4*j},t);if(j>.0){const f=Math.min(1,(b-48.1)/1.2);const q=P(x+.4,z);spear(add(q,[.1,.05+1.2*(1-f),0]),add(q,[-1.3*f,.05+2.4*(1-f)+.1,1.2*f]))}}}
let bp=null;const zAt=(x,h)=>{let a=26,c=124;for(let i=0;i<18;i++){const m=(a+c)/2;hB(x,m)<h?a=m:c=m}return(a+c)/2};
function bull(t,b,k){if(k<=0)return;if(!bp){ // sample the drawing: g channel = brightness class
  const c=document.createElement('canvas');c.width=400;c.height=400;const x=c.getContext('2d');drawBull(x);const d=x.getImageData(0,0,400,400).data;bp=[];let i=0;while(bp.length<9500&&i<900000){i++;const u=hash(i*1.137),w=hash(i*2.713+.3);const q=((Math.floor(w*400))*400+Math.floor(u*400))*4;const L=d[q]/255;if(L>.05&&hash(i*3.77)<L)bp.push([u*2-1,1-2*w,L,hash(i*5.1)])}
  for(const p of bp){const X=p[0]*34*.95,Yh=33+p[1]*29;p.push(X,Yh)}}
 const open=b>=48?ss(48,48.5,b):1,toss=b>=48?S((b-48)*Math.PI*.5)*.10:0,bt=pulse(b)*.02;for(const p of bp){const[u,w,L,s]=p;let X=p[4]*(1+bt),Yh=p[5];const r=toss*(.5+.5*w);const cx=X*C(r)-(Yh-14)*S(r),cy=14+X*S(r)*.6+(Yh-14)*C(r);X=cx+.35*S(t*2+s*40);Yh=Math.max(3,Math.min(68,cy));let z=p.z;const key=Math.round(X*2)*1000+Math.round(Yh*2);let zz=zc.get(key);if(zz===undefined){zz=zAt(X,Yh);zc.set(key,zz)}const on=b>=48?ss(0,.12,b-48-.35*Math.abs(u)*(1-open*.0)+.05*s):(s<.35?1:0);const y=hB(X,zz)+1.2;E.glows.add([X,y,zz],L>.9?.95:.72,[s,0,k*on*(L>.9?1.9:.75+.3*s),L>.9?2.4:1.7])}}
const zc=new Map();
export function drawBull(x){const g=v=>`rgb(${v},${v},${v})`;x.fillStyle='#000';x.fillRect(0,0,400,400);x.lineJoin=x.lineCap='round';
 // horns
 for(const s of[-1,1]){x.save();x.translate(200,0);x.scale(s,1);x.fillStyle=g(120);x.strokeStyle=g(225);x.lineWidth=7;x.beginPath();x.moveTo(52,140);x.bezierCurveTo(110,150,175,120,178,20);x.bezierCurveTo(150,85,105,100,48,100);x.closePath();x.fill();x.stroke();
  // ear
  x.fillStyle=g(60);x.lineWidth=5;x.strokeStyle=g(170);x.beginPath();x.moveTo(66,158);x.quadraticCurveTo(120,150,140,185);x.quadraticCurveTo(100,200,66,182);x.closePath();x.fill();x.stroke();x.restore()}
 x.fillStyle=g(22);x.strokeStyle=g(210);x.lineWidth=7;x.beginPath();x.moveTo(140,105);x.quadraticCurveTo(200,85,260,105);x.bezierCurveTo(282,150,270,200,250,250);x.quadraticCurveTo(262,300,245,335);x.quadraticCurveTo(200,372,155,335);x.quadraticCurveTo(138,300,150,250);x.bezierCurveTo(130,200,118,150,140,105);x.closePath();x.fill();x.stroke();
 for(const s of[-1,1]){x.save();x.translate(200,0);x.scale(s,1);x.fillStyle=g(0);x.beginPath();x.ellipse(40,180,26,17,.35,0,7);x.fill();x.fillStyle=g(255);x.beginPath();x.moveTo(18,190);x.lineTo(62,166);x.quadraticCurveTo(58,196,34,198);x.closePath();x.fill();x.strokeStyle=g(200);x.lineWidth=6;x.beginPath();x.moveTo(12,178);x.lineTo(66,150);x.stroke();x.fillStyle=g(250);x.beginPath();x.ellipse(24,305,11,8,-.5,0,7);x.fill();x.restore()}
 x.strokeStyle=g(150);x.lineWidth=5;x.beginPath();x.moveTo(150,285);x.quadraticCurveTo(200,265,250,285);x.stroke();x.beginPath();x.moveTo(175,338);x.quadraticCurveTo(200,328,225,338);x.stroke()}
// ---------- captions: heavy caps, key word coloured
const CAP=[[.35,3.7,'HE FOOLED ROME|WITH *2,000 COWS*'],[4.1,7.8,'217 BC. HANNIBAL|WAS *TRAPPED*'],[8.2,11.8,'*ONE* WAY OUT'],[12.1,15.7,'*4,000* ROMANS|WERE IN IT'],[16.1,19.6,'SO HE TIED WOOD|TO THEIR *HORNS*'],[20.05,20.95,'AND THEN...'],[32.2,36.7,'FROM FAR AWAY|IT LOOKED LIKE|*AN ARMY*'],[37.2,41.6,'THE ROMANS *RAN*|TO STOP IT'],[42.6,46.2,'THEN THEY SAW|*WHAT IT WAS*'],[53,56.7,'*COWS.*'],[57.4,60.6,'NOBODY GUARDED|*THE PASS*'],[61.1,64.7,'HIS WHOLE ARMY|*WALKED OUT*'],[69.2,71.7,'NO WAY OUT?|*MAKE ONE*']];
let cx;function caption(b){const c=CAP.find(c=>b>=c[0]&&b<c[1]);if(!c){G.capA.value=0;return}const a=cl((b-c[0])/.14),o=cl((c[1]-b)/.2);G.capA.value=Math.min(a,o);G.capS.value=1+.10*Math.exp(-(b-c[0])*9)+.018*pulse(b,6);if(cx.cur===c)return;cx.cur=c;const w=1080,h=1920;cx.clearRect(0,0,w,h);cx.textBaseline='middle';cx.lineJoin='round';const ls=c[2].split('|');let fs=ls.length==1?104:86;const m=()=>{cx.font=`900 ${fs}px Mo`;return Math.max(...ls.map(l=>cx.measureText(l.replace(/\*/g,'')).width))};while(m()>930)fs-=2;ls.forEach((l,i)=>{const big=l.startsWith('*')&&l.endsWith('*')?1.18:1;let f=fs*big;cx.font=`900 ${f}px Mo`;let tw=cx.measureText(l.replace(/\*/g,'')).width;if(tw>940){f*=940/tw;cx.font=`900 ${f}px Mo`;tw=cx.measureText(l.replace(/\*/g,'')).width}let x=(w-tw)/2;const y=262+(i-(ls.length-1)/2)*fs*1.14;l.split('*').forEach((s,j)=>{cx.lineWidth=16;cx.strokeStyle='rgba(8,6,10,.92)';cx.strokeText(s,x,y);cx.fillStyle=j%2?'#ff9a1f':'#ffffff';cx.fillText(s,x,y);x+=cx.measureText(s).width})});G.cap.value.needsUpdate=true}
// bass hits (beats) — shared with the score
const BASS=window.BASS=(()=>{const a=[0];for(let b=12;b<42;b++)a.push(b);a.push(48);for(let b=48;b<69;b++)a.push(b);a.push(69);return a})();
const BIG=[12,21,24,28,48,52,54,57,67];
const SUB={24:5,25:5,26:5,27:5,28:4,29:4,30:4,31:4,10:2,11:4,23:2};
window.boot=async(w,h)=>{const c=document.getElementById('c');c.width=w;c.height=h;const cc=document.createElement('canvas');cc.width=1080;cc.height=1920;cx=cc.getContext('2d');await document.fonts.load('900 80px Mo');const sc=document.createElement('canvas');sc.width=sc.height=4;E.init(c,cc,sc);build();return 1};
window.shoot=(f,sub=1)=>{const t=f/FPS,b=t/BT;caption(b);const n=sub?(SUB[Math.floor(b)]||1):1;const s=shots.find(s=>b>=s[0]&&b<s[1]);
 let k=0;for(const a of BASS)if(b>=a&&b-a<1)k=Math.max(k,(BIG.includes(a)?1.6:.75)*Math.exp(-(b-a)*5.5));if(b<12||(b>=42&&b<48))k*=.5;
 let wipe=0;for(const[a,c]of[[42,[.05,.06,.08]],[57,[.05,.055,.075]],[69,[.42,.19,.17]]]){const d=1-Math.abs(b-a)/.45;if(d>wipe){wipe=d;G.wCol.value.set(...c)}}G.wipe.value=ss(0,1,wipe);G.time.value=t;G.exp.value=1.12;G.ca.value=.004*k;G.blast.value=.45*hit(b,21,7)+.5*hit(b,48,6)+.25*hit(b,24,8);G.vig.value=.5;
 E.frame(tt=>{const bb=Math.min(tt/BT,s[1]-.0005);s[2](tt,bb);const x=S(f*2.1)*.004*k,y=C(f*1.7)*.006*k;cam.fov*=1-.030*k;cam.updateProjectionMatrix();cam.rotateX(y);cam.rotateY(x);cam.updateMatrixWorld()},[...Array(n)].map((_,i)=>t+i/n/FPS*.55));
 return 1};
window.shot2=(f,sub,q)=>{window.shoot(f,sub);window.shoot.cap;return document.getElementById('c').toDataURL('image/jpeg',q||.95)};
