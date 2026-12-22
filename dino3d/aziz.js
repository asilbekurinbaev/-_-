import * as T from 'three';import {V,R,lerp,cl,ss,Loft} from './lib.js';
// classic stickman Aziz: plain white head, dot eyes, thick ink outline, cap, tee, shorts, sneakers
export function makeAziz(){const g=new T.Group(),S=new T.SphereGeometry(1,48,36);
 const add=(p,ge,m,x,y,z,sx=1,sy=sx,sz=sx,rx=0,ry=0,rz=0)=>{const o=new T.Mesh(ge,m);o.position.set(x,y,z);o.scale.set(sx,sy,sz);o.rotation.set(rx,ry,rz);o.castShadow=o.receiveShadow=true;p.add(o);return o};
 const gm=new T.DataTexture(new Uint8Array([150,205,255,255]),4,1,T.RedFormat);gm.minFilter=gm.magFilter=T.LinearFilter;gm.needsUpdate=true;
 const M=(c,o={})=>new T.MeshToonMaterial({color:c,gradientMap:gm,...o});
 const inkc='#0b0a0d',ink=new T.MeshBasicMaterial({color:inkc}),hull=new T.MeshBasicMaterial({color:inkc,side:T.BackSide}),blk=M('#17161a'),skin=M('#ffffff',{emissive:'#ffffff',emissiveIntensity:.1}),red=M('#e2202a'),redD=M('#a8121c'),blue=M('#2f6fb4'),kh=M('#c9a062'),org=M('#f08a1c'),org2=M('#bd5f10'),wht=M('#ffffff'),glint=new T.MeshBasicMaterial({color:'#fff'}),blush=new T.MeshBasicMaterial({color:'#ff8f86',transparent:true,opacity:.3,depthWrite:false});
 const noS=o=>{o.castShadow=false;return o},cap=(r,l)=>new T.CapsuleGeometry(r,l,8,16);
 const O=.016; // outline thickness
 const H=new T.Group();g.add(H);const RX=.37,RY=.36,RZ=.355;add(H,S,skin,0,0,0,RX,RY,RZ).receiveShadow=false;noS(add(H,S,hull,0,0,0,RX+O,RY+O,RZ+O));
 const on=(x,y)=>Math.sqrt(Math.max(0,1-(x/RX)**2-(y/RY)**2))*RZ;
 const eyes=[-1,1].map(s=>{const e=new T.Group();H.add(e);add(e,S,ink,0,0,0,.034,.06,.014);const q=add(e,S,glint,.009,.024,.0125,.009,.013,.004);return{s,e,q}});
 for(const s of[-1,1])noS(add(H,S,blush,s*.2,-.1,on(.2,-.1)+.002,.045,.026,.01,0,s*.62,0));
 const brow=[-1,1].map(s=>add(H,cap(.0145,.1),ink,0,0,0));
 const mo=new T.Group();mo.rotation.x=.42;H.add(mo);const mk=()=>{const q=new T.Group();mo.add(q);return q},m={grit:mk(),open:mk(),smile:mk(),joy:mk(),flat:mk(),puff:mk()};
 const arc=(r,a,th)=>new T.TorusGeometry(r,th,10,28,a);
 add(m.grit,S,ink,0,0,-.006,.1,.047,.02);add(m.grit,S,glint,0,0,0,.085,.033,.02);for(let i=-2;i<=2;i++)add(m.grit,cap(.0035,.045),ink,i*.029,0,.018);add(m.grit,cap(.0035,.14),ink,0,0,.0195,1,1,1,0,0,Math.PI/2);
 add(m.open,S,ink,0,0,-.004,.062,.082,.02);add(m.open,S,M('#8a1420'),0,-.004,.001,.048,.066,.02);add(m.open,S,M('#ff6b74'),0,-.043,.007,.034,.024,.017);
 add(m.smile,arc(.09,2.0,.012),ink,0,.075,0,1,1,1,0,0,Math.PI+.57);add(m.flat,arc(.075,1.5,.012),ink,0,-.07,0,1,1,1,0,0,.82);add(m.puff,S,ink,0,.012,.035,.02,.015,.012);
 const D=(w,h)=>{const s=new T.Shape();s.moveTo(-w,0);s.quadraticCurveTo(-w*.85,-h,0,-h);s.quadraticCurveTo(w*.85,-h,w,0);s.quadraticCurveTo(0,-h*.18,-w,0);return new T.ExtrudeGeometry(s,{depth:.012,bevelEnabled:true,bevelSize:.006,bevelThickness:.004,curveSegments:20})};add(m.joy,D(.105,.115),ink,0,.045,-.012);add(m.joy,D(.086,.092),M('#a3182a'),0,.034,-.004);add(m.joy,S,M('#ff7480'),0,-.038,.012,.045,.02,.008);
 const ch=[-1,1].map(s=>[Object.assign(add(H,S,skin,s*.16,-.15,.22,.13,.12,.12),{receiveShadow:false}),noS(add(H,S,hull,s*.16,-.15,.22,.13+O*.7,.12+O*.7,.12+O*.7))]);
 // backwards cap
 const C=new T.Group();C.rotation.x=-.34;H.add(C);const dome=new T.SphereGeometry(1,48,24,0,6.2832,0,1.22),e=.026;add(C,dome,red,0,.004,0,RX+e,RY+e+.02,RZ+e);noS(add(C,dome,hull,0,.004,0,RX+e+O,RY+e+.02+O,RZ+e+O));
 const cy=Math.cos(1.22)*(RY+e+.02),cr=Math.sin(1.22);add(C,new T.TorusGeometry(1,.034,10,64),ink,0,cy+.002,0,(RX+e)*cr,(RZ+e)*cr,.5,Math.PI/2);
 for(let i=0;i<3;i++){const t=new T.TorusGeometry(1,.012,6,40,2.3);t.rotateZ(Math.PI/2-1.15);add(C,t,redD,0,.004,0,RX+e+.002,RY+e+.021,RX+e+.002,0,i*Math.PI/3+Math.PI/6)}add(C,S,redD,0,RY+e+.026,0,.035,.02,.035);
 {const b=new T.Group();b.position.set(0,cy-.0,-(RZ+e)*cr-.09);b.rotation.x=-.12;C.add(b);add(b,S,red,0,0,0,.235,.022,.185);noS(add(b,S,hull,0,0,0,.235+O,.022+O*.8,.185+O))}
 {const q=new T.Group();const a=1.22-.13;q.position.set(0,cy+.055,Math.sin(a)*(RZ+e)+.006);q.rotation.x=-.42;C.add(q);const half=(r,z,mt)=>{const o=add(q,new T.CircleGeometry(r,32,0,Math.PI),mt,0,-.045,z);return o};half(.098,.004,ink);half(.08,.008,skin);add(q,cap(.013,.17),ink,0,-.043,.004,1,1,1,0,0,Math.PI/2)}
 // clothes helper: coloured loft plus ink shell
 const wear=(mt,N=18,Mm=20)=>{const A=new Loft(N,Mm,mt),B=new Loft(N,Mm,hull);B.mesh.castShadow=B.mesh.receiveShadow=A.mesh.receiveShadow=false;g.add(A.mesh,B.mesh);return(p,w,h,up)=>{A.pose(p,w,h,null,up);B.pose(p,w.map(x=>x+O*.85),h.map(x=>x+O*.85),null,up)}};
 const shirt=wear(blue),pelv=wear(kh,10),sc=new T.Group();g.add(sc);const to=new T.TorusGeometry(.082,.036,12,28);add(sc,to,red,0,.012,0,1,1,1.2,Math.PI/2);noS(add(sc,new T.TorusGeometry(.082,.036+O*.8,12,28),hull,0,.012,0,1,1,1.2,Math.PI/2));const neck=add(g,cap(.03,.12),blk,0,0,0);
 const tail=wear(red,14,12);const bp=new T.Group();g.add(bp);const bg=cap(.125,.14);add(bp,bg,org,0,0,0,1.05,1,.75);noS(add(bp,bg,hull,0,0,0,1.05+O*7,1.06,.75+O*8));add(bp,S,org2,0,.09,-.015,.137,.09,.108);add(bp,bg,org2,0,-.06,-.075,.62,.42,.38);
 const L2=()=>{const L=new Loft(22,12,blk);g.add(L.mesh);return L};
 const two=(a,c,l1,l2,pole)=>{const D=c.clone().sub(a),d=Math.min(D.length(),l1+l2-.002),x=(l1*l1-l2*l2+d*d)/(2*d),y=Math.sqrt(Math.max(0,l1*l1-x*x)),u=D.normalize(),f=pole.clone().addScaledVector(u,-pole.dot(u)).normalize();return[a.clone().addScaledVector(u,x).addScaledVector(f,y),a.clone().addScaledVector(u,d)]};
 const arms=[-1,1].map(s=>{const h=new T.Group();g.add(h);add(h,S,blk,0,0,0,.052,.046,.052);for(let i=0;i<3;i++)add(h,cap(.0155,.04),blk,(i-1)*.032,.01,.045,1,1,1,1.3);add(h,cap(.015,.03),blk,-s*.048,.02,.01,1,1,1,0,0,s*.9);return{s,L:L2(),h,sl:wear(blue,10,16)}});
 const legs=[-1,1].map(s=>{const f=new T.Group();g.add(f);add(f,S,blk,0,.028,-.005,.062,.055,.1);add(f,S,wht,0,.008,.075,.055,.036,.05);add(f,cap(.05,.12),wht,0,-.028,.02,1.12,1,.36,Math.PI/2);noS(add(f,cap(.05,.12),hull,0,-.028,.02,1.12+.2,1.08,.36+.22,Math.PI/2));for(let i=0;i<2;i++)add(f,cap(.006,.05),wht,0,.075-.017*i,.035+.03*i,1,1,1,0,0,Math.PI/2);return{s,L:L2(),f,sh:wear(kh,12,18),pl:noS(add(g,S,M('#a5803f'),0,0,0,.076,.076,.076))}});
 const drops=[0,1,2].map(()=>{const d=new T.Group();H.add(d);add(d,S,M('#a9e0ff'),0,0,0,.017,.027,.012);noS(add(d,S,hull,0,0,0,.024,.034,.016));return d});
 const w=.025,W4=[w,w,w,w,w],Z=V(.01,.02,1);
 g.pose=p=>{const t=p.t,f=p.fear||0,tr=.005*f,lean=p.lean||0,hip=V(p.hx||0,p.hip??.56,p.hz||0),up=V(Math.sin(p.side||0),Math.cos(lean),Math.sin(lean)).normalize(),nk=hip.clone().addScaledVector(up,.43),br=(p.br||0)*.012;
  shirt([hip.clone().addScaledVector(up,.03),hip.clone().addScaledVector(up,.2),hip.clone().addScaledVector(up,.35),nk.clone().addScaledVector(up,-.015)],[.128,.118+br,.105,.05],[.1,.095+br,.082,.045],V(0,0,1));
  pelv([hip.clone().addScaledVector(up,-.06),hip.clone(),hip.clone().addScaledVector(up,.07)],[.085,.112,.11],[.075,.088,.086],V(0,0,1));
  sc.position.copy(nk);sc.rotation.x=lean;neck.position.copy(nk);
  bp.position.copy(hip).addScaledVector(up,.23).add(V(0,Math.sin(lean)*.18,-Math.cos(lean)*.18));bp.rotation.x=lean;bp.visible=p.bag!==false;
  const w1=Math.sin(t*2.3)*.03;tail([nk.clone().add(V(.06,-.0,.085)),nk.clone().add(V(.1+w1,-.09,.125)),nk.clone().add(V(.1+w1*2,-.21,.13+w1))],[.026,.036,.046],[.011,.012,.011],V(0,0,1));
  H.position.copy(nk).add(V(Math.sin(t*47)*tr,.385*Math.cos(lean*.5)+Math.sin(t*53+1)*tr,.385*Math.sin(lean*.5)));H.rotation.set((p.rx||0)+lean*.4,p.ry||0,(p.rz||0)+Math.sin(t*41)*.006*f);
  const bl=p.blink||0,wd=1+((p.wide||1)-1)*2.2,X=(p.lx||0)*.05,Y=(p.ly||0)*.05+.005;for(const{s,e,q}of eyes){const x=s*.092+X,z=on(x,Y);e.position.set(x,Y,z-.003);e.rotation.set(-Y/RY,x/RX*1.05,0);e.scale.set(wd,wd*(1-.88*bl),1);q.visible=bl<.4}
  brow.forEach((b,i)=>{const s=i?1:-1,x=s*.1+X,y=.112+(p.by||0)*1.2+(wd-1)*.05+Y;b.position.set(x,y,on(x,y)+.006);b.rotation.set(0,x/RX,Math.PI/2-s*(p.ba??.35*f),'YXZ')});
  for(const k in m)m[k].visible=k==(p.m||'flat');const o=p.open??1;m.open.scale.set(1,.35+.85*o,1);const pf=p.m=='puff',mx=X*.7,my=-.165+Y*.6+Math.sin(t*60)*.002*f;mo.position.set(mx,my,on(mx,my)+.006+(pf?.03:0));mo.rotation.y=mx/RX;ch.forEach(c=>c.forEach((q,i)=>{q.visible=pf;const k=1+.03*Math.sin(t*9),a=i?O*.7:0;q.scale.set(.13*k+a,.12*k+a,.12*k+a)}));
  const sh=nk.clone().addScaledVector(up,-.06);for(const a of arms){const s=a.s,h=(s<0?p.hl:p.hr)||V(s*.25,.55,.06),A=sh.clone().add(V(s*.075,0,0)),[E,C]=two(A,h,.265,.265,V(s*.9,-.5,-.6));a.L.pose([A,A.clone().lerp(E,.6),E,E.clone().lerp(C,.5),C],W4,W4,null,Z);const o2=A.clone().lerp(E,-.12);a.sl([o2,A.clone().lerp(E,.3),A.clone().lerp(E,.68)],[.042,.056,.064],[.042,.054,.06],Z);a.h.position.copy(C);a.E=E;a.C=C;a.h.rotation.x=p.hrx||0}
  for(const l of legs){const s=l.s,F=((s<0?p.fl:p.fr)||V(s*.11,.04,0)).clone().add(V(0,.025,0)),A=hip.clone().add(V(s*.052,-.02,0)),[K,Q]=two(A,F,.3,.3,V(s*.12,p.kup||0,1));l.L.pose([A,A.clone().lerp(K,.6),K,K.clone().lerp(Q,.5),Q],W4,W4,null,Z);l.sh([A.clone().lerp(K,-.1),A.clone().lerp(K,.4),A.clone().lerp(K,.86)],[.068,.075,.08],[.07,.075,.078],Z);l.pl.position.copy(A).lerp(K,.66);l.f.position.copy(Q).add(V(0,.0,.02))}
  drops.forEach((d,i)=>{const k=(t*.55+i*.37)%1,x=[-.28,.29,.24][i],y=.1-.28*k;d.position.set(x,y,on(x,y)+.012);d.visible=(p.sweat??f>.5)&&k<.92})};
 g.headG=H;g.arms=arms;return g}
