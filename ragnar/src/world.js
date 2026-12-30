let WM='B',tG=0;const SHH=[];const vis=k=>{for(const q in sets)sets[q].visible=k.includes(q);WM=k.includes('P')?'P':'B';for(const s of ships){s.m.visible=s.sail.visible=false}E.SW.rog.value.set(0,-999,0,1);E.SW.amp.value=1;E.SW.sh.value.set(-26,-3);E.SW.cen.value.set(-20,0)};
// ================= world B : the sea at x<0, a beach, a timber fort at x=WX.  world P : the snake pit
const PH=0,WT=6.4,WX=46,PR=5.2,DPT=8;const seaH=E.seaH;
const hP=(x,z)=>{const r=Math.hypot(x,z);return r<PR?0:DPT+ss(9,30,r)*1.4*(fbm(x*.1+3,z*.1+1,3)-.45)};
const hB=(x,z)=>{const n=fbm(x*.09+3,z*.09+7,3)-.45;let y=mix(-8,0,ss(-24,16,x));y+=n*1.0*ss(6,20,x)*(1-ss(30,42,x));const cz=Math.abs(z)+7*n;y+=ss(52,74,cz)*(13+15*fbm(x*.05,z*.05,3))*ss(-34,-8,x+cz*.12-6);y+=ss(95,170,x)*(10+30*fbm(x*.02,z*.02+4,3));return y};
const hT=(x,z)=>WM=='P'?hP(x,z):hB(x,z);
const ships=[],PM=E.propMat;let trail;const WIN=[],WINP=[];
// ---------- longship, bow to +x, keel at y=0
const LH=8.2;function hullGeo(det){const w=new WB();const st=det?16:9,sk=det?8:4;const hw=u=>1.75*Math.pow(Math.max(0,1-Math.pow(Math.abs(u),2.5)),.8)+.05,sh=u=>1.85+2.0*Math.pow(Math.abs(u),3.4),kr=u=>1.5*Math.pow(Math.abs(u),5);
 const P=(u,v,s)=>{const kk=kr(u),d=sh(u);return[u*LH+Math.sign(u)*v*.7*Math.abs(u)**4,kk+(d-kk)*v,s*(hw(u)*Math.pow(v,.5)+(v>0&&v<1?.0:.0))]};
 for(const s of[-1,1])for(let j=0;j<sk;j++){const c=.75+.5*hash(j*3.1+s);const k=j==sk-1?[.24,.13,.05]:[.140*c,.080*c,.046*c];for(let i=0;i<st;i++){const u0=-1+2*i/st,u1=-1+2*(i+1)/st;const o=q=>[q[0],q[1],q[2]+s*.045];w.q(P(u0,j/sk,s),P(u1,j/sk,s),o(P(u1,(j+1)/sk,s)),o(P(u0,(j+1)/sk,s)),k,1.1,hash(j*7+Math.floor(i/3)*3+s))}}
 for(let i=0;i<st;i++){const u0=-1+2*i/st,u1=-1+2*(i+1)/st;const f=(u,s)=>[u*LH,deck0(u*LH),s*hw(u)*.93];w.q(f(u0,-1),f(u1,-1),f(u1,1),f(u0,1),[.15,.10,.065],1.1,i*.37);for(const s of[-1,1])w.log(P(u0,1,s),P(u1,1,s),.07,[.26,.15,.06])}
 w.beam([-6.6,.02,0],[6.6,.02,0],.12,.16,[.10,.06,.04]);const k=[.21,.115,.05];
 const chain=(a,r0,r1)=>{for(let i=0;i<a.length-1;i++){const q=i/(a.length-1);w.log(a[i],a[i+1],mix(r0,r1,q),k)}};
 chain([[7.2,.9,0],[8.4,2.3,0],[9.1,3.9,0],[9.15,5.1,0],[9.0,5.9,0],[9.25,6.6,0]],.24,.21);
 // dragon head
 w.beam([8.95,6.55,0],[10.35,6.62,0],.25,.19,[.26,.14,.055]);w.beam([9.2,6.20,0],[10.15,6.02,0],.19,.075,[.24,.12,.05]);w.beam([9.95,6.78,0],[10.42,6.72,0],.19,.10,[.30,.17,.06]);
 for(const s of[-1,1]){w.log([9.05,6.72,s*.16],[8.45,7.35,s*.30],.075,[.34,.24,.10]);w.log([8.45,7.35,s*.30],[8.55,7.75,s*.30],.045,[.38,.28,.12]);w.log([9.55,6.80,s*.20],[9.75,6.80,s*.22],.085,[.75,.45,.08]);for(let i=0;i<4;i++)w.log([9.55+i*.24,6.42,s*.17],[9.57+i*.24,6.22,s*.17],.030,[.62,.58,.48])}
 for(let i=0;i<6;i++)w.beam([8.98-.02*i,6.5-.42*i,0],[8.62-.02*i,6.72-.42*i,0],.05,.05,[.42,.05,.03]);
 chain([[-7.2,.9,0],[-8.4,2.3,0],[-9.1,3.9,0],[-9.2,5.2,0],[-8.9,6.0,0],[-8.4,6.2,0],[-8.1,5.8,0],[-8.3,5.5,0]],.22,.10);
 w.log([0,.9,0],[0,9.6,0],.15,[.17,.11,.07]);w.log([.22,8.5,-3.7],[.22,8.5,3.7],.095,[.17,.11,.07]);
 if(det)for(const[a,b]of[[[0,9.5,0],[8.6,3.6,0]],[[0,9.5,0],[-8.4,3.2,0]],[[0,8.9,0],[-1.8,1.9,1.7]],[[0,8.9,0],[-1.8,1.9,-1.7]],[[.2,8.5,3.6],[-4.6,2.0,1.6]],[[.2,8.5,-3.6],[-4.6,2.0,-1.6]]])w.log(a,b,.022,[.26,.2,.12]);
 const SK=[[.30,.030,.025],[.42,.36,.24],[.05,.09,.16],[.34,.20,.04]];for(const s of[-1,1])for(let i=0;i<11;i++){const u=-.66+i*.132,q=P(u,1,s),c=[q[0],q[1]-.12,q[2]+s*.13],n=det?12:7,r=.50;for(let j=0;j<n;j++){const a=j/n*PI2,b=(j+1)/n*PI2;const kk=SK[(i+(s>0?0:2)+(j<n/2?0:1))%4];const p=(a,r)=>[c[0]+C(a)*r,c[1]+S(a)*r,c[2]];w.q([c[0],c[1],c[2]+s*.05],p(a,r),p(b,r),[c[0],c[1],c[2]+s*.05],kk,.4,.3+j*.01)}w.log([c[0],c[1],c[2]+s*.03],[c[0],c[1],c[2]+s*.12],.10,[.30,.30,.32])}
 return w.mesh().geometry}
