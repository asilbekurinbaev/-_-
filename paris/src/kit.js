// ================= shared pieces of chapters 2-7
const prowP=s=>s.g([5.7,2.35,.0]);
// keeps the line of sight from the lens to the hero free of our own men
let CLEAR=null,CLR=1.5;const seg2=(p,a,c)=>{const vx=c[0]-a.x,vz=c[2]-a.z,wx=p[0]-a.x,wz=p[2]-a.z;const u=cl((vx*wx+vz*wz)/(vx*vx+vz*vz+1e-6));return Math.hypot(wx-vx*u,wz-vz*u)};
const man0=man;man=function(s,p,y,i,t,o){if(CLEAR&&seg2(p,cam.position,CLEAR)<CLR)return;return man0(s,p,y,i,t,o)};
const BX=(c,h,yaw,col)=>E.boxes.add(c,[C(yaw)*h[0],0,-S(yaw)*h[0]],[0,h[1],0],h[2],col);
const offs=(p,q)=>[add(p,q[0]),add(p,q[1]),q[2]];
const HW=x=>24+34*ss(5,60,x);
// a ship turned toward a bank and run up on it. s=+1 right bank (z+), -1 left bank
const landZ=(b,b0,bs,far=30)=>{const u=cl((b-b0)/(bs-b0));return b<bs?mix(-far,0,u):.7*(1-Math.exp(-(b-bs)*4))};
function beachS(id,x,s,bs,t,b,o={}){const v=o.v||9.5;const d=b<bs?-(bs-b)*BT*v:.7*(1-Math.exp(-(b-bs)*4));const z=s*(16.5+d);const k=ss(bs-.8,bs,b),e=b>bs?Math.exp(-(b-bs)*2.2):0;const h=q=>seaH(x,z+s*q,t);const y=mix(WL-.6+h(0),WL-.25+.4*e*S((b-bs)*15),k),p=mix(Math.atan2(h(6)-h(-6),12)+.05,.13-.14*e*C((b-bs)*13),k);const sh_=ship(id,[x,y,z],-s*PI/2,p,.05*S(t*2+id)*(1-k*.8));if(b<bs&&!o.lo)oars(sh_,t*1.4,id,8,E.caps);if(b<bs+.8&&!o.nocrew)crew(sh_,t*1.4,14,{up:b>bs-1?.9:.2});shipTorch(sh_,t,id*3+1);
 const T=Tb(bs);for(const q of[-1,1]){splash(x+q*1.6,z+s*6.4,T,2.0,t);splash(x+q*1.9,z+s*3.6,T+.05,1.6,t)}const q=[x,WL+1.4,s*24.5];chips(40,q,t-T,id*7,8,[.16,.14,.12],1.4,.04,.10);puff(6,q,t-T,id,1.7,.3,1.2,1.4);burst(40,q,t-T,id,7,1);
 if(b<bs)for(let i=0;i<7;i++){const u=nm(t*1.7+i/7);E.smoke.add([x+(i%2?1:-1)*(.7+2.4*u),WL+.5+1.5*u,z+s*(8.2-u*2)],.5+1.4*u,[hash(i+id),.40*(1-u),2.1,0])}return sh_}
// men who jump off the bow and run up the bank
function landing(t,b,x,s,bs,n=26,o={}){for(let i=0;i<n;i++){const b0=bs+.15+(i>>1)*.16,a=(b-b0)*BT,sd=i%2?1:-1;if(a<0)continue;const x0=x+sd*(1.2+.6*hash(i)),z0=s*(22.5+hash(i*3));const v=5+1.4*hash(i);if(a<.42){const e=[x0+sd*.6,hT(x0,s*26),s*26];const p=mix3([x+sd*.8,.4,s*22],e,a/.42);p[1]+=.7*4*a/.42*(1-a/.42);if(cd(p)>2.6)viking({p,yaw:s>0?0:PI,i,fL:[.4,.4,-.15],fR:[-.3,.35,.15],hip:.9,lean:.2,hL:[.4,1.4,-.2],hR:[-.05,1.8,.2],wp:'axe',sh:i%4?i:null,lod:cd(p)>9},t);continue}
  const z=s*Math.min(26+(a-.42)*v,(o.zm??60)-2*hash(i*5));const xx=x0+sd*.6+(hash(i*3)-.5)*1.3*a;const run=Math.abs(z)<(o.zm??60)-2.2;man('V',at3(xx,z),s>0?0:PI,i+(o.i0||0),t,{run:run?1:0,up:i%2?.9:.4,near:2.6,torch:i%7==0})}}
