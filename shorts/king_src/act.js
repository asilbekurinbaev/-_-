// ================= people
const PX=PI/2; // everybody runs to +x
const Q_={fL:[.14,0,-.1],fR:[-.12,0,.1],hL:[.06,.82,-.2],hR:[.08,.82,.2],hip:.86,lean:.03,hf:0,look:0,tw:0};
const PO={idle:{},
 brace:{fL:[.44,0,-.12],fR:[-.40,0,.12],hip:.64,lean:.22,hL:[.44,1.05,-.1],hR:[.40,1.0,.1]},
 duck:{fL:[.26,0,-.12],fR:[-.22,0,.12],hip:.40,lean:.62,hL:[.34,1.08,-.14],hR:[.28,1.12,.14],look:.1},
 push:{fL:[.08,0,-.12],fR:[-.66,0,.12],hip:.66,lean:.72,hL:[.80,1.16,-.16],hR:[.80,1.02,.16],look:.2},
 pushB:{fL:[-.05,0,-.12],fR:[-.78,0,.12],hip:.58,lean:.92,hL:[.86,.98,-.16],hR:[.86,.86,.16],look:.2},
 up:{fL:[.20,0,-.12],fR:[-.20,0,.12],hip:.84,lean:-.05,hL:[.05,1.95,-.16],hR:[.05,1.95,.16]},
 upB:{fL:[.30,0,-.14],fR:[-.26,0,.14],hip:.58,lean:.05,hL:[.05,1.52,-.20],hR:[.05,1.52,.20]},
 wind:{fL:[.30,0,-.12],fR:[-.42,0,.12],hip:.72,lean:-.45,hL:[-.35,1.80,-.18],hR:[-.35,1.80,.18]},
 throw:{fL:[.56,0,-.12],fR:[-.40,0,.12],hip:.72,lean:.60,hL:[.86,1.25,-.16],hR:[.90,1.20,.16]},
 shove:{fL:[.46,0,-.12],fR:[-.36,0,.12],hip:.76,lean:.34,hL:[.76,1.30,-.10],hR:[.76,1.24,.10]},
 cross:{fL:[.14,0,-.12],fR:[-.14,0,.12],hL:[.24,1.10,.10],hR:[.26,1.16,-.10],lean:-.06},
 point:{fL:[.18,0,-.1],fR:[-.18,0,.1],hR:[.62,1.48,.10],lean:.06},
 lie:{fL:[-.78,0,-.1],fR:[-.70,0,.1],hip:.12,hf:0,lean:1.42,hL:[.95,.10,-.16],hR:[.90,.06,.2],look:.6},
 reach:{fL:[-.74,0,-.1],fR:[-.50,0,.16],hip:.16,hf:0,lean:1.12,hL:[.35,.05,-.2],hR:[.96,.92,.10],look:.5},
 kneel:{fL:[.34,0,-.1],fR:[-.40,.04,.1],hip:.44,lean:.40,hL:[.48,.46,-.14],hR:[.46,.42,.14]},
 kick:{fL:[.02,0,-.1],fR:[.86,.46,.06],hip:.88,hf:-.08,lean:-.36,hL:[-.10,1.1,-.34],hR:[.05,1.1,.34]},
 heave:{fL:[.36,0,-.12],fR:[-.16,0,.12],hip:.58,lean:-.62,hL:[.34,.98,-.10],hR:[.30,.92,.10],look:-.2},
 hang:{fL:[.10,-.10,-.1],fR:[-.10,-.04,.1],hip:.90,hL:[.05,1.96,-.06],hR:[.05,1.96,.08],look:-.3},
 slam:{fL:[.30,0,-.1],fR:[-.30,0,.1],hip:.82,lean:.12,hL:[.52,1.50,-.14],hR:[.52,1.30,.14]},
 leap:{fL:[.62,.55,-.08],fR:[-.60,.50,.08],hip:1.0,lean:.28,hL:[.40,1.72,-.25],hR:[-.30,1.5,.3]},
 wall:{fL:[.40,0,-.1],fR:[-.38,0,.1],hip:.60,lean:.30,hL:[.46,1.06,0],hR:[.34,.92,.16]},
 limp:{fL:[.22,0,-.1],fR:[-.24,.02,.1],hip:.76,lean:.40,hL:[.20,.72,-.1],hR:[.24,.70,.16]},
 carry:{fL:[.2,0,-.1],fR:[-.2,0,.1],hip:.76,lean:.42,hL:[.20,1.30,-.24],hR:[.20,1.30,.24]},
 slash:{fL:[.60,0,-.12],fR:[-.46,0,.12],hip:.60,lean:.62,hL:[.3,.9,-.3],hR:[.60,.55,.30]},
 rise:{fL:[.34,0,-.12],fR:[-.36,0,.12],hip:.78,lean:-.15,hL:[.1,1.2,-.3],hR:[-.12,1.90,.22]}};