const deck0=x=>.95+1.7*Math.pow(Math.abs(x)/LH,3.4),deck=deck0;
function sailGeo(det){const s=new SB();const nr=det?14:7,nc=det?14:7;const P=(i,j)=>{const u=i/nr*2-1,v=j/nc;const b=S(v*PI*.92+.1)*(1-u*u*.55)*1.5;return[.35+b,8.42-v*5.4,u*(3.45-.25*S(v*PI))]};
 for(let i=0;i<nr;i++)for(let j=0;j<nc;j++){const k=(i%(nr/7*2|0||2))<(nr/7|0||1)?[.34,.030,.026]:[.50,.44,.34];s.tri(P(i,j),P(i+1,j),P(i+1,j+1),k);s.tri(P(i,j),P(i+1,j+1),P(i,j+1),k)}return s.mesh().geometry}
const _q=new T3.Matrix4();function mkShip(det){const g=mkShip['g'+det]||(mkShip['g'+det]=hullGeo(det)),sg=mkShip['s'+det]||(mkShip['s'+det]=sailGeo(det));const m=new T3.Mesh(g,E.woodProp),sail=new T3.Mesh(sg,PM);for(const o of[m,sail]){o.userData.sh=E.propSh;o.frustumCulled=false;o.visible=false;o.matrixAutoUpdate=false;scene.add(o)}const s={m,sail,det};ships.push(s);return s}
const ship=(i,c,yaw=0,pitch=0,roll=0,o={})=>{const s=ships[i];const F=[C(yaw)*C(pitch),S(pitch),-S(yaw)*C(pitch)];let R=[S(yaw),0,C(yaw)];let U_=cross(R,F);if(roll){const cr=C(roll),sr=S(roll);const U2=add(U_.map(x=>x*cr),R,sr),R2=add(R.map(x=>x*cr),U_,-sr);U_=U2;R=R2}
 _q.set(F[0],U_[0],R[0],c[0],F[1],U_[1],R[1],c[1],F[2],U_[2],R[2],c[2],0,0,0,1);for(const m of[s.m,s.sail]){m.matrix.copy(_q);m.matrixWorld.copy(_q);m.visible=true}if(o.nosail)s.sail.visible=false;
 const g=p=>add(add(add(c,F,p[0]),U_,p[1]),R,p[2]);return{g,F,U:U_,R,c,B:{F,U:U_,R},det:s.det}};
