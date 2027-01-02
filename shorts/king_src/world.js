const PL=(m,b)=>{let i=0;while(i<m.length-2&&b>m[i+1][0])i++;return mix(m[i][1],m[i+1][1],cl((b-m[i][0])/(m[i+1][0]-m[i][0])))};
// ================= TYRANT vs KING : one long castle seen from the side.  top walk y=TY , low hall y=0
const TY=3.95,SL=.50,NIG=[.058,.060,.150],NI2=[.082,.082,.185];
const GAP=[34,40],TW1=[98,99.6],TW2=[118,120],HOLE=[112.2,116.0],AX=[50,55];
const hT=()=>0;const LAMPS=[],TOR=[];
function build(){const g=new T3.Group(),w=new SB();const X0=-5,BK=-1.9,FR=1.25;
 // back wall of the hall, floor, foundation, top slab ; piece by piece
 const seg=(a,b,o={})=>{if(o.low!==0){box(w,a,b,-.35,0,BK,FR,NI2);box(w,a,b,-16,-.35,BK,FR-.12,NIG)}if(o.back!==0)box(w,a,b,-.3,TY-SL+.05,BK-.5,BK,NIG.map(x=>x*.86));if(o.top!==0){box(w,a,b,TY-SL,TY,BK-.5,FR,NI2);box(w,a,b,TY-SL-.10,TY-SL,FR-.25,FR+.05,NIG);}};
 const pillars=(a,b,n=5.4)=>{for(let x=Math.ceil(a/n)*n+.9;x<b-.6;x+=n){box(w,x-.28,x+.28,0,TY-SL,BK,BK+.42,NI2);box(w,x-.40,x+.40,TY-SL-.35,TY-SL,BK,BK+.55,NI2);box(w,x-.40,x+.40,0,.25,BK,BK+.55,NI2);TOR.push([x+2.6,1.95,BK+.25]);LAMPS.push([x+2.2,TY,BK-.1])}};
 const merl=(a,b)=>{for(let x=a+.4;x<b-.8;x+=3.1)if(hash(x)>.35)box(w,x,x+.95,TY,TY+.42+.22*hash(x*3),BK-.5,BK-.05,NI2)};
 const wins=(a,b)=>{for(let x=a+1.5;x<b-1;x+=4.3){const y=-1.9-1.3*hash(x);box(w,x-.36,x+.36,y-.44,y+.44,FR-.16,FR-.04,[.16,.15,.30]);w.quad([x-.25,y-.32,FR-.03],[x+.25,y-.32,FR-.03],[x+.25,y+.32,FR-.03],[x-.25,y+.32,FR-.03],[1.9,1.05,.22]);for(const d of[-.13,0,.13])box(w,x+d-.022,x+d+.022,y-.34,y+.34,FR-.03,FR+.01,[.03,.03,.05]);GLW.push([x,y,FR+.1])}};
 seg(-16,12,{top:0});seg(12,GAP[0]);seg(GAP[1],54);seg(54,97.2,{top:0});seg(97.2,108);seg(108,HOLE[0],{top:0});seg(HOLE[1],TW2[0],{top:0});seg(TW2[0],TW2[1],{top:0,back:0});
 box(w,HOLE[0],HOLE[1],-16,-.3,BK-.6,BK-.4,NIG.map(x=>x*.5));box(w,HOLE[0],HOLE[1],-.3,TY-SL,BK-.5,BK,NIG.map(x=>x*.86));
 box(w,GAP[0],GAP[1],-16,-2.5,-7,-6.6,NIG.map(x=>x*.5));
 pillars(-16,GAP[0]-.5);pillars(GAP[1]+.6,97);pillars(100,TW2[0]-1);merl(12,GAP[0]);merl(GAP[1],54);merl(100,108);wins(-14,GAP[0]);wins(GAP[1]+.5,HOLE[0]-1);wins(TW2[0],143);
 // axe frames
 for(const x of AX){for(const e of[-1,1]){box(w,x+e*2.2-.16,x+e*2.2+.16,TY,TY+4.6,BK,BK+.35,[.15,.12,.16])}box(w,x-2.6,x+2.6,TY+4.45,TY+4.85,BK-.05,BK+.42,[.16,.13,.17])}
 // gate towers
 const tower=(w,a,b)=>{box(w,a,b,0,TY+5.2,BK-.9,BK+.25,NI2);box(w,a,b,2.75,TY,BK,FR+.1,NI2);box(w,a,b,TY+2.75,TY+4.7,BK,FR+.1,NI2);box(w,a-.2,b+.2,TY+4.7,TY+5.1,BK-1,FR+.3,NIG);for(const z of[BK-.7,-.3,FR-.35])box(w,a+.3,b-.3,TY+5.1,TY+5.7,z,z+.6,NI2)};tower(w,...TW1);{const w2=new SB();tower(w2,...TW2);box(w2,TW2[0],TW2[1],TY-SL,TY,BK-.5,FR,NI2);const m=w2.mesh();m.material=E.brickMat;scene.add(m);sets.T=m}
 // terrace
 box(w,TW2[1],146,-.35,0,-4.5,FR+.6,NI2);box(w,TW2[1],146,-16,-.35,-4.5,FR+.45,NIG);for(let x=TW2[1]+2;x<146;x+=3.0)box(w,x,x+1.1,0,.55,-4.5,-4.1,NI2);
 const br=w.mesh();br.material=E.brickMat;g.add(br);
 {const s=new SB();// far towers and ridges
  for(let k=0;k<3;k++){const z=[-48,-75,-120][k],c=[[.016,.013,.040],[.026,.019,.055],[.042,.027,.072]][k];for(let i=0;i<130;i++){const x=-130+i*3.2;const h=q=>[-3,4,14][k]+[9,13,18][k]*fbm(q*[.045,.03,.02][k]+k*9,k*3.3,4)-6;s.quad([x,-40,z],[x+3.2,-40,z],[x+3.2,h(x+3.2),z],[x,h(x),z],c)}}
  for(let i=0;i<46;i++){const x=-75+i*6.4+4*hash(i*3),z=-38-9*hash(i*7),W=1.1+1.6*hash(i*5),H=1+9*hash(i*11),c=[.013,.012,.036];box(s,x-W,x+W,-40,H,z-2,z,c);if(i%3)box(s,x-W*1.15,x+W*1.15,H,H+.7,z-2.2,z+.2,c);else s.tri([x-W*1.3,H,z],[x+W*1.3,H,z],[x,H+2.6*W,z],c);if(i%2)box(s,x,x+6.4,-40,H*.45-1,z-1.5,z-.3,c);for(let j=0;j<3;j++)if(hash(i*13+j)>.35){const y=H-1.3-1.7*j,q=x+(hash(i+j*5)-.5)*W;s.quad([q-.13,y-.25,z+.05],[q+.13,y-.25,z+.05],[q+.13,y+.25,z+.05],[q-.13,y+.25,z+.05],[1.5,.8,.2])}}
  // gold trim on the edges + ivy
  const tr=(a,b)=>{box(s,a,b,TY-.10,TY-.045,1.25,1.285,[.62,.44,.16]);for(let x=a;x<a;x+=.75)if(hash(x*1.7)>.45){const n=2+Math.floor(hash(x)*4);for(let i=0;i<n;i++)s.blade([x+.16*S(i*2+x),TY-.15-.14*i,1.30],-.16,.055,[.07*S(i+x),.03],0,[.045,.10,.085])}};tr(12,GAP[0]);tr(GAP[1],54);tr(99.6,108);
  for(let i=0;i<900;i++){const x=-15+hash(i*1.3)*160;if(x>GAP[0]-.1&&x<GAP[1]+.1)continue;if(x>HOLE[0]&&x<HOLE[1])continue;const top=i%3==0&&(x>12&&x<54);s.rock([x,(top?TY:0)+.01,mix(-1.5,1.1,hash(i*2.7))],.03+.10*hash(i*5)**4,i,[.16,.16,.28])}
  const m=s.mesh();g.add(m)}
 scene.add(g);sets.W=g;mkTrail()}
