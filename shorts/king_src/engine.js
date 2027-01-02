import * as T from 'three';
export const W=1080,H=1920;
export const v=(x,y,z)=>[x,y,z], add=(a,b,s=1)=>[a[0]+b[0]*s,a[1]+b[1]*s,a[2]+b[2]*s], sub=(a,b)=>[a[0]-b[0],a[1]-b[1],a[2]-b[2]],
 dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2], len=a=>Math.hypot(...a), nrm=a=>{const l=len(a)||1;return[a[0]/l,a[1]/l,a[2]/l]},
 cross=(a,b)=>[a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]], mix=(a,b,k)=>a+(b-a)*k, mix3=(a,b,k)=>[mix(a[0],b[0],k),mix(a[1],b[1],k),mix(a[2],b[2],k)];
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), ss=(a,b,x)=>{x=cl((x-a)/(b-a));return x*x*(3-2*x)};
export const hash=n=>{const s=Math.sin(n*127.1+311.7)*43758.5453;return s-Math.floor(s)};
const h2=(x,y)=>hash(x*1.7+y*57.31);
export const vn=(x,y)=>{const i=Math.floor(x),j=Math.floor(y);let f=x-i,g=y-j;f=f*f*(3-2*f);g=g*g*(3-2*g);return mix(mix(h2(i,j),h2(i+1,j),f),mix(h2(i,j+1),h2(i+1,j+1),f),g)};
export const fbm=(x,y,o=4)=>{let s=0,a=.5;for(let i=0;i<o;i++){s+=a*vn(x,y);x=x*2.03+7;y=y*2.03+3;a*=.5}return s};
// ---------- renderer
export let R,noiseTex,cam=new T.PerspectiveCamera(40,W/H,.05,900);
export const scene=new T.Scene();
const NL=8;
export const U={uT:{value:0},uKeyDir:{value:new T.Vector3(0,1,0)},uKeyCol:{value:new T.Vector3()},uAmbT:{value:new T.Vector3()},uAmbB:{value:new T.Vector3()},
 uRim:{value:new T.Vector3()},uPL:{value:[...Array(NL)].map(()=>new T.Vector4())},uPC:{value:[...Array(NL)].map(()=>new T.Vector3())},
 uFog:{value:new T.Vector3()},uFogD:{value:.01},uFogH:{value:0},uFogHK:{value:0},uShM:{value:new T.Matrix4()},uSh:{value:null},uShP:{value:1/4096},uN:{value:null},
 uG1:{value:new T.Vector3()},uG2:{value:new T.Vector3()},uOut:{value:.0009},uClip:{value:-99},uWet:{value:0}};
const COMMON=`precision highp float;uniform float uT,uFogD,uFogH,uFogHK,uShP;uniform vec3 uKeyDir,uKeyCol,uAmbT,uAmbB,uRim,uFog;uniform vec4 uPL[${NL}];uniform vec3 uPC[${NL}];uniform mat4 uShM;uniform highp sampler2DShadow uSh;uniform sampler2D uN;uniform float uClip;
vec3 fogit(vec3 c,vec3 P){vec3 d=P-cameraPosition;float L=length(d);float f=1.-exp(-L*uFogD);
 float n=texture(uN,P.xz*.012+vec2(uT*.006,0.)).r;float hf=uFogHK*exp(-max(0.,P.y-uFogH)*.55)*(1.-exp(-L*.05))*(.35+1.1*n);
 vec3 gl=vec3(0.);for(int i=0;i<${NL};i++){vec3 q=uPL[i].xyz-cameraPosition;float t=clamp(dot(q,d)/max(L*L,.01),0.,1.);vec3 r=uPL[i].xyz-cameraPosition-d*t;gl+=uPC[i]*.0035/(1.+dot(r,r)*1.6);}
 return mix(c,uFog,clamp(f+hf,0.,1.))+gl;}
float gSpec=0.;
vec3 lit(vec3 P,vec3 N,vec3 alb,float rimk){if(P.y<uClip)discard;
 vec4 s=uShM*vec4(P+N*.03,1.);float sh=1.;if(all(greaterThan(s.xyz,vec3(0.)))&&all(lessThan(s.xyz,vec3(1.)))){sh=0.;float a=fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.2)))*43758.5)*6.28;
  for(int i=0;i<10;i++){float r=sqrt((float(i)+.5)/10.)*2.4*uShP;float t=a+float(i)*2.4;sh+=texture(uSh,vec3(s.xy+r*vec2(cos(t),sin(t)),s.z-.0012));}sh/=10.;}
 float nl=dot(N,uKeyDir);float k=smoothstep(-.05,.8,nl);
 vec3 L=mix(uAmbB,uAmbT,N.y*.5+.5)+uKeyCol*k*sh;
 for(int i=0;i<${NL};i++){vec3 q=uPL[i].xyz-P;float d2=dot(q,q);float w=max(0.,dot(N,q)/sqrt(d2)*.7+.3);L+=uPC[i]*w/(1.+d2*uPL[i].w);}
 vec3 V=normalize(cameraPosition-P);float rm=pow(1.-max(0.,dot(N,V)),3.)*rimk;vec3 sp=vec3(0.);if(gSpec>0.){vec3 Hh=normalize(V+uKeyDir);sp+=uKeyCol*sh*pow(max(0.,dot(N,Hh)),50.)*2.2*gSpec;for(int i=0;i<4;i++){vec3 q=uPL[i].xyz-P;float d2=dot(q,q);vec3 h=normalize(V+q/sqrt(d2));sp+=uPC[i]/(1.+d2*uPL[i].w)*pow(max(0.,dot(N,h)),40.)*1.4*gSpec;}}
 return alb*L+uRim*rm*(.4+.6*sh)+sp;}
`;
const mat=(vs,fs,o={})=>new T.ShaderMaterial({glslVersion:T.GLSL3,uniforms:{...U,...(o.u||{})},vertexShader:vs,fragmentShader:'layout(location=0) out highp vec4 O;\n'+(o.raw?'precision highp float;\n':COMMON)+fs,...(o.p||{})});
// ---------- capsule batch
const CAPV=`in vec3 dir;in float en;in vec4 iA;in vec4 iB;in vec4 iC;uniform float uOut;out vec3 vP,vN;out vec4 vC;out vec3 vL;
void main(){vec3 ax=iB.xyz-iA.xyz;float l=length(ax);ax=l>1e-5?ax/l:vec3(0,1,0);vec3 t=abs(ax.y)<.95?vec3(0,1,0):vec3(1,0,0);vec3 u=normalize(cross(t,ax)),w=cross(u,ax);
 float r=mix(iA.w,iB.w,en);vec3 n=u*dir.x+ax*dir.y+w*dir.z;vec3 c=mix(iA.xyz,iB.xyz,en);
 #ifdef OUTL
 r+=uOut*length(c-cameraPosition)*projectionMatrix[1][1]*.0+uOut*length(c-cameraPosition);
 #endif
 vP=c+n*r;vN=n;vC=iC;vL=vec3(dir.xz*r*3.,en*l*1.5);gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`;
