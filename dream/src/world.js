const PICS=[];const vis=k=>{for(const p of PICS)p.m.visible=false;for(const q in sets)sets[q].visible=k.includes(q)};
// ================= world : a fortress wall along z at x=0. Outside x<0 (the army), inside x>0 (the enemy city)
const PH=0,WT=9,TW=1.6,GZ=[20,26],GH=6.2;const ex=z=>999;
const hT=(x,z)=>{if(x>550)return z<-7.4&&z>-17&&Math.abs(x-600)<13.4?.74:0;if(x>200)return 0;const n=fbm(x*.09+3,z*.09+7,3)-.45;const f=ss(1.5,9,Math.abs(x))*ss(-2,-8,x)+ss(60,90,x);return n*1.1*f*ss(3,9,Math.abs(z)+Math.max(0,-x-26))+ss(-85,-150,x)*(12+26*fbm(x*.02,z*.02+4,3))+ss(70,140,Math.abs(z))*14*n*f+ss(-26,-40,x)*1.2*n};
let trail;
function build(){buildRoom();buildDesk();const g=new T3.Group();g.add(E.terrain(hT,-170,90,-130,130,260,260,0));
 const st=(k,q)=>k.map(c=>c*q);const A=[.150,.142,.135],D=[.062,.060,.064],Eg=[.17,.16,.155];
 const mk=()=>{const cb=new SB();
  // block face : axis 'z' wall plane at x (n=-1 faces -x, +1 faces +x) ; axis 'x' plane at z
  const face=(ax,c,u0,u1,y0,y1,n)=>{const rh=.75;let r=0;for(let y=y0;y<y1-.05;y+=rh,r++){const yt=Math.min(y+rh,y1),w=r%6==5?2.3:1.55;for(let u=u0-(r%2)*w/2;u<u1;u+=w){const a=Math.max(u,u0)+.025,b=Math.min(u+w,u1)-.025;if(b-a<.08)continue;const q=.62+.65*hash(r*17+u*3.1+c),X=c+n*.07*hash(r*5+u);const P=(v,h)=>ax=='z'?[X,h,v]:[v,h,X];const k=r%6==5?[.15*q,.085*q,.065*q]:st(A,q);const flip=(ax=='z')==(n<0);if(flip)cb.quad(P(b,y+.025),P(a,y+.025),P(a,yt-.025),P(b,yt-.025),k);else cb.quad(P(a,y+.025),P(b,y+.025),P(b,yt-.025),P(a,yt-.025),k)}}
   const P=(v,h)=>ax=='z'?[c-n*.02,h,v]:[v,h,c-n*.02];cb.quad(P(u0,y0),P(u1,y0),P(u1,y1),P(u0,y1),[.018,.018,.022])};
  const box=(x0,x1,y0,y1,z0,z1,k)=>{const P=(i,j,l)=>[i?x1:x0,j?y1:y0,l?z1:z0];cb.quad(P(0,0,0),P(0,0,1),P(0,1,1),P(0,1,0),k);cb.quad(P(0,0,0),P(0,1,0),P(1,1,0),P(1,0,0),k);cb.quad(P(0,0,1),P(1,0,1),P(1,1,1),P(0,1,1),k);cb.quad(P(0,1,0),P(0,1,1),P(1,1,1),P(1,1,0),k);cb.quad(P(1,0,0),P(1,1,0),P(1,1,1),P(1,0,1),k)};return{cb,face,box}};
 const {cb,face,box}=mk();const seg=(z0,z1,y0)=>{face('z',-TW,z0,z1,y0,WT,-1);face('z',TW,z0,z1,y0,WT,1);for(let z=z0;z<z1;z+=1.2)for(let i=0;i<3;i++){const q=.7+.5*hash(z*3+i);box(-TW+i*1.067+.02,-TW+(i+1)*1.067-.02,WT-.3,WT,z+.02,Math.min(z1,z+1.2)-.02,st(Eg,q))}for(let z=z0+.3;z<z1-1;z+=2.0){box(-TW-.05,-TW+.5,WT,WT+1.05,z,z+1.15,st(Eg,.75+.4*hash(z)));}box(-TW-.05,-TW+.45,WT,WT+.42,z0,z1,st(Eg,.8))};
 seg(-90,GZ[0],-.6);seg(GZ[1],90,-.6);seg(GZ[0],GZ[1],GH);face('x',GZ[0],-TW,TW,-.6,GH,1);face('x',GZ[1],-TW,TW,-.6,GH,-1);box(-TW,TW,GH-.1,GH,GZ[0],GZ[1],D);
 for(const z of[-64,-40,-17,17,29,53,77]){const r=2.9,H=14;face('z',-r-1,z-r,z+r,-.6,H,-1);face('z',r,z-r,z+r,-.6,H,1);face('x',z-r,-r-1,r,-.6,H,-1);face('x',z+r,-r-1,r,-.6,H,1);box(-r-1.2,r+.2,H-.25,H,z-r-.2,z+r+.2,st(Eg,.9));for(let i=0;i<4;i++)for(const s of[-1,1]){box(-r-1.2+i*1.95,-r-1.2+i*1.95+1.1,H,H+1.0,z+s*r-.25,z+s*r+.25,Eg);box(s<0?-r-1.2:r-.3,s<0?-r-.7:r+.2,H,H+1.0,z-r+i*1.7,z-r+i*1.7+1.0,Eg)}}
 // the city : flat roofed houses, lit windows
 const hs=(x,z,w,d,h)=>{const q=.75+.5*hash(x+z*3);face('z',x-w,z-d,z+d,-.3,h,-1);face('x',z-d,x-w,x+w,-.3,h,-1);face('x',z+d,x-w,x+w,-.3,h,1);box(x-w-.15,x+w+.15,h,h+.35,z-d-.15,z+d+.15,st(D,1.5*q));for(let i=0;i<3;i++){const wz=z-d+d*2*(i+.5)/3;if(hash(x*3+z+i)>.35){box(x-w-.12,x-w-.02,h*.45,h*.45+.95,wz-.35,wz+.35,[.02,.02,.02]);WIN.push([x-w-.16,h*.45+.45,wz])}}};
 for(let i=0;i<15;i++){const z=-49+i*7+hash(i)*1.2;hs(29+3*hash(i+2)+.02*z*z*.2,z,2.9,3.0,4.2+2.6*hash(i+4))}for(let i=0;i<34;i++)hs(38+hash(i)*30,-60+i*3.6,3,2.6,5+6*hash(i+7));for(const s of[-1,1])for(let i=0;i<4;i++)hs(8+i*6.2,s*(33+2*hash(i+s)),2.8,3,4+2*hash(i*3+s));
 g.add(cb.mesh());
 const sb=new SB();for(let i=0;i<16000;i++){const x=-4.5-hash(i*1.3)*62,z=(hash(i*2.7)-.5)*76;if(vn(x*.35,z*.35)<.36)continue;sb.blade([x,hT(x,z)-.03,z],.12+.3*hash(i*5.1),.02,[(hash(x)-.4)*.28,(hash(z)-.5)*.2],hash(x*z)*3,mix3([.05,.070,.075],[.13,.125,.085],hash(i*1.9)))}
 for(let i=0;i<420;i++){const s=i%2?1:-1,x=s<0?-3.5-hash(i+9)*60:2.6+hash(i+9)*22,z=(hash(i+3)-.5)*80;if(Math.hypot(x-8,z)<9&&s>0)continue;sb.rock([x,hT(x,z)-.05,z],(s<0?.12:.08)+.4*hash(i+6)**3,i,[.12,.12,.13])}
 // paving stones in the court
 for(let i=0;i<30;i++)for(let j=0;j<44;j++){const x=2+i*.88,z=-19+j*.88+(i%2)*.44;if(hash(i*7+j*3)<.25)continue;const q=.6+.6*hash(i*3+j*11),y=.012+.02*hash(i+j*5);sb.quad([x,y,z],[x,y,z+.82],[x+.82,y,z+.82],[x+.82,y,z],[.105*q,.100*q,.105*q])}
 // the old tree
 const TR=[12.5,0,-10.5];const br=(a,d,L,r,n)=>{const b=add(a,d,L);sb.log(a,b,r,[.075,.055,.045]);if(n==0){for(let i=0;i<46;i++){const p=add(b,[(hash(i+L*9+a[0])-.5)*2.1,(hash(i*3+a[2])-.5)*1.3,(hash(i*5+a[1])-.5)*2.1]);const u=hash(i*7+L)*6;sb.tri(p,add(p,[C(u)*.34,.12,S(u)*.34]),add(p,[C(u+1.2)*.34,-.05,S(u+1.2)*.34]),[.035,.060,.040])}return}for(let i=0;i<3;i++){const an=i*2.1+hash(L*7+n+i)*1.2;br(b,nrm(add(d,[C(an)*.85,.18,S(an)*.85])),L*.74,r*.62,n-1)}};br(TR,[.08,1,.05],2.4,.42,3);
 g.add(sb.mesh());scene.add(g);sets.W=g;
 {const w=new WB();for(const s of[0,1])for(let i=0;i<4;i++){const z=GZ[0]+.05+(s*4+i)*.745;w.beam([-.55,-.1,z+.37],[-.55,GH-.05,z+.37],.355,.13,[.17,.10,.06],[0,0,1])}for(const y of[1.1,3.1,5.1])w.beam([-.78,y,GZ[0]+.1],[-.78,y,GZ[1]-.1],.17,.10,[.10,.085,.08],[0,1,0]);const m=w.mesh();scene.add(m);sets.gate=m}
 trail=new E.Cloth(6000);trail.m.material=new T3.ShaderMaterial({glslVersion:T3.GLSL3,transparent:true,depthWrite:false,side:T3.DoubleSide,blending:T3.AdditiveBlending,vertexShader:`in vec4 col;out vec4 c;void main(){c=col;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,fragmentShader:`precision highp float;layout(location=0) out vec4 O;in vec4 c;void main(){O=vec4(c.rgb*c.a,1.);}`});trail.m.userData.noSh=1;trail.m.renderOrder=8}
const WIN=[];const KH=[0,0];

// ---------- textured cards : drawings and screens
class Pic{constructor(w,h,n=1,k=1){this.cv=document.createElement('canvas');this.cv.width=w;this.cv.height=h;this.x=this.cv.getContext('2d');this.t=new T3.CanvasTexture(this.cv);this.t.anisotropy=8;const g=this.g=new T3.BufferGeometry();this.p=new Float32Array(n*12);this.u=new Float32Array(n*8);const ix=[];for(let i=0;i<n;i++)ix.push(i*4,i*4+1,i*4+2,i*4,i*4+2,i*4+3);g.setAttribute('position',new T3.BufferAttribute(this.p,3));g.setAttribute('uv',new T3.BufferAttribute(this.u,2));g.setIndex(ix);
 this.gain={value:k};this.m=new T3.Mesh(g,new T3.ShaderMaterial({glslVersion:T3.GLSL3,side:T3.DoubleSide,uniforms:{m:{value:this.t},k:this.gain},vertexShader:`out vec2 q;void main(){q=uv;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,fragmentShader:`precision highp float;layout(location=0) out vec4 O;in vec2 q;uniform sampler2D m;uniform float k;void main(){vec3 c=texture(m,q).rgb;O=vec4(pow(c,vec3(2.2))*k,1.);}`}));this.m.frustumCulled=false;this.m.userData.noSh=1;this.m.visible=false;scene.add(this.m);this.n=0;this.key=null;PICS.push(this)}
 draw(key,f){if(this.key===key)return this;this.key=key;this.x.save();f(this.x,this.cv.width,this.cv.height);this.x.restore();this.t.needsUpdate=true;return this}
 begin(k){this.n=0;this.gain.value=k??this.gain.value;return this}
 quad(a,b,c,d,u0=0,v0=0,u1=1,v1=1){const i=this.n++;this.p.set([...a,...b,...c,...d],i*12);this.u.set([u0,v0,u1,v0,u1,v1,u0,v1],i*8);return this}
 end(){this.g.setDrawRange(0,this.n*6);this.g.attributes.position.needsUpdate=true;this.g.attributes.uv.needsUpdate=true;this.m.visible=this.n>0}}
