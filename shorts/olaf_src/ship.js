let NOMAST=false,NOROPE=false;
// ---------- longship, bow to +x, keel at y=0
const LH=8.2;function hullGeo(det,rom){const w=new WB();const st=det?16:9,sk=det?8:4;const hw=u=>1.75*Math.pow(Math.max(0,1-Math.pow(Math.abs(u),2.5)),.8)+.05,sh=u=>1.85+2.0*Math.pow(Math.abs(u),3.4),kr=u=>1.5*Math.pow(Math.abs(u),5);
 const P=(u,v,s)=>{const kk=kr(u),d=sh(u);return[u*LH+Math.sign(u)*v*.7*Math.abs(u)**4,kk+(d-kk)*v,s*(hw(u)*Math.pow(v,.5)+(v>0&&v<1?.0:.0))]};
 for(const s of[-1,1])for(let j=0;j<sk;j++){const c=.75+.5*hash(j*3.1+s);const k=j==sk-1?[.24,.13,.05]:[.140*c,.080*c,.046*c];for(let i=0;i<st;i++){const u0=-1+2*i/st,u1=-1+2*(i+1)/st;const o=q=>[q[0],q[1],q[2]+s*.045];w.q(P(u0,j/sk,s),P(u1,j/sk,s),o(P(u1,(j+1)/sk,s)),o(P(u0,(j+1)/sk,s)),k,1.1,hash(j*7+Math.floor(i/3)*3+s))}}
 for(let i=0;i<st;i++){const u0=-1+2*i/st,u1=-1+2*(i+1)/st;const f=(u,s)=>[u*LH,deck0(u*LH),s*hw(u)*.93];w.q(f(u0,-1),f(u1,-1),f(u1,1),f(u0,1),[.15,.10,.065],1.1,i*.37);for(const s of[-1,1])w.log(P(u0,1,s),P(u1,1,s),.07,[.26,.15,.06])}
 w.beam([-6.6,.02,0],[6.6,.02,0],.12,.16,[.10,.06,.04]);const k=[.21,.115,.05];
 const chain=(a,r0,r1)=>{for(let i=0;i<a.length-1;i++){const q=i/(a.length-1);w.log(a[i],a[i+1],mix(r0,r1,q),k)}};
 if(rom){chain([[7.2,.9,0],[8.1,1.9,0],[8.5,2.6,0]],.22,.20)}else{
 chain([[7.2,.9,0],[8.4,2.3,0],[9.1,3.9,0],[9.15,5.1,0],[9.0,5.9,0],[9.25,6.6,0]],.24,.21);
 // dragon head
 w.beam([8.95,6.55,0],[10.35,6.62,0],.25,.19,[.26,.14,.055]);w.beam([9.2,6.20,0],[10.15,6.02,0],.19,.075,[.24,.12,.05]);w.beam([9.95,6.78,0],[10.42,6.72,0],.19,.10,[.30,.17,.06]);
 for(const s of[-1,1]){w.log([9.05,6.72,s*.16],[8.45,7.35,s*.30],.075,[.34,.24,.10]);w.log([8.45,7.35,s*.30],[8.55,7.75,s*.30],.045,[.38,.28,.12]);w.log([9.55,6.80,s*.20],[9.75,6.80,s*.22],.085,[.75,.45,.08]);for(let i=0;i<4;i++)w.log([9.55+i*.24,6.42,s*.17],[9.57+i*.24,6.22,s*.17],.030,[.62,.58,.48])}
 for(let i=0;i<6;i++)w.beam([8.98-.02*i,6.5-.42*i,0],[8.62-.02*i,6.72-.42*i,0],.05,.05,[.42,.05,.03]);
 }
 chain([[-7.2,.9,0],[-8.4,2.3,0],[-9.1,3.9,0],[-9.2,5.2,0],[-8.9,6.0,0],[-8.4,6.2,0],[-8.1,5.8,0],[-8.3,5.5,0]],.22,.10);
 if(!NOMAST){w.log([0,.9,0],[0,9.6,0],.15,[.17,.11,.07]);w.log([.22,8.5,-3.7],[.22,8.5,3.7],.095,[.17,.11,.07])}
 if(det&&!NOMAST&&!NOROPE)for(const[a,b]of[[[0,9.5,0],[8.6,3.6,0]],[[0,9.5,0],[-8.4,3.2,0]],[[0,8.9,0],[-1.8,1.9,1.7]],[[0,8.9,0],[-1.8,1.9,-1.7]],[[.2,8.5,3.6],[-4.6,2.0,1.6]],[[.2,8.5,-3.6],[-4.6,2.0,-1.6]]])w.log(a,b,.022,[.26,.2,.12]);
 const SK=[[.30,.030,.025],[.42,.36,.24],[.05,.09,.16],[.34,.20,.04]];for(const s of[-1,1])for(let i=0;i<11;i++){const u=-.66+i*.132,q=P(u,1,s),c=[q[0],q[1]-.12,q[2]+s*.13],n=det?12:7,r=.50;for(let j=0;j<n;j++){const a=j/n*PI2,b=(j+1)/n*PI2;const kk=SK[(i+(s>0?0:2)+(j<n/2?0:1))%4];const p=(a,r)=>[c[0]+C(a)*r,c[1]+S(a)*r,c[2]];w.q([c[0],c[1],c[2]+s*.05],p(a,r),p(b,r),[c[0],c[1],c[2]+s*.05],kk,.4,.3+j*.01)}w.log([c[0],c[1],c[2]+s*.03],[c[0],c[1],c[2]+s*.12],.10,[.30,.30,.32])}
 return w.mesh().geometry}
