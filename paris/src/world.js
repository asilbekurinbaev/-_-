let WM='B',tG=0;const SHH=[];const vis=k=>{for(const q in sets)sets[q].visible=k.includes(q);ISL=k.includes('I')?1:0;for(const s of ships){s.m.visible=s.sail.visible=false}E.SW.rog.value.set(0,-999,0,1);E.SW.amp.value=.34;E.SW.sh.value.set(38,47);E.SW.cen.value.set(-20,0)};
// ================= world : the river Seine along x, two banks, the island city of Paris at x>WX
const WT=9,TW=1.6,WX=60,GH=6.2,PH=0,PR=5.2,DPT=8;const seaH=E.seaH;let ISL=0;const FRK=[.030,.050,.125];
const hR=(x,z)=>{const n=fbm(x*.09+3,z*.09+7,3)-.45,az=Math.abs(z);const hw=24+34*ss(5,60,x);let y=mix(-8,.2,ss(hw-10,hw+6,az+3*n))+n*1.2*ss(hw,hw+14,az);
 const is=mix(-8,0,ss(37,54,x))*1;const e=ss(47,37,az+1.5*n);y=Math.max(y,mix(-8,is,e));if(ISL){const r=Math.hypot(x+90,z*1.25);y=Math.max(y,mix(-8,.4+n*.6,ss(20,7,r+2*n)))}
 y+=ss(85,170,az)*(12+30*fbm(x*.02,z*.02+4,3));return y};
