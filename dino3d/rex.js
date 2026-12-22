import * as T from 'three';import {V,R,lerp,cl,ss,noise,fbm,cr,Loft,scalesTex} from './lib.js';
const DK=new T.Color('#5a1c0c'),OR=new T.Color('#c8501a'),CR=new T.Color('#e8b878');
export function makeRex(){const root=new T.Group();
 const mat=(rx,ry)=>new T.MeshPhysicalMaterial({vertexColors:true,roughness:.62,clearcoat:.18,clearcoatRoughness:.5,bumpMap:scalesTex(rx,ry),bumpScale:1.5});
 const skin=(k,u,s,c,f)=>{const n=fbm(u*22,s*2.5,c*2.5);k.copy(OR).multiplyScalar(.8+.45*n);k.lerp(CR,ss(-.1,-.75,s+.25*(n-.5)));const st=Math.sin(u*f+2.2*noise(u*9,s*2,c));k.lerp(DK,ss(.25,.75,st)*ss(-.15,.55,s)*.85);k.lerp(DK,ss(.8,1,s)*.5)};
 const body=new Loft(110,40,mat(5,16),(k,u,s,c)=>skin(k,u,s,c,75));root.add(body.mesh);
 // --- head
 const head=new T.Group();root.add(head);const hm=mat(3,4);
 const HL=2.5,up=new Loft(48,40,hm,(k,u,s,c)=>{skin(k,u,s,c,24);k.lerp(CR,ss(.45,-.1,s)*.55);if(u>.93)k.lerp(DK,.15)});
 const zs=[...Array(9)].map((_,i)=>V(0,0,HL*i/8-.15));
 up.pose(zs,[.5,.72,.76,.62,.5,.47,.44,.37,0],[.7,.98,1.02,.84,.7,.66,.62,.5,0],[.3,.3,.14,.1,.1,.1,.12,.12,0],V(0,1,0),.82);head.add(up.mesh);
 const jaw=new T.Group();jaw.position.set(0,-.08,.3);head.add(jaw);
 const lo=new Loft(36,32,hm,(k,u,s,c)=>{skin(k,u,-Math.abs(s),c,24);k.lerp(CR,.35)});
 lo.pose([...Array(7)].map((_,i)=>V(0,-.05,1.98*i/6-.2)),[.5,.64,.55,.44,.4,.34,0],[.08,.06,.05,.05,.05,.05,0],[.42,.5,.4,.33,.32,.28,0],V(0,1,0),.85);jaw.add(lo.mesh);
 const add=(p,g,m,x,y,z,sx=1,sy=1,sz=1,rx=0,ry=0,rz=0)=>{const o=new T.Mesh(g,m);o.position.set(x,y,z);o.scale.set(sx,sy,sz);o.rotation.set(rx,ry,rz);o.castShadow=true;p.add(o);return o};
 const S=new T.SphereGeometry(1,28,20),cone=new T.ConeGeometry(1,1,10);cone.translate(0,.5,0);
 const pink=new T.MeshPhysicalMaterial({color:'#c2394a',roughness:.35,clearcoat:.6}),dark=new T.MeshStandardMaterial({color:'#3a0a10',roughness:.7}),tooth=new T.MeshPhysicalMaterial({color:'#fff3d6',roughness:.3,clearcoat:.5}),claw=new T.MeshPhysicalMaterial({color:'#1c1714',roughness:.3,clearcoat:.7});
 add(head,S,dark,0,-.09,1.05,.52,.06,1.15);add(jaw,S,dark,0,.0,.8,.45,.05,1.0);const tongue=add(jaw,S,pink,0,.07,.85,.24,.08,.8);
 const wU=u=>cr([.5,.72,.76,.62,.5,.47,.44,.36,.06],u),wL=u=>cr([.5,.64,.55,.44,.4,.33,.05],u);
 for(const s of[-1,1]){for(let i=0;i<13;i++){const u=.4+.045*i,z=HL*u-.15,l=.17+.13*Math.abs(Math.sin(i*2.3));add(head,cone,tooth,s*wU(u)*.86,-.03,z,.052,l,.06,Math.PI,0,s*.1)}
  for(let i=0;i<11;i++){const u=.42+.047*i,z=1.98*u-.2,l=.13+.1*Math.abs(Math.sin(i*1.7+1));add(jaw,cone,tooth,s*wL(u)*.84,-.03,z,.045,l,.05,0,0,-s*.08)}}
 for(const x of[-.2,-.07,.07,.2]){add(head,cone,tooth,x,-.02,2.17-Math.abs(x)*.3,.045,.2,.05,Math.PI);add(jaw,cone,tooth,x*.85,0,1.68-Math.abs(x)*.3,.04,.16,.045)}
 const eyeM=new T.MeshPhysicalMaterial({color:'#ffc81e',emissive:'#a86400',emissiveIntensity:.5,roughness:.1,clearcoat:1}),blk=new T.MeshPhysicalMaterial({color:'#050505',roughness:.1,clearcoat:1}),wht=new T.MeshBasicMaterial({color:'#fff'});
 const bm=new T.MeshStandardMaterial({color:'#9c4018',roughness:.75}),lids=[];
 for(const s of[-1,1]){const e=new T.Group();e.position.set(s*.55,.62,.93);e.rotation.y=s*1.02;head.add(e);
  add(e,S,bm,0,0,-.05,.25,.24,.16);add(e,S,eyeM,0,0,.03,.17,.17,.15);add(e,S,blk,0,0,.155,.036,.12,.03);add(e,S,wht,.05,.06,.175,.022,.022,.015);
  const lid=add(e,S,bm,0,.13,.05,.27,.1,.19,0,0,s*.38);lids.push(lid);
  add(head,S,blk,s*.21,.33,2.13,.05,.065,.05);for(let i=0;i<5;i++)add(head,S,bm,s*(.26-.015*i),.76-.052*i,1.12+.17*i,.075,.06,.11)}
 // --- legs
 const legs=[-1,1].map(s=>{const L=new Loft(46,28,mat(3,6),(k,u,sn,c)=>{skin(k,u*.4+.3,.35-.5*u,c,60);k.lerp(DK,.35*u)});root.add(L.mesh);const f=new T.Group();root.add(f);
  const fm=new T.MeshStandardMaterial({color:'#8a3d18',roughness:.75,bumpMap:scalesTex(2,2),bumpScale:2});
  for(const a of[-.5,0,.5]){const g=new T.Group();g.rotation.y=a;f.add(g);add(g,S,fm,0,.17,.38,.17,.17,.48);add(g,S,fm,0,.14,.78,.145,.14,.24);add(g,cone,claw,0,.13,.93,.1,.36,.1,Math.PI/2+.25)}
  add(f,S,fm,0,.22,.05,.32,.24,.32);return{s,L,f}});
 // --- arms
 const chest=new T.Group();root.add(chest);const arms=[-1,1].map(s=>{const L=new Loft(24,16,mat(1,2),(k,u,sn,c)=>skin(k,u*.3,.1,c,40));chest.add(L.mesh);const h=new T.Group();chest.add(h);for(const x of[-.07,.07])add(h,cone,claw,x,0,0,.05,.26,.05,Math.PI-.5);return{s,L,h}});
 root.pose=p=>{const by=p.hip??3.7,pt=p.pitch??0,sway=p.sway??0,br=p.breath??0;
  const pel=V(sway,by,0),dir=V(0,Math.sin(pt),Math.cos(pt)),ch=pel.clone().addScaledVector(dir,2.1).add(V(-sway*.5,.05,0));
  const h=p.head,hq=new T.Quaternion().setFromEuler(new T.Euler(h.rx||0,h.ry||0,h.rz||0,'YXZ')),hp=V(h.x||0,h.y,h.z),hd=V(0,0,1).applyQuaternion(hq);
  const nk=ch.clone().addScaledVector(dir,.95).lerp(hp,.22),n2=nk.clone().lerp(hp,.55).add(V(0,.18,-.05)),tl=p.tail??0,ty=p.taily??0;
  const pts=[];for(let i=7;i>=1;i--){const d=i*.98;pts.push(V(sway+Math.sin(tl+i*.45)*.06*i*i*.35,by+.12+ty*i*i*.03-.035*i-Math.sin(pt)*d*.35,-d))}
  pts.push(pel,ch,nk,n2,hp.clone().addScaledVector(hd,.25).add(V(0,.3,0)));
  body.pose(pts,[0,.12,.22,.34,.5,.68,.85,1.0,1.04+br,.74,.6,.55],[0,.13,.24,.38,.55,.75,.95,1.1,1.02,.8,.66,.5],[0,.12,.22,.36,.52,.72,.95,1.12,1.28+br,.8,.62,.45]);
  head.position.copy(hp);head.quaternion.copy(hq);jaw.rotation.x=p.jaw||0;tongue.rotation.x=-(p.jaw||0)*.25;for(const[i,l]of lids.entries())l.position.y=.13-.14*(p.blink||0);
  for(const l of legs){const ft=(l.s<0?p.fl:p.fr)||{z:0,y:0,r:0},H=V(l.s*.72+sway,by-.12,.0),F=V(l.s*.92,ft.y,ft.z),r=ft.r||0;
   const A=F.clone().add(V(0,1.0*Math.cos(r)+.2,-.55-.5*Math.sin(r)));const D=A.clone().sub(H),d=Math.min(D.length(),3.3),a=1.85,b=1.62,x=(a*a-b*b+d*d)/(2*d),y=Math.sqrt(Math.max(.02,a*a-x*x));
   const u=D.normalize(),f=V(l.s*.12,0,1);f.addScaledVector(u,-f.dot(u)).normalize();const K=H.clone().addScaledVector(u,x).addScaledVector(f,y);
   l.L.pose([H.clone().add(V(-l.s*.1,.55,-.1)),H.clone().lerp(K,.35),K,K.clone().lerp(A,.55),A,F.clone().add(V(0,.2,0))],[.45,.66,.44,.29,.22,.24],[.6,.92,.5,.3,.21,.25],[.6,.9,.55,.36,.24,.25],V(0,0,1));
   l.f.position.copy(F);l.f.rotation.x=r}
  chest.position.copy(ch);chest.rotation.x=-pt;for(const a of arms){const w=(p.arm||0)*Math.sin((p.t||0)*7+a.s),E=V(a.s*.98,-1.0,.35),H=V(a.s*.78,-1.02+w*.1,.95);a.L.pose([V(a.s*.7,-.45,.35),E.clone().lerp(V(a.s*.75,-.45,.35),.45),E,H],[.24,.2,.12,.1],[.26,.2,.13,.1],null,V(0,0,1));a.h.position.copy(H)}};
 root.traverse(o=>{if(o.isMesh)o.receiveShadow=true});root.headG=head;return root}
