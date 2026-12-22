import * as T from 'three';
let seed=7; export const R=()=>{seed=(seed*16807)%2147483647;return seed/2147483647};
export const V=(x,y,z)=>new T.Vector3(x,y,z);
export const lerp=(a,b,t)=>a+(b-a)*t, cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));
export const ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
const hash=(x,y,z)=>{let s=Math.sin(x*127.1+y*311.7+z*74.7)*43758.5453;return s-Math.floor(s)};
export function noise(x,y,z){const X=Math.floor(x),Y=Math.floor(y),Z=Math.floor(z);let f=x-X,g=y-Y,h=z-Z;f=f*f*(3-2*f);g=g*g*(3-2*g);h=h*h*(3-2*h);
 const L=(a,b,t)=>a+(b-a)*t,H=(i,j,k)=>hash(X+i,Y+j,Z+k);
 return L(L(L(H(0,0,0),H(1,0,0),f),L(H(0,1,0),H(1,1,0),f),g),L(L(H(0,0,1),H(1,0,1),f),L(H(0,1,1),H(1,1,1),f),g),h)}
export const fbm=(x,y,z)=>noise(x,y,z)*.55+noise(x*2.1,y*2.1,z*2.1)*.3+noise(x*4.3,y*4.3,z*4.3)*.15;
export function cr(a,u){const n=a.length-1,x=cl(u)*n,i=Math.min(n-1,Math.floor(x)),t=x-i;const p0=a[Math.max(0,i-1)],p1=a[i],p2=a[i+1],p3=a[Math.min(n,i+2)];
 return .5*((2*p1)+(-p0+p2)*t+(2*p0-5*p1+4*p2-p3)*t*t+(-p0+3*p1-3*p2+p3)*t*t*t)}
// lofted tube that can be re-posed every frame
export class Loft{constructor(N,M,mat,col){this.N=N;this.M=M;const g=this.g=new T.BufferGeometry(),n=(N+1)*(M+1);
 this.p=new Float32Array(n*3);const uv=new Float32Array(n*2),c=new Float32Array(n*3),ix=[];const k=new T.Color();
 for(let i=0;i<=N;i++)for(let j=0;j<=M;j++){const q=i*(M+1)+j,u=i/N,th=j/M*2*Math.PI-Math.PI/2;uv[q*2]=j/M;uv[q*2+1]=u;k.set(1,1,1);col&&col(k,u,Math.sin(th),Math.cos(th));c.set([k.r,k.g,k.b],q*3);
  if(i<N&&j<M){const a=q,b=q+1,d=q+M+1,e=d+1;ix.push(a,b,d,b,e,d)}}
 g.setAttribute('position',new T.BufferAttribute(this.p,3));g.setAttribute('uv',new T.BufferAttribute(uv,2));g.setAttribute('color',new T.BufferAttribute(c,3));g.setIndex(ix);
 this.mesh=new T.Mesh(g,mat);this.mesh.castShadow=this.mesh.receiveShadow=true;this.mesh.frustumCulled=false}
 pose(pts,w,ht,hb,up=V(0,1,0),pw=1){const c=new T.CatmullRomCurve3(pts,false,'catmullrom',.5),{N,M,p}=this,s=V(),n=V();let q=0;
  for(let i=0;i<=N;i++){const u=i/N,P=c.getPoint(u),t=c.getTangent(u);s.crossVectors(up,t).normalize();n.crossVectors(t,s);
   const W=cr(w,u),A=cr(ht,u),B=cr(hb||ht,u);
   for(let j=0;j<=M;j++){const th=j/M*2*Math.PI-Math.PI/2;let C=Math.cos(th),S=Math.sin(th);if(pw!=1){C=Math.sign(C)*Math.abs(C)**pw;S=Math.sign(S)*Math.abs(S)**pw}
    const a=C*W,b=S*(S>0?A:B);p[q++]=P.x+s.x*a+n.x*b;p[q++]=P.y+s.y*a+n.y*b;p[q++]=P.z+s.z*a+n.z*b}}
  this.g.attributes.position.needsUpdate=true;this.g.computeVertexNormals();const nn=this.g.attributes.normal;
  for(let i=0;i<=N;i++){const a=i*(M+1),b=a+M;s.fromBufferAttribute(nn,a);n.fromBufferAttribute(nn,b);s.add(n).normalize();nn.setXYZ(a,s.x,s.y,s.z);nn.setXYZ(b,s.x,s.y,s.z)}return this}}
