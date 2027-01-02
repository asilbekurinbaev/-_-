const TY=3.95,SL=.50,NIG=[.058,.060,.150],NI2=[.082,.082,.185];
let hF=()=>0;const hT=(x,z)=>hF(x,z);
const AR=15,RIM=8.2,BALC=[13.2,RIM,0];
const TWR=[...Array(7)].map((_,i)=>{const a=(-.5+ (i+.5)/7)*PI*1.62;return[C(a)*25,16.5,S(a)*25,a]});
// ring wall piece from angle a0 to a1, radius r0..r1, y0..y1
const arcB=(w,a0,a1,r0,r1,y0,y1,c)=>{const P=(a,r,y)=>[C(a)*r,y,S(a)*r];w.quad(P(a0,r0,y0),P(a0,r0,y1),P(a1,r0,y1),P(a1,r0,y0),c);w.quad(P(a0,r1,y0),P(a1,r1,y0),P(a1,r1,y1),P(a0,r1,y1),c);w.quad(P(a0,r0,y1),P(a0,r1,y1),P(a1,r1,y1),P(a1,r0,y1),c);w.quad(P(a0,r0,y0),P(a1,r0,y0),P(a1,r1,y0),P(a0,r1,y0),c);w.quad(P(a0,r0,y0),P(a0,r1,y0),P(a0,r1,y1),P(a0,r0,y1),c);w.quad(P(a1,r0,y0),P(a1,r0,y1),P(a1,r1,y1),P(a1,r1,y0),c)};
const shift=(w,o)=>{for(let i=0;i<w.p.length;i+=3){w.p[i]+=o[0];w.p[i+1]+=o[1];w.p[i+2]+=o[2]}};
const brk=(w,g)=>{const m=w.mesh();m.material=E.brickMat;g.add(m);return m};
const towerR=(w,x,z,r,y0,y1,c=NI2)=>{const s=12;for(let i=0;i<s;i++){const a=i/s*PI2,b=(i+1)/s*PI2,P=(a,r,y)=>[x+C(a)*r,y,z+S(a)*r];w.quad(P(a,r,y0),P(a,r,y1),P(b,r,y1),P(b,r,y0),c);w.quad(P(a,r*1.18,y1),P(a,r*1.18,y1+.7),P(b,r*1.18,y1+.7),P(b,r*1.18,y1),c);w.quad(P(a,r,y1-.5),P(a,r*1.18,y1),P(b,r*1.18,y1),P(b,r,y1-.5),NIG);w.tri([x,y1+.05,z],P(b,r*1.18,y1+.05),P(a,r*1.18,y1+.05),c);if(i%2==0){const q=(a+b)/2,d=.42;const X=x+C(q)*r*1.08,Z=z+S(q)*r*1.08;box(w,X-d*.6,X+d*.6,y1+.7,y1+1.3,Z-d*.6,Z+d*.6,c)}}};
// far : ridges and a dark town round a centre
const farRing=(s,cx0,cz0,R0=70,lo=0)=>{for(let k=0;k<3;k++){const R=[R0*1.5,R0*2.3,R0*3.6][k],c=[[.016,.013,.040],[.026,.019,.055],[.042,.027,.072]][k];const n=110;const h=i=>{const a=i/n*PI2;return lo+[-2,5,16][k]+[14,24,38][k]*fbm(3+2.6*C(a)*(1+k*.3)+k*9,3+2.6*S(a)*(1+k*.3),4)-8};for(let i=0;i<n;i++){const a=i/n*PI2,b=(i+1)/n*PI2;const P=(a,y)=>[cx0+C(a)*R,y,cz0+S(a)*R];s.quad(P(a,-60),P(b,-60),P(b,h((i+1)%n)),P(a,h(i)),c)}}};
const town=(s,cx0,cz0,r0,r1,n,y0,o={})=>{for(let i=0;i<n;i++){const a=hash(i*1.7+r0)*PI2,r=mix(r0,r1,hash(i*3.1));const x=cx0+C(a)*r,z=cz0+S(a)*r;if(o.skip&&o.skip(x,z))continue;const W=1.3+2.2*hash(i*5),H=y0+(o.h||5)*(.4+1.2*hash(i*11)),c=[.020,.019,.052];box(s,x-W,x+W,y0-8,H,z-W,z+W,c);const R=[x,H+W*1.5,z];for(const[e,f]of[[[-1,-1],[1,-1]],[[1,-1],[1,1]],[[1,1],[-1,1]],[[-1,1],[-1,-1]]])s.tri([x+e[0]*W*1.2,H,z+e[1]*W*1.2],[x+f[0]*W*1.2,H,z+f[1]*W*1.2],R,c.map(q=>q*.8));const q=nrm([cx0-x,0,cz0-z]);const sx=Math.abs(q[0])>Math.abs(q[2]);for(let j=0;j<3;j++)if(hash(i*13+j)>.3){const y=H-.9-1.3*j,u=(hash(i+j*5)-.5)*W;if(sx){const X=x+Math.sign(q[0])*(W+.04);s.quad([X,y-.3,z+u-.16],[X,y-.3,z+u+.16],[X,y+.3,z+u+.16],[X,y+.3,z+u-.16],[1.5,.8,.2])}else{const Z=z+Math.sign(q[2])*(W+.04);s.quad([x+u-.16,y-.3,Z],[x+u+.16,y-.3,Z],[x+u+.16,y+.3,Z],[x+u-.16,y+.3,Z],[1.5,.8,.2])}}}};
const mkSet=(k,f)=>{const g=new T3.Group();f(g);scene.add(g);sets[k]=g};
const stat=(s,g)=>g.add(s.mesh());
// ---------- deep : a cutaway passage seen from the side, x local 0..120
const DX=300,CH1=[44,52],DG=72;const LAMPD=[];
// ---------- field in front of the castle : wall at x=FX-4, the road runs to +x
const FX=600;const fieldH=(x,z)=>{const r=Math.abs(z);return .0+2.2*fbm(x*.03+4,z*.03+9,3)*ss(9,26,r)*ss(FX+2,FX+16,x)-.15};
// ---------- top of the high tower
const TX=1000,TR_=7.5;
function build(){
 mkSet('A',g=>{const w=new SB(),n=42;
  for(let i=0;i<n;i++){const a=i/n*PI2,b=(i+1)/n*PI2,m=(a+b)/2;const back=Math.abs(Math.atan2(S(m-PI),C(m-PI)))<.40;
   if(!back)arcB(w,a,b,AR,AR+.9,-.3,RIM,NI2);else arcB(w,a,b,AR,AR+.9,7.3,RIM,NI2);
   arcB(w,a,b,AR-.15,AR+1.0,RIM,RIM+.28,NIG);if(i%2)arcB(w,a+.02,b-.02,AR+.05,AR+.5,RIM+.28,RIM+.85,NI2);
   for(let k=0;k<4;k++)arcB(w,a,b,AR+1+k*2.1,AR+3.1+k*2.1,RIM-.6,RIM+.0+k*1.1,NI2.map(x=>x*(.9-.08*k)));
   arcB(w,a,b,AR+9.4,AR+10.4,-3,RIM+6.2,NI2);if(i%2)arcB(w,a+.03,b-.03,AR+9.4,AR+10.4,RIM+6.2,RIM+7.2,NI2);
   if(i%3==0&&!back)arcB(w,m-.045,m+.045,AR-.6,AR+.1,-.3,RIM-.5,NI2.map(x=>x*1.1));
   for(let k=0;k<5;k++){const r0=k*3,r1=(k+1)*3;if(k<4||1){const P=(a,r)=>[C(a)*r,0,S(a)*r];w.quad(P(a,r0+.001),P(a,r1),P(b,r1),P(b,r0+.001),NI2.map(x=>x*(1.7+.5*hash(i*3+k))))}}}
  // den of the beast
  box(w,-30,-AR+.6,7.2,8,-6,6,NIG);box(w,-30,-AR+.4,-.3,8,-6.9,-5.9,NI2);box(w,-30,-AR+.4,-.3,8,5.9,6.9,NI2);box(w,-31,-30,-.3,8,-7,7,NIG.map(x=>x*.4));box(w,-30,-14,-.3,-.02,-6,6,NIG);
  // balcony
  box(w,11.4,17.2,RIM-.45,RIM+.02,-2.9,2.9,NI2);for(const z of[-2.3,2.3])box(w,12.2,15.2,RIM-2.4,RIM-.45,z-.3,z+.3,NIG);for(const z of[-2.8,2.8])box(w,11.4,16.8,RIM,RIM+.75,z-.13,z+.13,NI2);
  for(const[x,y,z]of TWR)towerR(w,x,z,2.0,-3,y);
  brk(w,g);const s=new SB();farRing(s,0,0,60,0);town(s,0,0,34,78,120,-3,{h:8});
  for(let i=0;i<300;i++){const a=hash(i)*PI2,r=AR*Math.sqrt(hash(i*2.3))*.97;s.rock([C(a)*r,.01,S(a)*r],.04+.16*hash(i*5)**4,i,[.15,.15,.27])}
  for(let i=0;i<60;i++){const a=hash(i*7.7)*PI2,r=9+5*hash(i*2.9);const p=[C(a)*r,.05,S(a)*r];s.rock(p,.10,i,[.62,.60,.56])}
  stat(s,g)});
 mkSet('D',g=>{const w=new SB();const BK=-2.6,FR=1.5;
  const fl=(a,b,y=0)=>{box(w,a,b,y-.35,y,BK,FR,NI2);box(w,a,b,y-18,y-.35,BK,FR-.12,NIG)};
  // chamber 0..24 with a hole in the roof at 12
  fl(-14,CH1[0]);fl(CH1[1],100);box(w,-15,-13.5,-1,16,-8,3,NIG);
  box(w,-14,26,-1,15,-8.6,-8,NIG.map(x=>x*.8));box(w,-14,26,-.35,0,-8,BK,NI2);for(let i=0;i<7;i++)box(w,-12+i*6,-11+i*6,0,14,-8.1,-7.2,NI2);
  box(w,-14,9.2,13,14,-8,1.5,NIG);box(w,15,26,13,14,-8,1.5,NIG);
  box(w,25,26,5.2,14,-8,1.5,NIG);
  // passage
  box(w,26,CH1[0]-.5,-.3,5.3,BK-.5,BK,NIG.map(x=>x*.95));box(w,26,CH1[0]-.5,5.2,6.2,BK-.5,FR,NI2);for(let x=28;x<CH1[0]-1;x+=5){box(w,x-.35,x+.35,0,5.2,BK,BK+.5,NI2);box(w,x-.5,x+.5,4.7,5.2,BK,BK+.7,NI2);LAMPD.push([DX+x+2.5,2.5,BK+.3])}
  // hall of the chasm
  box(w,CH1[0]-1,DG-.8,-16,17,-9,-8.4,NIG.map(x=>x*.7));for(let i=0;i<5;i++)box(w,CH1[0]+i*6,CH1[0]+1.2+i*6,-16,17,-8.5,-7.4,NIG);for(let x=CH1[1]+3;x<DG-2;x+=5)LAMPD.push([DX+x,2.5,BK+.3]),box(w,x-.3,x+.3,0,3.4,BK,BK+.4,NI2);
  // gate wall and stairs up
  box(w,DG-.8,DG+.8,3.4,17,-9,FR,NI2);box(w,DG-.8,DG+.8,-.3,3.5,-9,BK,NI2);
  box(w,DG+.8,86,-.3,6,BK-.5,BK,NIG);for(let x=DG+4;x<86;x+=5)LAMPD.push([DX+x,2.5,BK+.3]);
  for(let i=0;i<26;i++)box(w,86+i*.55,86+(i+1)*.55+.02,-2,.28*(i+1),BK,FR,NI2);box(w,84,101,-.3,14,BK-.5,BK,NIG);
  box(w,100.3,130,-4,7.28,BK-4,FR,NI2);
  shift(w,[DX,0,0]);brk(w,g);const s=new SB();farRing(s,DX+100,0,60,0);for(let i=0;i<500;i++){const x=-13+hash(i*1.3)*112;if(x>CH1[0]-.2&&x<CH1[1]+.2||x>85)continue;s.rock([DX+x,.01,mix(x<25?-7.5:-2.3,1.3,hash(i*2.7))],.04+.16*hash(i*5)**4,i,[.15,.15,.27])}
  for(let i=0;i<90;i++)s.rock([DX+6+hash(i)*12,.05,-6+hash(i*3)*6],.06+.1*hash(i*7),i,[.60,.58,.54]);stat(s,g)});
 mkSet('F',g=>{const w=new SB();const X=FX-4;
  for(const sd of[-1,1]){box(w,X-3,X,-3,13,sd>0?4:-60,sd>0?60:-4,NI2);for(let z=5;z<60;z+=2.6)box(w,X-.5,X+.1,13,14.1,sd*z-.7,sd*z+.7,NI2);for(const z of[18,38,58])towerR(w,X-.5,sd*z,3.4,-3,18);towerR(w,X,sd*6.2,2.7,-3,17)}
  box(w,X-3,X,8.6,13,-4,4,NI2);box(w,X-3.6,X+.4,13,13.9,-4.4,4.4,NI2);towerR(w,X-34,0,7,-3,52);towerR(w,X-26,16,4,-3,34);towerR(w,X-28,-18,4.4,-3,38);
  box(w,X-3,FX+80,-.35,.02,-3.6,3.6,[.10,.10,.19]);
  brk(w,g);const s=new SB();farRing(s,FX+60,0,120,0);town(s,X-40,0,8,48,90,-1,{h:8,skip:(x,z)=>x>X-6||Math.abs(z)<4&&x>X-20});for(let i=0;i<900;i++){const x=FX+hash(i)*110,z=(hash(i*3)-.5)*90;if(Math.abs(z)<3.8)continue;if(i%3)s.blade([x,fieldH(x,z)-.03,z],.2+.45*hash(i*5),.03,[(hash(x)-.2)*.3,(hash(z)-.5)*.2],hash(x*z)*3,[.07,.085,.11]);else s.rock([x,fieldH(x,z),z],.1+.4*hash(i+6)**3,i,[.13,.13,.22])}stat(s,g);
  g.add(E.terrain(fieldH,FX-10,FX+190,-120,120,120,120))});
 mkSet('T',g=>{const w=new SB();towerR(w,0,0,TR_,-60,0);for(let k=0;k<3;k++)box(w,-6.0-k*.0,-3.6+k*-.5,.05,.35+.3*k,-1.9+.3*k,1.9-.3*k,NI2);
  box(w,-6.0,-4.6,.9,1.7,-.9,.9,[.15,.12,.20]);box(w,-6.2,-5.7,.9,4.2,-1.0,1.0,[.15,.12,.20]);for(const z of[-1,1]){box(w,-5.9,-4.7,1.7,2.1,z*.95-.14,z*.95+.14,[.15,.12,.20]);}
  shift(w,[TX,0,0]);brk(w,g);const s=new SB();farRing(s,TX,0,90,-38);town(s,TX,0,14,90,190,-46,{h:13});for(const z of[-1,-.5,0,.5,1])s.tri([TX-6,4.2,z*.9-.22],[TX-6,4.2,z*.9+.22],[TX-6,5.5-Math.abs(z)*.5,z*1.1],[.62,.42,.13]);stat(s,g)});
 mkTrail()}
