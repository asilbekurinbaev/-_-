import * as T from 'three';import {V,R,lerp,cl,ss,noise,fbm,canvasTex,rock,Loft} from './lib.js';import {makeRex} from './rex.js';import {makeAziz} from './aziz.js';
const W=window.W||1080,H=window.HH||1920;
const r=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});r.setSize(W,H);document.body.appendChild(r.domElement);
r.shadowMap.enabled=true;r.shadowMap.type=T.PCFSoftShadowMap;r.toneMapping=T.ACESFilmicToneMapping;r.toneMappingExposure=1.05;
const s=new T.Scene(),cam=new T.PerspectiveCamera(35,W/H,.05,300);s.fog=new T.Fog('#dba0b4',42,150);
const sky=canvasTex(2048,1024,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h*.53);[[0,'#5a62c8'],[.4,'#8f7fd6'],[.68,'#d58fc4'],[.86,'#ffb08e'],[1,'#ffd98a']].forEach(a=>g.addColorStop(...a));c.fillStyle=g;c.fillRect(0,0,w,h*.53);c.fillStyle='#6b5a35';c.fillRect(0,h*.53,w,h);
 for(let i=0;i<150;i++){const y=h*(.16+.32*R()),x=R()*w,l=60+R()*260;c.fillStyle=`rgba(255,${190+R()*50|0},${200+R()*40|0},${.05+R()*.16})`;for(let j=0;j<6;j++){c.beginPath();c.ellipse(x+(R()-.5)*l,y+(R()-.5)*16,l*(.3+R()*.4),4+R()*11,0,0,7);c.fill()}}});
sky.mapping=T.EquirectangularReflectionMapping;sky.colorSpace=T.SRGBColorSpace;s.background=sky;s.backgroundRotation.y=0;
s.environment=new T.PMREMGenerator(r).fromEquirectangular(sky).texture;s.environmentIntensity=.55;
const sun=new T.DirectionalLight('#ffe2b4',3.1);s.add(sun,sun.target);sun.castShadow=true;sun.shadow.mapSize.set(2048,2048);sun.shadow.bias=-.0006;sun.shadow.normalBias=.03;
const rim=new T.DirectionalLight('#ff8a4a',2.2);rim.position.set(14,7,-26);s.add(rim);s.add(new T.HemisphereLight('#b9b6ff','#7a5030',.5));
const sd=new T.Mesh(new T.SphereGeometry(3.2,32,24),new T.MeshBasicMaterial({color:'#fff0b0',fog:false}));sd.position.set(15,9,-95);s.add(sd);
const add=(o,p=s)=>{p.add(o);return o};const gh=(x,z)=>(fbm(x*.5,3,z*.5)-.5)*.22+.03*noise(x*3,1,z*3)-ss(-9,-14,z)*.7+ss(-30,-36,z)*1.1;
// ground
{const g=new T.PlaneGeometry(160,130,260,210);g.rotateX(-Math.PI/2);const p=g.attributes.position,c=new Float32Array(p.count*3),k=new T.Color();for(let i=0;i<p.count;i++){const x=p.getX(i),z=p.getZ(i),far=ss(-9,-14,z);p.setY(i,(fbm(x*.5,3,z*.5)-.5)*.22+.03*noise(x*3,1,z*3)-far*.7+ss(-30,-36,z)*1.1);const n=fbm(x*.9,5,z*.9),q=noise(x*.35+9,2,z*.35);k.set('#a5622e').multiplyScalar(.62+.7*n);const gr=cl(ss(.55,.7,q)*ss(5,9,Math.abs(z)+Math.max(0,Math.abs(x)-7))+ss(-31,-34,z));k.lerp(new T.Color('#55781f').multiplyScalar(.7+.7*n),gr);c.set([k.r,k.g,k.b],i*3)}
 g.setAttribute('color',new T.BufferAttribute(c,3));g.computeVertexNormals();const bt=canvasTex(512,512,(c,w,h)=>{c.fillStyle='#808080';c.fillRect(0,0,w,h);for(let i=0;i<5000;i++){const v=R()*255|0;c.fillStyle=`rgba(${v},${v},${v},.35)`;c.beginPath();c.arc(R()*w,R()*h,R()*4,0,7);c.fill()}},[60,50]);add(new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,roughness:1,bumpMap:bt,bumpScale:3}))).receiveShadow=true}
