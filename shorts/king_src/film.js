// ================= the film : 112 beats, one shot without a cut
const NB=112;const dd=(b,a,e,i=.3,o=.3)=>ss(a,a+i,b)*(1-ss(e-o,e,b));
const sm=(f,b,w=.9)=>{let s=0;for(let i=-4;i<=4;i++)s+=f(Math.max(0,b+i*w/4));return s/9};
// facing : -1 looks back
const KF=b=>(b>27.3&&b<30.2)||(b>46.7&&b<52.1)||(b>86.1&&b<91.5)||b>94.9?-1:1;const TF=b=>(b>46.6&&b<50.35)||(b>86.0&&b<91.6)||b>94.9?-1:1;
const face=(s,y=0)=>({yaw:s*PX});
// camera : beat, x (relative to the leaders until 84), y, distance, side
const CAMK=[[0,-.9,3.5,21,.12],[3,-.8,3.6,22,.05],[6,2.5,3.5,23.5,0],[9,3.5,3.5,24.5,0],[12,3.3,3.5,24.5,0],[14,2.3,3.5,21,-.05],[16,1.0,3.4,22,0],[18,3.0,3.0,25,0],[21,1.4,2.9,25,0],[25,-3.0,2.9,25,.05],[28,-2.6,2.7,23,.08],[31,-.1,3.3,23,0],[34,1.1,3.7,24,0],[36,1.2,3.7,22,-.04],[39,-.5,3.7,24,0],[42,-1.7,3.5,22.5,0],[44.3,-.6,3.4,23,0],[46,0,3.4,22,0],[49,.4,3.4,20,.03],[52.5,.3,3.4,20,.04],[55,-1.0,3.5,23,.06],[56.4,-2.4,3.6,26,.06],[58,-3.0,3.6,30,.04],[60,-2.9,3.6,30,.03],[63.6,-2.8,3.6,29.5,.02],[66.2,-2.0,3.5,25,0],[69,-1.7,3.5,24,0],[71,0,3.5,22,0],[75,-.5,3.5,23,0],[78,-1.5,3.5,23,0],[81,-2.1,3.5,24,0],[84,-2.0,3.5,24,0]];
const CAM2=[[84,115.6,3.5,24,0],[85.6,115.8,3.4,24.5,0],[87,114.8,3.1,24,0],[88.1,115.6,.9,17,.03],[90,115.9,.7,16.5,.04],[91.6,118.3,1.9,20,0],[93.4,126.6,3.9,29,.02],[95,126.7,5.5,38,.05],[97,126.8,5.3,38,.06],[99,127.0,5.1,37,.07],[101.4,127.2,4.9,35,.06],[103.6,126.2,5.0,33,.04],[105,125.0,6.0,31,.0],[106.1,124.3,5.6,27,-.04],[108.4,125.4,3.7,29,0],[110,125.5,4.6,32,0],[112,124.2,6.2,34,0]];
const KI=(K,b)=>PATH(K.map(k=>[k[0],[k[1],k[2],k[3]],[k[4],0,0],42]))(b);
const LXs=b=>sm(LX,b,1.0);
function camNow(b){const[a,y]=KI(b<84?CAMK:CAM2,b);let x=a[0]+(b<84?LXs(b):0);if(b>82.5&&b<85.5){const u=ss(82.5,85.5,b);const A=KI(CAMK,Math.min(b,84)),B=KI(CAM2,Math.max(84,b));const ax=A[0][0]-.5+LXs(Math.min(b,84)),q=[0,1,2].map(i=>mix(i?A[0][i]:ax,B[0][i],u));return{x:q[0],y:q[1],d:q[2]*mix(1.2,1.06,u),s:mix(A[1][0],B[1][0],u)}}return{x:x-(b<84?.5:0),y:a[1],d:a[2]*(b<84?1.2:1.06),s:y[0]}}
// ---------- dragon  -> {P,hd,g,heat,s,r}
const snap=(b,hs,w=.55)=>{let g=.16+.08*S(b*2);for(const h of hs){if(b>h-w&&b<h)g=Math.max(g,S((b-h+w)/w*PI*.62)*1.0);else if(b>=h&&b<h+.16)g=.02}return g};
function DR(b,t){const w=(k,s=0)=>S(t*k+s);
 if(b<7){const hx=-4.6+PL([[0,0],[1.4,2.6],[3,7.4],[4.5,11.4],[7,10]],b);const y=3.55+.5*w(3.1);return{P:[[hx-12,1,-.6],[hx-8,1.2+.8*w(2,1),-.4],[hx-4,2.4+.6*w(2.6,2),0],[hx,y,.15]],hd:[1,-.10+.10*w(4),0],g:snap(b,[1.4,3,4.5],.7),heat:0,s:1.75,r:[1.25,.86]}}
 if(b>25.2&&b<30.5){const u=ss(25.2,26.1,b)*(1-ss(28.6,30.3,b));const y=-7+10.1*u+.25*w(5);const tp=ss(25.9,26.5,b);return{P:[[37.8,y-12,-1.3],[38.0,y-7,-1.3],[38.2,y-3,-1.2],[37.5+.3*w(2.4),y,-1.0]],hd:nrm([mix(-.1,-.9,tp),mix(1,.15,tp),.05]),g:snap(b,[26,27.3],.7),heat:0,s:1.55,r:[1.05,.78],up:[1,0,0]}}
 if(b>55.5&&b<71.6){const X=LX(b);const hx=b<57?mix(57.0,57.9,ss(55.6,57,b)):PL([[57,57.9],[57.8,61.5],[58.5,LX(58.5)-9.3],[59,LX(59)-6.4],[59.8,LX(59.8)-8.2],[60.5,LX(60.5)-9.0],[61,LX(61)-6.3],[61.8,LX(61.8)-8.2],[62.5,LX(62.5)-8.9],[63,LX(63)-6.3],[64,LX(64)-8.8],[65.5,90.2],[67,90.9],[71.6,90.3]],b);const em=ss(55.6,56.5,b);const y=mix(-5,3.3,em)+.55*w(3.4)*em+.9*Math.exp(-((b-56.4)**2)*3);const hd=mix3([.25,1,0],[1,-.08+.12*w(3.7),0],ss(56.3,57.1,b));const ht=dd(b,66.3,70.9,1.1,.4);return{P:[[hx-13,-1,-.4],[hx-8.5,1.4+1.2*w(2.1,1),-.3],[hx-4.2,mix(-3,2.4,em)+.9*w(2.9,2),-.1],[hx,y,.1]],hd:nrm(hd),g:Math.max(snap(b,[56.9,59,61,63],.8),.85*dd(b,67.0,71.0,.4,.3)),heat:ht,s:1.8,r:[1.25,.90]}}
 if(b>79.2&&b<90){const hx=PL([[79.2,94],[80,98.6],[81,106.5],[82,110.5],[82.6,109.0],[83.2,110.9],[83.8,109.3],[84.6,111.4],[85.6,109.4],[86.5,110.2],[87.2,110.4],[90,109.6]],b);const y=PL([[79,1.1],[85.7,1.2],[86.5,3.0],[87.2,2.4],[88.4,-5],[90,-9]],b)+.12*w(4);return{P:[[hx-14,.9,0],[hx-9,1.0+.15*w(2),0],[hx-4.4,1.0+.25*w(3,1),0],[hx,y,0]],hd:nrm([1,b<85.7?.04*w(5):b<87?.9*ss(85.7,86.4,b):-1.2*ss(87,87.8,b),0]),g:snap(b,[82,83.2,84.6,86.5],.7),heat:0,s:1.5,r:[1.0,.72]}}
 if(b>93.2){let hx=PL([[93.2,112],[94.3,121.9],[95.5,121.6],[96.4,120.6],[97.2,122.4],[101,122.8],[102.6,122.0],[104.6,121.4],[105.7,121.2],[106.1,121.1],[107,121.8],[108.5,123.0],[130,123.0]],b),y=PL([[93.2,3],[94.3,6.4],[95.5,8.6],[96.4,8.9],[97.2,7.2],[101,6.8],[102.6,7.6],[104.6,7.7],[105.7,7.0],[106.1,6.6],[107,4.9],[108.5,.85],[130,.85]],b);const al=b<106?1:1-ss(106.6,108.4,b);hx+=.25*w(1.7)*al;y+=.3*w(2.1)*al;const aim=nrm([129.3-hx,1.4-y,0]);let hd=mix3([1,-.25,0],aim,dd(b,96.2,101.4,.8,.8));if(b>103&&b<106)hd=mix3(hd,[1,.05,0],ss(103,104.5,b));if(b>=106)hd=mix3([1,-.55,.1],[1,-.12,.2],ss(107.2,108.4,b));const ht=dd(b,96.0,101.4,1.0,.5);return{P:[[113.5,-3,-1.8],[115.8,1.5,-1.8],[mix(115.6,118.6,1-al),mix(5.4,1.6,1-al)+.3*w(1.5)*al,-1.2],[mix(hx-2.6,hx-2.4,al),mix(y-.9,y+.5,1-al),-.6],[hx,y,-.2]],hd:nrm(hd),g:Math.max(snap(b,[95.2],1.4),b>104.4&&b<106?.9*ss(104.4,105.6,b):0,.85*dd(b,96.8,101.2,.4,.3),b>106&&b<108.4?.55:0,b>108.4?.25:0),heat:ht,s:2.15,r:[1.9,1.02],wing:1,al,dead:b>107.8}}
 return null}