let pDraw,pScr,pPhone,pDraw2;
// the boy's drawing : hero on a horse
const drawArt=(x,W,H)=>{x.fillStyle='#f4efe2';x.fillRect(0,0,W,H);x.strokeStyle='#b9c6dc';x.lineWidth=2;for(let y=70;y<H;y+=46){x.beginPath();x.moveTo(0,y);x.lineTo(W,y);x.stroke()}x.scale(W/700,H/900);x.lineCap='round';x.lineJoin='round';const L=(c,w,...p)=>{x.strokeStyle=c;x.lineWidth=w;x.beginPath();x.moveTo(p[0],p[1]);for(let i=2;i<p.length;i+=2)x.lineTo(p[i],p[i+1]);x.stroke()};const O=(c,w,a,b,r,f)=>{x.beginPath();x.arc(a,b,r,0,7);if(f){x.fillStyle=f;x.fill()}x.strokeStyle=c;x.lineWidth=w;x.stroke()};
 x.fillStyle='#23304f';x.font='italic 400 84px Ge';x.textAlign='center';x.fillText('My Film',350,130);O('#e3a516',12,560,250,56,'#ffd84a');
 const k='#23304f';x.fillStyle='#dfe4ee';x.beginPath();x.ellipse(330,560,150,62,-.18,0,7);x.fill();x.strokeStyle=k;x.lineWidth=13;x.stroke();L(k,34,450,520,530,410);L(k,30,530,410,600,440);L(k,14,515,395,520,360);L(k,17,430,580,520,630,560,590);L(k,17,410,600,480,680,540,670);L(k,17,220,600,150,690,110,780);L(k,17,250,610,210,720,160,800);L(k,12,185,540,110,560,90,640);
 x.fillStyle='#c8232c';x.fillRect(270,490,90,90);L(k,15,320,490,330,390);O(k,13,335,340,44,'#ffffff');L('#f0b013',24,325,395,230,380,150,410,80,380);L(k,13,330,410,410,370);L('#6b7ea8',13,410,370,470,230);L(k,13,320,490,350,560);
 L('#c8232c',12,60,850,640,850)};