// block of soldiers of one side : rows along x, ranks along z
function block(side,t,c,nx,nz,yaw,o={}){for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const k=j*nx+i+(o.sd||0);const sp=o.sp||1.5;const lx=(i-(nx-1)/2)*sp+(j%2)*.6+.5*(hash(k)-.5),lz=j*(o.rk||1.7)+.5*hash(k*3);let x=c[0]+C(yaw)*lx-S(yaw)*lz,z=c[2]-S(yaw)*lx-C(yaw)*lz;if(o.mv){x+=S(yaw)*o.mv;z+=C(yaw)*o.mv}if(o.skip&&o.skip(x,z,k))continue;const pu=o.pump?Math.max(0,o.pump(t,k)):0;man(side,at3(x,z,.18*pu),yaw,k,t,{near:o.near||2.6,up:(o.up||0)+.7*pu,torch:o.torch?k%o.torch==0:false,run:o.run,lean:o.lean,...o.m})}}
const drum=t=>{const u=nm((t-T0)/BT);return Math.exp(-u*4.5)};
// shield wall : rows of big round shields, spears over them ; F direction yaw
function shieldWall(t,b,c,yaw,n,o={}){const F=[S(yaw),0,C(yaw)],R=[C(yaw),0,-S(yaw)];const cl_=o.close??1;const jo=o.jolt||0;for(let r=0;r<(o.rows||3);r++)for(let i=0;i<n;i++){const k=i+r*n,off=(i-(n-1)/2)*(.78+.7*(1-cl_))+(r%2)*.38;if(o.hole&&Math.abs(off+(o.hx||0))<o.hole)continue;const p0=add(add(c,R,off),F,-r*1.05-.06*Math.abs(off)*(o.curve||0)-(jo*(.35+.3*hash(k))));const p=at3(p0[0],p0[2]);if(cd(p)<(o.near||1.9))continue;const lod=cd(p)>11;const br=.02*S(t*2.3+k);const lo=r==0;
  const w=viking({p,yaw,i:k,lod,hip:(lo?.66:.84)+br,lean:lo?.30:.14,fL:[.34,0,-.12],fR:[-.34,0,.12],hL:r==1?[.42,1.62,-.05]:[.42,lo?.92:1.2,-.02],hR:r==1?[.1,1.45,.3]:[-.02,lo?1.1:1.3,.30],wp:r==2&&k%2?'axe':'spear',wd:nrm(add(add([0,0,0],F,1),[0,(r?.10:.18)+(o.lift||0),0])),sh:k,shp:add(add(p,F,.55),[0,r==1?1.62:(lo?.80:1.15),0]),look:lo?.1:0},t);if(k%9==4&&r)torch(add(w.h[1],[0,.1,0]),add(w.h[1],[0,1.1,0]),.36,k,-.1,1,capsL)}}
// the king of the Franks : crown, purple cloak ; on a pale horse when o.h
const charles=(p,yaw,t,b,o={})=>{const e=vo('king',b);const w=king(p,yaw,t,{tunic:[.17,.08,.20],lean:.04+.1*e,...o,look:(o.look||0)+.14*e});caps.add(add(add(w.hd,w.F,.12),w.U,-.10),add(add(w.hd,w.F,.13),w.U,-.26),.085,.02,[.50,.44,.36]);return w};
const mounted=(who,p,yaw,ph,k,t,b,o={})=>{const h=horse({p,yaw,ph,k,t,col:o.col||HC.dark,cl:o.cl||[.10,.05,.20],feet:o.feet,pit:o.pit});const st=seat(h);const w=who(st.p,yaw,t,b,{B:st.B,fL:st.fL,fR:st.fR,hip:.86,robe:.24,hL:[.42,1.10,-.10],hR:[.30,1.14,.26],...o.pose});return{h,w}};
const captainB=(p,yaw,t,b,o={})=>{const e=vo('captain',b);return captainM(p,yaw,t,{...o,look:(o.look||0)+.12*e,lean:(o.lean||.04)+.10*e})};
// a line of horsemen riding along yaw ; front at c, n wide, r rows
function cavalry(t,c,yaw,n,rows,k,o={}){const F=[S(yaw),0,C(yaw)],R=[C(yaw),0,-S(yaw)];for(let j=0;j<rows;j++)for(let i=0;i<n;i++){const q=j*n+i;if(o.dead&&o.dead(q,i,j))continue;const x=(i-(n-1)/2)*(o.sp||2.1)+(j%2)*1.0+.5*(hash(q)-.5),d=-j*(o.rk||3.4)-1.6*hash(q*3)-.05*x*x*(o.wedge||0);const p0=add(add(c,R,x),F,d);const p=at3(p0[0],p0[2]);rider(p,yaw,t*2.35+hash(q)*.8,k,q,t,{near:o.near||2.8,up:o.up,torch:o.torch?q%o.torch==0:false,lod:o.lod||26,wd:o.lance?nrm(add(F,[0,-.03,0])):undefined})}}
const dust=(t,c,w,n=26,al=.20)=>{for(let i=0;i<n;i++){const u=nm(t*.8+i/n);const p=[c[0]+(hash(i*1.3)-.5)*w[0],c[1]+.3+u*1.8,c[2]+(hash(i*2.7)-.5)*w[2]];if(cd(p)<4)continue;E.smoke.add(p,1+2.2*u,[hash(i),al*(1-u),.8,0])}};
const bankWar=(t,b,o={})=>{camps(t,1);camps(t,-1)};
// father and son on the prow of the first ship ; X = ship position
const prowTalk=(t,b,X,o={})=>{nDet=1;const s=floatS(0,X,o.z||0,t);oars(s,t*(o.ov||.6),0);crew(s,t*.6,14);const p=prowP(s),q=s.g([4.1,deck(4.1)+.02,o.qz??-.75]);
 const w=rg(p,o.yaw??PI/2,speak('ragnar',b,t,{hip:.86,lean:.05,fL:[.24,.08,-.14],fR:[-.24,-.06,.14],hL:[.16,.92,-.32],hLt:[.44,1.28,-.24],hR:[.20,1.02,.28],look:.02,...o.rp}),t,{ax:1,sw:o.sw||[1.35,.1],wind:o.wind||[-.72,.24,.5],nk:()=>add(p,[0,1.44,0])});
 if(!o.noson)son(0,q,o.syaw??(PI/2-.35),speak('bjorn',b,t,{hip:.84,lean:.08,fL:[.2,0,-.13],fR:[-.18,0,.13],hL:[.2,.95,-.28],hLt:[.5,1.3,-.3],hR:[.14,.98,.28],look:.05,...o.sp}),t,{noax:1,wind:o.swind||[-.6,.12,.35]});return{s,p,q,w}};
