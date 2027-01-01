// ================= SHORT 1 : the giant
const hT=(x,z)=>{const a=Math.abs(x),n=fbm(x*.08+3,z*.08+7,3)-.45;return n*1.1*ss(7,18,Math.hypot(x,z))+ss(17,48,a)*9+ss(50,110,Math.abs(z))*(12+16*fbm(x*.04,z*.04,3))+ss(70,150,a)*(14+20*fbm(x*.02+4,z*.02,3))};
function build(){const g=new T3.Group();g.add(E.terrain(hT,-150,150,-150,150,280,280,1));const sb=new SB();scatter(sb,9000,-44,44,-40,40,hT,{rk:1.5});g.add(sb.mesh());scene.add(g);sets.W=g;mkTrail()}
const GP=(x,z=0)=>at3(x,z);const pl=(o,...h)=>look(h[0],o,h[1]);
// giant pose helpers (pose space, before scaling)
const gst=(k=0)=>({hip:.84,lean:.05,fL:[.10,0,-.16],fR:[-.10,0,.16],hL:[.30,1.02,-.26],hR:[.20,1.05,.34]});
const tents=(t,sd)=>{for(let i=0;i<9;i++){const p=at3(sd*(33+5*(i%3)),-20+i*5);if(i%2)pyre(add(p,[-sd*3,0,1]),t,1.0,4);}};
const base=(t,p)=>{tents(t,1);tents(t,-1);light(add(p,[2.4,2.6,2.2]),FI(.55*fl(t)),.10);light(add(p,[-2.6,2.6,-2.2]),FI(.45*fl(t,3)),.11);sparks(110,p,[26,9,24],t,2.0,[-.7,0,.3])};
// ---- 0-4 : the whole army flies, one stays
const H0=at3(-4.6,.55);const cA=PATH([[0,[-7.6,.85,1.9],[0,4.6,-.2],60],[2,[-7.9,.75,1.6],[0,4.7,-.2],60],[4.05,[-7.2,.7,1.5],[.2,4.9,-.2],57]]);
const swF=b=>{const q=[[-.4,1.2],[1,-1.25],[1.35,-1.5],[2.6,-1.2],[3,1.25],[3.4,1.5],[5,1.4]];let i=0;while(i<q.length-2&&b>q[i+1][0])i++;const u=seg(b,q[i][0],q[i+1][0]);return mix(q[i][1],q[i+1][1],i%3==0?u*u:u)};
function A1(t,b){vis(['W']);look(b,{moonD:[.72,.60,.34],mR:.13,kd:[-.5,.6,.35],flash:.5*hit(b,0,5)},[1,2,3]);sh([0,2,0],15);const c=camH(cA(b));camera(c,.03*S(b*2)+.03*S(t*35)*Math.max(...[0,1,2,3].map(q=>hit(b,q,4))));
 const a=swF(b);const st=b<.0?0:0,l2=ss(1.35,1.75,b)*(1-ss(1.8,2,b));const g=GP(2.6,0);const d=nrm([-.92*C(a),-.30-.10*C(a*1.3),S(a)]);
 giant(g,-PI/2,{hip:.78+.05*S(b*3),lean:.34,tw:a*.35,fL:[.34,0,-.20],fR:[mix(-.25,.30,ss(1.3,2,b)),.42*l2*2,.20],hL:[.10,1.20,-.42],hR:[.42*C(a*.8)+.12,.92,.40*S(-a)*-1+.05],look:.05},t,{wp:d,mouth:hit(b,0,1.5)+hit(b,2,1.5)});
 for(const[bi,s]of[[1,-1],[3,1]]){for(let i=0;i<13;i++){const z=s*(-3.4+i*.55)*1,x=-2.2-1.1*hash(i+bi)-.02*i,hb=bi-.18+.36*(i/13);const p=at3(x,z);if(Math.hypot(x-H0[0],z-H0[2])<1.3)continue;if(b<hb){if(b>bi-2.1)man(i%2?'E':'V',p,PI/2+.3*(hash(i)-.5),i,t,{torch:0,up:.4,near:1.3,lean:-.15})}else tossed(p,[-3-4*hash(i),6+5*hash(i*3+bi),s*(5+5*hash(i*5))],hb,t,i+bi*7)}burst(80,[-2,1,0],t-Tb(bi),bi,9,1.3);puff(8,at3(-2.2,0),t-Tb(bi),bi,1.8,.4,1.1)}
 quake(at3(1,1),0,t,1);quake(at3(1.5,1),2,t,1);
 rg(H0,PI/2,{hip:.88,lean:.03,fL:[.13,0,-.13],fR:[-.13,0,.13],hL:[.02,.84,-.24],hR:[.04,.84,.25]},t,{wind:[-.55,.22,.75],so:{L:2.0,amp:1.2}});
 for(let i=0;i<26;i++){const u=(b*.55+hash(i)*2)%2;const x=-3-u*9,z=(i%2?1:-1)*(2.2+hash(i*3)*5);man('E',at3(x,z),-PI/2,i,t,{run:1,near:2.2,torch:i%5==0})}host('E',t,12,1.5,-PI/2,6,22,{up:.6});base(t,[0,0,0])}