const water=add(new T.Mesh(new T.PlaneGeometry(160,24),new T.MeshPhysicalMaterial({color:'#6f7fae',roughness:.12,metalness:.35,envMapIntensity:2})));water.rotation.x=-Math.PI/2;water.position.set(0,-.32,-22);
// mesas and forest
for(const[x,z,w,h]of[[-16,-85,17,15],[20,-92,24,12],[48,-88,16,17],[-52,-90,20,13]]){const g=new T.CylinderGeometry(.72,1.35,1,60,12),p=g.attributes.position;for(let i=0;i<p.count;i++){const a=Math.atan2(p.getZ(i),p.getX(i)),f=1+.25*(noise(a*4+x,p.getY(i)*2,1)-.5)+.1*(noise(a*14+x,0,2)-.5);p.setX(i,p.getX(i)*f);p.setZ(i,p.getZ(i)*f)}g.computeVertexNormals();const m=add(new T.Mesh(g,new T.MeshStandardMaterial({color:'#8a4f78',roughness:1})));m.position.set(x,h/2-1,z);m.scale.set(w,h,w*.6)}
{const g=rock(1,3,'#fff',3,.5).geometry;g.deleteAttribute('color');const N=420,m=new T.InstancedMesh(g,new T.MeshStandardMaterial({roughness:.95}),N),o=new T.Object3D(),k=new T.Color();for(let i=0;i<N;i++){const z=-35-R()*32,b=1.4+R()*2.2;o.position.set((R()-.5)*120,b*.6+R()*(1.4+(-z-35)*.09),z);o.scale.set(b*1.2,b*.85,b);o.rotation.y=R()*6;o.updateMatrix();m.setMatrixAt(i,o.matrix);k.setHSL(.24+R()*.09,.5,.17+R()*.13);m.setColorAt(i,k)}add(m)}
// leaves
function frond(L,wd,droop,n=22){const v=[],c=[],ix=[],k=new T.Color();const P=t=>V(0,L*(.75*t-droop*t*t),L*t*.85);for(let i=0;i<n;i++){const t=.06+.94*i/n,p=P(t),l=wd*Math.sin(Math.PI*(t*.86+.1))**.8,wb=L/n*.55;for(const s of[-1,1]){const b=v.length/3;const tip=p.clone().add(V(s*l,-l*.28,l*.5));v.push(p.x,p.y,p.z-wb*.5,p.x,p.y+.004,p.z+wb,p.x+s*l*.55,p.y+.02*L,p.z+l*.2+wb*.9,tip.x,tip.y,tip.z,p.x+s*l*.5,p.y-.03*l,p.z+l*.25-wb*.6);for(const q of[.55,.8,1,1.35,.8]){k.set('#6a9a1e').multiplyScalar(q*(.8+.3*t));c.push(k.r,k.g,k.b)}s>0?ix.push(b,b+1,b+2,b,b+2,b+4,b+4,b+2,b+3):ix.push(b,b+2,b+1,b,b+4,b+2,b+4,b+3,b+2)}}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(v,3));g.setAttribute('color',new T.Float32BufferAttribute(c,3));g.setIndex(ix);g.computeVertexNormals();return g}
const lm=new T.MeshStandardMaterial({vertexColors:true,side:T.DoubleSide,roughness:.6}),fg=frond(1,.27,.55),pg=frond(2.6,.55,.85,30),plants=[];
function fern(x,z,sc,y=0){const g=new T.Group();for(let i=0;i<13;i++){const m=new T.Mesh(fg,lm);m.rotation.set(-(i%3)*.28,i*2.4,0,'YXZ');m.scale.setScalar(.75+.4*R());m.castShadow=true;m.receiveShadow=true;g.add(m)}g.position.set(x,y,z);g.scale.setScalar(sc);add(g);plants.push([g,R()*6]);return g}
function palm(x,z,h){const g=new T.Group(),L=new Loft(26,12,new T.MeshStandardMaterial({color:'#6b4526',roughness:.95}));const b=(R()-.5)*1.6;L.pose([V(0,-.3,0),V(b*.2,h*.35,0),V(b*.6,h*.7,0),V(b,h,0)],[.3,.21,.18,.17],[.3,.21,.18,.17],null,V(0,0,1));g.add(L.mesh);const t=new T.Group();t.position.set(b,h,0);for(let i=0;i<14;i++){const m=new T.Mesh(pg,lm);m.rotation.set(-(i%2)*.4+.1,i*2.4,0,'YXZ');m.castShadow=true;t.add(m)}g.add(t);g.position.set(x,0,z);add(g);plants.push([t,R()*6])}
[[-13,-9,7],[7,-12,8],[12,-10,6.5],[-4,-34,8],[4,-36,9],[-19,-14,8],[15,-33,9],[-11,-35,8]].forEach(a=>palm(...a));
[[-7.2,-2.9,1.5],[-9.6,5.6,1.4],[-6.3,-4.5,1.7],[-3,-6,1.4],[2,-7,1.6],[5,-6.5,1.5],[8,-6,1.8],[-10,4.6,1.7],[4.5,6.5,1.2],[-1,7.4,1.1],[10,-7,1.5],[-5,-8,1.5]].forEach(a=>fern(...a));
for(let i=0;i<46;i++){const x=(R()-.5)*30,z=(R()-.5)*18-1,b=.06+R()*R()*.45;if((Math.abs(z)<2.1&&x>-8&&b>.12)||(Math.abs(x+.4)<1.6&&Math.abs(z+8.2)<1.5))continue;const k=add(rock([b*1.2,b*.75,b],i,'#8a6a50',2));k.position.set(x,.02,z)}
// cave
const dome=[],arch=[];const cave=add(new T.Group());cave.position.set(-9.6,0,0);
for(let i=0;i<9;i++){const a=-.25+i/8*3.64,b=.95+.3*noise(i*3,1,1);const k=add(rock([b*1.15,b,b],i+20,'#8d6248'),cave);k.position.set((noise(i,2,2)-.5)*.5,Math.sin(a)*2.55+.25,Math.cos(a)*2.35);arch.push([k,k.position.clone()])}
for(const[x,y,z,b]of[[-1.7,1.2,2.5,2],[-1.7,1.2,-2.5,2],[-1.8,3.5,0,2.2],[-3.4,2,0,2.6],[-3,4.4,1.4,1.8],[-3,4.2,-1.8,1.9],[-3.6,1,3,2.2]]){const k=add(rock(b,x*3+z,'#7d5640'),cave);dome.push(k);k.position.set(x,y,z)}
{const m=add(new T.Mesh(new T.PlaneGeometry(6,5),new T.MeshStandardMaterial({color:'#1a0f0c',roughness:1})),cave);m.rotation.y=Math.PI/2;m.position.set(-.95,2,0)}
const fence=add(new T.Group(),cave);const wood=new T.MeshStandardMaterial({color:'#8a5128',roughness:.9,bumpMap:canvasTex(256,256,(c,w,h)=>{for(let i=0;i<300;i++){const v=R()*255|0;c.fillStyle=`rgb(${v},${v},${v})`;c.fillRect(R()*w,0,1+R()*3,h)}}),bumpScale:4}),thorn=new T.MeshStandardMaterial({color:'#d8a868',roughness:.6}),vine=new T.MeshStandardMaterial({color:'#7d8a22',roughness:.8});
const tg=new T.ConeGeometry(.03,.2,7);tg.translate(0,.1,0);
function stick(a,b,rad){const d=b.clone().sub(a),n=a.clone().lerp(b,.5).add(V(.05,(R()-.5)*.14,(R()-.5)*.14)),L=new Loft(14,10,wood);L.pose([a,n,b],[rad,rad*.85,rad*.7],[rad,rad*.85,rad*.7],null,V(1,.01,0));fence.add(L.mesh);const c=new T.CatmullRomCurve3([a,n,b]);const N=Math.floor(d.length()*4.2);for(let i=0;i<N;i++){const p=c.getPoint((i+.5)/N),q=V(R()*1.2-.1,R()-.5,R()-.5);const u=d.clone().normalize();q.addScaledVector(u,-q.dot(u)).normalize();const m=new T.Mesh(tg,thorn);m.position.copy(p).addScaledVector(q,rad*.6);m.quaternion.setFromUnitVectors(V(0,1,0),q);m.castShadow=true;fence.add(m)}}
const X=1.05;for(const q of[[0,-1.5,3,-1.25],[0,1.35,3.1,1.0],[0,-.75,1.0,-1.9],[.95,-1.95,1.02,1.95],[.35,-1.9,.6,1.9],[2.15,-1.9,2.25,1.9],[2.7,-1.5,2.55,1.5],[1.2,-1.9,2.5,-.6],[2.4,.55,.5,1.95],[0,.55,.95,1.5],[1.75,-1.95,1.5,-.72],[1.5,.72,1.9,1.95],[0,.1,1,-.45]])stick(V(X+(R()-.5)*.12,q[0],q[1]),V(X+(R()-.5)*.12,q[2],q[3]),.062+R()*.02);
for(const[y,z]of[[.98,-1.45],[.99,1.25],[2.2,-1.33],[2.22,1.1],[.45,1.3],[.47,-1.45]])for(let i=0;i<3;i++){const m=new T.Mesh(new T.TorusGeometry(.1,.022,8,16),vine);m.position.set(X,y+(i-1)*.035,z);m.rotation.set(R()*.5,.6+i*.7,i*.9);fence.add(m)}
const az=add(makeAziz());az.position.set(-9.02,0,0);az.rotation.y=Math.PI/2;
const fl=new T.PointLight('#ffd0a0',5,4,1.6);fl.position.set(-7.3,1.9,1.1);s.add(fl);
let fish,fish2;
{const bm=new T.MeshStandardMaterial({color:'#f3ead2',roughness:.5}),g=add(new T.Group()),C=(l,q)=>{const m=new T.Mesh(new T.CapsuleGeometry(q,l,4,8),bm);m.castShadow=true;g.add(m);return m};C(.75,.018).rotation.z=Math.PI/2;for(let i=0;i<7;i++)for(const k of[-1,1]){const l=.2-.02*i,m=C(l,.011);m.position.set(-.22+i*.085,.02,k*l*.5);m.rotation.set(Math.PI/2,0,0);m.rotation.z=k*.35}
 const h=new T.Mesh(new T.SphereGeometry(.12,20,14),bm);h.scale.set(1.25,.55,.85);h.position.set(-.45,.03,0);h.castShadow=true;g.add(h);const e=new T.Mesh(new T.SphereGeometry(.03,10,8),new T.MeshBasicMaterial({color:'#1a100c'}));e.position.set(-.47,.09,.04);g.add(e);for(const k of[-1,1]){const m=C(.2,.016);m.position.set(.47,.02,k*.07);m.rotation.set(Math.PI/2,0,-k*.8+Math.PI/2*0)}g.position.set(-6.55,.09,.55);g.rotation.y=.5;g.scale.setScalar(1.35);fish=g;fish2=add(g.clone());fish2.scale.setScalar(.62)}