const batches=[];
export class Caps{constructor(max,ns,nr,outline=true){this.max=max;this.n=0;const d=[],e=[],ix=[];const rows=nr*2;
 for(let i=0;i<rows;i++){const top=i>=nr;const ph=top?(i-nr)/(nr-1)*Math.PI/2:-Math.PI/2+i/(nr-1)*Math.PI/2;for(let j=0;j<=ns;j++){const a=j/ns*2*Math.PI;d.push(Math.cos(ph)*Math.cos(a),Math.sin(ph),Math.cos(ph)*Math.sin(a));e.push(top?1:0)}}
 for(let i=0;i<rows-1;i++)for(let j=0;j<ns;j++){const p=i*(ns+1)+j,q=p+ns+1;ix.push(p,q,p+1,p+1,q,q+1)}
 const g=this.g=new T.InstancedBufferGeometry();g.setAttribute('dir',new T.Float32BufferAttribute(d,3));g.setAttribute('position',new T.Float32BufferAttribute(d,3));g.setAttribute('en',new T.Float32BufferAttribute(e,1));g.setIndex(ix);
 for(const k of['iA','iB','iC']){this[k]=new T.InstancedBufferAttribute(new Float32Array(max*4),4);this[k].setUsage(T.DynamicDrawUsage);g.setAttribute(k,this[k])}
 const FS=`in vec3 vP,vN;in vec4 vC;in vec3 vL;void main(){vec3 N=normalize(vN);vec3 a=vC.rgb;float rk=.6;if(vC.a>1.5){float n=texture(uN,vL.xy*.10+vL.z*vec2(.09,.05)+vC.a*.37).r;a=mix(a,vec3(.62,.55,.47),smoothstep(.52,.56,n));}
  float em=vC.a>1.5?0.:vC.a;vec3 c=lit(vP,N,a,rk);c=mix(c,a,em);O=vec4(fogit(c,vP),1.);}`;
 this.m=new T.Mesh(g,mat(CAPV,FS));this.sm=mat(CAPV,`void main(){O=vec4(1.);}`);this.o=outline?new T.Mesh(g,mat('#define OUTL\n'+CAPV,`in vec3 vP,vN;in vec4 vC;void main(){O=vec4(fogit(vec3(.004,.005,.012),vP),1.);}`,{p:{side:T.BackSide}})):null;
 for(const m of[this.m,this.o])if(m){m.frustumCulled=false;scene.add(m)}this.m.userData.sh=this.sm;batches.push(this)}
 add(a,b,ra,rb,c,em=0){if(this.n>=this.max)return;const i=this.n++*4,A=this.iA.array,B=this.iB.array,C=this.iC.array;A[i]=a[0];A[i+1]=a[1];A[i+2]=a[2];A[i+3]=ra;B[i]=b[0];B[i+1]=b[1];B[i+2]=b[2];B[i+3]=rb;C[i]=c[0];C[i+1]=c[1];C[i+2]=c[2];C[i+3]=em}
 flush(){this.g.instanceCount=this.n;for(const k of['iA','iB','iC']){const a=this[k];a.clearUpdateRanges();a.addUpdateRange(0,this.n*4);a.needsUpdate=this.n>0}this.m.visible=this.n>0;if(this.o)this.o.visible=this.n>0}}
// ---------- boxes (oriented: centre, X axis*half, Y axis*half, thickness)
const BOXV=`in vec3 iP,iX,iY,iK;in float iZ;uniform float uOut;out vec3 vP,vN;out vec3 vC;out vec2 vU;void main(){vec3 z=normalize(cross(iX,iY));vec3 c=iP+iX*position.x+iY*position.y+z*(iZ*position.z-dot(position.xy,position.xy)*length(iX)*(iZ<.05?.16:0.));
 vec3 N=normalize(normalize(iX)*normal.x+normalize(iY)*normal.y+z*normal.z+(iZ<.05?(normalize(iX)*position.x+normalize(iY)*position.y)*.35*abs(normal.z):vec3(0.)));
 #ifdef OUTL
 c+=normalize(normalize(iX)*position.x+normalize(iY)*position.y+z*position.z)*uOut*1.6*length(iP-cameraPosition);
 #endif
 vP=c;vN=N;vC=iK;vU=position.xy;gl_Position=projectionMatrix*viewMatrix*vec4(c,1.);}`;
export class Boxes{constructor(max,disc,drum){this.max=max;this.n=0;const b=disc||drum?new T.CylinderGeometry(1,1,2,22,1).rotateX(Math.PI/2):new T.BoxGeometry(2,2,2,1,1,1);const g=this.g=new T.InstancedBufferGeometry();g.index=b.index;g.attributes.position=b.attributes.position;g.attributes.normal=b.attributes.normal;
 this.a={};for(const[k,s]of[['iP',3],['iX',3],['iY',3],['iK',3],['iZ',1]]){this.a[k]=new T.InstancedBufferAttribute(new Float32Array(max*s),s);g.setAttribute(k,this.a[k])}
 this.m=new T.Mesh(g,mat(BOXV,`in vec3 vP,vN,vC;in vec2 vU;void main(){vec3 a=vC;float R=length(vU);if(${disc?'true':'false'}){float an=atan(vU.y,vU.x);float q=step(0.,sin(an*2.+.4));a=mix(vC,vec3(.10,.095,.09),q*.8);a*=.65+.6*texture(uN,vec2(vU.x*.9,vU.y*.07)).r;a=mix(a,vec3(.20,.20,.23),step(.93,R)+step(R,.24));a*=1.-.5*smoothstep(.24,.30,R)*smoothstep(.36,.30,R);}else{float g=texture(uN,vU*.42+vC.rg*9.).r*.7+texture(uN,vU*1.7+vC.gr*7.).r*.3;a*=.5+1.0*g;}O=vec4(fogit(lit(vP,normalize(vN),a,.35),vP),1.);}`));
 this.o=new T.Mesh(g,mat('#define OUTL\n'+BOXV,`in vec3 vP;void main(){O=vec4(fogit(vec3(.004,.005,.012),vP),1.);}`,{p:{side:T.BackSide}}));this.m.userData.sh=mat(BOXV,`void main(){O=vec4(1.);}`);
 for(const m of[this.m,this.o]){m.frustumCulled=false;scene.add(m)}batches.push(this)}
 add(p,x,y,z,c){if(this.n>=this.max)return;const i=this.n++;this.a.iP.array.set(p,i*3);this.a.iX.array.set(x,i*3);this.a.iY.array.set(y,i*3);this.a.iK.array.set(c,i*3);this.a.iZ.array[i]=z}
 flush(){this.g.instanceCount=this.n;for(const k in this.a)this.a[k].needsUpdate=true;this.m.visible=this.o.visible=this.n>0}}
// ---------- dynamic cloth: grids rows x cols
export class Cloth{constructor(max){this.max=max;const g=this.g=new T.BufferGeometry();this.p=new Float32Array(max*3);this.c=new Float32Array(max*4);this.nn=new Float32Array(max*3);this.ix=new Uint32Array(max*6);this.n=0;this.k=0;
 g.setAttribute('position',new T.BufferAttribute(this.p,3));g.setAttribute('col',new T.BufferAttribute(this.c,4));g.setAttribute('normal',new T.BufferAttribute(this.nn,3));g.setIndex(new T.BufferAttribute(this.ix,1));
 const vs=`in vec4 col;out vec3 vP,vN;out vec4 vC;void main(){vP=position;vN=normal;vC=col;gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`;
 this.m=new T.Mesh(g,mat(vs,`in vec3 vP,vN;in vec4 vC;void main(){vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;vec3 c=lit(vP,N,vC.rgb,.3);c=mix(c,vC.rgb*(.55+.45*abs(N.y)+.25*N.x),vC.a);O=vec4(fogit(c,vP),1.);}`,{p:{side:T.DoubleSide}}));this.m.userData.sh=mat(vs,`void main(){O=vec4(1.);}`,{p:{side:T.DoubleSide}});this.m.frustumCulled=false;scene.add(this.m);batches.push(this)}
 grid(rows,col,em=0){const nr=rows.length,nc=rows[0].length;const b=this.n;for(let i=0;i<nr;i++)for(let j=0;j<nc;j++){const q=this.n++;this.p.set(rows[i][j],q*3);this.c.set([...col,em],q*4);
   const a=sub(rows[Math.min(nr-1,i+1)][j],rows[Math.max(0,i-1)][j]),e=sub(rows[i][Math.min(nc-1,j+1)],rows[i][Math.max(0,j-1)]);this.nn.set(nrm(cross(e,a)),q*3)}
  for(let i=0;i<nr-1;i++)for(let j=0;j<nc-1;j++){const p=b+i*nc+j;this.ix.set([p,p+1,p+nc,p+1,p+nc+1,p+nc],this.k);this.k+=6}}
 flush(){this.g.setDrawRange(0,this.k);for(const k of['position','col','normal'])this.g.attributes[k].needsUpdate=true;this.g.index.needsUpdate=true;this.m.visible=this.k>0}
 reset(){this.k=0}}