// ---- 4-8 : forty days
const cB=PATH([[4,[-9.5,.7,4.5],[.5,4.2,0],52],[6,[-9.0,.9,3.0],[.5,4.5,0],50],[8.05,[-8.4,1.0,1.7],[.5,4.6,0],47]]);
function A2(t,b){vis(['W']);look(b,{moonD:[.90,.48,-.10],mR:.20,kd:[.2,.6,-.5],fire:[.08,.024,.006]},[]);sh([-3,2,0],15);camera(camH(cB(b)),.01*S(b));const r=ss(4.6,5.1,b)*(1-ss(7.2,7.8,b));giant(GP(1.2),-PI/2,{hip:.86,lean:mix(.02,-.16,r)+.02*S(t*9)*r,fL:[.14,0,-.20],fR:[-.14,0,.20],hL:mix3([.25,.95,-.34],[-.02,1.42,-.56],r),hR:mix3([.25,.95,.36],[-.02,1.50,.56],r),look:mix(0,.28,r)},t,{wp:nrm([-.2,.95,.3*r]),spear:1,mouth:r*(.6+.4*S(t*13))});
 for(let i=0;i<30;i++){const r=i/10|0,c=i%10-4.5;man('E',at3(-6.3-r*1.0+.3*hash(i),c*.95+.4*(r%2)),PI/2,i,t,{near:1.2,look:-.35,lean:.10,torch:i==13||i==22||i==4,x:{sh:i%3?i:null}})}host('E',t,15,1.5,-PI/2,7,24,{up:.5});base(t,[-4,0,0])}
// ---- 8-10 : one walks out
const WX1=b=>-10.6+1.75*(b-8);const cC=PATH([[8,[4.4,1.0,1.1],[0,1.15,0],44],[10.05,[3.0,1.0,.6],[0,1.15,0],43]]);
function A3(t,b){vis(['W']);look(b,{moonD:[-.80,.42,-.30],mR:.15,kd:[.5,.6,.45],fire:[.12,.036,.008]},[]);const p=at3(WX1(b),0);sh(p,8);camera(camR(cC(b),p),0);const w=walkPose(b*.98,1);rg(p,PI/2,w,t,{wind:[-.55,.22,.55],so:{L:1.9}});
 for(let i=0;i<54;i++){const r=i/2|0,s=i%2?1:-1;const row=r%4,k=r/4|0;const x=-6.2-k*1.05+.3*hash(i),open=1.05+row*.95;man('E',at3(x,s*(open+.2*hash(i*3))),s>0?PI*.85:.15*PI,i,t,{near:2.3,look:.12,torch:i%9==2,x:{sh:i%4==1?i:null}})}base(t,p)}