const rex=add(makeRex());rex.rotation.y=-Math.PI/2;
// dust and breath puffs: deterministic in t
const pt=canvasTex(128,128,(c)=>{const g=c.createRadialGradient(64,64,0,64,64,64);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.5,'rgba(255,255,255,.4)');g.addColorStop(1,'rgba(255,255,255,0)');c.fillStyle=g;c.fillRect(0,0,128,128)});
const puffs=[...Array(70)].map(()=>{const m=new T.Sprite(new T.SpriteMaterial({map:pt,transparent:true,depthWrite:false}));s.add(m);return m});
const motes=[...Array(60)].map(()=>{const m=new T.Sprite(new T.SpriteMaterial({map:pt,color:'#ffe0a0',transparent:true,opacity:.6,depthWrite:false}));m.scale.setScalar(.02+R()*.03);s.add(m);return[m,R(),R(),R()]});
const T0=7,ST=3.0; // rex enters at T0
const X0=8.5,prog=t=>{const u=cl((t-T0)/3.1);return X0*(u*1.0-.5*u*u*u*u*(1)+0)/.5*.5/.5*.5}; // eased travel
const rexX=t=>X0-X0*Math.min(1,prog(t)/prog(T0+3.1));
const steps=[];{let last=[0,0];for(let t=T0;t<T0+3.2;t+=1/60){const d=X0-rexX(t);[0,.5].forEach((o,i)=>{const f=((d/ST+o)%1),n=Math.floor(d/ST+o);if(n>last[i]){steps.push([t,rexX(t)-1,i?.9:-.9]);last[i]=n}})}}
const shakeT=[.8,1.9,3.0,4.1,5.2,6.3,...steps.map(a=>a[0])];
const shake=t=>shakeT.reduce((a,q)=>a+(t>q&&t<q+.7?Math.exp(-(t-q)*6)*Math.sin((t-q)*42):0),0);
function look(p,q,f){cam.position.copy(p);cam.fov=f;cam.updateProjectionMatrix();cam.lookAt(q)}
const blinkAt=(t,a)=>a.reduce((m,q)=>Math.max(m,1-Math.min(1,Math.abs(t-q)/.09)),0);
const draw1=t=>{const x=rexX(t),d=X0-x,stop=ss(T0+2.7,T0+3.2,t),sh=shake(t);
 const foot=o=>{const f=(d/ST+o)%1;let z,y=0,r=0;if(f<.6)z=lerp(.95,-.85,f/.6);else{const q=(f-.6)/.4;z=lerp(-.85,.95,q*q*(3-2*q));y=Math.sin(q*Math.PI)*.75;r=Math.sin(q*Math.PI)*.7*(1-q*1.3)}const e=o?.55:-.5;return{z:lerp(z,e,stop),y:y*(1-stop),r:r*(1-stop)}};
 const walk=1-stop,ph=d/ST*2*Math.PI;
 // acting: roar 10.2-11.9, look 12-13.5, snap 14.6 & 15.6, sniff from 16.75
 const roar=ss(9.9,10.4,t)*ss(12.0,11.5,t),sn=ss(16.4,17.9,t),snap=a=>ss(a-.35,a-.05,t)*ss(a+.1,a+.03,t),jaw=.1+.06*Math.sin(t*2.2)+.62*roar+.62*Math.max(snap(14.75),snap(15.75))+(t<9.9?.12:0);
 const head={x:Math.sin(ph)*.15*walk+.25*Math.sin(t*.9)*(1-sn),y:5.25+.16*Math.sin(ph*2)*walk+.05*Math.sin(t*2)+.35*roar,z:3.95+.25*roar-.35*Math.max(snap(14.75),snap(15.75)),rx:.16-.42*roar+.03*Math.sin(t*2)+.05*walk*Math.sin(ph*2+1),ry:.12*Math.sin(t*.8)+ss(12,12.8,t)*.45*(1-ss(16.3,17,t)),rz:.05*Math.sin(t*1.3)+roar*.05*Math.sin(t*38)};
 const sf=Math.sin(t*9)*.035*sn;head.x=lerp(head.x,-.25+.4*Math.sin((t-17)*1.1),sn);head.y=lerp(head.y,.78+sf,sn);head.z=lerp(head.z,4.35+.12*Math.sin((t-17)*1.7),sn);head.rx=lerp(head.rx,.27+sf,sn);head.ry=lerp(head.ry,.18*Math.sin((t-17)*1.1+.6),sn);head.rz=lerp(head.rz,.06*Math.sin(t),sn);
 rex.position.x=x;rex.visible=t>=T0;
 rex.pose({t,hip:lerp(3.62+.1*Math.sin(ph*2+.6)*walk+.03*Math.sin(t*2),3.2,sn),pitch:lerp(.05+.1*roar,-.5,sn),sway:.1*Math.sin(ph)*walk,breath:.04*Math.sin(t*2.2),head,jaw:lerp(jaw,.06+.03*Math.sin(t*9),sn),tail:t*1.5,taily:lerp(.0,.35,sn)+.1*roar,fl:foot(0),fr:foot(.5),arm:1,blink:blinkAt(t,[9.4,13,16.5,19.2,21.6])});
 // Aziz
 const gulp=ss(4.8,5.3,t),dart=t<3?Math.sin(Math.floor(t*1.7)*2.3):.75;const end=t>22&&t<24.3;
 az.position.set(-9.02,0,0);az.rotation.y=Math.PI/2;az.pose({t,fear:end?1.4:.5+gulp*.7,lx:end?.1+.2*Math.sin(t*3):lerp(dart*.9,.2,gulp),ly:end?-.45:.1+.2*gulp,wide:1+.1*gulp+(end?.05:0),pup:1-.3*gulp-(end?.08:0),blink:blinkAt(t,[1.4,3.1,3.35,4.7,22.9]),m:end||t>5.1?'open':'grit',open:end?.8+.2*Math.sin(t*9):ss(5.1,5.4,t),ry:end?.05:lerp(.25*Math.sin(t*1.1),0,gulp),rx:.05*Math.sin(t*1.6),rz:.05*Math.sin(t*.9),by:.02*gulp,hz:lerp(-.04,.05,ss(3,5,t))-.05*ss(5,5.3,t),hl:V(-.3,1.0,.42),hr:V(.3,1.0,.42)});
 const cs=ss(16.75,16.76,t);
 if(t<T0){const u=ss(0,7,t);look(V(lerp(-4.7,-5.7,u),1.75+sh*.03,lerp(1.5,.5,u)),V(-9.1,1.5+sh*.04,0),lerp(38,34,u));sun.position.set(-1,11,9);sun.target.position.set(-9,1,0)}
 else if(t<11.95){const u=ss(T0,11.95,t);look(V(lerp(-7.5,-9,u),lerp(1.1,1.4,u)+sh*.05,lerp(12,12.5,u)),V(x-3.55,lerp(3.3,3.7,u)+sh*.08,0),lerp(50,48,u));sun.position.set(-9,14,11);sun.target.position.set(0,1,0)}
 else if(t<13.5){const u=(t-11.95)/1.55;look(V(lerp(-5,-1,u),2.4,24),V(lerp(-2.6,1.4,u),3.4,0),45);sun.position.set(-9,14,11);sun.target.position.set(0,1,0)}
 else if(t<16.75){const u=ss(13.5,16.75,t);look(V(lerp(-10.4,-9.8,u),lerp(4.1,4.4,u)+sh*.04,lerp(4.4,3.7,u)),V(-4.6,5.15,.55),lerp(47,42,u));sun.position.set(-11,14,9);sun.target.position.set(-3,2,0)}
 else if(t<20){const u=ss(16.75,20,t);look(V(lerp(-9.4,-8.6,u),lerp(1.9,1.05,u),lerp(6.2,4.6,u)),V(-5.2,lerp(3.1,1.3,ss(16.75,18.2,t)),.1),lerp(56,50,u));sun.position.set(-11,13,11);sun.target.position.set(-4,0,0)}
 else if(t<22){const u=ss(20,22,t);look(V(lerp(-8.1,-7.7,u),lerp(.95,.8,u),lerp(3.5,3.0,u)),V(-6.1,.62,.2),46);sun.position.set(-11,13,11);sun.target.position.set(-5,0,0)}
 else{const u=ss(22,24.5,t);look(V(lerp(-5.8,-6.6,u),1.6,lerp(.9,.4,u)),V(-9.1,1.45,0),lerp(37,34,u));sun.position.set(-1,11,9);sun.target.position.set(-9,1,0)}
 finish(t,sn,steps)};