function dragon(b,t){const d=DR(b,t);if(!d)return null;const B=frameOf(d.hd,d.up);const h=d.P[d.P.length-1];const Q=[...d.P.slice(0,-1),add(h,B.F,-.1*d.s)];neckTube(Q,d.r[0],d.r[1]*.62,t,{heat:d.heat,n:36,sp:.9});const H=dHead(h,B,d.s,d.g,t,{heat:d.heat,dead:d.dead});
 if(d.wing){const u=ss(93.8,95.6,b)*mix(.25,1,d.al);const fl=(.55+.45*S(t*3.1))*d.al*u;for(const e of[0,1]){const a=[115.2+e*.8,2.0*u+.2,-2.2-e*.3];wing(a,nrm(e?[.72,.20,-.66]:[-.86,.18,-.48]),[0,1,0],[0,-.1,-1],7.2*mix(.35,1,u),fl*d.al+(1-d.al)*-.6,t,e)}
  // chest
  caps.add([112.8,-3,-2.2],[115.4,.8,-1.9],2.3,2.0,DC,.02);caps.add([113.6,-2.4,-1.4],[116.0,.9,-1.2],1.9,1.5,DB.map(x=>x*.7),.03+.3*d.heat)}
 light(add(H.mouth,[0,.4,1.6]),FI(.5+2.6*d.heat),.05);return{...d,H,B}}
// ---------- bottom row : six men
const mR=i=>21.5+.82*i;
function lowX(i,b){const f=q=>folX(KT,q,i);if(b<12)return f(Math.min(b,6.6))+.0;
 if(b<16)return mix(f(6.6),f(16),ss(12+.06*i,16,b));
 const edge=33.3-.72*i,w18=Math.min(f(b),edge);if(b<mR(i)){return b<18?w18:mix(w18,33.2,ss(mR(i)-1,mR(i),b))}
 const far=47.2-.78*i;if(i<5){const u=cl((b-mR(i))/3.0);if(u<1)return mix(33.4,41.2,u);if(b<30.5)return mix(41.2,far,ss(mR(i)+3,mR(i)+4.4,b))}else if(b<30.5)return b<27.5?mix(33.4,39.55,(b-mR(5))/(27.5-mR(5))):mix(39.75,42.6,ss(29.3,30.5,b));
 const nx=i<5?far:42.6;if(b<33.8)return mix(nx,f(33.8),ss(30.5,33.8,b));
 const go=36.5+.62*i;if(b<go)return mix(f(33.8),48.4-.6*Math.max(0,i-Math.floor(Math.max(0,b-36.5)/.62)),ss(34,36,b));
 const out=56.3-.85*i;if(b<go+1.5)return mix(48.4,53.2,cl((b-go)/1.5));if(b<43.4)return mix(53.2,out-1.5,ss(go+1.5,Math.min(43.4,go+3.6),b));
 if(i==3){if(b<45.6)return mix(out-1.5,55.3,ss(43.4,45.6,b));return 55.45}
 const ahead=61.2-.8*i;if(b<52)return mix(out-1.5,i<3?ahead:ahead-1.2,ss(43.4,47.4,b));
 const g2=f(57.5);if(b<57.5)return mix(i<3?ahead:ahead-1.2,g2,ss(52.5,57.5,b));
 const j=[0,1,2,-1,3,4][i];if(i<2){if(b<62)return f(b);const s=f(62);if(b<65.6)return mix(s,102.4-i*.9,(b-62)/3.6);if(b<72.2)return 102.4-i*.9+1.2*ss(66.2,68,b)}else{const pass=66.2+.95*(i==2?0:i-3);if(b<63)return f(b);const wt=97.5-.62*(i-2);if(b<65.8)return mix(f(63),wt,(b-63)/2.8);if(b<pass)return mix(wt,97.4,ss(pass-.8,pass,b));if(b<72.2)return mix(97.4,101.9-.75*(i-2),Math.min(1,1-(1-cl((b-pass)/1.5))**1.4))}
 const pu=KT(b).x-.66-.64*(i+1)+.35*0;const h72=i<2?103.6-i*.9:101.9-.75*(i-2);if(b<76)return mix(h72,116.24-.64*(i+1)+.0,Math.pow(ss(72.2+.1*i,76,b),.8));if(b<84.2)return pu;
 const te=130.5-.95*i;if(b<88)return mix(119-.66-.64*(i+1),127.0-1.0*i,ss(84.2+.12*i,87.2+.1*i,b));if(b<91.6)return mix(127-1.0*i,118.9+.62*i,ss(88,89.2+.1*i,b));return mix(118.9+.62*i,131.6+.75*i-.0,ss(91.7+.03*(5-i),94.6+.05*i,b))}
