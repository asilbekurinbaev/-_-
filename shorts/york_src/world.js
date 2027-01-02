// ================= YORK 867 : field, wall, street down the hill, market square, tower ; and the pit
const NB=144;const VO=[];const NUMS=[];const TY=0;let hF=()=>0;const hT=(x,z)=>hF(x,z);
const NIG=[.050,.055,.095],NI2=[.080,.085,.130],WDK=[.15,.10,.065],THA=[.17,.135,.085],PLA=[.20,.175,.15],TIM=[.085,.055,.038];
const slope=x=>-7*cl((x-10)/26);
const cityH=(x,z)=>x<1?(.0+1.1*(fbm(x*.05+4,z*.05+9,3)-.45)*ss(-9,-24,x)):slope(x)+(Math.abs(z)>4&&x<36?0:0);
const SQ=[47,-7,0],TWX=58.5,TWH=13; // square centre, tower
const brk=(w,g)=>{const m=w.mesh();m.material=E.brickMat;g.add(m);return m};
const mkSet=(k,f)=>{const g=new T3.Group();f(g);scene.add(g);sets[k]=g};
const stat=(s,g)=>g.add(s.mesh());
const ROOF=[]; // ridge stands : [x,y,z,dir]
// timber house with a steep thatched roof, ridge along x or z ; face = side that looks at the street
function house(s,w,x,z,hx,hz,y,H,al,sd){const q=.75+.5*hash(sd);box(s,x-hx,x+hx,y-3,y+H,z-hz,z+hz,PLA.map(c=>c*q*.8));
 const P=(a,b,Y)=>al?[x+a,Y,z+b]:[x+b,Y,z+a];const L=(al?hx:hz)+.45,Wd=(al?hz:hx)+.55,RH=Wd*1.05;const y1=y+H-.15;
 for(const e of[-1,1]){const n=5;for(let i=0;i<n;i++){const u=i/n,v=(i+1)/n;const c=THA.map(k=>k*(.7+.5*hash(sd+i*3+e)));const o=.10;s.quad(P(-L,e*Wd*(1-u),y1+RH*u+o),P(L,e*Wd*(1-u),y1+RH*u+o),P(L,e*Wd*(1-v)*.985,y1+RH*v),P(-L,e*Wd*(1-v)*.985,y1+RH*v),c)}}
 for(const e of[-1,1]){s.tri(P(e*(L-.4),-Wd+.5,y1),P(e*(L-.4),Wd-.5,y1),P(e*(L-.4),0,y1+RH-.3),PLA.map(c=>c*q*.7));for(const k of[-1,1])w.p&&s.quad(P(e*L,k*Wd,y1-.05),P(e*L,k*Wd,y1+.3),P(e*L,0,y1+RH+.28),P(e*L,0,y1+RH-.08),TIM)}
 // timber frame and windows on the four faces
 for(const e of[-1,1]){const Z=z+e*(hz+.05);for(let i=0;i<=4;i++){const X=x-hx+i*hx/2;box(s,X-.11,X+.11,y-1,y+H,Z-.06,Z+.06,TIM)}box(s,x-hx,x+hx,y+H*.52-.1,y+H*.52+.1,Z-.06,Z+.06,TIM);if(hash(sd+e*3)>.25){const X=x+hx*.5*(hash(sd*3+e)>.5?.5:-.5);const Y=y+H*.72;box(s,X-.34,X+.34,Y-.34,Y+.34,Z-.02,Z+.02,[1.25,.55,.12]);box(s,X-.04,X+.04,Y-.34,Y+.34,Z-.05,Z+.05,TIM)}
  const X=x+e*(hx+.05);for(let i=0;i<=4;i++){const q2=z-hz+i*hz/2;box(s,X-.06,X+.06,y-1,y+H,q2-.11,q2+.11,TIM)}box(s,X-.06,X+.06,y+H*.52-.1,y+H*.52+.1,z-hz,z+hz,TIM);if(hash(sd+e*5)>.25){const q2=z+hz*.25*(hash(sd*7+e)>.5?1:-1),Y=y+H*.72;box(s,X-.02,X+.02,Y-.34,Y+.34,q2-.34,q2+.34,[1.25,.55,.12])}}
 return[y1+RH,RH,Wd,L]}
