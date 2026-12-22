// The cave home (interior set) plus tools, fish and other props used from episode 5 on
import * as W from './world.js';import * as P from './props.js';import {own,at} from './kit.js';
const {T,V,R,lerp,cl,ss,s,az,Loft,noise,look,inside,tally,IN,puff,fence,wood}=W,{mesh}=P;
const G=()=>new T.Group(),M=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.8,...o}),S=new T.SphereGeometry(1,24,18),cyl=(a,b,h,n=16)=>new T.CylinderGeometry(a,b,h,n);
export const HX=200;
const ink=M('#24110a',{roughness:1}),marks=[...Array(16)].map((_,i)=>{const r=i>>3,m=own(mesh(IN,new T.CapsuleGeometry(.014,.2,6,10),ink,.5+(i%8)*.088,1.42-r*.34,-.93,0,0,.1*Math.sin(i*2.4)),IN);m.receiveShadow=false;return m});
export const markPos=i=>V(HX+.5+(i%8)*.088,1.42-(i>>3)*.34,-.9);
export const setMarks=(n,rev=0)=>marks.forEach((m,i)=>{const k=cl(n-(i<rev?rev-1-i:i));m.visible=k>.02;m.scale.y=Math.max(.05,k);m.position.y=1.42-(i>>3)*.34+.12*(1-k)});
export const fire=P.campfire(),bed=own(G());for(let i=0;i<9;i++){const m=new T.Mesh(W.fg,W.lm);m.position.set((i%5-2)*.3,.03+.012*i,(i%2)*.24-.1);m.rotation.set(.22+.06*(i%3),i*2.1,0,'YXZ');m.scale.setScalar(.7);m.castShadow=m.receiveShadow=true;bed.add(m)}
export const pack=own(P.bag());
// warm interior: fire strength k at local x, marks n; the hero is placed by the episode
export function home(t,{k=1,fx=.75,fz=.75,n=0,key=14,blue=6,smoke=.18,rev=0}={}){inside(key,blue);tally.forEach(m=>m.visible=false);setMarks(n,rev);if(k>0){fire.show(V(HX+fx,.02,fz),t,k,.55*Math.min(1,k+.2),smoke);W.fl.distance=9}}
export const here=(x,z,ry=0,y=0)=>{az.visible=true;az.position.set(HX+x,y,z);az.rotation.set(0,ry,0)};
// lie on the side facing the camera, head towards -x (dir=1) or +x (dir=-1)
export const lie=(x,z,dir=1,y=.37)=>{az.visible=true;az.position.set(HX+x,y,z);az.rotation.set(0,0,dir*Math.PI/2)};
export const wall=q=>{const n=fence.children.length;fence.children.forEach((c,i)=>c.visible=i<n*q)};
// thorny branch along x
export function branch(L=1.7,sd=1){const g=G(),q=u=>V((u-.5)*L,.09*Math.sin(u*5+sd),.09*Math.cos(u*4+sd));P.limb(g,[0,.33,.66,1].map(q),[.05,.042,.034,.02]);const t=M('#d8a868',{roughness:.6});for(let i=0;i<16;i++){const u=.05+.9*i/16,a=i*2.4;const m=mesh(g,new T.ConeGeometry(.018,.13,7),t);const d=V(.25,Math.cos(a),Math.sin(a)).normalize();m.position.copy(q(u)).addScaledVector(d,.075);m.quaternion.setFromUnitVectors(V(0,1,0),d)}for(let i=0;i<4;i++){const u=.25+.2*i,p=q(u),a=i*1.9+sd;P.limb(g,[p,p.clone().add(V(.18,.16*Math.cos(a),.16*Math.sin(a))),p.clone().add(V(.38,.3*Math.cos(a),.3*Math.sin(a)))],[.024,.018,.01]);P.leaf(g,p.x+.36,p.y+.28*Math.cos(a),p.z+.28*Math.sin(a),.24,a,i,-1,i%2)}return own(g)}
// fish swims towards +z; act(t,speed)
const fm=new T.MeshPhysicalMaterial({vertexColors:true,roughness:.35,clearcoat:.7}),rm=new T.MeshPhysicalMaterial({vertexColors:true,roughness:.6,clearcoat:.4});
export function fish(cook=false,seed=0){const g=G(),k0=new T.Color(cook?'#6a3412':seed%2?'#4f7f86':'#7d8a3a'),k1=new T.Color(cook?'#d98a3a':'#f4e6b8'),k2=new T.Color(cook?'#2c140a':'#33421c');
 const B=new Loft(30,18,cook?rm:fm,(k,u,sn,cs)=>{k.copy(k1).lerp(k0,ss(-.35,.35,sn));const n=noise(u*22,sn*5,cs*5+seed);if(cook)k.lerp(k2,Math.sin(u*34)>.55?.85:0);else k.lerp(k2,ss(.62,.72,n)*ss(-.1,.2,sn)*.8);k.lerp(k2,ss(.93,1,u)*.3)});g.add(B.mesh);
 const fn=M(cook?'#4a220e':'#d08a34',{side:T.DoubleSide}),sh=(pts)=>{const q=new T.Shape();q.moveTo(...pts[0]);pts.slice(1).forEach(a=>a.length>2?q.quadraticCurveTo(...a):q.lineTo(...a));return new T.ShapeGeometry(q,8)};
 const tl=G();g.add(tl);const tf=mesh(tl,sh([[0,.0],[.1,.12,.2,.17],[.12,0,.2,-.17],[.1,-.12,0,0]]),fn,0,0,0,0,Math.PI/2);const df=mesh(g,sh([[-.13,0],[-.05,.13,.1,.1],[.1,.04,.12,0]]),fn,0,.1,0,0,Math.PI/2);for(const x of[-1,1]){mesh(g,sh([[0,0],[.1,.05,.14,-.04],[.06,-.08,0,0]]),fn,x*.065,-.02,.12,0,Math.PI/2+x*.6,-.3);const e=mesh(g,S,new T.MeshBasicMaterial({color:'#fff'}),x*.05,.03,.27,0,0,0,[.02,.026,.026]);mesh(g,S,new T.MeshBasicMaterial({color:'#0c0a08'}),x*.066,.03,.275,0,0,0,[.01,.016,.016])}
 g.act=(t,k=1)=>{const w=u=>k*.05*u*Math.sin(t*9+seed-u*3);B.pose([V(w(1.2),0,-.34),V(w(.7),0,-.18),V(w(.2),0,.05),V(0,0,.24),V(0,-.005,.38)],[.018,.045,.078,.062,.018],[.03,.075,.12,.09,.022],[.03,.07,.12,.085,.022]);tl.position.set(w(1.2),0,-.32);tl.rotation.y=k*.5*Math.sin(t*9+seed-3.6);df.position.x=w(.4)};g.act(0,0);return own(g)}