const WALL=[[129.9,-1.15,0],[129.9,-.1,0],[129.9,.95,0],[130.7,-1.1,1],[130.7,0,1],[130.7,1.0,1]]; // men ; king and tyrant behind
const RMP=[[130.0,'kneel',1.02],[128.9,'upB',1.62],[127.8,'up',2.28]];
function lowMen(b,t){for(let i=0;i<6;i++){if(i==3&&b>=52.0&&b<66.25)continue;const f=q=>lowX(i,q);let x=f(b),y=0,z=ZM(i)*.75,o={sb:b>16.5&&b<94.5};const v=(f(b+.06)-f(b-.06))/.12;const run=ss(.45,2.0,Math.abs(v));const dir=v<-.5?-1:1;let ps=mixPo({...Q_,hip:.85+.012*S(b*PI+i),hL:[.10,.84,-.2],hR:[.12,.84,.2],look:.05*S(b+i)},runAt(x*dir,hash(i)*.9),run);let yaw=dir*PX,B;
  const P=(k,a,q=.25,a1=999)=>{const u=ss(a,a+q,b)*(1-ss(a1-.3,a1,b));if(u>0)ps=mixPo(ps,PO[k],u)};
  P('duck',6.0+.1*i,.3,12.2);if(b>6.3&&b<12){x+=.03*S(t*23+i)*Math.max(hit(b,7,3),hit(b,9,3),hit(b,11,3))}
  const c0=mR(i);if(b>c0&&b<c0+(i<5?3.0:6.0-.0)&&(i<5||b<27.5)){const u=(x-33.4)/7.8;y=ropeY(x,b)-2.03*o_s(i);const s=S(x*3.6);const h1=ropeP(x+.20+.16*s,b),h2=ropeP(x+.20-.16*s,b);ps={...PO.hang,hL:mk(h1),hR:mk(h2),fL:[.20+.18*s,-.02,-.1],fR:[-.05-.18*s,.05,.1],lean:-.06};y=mix(0,y,ss(0,.12,u)*(1-ss(.93,1,u)));z=.35}
  if(i==5&&b>=27.5&&b<30.6){const a=(b-27.5)*BT;const hx=39.72,ky=kHand(b);if(b<28){y=mix(-.1,ky[1]-2.05,ss(27.5,28,b));x=mix(39.55,hx,ss(27.5,28,b));z=.35;ps={...PO.hang,fL:[.4*S(t*12),.2,-.1],fR:[-.4*S(t*12+1),.15,.1],hL:[.4*S(t*15),1.7,-.3],hR:mk(mix3([39.9,y+1.9,.35],ky,ss(27.7,28,b)))}}else{const sw=.35*S((b-28)*4.6)*Math.exp(-(b-28)*.8),up=ss(28.9,30.0,b);x=mix(hx+sw*.5,41.9,ss(29.5,30.4,b));y=mix(ky[1]-2.03,0,up);z=.3;ps=mixPo({...PO.hang,lean:sw},PO.kneel,ss(29.6,30.1,b));if(up<.9){ps={...PO.hang,lean:sw,fL:[.25*S(t*8)+sw,-.05,-.1],fR:[-.2*S(t*8)+sw,0,.1],hR:mk(ky),hL:[.2,1.3,-.3]}}}}
  P('duck',36.35+.62*i,.25,36.5+.62*i+1.5);if(b>36.3&&b<42.5){ps.hip=Math.max(.36,ps.hip)}
  if(i==3&&b>43.5&&b<52){const l=ss(43.6,44.6,b);ps=mixPo(ps,{...runAt(x,0,.45),lean:.50,hip:.72},l*(1-ss(45.4,45.9,b)));P('lie',45.5,.45);if(b>48.5){const u=ss(48.5,49.3,b);ps.lean=mix(ps.lean,1.12,u);ps.hip=mix(ps.hip,.16,u);ps.hR=mix3(ps.hR,[.9,.95,.1],u)}}
  if(i!=3)P('point',47+.2*i,.3,48.6);if(i!=3&&b>46.8&&b<51.9)yaw=-PX;
  if(b>58&&b<71.9&&run<.4&&i>1){P('duck',65.9,.3,66.4+.9*(i-2))}if(i>=2&&b>67.5&&b<72)P('kneel',70.2,.3,72);
  if(b>75.2&&b<84.1){P(i%2?'push':'push',75.4,.4);const k=Math.max(...[76,78,80,82].map(q=>hit(b,q-.15,1.6)*(b<q+1.9?1:0)));ps=mixPo(ps,PO.pushB,k);ps.hR=[.60,1.12,.10];ps.hL=[.60,1.2,-.12]}
  if(b>89&&b<91.8){yaw=-PX;ps=mixPo(ps,{...PO.heave,hL:[.44,.9,-.1],hR:[.40,.82,.1]},ss(89,89.5,b));x+=.10*S(b*PI*2)}
  if(b>94.8){const W=WALL[i];const u=ss(94.7+.08*i,95.8+.06*i,b);yaw=-PX;const x0=x;x=mix(x,W[0],u);z=mix(z,W[1],u);const bl=W[2]?{...PO.wall,hip:.72,hL:[.42,1.70,0],hR:[.34,1.5,.14]}:PO.wall;ps=mixPo(ps,bl,ss(95.2,96,b));const q=dd(b,96.9,101.2,.3,.3);x+=q*(.10+.03*S(t*31+i));o.sb=0;
   if(b>101.3&&i<3){const R=RMP[i],k=ss(101.3,102.0,b)*(1-ss(104.6,105.4,b));x=mix(x,R[0],k);z=mix(z,-.1,k);ps=mixPo(ps,PO[R[1]],k);}
   if(b>104.2){const c=ss(104.4,105,b);if(b<106.2)ps=mixPo(ps,{...PO.idle,look:.5,lean:-.10},c);else{x=mix(x,128.3+.52*i,ss(106.8,108.9,b));z=mix(z,[-1,.9,-.4,.7,-.9,.5][i],ss(106.8,108.9,b));const j=Math.abs(S((b+i*.13)*PI));const c2=ss(108.4,108.9,b);ps=mixPo({...PO.idle,look:.4,lean:-.1},{...PO.idle,hR:[.05,1.9,.2],hL:i%2?[.1,1.85,-.25]:[.1,1.0,-.2]},c2);y=.16*j*c2}}
  }
  const wt=white([x,y,z],ps,i+(b<0?1:0),t,{yaw,B,sb:o.sb});if(!wt)continue;
  if(b>94.8){const k=ss(94.9+.08*i,95.5+.08*i,b);if(k>0){let c=add(add(wt.h[0],[-.10,0,0]),[0,.05,0]),F=[-1,.05,0];if(WALL[i][2])F=nrm([-1,.55,0]);if(b>101.3&&i<3){const q=ss(101.3,101.9,b)*(1-ss(104.6,105.4,b));const R=RMP[i];c=mix3(c,[R[0],R[2],-.1],q);F=nrm(mix3(F,[-.25,1,0],q))}const pa=Math.exp(-(((b-97)*3)**2));shield(c,{F,R:[0,0,1],U:nrm([-F[1],F[0],0]).map(q=>-q)},.56*k,SC[i%5]);caps.add(add(c,F,.02),add(c,F,.09),.11,.05,[.45,.47,.55],.05)}}
  if(i==3&&b>43.5&&b<52)caps.add(mix3(wt.hip,wt.f[1],.55),mix3(wt.hip,wt.f[1],.80),.062,.060,[.60,.06,.05],.1)}
 // the hurt man on the king's back, then thrown to his friends
 if(b>=52&&b<66.25){const k=kingP(b);if(b<65.15){const s=S(b*PI*2)*.03,u=ss(52,52.8,b);const w=stick({p:[k.x-.40,k.y+.52*u+s,.05],yaw:PX,col:WHITE,em:.2,hip:mix(.5,.84,u),hf:0,lean:.34,fL:[.50,.34,-.22],fR:[.46,.30,.24],hL:[.56,1.22,-.14],hR:[.58,1.18,.16],look:.1});caps.add(mix3(w.hip,w.f[1],.5),mix3(w.hip,w.f[1],.8),.062,.06,[.6,.06,.05],.1)}else{const u=(b-65.15)/1.1;const p=mix3([97.4,1.6,0],[101.9,.2,0],u);p[1]+=2.2*u*(1-u)*.55;p[1]=Math.min(p[1],1.55-.9*u);const[q,pp]=tumble(p,[0,0,0],0,0,3);stick({p:add(q,[0,-.6,0]),...pp,B:spinB(basis(PX),[0,0,1],-PI/2-.9*u*6.28*.5),col:WHITE,em:.2})}}}
const o_s=i=>.96+.07*hash(i*3.3);
// rope
const ropeP=(x,b)=>{const u=cl((x-33)/8.3);return[x,ropeY(x,b),.35]};const ropeY=(x,b)=>{const u=cl((x-33)/8.3);let s=.55*u*(1-u)*4*.55;return mix(2.35,1.15,u)-s+.04*S(b*9+x*2)};
// ---------- king
const kHand=b=>[39.72,-.30+.9*ss(28.9,30,b),.3];
function kingP(b){const q=poseT(KT,b);let y=0,z=.15;if(b>19&&b<20.7){const u=(b-19)/1.7;y=1.9*4*u*(1-u)*.62}if(b>70&&b<70.9){const u=(b-70)/.9;y=.5*4*u*(1-u)}
 if(b>86.5&&b<88){const u=(b-86.5)/1.5;y=.35*4*u*(1-u)}
 if(b>101.5){const K=[[101.5,133.4,0],[102,133.2,0],[102.9,130.9,.1],[103.25,130.0,1.08],[103.6,128.9,1.70],[103.95,127.8,2.36]];if(b<103.95){const a=PL(K.map(k=>[k[0],k[1]]),b),h=PL(K.map(k=>[k[0],k[2]]),b);return{...q,...runAt(-a),x:a,y:h,z:-.1}}
  if(b<106){const u=(b-103.95)/2.05;const x=mix(127.8,122.9,u),yy=mix(2.36,7.2,u)+3.0*4*u*(1-u)*.72;return{...q,...mixPo(mixPo(PO.leap,PO.rise,ss(0,.35,u)),{...PO.slash,fL:[.4,.5,-.1],fR:[-.5,.6,.1]},ss(.86,1,u)),x,y:yy,z:.25}}
  if(b<108.5){const u=(b-106)/2.5;const x=mix(122.9,127.0,ss(0,1,u)),yy=Math.max(0,7.2*(1-u*u));return{...q,...mixPo({...PO.slash,fL:[.4,.4,-.1],fR:[-.5,.5,.1]},PO.kneel,ss(.75,1,u)),x,y:yy,z:.5}}
  const u=ss(109.1,110,b);return{...q,...mixPo({...PO.kneel,hR:[.5,.55,.2]},{...PO.idle,hR:[.1,1.95,.24],lean:-.05},u),x:127,y:0,z:.5}}
 return{...q,y,z}}