// ---- 10-12 : five stones
const cD=PATH([[10,[2.1,.62,.75],[.28,.48,.04],46],[11.2,[1.9,.60,.55],[.28,.58,.04],44],[12.05,[1.75,.72,.42],[.22,.86,.03],44]]);
const STN=(c,r=.055)=>caps.add(add(c,[-.02,0,0]),add(c,[.02,.008,0]),r,r*.9,[.46,.47,.52],.10);
function A4(t,b){vis(['W']);look(b,{moonD:[.55,.5,-.7],mR:.12,kd:[.1,.9,.5],amT:[.036,.052,.105]},[11]);const p=at3(-3.5,0),y0=p[1];sh(p,4);camera([add(p,cD(b)[0]),add(p,cD(b)[1]),cD(b)[2]],0);const up=ss(10.95,11.7,b),rc=ss(10,10.8,b);
 const hand=mix3([.50,.14+.12*(1-rc),.10],[.40,.66,.06],up);const w=rg(p,PI/2,{hip:.44,lean:.55-.25*up,fL:[.30,0,-.16],fR:[-.34,0,.14],hL:[.30,.45,-.22],hR:hand,look:-.25+.2*up},t,{wind:[-.5,.12,.45],so:{L:1.5},nk:()=>add(p,[.30-.13*up,.98+.03*up,0])});
 STN(add(w.h[1],[.05,-.02+.04*up,0]),.052);for(let i=0;i<4;i++)STN([p[0]+.45+.10*C(i*1.9),y0+.05,p[2]-.06+.13*S(i*1.9)],.050+.008*(i%2));for(let i=0;i<40;i++)caps.add([p[0]+.1+hash(i)*1.2,y0+.01,p[2]-.7+hash(i*3)*1.3],[p[0]+.12+hash(i)*1.2,y0+.015,p[2]-.7+hash(i*3)*1.3],.02+.03*hash(i*5),.02+.02*hash(i*5),[.17,.18,.21]);
 // the sword he was offered lies in the grass
 caps.add([p[0]-.10,y0+.03,p[2]+.55],[p[0]+.70,y0+.03,p[2]+.35],.030,.012,[.45,.50,.62],.1);caps.add([p[0]-.06,y0+.04,p[2]+.42],[p[0]-.0,y0+.04,p[2]+.66],.020,.020,GOLD);light(add(p,[1.5,1.4,1.2]),FI(.34*fl(t)),.22);light(add(p,[-1.2,1.6,-1]),[.30,.40,.70],.25);sparks(24,p,[4,2,4],t,.8)}