// ---------- flames / glow / smoke billboards
export class Bill{constructor(max,fs,blend,order){this.max=max;this.n=0;const g=this.g=new T.InstancedBufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute([-1,-1,0,1,-1,0,1,1,0,-1,1,0],3));g.setIndex([0,1,2,0,2,3]);
 this.a=new T.InstancedBufferAttribute(new Float32Array(max*4),4);this.b=new T.InstancedBufferAttribute(new Float32Array(max*4),4);g.setAttribute('iA',this.a);g.setAttribute('iB',this.b);
 this.m=new T.Mesh(g,mat(`in vec4 iA,iB;out vec2 vU;out vec4 vB;out vec3 vP;void main(){vec4 q=viewMatrix*vec4(iA.xyz,1.);float s=iA.w;vU=position.xy;vB=iB;vec2 o=position.xy*s;
  #ifdef FLAME
  o.x*=.62;o.y+=s*.72;float h=position.y*.5+.5;o.x+=iB.y*s*h*h;o.y-=abs(iB.y)*s*h*.35;
  #endif
  #ifdef MINS
  float px=.0011*-q.z;float k=max(s,px*iB.w);o=position.xy*k;
  #endif
  q.xy+=o;vP=iA.xyz;gl_Position=projectionMatrix*q;}`.replace(/^/,fs.def||''),`in vec2 vU;in vec4 vB;in vec3 vP;`+fs.s,{p:{transparent:true,depthWrite:false,blending:blend}}));this.m.frustumCulled=false;this.m.renderOrder=order;scene.add(this.m);batches.push(this)}
 add(p,s,b){if(this.n>=this.max)return;const i=this.n++*4;this.a.array.set([p[0],p[1],p[2],s],i);this.b.array.set(b,i)}
 flush(){this.g.instanceCount=this.n;for(const a of[this.a,this.b]){a.clearUpdateRanges();a.addUpdateRange(0,this.n*4);a.needsUpdate=this.n>0}this.m.visible=this.n>0}}
const FL={def:'#define FLAME\n',s:`float ns(vec2 p){p=p*256.;vec2 i=floor(p),f=p-i;f=f*f*f*(f*(f*6.-15.)+10.);return texture(uN,(i+f+.5)/256.).r;}
 void main(){float y=vU.y*.5+.5;float sd=vB.x;float T=uT;vec2 q=vec2(vU.x*.035+sd*.37,y*.045-T*.085+sd);
 float n=ns(q),n2=ns(q*2.7+vec2(sd,-T*.11)),n3=ns(q*6.5+vec2(0.,-T*.30)),n4=texture(uN,q*15.-vec2(0.,T*.5)).r;float f=n*.45+n2*.28+n3*.18+n4*.09;
 float x=vU.x+(n-.5)*1.9*y+(n2-.5)*1.1*y;float w=.66*pow(max(0.,1.-y),.8)*smoothstep(-.06,.22,y);float d=w-abs(x)-(f-.38)*1.5*(.25+y);float a=smoothstep(-.02,.20,d);float c=smoothstep(.05,.55,d+.10*(1.-y)+(n3-.5)*.35);
 vec3 col=mix(vec3(.95,.10,.008),vec3(1.9,.52,.05),c);col=mix(col,vec3(2.5,1.35,.34),smoothstep(.55,1.,c)*(1.-y*.8));O=vec4(col*a*vB.z,a*vB.z*.85);}`};
const GL={def:'#define MINS\n',s:`void main(){float r=length(vU);float a=exp(-r*r*18.)*2.2+exp(-r*4.5)*.35*(1.-r);a*=max(0.,1.-r);float f=.75+.25*sin(uT*(9.+vB.x*7.)+vB.x*40.);O=vec4(vec3(1.6,.62,.13)*a*f*vB.z*exp(-length(vP-cameraPosition)*uFogD*.45),0.);}`};
const SM={def:'',s:`void main(){float r=length(vU);vec2 u=vU*.13+vec2(vB.x*.7,vB.x*.31)+vec2(uT*.01,-uT*.006);float n=texture(uN,u).r*.65+texture(uN,u*2.3-uT*.012).r*.35;float a=smoothstep(1.,.15,r)*smoothstep(.3,.72,n)*vB.y;
 vec3 L=uAmbT*1.1+uKeyCol*.18;for(int i=0;i<${NL};i++){vec3 q=uPL[i].xyz-vP;L+=uPC[i]*.16/(1.+dot(q,q)*uPL[i].w);}O=vec4(mix(L*vec3(.55),uFog,.35)*vB.z,a);}`};
const ADD=T.CustomBlending;
// ---------- static coloured mesh (rocks, tents, wood) + terrain
export const staticMat=mat(`in vec3 col;out vec3 vP,vN,vC;void main(){vP=position;vN=normal;vC=col;gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`,`in vec3 vP,vN,vC;void main(){vec3 N=normalize(vN);float n=texture(uN,(vP.xz+vP.yy)*.21).r;vec3 a=vC*(.55+.9*n);O=vec4(fogit(lit(vP,N,a,.25),vP),1.);}`,{p:{side:T.DoubleSide}});
export const brickMat=mat(`in vec3 col;out vec3 vP,vN,vC;void main(){vP=position;vN=normal;vC=col;gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`,`in vec3 vP,vN,vC;float h1(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5);}void main(){vec3 N=normalize(vN);float D=length(vP-cameraPosition);vec3 a=vC;float up=step(.5,abs(N.y));vec2 q=up>.5?vP.xz:vec2(abs(N.x)>abs(N.z)?vP.z:vP.x,vP.y);
 float n=texture(uN,q*.09).r,m=texture(uN,q*.43+.3).r,g=texture(uN,q*1.7).r;float e=.02;if(vC.r<1.&&a.r+a.g>.06){if(up<.5){vec2 b=q/vec2(.95,.44);float r=floor(b.y);b.x+=.5*mod(r,2.)+.13*h1(vec2(r,3.));vec2 i=floor(b),f=fract(b);float ed=min(min(f.x,1.-f.x)*.95,min(f.y,1.-f.y)*.44);float fw=max(.012,D*.0011);float j=smoothstep(.012,.028+fw,ed);float fade=exp(-D*.012);a*=mix(1.,.62+.62*h1(i+7.),fade);a*=mix(1.,.28+.72*j,fade);vec2 s=(f-.5);N=normalize(N+(abs(N.x)>.5?vec3(0.,s.y,s.x):vec3(s.x,s.y,0.))*.22*fade);}
  a*=(.42+.5*n+.35*m+.45*g)*mix(1.,.50,up);a=mix(a,a*vec3(.45,.42,.42),smoothstep(.52,.72,n)*.8);gSpec=up*.30*smoothstep(.40,.62,m);N=normalize(N+vec3(g-.5,0.,m-.5)*.28*exp(-D*.05));}
 O=vec4(fogit(lit(vP,N,a,.12)+(vC.r>=1.?vC*.55:vec3(0.)),vP),1.);}`,{p:{side:T.DoubleSide}});