function kingAll(b,t){const k=kingP(b);let ps={...k},yaw=KF(b)*PX,o={yaw};const p=[k.x,k.y,k.z];
 if(b>101.5&&b<106)o.yaw=-PX;const bsh=(b>5.9&&b<14.9);if(bsh){const u=ss(5.9,6.3,b);ps=mixPo(ps,{...PO.brace,hL:[.56,1.18,0],hR:[.46,1.0,.10]},u*(1-ss(12,12.4,b)));if(b>12.2){ps.hL=[.72,1.22,0];ps.hR=[.62,1.05,.1]}}
 if(b>18.9&&b<20.9)ps=mixPo(ps,PO.leap,dd(b,18.9,20.6,.15,.3));
 if(b>21&&b<27.4){ps=mixPo(ps,{...PO.heave,hL:[.30,1.06,-.06],hR:[.10,.96,.08]},1);o.yaw=-PX;}// braced against the rope, leaning away
 if(b>27.3&&b<28.95){ps=mixPo(ps,PO.lie,ss(27.35,27.9,b));if(b>27.7)ps.hR=mk(kHand(b))}else if(b>=28.95&&b<30.2){ps=mixPo(PO.lie,PO.heave,ss(28.95,29.9,b));if(b<29.9)ps.hR=mk(kHand(b))}
 const hold=b>35.55&&b<41.1;if(hold){const c=bladeC(b);ps.hR=mk(add(c,[-.62,-.30,.12]));ps.hL=mk(add(c,[-.05,-.72,.20]))}
 if(b>48.7&&b<52)ps=mixPo(ps,PO.kneel,1-ss(51.2,52,b));
 if(b>52&&b<65.1){ps=mixPo({...runAt(k.x,0,b<56?.55:1),...(b<56?walkAt(k.x):{})},ps,0);ps.hL=[.16,1.42,-.24];ps.hR=[.16,1.42,.24];ps.lean+=.10}
 if(b>65.1&&b<65.7)ps=mixPo(PO.throw,PO.up,ss(65.2,65.7,b));if(b>65.6&&b<70.1){const g=gateY(b);ps=mixPo(ps,PO.upB,ss(65.6,66,b));ps.hip=Math.min(.84,Math.max(.46,(g-1.02)/1.1));ps.hL=mk([k.x+.02,g-.02,-.16]);ps.hR=mk([k.x+.02,g-.02,.40]);p[0]+=.012*S(t*33)}
 if(b>75.8&&b<84.1){const kk=Math.max(...[76,78,80,82].map(q=>hit(b,q-.15,1.6)*(b<q+1.9?1:0)));ps=mixPo(PO.push,PO.pushB,kk)}
 if(b>87.3&&b<90.3){ps=mixPo(ps,PO.lie,ss(87.4,88,b));if(b>87.8)ps.hR=mk(tHand(b))}else if(b>=90.3&&b<91.4){ps=mixPo(PO.lie,PO.heave,ss(90.3,91.2,b));if(b<91.3)ps.hR=mk(tHand(b))}
 const sword=(b>34.3&&b<43.4)||b>102.0;if(sword){if(hold)o.sw=nrm([.35,.94,0]);else if(b<=35.55)o.sw=nrm(mix3([-.6,.8,0],[.35,.94,0],ss(34.5,35.5,b)));else if(b<44)o.sw=nrm(b<42?mix3([.35,.94,0],[-.75,.65,0],ss(41.1,41.7,b)):mix3([.9,.45,0],[.72,-.70,0],ss(42,42.25,b)));else{const u=b<105.55?[.45,.9,0]:b<106.5?mix3([.3,.95,0],[-.85,-.55,0],ss(105.7,106.1,b)):[-.6,-.45,.2];o.sw=nrm(b>109.1?mix3([-.6,-.45,.2],[-.05,1,0],ss(109.1,110,b)):u);o.se=-1}}
 if(bsh){const c=[p[0]+(b<12.2?.72:.95),p[1]+1.10+.03*S(t*30)*Math.max(hit(b,7,3),hit(b,9,3),hit(b,11,3)),.05];o.shp=[c,nrm([1,.12,0]),.86]}
 if(b>95.2&&b<101.4){const u=ss(95.2,95.8,b);o.shp=[[p[0]-.66,1.95+.1,0],nrm([-1,.9,0]),.86*mix(.5,1,u)];ps.hL=[.56,1.62,0]}if(b>=101.4||hold)o.sh=0;
 o.carry=b>52&&b<65.2?1:0;if(b>87.3&&b<91)o.sh=0;const w=kingW(p,ps,b,t,o);HEAD.k=add(w.hd,[0,.38,0]);
 kingScarf(q=>{const e=kingP(tb(q)),s=KF(b);return[e.x+s*((e.hf||0)+.62*S(e.lean))*1.1,e.y+(e.hip+.60*C(e.lean))*1.1,e.z]},t,{wind:Math.abs(spd(q=>KT(q).x,b))>1.5&&b<101?[-KF(b)*.95,.14,.25]:b>102?[.85,.15,.25]:[-.72,.10,.30],floor:k.y<-.1?-99:b>27&&b<31?-3:0});
 // rope
 if(b>18.6&&b<27.55){const ring=[33,2.35,.35];const tail=b<21.2?[k.x-.05,k.y+1.1,.3]:[41.3,1.15,.35];let q=ring;const n=26;for(let j=1;j<=n;j++){const u=j/n;const x=mix(33,tail[0],u);const sl=(1-ss(19.5,21.4,b))*1.5*4*u*(1-u);const e=b<21.3?[x,mix(2.35,tail[1],u)-sl-.3*u*(1-u),.35]:ropeP(x,b);caps.add(q,e,.040,.040,j%2?[.52,.36,.18]:[.36,.24,.12],.08);q=e}const h=w.hip;for(let j=0;j<10;j++){const a=j/10*PI2,c=(j+1)/10*PI2,P=a=>add(h,[.11*C(a),.06,.11*S(a)]);caps.add(P(a),P(c),.035,.035,[.52,.36,.18],.08)}}
 if(b>=27.45&&b<29.5){const a=(b-27.45)*BT;let q=[33,2.35,.35];for(let j=1;j<=12;j++){const u=j/12,e=[33+.6*S(a*4)*u+1.5*u*Math.exp(-a*3),2.35-3.2*u*ss(0,.4,a),.35];caps.add(q,e,.04,.04,[.52,.36,.18],.08);q=e}}
 caps.add([32.95,2.35,-.1],[32.95,2.35,.40],.07,.07,[.3,.3,.38],.05);box2([32.9,1.18,.15],[.12,1.18,.12]);
 return w}