// ---- 12-20 : he attacks.  hero track and giant track on the same beats
const HK=[[11.9,-3.5,0,0],[12.7,-3.5,0,0],[13,-3.9,-1.5,1.1],[13.5,-4.0,-1.7,0],[14,-3.8,-1.6,0],[15,-2.6,-.6,0],[15.75,-1.2,.2,0],[16,-.2,1.5,1.3],[16.5,.3,1.9,0],[17,1.8,1.2,0],[17.9,4.6,.2,0],[18.4,6.6,-.4,0],[19,8.0,-1.0,1.4],[19.5,8.6,-1.2,0],[20.1,8.6,-1.2,0]];
const hpA=b=>{let i=0;while(i<HK.length-2&&b>HK[i+1][0])i++;const A=HK[i],B=HK[i+1],u=seg(b,A[0],B[0]);const p=at3(mix(A[1],B[1],u),mix(A[2],B[2],u));p[1]+=mix(A[3],B[3],B[3]>A[3]?1-(1-u)**2:u*u);return p};
const hvA=b=>sub(hpA(b+.05),hpA(b-.05));
const hero1=(t,b,o={})=>{const p=hpA(b),v=hvA(b),sp=Math.hypot(v[0],v[2]);const yaw=o.yaw??(sp>.03?Math.atan2(v[0],v[2]):PI/2);const air=p[1]-hT(p[0],p[2])>.12;const B=air?spinB(basis(yaw),basis(yaw).R,-.5*S(b*6)):basis(yaw);rg(p,yaw,air?{com:1,hip:.9,lean:.35,fL:[.42,.42,-.18],fR:[-.42,.30,.18],hL:[.35,1.6,-.4],hR:[-.25,1.6,.4]}:sp>.03?runPose(t*2.1):{hip:.72,lean:.20,fL:[.34,0,-.18],fR:[-.34,0,.18],hL:[.34,1.05,-.28],hR:[.30,1.05,.28]},t,{B,nk:q=>add(hpA(tb(q)),[0,1.40,0]),wind:[-.5,.22,.3],so:{L:2.1,lag:.3}});return p};
const gA=b=>b<13.9?7.5:mix(7.5,3.4,ss(13.9,15.9,b));
const cE1=PATH([[12,[-7.0,1.0,1.0],[1.5,3.3,0],58],[13,[-7.6,1.1,1.3],[-1.0,2.2,-.5],58],[14,[-8.0,1.1,1.6],[0,3.0,-.6],58]]);
const cE2=PATH([[14,[-6.6,.7,3.4],[1.5,3.4,-.2],60],[15.5,[-5.4,.7,4.4],[1.0,3.2,0],60],[16.5,[-3.9,.8,5.6],[1.6,2.6,.4],60],[17.05,[-3.4,.9,5.8],[2.0,2.7,.4],60]]);
const cE3=PATH([[17,[9.6,.55,2.2],[3.2,2.9,.4],62],[18,[11.2,.7,1.9],[4.2,3.0,0],62],[19,[13.2,1.0,1.6],[5.6,2.9,-.4],60],[20.05,[13.8,1.0,1.2],[6,3.0,-.5],58]]);
function A5(t,b){vis(['W']);const P3=b>=17;look(b,{moonD:P3?[-.74,.50,.30]:[.78,.56,-.20],mR:.13,kd:P3?[.5,.6,.4]:[-.5,.6,.4]},[13,14,15,16,17,18,19]);const c=camH((b<14?cE1:b<17?cE2:cE3)(b));sh([b<14?-2:b<17?0:6,2,0],15);camera(c,.03*S(b*2)+.025*S(t*35)*pulse(b,4));const p=hero1(t,b);
 const gx=gA(b),turn=ss(17.2,18.3,b);const yaw=-PI/2+PI*turn*.98;const st=(b0)=>ss(b0-.5,b0-.2,b)*(1-ss(b0-.14,b0,b));const thr=b<13?ss(12.0,12.5,b)*(1-ss(12.62,12.8,b)):0,th2=ss(12.62,12.8,b)*(1-ss(13.4,13.9,b));const slam=ss(15.2,15.6,b)*(1-ss(15.82,16,b)),sl2=ss(15.82,16,b)*(1-ss(16.6,17.1,b));const s19=ss(18.4,18.75,b)*(1-ss(18.85,19,b)),s20=ss(18.85,19,b);
 const hi=Math.max(slam,s19),lo=Math.max(sl2,s20);let hR=mix3(mix3([.20,1.0,.34],[-.30,1.62,.30],Math.max(thr,hi)),[.62,1.05,.12],th2);hR=mix3(hR,[.70,.52,.10],lo);const dd=hi>lo?[mix(.1,-.35,hi),1,0]:[mix(.15,1,lo),mix(1,-.42,lo),0];const Fv=basis(yaw).F;const wd=nrm([Fv[0]*dd[0],dd[1],Fv[2]*dd[0]]);
 giant(GP(gx),yaw,{hip:.82-.16*lo,lean:.10+.55*lo-.2*Math.max(thr,hi)+.35*th2,tw:.5*Math.max(thr,hi)-.3*th2,fL:[.24+.1*lo,.5*st(14)+.5*st(18),-.20],fR:[-.20+.1*lo,.5*st(15)+.0,.20],hL:[.30,1.05,-.34],hR},t,b<12.72?{wp:nrm([-.95,.12-.3*thr,0]),spear:1}:b<13.9?{}:{wp:wd,mouth:.8*pulse(b,2)});
 // the spear
 if(b>12.72&&b<14.2){const a=[gx-3.0,5.3,1.0],e=at3(-2.7,.15),u=cl((b-12.72)/.28);const q=mix3(a,e,u),d=nrm(sub(e,a)),w=b>13?.06*S((b-13)*40)*hit(b,13,4):0;const dd=add(d,[0,w,w]);caps.add(add(q,dd,-7.0),add(q,dd,.2),.12,.12,WOOD);caps.add(add(q,dd,.0),add(q,dd,1.5),.27,.02,[.50,.56,.68],.1);if(u<1)for(let i=0;i<12;i++)E.glows.add(add(q,d,-i*.6),.4*(1-i/12),[hash(i),0,.3,1.5])}
 quake(at3(-2.7,.15),13,t,.8);quake(at3(gx-1,-1),14,t,.9);quake(at3(gA(15)-1,1),15,t,.9);quake(at3(-.8,.2),16,t,1.1);quake(at3(4.2,.8),18,t,.9);quake(at3(7.8,0),19,t,1.1);
 host('E',t,15,1.5,-PI/2,6,22,{up:i=>.5+.4*hash(i)});host('E',t,-13,-1.5,PI/2,6,22,{up:.3});base(t,p)}
