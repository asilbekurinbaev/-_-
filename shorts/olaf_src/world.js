// ================= SVOLDER, 1000 AD : open sea at night.  beat = .6 s (18 frames), bar = 4 beats, drums on 0 .75 1.5 and 3
const NB=108;const VO=[];let hF=()=>-20;const hT=(x,z)=>hF(x,z);const SETH={sea:()=>-20};
const ND=12,NL_=52,SERP=ND+NL_,IRON=SERP+1,BARE=SERP+2;
const DN=WL-.45+.98,SC_=1.5,SCY=WL-.75,DS=SCY+1.5*.97,IS=1.75,IY=WL-.9,DI=IY+1.75*.97;
const YF=PI/2,YB=-PI/2;
const sea2=(x,a)=>{E.SW.sh.value.set(9990,9995);E.SW.cen.value.set(x,0);E.SW.amp.value=a};
const vis2=k=>{vis(k);for(const s of ships)s.m.visible=s.sail.visible=false};
const recol=(g,f)=>{const p=g.attributes.position,c=g.attributes.col;for(let i=0;i<p.count;i++){const k=f([p.getX(i),p.getY(i),p.getZ(i)],[c.getX(i),c.getY(i),c.getZ(i)]);c.setXYZ(i,...k)}return g};
const addShip=(g,sg,det)=>{const m=new T3.Mesh(g,E.woodProp),sail=new T3.Mesh(sg,PM);for(const o of[m,sail]){o.userData.sh=E.propSh;o.frustumCulled=false;o.visible=false;o.matrixAutoUpdate=false;scene.add(o)}ships.push({m,sail,det})};
function build(){for(let i=0;i<ND;i++)mkShip(1);for(let i=0;i<NL_;i++)mkShip(0);
 NOROPE=true;const head=p=>p[0]>8.15||p[0]<-8.15;
 addShip(recol(hullGeo(1),(p,c)=>head(p)?[.60,.37,.07].map(x=>x*(.7+.5*hash(p[1]*3))):c.map((x,i)=>x*[.86,.80,.80][i])),recol(sailGeo(1),(p,c)=>c),1);
 addShip(recol(hullGeo(1),(p,c)=>{const g=(c[0]+c[1]+c[2])/3;return head(p)?[.20,.21,.25]:[g*.55,g*.56,g*.66]}),recol(sailGeo(1),(p,c)=>c.map((x,i)=>c[1]>.2?[.10,.10,.12][i]:[.30,.02,.02][i])),1);
 NOROPE=false;NOMAST=true;addShip(hullGeo(1),sailGeo(1),1);NOMAST=false;
 sets.sea=E.sea();mkTrail()}
