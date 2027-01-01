// ================= GOLIATH : 114 beats at 102 bpm
const SKY4={fd:.0042,fire:[.10,.030,.007],hk:.14};
const hT=(x,z)=>{const a=Math.abs(z),n=fbm(x*.08+3,z*.08+7,3)-.45;return n*.9*ss(8,20,Math.hypot(x*.6,z))+ss(15,40,a)*10+ss(26,60,a)*(16+26*fbm(x*.05+2,z*.05,3))+ss(60,140,Math.abs(x))*(10+26*fbm(x*.02+4,z*.02,3))};
const STC=[.20,.185,.17],DR=STC.map(c=>c*1.15);
// ruined temple in the valley : free standing columns  [x,z,drums]
const COL=[[-15,6.4,5],[-9.6,7.6,6],[-4,6.6,5],[1.6,7.8,6],[7.2,6.6,4]];const CH=1.15,CR=.95;
const SCOL=[[-20,-9,5],[-13,-10.5,3],[-6,-11,6],[2,-10.4,4],[9,-11,6],[16,-9.6,3],[14,9.4,5],[21,9,6],[-22,10,4]];
function build(){const g=new T3.Group();g.add(E.terrain(hT,-150,150,-150,150,280,280,1));const sb=new SB();scatter(sb,9000,-46,46,-42,42,hT,{rk:1.6});for(let i=0;i<60;i++){const x=mix(-50,50,hash(i*3.1)),z=(i%2?1:-1)*(14+16*hash(i*1.9));sb.rock([x,hT(x,z)-.2,z],.9+2.2*hash(i*7)**2,i,[.105,.11,.125])}g.add(sb.mesh());
 const b2=new SB();for(const[x,z,n]of SCOL){const y=hT(x,z)-.1;box(b2,x-1.3,x+1.3,y,y+.45,z-1.3,z+1.3,STC);for(let k=0;k<n;k++)b2.log([x+.05*S(k*3+x),y+.45+k*CH,z+.05*C(k*2+z)],[x+.05*S(k*3+x),y+.43+(k+1)*CH,z+.05*C(k*2+z)],CR*(1-.02*k),DR);if(n>5)box(b2,x-1.3,x+1.3,y+.45+n*CH,y+.85+n*CH,z-1.3,z+1.3,STC)}
 for(let i=0;i<14;i++){const x=-22+i*3.4+2*hash(i),z=(i%2?1:-1)*(8.6+4*hash(i*3)),y=hT(x,z)+.55,a=hash(i*5)*3;b2.log([x-C(a)*.9,y,z-S(a)*.9],[x+C(a)*.9,y,z+S(a)*.9],.85,DR)}
 const m=b2.mesh();m.material=E.brickMat;g.add(m);scene.add(g);sets.W=g;mkTrail()}
// a column made of drums which bursts on beat bi
const colTop=i=>{const[x,z,n]=COL[i];return[x,hT(x,z)+.4+n*CH,z]};
function column(i,bi,t,dir=[0,0,1]){const[x,z,n]=COL[i],y=hT(x,z)-.05,a=t-Tb(bi);E.boxes.add([x,y+.2,z],[1.3,0,0],[0,.25,0],1.3,STC);for(let k=0;k<n;k++){const c=[x,y+.45+(k+.5)*CH,z];if(a<0||k==0){E.drums.add(c,[CR,0,0],[0,0,CR],CH*.49,DR);continue}const h=hash(i*7+k*3),v=[dir[0]*(3+4*h)+2*(hash(k*5+i)-.5),1.5+4*h*(k>2),dir[2]*(3+4*h)+3*(hash(k*9+i)-.5)];const q=[c[0]+v[0]*a,Math.max(.9+hT(x,z),c[1]+v[1]*a-6*a*a),c[2]+v[2]*a];const w=a*(2+3*h)*(k%2?1:-1);E.drums.add(q,[CR*C(w),CR*S(w),0],[0,0,CR],CH*.49,DR)}
 if(a>=0){chips(90,[x,y+.5*n*CH,z],a,i*3+bi,9,STC,1.9,.11,.16);puff(12,[x,y+1.5,z],a,i,1.8,.5,1.7,1);puff(8,[x,y,z],a-.25,i+5,2.2,.45,1.6,1);burst(60,[x,y+.6*n*CH,z],a,i,9,1)}}
