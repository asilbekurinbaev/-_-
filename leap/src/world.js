const vis=k=>{for(const q in sets)sets[q].visible=k.includes(q)};
// ================= world : plateau x<0 (14 m above the river), cliff at x~0, river 0..50, far bank
const PH=11,KH=[-100,-10];const ex=z=>(1.5*S(z*.21)+.9*S(z*.53+1))*ss(3,11,Math.abs(z));
const hT=(x,z)=>{const e=ex(z),n=fbm(x*.10+3,z*.10+7,3)-.45;let top=PH+n*1.1*ss(3,14,Math.abs(z)+0)+n*.25;const d=Math.hypot(x-KH[0],z-KH[1]);top+=6.5*Math.exp(-Math.pow(d/9,3));top+=ss(-150,-205,x)*18*(.4+1.2*fbm(x*.02,z*.02+4,3));top+=ss(45,120,Math.abs(z))*6*n;
 const c=ss(e-.15,e+1.9,x+n*.5);let y=mix(top,-14,c);if(x>6)y=-14+8.2*ss(22,44,x)+5.2*ss(44,60,x+n*5)+ss(60,135,x)*(17+20*n)+n*1.2*ss(40,56,x);return y};
let trail;
function build(){const g=new T3.Group();const NX=420,NZ=260;const m=E.terrain(()=>0,0,1,0,1,NX,NZ,0);const pa=m.geometry.attributes.position;const XU=u=>u<.38?mix(-215,-26,u/.38):u<.62?mix(-26,-1.6,(u-.38)/.24):u<.80?mix(-1.6,4.4,(u-.62)/.18):mix(4.4,160,Math.pow((u-.80)/.20,1.3));for(let i=0;i<pa.count;i++){const u=pa.getX(i),w=pa.getZ(i)*2-1;const z=Math.sign(w)*Math.pow(Math.abs(w),1.7)*140;const x=XU(u)+(u>.5&&u<.85?ex(z):0);pa.setXYZ(i,x,hT(x,z),z)}m.geometry.computeVertexNormals();m.geometry.computeBoundingSphere();g.add(m);
 const sb=new SB();
 // rock face
 for(let i=0;i<1500;i++){const z=(hash(i*1.3)-.5)*2;const zz=Math.sign(z)*Math.pow(Math.abs(z),1.5)*95,u=hash(i*2.9);const y=mix(-6.5,PH-1.3,u);const s=.7+1.9*hash(i*3.7)**2;const x=ex(zz)+mix(2.6,.15,u)+.2-.25*s;const q=.7+.6*hash(i*7.1);sb.rock([x,y,zz],s,i,[.085*q,.092*q,.115*q])}
 for(let i=0;i<950;i++){const z=(hash(i*4.7)-.5)*2;const zz=Math.sign(z)*Math.pow(Math.abs(z),1.4)*70,s=.45+.6*hash(i*3.1);const q=.7+.6*hash(i*7.7);sb.rock([ex(zz)+.28+.45*hash(i*2.2),PH-.10-.42*s-1.2*hash(i*5.2)**2,zz],s,i+31,[.085*q,.092*q,.115*q])}
 for(let i=0;i<90;i++){const z=(hash(i*4.3)-.5)*90,s=.5+1.6*hash(i*3.1);sb.rock([3+4*hash(i*2.2)+ex(z),WL-.2-.3*s,z],s,i+99,[.10,.105,.125])}
 // plateau : grass, stones ; far bank
 for(let i=0;i<17000;i++){const x=-Math.pow(hash(i*1.3),1.25)*78+ex(0)-.2,z=(hash(i*2.7)-.5)*64;if(x>ex(z)-.25)continue;if(vn(x*.35,z*.35)<.38)continue;sb.blade([x,hT(x,z)-.03,z],.14+.32*hash(i*5.1),.02,[(hash(x)-.4)*.28,(hash(z)-.5)*.2],hash(x*z)*3,mix3([.05,.070,.075],[.13,.125,.085],hash(i*1.9)))}
 for(let i=0;i<3500;i++){const x=-74-hash(i*1.3)*34,z=-10+(hash(i*2.7)-.5)*34;if(vn(x*.35,z*.35)<.38)continue;sb.blade([x,hT(x,z)-.03,z],.14+.3*hash(i*5.1),.02,[(hash(x)-.4)*.28,(hash(z)-.5)*.2],hash(x*z)*3,[.08,.09,.08])}
 for(let i=0;i<300;i++){const x=-2-hash(i+9)*85,z=(hash(i+3)-.5)*90;if(Math.abs(z)<3)continue;sb.rock([x,hT(x,z)-.05,z],.12+.55*hash(i+6)**3,i,[.12,.125,.14])}
 for(let i=0;i<260;i++){const x=47+hash(i+19)*60,z=(hash(i+13)-.5)*100;sb.rock([x,hT(x,z)-.05,z],.15+1.0*hash(i+6)**3,i,[.12,.125,.14])}
 for(let i=0;i<5000;i++){const x=53+hash(i*1.3)*22,z=(hash(i*2.7)-.5)*46;sb.blade([x,hT(x,z)-.03,z],.14+.32*hash(i*5.1),.02,[(hash(x)-.4)*.28,(hash(z)-.5)*.2],hash(x*z)*3,mix3([.05,.070,.075],[.13,.125,.085],hash(i*1.9)))}
 g.add(sb.mesh());scene.add(g);sets.W=g;sets.water=E.water();
 trail=new E.Cloth(6000);trail.m.material=new T3.ShaderMaterial({glslVersion:T3.GLSL3,transparent:true,depthWrite:false,side:T3.DoubleSide,blending:T3.AdditiveBlending,vertexShader:`in vec4 col;out vec4 c;void main(){c=col;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,fragmentShader:`precision highp float;layout(location=0) out vec4 O;in vec4 c;void main(){O=vec4(c.rgb*c.a,1.);}`});trail.m.userData.noSh=1;trail.m.renderOrder=8}