const deckCam=(X,q)=>camera([[X+q[0][0],q[0][1]+WL+1,q[0][2]],[X+q[1][0],q[1][1]+WL+1,q[1][2]],q[2]],0);
const hosts=(t,s,n=150,o={})=>{for(let i=0;i<n;i++){const x=-112+hash(i*1.3+s)*150,z=s*(HW(x)+4+hash(i*2.7+s)*26);man('E',at3(x,z),s>0?PI:0,i,t,{near:4,torch:i%5==0,up:.3,...o})}};
// dark room lit by candles
const roomMood=(o={})=>mood('night','night',0,{...NIGHT,moon:0,star:0,cl:0,top:[.001,.001,.002],hor:[.002,.002,.003],amT:[.012,.014,.026],amB:[.012,.007,.003],kd:[.3,.8,.4],key:[.12,.14,.22],fire:[0,0,0],vd:.004,...o});
const candle=(x,y,z,h,t,k=1)=>{caps.add([x,y,z],[x,y+h,z],.035,.032,[.62,.55,.40]);flame([x,y+h+.02,z],.13,x*7+z,.05,1,.8*k)};
const planks=(x0,x1,z0,z1,y,n,k=1)=>{for(let i=0;i<n;i++){const z=mix(z0,z1,(i+.5)/n);BX([(x0+x1)/2,y-.05,z],[(x1-x0)/2,.05,(z1-z0)/n*.48],0,[.13*k*(.75+.5*hash(i)),.078*k,.045*k])}};
// three ships side by side at full speed with the fleet behind
const run9k=(t,b,X,near=6,o={})=>{nDet=0;const Z=[0,9.5,-9.5];for(let k=0;k<3;k++){const s=floatS(nDet++,X-(k?5:0),Z[k],t,{p:.05+.03*S(t*5+k)});oars(s,t*1.55,k,8,E.caps);crew(s,t*1.55,14);shipTorch(s,t,k*3+1);for(let i=0;i<7;i++){const u=nm(t*1.7+i/7);E.smoke.add([s.c[0]+8.2-u*2,WL+.5+1.7*u,Z[k]+(i%2?1:-1)*(.7+2.6*u)],.5+1.5*u,[hash(i+k),.42*(1-u),2.2,0])}if(!k){const p=prowP(s);rg(p,PI/2,{hip:.74,lean:.34,fL:[.40,.12,-.13],fR:[-.36,-.12,.13],hL:[.5,1.2,-.26],hR:[.0,1.80,.22],look:.05},t,{ax:1,sw:[1.5,.05],wind:[-.95,.16,.2],nk:()=>add(p,[.28,1.30,0])})}}if(!o.solo)armada(t,X-24,o.n||40,{v:1.5,near,wake:1})};

// how high the prow of a floating ship rides now ; the camera goes up and down with it
const bobY=(X,z,t,k=.85)=>{const a=seaH(X+6,z,t),b=seaH(X-6,z,t),m=seaH(X,z,t);return k*((a+b+2*m)/4+(a-b)/12*1.1*5.4)};