// ---------- giant poses : body space, wd = weapon direction [forward,up,right]
const GZ={idle:{hip:.85,lean:.05,tw:0,fL:[.14,0,-.20],fR:[-.14,0,.20],hL:[.30,1.05,-.34],hR:[.25,1.0,.38],look:0,wd:[.3,.95,.1]},
 up:{hip:.88,lean:-.24,tw:.25,fL:[.24,0,-.20],fR:[-.24,0,.20],hL:[.38,1.25,-.38],hR:[-.22,1.72,.28],look:0,wd:[-.55,.85,.05]},
 slam:{hip:.60,lean:.76,tw:-.1,fL:[.44,0,-.20],fR:[-.36,0,.20],hL:[.10,.85,-.50],hR:[.74,.52,.06],look:.2,wd:[.92,-.38,0]},
 wR:{hip:.78,lean:.18,tw:.95,fL:[.30,0,-.20],fR:[-.26,0,.24],hL:[.42,1.15,-.1],hR:[-.18,1.15,.62],look:.05,wd:[-.35,.15,.93]},
 mR:{hip:.72,lean:.34,tw:.1,fL:[.36,0,-.22],fR:[-.30,0,.22],hL:[.10,1.1,-.5],hR:[.66,.85,.10],look:.1,wd:[1,-.20,.15]},
 wL:{hip:.74,lean:.30,tw:-.95,fL:[.30,0,-.22],fR:[-.30,0,.22],hL:[-.1,1.1,-.55],hR:[.30,1.05,-.42],look:.05,wd:[.10,.05,-1]},
 roar:{hip:.86,lean:-.20,tw:0,fL:[.20,0,-.24],fR:[-.20,0,.24],hL:[-.06,1.42,-.60],hR:[-.06,1.50,.60],look:.34,wd:[-.15,.92,.35]},
 kick:{hip:.88,lean:-.30,tw:.2,fL:[-.05,0,-.14],fR:[.80,.62,.12],hL:[.2,1.25,-.5],hR:[-.25,1.15,.5],look:-.15,wd:[-.2,.8,.5]},
 kw:{hip:.82,lean:.10,tw:-.1,fL:[.10,0,-.14],fR:[-.55,.35,.16],hL:[.35,1.2,-.4],hR:[.1,1.1,.5],look:-.1,wd:[.2,.85,.4]},
 bash:{hip:.76,lean:.42,tw:-.7,fL:[.50,0,-.2],fR:[-.34,0,.2],hL:[.70,.95,.05],hR:[-.25,1.1,.5],look:.1,wd:[-.3,.8,.5]},
 throw0:{hip:.82,lean:-.22,tw:.9,fL:[.34,0,-.2],fR:[-.30,0,.2],hL:[.50,1.35,-.3],hR:[-.45,1.55,.35],look:0,wd:[.97,.18,-.1]},
 throw1:{hip:.72,lean:.62,tw:-.6,fL:[.46,0,-.2],fR:[-.36,.05,.2],hL:[-.1,1.0,-.5],hR:[.70,1.0,.05],look:.1,wd:[.95,-.3,0]},
 hit:{hip:.80,lean:-.30,tw:.1,fL:[.26,0,-.22],fR:[-.26,0,.22],hL:[.02,1.38,-.62],hR:[.02,1.34,.64],look:.42,wd:[-.5,.6,.6]},
 two0:{hip:.90,lean:-.34,tw:0,fL:[.24,0,-.22],fR:[-.24,0,.22],hL:[-.15,1.78,-.12],hR:[-.18,1.80,.14],look:.05,wd:[-.75,.66,0]},
 two1:{hip:.54,lean:.92,tw:0,fL:[.40,0,-.26],fR:[-.30,0,.26],hL:[.72,.50,-.06],hR:[.74,.52,.08],look:.25,wd:[.90,-.42,0]}};