const scrArt=(n,lab='SUBSCRIBERS')=>(x,W,H)=>{x.fillStyle='#0a1020';x.fillRect(0,0,W,H);x.fillStyle='#16213c';x.fillRect(0,0,W,H*.09);x.textAlign='center';x.textBaseline='middle';x.fillStyle='#d2202c';const s=H*.10,cx=W/2,cy=H*.23;x.beginPath();x.moveTo(cx-s*.75,cy-s*.95);x.lineTo(cx+s,cy);x.lineTo(cx-s*.75,cy+s*.95);x.closePath();x.fill();x.fillStyle='#fff';x.font=`700 ${n.length>7?H*.215:n.length>3?H*.27:H*.42}px Arial,Helvetica,sans-serif`;x.fillText(n,W/2,H*.55);x.fillStyle='#ffcf3a';x.font=`700 ${H*.105}px Arial,Helvetica,sans-serif`;x.fillText(lab,W/2,H*.85)};
// ---------- the room, far from the battlefield
const OX=300,ZW=-2.3;
function buildRoom(){const s=new SB();const box=(x0,x1,y0,y1,z0,z1,k)=>{x0+=OX;x1+=OX;const P=(i,j,l)=>[i?x1:x0,j?y1:y0,l?z1:z0];s.quad(P(0,0,0),P(0,0,1),P(0,1,1),P(0,1,0),k);s.quad(P(0,0,0),P(0,1,0),P(1,1,0),P(1,0,0),k);s.quad(P(0,0,1),P(1,0,1),P(1,1,1),P(0,1,1),k);s.quad(P(0,1,0),P(0,1,1),P(1,1,1),P(1,1,0),k);s.quad(P(1,0,0),P(1,1,0),P(1,1,1),P(1,0,1),k);s.quad(P(0,0,0),P(1,0,0),P(1,0,1),P(0,0,1),k)};
 for(let i=0;i<34;i++)for(let j=0;j<5;j++){const z=-2.4+i*.3,x=-5.6+j*2.4+(i%3)*.8-1;const q=.7+.6*hash(i*5+j);box(x+.01,x+2.39,-.1,0,z+.008,z+.292,[.115*q,.062*q,.036*q])}
 for(let i=0;i<30;i++){const x=-5.6+i*.4,q=i%2?1:.84;box(x,x+.4,1.0,9,ZW-.2,ZW,[.105*q,.115*q,.165*q])}for(let i=0;i<19;i++)box(-5.6+i*.62+.02,-5.6+i*.62+.60,.12,.98,ZW-.2,ZW+.03,[.085,.050,.034]);box(-5.6,6.4,.96,1.04,ZW-.2,ZW+.07,[.13,.078,.05]);box(-5.6,6.4,0,.13,ZW-.2,ZW+.06,[.13,.078,.05]);
 box(-5.8,-5.4,0,9,-2.5,8,[.09,.10,.145]);box(6.2,6.6,0,9,-2.5,8,[.09,.10,.145]);
 // window
 box(-2.25,-.75,1.45,3.15,ZW,ZW+.05,[.012,.020,.060]);for(const x of[-2.30,-1.53,-.78])box(x,x+.06,1.4,3.2,ZW,ZW+.11,[.17,.10,.06]);for(const y of[1.38,2.27,3.17])box(-2.34,-.68,y,y+.07,ZW,ZW+.12,[.17,.10,.06]);
 for(const sd of[0,1])for(let i=0;i<7;i++){const x=(sd?-.70:-2.92)+i*.09;box(x,x+.085,1.0,3.4,ZW+.02,ZW+.09+(i%2)*.05,[.20,.045,.045])}box(-3.05,.05,3.4,3.46,ZW+.02,ZW+.14,[.17,.10,.06]);
 // shelf and books
 box(1.7,3.5,2.75,2.81,ZW,ZW+.32,[.15,.09,.055]);for(let i=0;i<13;i++){const x=1.76+i*.125,h=.26+.14*hash(i*3);box(x,x+.105,2.81,2.81+h,ZW+.03,ZW+.27,[[.30,.05,.05],[.05,.12,.24],[.26,.18,.05],[.06,.18,.11]][i%4])}
 // desk + chair
 box(.42,2.55,.70,.77,-1.75,-.45,[.20,.115,.06]);for(const x of[.50,2.40])for(const z of[-1.67,-.60])box(x,x+.09,0,.70,z,z+.09,[.15,.085,.045]);box(-.30,.18,.44,.50,-1.36,-.84,[.17,.095,.05]);for(const x of[-.28,.10])for(const z of[-1.33,-.92])box(x,x+.06,0,.44,z,z+.06,[.13,.07,.04]);box(-.32,-.25,.5,1.15,-1.36,-.84,[.17,.095,.05]);
 box(-2.4,3.4,.001,.012,-2.0,1.6,[.05,.045,.10]);box(-2.2,3.2,.012,.016,-1.8,1.4,[.085,.05,.075]);
 // door on the right
 box(4.2,5.4,0,2.6,ZW,ZW+.06,[.10,.055,.035]);box(4.1,4.2,0,2.7,ZW,ZW+.12,[.17,.10,.06]);box(5.4,5.5,0,2.7,ZW,ZW+.12,[.17,.10,.06]);box(4.1,5.5,2.6,2.7,ZW,ZW+.12,[.17,.10,.06]);
 const m=s.mesh();const g=new T3.Group();g.add(m);scene.add(g);sets.R=g;pDraw=new Pic(700,900,180,.75);pDraw2=new Pic(700,900,4,.5);pScr=new Pic(960,600,1,1.2);pPhone=new Pic(360,640,1,1.5)}