export const terrMat=mat(`out vec3 vP,vN;void main(){vP=position;vN=normal;gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`,`in vec3 vP,vN;uniform vec3 uG1,uG2;void main(){vec3 N=normalize(vN);vec2 q=vP.xz;float D=length(vP-cameraPosition);
 float a=texture(uN,q*.031).r,b=texture(uN,q*.17+.3).r,c=texture(uN,q*.73).r;float e=.004;vec2 g=vec2(texture(uN,q*.17+.3+vec2(e,0)).r-b,texture(uN,q*.17+.3+vec2(0,e)).r-b)*3.5+vec2(texture(uN,q*.73+vec2(e,0)).r-c,texture(uN,q*.73+vec2(0,e)).r-c)*2.6*exp(-D*.05);
 N=normalize(N-vec3(g.x,0.,g.y)*1.6);float steep=smoothstep(.86,.6,N.y);vec3 al=mix(uG1,uG2,smoothstep(.38,.62,a*.6+b*.4));al*=.6+.8*c;al=mix(al,vec3(.16,.16,.18)*(.5+b),steep*.8);
 float cr=smoothstep(.03,.0,abs(b-.5))*.35;al*=1.-cr;O=vec4(fogit(lit(vP,N,al,.0),vP),1.);}`,{p:{side:T.DoubleSide}});
export const propMat=mat(`in vec3 col;out vec3 vP,vN,vC,vL;void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;vN=mat3(modelMatrix)*normal;vC=col;vL=position;gl_Position=projectionMatrix*viewMatrix*w;}`,`in vec3 vP,vN,vC,vL;void main(){vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;float n=texture(uN,vL.xy*.3+vL.z*.2).r;O=vec4(fogit(lit(vP,N,vC*(.5+1.*n),.3),vP),1.);}`,{p:{side:T.DoubleSide}});
export const propSh=mat(`void main(){gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(position,1.);}`,`void main(){O=vec4(1.);}`,{p:{side:T.DoubleSide}});
export const woodMat=mat(`in vec3 col;in vec3 wuv;out vec3 vP,vN,vC,vW;void main(){vP=position;vN=normal;vC=col;vW=wuv;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,`in vec3 vP,vN,vC,vW;void main(){vec3 N=normalize(vN);float D=length(vP-cameraPosition);
 float g=texture(uN,vec2(vW.x*.045+vW.z,vW.y*.55+vW.z*3.)).r,f=texture(uN,vec2(vW.x*.16+vW.z*2.,vW.y*2.3)).r,m=texture(uN,vP.xz*.09+vP.y*.1).r;float ed=min(vW.y,1.-vW.y);float crk=smoothstep(.40,.36,f)*smoothstep(.45,.62,g);
 vec3 a=vC*(.35+.9*g+.45*f);a*=mix(1.,.35,crk);a*=.55+.45*smoothstep(0.,.10,ed);a=mix(a,vec3(.18,.20,.22)*a*2.2,smoothstep(.5,.75,m));N=normalize(N+vec3((f-.5)*.5,0.,(g-.5)*.35)*exp(-D*.03));gSpec=smoothstep(.42,.66,m)*.34+.05;O=vec4(fogit(lit(vP,N,a,.1),vP),1.);}`,{p:{side:T.DoubleSide}});
export const woodProp=mat(`in vec3 col;in vec3 wuv;out vec3 vP,vN,vC,vW,vL;void main(){vec4 w=modelMatrix*vec4(position,1.);vP=w.xyz;vN=mat3(modelMatrix)*normal;vC=col;vW=wuv;vL=position;gl_Position=projectionMatrix*viewMatrix*w;}`,`in vec3 vP,vN,vC,vW,vL;void main(){vec3 N=normalize(vN);if(!gl_FrontFacing)N=-N;float D=length(vP-cameraPosition);
 float g=texture(uN,vec2(vW.x*.045+vW.z,vW.y*.55+vW.z*3.)).r,f=texture(uN,vec2(vW.x*.16+vW.z*2.,vW.y*2.3)).r;float ed=min(vW.y,1.-vW.y);float crk=smoothstep(.40,.36,f)*smoothstep(.45,.62,g);
 vec3 a=vC*(.35+.9*g+.45*f);a*=mix(1.,.35,crk);a*=.45+.55*smoothstep(0.,.10,ed);gSpec=.10;O=vec4(fogit(lit(vP,N,a,.25),vP),1.);}`,{p:{side:T.DoubleSide}});
export class WB{constructor(){this.p=[];this.c=[];this.w=[];this.n=0}q(a,b,c,d,k,L,s){for(const[v,u]of[[a,[0,0]],[b,[L,0]],[c,[L,1]],[a,[0,0]],[c,[L,1]],[d,[0,1]]]){this.p.push(...v);this.c.push(...k);this.w.push(u[0],u[1],s)}}
 // box from a to b (long axis), half width w (dir W), half thickness h (dir Hh)
 beam(a,b,w,h,k,W){const x=nrm(sub(b,a)),L=len(sub(b,a));let Wd=W||(Math.abs(x[1])<.9?nrm(cross([0,1,0],x)):[0,0,1]);const Hd=cross(x,Wd);const s=hash(this.n++*3.7);k=k.map(c=>c*(.7+.6*hash(this.n*1.9)));const P=(o,i,j)=>add(add(o,Wd,i*w),Hd,j*h);
  this.q(P(a,-1,1),P(b,-1,1),P(b,1,1),P(a,1,1),k,L,s);this.q(P(a,1,-1),P(b,1,-1),P(b,-1,-1),P(a,-1,-1),k,L,s+.3);this.q(P(a,1,1),P(b,1,1),P(b,1,-1),P(a,1,-1),k,L,s+.5);this.q(P(a,-1,-1),P(b,-1,-1),P(b,-1,1),P(a,-1,1),k,L,s+.7);this.q(P(a,-1,-1),P(a,-1,1),P(a,1,1),P(a,1,-1),k,.2,s);this.q(P(b,-1,1),P(b,-1,-1),P(b,1,-1),P(b,1,1),k,.2,s)}
 log(a,b,r,k){const x=nrm(sub(b,a)),L=len(sub(b,a)),u=nrm(cross(Math.abs(x[1])<.9?[0,1,0]:[1,0,0],x)),w=cross(x,u),n=9,s=hash(this.n++*3.7);const P=(o,i)=>add(add(o,u,Math.cos(i/n*6.2832)*r),w,Math.sin(i/n*6.2832)*r);for(let i=0;i<n;i++){this.q(P(a,i),P(b,i),P(b,i+1),P(a,i+1),k,L,s+i*.13);this.q(b,P(b,i),P(b,i+1),b,k.map(c=>c*1.3),.1,s)}}
 mesh(){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(this.p,3));g.setAttribute('col',new T.Float32BufferAttribute(this.c,3));g.setAttribute('wuv',new T.Float32BufferAttribute(this.w,3));g.computeVertexNormals();const m=new T.Mesh(g,woodMat);m.frustumCulled=false;m.userData.sh=staticSh;return m}}
// water with a planar reflection
export const WU={rT:{value:null},rM:{value:new T.Matrix4()},sp:{value:[...Array(8)].map(()=>new T.Vector4(0,0,-1,0))},deep:{value:new T.Vector3(.004,.009,.020)},lvl:{value:-3.1}};
const waterMat=mat(`out vec3 vP;void main(){vP=position;vP.y=-3.1;gl_Position=projectionMatrix*viewMatrix*vec4(vP,1.);}`,`in vec3 vP;uniform sampler2D rT;uniform mat4 rM;uniform vec4 sp[8];uniform vec3 deep;
 float hh(vec2 p){return texture(uN,p*.035+vec2(0.,-uT*.030)).r*1.5+texture(uN,p*.11+vec2(uT*.012,-uT*.075)).r*.6+texture(uN,p*.37+vec2(-uT*.03,-uT*.11)).r*.16;}
 void main(){if(vP.y<uClip-.5)discard;vec2 p=vP.xz;float D=length(vP-cameraPosition);float e=.12;float h=hh(p);vec2 g=vec2(hh(p+vec2(e,0.))-h,hh(p+vec2(0.,e))-h)/e*.30;float fo=0.;
 for(int i=0;i<8;i++){vec2 q=p-sp[i].xy;float a=sp[i].z;if(a>0.&&a<2.6){float r=length(q);float R=a*2.6;float w=exp(-pow((r-R)*2.2,2.))*exp(-a*1.5)*sp[i].w;g+=q/max(r,.1)*w*1.2*sin((r-R)*7.);fo+=w*.8+smoothstep(1.1*sp[i].w,.0,r)*exp(-a*1.3)*sp[i].w*(.5+texture(uN,p*.6).r);}}
 g*=exp(-D*.012);vec3 N=normalize(vec3(-g.x,1.,-g.y));vec3 V=normalize(cameraPosition-vP);vec4 c=rM*vec4(vP,1.);vec2 uv=c.xy/c.w*.5+.5+N.xz*vec2(.10,.16);vec3 rf=texture(rT,clamp(uv,.002,.998)).rgb;float F=.04+.96*pow(1.-max(0.,dot(N,V)),4.);
 vec3 H=normalize(V+uKeyDir);vec3 cl=mix(deep*(1.+h),rf*.95,clamp(F*1.25+.12,0.,1.));cl+=uKeyCol*pow(max(0.,dot(N,H)),220.)*.8;for(int i=0;i<${NL};i++){vec3 q=uPL[i].xyz-vP;float d2=dot(q,q);cl+=uPC[i]/(1.+d2*uPL[i].w)*(pow(max(0.,dot(N,normalize(V+q/sqrt(d2)))),90.)*1.6+.012);}
 float fl=smoothstep(.62,.74,texture(uN,p*vec2(.22,.07)+vec2(0.,-uT*.05)).r)*.25*smoothstep(11.,7.,abs(p.x));cl+=(fo+fl*.35)*(uAmbT*1.4+uKeyCol*.22);O=vec4(fogit(cl,vP),1.);}`,{u:WU});
export function water(){const g=new T.PlaneGeometry(400,400,1,1).rotateX(-Math.PI/2);const m=new T.Mesh(g,waterMat);m.frustumCulled=false;m.userData.water=1;scene.add(m);return m}
export const staticSh=mat(`void main(){gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,`void main(){O=vec4(1.);}`,{p:{side:T.DoubleSide}});
export function terrain(hf,x0,x1,z0,z1,nx,nz,warp){const p=[],ix=[];for(let j=0;j<=nz;j++)for(let i=0;i<=nx;i++){let u=i/nx,w=j/nz;if(warp){const f=s=>{s=s*2-1;return(Math.sign(s)*Math.pow(Math.abs(s),1.8))*.5+.5};u=f(u);w=f(w)}const x=mix(x0,x1,u),z=mix(z0,z1,w);p.push(x,hf(x,z),z)}
 for(let j=0;j<nz;j++)for(let i=0;i<nx;i++){const a=j*(nx+1)+i;ix.push(a,a+nx+1,a+1,a+1,a+nx+1,a+nx+2)}const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(ix);g.computeVertexNormals();const m=new T.Mesh(g,terrMat);m.frustumCulled=false;m.userData.sh=staticSh;return m}
export class SB{constructor(){this.p=[];this.c=[]}tri(a,b,c,k){this.p.push(...a,...b,...c);for(let i=0;i<3;i++)this.c.push(...k)}quad(a,b,c,d,k){this.tri(a,b,c,k);this.tri(a,c,d,k)}
 rock(p,s,seed,k){const g=new T.IcosahedronGeometry(1,1),q=g.attributes.position;const f=i=>{const x=q.getX(i),y=q.getY(i),z=q.getZ(i);const n=.7+.6*hash(Math.round(x*50)*1.3+Math.round(y*50)*2.7+Math.round(z*50)*3.9+seed);return[p[0]+x*n*s*(1+.4*hash(seed)),p[1]+y*n*s*.65,p[2]+z*n*s]};for(let i=0;i<q.count;i+=3)this.tri(f(i),f(i+1),f(i+2),k.map(c=>c*(.8+.4*hash(seed+i))))}
 log(a,b,r,k,pt){const x=nrm(sub(b,a)),u=nrm(cross(Math.abs(x[1])<.9?[0,1,0]:[1,0,0],x)),w=cross(x,u);const n=7;const P=(o,i,rr)=>{const t=i/n*6.2832;return add(add(o,u,Math.cos(t)*rr),w,Math.sin(t)*rr)};for(let i=0;i<n;i++){this.quad(P(a,i,r),P(a,i+1,r),P(b,i+1,r),P(b,i,r),k);this.tri(P(b,i,r),P(b,i+1,r),add(b,x,pt||0),k.map(c=>c*1.4))}}
 blade(p,h,w,lean,yaw,k){const s=[Math.cos(yaw)*w,0,Math.sin(yaw)*w];this.tri(add(p,s),add(p,s,-1),[p[0]+lean[0],p[1]+h,p[2]+lean[1]],k)}
 mesh(){const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(this.p,3));g.setAttribute('col',new T.Float32BufferAttribute(this.c,3));g.computeVertexNormals();const m=new T.Mesh(g,staticMat);m.frustumCulled=false;m.userData.sh=staticSh;return m}}