const GPK=['hip','lean','tw','look'],GPV=['fL','fR','hL','hR','wd'];
const gMix=(a,b,k)=>{const r={};for(const q of GPK)r[q]=mix(a[q],b[q],k);for(const q of GPV)r[q]=mix3(a[q],b[q],k);return r};
const gKeys=ks=>b=>{let i=0;while(i<ks.length-2&&b>=ks[i+1][0])i++;const A=ks[i],B=ks[i+1];const g=k=>typeof k[1]=='string'?GZ[k[1]]:k[1];return gMix(g(A),g(B),EASE[B[2]||0](cl((b-A[0])/(B[0]-A[0]))))};
const slamK=(b,w='up',h='slam')=>[[b-.75,w,0],[b-.28,w,0],[b,h,1],[b+.35,h,0]];
const gWalk=(ph,base,k=1)=>{const r=walkPose(ph,k);return{...base,fL:[r.fL[0],r.fL[1]*1.3,-.20],fR:[r.fR[0],r.fR[1]*1.3,.20],hip:Math.min(base.hip,.84)+.015*S(ph*PI2*2)}};
const gRun=(ph,base,k=1)=>{const r=runPose(ph,k);return{...base,fL:[r.fL[0],r.fL[1]*1.15,-.18],fR:[r.fR[0],r.fR[1]*1.15,.18],hip:r.hip,lean:.42}};
const wdW=(B,w)=>nrm(add(add(B.F.map(x=>x*w[0]),B.U,w[1]),B.R,w[2]));
function GI(p,yaw,po,t,o={}){const B=o.B||basis(yaw);return giant(p,yaw,{...po,...(o.B?{B:o.B}:{})},t,{wp:o.nowp?null:wdW(B,po.wd),eye:o.eye??1.1,...o})}
// topple : sg -1 on his back, +1 on his face
function GF(p,yaw,b,bh,bd,t,o={}){const sg=o.sg||-1,rc=ss(bh,bh+.25,b),fa=Math.pow(cl((b-bh-.45)/(bd-bh-.45)),2.2);const s=o.s||GS;const q=p.slice();q[1]+=.12*s*fa;const B=pitchB(basis(yaw),sg*1.5*fa+.20*rc*(1-fa)*-sg*-1*0);const po=gMix(o.from||GZ.idle,GZ.hit,rc);po.lean=mix(po.lean,0,fa)+.05*S(b*8)*rc*(1-fa);if(sg>0)po.look=mix(po.look,-.1,fa);return GI(q,yaw,po,t,{...o,B,eye:b<bh?(o.eye??1.1):1.1*Math.exp(-(b-bh)*1.6)})}
const headOf=(p,yaw,s=GS,lean=.05)=>{const F=basis(yaw).F;return add(add(p,F,(.34+.6*lean)*s),[0,1.78*s-.25*lean*s,0])};
// ---------- hero on keys [beat,x,y|null,z,arc]
const HX=ks=>{ks.lin=1;return b=>{let i=0;while(i<ks.length-2&&b>ks[i+1][0])i++;const A=ks[i],B=ks[i+1],u=cl((b-A[0])/(B[0]-A[0]));const y=K=>K[2]==null?hT(K[1],K[3]):K[2];const x=mix(A[1],B[1],u),z=mix(A[3],B[3],u);let Y=(A[2]==null&&B[2]==null)?hT(x,z):mix(y(A),y(B),u);return[x,Y+(B[4]||0)*4*u*(1-u),z]}};
const JP={com:1,hip:.88,lean:.28,fL:[.44,.52,-.18],fR:[-.42,.30,.18],hL:[.35,1.58,-.45],hR:[-.28,1.72,.40]};
const LAND={hip:.48,lean:.55,fL:[.42,0,-.2],fR:[-.46,0,.2],hL:[.46,.25,-.25],hR:[-.35,1.15,.4]};
const SLIDE={hip:.30,lean:-.50,fL:[.75,.06,-.14],fR:[.25,.02,.16],hL:[-.35,.25,-.35],hR:[-.05,1.15,.45]};
const STAND={hip:.88,lean:.03,fL:[.13,0,-.13],fR:[-.13,0,.13],hL:[.02,.84,-.24],hR:[.04,.84,.25]};
function hero(P,b,t,o={}){const p=P(b),v=sub(P(b+.05),P(b-.05));const sp=Math.hypot(v[0],v[2])/(.1*BT);const g=o.gy??hT(p[0],p[2]);const air=o.air??(p[1]-g>.30);const yaw=o.yaw??(sp>.6?Math.atan2(v[0],v[2]):(o.y0??PI/2));const B=air&&o.flip?spinB(basis(yaw),basis(yaw).R,o.flip):basis(yaw);const po=o.pose||(air?JP:sp>.8?runPose(t*(1.1+sp*.13)):STAND);rg(p,yaw,po,t,{B,nk:q=>add(P(tb(q)),[(po.lean||0)*.6*S(yaw),(po.hip||.8)+.57,(po.lean||0)*.6*C(yaw)]),wind:o.wind||[-S(yaw)*.7,.26,.35],so:{L:2.3,lag:.16,amp:1.2},sw:o.sw});return{p,yaw,v,sp,air}}
// ---------- sling
const STN=(c,r=.055)=>caps.add(add(c,[-.02,0,0]),add(c,[.02,.008,0]),r,r*.9,[.46,.47,.52],.10);
const slingA=(h,b,o={})=>{const q=bb=>{const a=PI2*(o.w||1.5)*(bb-(o.b0||0));const r=o.r||.85;return o.v?add(h,[C(a)*r*(o.fx??1),S(a)*r,0]):[h[0]+C(a)*r,h[1]+.16+.12*S(a),h[2]+S(a)*r]};const p=q(b);for(const s of[-.02,.02])caps.add(add(h,[0,0,s]),add(p,[0,0,s]),.012,.010,[.34,.22,.10],.12);STN(p,.07);swordTrail(bb=>{const z=q(bb);return[mix3(h,z,.5),z]},b,[1.0,.75,.30]);return p};
const SLP={hip:.80,lean:-.03,fL:[.34,0,-.17],fR:[-.34,0,.17],hL:[.48,1.32,-.22],hR:[.02,1.84,.16],look:.12};
const SLR={hip:.70,lean:.50,fL:[.50,0,-.17],fR:[-.42,.05,.17],hL:[-.2,.9,-.4],hR:[.60,1.15,.05],look:.05};
// the stone : comet from a to c between beats b0..b1, explosion at b1
function stone(a,c,b0,b1,b,t,k=1){const d=nrm(sub(c,a));if(b>=b0&&b<b1){const u=(b-b0)/(b1-b0),p=mix3(a,c,u);p[1]+=.4*S(u*PI);STN(p,.10);E.glows.add(p,.45,[.3,0,.7,1.5]);const L=Math.min(len(sub(p,a)),7);for(let i=0;i<40;i++){const q=add(p,d,-L*i/40);E.glows.add(q,.17*(1-i/40)+.03,[hash(i),0,.5*(1-i/40),1.5])}light(p,FI(.3),.12)}
 const e=(b-b1)*BT;if(e>=0){burst(Math.round(190*k),c,e,b1,12,2.0,7,1.3,.055);chips(60,c,e,b1+2,8,[.42,.27,.09],1.6,.05,.14);if(e<.5){light(c,FI(3.0*(1-e/.5)),.035);for(let i=0;i<10;i++)E.glows.add(c,1.5+e*12,[hash(i),0,.35*(1-e/.5),1.6])}for(let i=0;i<30;i++){const an=i/30*PI2,r=e*22;if(e<.35){const u=nrm(cross(d,[0,1,0])),w=cross(d,u);E.glows.add(add(add(c,u,C(an)*r*.5),w,S(an)*r*.5),.22,[hash(i),0,.9*(1-e/.35),1.5])}}}}