// ---------- the giant desk top
const DX=600;function buildDesk(){const s=new SB();const box=(x0,x1,y0,y1,z0,z1,k,sk=0)=>{x0+=DX;x1+=DX;const P=(i,j,l)=>[(i?x1:x0)+sk*(l?1:-1),j?y1:y0,l?z1:z0];s.quad(P(0,0,0),P(0,0,1),P(0,1,1),P(0,1,0),k);s.quad(P(0,0,0),P(0,1,0),P(1,1,0),P(1,0,0),k);s.quad(P(0,0,1),P(1,0,1),P(1,1,1),P(0,1,1),k);s.quad(P(0,1,0),P(0,1,1),P(1,1,1),P(1,1,0),k);s.quad(P(1,0,0),P(1,1,0),P(1,1,1),P(1,0,1),k)};
 for(let i=0;i<26;i++)for(let j=0;j<5;j++){const q=.75+.5*hash(i*7+j);box(-45+j*18+(i%2)*6,-45+j*18+17.94+(i%2)*6,-.4,-.03,-26+i*2.2,-26+i*2.2+2.15,[.15*q,.083*q,.045*q])}
 box(-9,8,-.03,-.004,-6.5,9,[.30,.29,.262],.7);box(-19,-7,-.03,-.012,-3,14,[.35,.335,.30],-1.2);box(6,20,-.03,-.014,-2,13,[.36,.345,.31],1.5);for(let i=0;i<15;i++)box(-8.6,7.6,-.004,.0,-5.8+i*1.0,-5.76+i*1.0,[.17,.20,.28],0);
 // keyboard deck
 box(-13,13,-.03,.45,-17,-7.4,[.085,.09,.105]);for(let r=0;r<5;r++)for(let c=0;c<14;c++){const x=-12.2+c*1.75+(r%2)*.3;box(x,x+1.5,.45,.72,-16+r*1.7,-16+r*1.7+1.42,[.030,.032,.042])}
 box(-12.6,12.6,-.03,13.2,-18.4,-17.9,[.030,.032,.040]);
 box(25,30,0,2.0,12,15,[.34,.13,.14],.4);scene.add(s.mesh());const m=scene.children[scene.children.length-1];sets.D=m}