function finish(t,sn,steps,k){ fl.intensity=k!==undefined?k:(t<T0||(t>=22&&t<24.25))?5:1.5;
 plants.forEach(([g,q])=>{g.rotation.z=.035*Math.sin(t*1.4+q);g.rotation.x=.025*Math.sin(t*1.1+q*2)});
 motes.forEach(([m,a,b,c],i)=>m.position.set(-9+a*10+.4*Math.sin(t*.5+i),.3+((b*4+t*.12)%4),-2+c*6));
 let n=0;puffs.forEach(m=>m.visible=false);const puff=(p,sz,o,c)=>{if(n<puffs.length){const m=puffs[n++];m.visible=true;m.position.copy(p);m.scale.setScalar(sz);m.material.opacity=o;m.material.color.set(c)}};
 for(const[q,X,Z]of steps){const a=t-q;if(a>0&&a<1.1)for(let i=0;i<12;i++){const b=i*.524;puff(V(X+Math.cos(b)*(.4+a*1.3),.12+a*.45,Z+Math.sin(b)*(.4+a*1.1)),.5+a*1.1,.33*(1-a/1.1),'#d9a066')}}
 if(sn>.8){const tip=rex.headG.localToWorld(V(0,.3,2.35));for(let i=0;i<14;i++){const a=(t*.9+i/14)%1,sd=i%2?1:-1;puff(tip.clone().add(V(-.1-a*.75,-.1+a*.28,sd*(.16+a*.4))),.12+a*.42,.38*(1-a)*Math.max(0,Math.sin(t*4.5-a*2)),'#fff')}}
 r.render(s,cam)}