// ---------- sky
export const K={top:{value:new T.Vector3()},hor:{value:new T.Vector3()},moonD:{value:new T.Vector3(0,.4,1)},moon:{value:1},moonR:{value:.075},star:{value:1},cloud:{value:.5},cCol:{value:new T.Vector3()},fire:{value:new T.Vector3()},fireH:{value:3},sunD:{value:new T.Vector3(0,.05,1)},sun:{value:0},sha:{value:0},shaC:{value:new T.Vector3(0,.4,1)},shaS:{value:.5},shaT:{value:null},iV:{value:new T.Matrix4()},iP:{value:new T.Matrix4()}};
const skyM=mat(`out vec2 vU;void main(){vU=position.xy;gl_Position=vec4(position.xy,.99999,1.);}`,`in vec2 vU;uniform mat4 iV,iP;uniform vec3 top,hor,moonD,cCol,fire,sunD,shaC;uniform float moon,moonR,star,cloud,fireH,sun,sha,shaS;uniform sampler2D shaT;
 float h21(vec2 p){p=fract(p*vec2(123.34,456.21));p+=dot(p,p+45.32);return fract(p.x*p.y);}
 void main(){vec4 e=iP*vec4(vU,1.,1.);vec3 d=normalize((iV*vec4(e.xyz/e.w,0.)).xyz);float el=d.y;vec3 c=mix(hor,top,smoothstep(-.02,.55,el));
 vec2 sp=vec2(atan(d.x,d.z),el)*95.;vec2 ip=floor(sp);float r=h21(ip);vec2 o=vec2(h21(ip+3.1),h21(ip+7.7))*.7+.15;float s=step(.86,r)*smoothstep(.09,.0,length(fract(sp)-o))*(.5+.5*sin(uT*2.+r*90.))*(r-.84)*9.;c+=vec3(.7,.8,1.)*s*star*smoothstep(.02,.25,el);
 vec2 cp=d.xz/(max(el,.0)+.22)*.16;float n=texture(uN,cp+vec2(uT*.0025,0.)).r*.55+texture(uN,cp*2.7+vec2(uT*.005,.2)).r*.3+texture(uN,cp*7.1).r*.15;
 float cd=smoothstep(.40,.68,n)*cloud*smoothstep(-.02,.12,el);
 vec3 m=normalize(moonD);float md=acos(clamp(dot(d,m),-1.,1.));vec3 mx=normalize(cross(vec3(0,1,0),m)),my=cross(m,mx);vec2 mp=vec2(dot(d,mx),dot(d,my))/moonR;
 float disc=smoothstep(1.02,.98,length(mp));float bite=smoothstep(.93,1.0,length(mp-vec2(.42,.2)));float cr=texture(uN,mp*.21+.4).r;vec3 mc=vec3(1.5,1.52,1.6)*(.72+.55*smoothstep(.35,.6,cr));c=mix(c,mc,disc*bite*moon*(1.-cd*.35));c+=moon*vec3(.16,.2,.34)*(exp(-md*6.)*.10+exp(-md*20.)*.45);
 vec3 clc=cCol*(.45+1.1*n)+moon*vec3(.1,.13,.2)*exp(-md*5.)*.25;
 float fg=exp(-max(el,0.)*fireH);float bil=.35+1.6*smoothstep(.3,.7,n);clc+=fire*fg*bil;c+=fire*fg*.35;
 float sd=acos(clamp(dot(d,normalize(sunD)),-1.,1.));c+=sun*(vec3(1.3,.55,.16)*exp(-sd*4.)+vec3(60.,40.,20.)*smoothstep(.040,.034,sd)+vec3(1.2,.7,.3)*exp(-sd*16.));clc+=sun*vec3(.9,.4,.15)*exp(-sd*3.);
 float ra=atan(d.x-sunD.x,d.y-sunD.y);c+=sun*vec3(.5,.28,.1)*pow(.5+.5*sin(ra*14.+uT*.2),3.)*exp(-sd*2.6)*.5;
 c=mix(c,clc,cd);
 if(sha>0.){vec3 q=normalize(shaC);vec3 qx=normalize(cross(vec3(0,1,0),q)),qy=cross(q,qx);vec2 u=vec2(-dot(d,qx),dot(d,qy))/shaS;vec2 wb=vec2(texture(uN,u*.12+uT*.02).r-.5,texture(uN,u*.12+.5-uT*.02).r-.5);u+=wb*.13;u=u*.5+.5;float a=0.;if(dot(d,q)>0.&&all(greaterThan(u,vec2(0.)))&&all(lessThan(u,vec2(1.))))a=texture(shaT,u).r;c=mix(c,c*.03+vec3(.004,.004,.008),a*sha);}
 O=vec4(c,1.);}`,{u:K,p:{depthWrite:false,depthTest:true}});