const deskProps=(o={})=>{const pen=(a,b,r,c)=>{const d=nrm(sub(b,a));caps.add(add(a,d,.8),b,r,r,c);caps.add(a,add(a,d,.8),.05,r,[.42,.30,.18]);caps.add(a,add(a,d,.22),.03,.09,[.03,.03,.04]);caps.add(b,add(b,d,.35),r*1.03,r*1.03,[.30,.31,.34]);caps.add(add(b,d,.35),add(b,d,.9),r*.95,r*.95,[.50,.16,.18])};if(o.pens!==0)pen([DX-13,.42,3.5],[DX-3.5,.42,-6.3],.42,[.52,.32,.03]);if(o.pens!==0)pen([DX+5,.38,7.6],[DX+15,.38,-4.5],.38,[.05,.15,.36]);
 for(let i=0;i<26;i++){const a=i/26*PI2;caps.add([DX-15+C(a)*2.4,.2,-5+S(a)*2.4],[DX-15+C(a)*2.4,4.6,-5+S(a)*2.4],.36,.36,[.42,.05,.05])}for(let i=0;i<9;i++){const a=-1.2+i*.3,e=a+.3;caps.add([DX-12.4+C(a)*1.5,2.4+S(a)*1.5,-4.4],[DX-12.4+C(e)*1.5,2.4+S(e)*1.5,-4.4],.28,.28,[.42,.05,.05])}
 for(const[x,z,r]of[[-13,9.5,1.0],[13.5,7.6,1.3],[17,-4.4,.9]])for(let i=0;i<9;i++){const a=hash(i+x)*PI2,b=hash(i*2+z)*PI2;caps.add([DX+x+C(a)*r*.4,r*.75+S(b)*r*.3,z+S(a)*r*.4],[DX+x-C(b)*r*.4,r*.75+C(a)*r*.3,z-S(b)*r*.4],r*.42,r*.34,[.44,.42,.37])}};