const box2=(p,h,c=[.17,.12,.09])=>E.boxes.add(p,[h[0],0,0],[0,h[1],0],h[2],c);
const AV=[50,3.42,.05],AL=1.95;const bAng=b=>b<36?1.25*C((b-32)*PI/2*1.0)*(b<34?1:1)+0:.50+.05*S(b*40)*Math.exp(-(b-36)*1.2)+.02*S(b*31);
const bAn=b=>b<34?1.15*S((b-35)*PI/2):b<36?mix(1.15*S(-PI/2)*-1,.50,0)*0+mix(1.15,.50,((b-34)/2)**2.2):b<41.1?.50+.06*S(b*44)*Math.exp(-(b-36)*1.6)+.012*S(b*37):b<42?mix(.5,.95,ss(41.1,41.8,b)):0;
const bladeC=b=>add(AV,[S(bAn(b))*AL,-C(bAn(b))*AL,0]);
const gateY=b=>b<65.1?2.72:b<66?mix(2.72,1.86,((b-65.1)/.9)**2):b<70.2?1.86-.26*ss(66,69.5,b)+.02*S(b*41)+.05*hit(b,67.5,4):Math.max(0,1.6-10*((b-70.2)*BT)**2);
// ---------- top row
const TD=[13,26.0,36,56,68.6,68.9]; // beats when they are lost
function topX(i,b){const f=q=>folX(TT,q,i,.9);const rk=[0,0,0,0,0,1][i];const f2=(q,r)=>folX(TT,q,r,.9);const lost=TD.filter((d,j)=>j<i&&b>d+.0).length;const j=Math.max(0,i-sm(q=>TD.filter((d,j)=>j<i&&q>d+.3).length,b,.8));return folX(TT,b,j,.9)}
function topMen(b,t){const Tx=TT(b).x;for(let i=0;i<6;i++){let x=topX(i,b),y=TY,z=ZM(i+1)*.7,yaw=PX,o={};const v=(topX(i,b+.06)-topX(i,b-.06))/.12;const run=ss(.45,2,Math.abs(v));let ps=mixPo({...Q_,hip:.85+.012*S(b*PI+i*2),hL:[.10,.84,-.2],hR:[.12,.84,.2]},runAt(x,hash(i+9)*.9),run);if(b>TD[i]+3)continue;
  if(b>6.2&&b<12.6)ps=mixPo(ps,{...PO.duck,hL:[.05,1.28,-.1],hR:[.12,1.30,.12]},dd(b,6.2,12.6));
  if(i==0&&b>6.4){if(b<12.75){const u=ss(6.4,6.9,b);const k=ss(12.2,12.7,b);const c=[mix(x,Tx-.05-.55*k,u),TY+mix(0,1.45-.05*k,u),.05];stick({p:c,B:spinB(basis(PX),[0,0,1],-PI/2*u),com:1,col:WHITE,em:.20,hip:.95,lean:.05,fL:[.3*S(t*13),.05,-.12],fR:[-.3*S(t*13+1),.08,.12],hL:[.35*S(t*15),1.7,-.35],hR:[-.3*S(t*14),1.7,.35]});for(const[bi,n]of[[7,3],[9,3],[11,3]])if(b>bi)for(let q=0;q<n;q++){const ax=c[0]+(q-1)*.34+.1*hash(bi+q);arrow([ax,c[1]+1.45,.05],nrm([-.55,-1,0]),capsL,1.1)}continue}
   const a=(b-12.75)*BT;const u=cl((b-12.75)/1.25);if(b<14){const p=mix3([Tx+.2,TY+1.3,.05],[22.8,TY+.35,.1],u);p[1]+=.9*4*u*(1-u)*.5;stick({p:add(p,[0,-.3,0]),B:spinB(basis(PX),[0,0,1],-PI/2-.3*S(t*20)),com:1,col:WHITE,em:.2,hip:.95,fL:[.3*S(t*20),.1,-.1],fR:[-.3*S(t*20),.1,.1],hL:[.3,1.8,-.3],hR:[-.2,1.8,.3]});continue}
   const[p,pp]=tumble([22.8,TY+.35,.1],[5.5,6.5,3.2],Tb(14),t,2,{g:12});if(p[1]<-4)continue;stick({p,...pp,col:WHITE,em:.2});continue}
  if(i==1&&b>18.3){// hurled on to the chain, his weight brings the bridge down
   if(b<19.9){const u=ss(18.5,19.2,b),k=ss(19.3,19.7,b);const c=[mix(x,Tx-.35*k,u),TY+1.5*u,.1];stick({p:c,B:spinB(basis(PX),[0,0,1],-PI/2*u),com:1,col:WHITE,em:.2,hip:.95,fL:[.3*S(t*13),.05,-.12],fR:[-.3*S(t*13+1),.08,.12],hL:[.35*S(t*15),1.7,-.35],hR:[-.3*S(t*14),1.7,.35]});continue}
   const c=chainEnd(b);if(b<20.7){const u=(b-19.9)/.8;const p=mix3([Tx+.3,TY+1.4,.1],add(c,[0,-2.0,0]),u);p[1]+=1.2*4*u*(1-u)*.5;stick({p,B:spinB(basis(PX),[0,0,1],-.9*(1-u)),com:1,col:WHITE,em:.2,hip:.95,fL:[-.3,.1,-.1],fR:[-.4,.2,.1],hL:[.45,1.85,-.15],hR:[.45,1.9,.15]});continue}
   if(b<26.1){const s=.25*S(b*2.1);stick({p:add(c,[0,-2.02,0]),yaw:PX,col:WHITE,em:.2,...PO.hang,lean:s*.4,hL:mk(add(c,[0,.02,-.04])),hR:mk(add(c,[0,-.14,.06])),fL:[.2*S(t*6)+s,-.05,-.1],fR:[-.2*S(t*6)+s,0,.1]});continue}
   const[p,pp]=tumble(add(c,[0,-2,0]),[-1.2,3.0,.9],Tb(26.1),t,5,{r:4,g:9});if(p[1]<-9)continue;stick({p,...pp,col:WHITE,em:.2});continue}
  if(i==2&&b>34.3){if(b<36){const u=ss(34.9,35.9,b);x=mix(x,50.0,u);ps=mixPo(ps,{...PO.idle,lean:.5,hip:.74,fL:[.5*S(t*9),0,-.1],fR:[-.5*S(t*9),0,.1],hL:[.6,1.5,-.3],hR:[.6,1.5,.3]},dd(b,34.8,36.3))}else{const[p,pp]=tumble([50.1,TY+.2,.3],[5.2,8.0,7.5],Tb(36),t,7,{r:8,g:8});if(p[1]<-6||p[2]>15)continue;stick({p,...pp,col:WHITE,em:.2});continue}}
  if(i==3&&b>43.6){const fx=57.6;if(b<56){x=b<45.6?mix(topX(3,43.6),fx,ss(43.6,45.6,b)):fx;ps=mixPo(ps,{...runAt(x,0,.45),lean:.5,hip:.72},ss(43.6,44.6,b));ps=mixPo(ps,PO.lie,ss(45.5,46,b));const r=dd(b,47.1,49.5,.6,.2);ps=mixPo(ps,PO.reach,r);if(b>49.5){const u=ss(49.5,49.9,b);x=fx-.7*u}if(b>53)ps=mixPo(ps,{...PO.reach,look:-.3},ss(53,54,b))}else{const[p,pp]=tumble([56.9,TY+.3,.2],[3.2,11.5,3.4],Tb(56.05),t,4,{g:11,r:6});if(p[1]<-6)continue;stick({p,...pp,col:WHITE,em:.2});continue}}
  if(i>=4&&b>43&&b<53){const u=ss(43.5,46.5,b);x=mix(x,61.6+.8*(i-4)+1,dd(b,44,52.5,2.5,2));if(b>46.6&&b<50)yaw=-PX}
  if(i>=4&&b>62.5){const wx=97.2-.75*(i-4);x=mix(x,wx,ss(62.5,65.9,b));if(b>65.9){x=wx;const a=Math.abs(S((b*2+i*.5)*PI/2));ps={...PO.slam,hL:[.5,1.3+.35*a,-.14],hR:[.5,1.65-.35*a,.14]};yaw=b>67.3?(S(b*4+i)>0?PX:-PX):PX;if(b>67.3)ps=mixPo(ps,{...PO.duck,hL:[.25,1.3,-.2],hR:[.25,1.3,.2],hip:.55},ss(67.3,67.8,b))}if(b>TD[i])continue;}
  const wt=white([x,y,z],ps,i+3,t,{yaw});if(wt&&i==3&&b>43.6)caps.add(mix3(wt.hip,wt.f[1],.55),mix3(wt.hip,wt.f[1],.80),.062,.060,[.60,.06,.05],.1)}}