// ---- 20-24 : the sling
const SP=at3(-3.2,0);const slA=b=>PI2*(b-20)*(1+.28*(b-20))*1.0;const slP=(w,b,t)=>{const a=slA(b),h=w.h[1];return add(h,[.15*S(a*.5),.62*S(a)*.35+.18,0],1).map((x,i)=>x+[.62*C(a),0,.62*S(a)][i])};
const cF=b=>{const a=mix(.75,-.62,ss(20,24,b)),r=mix(3.3,2.35,ss(20,24,b));return[[C(a)*r,1.0-.2*ss(20,24,b),S(a)*r+.1],[-.1,1.34,0],mix(50,44,ss(20,24,b))]};
const slPose={hip:.80,lean:-.02,fL:[.34,0,-.16],fR:[-.34,0,.16],hL:[.48,1.30,-.20],hR:[.02,1.80,.16],look:.10};
const sling=(h,q)=>{for(const s of[-.02,.02])caps.add(add(h,[0,0,s]),add(q,[0,0,s]),.010,.010,[.30,.19,.09],.1);STN(q,.062)};
function A6(t,b){vis(['W']);look(b,{moonD:[-.62,.50,.55],mR:.14,kd:[.55,.6,-.25],fire:[.12,.035,.008]},[21,22,23]);sh(SP,6);const c=cF(b);camera(camH([add(SP,c[0]),add(SP,c[1]),c[2]]),.02*S(t*33)*pulse(b,3));
 const w=rg(SP,PI/2,slPose,t,{wind:[-.75,.20,.35],so:{L:2.1,amp:1.3}});const q=slP(w,b,t);sling(w.h[1],q);swordTrail(bb=>{const z=slP(w,bb,t);return[mix3(w.h[1],z,.55),z]},b,[.9,.7,.3]);host('E',t,-10,-1.4,PI/2,6,18,{up:.2});for(const bi of[21,22,23])for(let i=0;i<10;i++)chips(3,add(SP,[(hash(i+bi)-.5)*5,.02,(hash(i*3+bi)-.5)*5]),t-Tb(bi),i+bi,2.4,[.17,.15,.13],.8,.02,.05);base(t,SP)}