for(const k in PO)PO[k]={...Q_,...PO[k]};
const mixPo=(a,b,k)=>{const r={};for(const q in Q_)r[q]=Array.isArray(Q_[q])?mix3(a[q]??Q_[q],b[q]??Q_[q],k):mix(a[q]??Q_[q],b[q]??Q_[q],k);return r};
// run : phase follows the ground that is covered
const runAt=(x,sd=0,k=1)=>({...Q_,...runPose(x/2.5+sd,k)});const walkAt=(x,sd=0)=>({...Q_,...walkPose(x/1.35+sd,1)});
// track [[beat,x,pose|'run'|'walk',ease]]   x linear on runs, smooth otherwise
const TK=ks=>b=>{let i=0;while(i<ks.length-2&&b>=ks[i+1][0])i++;const A=ks[i],B=ks[i+1]||A;const u=cl((b-A[0])/Math.max(1e-4,B[0]-A[0]));return{A,B,u,i,x:mix(A[1],B[1],B[3]===1?u*u:B[3]===2?1-(1-u)**2:B[3]===3?u*u*(3-2*u):u)}};
const poseT=(f,b,sd=0)=>{const q=f(b),nm=(K,x)=>K=='run'?runAt(x,sd):K=='walk'?walkAt(x,sd):PO[K];const moving=q.A[2]=='run'||q.A[2]=='walk';const a=nm(q.A[2],q.x),c=nm(q.B[2],q.x);const w=moving?ss(.82,1,q.u):q.B[2]=='run'?ss(0,.25,q.u):ss(.0,Math.min(1,.55/Math.max(.1,q.B[0]-q.A[0])),q.u);return{...mixPo(a,c,w),x:q.x}};
// ---------- the two leaders
const KT=TK([[-4,-9.66,'run'],[0,1.2,'run'],[5.6,16.4,'run'],[6.3,16.9,'brace'],[12,16.9,'brace'],[12.4,17.3,'run'],[14,21.5,'shove'],[14.9,23.6,'shove',2],[15.4,24.2,'run'],[18,32.4,'run'],[18.7,33.2,'duck'],[19,33.4,'leap'],[20.7,41.0,'duck'],[21.4,41.5,'heave',2],[27.2,41.4,'heave'],[27.75,40.75,'lie',1],[28.9,40.75,'lie'],[30,41.3,'heave'],[30.6,41.6,'run'],[33.4,48.1,'run'],[34.6,48.9,'brace'],[35.8,49.3,'up'],[36.1,49.15,'upB'],[40.9,49.3,'upB'],[41.4,49.5,'rise'],[42,50.2,'slash',1],[43,50.6,'idle'],[43.3,50.8,'run'],[46,57.4,'run'],[46.6,58.4,'idle',2],[47.6,58.3,'idle'],[48.9,56.6,'kneel',3],[51.2,56.6,'kneel'],[52.4,57.0,'carry'],[52.6,57.1,'walk'],[56,62.6,'run'],[65,96.4,'run'],[65.8,98.2,'up',2],[66.05,98.3,'upB'],[69.9,98.4,'upB'],[70.35,98.9,'leap'],[70.9,101.2,'lie',2],[71.9,101.4,'kneel'],[72.3,101.7,'run'],[75.4,115.9,'run'],[75.9,116.9,'push'],[76,116.9,'pushB'],[84,119.0,'pushB'],[84.6,119.6,'run'],[85.9,121.5,'idle',2],[86.3,121.3,'run'],[87.45,117.3,'leap',0],[88,116.85,'lie',2],[90.2,116.9,'lie'],[91.4,117.6,'heave'],[91.9,118.0,'run'],[94.3,131.4,'run'],[95,132.2,'idle',2],[95.5,131.9,'wall'],[101,131.7,'wall'],[101.6,132.6,'duck'],[101.9,133.4,'duck'],[120,133.4,'duck']]);
const TT=TK([[-4,-8.93,'run'],[0,1.5,'run'],[5.6,16.1,'run'],[6.2,16.6,'brace'],[6.9,16.6,'up'],[11.8,16.6,'up'],[12.5,16.4,'wind'],[13,16.9,'throw',1],[13.6,17.1,'throw'],[14,17.5,'run'],[18,31.6,'run'],[18.4,32.0,'shove'],[19.3,32.0,'up'],[19.7,31.8,'wind'],[20,32.2,'throw',1],[20.9,32.2,'cross'],[21.5,32.5,'run'],[24.6,42.2,'run'],[25.2,42.8,'cross',2],[30,42.9,'cross'],[30.4,43.2,'run'],[33.2,46.2,'run'],[34.2,46.5,'point'],[34.7,46.3,'wind'],[35.1,46.7,'shove',1],[36.6,46.7,'shove'],[37.4,46.7,'cross'],[38.2,46.9,'run'],[41,57.5,'run'],[42.1,60.6,'idle',2],[43,60.5,'idle'],[46,60.0,'idle'],[46.8,60.0,'cross'],[48.6,60.0,'cross'],[49.5,59.9,'kick',1],[50.2,60.1,'idle'],[50.5,60.2,'walk'],[56,65.0,'run'],[64.4,97.3,'run'],[65.3,100.9,'idle',2],[65.7,101.0,'up'],[66,101.0,'duck',1],[67,101.2,'cross'],[69.5,101.3,'cross'],[70,101.6,'walk'],[72,103.4,'run'],[75.3,115.9,'run'],[75.8,116.75,'push'],[85.6,116.9,'push'],[86.2,116.2,'idle'],[87,115.0,'idle'],[120,115,'idle']]);
// hitting the last door alone : pushes that go nowhere
const TYh=b=>TY; 
const LX=b=>mix(KT(b).x,TT(b).x,.5);
const CH=b=>ss(56.5,58,b)*(1-ss(63.5,65,b));
// followers keep the leader's road, later and further back
const folX=(f,b,i,gap=.92,dl=.10)=>f(b-dl*(1-.5*CH(b))*(i+1)).x-gap*(1-.38*CH(b))*(i+1)+.18*S(b*.7+i*2);
const spd=(f,b)=>(f(b+.05)-f(b-.05))/.1;
const folPose=(f,b,i)=>{const v=spd(q=>f(q),b);const k=ss(.5,2.2,Math.abs(v));const st={...Q_,hip:.85+.012*S(b*PI+i),hL:[.10,.84,-.2],hR:[.12,.84,.2]};return mixPo(st,runAt(f(b),hash(i)*.9),k)};
// ---------- draws
const ZM=i=>[-.55,.45,-.15,.62,-.72,.20][i%6];
const pu=(p,ps,o)=>({p,yaw:PX,...ps,...o});
function white(p,ps,i,t,o={}){if(cd(p)<3)return null;const w=stick(pu(p,ps,{col:WHITE,em:.20,s:.96+.07*hash(i*3.3),...o}));if(o.sb){const c=add(add(w.ch,w.F,-.15),w.U,-.06);shield(c,{F:w.F.map(x=>-x),R:w.R,U:w.U},.30,SC[i%5]);caps.add(add(c,w.F,-.02),add(c,w.F,-.07),.08,.03,[.45,.47,.55],.05)}return w}
const bigShield=(c,F,r=.62)=>{const B={F,R:[0,0,1],U:nrm([-F[1],F[0],0])};B.R=nrm(cross(B.U,F));shield(c,B,r,[.10,.13,.34]);for(let i=0;i<18;i++){const a=i/18*PI2,b=(i+1)/18*PI2,P=a=>add(add(c,B.R,C(a)*r),B.U,S(a)*r);caps.add(P(a),P(b),.040,.040,GOLD,.14)}caps.add(add(c,F,.02),add(c,F,.10),.15,.07,GOLD,.14)};
function kingW(p,ps,b,t,o={}){const w=stick(pu(p,ps,{col:WHITE,em:.26,s:1.10,...o}));if(o.carry!==1&&o.sh!==0){if(o.shp)bigShield(o.shp[0],o.shp[1],o.shp[2]);else{const c=add(add(w.ch,w.F,-.20),w.U,-.08);bigShield(c,w.F.map(x=>-x),.44)}}
 if(o.sw){const d=o.sw,e=nrm(cross([0,0,1],d));kilij(w.h[1],d,e.map(x=>x*(o.se||1)),1.25)}else{const a=add(w.hip,w.R,-.13);caps.add(add(a,[.10,.10,0]),add(a,[-.62,-.38,0]),.030,.012,[.45,.50,.62],.12);caps.add(add(a,[.10,.10,0]),add(a,[.22,.18,0]),.03,.03,GOLD,.1)}
 return w}