// bridge of the top road : hinge on the far side, chain and the man as the weight
const brA=b=>b<20.75?1.42:b<21.3?1.42*(1-((b-20.75)/.55)**2):.05*S((b-21.3)*9)*Math.exp(-(b-21.3)*3);
const chainEnd=b=>{const d=ss(20.6,21.2,b);return[36.6+.25*S(b*1.5)*d,TY+3.9-1.9*d,1.25]};
function bridge(b,t){const L=6.1,hp=[GAP[1]+.05,TY-.12,0];const a=brA(b),br=b>26;const n=10;for(let i=0;i<n;i++){const u=(i+.5)/n;let p=[hp[0]-C(a)*L*u,hp[1]+S(a)*L*u,-.15],r=-a;const q=(b-26-.05*Math.abs(i-5))*BT;if(br&&i>2&&q>0){const h=hash(i*3);p=add(p,[(h-.5)*3*q-1*q,(2.5*h+1)*q-5.5*q*q,(hash(i)-.3)*4*q]);r=-(h-.5)*9*q;if(p[1]<-9)continue}else if(br&&i<=2){const s=.5*ss(26,26.5,b);p=[hp[0]-C(s)*L*u,hp[1]-S(s)*L*u,-.15];r=s}block(p,[L/n*.47,.09,1.15],r,[.34,.20,.10].map(c=>c*(.75+.5*hash(i*7))))}
 if(!br)for(const z of[-1.1,.85])caps.add([hp[0],hp[1]+.1,z],[hp[0]-C(a)*L,hp[1]+.1+S(a)*L,z],.06,.06,[.22,.13,.07]);
 // gallows with a pulley
 box2([GAP[1]+.35,TY+2.5,1.0],[.13,2.5,.13]);box2([38.5,TY+4.9,1.0],[2.2,.11,.12]);const c=chainEnd(b);if(b<26.1){chainAlong(u=>mix3([36.8,TY+4.85,1.1],c,u),Math.max(.5,len(sub([36.8,TY+4.85,1.1],c)))*1.0,{});const tip=[hp[0]-C(a)*L,hp[1]+.1+S(a)*L,.9];chainAlong(u=>mix3([36.8,TY+4.85,1.0],tip,u),len(sub([36.8,TY+4.85,1.0],tip)),{})}else{const s=(b-26.1);chainAlong(u=>[36.8+.5*S(s*3+u*2)*u,TY+4.85-1.5*u,1.1],1.5,{})}
 if(b>21.2&&b<22.6){puff(6,[34.3,TY,.4],(b-21.3)*BT,3,1,.4,.9);chips(24,[34.3,TY,.4],(b-21.3)*BT,4,4,WOOD,.9,.03,.1)}}
const tHand=b=>[115.88,-.28+.95*ss(90.2,91.3,b),.3];
function tyrAll(b,t){const q=poseT(TT,b);let ps={...q},x=q.x,y=TY,z=.15,o={yaw:TF(b)*PX};if(b>6.3&&b<12){ps=mixPo(ps,PO.upB,dd(b,6.7,12,.3,.3)*.55);}
 if(b>75.8&&b<85.5){const k=Math.max(...[77,79,81,83].map(q=>hit(b,q-.15,1.6)*(b<q+1.9?1:0)));ps=mixPo(PO.push,PO.pushB,k);if(b>82.8)ps=mixPo(ps,{...PO.slam,hL:[.5,1.3+.35*Math.abs(S(b*PI)),-.14],hR:[.5,1.65-.35*Math.abs(S(b*PI)),.14]},ss(82.8,83.3,b))}
 const fb=87.1;if(b>fb){const h=tHand(b);if(b<88){const u=(b-fb)/(88-fb);x=mix(115,115.95,u);y=mix(TY,h[1]-2.25,u*u);z=.3;ps={...PO.hang,lean:.3,fL:[.45*S(t*13),.2,-.1],fR:[-.45*S(t*13+1),.1,.1],hL:[.5*S(t*16),1.7,-.35],hR:mk(mix3([x+.2,y+2.0,.3],h,ss(.75,1,u)))}}else if(b<91.3){const s=.30*S((b-88)*4)*Math.exp(-(b-88)*.6),u=ss(90.2,91.3,b);x=mix(115.95+s*.5,116.9,ss(90.8,91.3,b));y=mix(h[1]-2.25,0,u);z=.3;ps={...PO.hang,lean:s,fL:[.25*S(t*8)+s,-.04,-.1],fR:[-.2*S(t*8)+s,0,.1],hR:mk(h),hL:[.25,1.3,-.3]}}
  else{const X=q=>mix(117.0,133.2,ss(91.3,94.8,q)*1);x=X(b);y=0;const v=(X(b+.06)-X(b-.06))/.12;ps=mixPo(PO.idle,runAt(x,.3),ss(.5,2,v));z=.5;if(b>94.8){x=mix(133.2,131.75,ss(95.6,96.5,b));z=-.5;ps=mixPo(PO.idle,{...PO.wall,hL:[.46,1.5,0]},ss(96,96.6,b));if(b>101.3)ps=mixPo(ps,PO.idle,ss(101.3,102,b));const u=dd(b,95.0,96.0,.3,.4);ps=mixPo(ps,{...PO.idle,hL:[.10,1.78,-.16],hR:[.10,1.78,.16]},u);x=mix(x,129.9,ss(106.9,108.9,b));z=mix(z,1.15,ss(106.9,108.9,b));if(b>109)ps=mixPo(ps,{...PO.kneel,hL:[.3,.5,-.1],hR:[.3,.5,.1],look:.1},ss(109,109.9,b))}}}
 const crown=b<95.35;const w=tyrW([x,y,z],ps,b,t,{...o,crown:crown?1:0,cape:b<95.35?1:0});HEAD.t=add(w.hd,[0,(crown?.62:.38)+.85*Math.max(dd(b,6.4,13),dd(b,18.5,20)),0]);
 if(b>96&&b<101.6){const c=add(w.h[0],[-.1,.05,0]);shield(c,{F:nrm([-1,.7,0]),R:[0,0,1],U:nrm([.7,1,0])},.56,SC[1])}
 if(!crown){const a=(b-95.35)*BT;const p=[132.9-.9*a*Math.exp(-a*.5),Math.max(.12,1.9-6*a*a+(a>.56?Math.max(0,.5*S((a-.56)*9)*Math.exp(-(a-.56)*5)):0)),.95];if(a<30)crownAt(p,spinB(basis(0),[0,0,1],a<1.2?a*5:6.1),1.15);if(Math.abs(a-.56)<.3)burst(14,[p[0],.1,p[2]],a-.56,3,3)}
 return w}
const HEAD={k:null,t:null};
// ---------- archers
function archers(b,t){if(b>18||b<5.5)return;for(const top of[0,1])for(let i=0;i<4;i++){const x=22.5+.72*i,y=top?TY:0,z=ZM(i+2)*.8;const a=(b-14-.10*i)*BT;if(a<0){let dr=0;for(const v of[7,9,11])if(b<v-.55&&b>v-1.75)dr=Math.max(dr,ss(v-1.75,v-.8,b));const pan=ss(12.9,13.5,b);ARC([x,y,z],i+top*4,t,dr,{lod:0,lean:-.04-.15*top-pan*.2})}else{const q=i+top*4;const[p,pp]=tumble([x,y+.2,z],[5+4*hash(q),5+5*hash(q*3),(hash(q*7)-.3)*6],Tb(14+.1*i),t,q*2+1,{g:9,r:6*(hash(q)>.5?1:-1)});if(p[1]<-5)continue;saxon({p,...pp,i:q})}}
 for(const v of[7,9,11]){for(let i=0;i<7;i++){const s=hash(i*3+v);const t1=Tb(v)+(s-.5)*.10;shaft([22.3+.6*i,1.5,(s-.5)*1.4],[17.85+.02*i,1.15+(hash(i+v)-.5)*1.1,.05+(s-.5)*1.1],t1-.42,t1,.10,t,{near:1,stay:0});shaft([22.3+.6*i,TY+1.6,(s-.5)*1.4],[16.6+(hash(i+v)-.5)*(i>2?3.2:.9),i>2?TY+.1:TY+2.3,(s-.5)*1.0],t1-.62,t1,2.6,t,{near:1,stay:i>2?3:0})}burst(36,[17.95,1.15,.2],t-Tb(v),v,5,1,9,.5,.03);if(b>v)for(let i=0;i<4;i++)if(b<14)arrow([KT(b).x+(b<12.2?1.02:1.25),1.15+(hash(i+v)-.5)*1.1,.05+(hash(i*3+v)-.5)*1.0],nrm([-1,-.1,0]),capsL,1.0)}
 for(const y of[0,TY]){burst(90,[22.6,y+1.1,.2],t-Tb(14),y+3,8,1.3);puff(6,[22.9,y+.2,.2],t-Tb(14),y,1.3,.35,1.0)}}