const hT=(x,z)=>hR(x,z);
const ships=[],PM=E.propMat;let trail;const WIN=[];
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
function build(){for(let i=0;i<6;i++)mkShip(1);for(let i=0;i<54;i++)mkShip(0);
 const g=new T3.Group();g.add(E.terrain(hR,-230,170,-200,200,320,320,0));ISL=1;const gi=E.terrain(hR,-118,-62,-26,26,60,60,0);scene.add(gi);sets.I=gi;ISL=0;const WX0=WX;
 const st=(k,q)=>k.map(c=>c*q);const A=[.150,.142,.135],D=[.062,.060,.064],Eg=[.17,.16,.155];
 const mk=()=>{const cb=new SB();
  // block face : axis 'z' wall plane at x (n=-1 faces -x, +1 faces +x) ; axis 'x' plane at z
  const face=(ax,c,u0,u1,y0,y1,n)=>{const rh=.75;let r=0;for(let y=y0;y<y1-.05;y+=rh,r++){const yt=Math.min(y+rh,y1),w=r%6==5?2.3:1.55;for(let u=u0-(r%2)*w/2;u<u1;u+=w){const a=Math.max(u,u0)+.025,b=Math.min(u+w,u1)-.025;if(b-a<.08)continue;const q=.62+.65*hash(r*17+u*3.1+c),X=c+n*.07*hash(r*5+u);const P=(v,h)=>ax=='z'?[X,h,v]:[v,h,X];const k=r%6==5?[.15*q,.085*q,.065*q]:st(A,q);const flip=(ax=='z')==(n<0);if(flip)cb.quad(P(b,y+.025),P(a,y+.025),P(a,yt-.025),P(b,yt-.025),k);else cb.quad(P(a,y+.025),P(b,y+.025),P(b,yt-.025),P(a,yt-.025),k)}}
   const P=(v,h)=>ax=='z'?[c-n*.02,h,v]:[v,h,c-n*.02];cb.quad(P(u0,y0),P(u1,y0),P(u1,y1),P(u0,y1),[.018,.018,.022])};
  const box=(x0,x1,y0,y1,z0,z1,k)=>{const P=(i,j,l)=>[i?x1:x0,j?y1:y0,l?z1:z0];cb.quad(P(0,0,0),P(0,0,1),P(0,1,1),P(0,1,0),k);cb.quad(P(0,0,0),P(0,1,0),P(1,1,0),P(1,0,0),k);cb.quad(P(0,0,1),P(1,0,1),P(1,1,1),P(0,1,1),k);cb.quad(P(0,1,0),P(0,1,1),P(1,1,1),P(1,1,0),k);cb.quad(P(1,0,0),P(1,1,0),P(1,1,1),P(1,0,1),k)};return{cb,face,box}};
 const {cb,face,box}=mk();const seg=(z0,z1,y0)=>{face('z',-TW,z0,z1,y0,WT,-1);face('z',TW,z0,z1,y0,WT,1);for(let z=z0;z<z1;z+=1.2)for(let i=0;i<3;i++){const q=.7+.5*hash(z*3+i);box(-TW+i*1.067+.02,-TW+(i+1)*1.067-.02,WT-.3,WT,z+.02,Math.min(z1,z+1.2)-.02,st(Eg,q))}for(let z=z0+.3;z<z1-1;z+=2.0){if(z>14&&z<31)continue;box(-TW-.05,-TW+.5,WT,WT+1.05,z,z+1.15,st(Eg,.75+.4*hash(z)));}box(-TW-.05,-TW+.45,WT,WT+.42,z0,z1,st(Eg,.8))};

 const WG=new T3.Group();
 // everything of the wall is built around x=0 and the group is moved to WX
 seg(-38,-3,-2);seg(3,38,-2);seg(-3,3,GH);face('x',-3,-TW,TW,-1,GH,1);face('x',3,-TW,TW,-1,GH,-1);box(-TW,TW,GH-.1,GH,-3,3,D);
 for(const z of[-38,-6.2,6.2,38]){const r=2.9,H=z*z<50?15:13;face('z',-r-1,z-r,z+r,-2,H,-1);face('z',r,z-r,z+r,-1,H,1);face('x',z-r,-r-1,r,-2,H,-1);face('x',z+r,-r-1,r,-2,H,1);box(-r-1.2,r+.2,H-.25,H,z-r-.2,z+r+.2,st(Eg,.9));for(let i=0;i<4;i++)for(const s of[-1,1]){box(-r-1.2+i*1.95,-r-1.2+i*1.95+1.1,H,H+1.0,z+s*r-.25,z+s*r+.25,Eg);box(s<0?-r-1.2:r-.3,s<0?-r-.7:r+.2,H,H+1.0,z-r+i*1.7,z-r+i*1.7+1.0,Eg)}}
 // side walls going back along the island
 for(const s of[-1,1])face('x',s*39,0,90,-3,WT,s);
 // the great church : two towers, a nave with a steep roof
 {const cx=46;for(const z of[-7,7]){face('z',cx-4,z-4,z+4,-1,34,-1);face('x',z-4,cx-4,cx+4,-1,34,-1);face('x',z+4,cx-4,cx+4,-1,34,1);box(cx-4.4,cx+4.4,33.8,34.6,z-4.4,z+4.4,Eg);const R=[[cx-4.2,34.6,z-4.2],[cx-4.2,34.6,z+4.2],[cx+4.2,34.6,z+4.2],[cx+4.2,34.6,z-4.2]];for(let i=0;i<4;i++)cb.tri(R[i],R[(i+1)%4],[cx,45,z],[.055,.060,.075]);for(const y of[24,28.5])for(const q of[-1.5,1.5]){box(cx-4.16,cx-4.04,y,y+3,z+q-.55,z+q+.55,[.02,.02,.02]);WIN.push([cx-4.3+WX0,y+1.4,z+q])}}
  face('z',cx-3.5,-3.4,3.4,-1,22,-1);for(let i=0;i<14;i++){const a=i/14*PI2,b=(i+1)/14*PI2;cb.tri([cx-3.62,16,0],[cx-3.62,16+S(a)*2.3,C(a)*2.3],[cx-3.62,16+S(b)*2.3,C(b)*2.3],i%2?[.5,.26,.06]:[.30,.07,.04])}WIN.push([cx-3.9+WX0,16,0]);
  for(const s of[-1,1]){face('x',s*8,cx,cx+38,-1,17,s);cb.quad([cx,17,s*8.6],[cx+38,17,s*8.6],[cx+38,29,0],[cx,29,0],[.060,.062,.075]);cb.quad([cx,17,s*8.6],[cx,29,0],[cx+38,29,0],[cx+38,17,s*8.6],[.060,.062,.075])}}
 const house=(cb,x,y,z,w,d,h,rot,W)=>{const q=.75+.5*hash(x+z*3),c=C(rot),s=S(rot),P=(a,b,e)=>[x+a*c-e*s,y+b,z+a*s+e*c];const wl=[.12*q,.085*q,.055*q],rf=[.095*q,.075*q,.045*q];const Q=(a,b,e,f,k)=>cb.quad(P(...a),P(...b),P(...e),P(...f),k);
  Q([-w,-.4,-d],[-w,-.4,d],[-w,h,d],[-w,h,-d],wl);Q([w,-.4,-d],[w,-.4,d],[w,h,d],[w,h,-d],wl);for(const e of[-d,d]){Q([-w,-.4,e],[w,-.4,e],[w,h,e],[-w,h,e],wl);cb.tri(P(-w,h,e),P(w,h,e),P(0,h+w*1.15,e),wl)}for(const a of[-1,1])Q([a*(w+.5),h-.45,-d-.4],[a*(w+.5),h-.45,d+.4],[0,h+w*1.2,d+.4],[0,h+w*1.2,-d-.4],rf);cb.log(P(0,h+w*1.2,-d-.7),P(0,h+w*1.2,d+.7),.16,[.12,.08,.05],.1);W.push(...[P(-w-.1,h*.5,-d*.4),P(-w-.1,h*.5,d*.4),P(0,h*.55,-d-.1),P(0,h*.55,d+.1)].map(p=>[p[0]+WX0,p[1],p[2]]))};

 for(let i=0;i<64;i++){const x=9+hash(i)*62,z=(hash(i*2.3)-.5)*66;if(Math.abs(z)<6.5&&x<42)continue;if(x>36&&Math.abs(z)<15)continue;house(cb,x,0,z,2.3+hash(i+2),3.4+2*hash(i+5),3.6+3.4*hash(i+7),Math.round(hash(i*7)*2)*PI/2,WIN)}
 for(let i=0;i<26;i++)for(let j=0;j<14;j++){const x=2+i*.88,z=-6+j*.88+(i%2)*.44;const q=.6+.6*hash(i*3+j*11),y=.02+.02*hash(i+j*5);cb.quad([x,y,z],[x,y,z+.82],[x+.82,y,z+.82],[x+.82,y,z],[.105*q,.100*q,.105*q])}
 {const m=cb.mesh();m.geometry.translate(WX,0,0);WG.add(m)}g.add(WG);
 const sb=new SB();
 for(let i=0;i<15000;i++){const x=-170+hash(i*1.3)*220,s=i%2?1:-1,hw=24+34*ss(5,60,x),z=s*(hw+2+hash(i*2.7)*46);if(vn(x*.35,z*.35)<.36)continue;const reed=Math.abs(z)<hw+4;sb.blade([x,hR(x,z)-.03,z],(reed?.6:.14)+(reed?1.1:.3)*hash(i*5.1),reed?.03:.02,[(hash(x)-.4)*.28,(hash(z)-.5)*.2],hash(x*z)*3,mix3([.05,.070,.075],[.13,.125,.085],hash(i*1.9)))}
 for(let i=0;i<420;i++){const x=-170+hash(i+9)*215,s=i%2?1:-1,hw=24+34*ss(5,60,x),z=s*(hw-3+hash(i+3)*50);sb.rock([x,hR(x,z)-.05,z],.12+.7*hash(i+6)**3,i,[.105,.11,.125])}
 for(let i=0;i<60;i++){const x=44+hash(i)*12,z=(hash(i*3)-.5)*60;if(Math.abs(z)<4)continue;sb.rock([x,hR(x,z)-.05,z],.2+.6*hash(i+6)**2,i,[.11,.11,.12])}
 // bare trees on the banks
 const br=(a,d,L,r,n)=>{const b=add(a,d,L);sb.log(a,b,r,[.060,.048,.042]);if(n==0)return;for(let i=0;i<3;i++){const an=i*2.1+hash(L*7+n+i+a[0])*1.2;br(b,nrm(add(d,[C(an)*.7,.25,S(an)*.7])),L*.72,r*.62,n-1)}};
 for(let i=0;i<34;i++){const x=-165+i*6.1+3*hash(i),s=i%2?1:-1,hw=24+34*ss(5,60,x),z=s*(hw+34+hash(i*3)*34);if(s<0||x<-100||x>-22)br([x,hR(x,z)-.2,z],[.08*(hash(i)-.5),1,.1],2.2+1.6*hash(i+3),.34,3)}
 g.add(sb.mesh());scene.add(g);sets.W=g;
 // the armies' tents
 {const q=new SB();for(let i=0;i<60;i++){const s=i%2?1:-1,x=-120+(i>>1)*4.6+2*hash(i),z=s*(40+18*hash(i*3)),y=hR(x,z)-.1,w=1.7+.6*hash(i),h=2.6+.8*hash(i+5),k=[[.16,.15,.14],[.10,.12,.20],[.20,.17,.12]][i%3];const P=(a,b)=>[x+a,y,z+b],T=[x,y+h,z];const n=8;for(let j=0;j<n;j++){const a=j/n*PI2,b=(j+1)/n*PI2;q.tri(P(C(a)*w,S(a)*w),T,P(C(b)*w,S(b)*w),k.map(c=>c*(j%2?1:.72)));q.tri(P(C(a)*w,S(a)*w),P(C(b)*w,S(b)*w),T,k.map(c=>c*(j%2?1:.72)))}q.log(add(T,[0,-.2,0]),add(T,[0,.8,0]),.03,[.2,.12,.06])}const m=q.mesh();scene.add(m);sets.T=m}
 {const w=new WB();for(let i=0;i<8;i++)w.beam([WX-.55,-.1,-3+.375+i*.75],[WX-.55,GH-.05,-3+.375+i*.75],.36,.13,[.18,.105,.06],[0,0,1]);for(const y of[1.1,3.1,5.1])w.beam([WX-.80,y,-2.95],[WX-.80,y,2.95],.17,.10,[.10,.085,.08],[0,1,0]);const m=w.mesh();scene.add(m);sets.gate=m}
 sets.sea=E.sea();
 trail=new E.Cloth(6000);trail.m.material=new T3.ShaderMaterial({glslVersion:T3.GLSL3,transparent:true,depthWrite:false,side:T3.DoubleSide,blending:T3.AdditiveBlending,vertexShader:`in vec4 col;out vec4 c;void main(){c=col;gl_Position=projectionMatrix*viewMatrix*vec4(position,1.);}`,fragmentShader:`precision highp float;layout(location=0) out vec4 O;in vec4 c;void main(){O=vec4(c.rgb*c.a,1.);}`});trail.m.userData.noSh=1;trail.m.renderOrder=8}