const GLW=[];
// ---------- live stones
const ST=[.15,.15,.29];
const block=(p,h,a,c=ST,ax=[0,0,1])=>{const B=spinB(basis(0),nrm(ax),a);E.boxes.add(p,B.R.map(x=>x*h[0]),B.U.map(x=>x*h[1]),h[2],c)};
// a slab piece between x0 x1 at the top that falls at beat bf
function slabs(b,t,x0,x1,bf,o={}){const n=Math.round((x1-x0)/1.02),d=(x1-x0)/n;for(let i=0;i<n;i++){const x=x0+(i+.5)*d;if(Math.abs(x-cam.position.x)>13)continue;for(let j=0;j<3;j++){const z=-1.55+j*1.15,a=(b-bf(x)-.10*hash(i*3+j))*BT;const c=ST.map(q=>q*(.55+.25*hash(i*7+j)));let p=[x,TY-SL/2,z],r=0;if(a>0){const v=(hash(i*5+j)-.5)*2;p=[x+v*a*1.5,p[1]-5.2*a*a+(o.up||0)*a,z+(j-1)*a*1.3+.4*v*a];r=v*a*4;if(x>111&&x<117){}else if(p[1]<.25+.2*hash(i+j)){p[1]=.18+.22*hash(i+j);r=v*1.3}}if(p[1]<-9)continue;block(p,[d*.5,SL/2,.60],r,c,[.3*(j-1),.1,1])}
  const a=(b-bf(x))*BT;if(i%2==0&&a>0){chips(10,[x,TY-.3,.3],a,i,3.2,[.17,.17,.30],1.0,.045,.10);puff(3,[x,TY-.5,.5],a,i,.9,.34,1.1,1.0);if(a>.75)puff(3,[x,.2,.6],a-.75,i+3,1.0,.30,1.0,1.0)}
  if(a<=0)E.boxes.add([x,TY-.07,1.27],[d*.5,0,0],[0,.028,0],.02,[.62,.44,.16])}}