const serp=(t,o={})=>{const r=o.roll||0;return ship(SERP,[o.x||0,SCY+(o.dy||0),0],0,(o.pit||0)+.006*S(t*2),r+.010*S(t*2.6),{nosail:1,sc:SC_})};
// world height of a deck : s ship, x local
const onS=(s,lx,lz,dy=.02)=>s.g([lx,deck(lx)+dy,lz]);
function burnS(s,t,k,sd){const D=cd(s.c);const n=D<30?20:10;for(let i=0;i<n;i++){const u=i/(n-1)*2-1,x=u*7;const q=s.g([x,deck(x)+.5+.5*hash(i+sd),(hash(i*3+sd)-.5)*2]);if(cd(q)<2.2)continue;flame(q,(1.3+1.3*hash(i*5+sd))*k,i*1.7+sd,-.3,1,.5)}if(s.sl)for(let i=0;i<8;i++){const q=s.g([.9,3+5*hash(i+sd),(i-3.5)*.85]);if(cd(q)>2.5)flame(q,(1.2+.9*hash(i*3+sd))*k,i*2.3+sd,-.4,1,.3)}for(let i=0;i<5;i++){const u=nm(t*.35+i/5+hash(sd)),q=s.g([2-3*u,8+9*u,0]);if(cd(q)>6)E.smoke.add(q,2+4*u,[hash(i+sd),.35*(1-u)*k,.35,0])}}
// fleets in rows, far ones become lights
const rows=(t,x0,n,o={})=>{let d0=o.d0??8,l0=o.l0||0;for(let i=0;i<n;i++){const w=o.w||9,r=i/w|0,q=i%w-(w-1)/2;const x=x0+(o.dir||1)*(r*(o.dx||21)+5*(hash(i)-.5)+(q%2?5:0)),z=q*(o.dz||8.2)+2.4*(hash(i*3)-.5)+(o.z0||0);if(o.skip&&o.skip(x,z,i))continue;const d=Math.hypot(x-cam.position.x,z-cam.position.z);if(d<(o.near??9)||d>240)continue;if(d>110||l0>=NL_){E.glows.add([x,WL+2.4+seaH(x,z,t),z],1.3,[hash(i),0,1.0,2]);continue}const det=d<34&&d0<ND;const id=det?d0++:ND+l0++;const yw=(o.dir||1)>0?PI:0;const s=floatS(id,x,z,t,{yaw:yw+.14*(hash(i*5)-.5),p:.02*S(t+i)});if(d<60)oars(s,t*(o.v||1),i,8,E.capsL,1);if(d<46)crew(s,t,14,{up:o.up??.5});if(d<42)shipTorch(s,t,i*3+1,.9);else{const g=s.g([6.6,4,0]);E.glows.add(g,1.5,[hash(i),0,1.0,2])}if(o.burn){const k=o.burn(x,z,i);if(k>0)burnS(s,t,k,i)}}};
const near=(t,L)=>{for(const[i,x,z,y,o={}]of L){const e=floatS(i,x,z,t,{yaw:y,...o});if(o.fire)burnS(e,t,o.fire,i*7);else{crew(e,t,o.n??14,{up:o.up??.9,v:o.v});shipTorch(e,t,i*3)}if(o.oar!==0)oars(e,t,i)}};
// ================= the king : white, gold crown, yellow scarf, long axe
const OL=(p,yaw,pose,t,o={})=>{if(o.foc!==0)FOC=add(p,[0,1.05,0]);const B=o.B||basis(yaw);const w=rg(p,yaw,{...Q_,...pose},t,{ax:1,...o,B,wind:o.wind||add(B.F.map(x=>-x*.75),[.1,.18,.3]),so:{L:2.3,amp:1.1,...o.so}});crownOf(w);return w};
const OF=(f,b,t,o={})=>{useF(f);FOC=add(mPos(b),[0,1.05,0]);const w=fighter(b,t,{...AXM,axe:1,floor:-99,...o});crownOf(w);return w};
const JP={com:1,hip:.88,lean:.28,fL:[.44,.52,-.18],fR:[-.42,.30,.18],hL:[.35,1.58,-.45],hR:[-.28,1.72,.40]};
const LAND={hip:.48,lean:.55,fL:[.42,0,-.2],fR:[-.46,0,.2],hL:[.46,.25,-.25],hR:[-.35,1.15,.4]};
const K4=(a,b)=>{const r=[];for(let q=a;q<b;q+=4)for(const d of[0,.75,1.5,3])if(q+d<b)r.push(q+d);return r};
// men standing on a deck around the king, pushing in
const pack=(s,t,n,c,r0,o={})=>{const zz=o.z||1.05;for(let i=0;i<n;i++){const lx=mix(o.x0??-5,o.x1??5,hash(i*1.37+(o.sd||0))),lz=(hash(i*2.71+(o.sd||0))*2-1)*zz;const p=onS(s,lx,lz);const dx=p[0]-c[0],dz=p[2]-c[2],D=Math.hypot(dx,dz);if(D<r0)continue;if(cd(p)<(o.near||2.5)||blk(p,o.bl||.8))continue;const yaw=Math.atan2(-dx,-dz);const k=S(t*7+hash(i)*9);if(o.v&&i%o.v==0){viking({p,yaw:yaw+PI,i,hip:.80,lean:.16,fL:[.26,0,-.14],fR:[-.24,0,.14],hL:[.42,1.10,-.16],hR:[.12+.2*k,1.5+.3*k,.25],wp:'axe',sh:i,lod:cd(p)>9},t);continue}
 saxon({p,yaw,i,hip:.80+.02*k,lean:.14+.05*k,fL:[.26,0,-.14],fR:[-.24,0,.14],hL:[.42,1.12,-.16],hR:[.06+.10*k,1.72+.10*k,.26],wp:i%2?'sword':'spear',wd:i%2?undefined:nrm([-dx/D,.35+.2*k,-dz/D]),sh:i%3?i:null,lod:cd(p)>9},t)}};