// ---------- cave interior set, far from the main set
const IN=add(new T.Group());IN.position.set(200,0,0);
function slab(w,h,seg,amp,col){const g=new T.PlaneGeometry(w,h,seg,seg),p=g.attributes.position,c=new Float32Array(p.count*3),k=new T.Color();for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),n=fbm(x*1.1+7,y*1.1,4),e=noise(x*4,y*4,2);const flat=Math.exp(-(((x-.75)/.55)**4+((y+.55)/.5)**4));p.setZ(i,((n-.5)*2+.18*(e-.5))*amp*(1-.93*flat)+amp*2.2*ss(1.5,3.6,Math.abs(x))+amp*1.5*ss(.9,2.4,y));k.set(col).multiplyScalar(.5+.9*n+.15*e);c.set([k.r,k.g,k.b],i*3)}g.setAttribute('color',new T.BufferAttribute(c,3));g.computeVertexNormals();const m=new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,roughness:.95}));m.receiveShadow=true;return m}
{const w=slab(9,6,150,.42,'#a5683f');w.position.set(0,2,-.95);IN.add(w);const f=slab(10,9,90,.06,'#8a5230');f.rotation.x=-Math.PI/2;f.position.set(0,0,2);IN.add(f);for(let i=0;i<9;i++){const b=.16+.22*R(),k=rock([b*1.2,b*.8,b],i+60,'#8d6248',2);k.position.set((i%2?1:-1)*(.95+R()*1.3),b*.3,-.45+R()*.5);IN.add(k)}}
const tally=[...Array(7)].map((_,i)=>{const m=new T.Mesh(new T.CapsuleGeometry(.014,.2,6,10),new T.MeshStandardMaterial({color:'#24110a',roughness:1}));m.position.set(.9-i*.085-(i>4?.05:0),1.32+.015*Math.sin(i*3),-.93);m.rotation.z=.12*Math.sin(i*2.4);IN.add(m);return m});
const key=new T.SpotLight('#ffcf9a',0,14,.75,.7,1.2);key.position.set(198.2,3.2,3.6);key.target.position.set(200.1,.9,-.4);key.castShadow=true;key.shadow.mapSize.set(1024,1024);key.shadow.bias=-.001;s.add(key,key.target);
const blue=new T.PointLight('#7f8dff',0,9,1.4);blue.position.set(202.4,2.2,1.2);s.add(blue);
// riverside digging set
const DX=-1.5,DZ=-8.4,gy=gh(DX,DZ),hole=add(new T.Group());hole.position.set(DX+1.0,gh(DX+1,DZ)+.07,DZ+.1);
const dm=new T.MeshStandardMaterial({color:'#6b3714',roughness:1});{const d=new T.Mesh(new T.CircleGeometry(.42,36),new T.MeshStandardMaterial({color:'#2a130a',roughness:1}));d.rotation.x=-Math.PI/2;d.scale.set(1.2,.8,1);d.position.y=.015;hole.add(d);for(let i=0;i<34;i++){const a=i/34*6.283,b=.05+.05*R(),k=rock(b,i+90,'#7d4218',1,.3,0);k.position.set(Math.cos(a)*.52,.03,Math.sin(a)*.36);hole.add(k)}}
const mound=add(rock([.5,.3,.38],140,'#7d4218',3,.3,0),hole);mound.position.set(.95,.02,-.15);const fill=add(rock([.5,.13,.33],141,'#7d4218',3,.3,0),hole);fill.position.y=0;
const clods=[...Array(16)].map((_,i)=>add(rock(.03+.035*R(),i+150,'#7d4218',1,.3,0),hole));
const stk=new T.Group();{const m=new T.Mesh(new T.CylinderGeometry(.022,.032,1.05,12),wood);m.position.y=-.38;m.castShadow=true;stk.add(m);const b=new T.Mesh(new T.CylinderGeometry(.07,.045,.2,8),wood);b.scale.z=.35;b.position.y=-.9;b.castShadow=true;stk.add(b)}s.add(stk);
// parasaurolophus herd wading at the far shore
function para(){const g=new T.Group(),mt=new T.MeshStandardMaterial({vertexColors:true,roughness:.7}),col=(k,u,sn)=>{k.set('#b8844a').lerp(new T.Color('#6f4a2c'),ss(0,.8,sn)*.8);k.lerp(new T.Color('#e6cf9e'),ss(-.2,-.8,sn))};const B=new Loft(60,22,mt,col);g.add(B.mesh);const hd=new T.Group(),S=new T.SphereGeometry(1,18,14),hm=new T.MeshStandardMaterial({color:'#b8844a',roughness:.7}),cm=new T.MeshStandardMaterial({color:'#d0622a',roughness:.6});const ad=(m,x,y,z,a,b,c,rx=0)=>{const o=new T.Mesh(S,m);o.position.set(x,y,z);o.scale.set(a,b,c);o.rotation.x=rx;hd.add(o)};ad(hm,0,0,.1,.2,.24,.36);ad(hm,0,-.08,.45,.15,.12,.26);ad(cm,0,.27,-.5,.09,.13,.62,.42);ad(new T.MeshBasicMaterial({color:'#120a06'}),.17,.06,.2,.03,.04,.04);ad(new T.MeshBasicMaterial({color:'#120a06'}),-.17,.06,.2,.03,.04,.04);g.add(hd);
 const lg=[[-.4,.1],[.4,.1],[-.3,1.5],[.3,1.5]].map(([x,z],i)=>{const L=new Loft(14,10,mt,col);g.add(L.mesh);return{x,z,i,L}});
 g.pose=(t,q)=>{const dn=.5+.5*Math.sin(t*.7+q),hy=lerp(2.75,1.2,dn),hz=lerp(2.9,3.2,dn);B.pose([V(Math.sin(t+q)*.4,2.1,-3.4),V(Math.sin(t+q)*.15,2.15,-1.8),V(0,2.2,0),V(0,2.05,1.5),V(0,lerp(2.6,1.8,dn),2.35),V(0,hy,hz-.15)],[.03,.36,.82,.72,.38,.2],[.03,.42,.95,.78,.4,.22],[.03,.4,.92,.8,.4,.22]);hd.position.set(0,hy,hz);hd.rotation.x=lerp(.15,.75,dn);for(const l of lg){const w=.1*Math.sin(t*.6+q+l.i);l.L.pose([V(l.x,1.9,l.z),V(l.x*1.1,1.0,l.z+(l.z<1?.25:-.05)+w*.4),V(l.x*1.1,-.1,l.z+w)],[.42,.22,.16],[.46,.24,.17],null,V(0,0,1))}};return g}
