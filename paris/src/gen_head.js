import * as T3 from 'three';
import * as E from './engine.js';
import {stick,basis,spinB,walkPose,runPose,scarf,cape as capeR,axe,kilij,janis,spear,sword,shield,saxon,mini,flame,torch,SC,WHITE,GREY,ROBE,STEEL,WOOD,GOLD,RED,gait} from './rig.js';
import {pitchB,rollB,horse,seat,mongol,miniRider,bow,arrow,HC} from './horse.js';
const {U,K,G,VU,WU,cam,cl,ss,mix,mix3,add,sub,nrm,cross,len,hash,fbm,vn,light,shadow,SB,WB,scene}=E;const S=Math.sin,C=Math.cos,PI=Math.PI,PI2=Math.PI*2,D2R=Math.PI/180;
const BT=.7109,T0=.105,FPS=30,DUR=54;const Tb=b=>T0+BT*b;const nm=b=>b-Math.floor(b);
const pulse=(b,k=5)=>Math.exp(-nm(b)*k),hit=(b,a,k=4)=>b<a?0:Math.exp(-(b-a)*k);
const WL=-3.1;const sets={};
// ================= moods
const V3=(u,a,k=1)=>u.value.set(a[0]*k,a[1]*k,a[2]*k);
const M={night:{top:[.0016,.0034,.0115],hor:[.0075,.0105,.026],amT:[.020,.031,.072],amB:[.008,.009,.018],key:[.40,.55,1.0],kd:[-.42,.62,-.60],rim:[.035,.05,.10],fog:[.0055,.0085,.021],fd:.0072,g1:[.085,.097,.122],g2:[.052,.064,.080],cl:.75,cc:[.0045,.0065,.015],star:.9,fire:[.035,.010,.002],fh:7,sun:0,sunD:[1,.05,-.3],vd:.0022,vc:[.30,.42,.85]},
 dawn:{top:[.0065,.013,.042],hor:[.060,.050,.078],amT:[.045,.058,.115],amB:[.022,.020,.028],key:[1.05,.55,.25],kd:[.72,.30,-.62],rim:[.30,.18,.12],fog:[.026,.027,.046],fd:.0072,g1:[.115,.12,.09],g2:[.08,.10,.065],cl:.85,cc:[.050,.032,.036],star:.25,fire:[0,0,0],fh:4,sun:.055,sunD:[.52,.105,-.84],vd:.0005,vc:[.8,.62,.6]}};
function mood(a,b,k=0,o={}){a=M[a];b=M[b||'night'];const g=q=>o[q]??(Array.isArray(a[q])?mix3(a[q],b[q],k):mix(a[q],b[q],k));const fl=(o.flash||0)*.45;V3(K.top,g('top').map(x=>x+fl*.10));V3(K.hor,g('hor').map((x,i)=>x+fl*[.20,.24,.36][i]));V3(U.uAmbT,g('amT').map(x=>x+fl*.35));V3(U.uAmbB,g('amB'));V3(U.uKeyCol,g('key').map(x=>x*(1+fl*3.2)));V3(U.uKeyDir,nrm(g('kd')));V3(U.uRim,g('rim').map(x=>x*(1+fl*2)));V3(U.uFog,g('fog').map(x=>x+fl*.05));U.uFogD.value=g('fd');V3(U.uG1,g('g1'));V3(U.uG2,g('g2'));K.cloud.value=g('cl');V3(K.cCol,g('cc').map(x=>x+fl*.25));K.star.value=g('star');K.sun.value=g('sun');V3(K.sunD,nrm(g('sunD')));V3(K.fire,g('fire'));K.fireH.value=g('fh');K.moon.value=o.moon??0;V3(K.moonD,o.moonD||[.1,.5,-1]);K.moonR.value=.06;U.uFogHK.value=o.hk??.35;U.uFogH.value=o.fh0??-2.6;VU.dens.value=g('vd');V3(VU.vCol,g('vc'))}
const KEYS=ks=>b=>{let i=0;while(i<ks.length-2&&b>ks[i+1][0])i++;const A=ks[i],B=ks[i+1];const k=ks.lin?cl((b-A[0])/(B[0]-A[0])):ss(A[0],B[0],b);return[mix3(A[1],B[1],k),mix3(A[2],B[2],k),mix(A[3]||42,B[3]||42,k)]};
// smooth multi-key path (Catmull-Rom) so the camera never stops between keys
const PATH=ks=>b=>{let i=0;while(i<ks.length-2&&b>ks[i+1][0])i++;const q=j=>ks[cl(j,0,ks.length-1)];const A=q(i),B=q(i+1),P=q(i-1),N=q(i+2);const h=B[0]-A[0],u=cl((b-A[0])/h);const H=(a,e,pp,nn)=>{const m0=i>0?(e-pp)/(B[0]-P[0])*h:0,m1=i<ks.length-2?(nn-a)/(N[0]-A[0])*h:0;const u2=u*u,u3=u2*u;return(2*u3-3*u2+1)*a+(u3-2*u2+u)*m0+(-2*u3+3*u2)*e+(u3-u2)*m1};const V=k=>[0,1,2].map(j=>H(A[k][j],B[k][j],P[k][j],N[k][j]));return[V(1),V(2),H(A[3]||42,B[3]||42,P[3]||42,N[3]||42)]};
function camera([p,l,f],roll=0){cam.fov=f;cam.position.set(...p);cam.up.set(S(roll),C(roll),0);cam.lookAt(...l);cam.updateProjectionMatrix()}
const sh=(c,r)=>{shadow.c=c;shadow.r=r};
const FIRE=[4.4,1.45,.27],fl=(t,s=0)=>.82+.18*S(t*17+s)*S(t*11.3+s*2);