// giant running, seen in a reverse flash
const cF2=PATH([[21.99,[-5.9,.75,.55],[3,3.3,-.35],58],[23,[-6.0,.75,.5],[2,3.6,-.35],60]]);
const gR=b=>15-4.1*(b-21);
function A6b(t,b){vis(['W']);look(b,{moonD:[.86,.52,.16],mR:.13,kd:[-.4,.6,.5]},[22,22.5]);const gx=gR(b)+1.2;sh([4,2,0],14);camera(camH(cF2(b)),.05*S(t*35)*pulse(b*2,3));const r=runPose(b*1.0+.25);giant(GP(gx),-PI/2,{...r,hip:.80,lean:.38,hL:[.35,1.1,-.3],hR:[-.1,1.55,.34]},t,{wp:nrm([.25,.95,.1]),mouth:1});for(const[bi,z]of[[22,1],[22.5,-1]])quake(at3(gR(bi)-.5,z),bi,t,.9);const w=rg(SP,PI/2,slPose,t,{wind:[-.75,.20,.35],so:{L:2.0,amp:1.3}});const q=slP(w,b,t);sling(w.h[1],q);host('E',t,17,1.5,-PI/2,6,22,{up:.9});base(t,SP)}
// ---- 24-26 : the stone
const G24=5.4;let HDp=[G24-1.55,7.25,0];let gW=null;const stP=b=>{const u=seg(b,24,26);const e=u<.12?u:u;const p=mix3(add(SP,[.5,1.85,.1]),HDp,Math.pow(e,1.15));p[1]+=.5*S(u*PI);return p};
const setHD=()=>{const g=GP(G24),ch=[.5*S(.26)*GS,(.80+.5*C(.26))*GS],nk=[ch[0]+.09*S(.26)*GS,ch[1]+.09*C(.26)*GS],hl=.26*.55-.02;HDp=[g[0]-nk[0]-.19*S(hl)*GS-.17*GS,g[1]+nk[1]+.19*C(hl)*GS+.045*GS,0]};
const P7={hip:.80,lean:.26,tw:.2,fL:[.36,0,-.18],fR:[-.34,0,.18],hL:[.42,.95,-.40],hR:[-.28,1.60,.36],look:.02};
function A7(t,b){vis(['W']);setHD();look(b,{moonD:[.80,.66,-.28],mR:.12,kd:[-.55,.6,.35],flash:.45*hit(b,24,6)},[]);const p=stP(b),d=nrm(sub(stP(b+.03),stP(b-.03)));const k=ss(24,25.4,b);const c=add(add(add(p,d,-mix(1.15,1.05,k)),[0,mix(.10,.16,k),0]),[0,0,mix(.35,.22,k)]);sh([3,4,0],14);camera([c,add(p,d,2.5),mix(58,50,k)],.25*(b-24.6)*.4);const gs=ss(24,26,b);giant(GP(G24),-PI/2,{hip:.80,lean:.26,tw:.2,fL:[.36,0,-.18],fR:[-.34,0,.18],hL:[.42,.95,-.40],hR:[-.28,1.60,.36],look:.02},t,{wp:nrm([.3,.95,.2]),mouth:.9});
 const a=b*9;caps.add(add(p,[-.02*C(a),-.02*S(a),0]),add(p,[.025*C(a),.025*S(a),.01]),.070,.058,[.50,.51,.56],.16);for(let i=1;i<16;i++)E.glows.add(add(p,d,-i*.055),.085*(1-i/16),[hash(i),0,.35*(1-i/16),1.5]);for(let i=0;i<26;i++){const u=nm(hash(i)+t*2.4),q=add(add(p,d,1.6-u*3.2),[0,(hash(i*3)-.5)*1.6,(hash(i*5)-.5)*1.6]);if(Math.hypot(q[1]-p[1],q[2]-p[2])>.35)capsL.add(q,add(q,d,.35),.003,.003,[.30,.36,.50],.7)}host('E',t,15,1.5,-PI/2,6,22,{up:.9});light(add(p,[-1,.6,.6]),FI(.16),.5);base(t,[2,0,0])}