const farRing=(s,cx0,cz0,R0=70,lo=0)=>{for(let k=0;k<3;k++){const R=[R0*1.5,R0*2.3,R0*3.6][k],c=[[.010,.012,.026],[.016,.019,.040],[.024,.028,.058]][k];const n=110;const h=i=>{const a=i/n*PI2;return lo+[-4,2,10][k]+[10,18,30][k]*fbm(3+2.6*C(a)*(1+k*.3)+k*9,3+2.6*S(a)*(1+k*.3),4)-6};for(let i=0;i<n;i++){const a=i/n*PI2,b=(i+1)/n*PI2;const P=(a,y)=>[cx0+C(a)*R,y,cz0+S(a)*R];s.quad(P(a,-60),P(b,-60),P(b,h((i+1)%n)),P(a,h(i)),c)}}};
const WY=6.2; // wall walk
function build(){
 mkSet('C',g=>{const w=new SB(),s=new SB(),d={p:1};
  // the wall, with an opening at z -3.4..3.4
  for(const e of[-1,1]){const a=e>0?3.4:-74,b=e>0?74:-3.4;box(w,0,2.4,-2,WY,a,b,NI2);for(let z=a+.5;z<b-.6;z+=2.1)box(w,-.25,.35,WY,WY+.95,z,z+1.15,NI2);box(w,-.35,2.6,WY-.35,WY,a,b,NIG);
   for(const z of[4.6,26,48]){const q=e*z;const r=z<5?1.5:2.6;box(w,-1.3,3.0,-2,WY+(z<5?2.0:3.0),q-r,q+r,NI2);for(const k of[-1,0,1])box(w,-1.5,-.7,WY+(z<5?2:3),WY+(z<5?2.8:3.9),q+k*r*.75-.35,q+k*r*.75+.35,NI2)}}
  // street + square paving
  const tile=(x0,z0,y,k,a,d)=>{const q=.7+.6*hash(k*1.37),c=[.085*q,.090*q,.118*q];s.quad([x0+.02,y(x0),z0+.02],[x0+.02,y(x0),z0+d-.02],[x0+a-.02,y(x0+a),z0+d-.02],[x0+a-.02,y(x0+a),z0+.02],c)};const yS=x=>slope(x)+.035;
  s.quad([1,yS(1)-.012,-3.7],[1,yS(1)-.012,3.7],[10,yS(10)-.012,3.7],[10,yS(10)-.012,-3.7],[.05,.05,.065]);s.quad([10,yS(10)-.012,-3.7],[10,yS(10)-.012,3.7],[36,-6.977,3.7],[36,-6.977,-3.7],[.05,.05,.065]);s.quad([36,-6.977,-14],[36,-6.977,14],[60,-6.977,14],[60,-6.977,-14],[.05,.05,.065]);
  for(let r=0;r<50;r++){const x0=1+r*.7;for(let j=0;j<9;j++){const o=(r%2)*.4;tile(x0,-3.9+j*.82+o,yS,r*9+j,.7,.82)}}
  for(let r=0;r<34;r++)for(let j=0;j<34;j++){const x0=36+r*.7,z0=-14+j*.82+(r%2)*.4;if(Math.hypot(x0-47,z0)<13.8)tile(x0,z0,()=>-6.965,r*34+j+900,.7,.82)}
  // houses along the street
  for(let i=0;i<5;i++)for(const e of[-1,1]){const x=7.5+i*6.1+(e>0?1.2:0),hx=2.65,hz=2.4,H=3.1+.9*hash(i*3+e);const z=e*(3.9+hz+.25*hash(i));const y=slope(x+hx)-.1;const r=house(s,d,x,z,hx,hz,y,H+(slope(x-hx)-slope(x+hx))*.5,i%2==0,i*5+e+2);ROOF.push([x,r[0],z,i%2==0?1:0,r[2],r[3],e])}
  // round the square
  for(let i=0;i<15;i++){const a=-PI*.80+i/14*PI*1.60;if(Math.abs(a)<.13)continue;const R=15.5+1.2*hash(i);const x=SQ[0]+C(a)*R,z=S(a)*R*1.0;const sx=Math.abs(C(a))>Math.abs(S(a));const H=3.3+1.2*hash(i*3);const r=house(s,d,x,z,2.6,2.6,-7.1,H,sx?0:1,i*7+40);ROOF.push([x,r[0],z,sx?0:1,r[2],r[3],z>0?1:-1])}
  // second rows
  for(let i=0;i<60;i++){const x=4+hash(i*1.7)*78,z=(i%2?1:-1)*mix(x<34?13:25,52,hash(i*2.9));house(s,d,x,z,2.2+hash(i),2.2+hash(i*3),slope(x)-.4,3+1.5*hash(i*5),i%3>0,i+90)}
  // the tower of the kings
  const tw=(x,r,y0,y1,c)=>{box(w,x-r,x+r,y0,y1,-r,r,c)};tw(TWX,2.5,-9,-7+TWH,NI2);box(w,TWX-2.85,TWX+2.85,-7+TWH-.5,-7+TWH-.04,-2.85,2.85,NIG);for(const e of[-1,1])for(const k of[-1,0,1]){if(e>0||k)box(w,TWX+e*2.6-.22,TWX+e*2.6+.22,-7+TWH,-7+TWH+.75,k*2.1-.55,k*2.1+.55,NI2);box(w,TWX+k*2.1-.55,TWX+k*2.1+.55,-7+TWH,-7+TWH+.75,e*2.6-.22,e*2.6+.22,NI2)}
  for(let k=0;k<4;k++)for(const e of[-1,1]){box(w,TWX-2.56,TWX-2.44,-4.4+k*2.6,-3.5+k*2.6,e*1.1-.2,e*1.1+.2,k%2==(e>0?1:0)?[1.3,.6,.13]:[.01,.01,.02])}
  for(let i=0;i<5;i++)box(w,TWX-2.62,TWX+2.62,-5.6+i*2.6,-5.4+i*2.6,-2.62,2.62,NIG);
  brk(w,g);farRing(s,20,0,80,-4);
  for(let i=0;i<7000;i++){const x=-.8-hash(i)*95,z=(hash(i*3)-.5)*90*(.4+.6*hash(i*9));if(i%4)s.blade([x,cityH(x,z)-.03,z],.12+.30*hash(i*5),.022,[(hash(x)-.2)*.3,(hash(z)-.5)*.2],hash(x*z)*3,mix3([.045,.065,.065],[.13,.125,.085],hash(i*1.9)));else s.rock([x,cityH(x,z)-.03,z],.05+.22*hash(i+6)**4,i,[.10,.105,.125])}
  for(let i=0;i<500;i++){const x=2+hash(i)*52,z=(hash(i*3)-.5)*(x<33?7:24);s.rock([x,slope(x),z],.03+.10*hash(i*5)**4,i,[.13,.13,.15])}
  stat(s,g);g.add(E.terrain(cityH,-180,200,-150,150,380,150))});
 // snake pit
 mkSet('P',g=>{const w=new SB(),n=30;for(let i=0;i<n;i++){const a=i/n*PI2,b=(i+1)/n*PI2;for(let k=0;k<9;k++){const q=.7+.6*hash(i*3+k*7),o=.13*hash(i+k*5),P=(u,y)=>[C(u)*(PR+o),y,S(u)*(PR+o)];const e=(k%2)*.5*(b-a);w.quad(P(a+.01+e,k*.7),P(a+.01+e,k*.7+.66),P(b-.01+e,k*.7+.66),P(b-.01+e,k*.7),NI2.map(c=>c*q))}const Q=(u,r,y)=>[C(u)*r,y,S(u)*r];w.quad(Q(a,PR-.1,6.3),Q(a,PR+5,6.3),Q(b,PR+5,6.3),Q(b,PR-.1,6.3),NI2);w.quad(Q(a,PR-.1,6.0),Q(a,PR-.1,6.3),Q(b,PR-.1,6.3),Q(b,PR-.1,6.0),NIG);w.quad([0,0,0],Q(b,PR+.2,0),Q(a,PR+.2,0),[0,0,0],[.07,.07,.09]);w.quad(Q(a,PR+.25,-.1),Q(a,PR+.25,6.2),Q(b,PR+.25,6.2),Q(b,PR+.25,-.1),[.01,.01,.015])}brk(w,g);const s=new SB();for(let i=0;i<120;i++){const a=hash(i)*PI2,r=PR*Math.sqrt(hash(i*2.3))*.97;s.rock([C(a)*r,.01,S(a)*r],.05+.1*hash(i*5),i,i%3?[.13,.13,.15]:[.6,.58,.52])}stat(s,g)});
 mkTrail()}
const SETH={C:cityH,P:()=>0,T:(x,z)=>-7+TWH};