const fsq=new T.PlaneGeometry(2,2);const sky=new T.Mesh(fsq,skyM);sky.frustumCulled=false;sky.renderOrder=-10;scene.add(sky);
export const SW={amp:{value:1},sh:{value:new T.Vector2(-26,-3)},cen:{value:new T.Vector2()},rog:{value:new T.Vector4(0,-999,0,1)}};
const WAV='uniform float amp;uniform vec2 sh,cen;uniform vec4 rog;float wv(vec2 p,float t){float A=amp*mix(.10,1.,smoothstep(sh.y,sh.x,p.x));float h=1.0*sin(.21*p.x-1.35*t)+.6*sin(.27*p.y+.17*p.x+1.1*t)+.30*sin(.55*p.x-.35*p.y-2.0*t)+.14*sin(1.1*p.y+.6*p.x+2.7*t);h=h*A;float q=(p.y-rog.y-.8*sin(p.x*.18)-1.2*sin(p.x*.07+1.));float w=q>0.?rog.w*.55:rog.w;h+=rog.z*exp(-q*q/(w*w))*(.8+.2*sin(p.x*.31+2.));return h;}';
export const seaH=(x,z,t)=>{const A=SW.amp.value*mix(.10,1,ss(SW.sh.value.y,SW.sh.value.x,x));let h=A*(Math.sin(.21*x-1.35*t)+.6*Math.sin(.27*z+.17*x+1.1*t)+.30*Math.sin(.55*x-.35*z-2*t)+.14*Math.sin(1.1*z+.6*x+2.7*t));const r=SW.rog.value;const q=z-r.y-.8*Math.sin(x*.18)-1.2*Math.sin(x*.07+1),w=q>0?r.w*.55:r.w;return h+r.z*Math.exp(-q*q/(w*w))*(.8+.2*Math.sin(x*.31+2))};
export function sea(){const N=250,p=[],ix=[];const f=s=>{s=s*2-1;return Math.sign(s)*Math.pow(Math.abs(s),2.1)*260};for(let j=0;j<=N;j++)for(let i=0;i<=N;i++)p.push(f(i/N),0,f(j/N));for(let j=0;j<N;j++)for(let i=0;i<N;i++){const a=j*(N+1)+i;ix.push(a,a+N+1,a+1,a+1,a+N+1,a+N+2)}
 const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));g.setIndex(ix);
 const m=new T.Mesh(g,mat('uniform float uT;'+WAV+`out vec3 vP,vN;out float vH;void main(){vec3 P=position;P.xz+=cen;float t=uT;float h=wv(P.xz,t);float e=.35;vN=normalize(vec3(-(wv(P.xz+vec2(e,0.),t)-h)/e,1.,-(wv(P.xz+vec2(0.,e),t)-h)/e));float fk=exp(-max(0.,length(P.xz-cameraPosition.xz)-14.)*.045);vN=normalize(mix(vec3(0.,1.,0.),vN,fk));h*=fk;P.y=-3.1+h;vP=P;vH=h;gl_Position=projectionMatrix*viewMatrix*vec4(P,1.);}`,
 `in vec3 vP,vN;in float vH;uniform vec4 sp[8],rog;uniform vec2 sh;uniform vec3 hor,top,moonD,fire;uniform float moon,amp;
 float hh(vec2 p){return texture(uN,p*.05+vec2(uT*.03,0.)).r*1.2+texture(uN,p*.16+vec2(uT*.055,-uT*.03)).r*.55+texture(uN,p*.47+vec2(-uT*.03,-uT*.08)).r*.20;}
 void main(){vec2 p=vP.xz;float D=length(vP-cameraPosition);float e=.10;float h=hh(p);vec2 g=vec2(hh(p+vec2(e,0.))-h,hh(p+vec2(0.,e))-h)/e*.30;float fo=0.;
 for(int i=0;i<8;i++){vec2 q=p-sp[i].xy;float a=sp[i].z;if(a>0.&&a<2.6){float r=length(q);float R=a*2.6;float w=exp(-pow((r-R)*2.2,2.))*exp(-a*1.5)*sp[i].w;g+=q/max(r,.1)*w*1.2*sin((r-R)*7.);fo+=w*.8+smoothstep(1.4*sp[i].w,.0,r)*exp(-a*1.0)*sp[i].w*(.5+texture(uN,p*.6).r);}}
 g*=exp(-D*.05);{float e2=.9;vec2 pr=mat2(.8,-.6,.6,.8)*p*.0061;float h0=texture(uN,pr+vec2(uT*.004,0.)).r;g+=vec2(texture(uN,pr+vec2(.004,0.)).r-h0,texture(uN,pr+vec2(0.,.004)).r-h0)*1.1*exp(-D*.006);}vec3 N=normalize(mix(vec3(0.,1.,0.),normalize(vN),exp(-D*.022))-vec3(g.x,0.,g.y));vec3 V=normalize(cameraPosition-vP);if(dot(N,V)<0.)N=normalize(N+V*(-dot(N,V)+.02));float F=.03+.97*pow(1.-max(0.,dot(N,V)),4.);vec3 R=reflect(-V,N);R.y=abs(R.y);
 vec3 sky=mix(hor*1.5+fire*exp(-R.y*4.)*.55,top*1.6,smoothstep(0.,.5,R.y))+moon*vec3(.16,.2,.34)*(exp(-acos(clamp(dot(R,normalize(moonD)),-1.,1.))*5.)*.55);
 float sl=length(vN.xz);vec3 deep=vec3(.0045,.012,.026)*(1.+.8*h)+uKeyCol*vec3(.010,.022,.030)*smoothstep(-.5,3.5,vH);vec3 cl=mix(deep,sky,clamp(F*1.2+.04,0.,1.));vec3 H=normalize(V+normalize(moonD));cl+=moon*vec3(.9,1.,1.25)*pow(max(0.,dot(N,H)),190.)*1.6;
 for(int i=0;i<${NL};i++){vec3 q=uPL[i].xyz-vP;float d2=dot(q,q);cl+=uPC[i]/(1.+d2*uPL[i].w)*(pow(max(0.,dot(N,normalize(V+q/sqrt(d2)))),70.)*1.5+.014);}
 float n1=texture(uN,p*vec2(.21,.09)+vec2(-uT*.03,0.)).r,n2=texture(uN,p*.7).r;float cr=smoothstep(.55,1.75,vH/max(.35,amp)*.75+(n1-.5)*2.2)*smoothstep(.35,.62,n2*.5+n1*.5);
 float rq=(vP.z-rog.y);float rr=rog.z>.3?smoothstep(.62,1.,exp(-rq*rq/(rog.w*rog.w))*(vH/max(rog.z,.1))+.25*(n2-.4))*(.45+n2):0.;
 float so=smoothstep(sh.y-3.,sh.y+2.5,p.x+2.2*sin(uT*.9+p.y*.16))*smoothstep(.40,.60,texture(uN,p*vec2(.24,.13)+vec2(-uT*.05,0.)).r);fo+=cr*.40*exp(-D*.03)+rr*1.2+so*.55*step(-9000.,sh.y);
 vec3 fc=uAmbT*2.2+uKeyCol*.34*(.3+.7*max(0.,N.y));for(int i=0;i<${NL};i++){vec3 q=uPL[i].xyz-vP;float d2=dot(q,q);fc+=uPC[i]*.35/(1.+d2*uPL[i].w);}cl=mix(cl,fc*(.6+.6*n2),clamp(fo,0.,1.)*.85);O=vec4(fogit(cl,vP),1.);}`,{u:{...WU,...SW,hor:K.hor,top:K.top,moonD:K.moonD,moon:K.moon,fire:K.fire},p:{side:T.DoubleSide}}));m.frustumCulled=false;scene.add(m);return m}