// ---- 26-30 : down
const cH1=PATH([[25.99,[-.6,5.6,2.6],[4.2,7.0,0],54],[27,[-1.6,4.9,3.4],[4.4,6.3,0],56]]);
const cH2=PATH([[27,[-9.6,.9,2.6],[0,4.0,-.5],58],[28.3,[-9.9,1.0,3.1],[-.2,3.3,-.6],58],[30.05,[-9.2,1.2,3.3],[-1.6,1.8,-.4],54]]);
function A8(t,b){vis(['W']);setHD();const h1=b<27;look(b,{moonD:h1?[.72,.64,-.45]:[.80,.56,-.16],mR:.14,kd:[-.55,.6,.4],flash:.7*hit(b,26,5)+.5*hit(b,29,5)},[]);sh([0,2,0],15);camera(camH((h1?cH1:cH2)(b)),.03*S(t*35)*Math.max(hit(b,26,3),1.6*hit(b,29,2)));
 const rc=ss(26,26.25,b),fa=Math.pow(seg(b,27.4,29),2.4);const B=pitchB(basis(-PI/2),.22*rc*(1-ss(27.1,27.6,b))-1.50*fa);const sw=.05*S(b*7)*rc*(1-fa);const p=GP(G24);p[1]+=.55*fa;giant(p,-PI/2,{B,hip:.84-.05*rc,lean:mix(.26,-.22,rc)*(1-fa)+sw,fL:[.24,0,-.18],fR:[-.24,0,.18],hL:mix3([.42,.95,-.4],[.05,1.35,-.62],rc),hR:mix3([-.28,1.6,.36],[.05,1.30,.66],rc),look:.35*rc*(1-fa)},t,{eye:b<26?.7:.7*Math.exp(-(b-26)*1.6),mouth:.8*(1-fa)});
 burst(170,HDp,t-Tb(26),9,9,1.7,7,1.1,.05);if(b<26.6)light(HDp,FI(2.4*(1-seg(b,26,26.6))),.05);{const a=t-Tb(26);if(a<2){const q=[HDp[0]-2.5*a,HDp[1]+3*a-6*a*a,1.2*a];STN(q,.07);}}
 {const a=(b-26)*BT;const q=[G24+1,Math.max(.3,5.5+3*a-5*a*a),2.5+2*a];const d=q[1]>.35?nrm([C(a*6),S(a*6),.2]):nrm([1,.03,.4]);caps.add(add(q,d,-.6),add(q,d,4.2),.20,.05,[.52,.60,.76],.15)}
 quake(at3(-.6,0),29,t,1.9);for(let i=0;i<5;i++)quake(at3(-2+i*1.7,(i%2?1:-1)*1.3),29+.03*i,t,1);for(let i=0;i<16;i++){const q=at3(9+3*hash(i),(i-8)*1.0);if(b<29)man('E',q,-PI/2,i,t,{up:.7,near:3});else tossed(q,[2+3*hash(i),5+3*hash(i*3),(hash(i*5)-.5)*6],29+.03*hash(i),t,i)}
 rg(at3(-5.4,0),PI/2,{hip:.84,lean:.10,fL:[.28,0,-.16],fR:[-.28,0,.16],hL:[.10,.95,-.30],hR:mix3([.55,1.25,.10],[.10,.84,.26],ss(27,28,b))},t,{wind:[-.6-.5*hit(b,29,2),.2,.6],so:{L:2.0}});host('E',t,15,1.5,-PI/2,6,22,{up:.3});base(t,[-2,0,0])}
// ---- 30-33 : the charge
const cI=PATH([[30,[8.2,1.0,2.4],[0,1.7,0],56],[31.5,[7.2,1.3,-1.2],[0,1.7,0],56],[33.05,[6.2,1.7,-3.0],[.4,1.7,0],56]]);
const dead=(t,p=GP(G24))=>{const q=p.slice();q[1]+=.55;return giant(q,-PI/2,{B:pitchB(basis(-PI/2),-1.5),hip:.84,lean:0,fL:[.2,0,-.18],fR:[-.2,0,.18],hL:[.05,1.35,-.62],hR:[.05,1.30,.66]},t,{eye:0,sh:0})};
function A9(t,b){vis(['W']);look(b,{moonD:[-.80,.44,.26],mR:.15,kd:[.5,.6,.35],fire:[.16,.045,.010]},[30,31,32]);const p=at3(-4.4,0);sh(p,13);camera(camH([add(p,cI(b)[0]),add(p,cI(b)[1]),cI(b)[2]]),.02*S(b*3));rg(p,PI/2,{hip:.88,lean:0,fL:[.12,0,-.14],fR:[-.12,0,.14],hL:[.03,.84,-.24],hR:[.04,.84,.25]},t,{wind:[.55,.26,.55],so:{L:2.0,amp:1.3}});
 for(let i=0;i<230;i++){const r=i/11|0,c=i%11-5;let z=c*1.15+(r%2)*.5+.4*(hash(i)-.5);const x=-9.5-r*1.35+7.6*(b-30)*BT+.8*hash(i*3);if(Math.abs(z)<1.0)z=(z<0?-1:1)*(1.0+.4*hash(i));if(x>14)continue;man(i%3?'E':'V',at3(x,z),PI/2,i,t,{run:1,up:i%3?.95:.3,near:3.6,torch:i%6==0})}base(t,p)}
