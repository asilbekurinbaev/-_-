// ================= SHORT 3 : off the cliff (Vesuvius, 73 BC)
const BOT=-34;const hT=(x,z)=>{if(WM=='Y')return 0;const n=fbm(z*.16+3,7,3)-.45,m=fbm(x*.09+3,z*.09+7,3)-.45;const e=3.2*n;const s=cl((x-e)/2.6);const top=m*1.6*ss(3,12,Math.hypot(x+3,z))+ss(-14,-60,x)*10+ss(18,70,Math.abs(z))*6;const bot=BOT+m*1.2*ss(26,8,x)+2.5*ss(10,3,x)+ss(75,150,x)*26+ss(55,120,Math.abs(z))*(16+12*fbm(x*.03,z*.03,3));return mix(top,bot,Math.pow(s,.85))};
const faceX=(y,z)=>{let a=-4,b=8;for(let i=0;i<18;i++){const m=(a+b)/2;if(hT(m,z)>y)a=m;else b=m}return b};
const CC=[34,0];
const tent=(cb,x,y,z,r,s=1,k=[.17,.085,.05])=>{const c=C(r),q=S(r);const P=(a,b,e)=>[x+(a*c-e*q)*s,y+b*s,z+(a*q+e*c)*s];cb.quad(P(-1.3,0,-1.7),P(-1.3,0,1.7),P(0,1.75,1.7),P(0,1.75,-1.7),k);cb.quad(P(1.3,0,-1.7),P(1.3,0,1.7),P(0,1.75,1.7),P(0,1.75,-1.7),k.map(v=>v*.85));cb.tri(P(-1.3,0,-1.7),P(1.3,0,-1.7),P(0,1.75,-1.7),k.map(v=>v*.6));cb.tri(P(-1.3,0,1.7),P(1.3,0,1.7),P(0,1.75,1.7),k.map(v=>v*.6));cb.log(P(0,0,1.75),P(0,2.0,1.75),.05,[.15,.10,.06]);cb.log(P(0,0,-1.75),P(0,2.0,-1.75),.05,[.15,.10,.06])};
const TP=[];for(let i=0;i<150;i++){const r=i%15-7,q=(i/15|0)-3;if(Math.abs(r)<1)continue;const x=CC[0]+q*5.6+.5*hash(i),z=r*5.0+.5*hash(i*3);if(Math.hypot(x-CC[0],z)<8)continue;if(x>36&&x<55&&z>2&&z<12)continue;TP.push([x,z,.12*(hash(i*7)-.5)])}
function build(){const g=new T3.Group();g.add(E.terrain(hT,-8,10,-60,60,90,300,0));g.add(E.terrain((x,z)=>x>-7&&x<9?hT(x,z)-.6:hT(x,z),-150,170,-150,150,260,220,0));const sb=new SB();const rc=[.115,.115,.130];for(let i=0;i<620;i++){const z=(hash(i*1.3)-.5)*70,y=-1.5-hash(i*2.7)*30,x=faceX(y,z);sb.rock([x-.35,y,z],.35+1.5*hash(i*3.1)**2*(Math.abs(z)<3?.35:1),i,rc.map(c=>c*(.7+.5*hash(i*5))))}
 scatter(sb,3500,-22,-.6,-22,22,hT,{rk:1.1,skip:(x,z)=>Math.abs(z)<2.2&&x>-5});scatter(sb,5000,8,70,-40,40,hT,{rk:1.1,skip:(x,z)=>Math.hypot(x-CC[0],z)<5});for(const[x,z,r]of TP)if(!(x>17&&x<30&&Math.abs(z)<9))tent(sb,x,hT(x,z),z,r);
 // a dead olive tree at the edge
 {const b=[-3.2,hT(-3.2,-1.6)-.2,-1.6];const k=[.13,.095,.07];const br=(a,d,L,r,n)=>{const e=add(a,nrm(d),L);sb.log(a,e,r,k,.1);if(n>0)for(let i=0;i<3;i++)br(e,add(d,[hash(n*7+i+L*9)-.5,hash(n*3+i*5+L)*.7-.15,hash(n*5+i*2+L*4)-.5],1.6),L*.68,r*.62,n-1)};br(b,[.25,1,.1],1.5,.20,3)}
 // palisade round the camp
 for(let i=0;i<130;i++){const a=i/130*PI2;const x=CC[0]+3+C(a)*33,z=S(a)*40;if(Math.abs(z)<3&&x>50)continue;const y=hT(x,z);sb.log([x,y-.3,z],[x,y+2.1+.3*hash(i),z],.13,[.14,.09,.055],.4)}
 g.add(sb.mesh());scene.add(g);sets.W=g;
 {const g=new T3.Group(),c=new SB();c.quad([-40,0,-40],[-40,0,40],[40,0,40],[40,0,-40],[.17,.15,.14]);for(let i=0;i<900;i++){const x=(hash(i)-.5)*26,z=(hash(i*3)-.5)*26;c.rock([x,-.02,z],.04+.10*hash(i*5)**3,i,[.16,.15,.15])}box(c,-2.4,2.4,3.7,6.2,-11.3,-10.7,[.20,.18,.17]);for(const[a,b,d,e]of[[-11,-11,-2,-11],[2,-11,11,-11],[11,-11,11,11],[11,11,-11,11],[-11,11,-11,-11]])stoneWall(c,a,d,b,e,0,6.2,[.20,.18,.17],a+b,1.3,.62);for(let i=0;i<22;i++)for(const s of[-1,1]){box(c,-11+i,-10.45+i,6.2,6.8,s*11-.25,s*11+.25,[.20,.18,.17]);box(c,s*11-.25,s*11+.25,6.2,6.8,-11+i,-10.45+i,[.20,.18,.17])}g.add(c.mesh());scene.add(g);sets.Y=g}mkTrail()}