// a ship riding the waves
const floatS=(i,x,z,t,o={})=>{const y=o.yaw||0,f=[C(y),-S(y)];const h=q=>seaH(x+f[0]*q,z+f[1]*q,t);const a=h(6),b=h(-6),m=h(0);const r=(seaH(x-f[1]*2,z+f[0]*2,t)-seaH(x+f[1]*2,z-f[0]*2,t))*.18;return ship(i,[x,WL-.75+(a+b+m*2)/4+(o.dy||0),z],y,Math.atan2(a-b,12)*1.1+(o.p||0),r+(o.r||0),o)};
function oars(s,t,ph,n=8,Q=E.capsL,amp=1){for(const sd of[-1,1])for(let i=0;i<n;i++){const x=-3.9+i*1.1,a=t*4.4+ph,sw=S(a)*.5*amp,li=C(a)*.26*amp;const h=[x,1.95,sd*1.55];const d=nrm([sw,-.42+li,sd]);const A=s.g(add(h,d,-1.0)),B=s.g(add(h,d,4.0));Q.add(A,B,.040,.032,[.21,.13,.07]);Q.add(B,s.g(add(h,d,4.8)),.055,.095,[.21,.13,.07])}}
function crew(s,t,n,o={}){for(let i=0;i<n;i++){const x=-4.4+(i>>1)*1.1+.2*hash(i),z=(i%2?1:-1)*(.62+.3*hash(i+3));const a=S(t*4.4);const p=s.g([x,deck(x),z]);const D=cd(p);if(D<1.6)continue;if(D>32&&!o.full){const h=s.g([x,deck(x)+1.35,z]);capsL.add(s.g([x,deck(x)+.4,z]),h,.18,.10,ROBE);capsL.add(h,add(h,[0,.25,0]),.16,.12,[.45,.48,.55]);continue}if(o.up&&hash(i*3)<o.up)viking({i,p,B:s.B,hip:.86,lean:.05,fL:[.15,0,-.14],fR:[-.15,0,.14],hL:[.3,1.05,-.2],hR:[.05+.1*S(t*9+i),1.75,.22],lod:D>9,wp:i%2?'axe':'spear'},t);else viking({i,p,B:s.B,hip:.62,lean:.12+.30*a,fL:[.32,0,-.12],fR:[.12,0,.12],hL:[.42+.2*a,.95,-.12],hR:[.42+.2*a,.95,.16],lod:D>9,wp:null},t)}}
const shipTorch=(s,t,sd,k=1)=>{for(const[x,z]of[[-6.4,0],[6.6,.0]]){const a=s.g([x,deck(x),z]),b=s.g([x,deck(x)+1.6,z]);E.caps.add(a,b,.03,.03,WOOD);E.flames.add(b,.40,[sd+x,-.35,k,0]);E.glows.add(b,1.5,[hash(sd+x),0,.55*k,1.6])}};
function build(){for(let i=0;i<6;i++)mkShip(1);for(let i=0;i<48;i++)mkShip(0);
 const g=new T3.Group();g.add(E.terrain(hB,-90,190,-130,130,300,260,0));const sb=new SB();const A=[.135,.085,.052];
 const pal=(sbx,x0,z0,x1,z1,y0,H,sd)=>{const L=Math.hypot(x1-x0,z1-z0),n=Math.round(L/.42);for(let i=0;i<n;i++){const u=(i+.5)/n,q=.65+.7*hash(i*3.3+sd),h=H+.5*hash(i*1.7+sd);const p=[mix(x0,x1,u)+.06*hash(i),y0(mix(x0,x1,u),mix(z0,z1,u))-.4,mix(z0,z1,u)];sbx.log(p,add(p,[.05*(hash(i*7)-.5),h,.05*(hash(i*5)-.5)]),.225,A.map(c=>c*q),.55)}for(const y of[1.6,4.2])sbx.log([x0,y0(x0,z0)+y,z0],[x1,y0(x1,z1)+y,z1],.13,[.10,.065,.04],.05)};
 const box=(cb,x0,x1,y0,y1,z0,z1,k)=>{const P=(i,j,l)=>[i?x1:x0,j?y1:y0,l?z1:z0];cb.quad(P(0,0,0),P(0,0,1),P(0,1,1),P(0,1,0),k);cb.quad(P(0,0,0),P(0,1,0),P(1,1,0),P(1,0,0),k);cb.quad(P(0,0,1),P(1,0,1),P(1,1,1),P(0,1,1),k);cb.quad(P(0,1,0),P(0,1,1),P(1,1,1),P(1,1,0),k);cb.quad(P(1,0,0),P(1,1,0),P(1,1,1),P(1,0,1),k)};
 const fl0=()=>0;pal(sb,WX,3,WX,46,fl0,WT,1);pal(sb,WX,-46,WX,-3,fl0,WT,2);for(const s of[-1,1]){sb.log([WX-.2,-.4,s*3.15],[WX-.2,8.6,s*3.15],.34,[.11,.07,.045],.2);
  // gate towers
  for(const dx of[-1.6,1.8])for(const dz of[0,3.2])sb.log([WX+dx,-.4,s*(3.6+dz)],[WX+dx,9.6,s*(3.6+dz)],.24,[.12,.075,.045],.2);box(sb,WX-2.0,WX+2.2,7.2,7.45,Math.min(s*3.2,s*7.2),Math.max(s*3.2,s*7.2),[.13,.085,.05]);pal(sb,WX-1.9,Math.min(s*3.3,s*7.1),WX-1.9,Math.max(s*3.3,s*7.1),()=>7.4,1.0,5+s);
  const R=[[WX-2.6,9.3,s*2.9],[WX-2.6,9.3,s*7.5],[WX+2.8,9.3,s*7.5],[WX+2.8,9.3,s*2.9]],T=[WX+.1,11.9,s*5.2];for(let i=0;i<4;i++)sb.tri(R[i],R[(i+1)%4],T,[.085,.065,.05])}
 box(sb,WX-.3,WX+.3,6.0,6.6,-3.2,3.2,[.12,.075,.045]);box(sb,WX+.3,WX+2.0,WT-1.6,WT-1.45,3.2,46,[.12,.08,.05]);box(sb,WX+.3,WX+2.0,WT-1.6,WT-1.45,-46,-3.2,[.12,.08,.05]);
 const house=(cb,x,y,z,w,d,h,rot,W)=>{const q=.75+.5*hash(x+z*3),c=C(rot),s=S(rot),P=(a,b,e)=>[x+a*c-e*s,y+b,z+a*s+e*c];const wl=[.12*q,.085*q,.055*q],rf=[.095*q,.075*q,.045*q];const Q=(a,b,e,f,k)=>cb.quad(P(...a),P(...b),P(...e),P(...f),k);
  Q([-w,-.4,-d],[-w,-.4,d],[-w,h,d],[-w,h,-d],wl);Q([w,-.4,-d],[w,-.4,d],[w,h,d],[w,h,-d],wl);for(const e of[-d,d]){Q([-w,-.4,e],[w,-.4,e],[w,h,e],[-w,h,e],wl);cb.tri(P(-w,h,e),P(w,h,e),P(0,h+w*1.15,e),wl)}for(const a of[-1,1])Q([a*(w+.5),h-.45,-d-.4],[a*(w+.5),h-.45,d+.4],[0,h+w*1.2,d+.4],[0,h+w*1.2,-d-.4],rf);cb.log(P(0,h+w*1.2,-d-.7),P(0,h+w*1.2,d+.7),.16,[.12,.08,.05],.1);W.push(P(-w-.1,h*.5,-d*.4),P(-w-.1,h*.5,d*.4),P(0,h*.55,-d-.1),P(0,h*.55,d+.1))};
 for(let i=0;i<30;i++){const x=58+hash(i)*42,z=(hash(i*2.3)-.5)*86;if(Math.abs(z)<10.5&&x<84)continue;house(sb,x,0,z,2.4+hash(i+2),4+2*hash(i+5),2.6+hash(i+7),hash(i*7)*PI,WIN)}house(sb,84,0,0,5,11,5.5,PI/2,WIN);
 for(let i=0;i<9000;i++){const x=13+hash(i*1.3)*32,z=(hash(i*2.7)-.5)*96;if(vn(x*.35,z*.35)<.42)continue;sb.blade([x,hB(x,z)-.03,z],.12+.3*hash(i*5.1),.02,[(hash(x)-.2)*.28,(hash(z)-.5)*.2],hash(x*z)*3,mix3([.05,.070,.070],[.14,.13,.085],hash(i*1.9)))}
 for(let i=0;i<420;i++){const x=-6+hash(i+9)*50,z=(hash(i+3)-.5)*110;if(Math.hypot(x-13,z)<4.5)continue;sb.rock([x,hB(x,z)-.05,z],(.10+.55*hash(i+6)**3)*(Math.abs(z)>22?1.8:1),i,[.105,.11,.125])}
 // sharpened stakes on the beach
 for(let i=0;i<34;i++){const z=-44+i*2.6+hash(i);if(Math.abs(z)<6)continue;for(const s of[-1,1]){const p=[25+hash(i+2)*1.5,0,z];p[1]=hB(p[0],z)-.2;sb.log(p,add(p,[-1.7,1.6,s*.7]),.075,[.15,.10,.06],.3)}}
 g.add(sb.mesh());scene.add(g);sets.W=g;
 {const w=new WB();for(let i=0;i<8;i++)w.beam([WX,-.1,-3+.375+i*.75],[WX,5.9,-3+.375+i*.75],.36,.13,[.18,.105,.06],[0,0,1]);for(const y of[1.1,3.1,5.0])w.beam([WX-.24,y,-3],[WX-.24,y,3],.17,.10,[.10,.085,.08],[0,1,0]);const m=w.mesh();scene.add(m);sets.gate=m}
 sets.sea=E.sea();
 // ---------- the pit
 {const g=new T3.Group();const cb=new SB();const rh=.62;const n=Math.round(PR*PI2/1.05);for(let r=0;r<13;r++)for(let i=0;i<n;i++){const q=.55+.75*hash(r*17+i*3.1),rr=PR+.13*hash(r*5+i*1.7);const a=(i+(r%2)*.5)/n*PI2+.004,b=(i+1+(r%2)*.5)/n*PI2-.004,y0=r*rh+.02,y1=(r+1)*rh-.02;const wet=mix(.55,1,r/12);const k=[.062*q*wet,.100*q*wet,.125*q*wet];cb.quad([C(a)*rr,y0,S(a)*rr],[C(b)*rr,y0,S(b)*rr],[C(b)*rr,y1,S(b)*rr],[C(a)*rr,y1,S(a)*rr],k)}
  for(let i=0;i<48;i++){const a=i/48*PI2,b=(i+1)/48*PI2,R=PR+.18;cb.quad([C(a)*R,-.2,S(a)*R],[C(b)*R,-.2,S(b)*R],[C(b)*R,DPT,S(b)*R],[C(a)*R,DPT,S(a)*R],[.012,.013,.016])}
  for(let i=0;i<30;i++){const a=i/30*PI2,b=(i+.96)/30*PI2,q=.8+.4*hash(i);const p=(a,r,y)=>[C(a)*r,y,S(a)*r];const y=DPT+.24;cb.quad(p(a,PR-.12,y),p(b,PR-.12,y),p(b,PR+.75,y),p(a,PR+.75,y),[.17*q,.17*q,.175*q]);cb.quad(p(a,PR-.12,DPT-.15),p(b,PR-.12,DPT-.15),p(b,PR-.12,y),p(a,PR-.12,y),[.14*q,.14*q,.15*q]);cb.quad(p(a,PR+.75,DPT-.1),p(b,PR+.75,DPT-.1),p(b,PR+.75,y),p(a,PR+.75,y),[.13*q,.13*q,.14*q])}
  // bones and rocks on the floor
  for(let i=0;i<70;i++){const a=hash(i*3.1)*PI2,r=PR*Math.sqrt(hash(i*1.9))*.95;const p=[C(a)*r,.02,S(a)*r];if(i%3)cb.rock(p,.10+.22*hash(i+6)**2,i,[.10,.105,.11]);else{const b=hash(i*7)*PI2;cb.log(p,add(p,[C(b)*.45,.06,S(b)*.45]),.035,[.42,.40,.34],.02)}}
  for(let i=0;i<9;i++){const a=i*2.4+.5,r=PR*.80;cb.rock([C(a)*r,.10,S(a)*r],.15,i+90,[.50,.47,.40])}
  const y7=()=>DPT;for(let i=0;i<28;i++){const a=i/28*PI2,b=(i+1)/28*PI2,R=27;if(i==14)continue;pal(cb,C(a)*R,S(a)*R,C(b)*R,S(b)*R,y7,4.6,i)}for(let i=0;i<15;i++){const a=i/15*PI2+.1,r=19+3*hash(i);house(cb,C(a)*r,DPT,S(a)*r,2.2,3.2,2.3,a,WINP)}
  g.add(cb.mesh());
  const mk=(r0,r1,nr,na,f)=>{const p=[],ix=[];for(let j=0;j<=nr;j++)for(let i=0;i<=na;i++){const r=mix(r0,r1,Math.pow(j/nr,1.6)),a=i/na*PI2;const x=C(a)*r,z=S(a)*r;p.push(x,f(x,z),z)}for(let j=0;j<nr;j++)for(let i=0;i<na;i++){const a=j*(na+1)+i;ix.push(a,a+1,a+na+1,a+1,a+na+2,a+na+1)}const q=new T3.BufferGeometry();q.setAttribute('position',new T3.Float32BufferAttribute(p,3));q.setIndex(ix);q.computeVertexNormals();const m=new T3.Mesh(q,E.terrMat);m.frustumCulled=false;m.userData.sh=E.staticSh;return m};
  g.add(mk(0,PR+.2,10,48,(x,z)=>.10*(fbm(x*.9,z*.9,3)-.5)));g.add(mk(PR+.1,140,40,96,(x,z)=>Math.hypot(x,z)<PR+.3?DPT:hP(x,z)));g.visible=false;scene.add(g);sets.P=g}
 trail=new E.Cloth(6000);trail.m.material=new T3.ShaderMaterial({glslVersion:T3.GLSL3,transparent:true,depthWrite:false,side:T3.DoubleSide,blending:T3.AdditiveBlending,vertexShader:`in vec4 col;out vec4 c;void main(){c=col;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,fragmentShader:`precision highp float;layout(location=0) out vec4 O;in vec4 c;void main(){O=vec4(c.rgb*c.a,1.);}`});trail.m.userData.noSh=1;trail.m.renderOrder=8}