// ---------- axes
function axes(b,t){if(b<29||b>47)return;const a1=b<42?bAn(b):0;if(b<42){pend(AV,a1,AL)}else{const a=(b-42)*BT;const c0=bladeC(41.95);const y=Math.max(.52,c0[1]-7*a*a);const c=[c0[0]+.5*Math.min(a,.4),y,c0[2]];blade(c,nrm([.25,-1,0]),nrm([1,.25,0]));const s=.5+.9*S(a*3)*Math.exp(-a);let q=AV;for(let i=1;i<7;i++){const e=add(AV,[S(s)*i*.14,-C(s)*i*.14,0]);caps.add(q,e,.03,.03,[.34,.36,.46],.03);q=e}if(y<.53){puff(5,[c[0],.1,.2],a-.4,4,1,.35,.9);burst(40,[c[0],.1,.2],a-.40,8,5)}}
 const T1=[AX[0],TY+4.45,.1],T2=[AX[1],TY+4.45,.1];pend(T1,1.05*S((b-36)*PI/2),3.55);pend(T2,1.05*S((b-41.35)*PI/2),3.55);
 const c=bladeC(36);burst(200,add(c,[-.5,-.1,.3]),t-Tb(36),36,8,1.6,8,.8,.035);if(b>36&&b<41.1){const k=.35+.65*hit(b,36,1);for(let i=0;i<10*k+3;i++){const u=nm(t*3.1+hash(i));E.glows.add(add(add(c,[-.5,-.1,.3]),[(hash(i*3)-.7)*1.6*u,1.2*u*(hash(i*5)-.2)-1.6*u*u,.8*u*hash(i*7)]),.035,[hash(i),0,(1-u)*2,2])}light(add(c,[-.5,0,1.2]),FI(.5+1.6*hit(b,36,2)),.2)}
 burst(60,[AV[0]+.5,2.9,.2],t-Tb(42),42,6,1.3);burst(40,[50.3,TY+1,.5],t-Tb(36),39,6,1)}
// ---------- gates
function gates(b,t){if(b>58&&b<82){const g=gateY(b);if(b<79.6){grate(98.35,g,2.75-g+1.2,t,.9*dd(b,67.8,74,1.5,3));}const gt=b<65.55?TY+2.72:Math.max(TY,TY+2.72-22*((b-65.55)*BT)**2);grate(98.35,gt,2.9-.0,t,.9*dd(b,67.8,74,1.5,3));
  for(const[y,bi]of[[TY,66.15],[0,70.9]]){puff(6,[98.3,y+.1,.4],(b-bi)*BT,bi,1.1,.4,1);burst(50,[98.3,y+.1,.4],(b-bi)*BT,bi,6)}}
 if(b>70){const P=PL([[70,0],[75.9,0],[76.35,.30],[77.9,.30],[78.35,.78],[79.9,.78],[80.35,1.25],[81.9,1.25],[82.35,1.75],[83.8,2.0],[200,2.0]],b);const a=b<84?0:Math.min(PI/2,1.9*((b-84)*BT*2.2)**2);if(b<94)stoneDoor(117.95+P,0,a,b<75.6?0:Math.min(7,1+Math.floor((b-75.6)*3.2)));if(b<93.8)stoneDoor(117.95,TY,0,b<75.9?0:1);
  const k=ss(83.9,84.9,b)*(1-ss(95,99,b));if(k>0){for(let i=0;i<7;i++)E.glows.add([120.6,.5+i*.35,0],3.2,[.2,0,.28*k,1.5]);light([120.4,1.6,.6],[1.6*k,1.25*k,.75*k],.05)}
  for(const q of[76,78,80,82])puff(4,[118+P,.1,.6],(b-q)*BT,q,.8,.3,.8);puff(10,[121.5,.1,.4],(b-84.85)*BT,5,1.8,.45,1.3);chips(40,[121.5,.1,.4],(b-84.85)*BT,6,5,[.2,.2,.34],1.1,.04,.1)}}
// ================= draw
function film(t,b){vis(['W']);if(b<93.75)sets.T.visible=true;const c=camNow(b);
 const HK=[14,16,36,56,72,88,106,108.5];let f=0;for(const h of HK)f+=.30*hit(b,h,6);
 mood('night','night',0,{moon:1,moonD:[.17+.05*S(b*.02),.36,-.92],top:[.008,.009,.034],hor:[.055,.026,.062],amT:[.085,.082,.185],amB:[.030,.024,.060],key:[.60,.62,1.05],kd:[.30,.72,.62],rim:[.10,.11,.24],fog:[.045,.026,.062],fd:.0016,cl:.95,cc:[.075,.034,.068],star:.8,fire:[.11,.030,.030],fh:5,vd:0,hk:.0,flash:f*.5});K.moonR.value=.050;
 const cz=c.d;cam.fov=30;cam.position.set(c.x+c.s*cz*.9,c.y+1.5,cz*.985);cam.up.set(0,1,0);cam.lookAt(c.x,c.y,0);cam.updateProjectionMatrix();cam.updateMatrixWorld();sh([c.x,c.y,0],Math.max(11,cz*.52));
 const R=cz*.17+1.5;const dg=dragon(b,t);
 // torches of the hall, lamps of the top road
 let n=0;for(const p of TOR)if(Math.abs(p[0]-c.x)<R+1){torch(add(p,[0,-.45,0]),p,.34,p[0],0,1);if(Math.abs(p[0]-c.x)<R&&n++<2)light(add(p,[0,.35,.9]),FI(.62*fl(t,p[0])),.12)}
 for(const p of LAMPS)if(Math.abs(p[0]-c.x)<R+2&&!(p[0]<12)&&!(p[0]>54&&p[0]<99)&&p[0]<108){caps.add(p,add(p,[0,2.3,0]),.045,.035,[.06,.05,.08]);caps.add(add(p,[0,2.34,0]),add(p,[0,2.52,0]),.13,.10,[1.9,1.1,.3],.95);E.glows.add(add(p,[0,2.43,0]),1.3,[hash(p[0]),0,.75,1.5])}
 for(const p of GLW)if(Math.abs(p[0]-c.x)<R+1)E.glows.add(p,1.5,[hash(p[0]),0,.34,1.5]);
 if(b<9)slabs(b,t,-15,12,x=>.2+(x+4)*.34+.0);if(b>33&&b<75)slabs(b,t,54,97.2,x=>x<60?55.9+Math.abs(x-57.5)*.10:x<92?56.4+(x-60)/3.8:x<93?66.4:999,{});if(b>68&&b<98)slabs(b,t,108,118,x=>x>116.2?999:86.6+Math.abs(x-112)*.16);if(b>68)pitFloor(b,t,87.35);
 if(b<4)wallBurst([-4.3,3.4,.2],-.12,t,90,[1,.2,.2],1.15,1);if(b>54&&b<62){wallBurst([57.4,.2,.3],55.75,t,70,[.1,1,.35],1.0,5);wallBurst([57.4,TY,.3],56.0,t,60,[.1,1,.35],1.0,9)}
 if(b>78&&b<86){wallBurst([98.6,1.3,.3],79.6,t,60,[1,.25,.3],.9,11)}if(b>85&&b<92)wallBurst([111.4,TY-.2,.3],86.6,t,40,[-.45,.7,.3],.8,15);if(b>93&&b<100){wallBurst([118.8,2.6,.3],93.75,t,110,[1,.5,.3],1.35,21);wallBurst([118.8,6.6,.3],93.75,t,80,[.8,.7,.3],1.3,25)}
 // fire in the gap and the pit
 if(b>13&&b<33){bed(GAP[0]+1.1,GAP[1]-1.1,-6.5+.5*ss(25,26,b),t,1.5,30,-3,.5);light([37,-1.6,1.4],FI(1.5*fl(t)),.05)}if(b>71&&b<97){const k=mix(.5,1,ss(87.3,88.3,b));bed(HOLE[0]+.7,HOLE[1]-.7,-5.4,t,1.35*k,24,-1.6,.9);light([114,-1.8,1.4],FI(1.4*k*fl(t)),.06)}if(b>25&&b<29)burst(160,[37.5,-1,0],t-Tb(25.7),26,11,1.5,7,1.5,.05);
 if(dg&&dg.heat>.45){const m=dg.H.mouth;if(b<80){const k=ss(67.1,67.7,b)*(1-ss(70.5,70.9,b)),k2=ss(68.5,69.0,b)*(1-ss(70.4,70.8,b));const g1=sub([98.1,TY+1.0,0],m),g2=sub([97.9,1.0,0],m);jet(m,g1,len(g1),t,k,.75,46);if(k2>0)jet(m,g2,len(g2),t,k2,.75,46);light([95.5,3,2],FI(1.9*k*fl(t)),.03);light([92,4,2],FI(1.2*k),.03)}else{const k=ss(96.9,97.5,b)*(1-ss(100.9,101.3,b));const g=sub([129.1,1.6,-.1],m);jet(m,g,len(g)*1.06,t,k,1.15,95);for(const e of[[.75,1,.25],[.35,1,-.3],[1,.55,.7],[1,.5,-.8]])jet([129.3,2.0,0],e,4.2,t+e[2],k,.75,26);light([128.3,2.4,2.2],FI(3.4*k*fl(t)),.04);light([124,4.5,2],FI(2.4*k),.03)}}
 if(b>67.5&&b<71)for(let i=0;i<14;i++)flame([95.2+.25*i,TY+.05+.1*hash(i),-.8+1.5*hash(i*3)],1.5*dd(b,67.5,71,.5,.5),i,.2);
 archers(b,t);if(b>12&&b<34)bridge(b,t);axes(b,t);gates(b,t);
 if(b>115)return;topMen(b,t);lowMen(b,t);tyrAll(b,t);kingAll(b,t);
 // the blow
 if(b>105&&b<109){swordTrail(bb=>{const k=kingP(Math.min(bb,106.6));const u=ss(105.6,106.15,bb);const a=mix(1.9,4.1,u);const q=[k.x-.3,k.y+1.1,.5];return[add(q,[C(a)*1.0,S(a)*1.0,0]),add(q,[C(a)*3.1,S(a)*3.1,0])]},Math.min(b,106.5),[1.4,1.1,.45]);burst(260,[121.9,7.3,.5],t-Tb(106),6,12,1.7,7,1.4,.055);burst(160,[121.9,7.3,.5],t-Tb(106)-.05,16,7,1.5,5,1.6,.05);if(b>106)light([122.2,7.6,2.4],[4*hit(b,106,1.6),3.2*hit(b,106,1.6),1.8*hit(b,106,1.6)],.03)}
 if(b>108){const a=(b-108.5)*BT;puff(22,[123.8,.2,.5],a,7,3.4,.5,2.0);chips(90,[124,.2,.5],a,9,8,[.2,.19,.33],1.5,.05,.13);for(let i=0;i<16;i++)if(a>0&&a<1.2)E.smoke.add([124+(i%2?1:-1)*(1+7*Math.sqrt(a)*hash(i)),.3+.5*a,1.2*hash(i*3)],1.0+1.6*a,[hash(i),.35*(1-a/1.2),1,0])}
 // another pair of eyes
 if(b>109.8){const u=ss(109.8,111.3,b);const h=[115.6+1.6*u,6.5+2.6*u,-5.5];const B=frameOf(nrm([.9,-.34,.45]));neckTube([[107,-4,-9],[110,2,-8],[112.6,6,-7],add(h,B.F,-.3)],2.6,1.6,t,{n:26});const g=ss(110.9,111.7,b);dHead(h,B,3.5,g,t,{heat:ss(110.7,111.8,b)});light(add(h,[3,-1,4]),FI(2.5*ss(110.7,112,b)),.02);if(b>111.2){const k=ss(111.2,111.9,b);jet(add(h,B.F,5.2),[.55,-.10,1],17,t,k,2.0,90)}}
 // air
 sparks(70,[c.x,c.y-3,1.5],[10,10,6],t,1.7,[-1.2,0,.2],0,.8);mist(8,[c.x,-3,-14],[30,2,10],t,.10,1.0);
 DUST(b,t)}