const deck0=x=>.95+1.7*Math.pow(Math.abs(x)/LH,3.4),deck=deck0;
function sailGeo(det,rom){const s=new SB();const nr=det?14:7,nc=det?14:7;const P=(i,j)=>{const u=i/nr*2-1,v=j/nc;const b=S(v*PI*.92+.1)*(1-u*u*.55)*1.5;return[.35+b,8.42-v*5.4,u*(3.45-.25*S(v*PI))]};
 for(let i=0;i<nr;i++)for(let j=0;j<nc;j++){const k=(i%(nr/7*2|0||2))<(nr/7|0||1)?(rom?[.44,.40,.33]:[.34,.030,.026]):(rom?[.50,.46,.38]:[.50,.44,.34]);s.tri(P(i,j),P(i+1,j),P(i+1,j+1),k);s.tri(P(i,j),P(i+1,j+1),P(i,j+1),k)}return s.mesh().geometry}
const _q=new T3.Matrix4();function mkShip(det){const g=mkShip['g'+det]||(mkShip['g'+det]=hullGeo(det)),sg=mkShip['s'+det]||(mkShip['s'+det]=sailGeo(det));const m=new T3.Mesh(g,E.woodProp),sail=new T3.Mesh(sg,PM);for(const o of[m,sail]){o.userData.sh=E.propSh;o.frustumCulled=false;o.visible=false;o.matrixAutoUpdate=false;scene.add(o)}const s={m,sail,det};ships.push(s);return s}
const ship=(i,c,yaw=0,pitch=0,roll=0,o={})=>{const s=ships[i];const F=[C(yaw)*C(pitch),S(pitch),-S(yaw)*C(pitch)];let R=[S(yaw),0,C(yaw)];let U_=cross(R,F);if(roll){const cr=C(roll),sr=S(roll);const U2=add(U_.map(x=>x*cr),R,sr),R2=add(R.map(x=>x*cr),U_,-sr);U_=U2;R=R2}
if(o.sc){U_=U_.map(x=>x*o.sc);R=R.map(x=>x*o.sc);for(let i=0;i<3;i++)F[i]*=o.sc}const Bn={F:F.map(x=>x/(o.sc||1)),U:U_.map(x=>x/(o.sc||1)),R:R.map(x=>x/(o.sc||1))};
 _q.set(F[0],U_[0],R[0],c[0],F[1],U_[1],R[1],c[1],F[2],U_[2],R[2],c[2],0,0,0,1);for(const m of[s.m,s.sail]){m.matrix.copy(_q);m.matrixWorld.copy(_q);m.visible=true}if(o.nosail)s.sail.visible=false;
 const g=p=>add(add(add(c,F,p[0]),U_,p[1]),R,p[2]);return{g,F,U:U_,R,c,B:Bn,det:s.det,sl:!o.nosail}};
// a ship riding the waves
const floatS=(i,x,z,t,o={})=>{const y=o.yaw||0,f=[C(y),-S(y)];const h=q=>seaH(x+f[0]*q,z+f[1]*q,t);const a=h(6),b=h(-6),m=h(0);const r=(seaH(x-f[1]*2,z+f[0]*2,t)-seaH(x+f[1]*2,z-f[0]*2,t))*.18;return ship(i,[x,WL-.75+(a+b+m*2)/4+(o.dy||0),z],y,Math.atan2(a-b,12)*1.1+(o.p||0),r+(o.r||0),o)};
function oars(s,t,ph,n=8,Q=E.capsL,amp=1){for(const sd of[-1,1])for(let i=0;i<n;i++){const x=-3.9+i*1.1,a=t*4.4+ph,sw=S(a)*.5*amp,li=C(a)*.26*amp;const h=[x,1.95,sd*1.55];const d=nrm([sw,-.42+li,sd]);const A=s.g(add(h,d,-1.0)),B=s.g(add(h,d,4.0));Q.add(A,B,.040,.032,[.21,.13,.07]);Q.add(B,s.g(add(h,d,4.8)),.055,.095,[.21,.13,.07])}}
function crew(s,t,n,o={}){for(let i=0;i<n;i++){const x=-4.4+(i>>1)*1.1+.2*hash(i),z=(i%2?1:-1)*(.62+.3*hash(i+3));const a=S(t*4.4);const p=s.g([x,deck(x),z]);const D=cd(p);if(D<(o.near||2.2)||blk(p)||(o.skip&&o.skip(p,x,z)))continue;if(D>32&&!o.full){const h=s.g([x,deck(x)+1.35,z]);capsL.add(s.g([x,deck(x)+.4,z]),h,.18,.10,ROBE);capsL.add(h,add(h,[0,.25,0]),.16,.12,[.45,.48,.55]);continue}if(o.up&&hash(i*3)<o.up)(o.v?viking:saxon)({i,p,B:s.B,hip:.86,lean:.05,fL:[.15,0,-.14],fR:[-.15,0,.14],hL:[.3,1.05,-.2],hR:[.05+.1*S(t*9+i),1.75,.22],lod:D>9,wp:o.v&&i%2?'axe':i%2?'sword':'spear'},t);else (o.v?viking:saxon)({i,p,B:s.B,hip:.62,lean:.12+.30*a,fL:[.32,0,-.12],fR:[.12,0,.12],hL:[.42+.2*a,.95,-.12],hR:[.42+.2*a,.95,.16],lod:D>9,wp:null},t)}}
const shipTorch=(s,t,sd,k=1)=>{for(const[x,z]of[[-6.4,0],[6.6,.0]]){const a=s.g([x,deck(x),z]);if(cd(a)<3.4)continue;const b=s.g([x,deck(x)+1.6,z]);E.caps.add(a,b,.03,.03,WOOD);E.flames.add(b,.40,[sd+x,-.35,k,0]);E.glows.add(b,1.5,[hash(sd+x),0,.55*k,1.6])}};