// spear along +y: tip at y=+.95
export function spear(){const g=G();mesh(g,cyl(.02,.026,1.75,12),M('#c08a4a',{bumpMap:wood.bumpMap,bumpScale:3}),0,-.05,0);const o=mesh(g,new T.ConeGeometry(.062,.27,6),obs,0,.92,0);o.scale.z=.42;for(let i=0;i<4;i++)mesh(g,new T.TorusGeometry(.027,.009,6,16),M('#f1e6cf'),0,.745+i*.017,0,Math.PI/2);return own(g)}
const obs=new T.MeshPhysicalMaterial({color:'#1c1a2a',roughness:.12,clearcoat:1,flatShading:true,envMapIntensity:2.6});
export function obsidian(k=.12,sd=1){const g=new T.IcosahedronGeometry(1,1),p=g.attributes.position;for(let i=0;i<p.count;i++){const x=p.getX(i),y=p.getY(i),z=p.getZ(i),n=.72+.55*noise(x*1.7+sd*3,y*1.7,z*1.7);p.setXYZ(i,x*n*1.15,y*n*.8,z*n)}g.computeVertexNormals();const m=new T.Mesh(g,obs);m.scale.setScalar(k);m.castShadow=true;return own(m)}
export const blade=()=>{const m=new T.Mesh(new T.ConeGeometry(.05,.24,5),obs);m.scale.z=.35;m.castShadow=true;return own(m)};
export const stones=(n,r,sz,sd=0,c='#9a8878')=>[...Array(n)].map((_,i)=>{const a=i/n*6.283,k=own(W.rock([sz*(.9+.3*R()),sz*(.8+.3*R()),sz],i+300+sd,c,2,.25,.25));k.userData.a=a;k.userData.r=r;return k});
// he scratches mark number n on the wall, then turns to the viewer
export function draw(t,d,n,t0=.35){const q=cl((d-t0)/.7),e=ss(t0+.95,t0+1.25,d),i=n-1;home(t,{k:1,n:n-1+q,key:26,fx:-.9,fz:.9});const p=markPos(i).add(V(0,.12-.24*q,.05));here(lerp(p.x-HX-.52,-.2,e),-.52,1.3-.85*e);az.updateMatrixWorld();const h=az.worldToLocal(p.clone().add(V(-.04,-.03,.05)));az.pose({t,m:'smile',by:.02,ba:.05,hl:e>.3?V(-.2,.75,.3):h,hr:e>.3?V(.22,.72,.3):V(.2,.65,.15),ry:.25*(1-e),bag:false,blink:W.blinkAt(d,[t0+1.6])});const cx=lerp(p.x-.28,HX+.36,ss(t0+.7,t0+1.5,d));look(V(cx+.08,1.35,lerp(3.5,4.0,ss(t0+.7,t0+1.8,d))),V(cx-.02,1.08,-.5),38)}