// rubble explosion out of a wall at p, dir
function wallBurst(p,bi,t,n,dir=[1,0,0],k=1,sd=0){const a=t-Tb(bi);if(a<0||a>2.6)return;for(let i=0;i<n;i++){const h=hash(i*1.9+sd),q=hash(i*3.7+sd),w=hash(i*5.3+sd);const v=[dir[0]*(4+10*h)*k+(q-.5)*5,(q*1.25-.15)*8*k+dir[1]*6,dir[2]*(4+8*h)+(w-.5)*7];let y=p[1]+(hash(i*7+sd)-.5)*4.5+v[1]*a-7*a*a;const RR=p[0]>117?2.6+6.2*hash(i*8.3+sd):99;const x=p[0]+(hash(i)-.5)*.9+(v[0]>0?RR*(1-Math.exp(-v[0]*a*(1-.12*a)/RR)):v[0]*a),z=p[2]+(w-.5)*2.4+v[2]*a*.6;const s=(.10+.34*hash(i*9+sd)**2)*k;const fl=o_(x,p);if(y<s*.6&&fl&&z<(p[0]>117?1.8:1.3))y=s*.6;if(y<-8||cd([x,y,z])<4)continue;block([x,y,z],[s*1.3,s*.8,s*.9],a*(6*q-3)+i,ST.map(c=>c*(.6+.6*q)),[w-.5,h-.5,1])}
 puff(16,p,a,sd,2.6*k,.50,1.8,1.1);puff(10,[p[0]+2*dir[0],p[1]-1.5,p[2]],a-.08,sd+5,2.2*k,.42,1.9,1.1);burst(120,p,a,sd,11*k,1.3,8,1.1,.045);if(a<.5)light(p,FI(3*(1-a/.5)),.03)}
const o_=(x,p)=>!(x>GAP[0]&&x<GAP[1])&&!(x>HOLE[0]&&x<HOLE[1]);
// crescent blade on a chain : pivot, angle, length
function pend(pv,a,L,o={}){const d=[S(a),-C(a),0],e=[C(a),S(a),0];const c=add(pv,d,L);if(o.chain!==0){const n=Math.round(L/.2);for(let i=0;i<n-2;i++){const q=add(pv,d,i*.2);caps.add(add(q,i%2?[0,0,.03]:e.map(x=>x*.03)),add(add(q,d,.17),i%2?[0,0,.03]:e.map(x=>x*.03)),.022,.022,[.34,.36,.46],.03);caps.add(add(q,i%2?[0,0,-.03]:e.map(x=>-x*.03)),add(add(q,d,.17),i%2?[0,0,-.03]:e.map(x=>-x*.03)),.022,.022,[.34,.36,.46],.03)}}
 blade(c,d,e);return c}