// ---------- post
let rt,acc,rfl,vol,shRT,shCam=new T.OrthographicCamera(-1,1,1,-1,1,200),bl=[],bl2=[];const pc=new T.OrthographicCamera(-1,1,1,-1,0,1),ps=new T.Scene(),pm=new T.Mesh(fsq,null);pm.frustumCulled=false;ps.add(pm);
const PV=`out vec2 u;void main(){u=position.xy*.5+.5;gl_Position=vec4(position.xy,0.,1.);}`;const pmat=(fs,un,p={})=>new T.ShaderMaterial({glslVersion:T.GLSL3,uniforms:un,vertexShader:PV,fragmentShader:'precision highp float;layout(location=0) out vec4 O;in vec2 u;'+fs,depthTest:false,depthWrite:false,...p});
const rcam=new T.PerspectiveCamera();
export const VU={dT:{value:null},iVP:{value:new T.Matrix4()},cP:{value:new T.Vector3()},dens:{value:.012},vCol:{value:new T.Vector3(.5,.65,1)},hF:{value:.16},steps:{value:20},vfl:{value:0}};
const D={t:{value:null},px:{value:new T.Vector2()},th:{value:0},w:{value:1}};
const down=pmat(`uniform sampler2D t;uniform vec2 px;uniform float th;void main(){vec3 c=vec3(0.);for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){c+=min(texture(t,u+vec2(i,j)*px*1.2).rgb,vec3(8.));}c/=9.;float l=max(c.r,max(c.g,c.b));O=vec4(c*(th>0.?smoothstep(th*.6,th*1.6,l):1.),1.);}`,D);
const up=pmat(`uniform sampler2D t;uniform vec2 px;uniform float w;void main(){vec3 c=vec3(0.);for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++){float k=(i==0?2.:1.)*(j==0?2.:1.);c+=texture(t,u+vec2(i,j)*px).rgb*k;}O=vec4(c/16.*w,1.);}`,D,{blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,blendEquation:T.AddEquation});
const copy=pmat(`uniform sampler2D t;uniform float w;void main(){O=vec4(texture(t,u).rgb*w,1.);}`,D,{blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,blendEquation:T.AddEquation});
const volM=new T.ShaderMaterial({glslVersion:T.GLSL3,uniforms:Object.assign({},U,VU),vertexShader:PV,depthTest:false,depthWrite:false,fragmentShader:`precision highp float;layout(location=0) out vec4 O;in vec2 u;uniform highp sampler2D dT;uniform highp sampler2DShadow uSh;uniform sampler2D uN;uniform mat4 iVP,uShM;uniform vec3 cP,vCol,uKeyDir;uniform float dens,hF,uT;
 void main(){float z=texture(dT,u).r;vec4 q=iVP*vec4(u*2.-1.,z*2.-1.,1.);vec3 P=q.xyz/q.w,d=P-cP;float L=min(length(d),38.);d=normalize(d);float j=fract(sin(dot(gl_FragCoord.xy,vec2(12.98,78.2)))*43758.5);float a=0.;float st=L/20.;
 for(int i=0;i<20;i++){vec3 p=cP+d*st*(float(i)+j);vec4 s=uShM*vec4(p,1.);float sh=1.;if(all(greaterThan(s.xyz,vec3(0.)))&&all(lessThan(s.xyz,vec3(1.))))sh=texture(uSh,vec3(s.xy,s.z-.001));float n=texture(uN,p.xz*.03+p.y*.05+uT*.01).r;a+=sh*exp(-max(0.,p.y+3.)*hF)*(.3+1.4*n)*st;}
 float c=dot(d,uKeyDir);float ph=.35+1.8*pow(max(0.,c*.5+.5),6.);O=vec4(vCol*a*dens*ph,1.);}`});
const volUp=pmat(`uniform sampler2D t;uniform vec2 px;uniform float w;void main(){vec3 c=vec3(0.);for(int i=-1;i<=1;i++)for(int j=-1;j<=1;j++)c+=texture(t,u+vec2(i,j)*px*1.5).rgb;O=vec4(c/9.*w,1.);}`,D,{blending:T.CustomBlending,blendSrc:T.OneFactor,blendDst:T.OneFactor,blendEquation:T.AddEquation});
export const G={t:{value:null},b:{value:null},cap:{value:null},capA:{value:0},exp:{value:1},fade:{value:1},time:{value:0},vig:{value:.55},sat:{value:1.05},tint:{value:new T.Vector3(1,1,1)},wipe:{value:0},wCol:{value:new T.Vector3(.1,.12,.2)},uN:{value:null},ca:{value:0},capS:{value:1},blast:{value:0}};
const grade=pmat(`uniform sampler2D t,b,cap,uN;uniform float capA,exp_,fade,time,vig,sat,wipe,ca,capS,blast;uniform vec3 tint,wCol;
 vec3 aces(vec3 x){return clamp((x*(2.51*x+.03))/(x*(2.43*x+.59)+.14),0.,1.);}
 void main(){vec2 q=u-.5;vec3 c;c.r=texture(t,.5+q*(1.+ca)).r;c.g=texture(t,u).g;c.b=texture(t,.5+q*(1.-ca)).b;c+=texture(b,u).rgb*.075;c*=exp_*tint;
 if(wipe>0.){float n=texture(uN,u*vec2(.22,.36)+time*.05).r*.7+texture(uN,u*vec2(.6,.9)-time*.09).r*.3;float a=smoothstep(1.-wipe*1.25,1.35-wipe*1.25,n+.25*wipe);c=mix(c,wCol*(.5+n),a);}
 c*=1.-vig*pow(length(q*vec2(.9,1.05))*1.25,2.4);c*=1.+blast*vec3(1.6,1.0,.55);float l=dot(c,vec3(.2126,.7152,.0722));c=max(mix(vec3(l),c,sat),0.);c=aces(c*1.05);c=pow(c,vec3(1./2.2));
 float g=fract(sin(dot(gl_FragCoord.xy+time*61.,vec2(12.9898,78.233)))*43758.5453);c+=(g-.5)*.022;vec4 k=texture(cap,(u-vec2(.5,.87))/capS+vec2(.5,.87));c=mix(c,k.rgb/max(k.a,.001),k.a*capA);O=vec4(c*fade,1.);}`.replace(/exp_/g,'expo').replace('','' ),Object.assign(G,{expo:G.exp}));