// ---- 33-36 : his brothers
const cJ=PATH([[33,[-2.9,3.0,1.5],[2.0,2.5,-.1],54],[34.2,[-3.6,2.8,1.3],[3,3.2,-.1],56],[36.1,[-4.6,2.3,1.2],[6,4.9,-.1],58]]);
function A10(t,b){vis(['W']);const up=ss(34.3,35,b);look(b,{moonD:[.80,.58,.10],mR:.17,kd:[-.5,.6,.35],flash:.4*hit(b,35,5)},[33,34]);sh([2,1,0],13);camera(camH(cJ(b)),.03*S(t*33)*Math.max(hit(b,34,4),hit(b,35,3),hit(b,35.5,4)));dead(t,GP(5.2));const p=[1.0,hT(1,0)+1.35,0];rg(p,PI/2,{hip:.90,lean:-.04,fL:[.15,0,-.13],fR:[-.15,0,.13],hL:[.03,.86,-.26],hR:mix3([.05,1.84,.22],[.06,.95,.28],ss(34.4,34.9,b)),look:.08+.2*up},t,{wind:[-.6,.24,.65],so:{L:2.0,amp:1.2},sw:[mix(1.5,-.5,ss(34.4,34.9,b)),.1]});
 for(const[z,x0,s,i]of[[-5.0,23,6.4,0],[5.2,25,6.9,1],[0,31,7.8,2]]){const x=x0-3.0*(b-34)*ss(33.6,34.4,b);const q=at3(x,z);q[1]-=(1-ss(33.7,34.7,b))*12;const r=walkPose((b-34)*.5+i*.5,.8);giant(q,-PI/2,{...r,hip:.84,hL:[.2,1,-.32],hR:[.2,1.0,.34]},t,{s,wp:nrm([-.2,.95,.1]),eye:1.3})}quake(at3(18,-3),34,t,1.6);quake(at3(16,2),35,t,1.8);quake(at3(15,0),35.5,t,1.6);for(let i=0;i<60;i++)man('E',at3(5+hash(i)*9-4*(b-34)*ss(34,35,b),(i%2?1:-1)*(3+7*hash(i*3))),b<34.4?PI/2:-PI/2,i,t,{run:b>34.4,up:b<34.4?.9:.1,near:2.5,torch:i%6==0});base(t,p)}
const shots=[[0,4,A1],[4,8,A2],[8,10,A3],[10,12,A4],[12,20,A5],[20,22,A6],[22,23,A6b],[23,24,A6],[24,26,A7],[26,30,A8],[30,33,A9],[33,99,A10]];
const CAP=[[.15,3.7,'Nobody could stop|the giant.'],[4.3,7.8,'Forty days he shouted:|“Send me one man!”'],[8.1,9.9,'One shepherd boy|walked out.'],[10.1,11.9,'No armor. No sword.|Just stones.'],[12.3,15.6,'The giant laughed.'],[16.2,19.6,'Then he stopped laughing.'],[20.3,23.8,'One stone.|One chance.'],[26.3,28.8,'Right between the eyes.'],[30.2,32.9,'Size never|won a fight.'],[33.9,35.9,'Then his brothers|came.']];
const HITS=[[0,3],[1,2.4],[2,2],[3,2.4],[11,.8],[13,2.4],[14,1.5],[15,1.5],[16,2.6],[17,1.2],[18,1.8],[19,2.6],[21,.8],[22,1.4],[22.5,1.4],[23,1],[24,2.2],[26,3.2],[27,1.2],[29,3.4],[30,1.8],[31,1.3],[32,1.3],[33,1.6],[34,2],[35,2.4],[35.5,2]];const FREEZE=[1,3,13,16,19,26,29];const BOOM=[0,26,29];
const SUBX=b=>b<4||(b>23&&b<29.5)||(b>12.6&&b<13.4);const BASS=b=>b<4||b>24?1:b>12&&b<20?.6:0;