// men hit at beat bi fly from p in direction d
const fly=(p,d,n,bi,t,sd,k=1)=>{for(let q=0;q<n;q++)flung(add(p,[(hash(q+sd)-.5)*1.2,.2,(hash(q*3+sd)-.5)*1.2]),[d[0]*(4+4*hash(q+sd+1))*k+(hash(q*5+sd)-.5)*3,(5+4.5*hash(q*7+sd))*Math.sqrt(k),d[2]*(4+4*hash(q+sd+2))*k+(hash(q*9+sd)-.5)*3],Tb(bi)+.02*q,t,sd*1.7+q*2.1,{sax:1,floor:WL})};
const blow=(p,bi,t,k=1)=>{const a=t-Tb(bi);burst(Math.round(80*k),p,a,bi*3,8*Math.sqrt(k),1.4);chips(Math.round(26*k),p,a,bi*5,5.5*Math.sqrt(k),[.20,.12,.06],1.2,.026,.12);if(a>0&&a<.3)light(add(p,[0,.5,.3]),FI(.8*k*(1-a/.3)),.14)};
const wreck=(p,bi,t,k=1)=>{const a=t-Tb(bi);chips(Math.round(150*k),p,a,bi*7,11*Math.sqrt(k),[.22,.13,.06],2,.04,.34);puff(10,p,a,bi*3,1.7*Math.min(1.5,k),.26,1.3,.8);burst(Math.round(120*k),p,a,bi,11,1.4);for(let q=0;q<3;q++)splash(p[0]-1+q,p[2]+(q%2?1.6:-1.6),Tb(bi)+.05*q,1.6*Math.min(1.3,k),t);if(a>0&&a<.4)light(add(p,[0,1.5,0]),FI(1.0*Math.min(1.3,k)*(1-a/.4)),.07)};
// two halves of the light : fire in front, moon behind
const LT=(p,t,k=1)=>{light(add(p,[2.2,2.6,2.4]),FI(.30*k*fl(t)),.11);light(add(p,[-2.2,2.6,-2.4]),[.26*k,.34*k,.66*k],.10)};
const LF=(p,t,cx,k=1)=>{const c=[cam.position.x,cam.position.y,cam.position.z],d=nrm(sub(c,p)),r=[-d[2],0,d[0]];light(add(add(add(p,d,2.2),r,1.8),[0,1.7,0]),FI(.31*k*fl(t)),.10);light(add(add(add(p,d,-2.0),r,-2.2),[0,2.2,0]),[.28*k,.36*k,.70*k],.10)};
const arr=(t,bs,src,c,sp,o={})=>{for(const q of bs)volley(q,src,c,sp,t,{n:16,H:4,T:.9,fire:2,j:.5,near:1.3,...o})};
// a big log : a end, direction d, length
const logg=(a,b,r=.34)=>{const d=nrm(sub(b,a)),L=len(sub(b,a));caps.add(a,b,r,r*.72,[.15,.095,.055]);for(let i=0;i<7;i++){const q=add(a,d,L*(.12+.13*i)),an=i*2.3,e1=nrm(cross(d,[.1,.2,1])),e2=cross(d,e1),v=add(e1.map(x=>x*C(an)),e2,S(an));caps.add(add(q,v,r*.6),add(add(q,v,r*1.7),d,.25),.07,.035,[.13,.08,.045])}caps.add(add(a,d,-.03),add(a,d,.01),r*.86,r*.86,[.36,.25,.13])};