const herd=[[-5.2,-28,.25,1.0],[1.6,-29,-.3,1.15],[6.5,-31,.2,.9]].map(([x,z,ry,k],i)=>{const g=add(para());g.position.set(x,-.45,z);g.rotation.y=ry+Math.PI/2;g.scale.setScalar(k);return[g,i*2.1]});
// second walk: the rex leaves
const LV=41.4,lx=t=>.5+Math.max(0,t-LV)*2.5,steps2=[];{let last=[0,0];for(let t=LV;t<44.6;t+=1/60){const d=lx(t)-.5;[0,.5].forEach((o,i)=>{const n=Math.floor(d/ST+o);if(n>last[i]){steps2.push([t,lx(t)+1,i?-.9:.9]);last[i]=n}})}}
const gait=(d,o)=>{const f=(d/ST+o)%1;if(f<.6)return{z:lerp(.95,-.85,f/.6),y:0,r:0};const q=(f-.6)/.4;return{z:lerp(-.85,.95,q*q*(3-2*q)),y:Math.sin(q*Math.PI)*.75,r:Math.sin(q*Math.PI)*.7*(1-q*1.3)}};
const still={fl:{z:.55,y:0,r:0},fr:{z:-.5,y:0,r:0}},eyeL=V();
function mode(inside){dome.forEach(k=>k.visible=true);arch.forEach(([k,p])=>k.position.copy(p));fl.intensity=1.5;fl.position.set(-7.3,1.9,1.1);sun.intensity=inside?0:3.1;rim.intensity=inside?0:2.2;s.environmentIntensity=inside?.22:.55;key.intensity=inside?30:0;blue.intensity=inside?7:0;s.fog.near=42}
const bump=(t,a,w)=>Math.max(0,1-Math.abs(t-a)/w);
window.draw=t=>{fence.position.set(0,0,0);fence.rotation.set(0,0,0);stk.visible=hole.visible=fish2.visible=false;fish.visible=true;rex.rotation.y=-Math.PI/2;az.visible=true;herd.forEach(([g])=>g.visible=false);mode(false);
 if(t<24.25)return draw1(t);
 rex.visible=true;let sn=0,st=[];sun.position.set(-11,13,11);sun.target.position.set(-4,0,0);
 const S0={t,hip:3.2+.03*Math.sin(t*2),pitch:-.5,breath:.05*Math.sin(t*2.4),tail:t*1.5,taily:.35,arm:.4,...still,blink:blinkAt(t,[26.3,31,40.7])};
 if(t<27.75){ // sniffing, low front angle
  sn=1;const u=ss(24.25,27.75,t),sf=Math.sin(t*9)*.035;az.visible=false;rex.position.x=0;rex.pose({...S0,jaw:.05+.03*Math.sin(t*9),head:{x:-.2+.35*Math.sin((t-24)*1.2),y:.82+sf,z:4.4+.12*Math.sin((t-24)*1.9),rx:.25+sf,ry:.2*Math.sin((t-24)*1.2+.6),rz:.06*Math.sin(t)}});
  look(V(lerp(-8.3,-8.0,u),lerp(.8,1.0,u),lerp(4.6,3.9,u)),V(-5.75,1.4,.15),lerp(50,46,u))}
 else if(t<30.25){ // crawling back, freezing
  mode(true);rex.visible=false;const u=ss(27.75,29.3,t),c=(t-27.75)*7,k=1-ss(29.1,29.4,t),z=lerp(1.35,-.28,u);az.position.set(200,.03,z);az.rotation.y=-.12;const w=Math.sin(c)*.13*k;
  az.pose({t,fear:1.1,hip:.15,lean:-.28,kup:2.2,m:'grit',lx:.1,ly:-.05,wide:1.06,pup:.75,by:.02,rx:.18,blink:blinkAt(t,[28.5,29.8]),fl:V(-.17,.05,.46+w),fr:V(.17,.05,.46-w),hl:V(-.3,.11,-.12-w),hr:V(.3,.11,-.12+w)});
  tally.forEach((m,i)=>m.visible=i<6);look(V(200.35,1.15,3.9),V(200,lerp(.62,.68,u),lerp(.6,-.3,u)),lerp(37,31,ss(28.5,30.25,t)));
  fl.intensity=0}
 else if(t<34.75){ // snout into the thorn wall
  az.visible=false;const pov=t<32.35,j=pov?bump(t,31.0,.28)+bump(t,31.75,.3):0,hurt=ss(32.35,32.6,t)*ss(34.7,34.2,t),q=hurt*Math.sin((t-32.35)*17);
  const come=ss(30.25,30.85,t);rex.position.x=lerp(-1.2,-2.05,come)-.22*j+hurt*.75;
  rex.pose({...S0,hip:3.25,pitch:-.42,jaw:.08+.14*j+hurt*(.28+.12*Math.sin(t*11)),head:{x:.05+q*.42,y:1.12+.06*Math.sin(t*3)+hurt*.7,z:4.3,rx:.06-hurt*.18,ry:q*.42,rz:q*.22+.06*j}});
  const h=j+(t>32.35?Math.exp(-(t-32.35)*3):0);fence.position.x=-.05*h;fence.rotation.z=.02*h*Math.sin(t*50);
  if(pov){dome.forEach(k=>k.visible=false);arch.forEach(([k,p])=>k.position.set(p.x,p.y*1.22+.1,p.z*1.38));sun.position.set(-3,13,12);look(V(-10.42,1.42+.02*Math.sin(t*2),.12),V(-7.5,1.55,0),lerp(66,60,ss(30.25,32.3,t)));s.environmentIntensity=.6;fl.intensity=3;cam.position.x+=.03*h*Math.sin(t*44)}
  else{const u=ss(32.35,34.75,t);look(V(lerp(-9.1,-8.4,u),2.1,lerp(7.4,6.6,u)),V(-6.7,2.1,0),lerp(50,46,u))}
  if(t>32.35)sn=.95}
 else if(t<38){ // holding his breath
  mode(true);rex.visible=false;const u=ss(34.75,38,t);az.position.set(200,.03,-.42);az.rotation.y=.12;az.pose({t,fear:.9,sweat:true,hip:.15,lean:-.05,kup:2.2,m:'puff',lx:.75*Math.sin((t-34.75)*1.5+.6),ly:.1,ba:.42,by:.012,wide:1.05,pup:.85,blink:blinkAt(t,[35.9,37.3]),br:1.2,fl:V(-.13,.05,.36),fr:V(.13,.05,.36),hl:V(-.12,.36,.3),hr:V(.12,.36,.3),rx:.05});
  tally.forEach((m,i)=>m.visible=i<6);look(V(200+lerp(.35,.12,u),1.05,lerp(2.5,1.75,u)),V(200,lerp(.8,.88,u),-.4),lerp(36,31,u));fl.intensity=0;
  let n=0} 
 else if(t<39){ // the eye
  az.visible=false;rex.position.x=-2.75;const d=.12*Math.sin((t-38)*3);rex.pose({...S0,hip:3.25,pitch:-.42,jaw:.05,blink:blinkAt(t,[38.55]),head:{x:-.55+d,y:.95,z:4.2,rx:0,ry:1.22,rz:0}});
  dome.forEach(k=>k.visible=false);arch.forEach(([k,p])=>k.position.set(p.x,p.y*1.22+.1,p.z*1.38));rex.updateMatrixWorld(true);eyeL.set(-.55,.62,.93);rex.headG.localToWorld(eyeL);look(V(-10.35,1.6,.1),V(eyeL.x,eyeL.y,eyeL.z-d*.5),lerp(37,31,ss(38,39,t)));sun.position.set(-3,13,12);fl.position.set(-9.6,1.9,.5);fl.intensity=7}
 else if(t<LV){ // crunch
  sn=t<39.7?.9:0;az.visible=false;const b=ss(39,39.55,t),ch=t>39.6?Math.abs(Math.sin((t-39.6)*8.5)):.8*b,lift=ss(39.75,40.5,t);rex.position.x=-.55;fish.visible=t<39.65;rex.pose({...S0,jaw:.05+.42*ch*(t<39.6?1:.75),head:{x:-.45+.05*Math.sin(t*8),y:lerp(.95,.42,b)+1.5*lift,z:4.2,rx:lerp(.2,.32,b)-.3*lift,ry:.12*Math.sin(t*2),rz:.07*Math.sin(t*8.5)*lift}});
  look(V(-8.7,1.15,4.7),V(-6.25,lerp(1.0,1.9,lift),.1),52)}
 else if(t<44.5){ // walking off into the sunrise
  az.visible=false;fish.visible=false;st=steps2;const x=lx(t),d=x-.5,ph=d/ST*2*Math.PI,sh=steps2.reduce((a,[q])=>a+(t>q&&t<q+.7?Math.exp(-(t-q)*6)*Math.sin((t-q)*42):0),0);rex.rotation.y=Math.PI/2-.12;rex.position.x=x;
  rex.pose({t,hip:3.62+.1*Math.sin(ph*2+.6),pitch:.05,sway:.12*Math.sin(ph),head:{x:Math.sin(ph)*.15+.5*ss(42.6,43.4,t),y:5.25+.16*Math.sin(ph*2),z:3.95,rx:.1,ry:.55*ss(42.6,43.4,t),rz:0},jaw:.08,tail:t*3,taily:.1,fl:gait(d,0),fr:gait(d,.5),arm:1});
  sun.position.set(-6,14,12);sun.target.position.set(3,1,0);look(V(-9.6,1.25+sh*.05,8.6),V(lerp(1.3,4.6,ss(LV,44.5,t)),3.0+sh*.08,-.3),54)}
 else if(t<47){ // breathes again
  mode(true);rex.visible=false;const o=ss(44.9,45.3,t),r2=ss(45.9,46.3,t),b=Math.sin((t-44.5)*4);az.position.set(200,.03,-.35);az.rotation.y=.1;az.pose({t,fear:lerp(.5,0,o),sweat:t<46,hip:.15+.01*b*o,lean:-.05-.12*o*(1-r2),kup:2.2,m:o<.3?'puff':r2>.5?'smile':'open',open:.45+.3*b,lx:.15,ly:.1*(1-r2),ba:lerp(.4,.12,o),by:.02*o,blink:Math.max(blinkAt(t,[46.5]),.75*o*(1-r2)),br:1+b,rx:-.12*o*(1-r2),fl:V(-.15,.05,.42),fr:V(.15,.05,.42),hl:V(-.3,.115,-.08),hr:V(.3,.115,-.08)});
  tally.forEach((m,i)=>m.visible=i<6);look(V(200.25,1.05,3.1),V(200,.72,-.35),lerp(36,33,ss(44.5,47,t)));fl.intensity=0}
 else if(t<55.5){ // burying the bones by the river
  rex.visible=false;fish.visible=false;hole.visible=stk.visible=true;herd.forEach(([g,q])=>{g.visible=true;g.pose(t,q)});sun.position.set(-7,12,3);sun.target.position.set(DX,0,DZ);
  const bury=t>=52.2,c=(t-47)*4.2,dg=Math.sin(c),dn=.5-.5*dg;az.position.set(DX,gy,DZ);az.rotation.y=Math.PI/2-.28;
  const tip=V(.1,-.02+.16*(1-dn),.88+.12*dg),top=V(-.02,.93-.1*dn,.2+.06*dg),dir=top.clone().sub(tip).normalize(),hA=tip.clone().addScaledVector(dir,.92),hB=tip.clone().addScaledVector(dir,.6);
  az.pose({t,lean:.55+.12*dn,hip:.5-.03*dn,hz:-.06,m:bury&&t>54.2?'smile':'flat',lx:.2,ly:-.55,ba:t>54.2?.05:-.3,by:-.01,blink:blinkAt(t,[48.2,50.1,51.9,53.6,54.9]),fear:0,sweat:t<54,rx:.05,fl:V(-.15,.04,-.24),fr:V(.15,.04,.16),hl:hB,hr:hA});
  az.updateMatrixWorld(true);stk.position.copy(az.localToWorld(tip.clone().addScaledVector(dir,.98)));const wd=az.localToWorld(top.clone()).sub(az.localToWorld(tip.clone())).normalize();stk.quaternion.setFromUnitVectors(V(0,1,0),wd);
  fish2.visible=t>50.4;fish2.position.set(hole.position.x-.0,hole.position.y+.045+Math.max(0,.9*(1-ss(50.4,50.75,t))),hole.position.z+.02);fish2.rotation.set(0,.4,0);const f=bury?ss(52.4,54.6,t):0;fill.visible=f>0;fill.scale.set(.5*Math.min(1,.4+f),.17*f+.001,.33*Math.min(1,.4+f));const mk=bury?1-.65*f:lerp(.45,1,ss(47,51,t));mound.scale.set(.5*mk,.3*mk,.38*mk);
  clods.forEach((m,i)=>{const T1=6.283/4.2,k=((t-47)/T1+(i%4)*.03+.55)%1,b=i*1.7;const on=k<.5&&(bury?f<.98:t<50.3);m.visible=on;const q=k/.5,x0=bury?.8:-.05,x1=bury?.0:.9;m.position.set(lerp(x0,x1,q)+.12*Math.sin(b),.08+(.55+.12*Math.sin(b*2))*4*q*(1-q)*.8,.14*Math.cos(b*1.3));m.rotation.set(t*5+b,b,t*3)});
  if(!bury){const u=ss(47,52.2,t);look(V(lerp(-.2,.1,u),gy+1.35,lerp(-2.6,-3.3,u)),V(lerp(-.75,-.6,u),gy+.85,DZ),lerp(45,42,u))}else{const u=ss(52.2,55.5,t);look(V(lerp(1.0,.6,u),gy+lerp(1.35,1.6,u),lerp(-6.0,-5.4,u)),V(lerp(-.8,-.85,u),gy+lerp(.62,.75,u),DZ),lerp(56,54,u))}}
 else{ // seventh mark
  mode(true);rex.visible=false;const dr=ss(55.7,56.6,t),tn=ss(56.9,57.4,t),y=lerp(1.42,1.2,dr)+.012*Math.sin(t*40)*(1-tn);az.position.set(200.42,0,-.45);az.rotation.y=lerp(1.5,.1,tn)+Math.PI*0;tally.forEach((m,i)=>{m.visible=i<6||dr>.02;if(i==6){m.scale.y=Math.max(.05,dr);m.position.y=1.32+.12*(1-dr)}});
  az.position.x=lerp(199.84,199.74,tn);az.position.y=.05;az.position.z=lerp(-.6,-.45,tn);const hw=az.worldToLocal?null:0;az.updateMatrixWorld(true);const target=az.worldToLocal(V(200.34,y,-.88));const rest=V(.24,.6,.12);
  az.pose({t,fear:0,hip:.565+.006*Math.sin(t*4),m:t>57.2?'joy':'smile',ba:lerp(0,-.12,tn),by:.018,lx:lerp(.1,.05,tn),ly:lerp(.2,0,tn),blink:blinkAt(t,[56.2,57.15,58.3]),rz:.07*tn*Math.sin((t-57)*2.4),hr:target.lerp(rest,tn),hl:V(-.24,.58,.06),lean:.02+.13*(1-tn)});
  look(V(200.4,1.35,lerp(3.3,2.9,ss(55.5,59,t))),V(200.1,1.1,-.5),45);fl.intensity=0}
 finish2(t,sn,st)};
function finish2(t,sn,st){const k=fl.intensity;finish(t,sn,st,k)}

window.ready=true;