function DUST(b,t){const hit2=(f,v0)=>{for(let i=0;i<5;i++){const q=b-i*.16,x=f(q);const v=Math.abs(spd(f,q));if(v>2)E.smoke.add([x-.3,v0+.12+i*.06,.4],.22+.10*i,[hash(Math.floor(b*6)+i),.16*(1-i/5),1,0])}};hit2(q=>KT(q).x,0);if(b<86)hit2(q=>TT(q).x,TY)}
// ================= labels and captions
const CAP=[[.25,5.6,'Same dragon.|Same road.'],[75.9,83.6,'This gate|needs seven.'],[107.2,111.7,'A tyrant counts his men.|A king makes them count.']];
const prj=p=>{const v=new T3.Vector3(...p).project(cam);return[(v.x*.5+.5)*1080,(-v.y*.5+.5)*1920]};
function text2(s,x,y,sz,a=1,col='#fff'){cx.globalAlpha=a;cx.font='800 '+sz+'px Ba';cx.lineWidth=sz*.26;cx.strokeStyle='rgba(8,7,20,.95)';cx.lineJoin='round';cx.strokeText(s,x,y);cx.fillStyle=col;cx.fillText(s,x,y);cx.globalAlpha=1}
function overlay(b){cx.clearRect(0,0,1080,1920);cx.textAlign='center';cx.textBaseline='middle';cx.letterSpacing='1px';const left=6-TD.filter(d=>b>d).length;
 const dots=(x,y,n,pop)=>{for(let i=0;i<6;i++){const on=i<n,q=x+(i-2.5)*25;const r=9+(i==n?8*pop:0);cx.beginPath();cx.arc(q,y,r,0,7);cx.fillStyle='rgba(8,7,20,.92)';cx.fill();cx.beginPath();cx.arc(q,y,r-3,0,7);cx.fillStyle=on?'#fff':'#d8303a';cx.globalAlpha=on?1:.9;cx.fill();cx.globalAlpha=1}};
 const kq=prj(HEAD.k),tq=prj(HEAD.t),near=Math.abs(kq[0]-tq[0])<190&&Math.abs(kq[1]-tq[1])<70&&b>90.5&&b<96;const lab=(p,s,n,a,pop)=>{if(!p||a<=0)return;let[x,y]=prj(p);if(near&&s=='TYRANT')y=kq[1]-52;x=cl(x,130,950);y=cl(y,90,1840);cx.globalAlpha=a;text2(s,x,y-18,40,a);cx.globalAlpha=a;if(n!=null)dots(x,y-58,n,pop)};
 const pop=Math.max(0,...TD.map(d=>hit(b,d,3)));lab(HEAD.t,'TYRANT',b<87?left:null,1-ss(94.9,95.4,b),pop);lab(HEAD.k,'KING',b<87?6:null,b>103.9&&b<108.5?0:1,0);
 const c=CAP.find(c=>b>=c[0]&&b<c[1]);if(c){const a=Math.min(cl((b-c[0])/.3),cl((c[1]-b)/.3));c[2].split('|').forEach((l,i)=>text2(l,540,215+i*88,c[2].length>40?70:84,a,i&&c[2].length>40?'#ffc93a':'#fff'))}
 G.capA.value=1;G.capS.value=1;G.cap.value.needsUpdate=true}
const HITS=[[0,3],[1.4,1.6],[3,2],[4.5,1.8],[7,1.8],[9,1.8],[11,1.8],[14,3.8],[16,2],[20.7,1.8],[21.3,2.6],[26,3.6],[28,2.8],[32,1.2],[36,4.2],[38,1.2],[42,2.4],[43,1.6],[49.5,1.4],[56,4.4],[59,2.2],[61,2.2],[63,2.2],[66.1,3],[67.5,2],[70.9,3],[72,1.6],[76,2],[78,2.2],[80,3],[82,2.2],[84.9,3.4],[86.6,3.2],[88,3.4],[93.75,4.6],[97.2,2.4],[103.25,1],[103.6,1],[103.95,1.4],[106,5],[108.5,4.4],[111.6,3]];
const FREEZE=[14,26,36,56,88,106];const BOOM=[14,36,56,93.75,106];