const VW=(k)=>{vis([k]);WM=k=='Y'?'Y':'A'};
const VIN=[.085,.105,.040];
function vine(P,n,r,o={}){let a=P(0);for(let i=1;i<=n;i++){const b=P(i/n);caps.add(a,b,r,r,i%2?VIN:[.13,.095,.05],.05);if(o.leaf!==0&&i%2){const d=[hash(i+r*99)-.5,.25,hash(i*3)-.5];caps.add(b,add(b,nrm(d),.15),.05,.008,[.07,.14,.045],.05)}a=b}}
// rope down the face at z ; from anchor to y1
const ropeAt=(z,y1,t=0,out=.12)=>u=>{const y=mix(hT(-2,z)+.25,y1,u);if(u<.03)return[mix(-2.6,faceX(-.5,z),u/.03),y+.2,z];return[faceX(Math.min(y,-.5),z)+out,y,z+.06*S(u*30+t*2)]};
// a man on a rope, feet on the rock. face -x
const climb=(p,t,k,o={})=>{const B=pitchB(basis(-PI/2),.50);const a=S(k*PI2);return{p,B,com:1,hip:.80,lean:.10,fL:[.52,.34+.14*a,-.14],fR:[.50,.24-.14*a,.14],hL:[.42,1.50+.10*a,-.05],hR:[.40,1.28-.10*a,.05],look:-.2,...o}};
// fellow slaves : bare headed, rags, kitchen knives
const slave=(p,yaw,i,t,pose,o={})=>{const D=cd(p);if(D<(o.near??1.6))return;const lod=D>10;const w=stick({p,yaw,lod,col:[.74,.74,.80],face:[.84,.84,.88],em:.08,tunic:[[.15,.11,.075],[.11,.10,.10],[.14,.085,.06]][i%3],robe:.20,s:.95+.12*hash(i),...pose});const Q=lod?capsL:caps;if(o.kn!==0){const h=w.h[1],d=o.kd||nrm(add(add([0,0,0],w.F,.5),w.U,.85));Q.add(h,add(h,d,.12),.02,.02,WOOD);Q.add(add(h,d,.12),add(h,d,.46),.035,.008,[.55,.60,.72],.12)}if(!lod&&i%2){const q=w.h[0];Q.add(add(q,w.F,-.02),add(q,w.F,.03),.05,.05,[.34,.36,.42])}return w};
const SKY3={fd:.0038,fire:[.09,.027,.006],hk:.14};
const campL=(t,n=70)=>{for(let i=0;i<n;i++){const[x,z]=TP[(i*2)%TP.length];const p=[x+2.2,hT(x+2.2,z)+.1,z+2.2];const D=cd(p);if(D<40)flame(p,.8,i,-.1);else E.glows.add(add(p,[0,.5,0]),2.1,[hash(i),0,1.9,1.8])}};