function blade(c,d,e,k=1){const z=[0,0,1];caps.add(add(c,d,-.50*k),add(c,d,-.02*k),.085*k,.13*k,[.15,.13,.17],.02);const N=16;for(const s of[-1,1]){const r=[[],[],[]];for(let i=0;i<=N;i++){const u=i/N*2-1,g=u*1.20;const P=(rad,off)=>add(add(add(c,e,S(g)*rad*k),d,(C(g)*rad-.55)*k),z,s*off);r[0].push(P(.62+.45*Math.abs(u)**2,.03));r[1].push(P(.96+.16*Math.abs(u)**3,.055));r[2].push(P(1.20,.002))}if(s>0)r.reverse();E.cloth.grid(s>0?r.slice(1,3):r.slice(0,2),[.20,.21,.30],.05);E.cloth.grid(s>0?r.slice(0,2):r.slice(1,3),[.62,.68,.86],.26)}for(const u of[-.55,0,.55])caps.add(add(add(c,e,S(u)*.75*k),d,(C(u)*.75-.55)*k).map((x,i)=>i==2?.05:x),add(add(c,e,S(u)*.75*k),d,(C(u)*.75-.55)*k).map((x,i)=>i==2?.07:x),.05,.04,[.55,.38,.14],.05)}
// iron bars. y = height of the lower edge
function grate(x,y,H,t,hot=0){const c=[.13,.13,.18].map((v,i)=>v+hot*[1.0,.22,.03][i]);for(let i=0;i<8;i++){const z=-1.6+i*.38;caps.add([x,y+.16,z],[x,y+H,z],.050,.050,c,hot*.5);caps.add([x,y+.16,z],[x,y-.02,z],.05,.006,c,hot*.5)}for(let j=0;j<5;j++)caps.add([x+.05,y+.4+j*.55,-1.65],[x+.05,y+.4+j*.55,1.1],.042,.042,c,hot*.5);}
// stone leaf of the last gate : lower edge at x,y0, tilt a outwards, glow = lit hand prints
function stoneDoor(x,y0,a,glow,n7=7){const d=[S(a),C(a),0],e=[C(a),-S(a),0],o=[x,y0,0];const at=(u,v,z)=>add(add(add(o,d,u),e,v),[0,0,z]);for(let j=0;j<3;j++)for(let i=0;i<3;i++)E.boxes.add(at(.46+i*.90,.22,-1.25+j*.98),[0,0,.48],d.map(q=>q*.44),.22,[.27,.26,.42].map(c=>c*(.8+.3*hash(i*3+j))));for(const u of[.12,1.36,2.62])caps.add(at(u,-.02,-1.7),at(u,-.02,1.2),.06,.06,[.45,.31,.12],.06);for(let i=0;i<7;i++){const q=at(.62+.30*i,-.05,[-.9,.5,-.3,.9,-.7,.3,.0][i]);const on=i<glow?1:.10;caps.add(q,q,.13,.13,[1.1*on+.06,.72*on+.06,.18*on+.1],.25+.75*on);if(on==1)E.glows.add(add(q,[-.15,0,0]),.85,[hash(i),0,1.0,1.5])}}
// live floor over the pit
function pitFloor(b,t,bf){for(let i=0;i<4;i++)for(let j=0;j<3;j++){const a=(b-bf-.12*hash(i*3+j))*BT;const x=HOLE[0]+.475+i*.95,z=-1.4+j*1.05;let p=[x,-.18,z],r=0;if(a>0){p=[x,-.18-5*a*a,z];r=(hash(i+j*3)-.5)*6*a}if(p[1]<-12)continue;block(p,[.475,.18,.525],r,[.21,.20,.37].map(c=>c*.42*(.8+.3*hash(i*5+j))))}}
const fireJ=(a,d,L,t,k,w=1,n=60)=>jet(a,d,L,t,k,w,n);
function bed(x0,x1,y,t,k=1,n=26,z0=-1.5,z1=1.0){for(let i=0;i<n;i++){const x=mix(x0,x1,hash(i*1.7)),z=mix(z0,z1,hash(i*2.9));E.flames.add([x,y+.2*S(t*3+i),z],(1.5+1.9*hash(i*3.3))*k,[i*1.37,.1*S(t+i),.85,0]);if(i%3==0)E.glows.add([x,y+1,z],3.2*k,[hash(i),0,.34,1.5])}}
