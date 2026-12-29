const vis=k=>{for(const q in sets)sets[q].visible=k.includes(q)};
// ================= world : a fortress wall along z at x=0. Outside x<0 (the army), inside x>0 (the enemy city)
const PH=0,WT=9,TW=1.6,GZ=[20,26],GH=6.2;const ex=z=>999;
const hT=(x,z)=>{const n=fbm(x*.09+3,z*.09+7,3)-.45;const f=ss(1.5,9,Math.abs(x))*ss(-2,-8,x)+ss(60,90,x);return n*1.1*f*ss(3,9,Math.abs(z)+Math.max(0,-x-26))+ss(-85,-150,x)*(12+26*fbm(x*.02,z*.02+4,3))+ss(70,140,Math.abs(z))*14*n*f+ss(-26,-40,x)*1.2*n};
let trail;
function build(){const g=new T3.Group();g.add(E.terrain(hT,-170,90,-130,130,260,260,0));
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