// ================= live pieces of the sets
const chainL=(a,b,sag,r=.055,hot=0,near=0)=>{const L=len(sub(b,a)),far=cd(mix3(a,b,.5))>16&&!near;const n=Math.max(4,Math.round(L/(far?.9:.34)));let p=a;for(let i=1;i<=n;i++){const u=i/n,q=mix3(a,b,u);q[1]-=sag*4*u*(1-u);const d=nrm(sub(q,p)),s=nrm(cross(d,i%2?[.1,1,.2]:[1,.1,.3]));const c=[.30,.31,.42].map((v,j)=>v*(i%2?1:.7)+hot*[1.2,.25,.03][j]);if(far)capsL.add(p,q,r,r,c,.05+hot*.6);else for(const e of[-1,1])caps.add(add(p,s,e*r*.9),add(q,s,e*r*.9),r*.55,r*.55,c,.04+hot*.6);p=q}};
const brazier=(p,t,s=1)=>{caps.add(p,add(p,[0,.9*s,0]),.07*s,.07*s,[.06,.05,.08]);caps.add(add(p,[0,.9*s,0]),add(p,[0,1.15*s,0]),.18*s,.34*s,[.09,.08,.11]);for(let i=0;i<3;i++)flame(add(p,[(i-1)*.14*s,1.15*s,.08*(i%2)]),.55*s,p[0]+p[2]+i*1.7,.05,1,.6)};
// people on the stands
const CRW=[];for(let i=0;i<330;i++){const k=i%4,a=hash(i*1.9)*PI2;CRW.push([a,AR+1.9+k*2.1,RIM+k*1.1,i])}
function crowd(t,b,o={}){const ex=o.ex??.5;for(const[a,r,y,i]of CRW){if(Math.abs(a)<.17||Math.abs(a-PI2)<.17)continue;const p=[C(a)*r,y,S(a)*r];const D=cd(p);if(D<4)continue;const j=ex*Math.abs(S((b+hash(i*3)*.35)*PI))*.35;const up=ex>.4&&i%2;const q=add(p,[0,j,0]);if(D<20)stick({p:q,yaw:Math.atan2(-q[0],-q[2]),col:[.50,.50,.60],tunic:[ROBE,[.12,.06,.05],[.05,.08,.13],[.11,.09,.06]][i%4],robe:.34,lod:1,hR:up?[.1,1.85,.25]:[.1,.9,.2],hL:i%3==0&&ex>.4?[.1,1.8,-.25]:[.1,.9,-.2]});else{mini(q,Math.atan2(-q[0],-q[2]),0,{col:[ROBE,[.10,.05,.04],[.04,.07,.11],[.09,.07,.05]][i%4]});if(up)capsL.add(add(q,[0,1.3,0]),add(q,[.1,1.95,0]),.045,.04,[.5,.5,.6])}if(i%7==0)E.glows.add(add(q,[0,2.1,0]),.8,[hash(i),0,.8,1.5])}}
// ring torches on the arena wall
const arenaL=(t,k=1)=>{for(let i=0;i<14;i++){const a=(i+.5)/14*PI2;if(Math.abs(a-PI)<.5)continue;const p=[C(a)*(AR-.5),3.4,S(a)*(AR-.5)];if(cd(p)<2.5)continue;torch(add(p,[0,-.55,0]),p,.55,i*1.7,0,1,capsL)}for(const[x,y,z]of TWR){const q=[x*1.066,y+1.35,z*1.066];caps.add(add(q,[0,-.5,0]),q,.16,.34,[.09,.08,.11]);flame(q,1.35,x+z,.1,1,.6)}light([9,4.4,9],FI(.7*k*fl(t)),.03);light([9,4.4,-9],FI(.6*k*fl(t,2)),.03)};
const COLR=b=>0;
// ================= the beast, whole
const DRC={};
function beast(t,o){const s=o.s||1,B=o.B,{F,U,R}=B,c=o.c;const at=(f,u,r)=>add(add(add(c,F,f*s),U,u*s),R,r*s);
 const br=1+.03*S(t*2);if(o.body!==0){caps.add(at(1.5,.1,0),at(-1.7,-.1,0),1.75*s*br,1.35*s,DC,.02);caps.add(at(1.5,-.45,0),at(-1.4,-.5,0),1.35*s*br,1.05*s,DB.map(x=>x*.75),.04);for(let i=0;i<7;i++)caps.add(at(1.8-i*.6,1.55-.10*Math.abs(i-2),0),at(1.3-i*.6,2.2-.14*Math.abs(i-2),0),.16*s,.02*s,DH,.03)}
 const hd=nrm(o.hd),HB=frameOf(hd,o.hup||[0,1,0]),h=o.h,root=at(2.2,.5,0);const L=len(sub(h,root));const P=o.P||[at(1.2,.0,0),root,add(add(mix3(root,h,.5),U,(o.arch??.22)*L),F,.10*L),add(h,HB.F,-1.6*(o.hs||1.5)*.7),add(h,HB.F,-.1*(o.hs||1.5))];
 const Q=neckTube(P,1.15*s,.55*(o.hs||1.5),t,{heat:o.heat||0,n:o.body===0?54:40,sp:.9});
 const H=dHead(h,HB,o.hs||1.5,o.g??.15,t,{heat:o.heat||0,dead:o.dead});
 if(o.tail!==0){const T=[at(-1.2,0,0)];for(let i=1;i<=5;i++)T.push(at(-1.2-i*1.9*(1-.11*i*(o.curl?1:0)),(o.tu||0)*i*i*.12+.22*S(t*2.4-i*.9)*i*.35-(o.gy!=null?.18*i:0),.5*S(t*1.7-i*.8)*i*.45+(o.curl||0)*i*i*.36));if(o.gy!=null)for(const p of T)p[1]=Math.max(p[1],o.gy+.35);neckTube(T,1.1*s,.10*s,t,{n:26,sp:.8});const e=T[5],d=nrm(sub(e,T[4]));caps.add(e,add(add(e,d,1.1*s),U,.3*s),.30*s,.02*s,DH,.03)}
 if(o.wing!==0)for(const e of[-1,1]){const k=Array.isArray(o.wing)?o.wing[e>0?1:0]:(o.wing??1);if(k<=0)continue;const fl_=Array.isArray(o.fl)?o.fl[e>0?1:0]:(o.fl??.5);const out=nrm(add(R.map(x=>x*e),F,o.sw??.12));wing(at(.9,1.1,e*1.25),out,U,F.map(x=>-x),8.4*s*k,fl_,t,e)}
 if(o.legs!==0)for(const[f,e]of[[1.2,-1],[1.2,1],[-1.5,-1],[-1.5,1]]){const a=at(f,-.6,e*1.15);let ft,kn;if(o.gy!=null){ft=add(at(f+.7,0,e*1.9),[0,0,0]);ft[1]=o.gy+.15;kn=add(mix3(a,ft,.5),add(F.map(x=>x*(f>0?-.7:.7)),R,e*.7),s)}else{kn=at(f-.3,-1.7,e*1.7);ft=at(f-1.3,-2.0+.1*S(t*3+f),e*1.5)}caps.add(a,kn,.62*s,.36*s,DC,.02);caps.add(kn,ft,.36*s,.22*s,DC,.02);for(const q of[-.4,0,.4])caps.add(ft,add(add(ft,F,.65*s),R,q*s),.13*s,.02*s,DH,.05)}
 let col=null;if(o.collar!==0){const i=Math.round(Q.length*.70),q=Q[i],d=nrm(sub(Q[i+2],Q[i-2])),K=frameOf(d);const r=.80*(o.hs||1.5)*.72,hot=o.hot||0;const P=a=>add(add(q,K.R,C(a)*r),K.U,S(a)*r);const kc=[.24,.24,.32].map((v,j)=>v+hot*[1.5,.33,.04][j]);for(const z of[-.16,0,.16])for(let j=0;j<16;j++)caps.add(add(P(j/16*PI2),K.F,z),add(P((j+1)/16*PI2),K.F,z),.14,.14,kc,.05+hot*.8);for(let j=0;j<7;j++){const a=j/7*PI2;caps.add(P(a),add(q,sub(P(a),q),1.3),.10,.10,kc,.05+hot*.7)}if(hot>.05){E.glows.add(q,3.6,[.2,0,.7*hot,1.5]);light(add(q,[0,1.2,1.2]),FI(1.6*hot),.08)}col=q}
 if(o.heat>.05||o.g>.3)light(add(H.mouth,[0,.5,1]),FI(.3+2.4*(o.heat||0)),.05);Object.assign(DRC,{H,col,HB,c,Q,at});return DRC}
// in the den : body stays in the dark arch, the neck does the work
const den=(t,h,hd,o={})=>{const d=beast(t,{body:0,c:[-28,3.4,0],B:basis(PI/2),h,hd,s:1.25,hs:1.75,tail:0,legs:0,wing:0,gy:0,...o});const n=o.ch??7;for(let i=0;i<7;i++){if(i>=n)break;const T=TWR[o.only??i];if(o.only!=null&&i>0)break;chainL(d.col,[T[0]*.93,T[1]+.3,T[2]*.93],o.sag??1.6,.085,(o.hot||0)*.55)}return d};