export let drums,discs,caps,capsL,boxes,cloth,flames,glows,smoke;
export function init(canvas,capCanvas,shaCanvas){R=new T.WebGLRenderer({canvas,antialias:false,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(canvas.width,canvas.height,false);R.autoClear=false;R.outputColorSpace=T.LinearSRGBColorSpace;R.toneMapping=T.NoToneMapping;
 const N=256,da=new Uint8Array(N*N*4);const g=(s,p)=>{const a=[];for(let i=0;i<p*p;i++)a.push(hash(i*1.31+s));return(x,y)=>{x=x/N*p;y=y/N*p;let i=Math.floor(x),j=Math.floor(y),f=x-i,h=y-j;f=f*f*f*(f*(f*6-15)+10);h=h*h*h*(h*(h*6-15)+10);const q=(a_,b_)=>a[((b_%p)+p)%p*p+((a_%p)+p)%p];return mix(mix(q(i,j),q(i+1,j),f),mix(q(i,j+1),q(i+1,j+1),f),h)}};
 const oc=[4,8,16,32,64].map((p,i)=>g(i*17+3,p));for(let y=0;y<N;y++)for(let x=0;x<N;x++){let s=0,a=.5,t=0;for(const o of oc){s+=a*o(x,y);t+=a;a*=.55}const k=cl(((s/t)-.5)*1.5+.5)*255;da.set([k,k,k,255],(y*N+x)*4)}
 noiseTex=new T.DataTexture(da,N,N);noiseTex.wrapS=noiseTex.wrapT=T.RepeatWrapping;noiseTex.minFilter=T.LinearMipmapLinearFilter;noiseTex.magFilter=T.LinearFilter;noiseTex.generateMipmaps=true;noiseTex.needsUpdate=true;U.uN.value=G.uN.value=noiseTex;
 const w=canvas.width,h=canvas.height;rt=new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,samples:4});rt.depthTexture=new T.DepthTexture(w,h,T.UnsignedIntType);rfl=new T.WebGLRenderTarget(w>>1,h>>1,{type:T.HalfFloatType});WU.rT.value=rfl.texture;vol=new T.WebGLRenderTarget(w>>1,h>>1,{type:T.HalfFloatType,depthBuffer:false});VU.dT.value=rt.depthTexture;acc=new T.WebGLRenderTarget(w,h,{type:T.HalfFloatType,depthBuffer:false});
 shRT=new T.WebGLRenderTarget(4096,4096);shRT.depthTexture=new T.DepthTexture(4096,4096,T.UnsignedIntType);shRT.depthTexture.compareFunction=T.LessEqualCompare;shRT.depthTexture.magFilter=shRT.depthTexture.minFilter=T.LinearFilter;U.uSh.value=shRT.depthTexture;
 for(let i=1;i<=6;i++)bl.push(new T.WebGLRenderTarget(w>>i,h>>i,{type:T.HalfFloatType,depthBuffer:false}));
 G.cap.value=new T.CanvasTexture(capCanvas);G.cap.value.premultiplyAlpha=true;K.shaT.value=new T.CanvasTexture(shaCanvas);
 caps=new Caps(60000,26,9);capsL=new Caps(140000,6,2);boxes=new Boxes(6000);discs=new Boxes(6000,true);drums=new Boxes(200,false,true);cloth=new Cloth(90000);
 const am=[T.CustomBlending];smoke=new Bill(1600,SM,T.NormalBlending,5);flames=new Bill(3000,FL,T.CustomBlending,6);glows=new Bill(40000,GL,T.CustomBlending,7);for(const b of[flames,glows]){b.m.material.blendSrc=T.OneFactor;b.m.material.blendDst=T.OneFactor;b.m.material.blendEquation=T.AddEquation}flames.m.material.blendDst=T.OneMinusSrcAlphaFactor;}
let li=0;export const light=(p,c,k=.15)=>{if(li>=NL)return;U.uPL.value[li].set(...p,k);U.uPC.value[li].set(...c);li++};
export const shadow={c:[0,0,0],r:12};
export function begin(t){for(const b of batches){b.n=0;b.reset&&b.reset()}li=0;for(let i=0;i<NL;i++)U.uPC.value[i].set(0,0,0);U.uT.value=t}
function pass(m){pm.material=m;R.render(ps,pc)}
function geo(){for(const b of batches)b.flush();const kd=U.uKeyDir.value,c=new T.Vector3(...shadow.c),r=shadow.r;Object.assign(shCam,{left:-r,right:r,top:r,bottom:-r,near:1,far:r*6+20});shCam.position.copy(c).addScaledVector(kd,r*3+5);shCam.lookAt(c);shCam.updateProjectionMatrix();shCam.updateMatrixWorld();
 U.uShM.value.set(.5,0,0,.5,0,.5,0,.5,0,0,.5,.5,0,0,0,1).multiply(shCam.projectionMatrix).multiply(shCam.matrixWorldInverse);
 const sw=[];scene.traverse(m=>{if(m.isMesh&&m.visible){sw.push([m,m.material,true]);if(m.userData.noSh)m.visible=false;else if(m.userData.sh)m.material=m.userData.sh;else m.visible=false}});const sh=U.uSh.value;U.uSh.value=null;R.setRenderTarget(shRT);R.clear();R.render(scene,shCam);U.uSh.value=sh;for(const[m,a]of sw){m.material=a;m.visible=true}
 cam.updateMatrixWorld();K.iV.value.copy(cam.matrixWorld);K.iP.value.copy(cam.projectionMatrixInverse);
 let wm=null;scene.traverse(m=>{if(m.userData.water&&m.visible)wm=m});if(wm){const l=-3.1;rcam.projectionMatrix.copy(cam.projectionMatrix);const e=cam.matrixWorld.elements;const f=[-e[8],-e[9],-e[10]],up=[e[4],e[5],e[6]];rcam.position.set(cam.position.x,2*l-cam.position.y,cam.position.z);
  rcam.up.set(-up[0],up[1],-up[2]).multiplyScalar(1);rcam.up.set(up[0],-up[1],up[2]).negate();rcam.lookAt(rcam.position.x+f[0],rcam.position.y-f[1],rcam.position.z+f[2]);rcam.projectionMatrixInverse.copy(cam.projectionMatrixInverse);rcam.updateMatrixWorld();WU.rM.value.multiplyMatrices(rcam.projectionMatrix,rcam.matrixWorldInverse);
  if(cam.position.y>l){wm.visible=false;K.iV.value.copy(rcam.matrixWorld);U.uClip.value=l;R.setRenderTarget(rfl);R.clear();WU.rT.value=null;R.render(scene,rcam);WU.rT.value=rfl.texture;U.uClip.value=-99;K.iV.value.copy(cam.matrixWorld);wm.visible=true}}
 R.setRenderTarget(rt);R.clear();R.render(scene,cam)}
export function frame(draw,times){R.setRenderTarget(acc);R.setClearColor(0,0);R.clear();for(const t of times){begin(t);draw(t);geo();R.setRenderTarget(acc);D.t.value=rt.texture;D.w.value=1/times.length;pass(copy)}
 VU.iVP.value.multiplyMatrices(cam.matrixWorld,cam.projectionMatrixInverse);VU.cP.value.copy(cam.position);if(VU.dens.value>0){R.setRenderTarget(vol);pass(volM);D.t.value=vol.texture;D.px.value.set(1/vol.width,1/vol.height);D.w.value=1;R.setRenderTarget(acc);pass(volUp)}
 let src=acc;for(let i=0;i<bl.length;i++){D.t.value=src.texture;D.px.value.set(1/src.width,1/src.height);D.th.value=i?0:.9;R.setRenderTarget(bl[i]);pass(down);src=bl[i]}
 for(let i=bl.length-1;i>0;i--){D.t.value=bl[i].texture;D.px.value.set(1/bl[i].width,1/bl[i].height);D.w.value=1.05;R.setRenderTarget(bl[i-1]);pass(up)}
 G.t.value=acc.texture;G.b.value=bl[0].texture;R.setRenderTarget(null);pass(grade)}