export function canvasTex(w,h,f,rep){const c=document.createElement('canvas');c.width=w;c.height=h;f(c.getContext('2d'),w,h);const t=new T.CanvasTexture(c);if(rep){t.wrapS=t.wrapT=T.RepeatWrapping;t.repeat.set(...rep)}t.anisotropy=4;return t}
export function scalesTex(rx,ry){return canvasTex(512,512,(g,w,h)=>{const n=26,im=g.createImageData(w,h),P=[];for(let i=0;i<n;i++)for(let j=0;j<n;j++)P.push([(i+.15+R()*.7)/n,(j+.15+R()*.7)/n]);
 for(let y=0;y<h;y++)for(let x=0;x<w;x++){const X=x/w,Y=y/h,ci=Math.floor(X*n),cj=Math.floor(Y*n);let a=9,b=9;for(let i=-1;i<2;i++)for(let j=-1;j<2;j++){const I=(ci+i+n)%n,J=(cj+j+n)%n,p=P[I*n+J];let dx=Math.abs(p[0]-X),dy=Math.abs(p[1]-Y);dx=Math.min(dx,1-dx);dy=Math.min(dy,1-dy);const d=Math.hypot(dx,dy);if(d<a){b=a;a=d}else if(d<b)b=d}
  const v=255*cl((b-a)*n*1.6),k=(y*w+x)*4;im.data[k]=im.data[k+1]=im.data[k+2]=v;im.data[k+3]=255}g.putImageData(im,0,0)},[rx,ry])}
export function rock(r,sd,col,det=4,amp=.35,moss=1){const g=new T.IcosahedronGeometry(1,det*4),p=g.attributes.position,c=new Float32Array(p.count*3),k=new T.Color(),v=V();
 for(let i=0;i<p.count;i++){v.fromBufferAttribute(p,i);const f=1+amp*(fbm(v.x*1.3+sd,v.y*1.3,v.z*1.3)-.5)*2+.08*(noise(v.x*7+sd,v.y*7,v.z*7)-.5);p.setXYZ(i,v.x*f,v.y*f,v.z*f);const e=.65+.6*fbm(v.x*3+sd,v.y*3,v.z*3);k.set(col).multiplyScalar(e);
  if(moss&&v.y>.45&&noise(v.x*4+sd,v.y*4,v.z*4)>.45)k.lerp(new T.Color('#5d7a22'),.7);c.set([k.r,k.g,k.b],i*3)}
 g.setAttribute('color',new T.BufferAttribute(c,3));g.computeVertexNormals();
 // weld normals: icosahedron is non-indexed, so average by position
 const m=new Map(),nn=g.attributes.normal;for(let i=0;i<p.count;i++){const K=[p.getX(i),p.getY(i),p.getZ(i)].map(a=>a.toFixed(3)).join();const e=m.get(K)||V();e.x+=nn.getX(i);e.y+=nn.getY(i);e.z+=nn.getZ(i);m.set(K,e)}
 for(let i=0;i<p.count;i++){const e=m.get([p.getX(i),p.getY(i),p.getZ(i)].map(a=>a.toFixed(3)).join()).clone().normalize();nn.setXYZ(i,e.x,e.y,e.z)}
 const o=new T.Mesh(g,new T.MeshStandardMaterial({vertexColors:true,roughness:.95}));if(r.length)o.scale.set(...r);else o.scale.setScalar(r);o.castShadow=o.receiveShadow=true;return o}