// ---------- surroundings
const tents=(t)=>{for(let i=0;i<12;i++){const s=i%2?1:-1,x=-30+i*5.6,z=s*(14.5+3*hash(i));pyre(at3(x,z),t,1.35,5)}};
const gfire=(t,n=40,zz=11.5)=>{for(let i=0;i<n;i++){const s=i%2?1:-1,x=-26+54*hash(i*1.7),z=s*(zz+5*hash(i*2.3));const p=at3(x,z);if(cd(p)<3.5)continue;flame(p,.7+1.2*hash(i*5),i*1.9,.25,1,.6)}};
const env=(b,t,p,o={})=>{tents(t);gfire(t,o.gf||40);light(add(p,[2.4,2.6,2.2]),FI((o.k??.55)*fl(t)),.10);light(add(p,[-2.5,2.6,-2.3]),[.24,.32,.58],.10);light([0,5,12],FI(1.0*fl(t,3)),.025);light([-4,5,-13],FI(.9*fl(t,5)),.025);sparks(o.sp||200,[p[0],0,p[2]],[30,11,26],t,2.5,[-.8,0,.3],0,1,.027)};
const armyE=(t,o={})=>host('E',t,o.x??15,1.5,-PI/2,o.r||7,24,{up:o.up??(i=>.4+.5*hash(i)),...o});
const armyV=(t,o={})=>host('V',t,o.x??-14,-1.5,PI/2,o.r||6,24,{up:o.up??.3,...o});
const bolt=(x,z,bi,b,h=46)=>{const a=(b-bi)*BT;if(a<0||a>.34)return;const k=a<.05||(a>.10&&a<.16)?1:.35*(1-a/.34);let p=[x+6*hash(bi),h,z];for(let i=1;i<=14;i++){const q=[x+6*hash(bi)*(1-i/14)+2.6*(hash(i*3+bi)-.5)*(i<14),h*(1-i/14)+(i==14?hT(x,z):0),z+2.6*(hash(i*5+bi)-.5)*(i<14)];caps.add(p,q,.22*k,.18*k,[2.4*k,2.8*k,4*k],2.2);if(i%4==2){const e=add(q,[5*(hash(i+bi)-.5),-4,5*(hash(i*7+bi)-.5)]);caps.add(q,e,.11*k,.02,[2*k,2.3*k,3.4*k],1.8)}p=q}light([x,10,z],[3*k,3.5*k,5*k],.006)};
const cam9=(c,b,t,hs,r=.02)=>camera(camH(c),r*S(b*1.5)+.035*S(t*36)*Math.max(0,...hs.map(q=>hit(b,q,4))));