function kingScarf(at,t,o={}){scarf(at,t,o.wind||[-1,.14,.25],{seed:1.3,L:2.1,lag:.20,floor:o.floor??-99,...o})}
function tyrW(p,ps,b,t,o={}){const w=stick(pu(p,ps,{col:[.34,.35,.42],face:[.40,.41,.49],em:.05,s:1.16,...o}));if(o.crown!==0)crownOf(w);if(o.cape!==0)cape(w,[.40,.022,.030],t,o.wind||[-.62,.10,.12]);return w}
const ARC=(p,i,t,draw,o={})=>{const w=saxon({p,yaw:-PX,i,lod:0,hip:.82,lean:-.04,fL:[.30,0,-.14],fR:[-.26,0,.14],hL:[.60,1.42,0],hR:[mix(.46,.02,draw),1.44,.03],wp:null,...o});const h=w.h[0];bow(h,w.F,w.U,draw);return w};
const tumble=(p0,v,t0,t,sd,o={})=>{const a=t-t0;const g=o.g||10;let p=[p0[0]+v[0]*a,p0[1]+v[1]*a-.5*g*a*a,p0[2]+v[2]*a];const fl=o.fl;if(fl!=null&&p[1]<fl+.1&&a>.2){p[1]=fl+.1}const r=(o.r??5)*a;const B=spinB(basis(PX),[0,0,1],-r);const f=t*13+sd;return[p,{B,com:1,hip:.95,hf:0,lean:.1,fL:[.42*S(f*.7),.22,-.2],fR:[-.4*S(f*.7+1),.18,.2],hL:[.45*S(f),1.55+.2*C(f),-.45],hR:[-.35*C(f*.9),1.55,.45]}]};
