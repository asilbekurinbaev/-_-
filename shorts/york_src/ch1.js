// ================= 0-16 : carried through an army, thrown over the shield wall
const HITS0=1;
const P1=b=>[-86+2.5*b,hT(-86+2.5*b,0),.5*S(b*.5)];
const H1=[...Array(15)].map((_,i)=>[i-6,i%2?1:-1,3]);
Hh(...[0,1,2,3,4,5,6,7].map(q=>[q,q==0?3.4:2.2]),[9,2.6],[12,4.4],[13,2.8],[14,2.8],[15,3]);
const sea1=(t,b,o={})=>mass('E',t,o.n||300,i=>{const r=i/17|0,c=i%17-8;const x=-90+r*2.1+.7*hash(i*3),z=c*1.55+.6*(hash(i)-.5);const p=P1(b);if(Math.abs(z)<2.3&&x<-66)return null;if(x<p[0]-14)return null;if(o.skip&&o.skip(x,z))return null;const dx=p[0]-x,dz=-z;return[x,z,Math.atan2(dx,dz),null,{up:.5+.5*S(t*6+i*2.1),run:Math.abs(dz)<4&&Math.abs(dx)<9?0:0}]},{tk:6});
const back1=(t,b)=>{const p=P1(b);mass('V',t,46,i=>{const r=i/7|0,c=i%7-3;const x=p[0]-3.2-r*1.5-.5*hash(i),z=c*1.0+.4*(hash(i*3)-.5);return[x,z,PX,null,{run:1,up:.6+.4*S(t*7+i)}]},{tk:5,sd:3})};
const fld=t=>{fireAt(t,[[-60,-15,1.6],[-52,14,1.8],[-74,17,1.5],[-88,-16,1.5],[-40,-20,2],[-36,18,2],[-98,15,1.4]]);embers([cam.position.x+4,2,0],t,.7)};
const S1A=(t,b)=>{const c=carry(P1,b,t,{hits:H1});mow(P1,b,t,H1);sea1(t,b);back1(t,b);fld(t);light(add(c.p,[3.2,3.4,2.2]),FI(.42*fl(t)),.10);light(add(c.p,[-3,3.8,-2]),[.24,.32,.62],.10);hoofDust(bb=>({p:P1(bb)}),b,t,.7)};
SH(0,4,'C',[[-4,[6.6,.75,2.3],[.3,2.05,.0],50],[0,[5.9,.95,2.0],[.3,2.1,0],50],[4,[4.6,1.35,1.2],[.2,2.25,0],50]],S1A,{rel:P1,r:13,warm:.45,mb:0});
SH(4,8,'C',[[4,[-3.4,4.6,2.6],[3.4,1.5,-.2],60],[8,[-4.6,5.6,1.6],[4.2,1.2,0],60]],(t,b)=>{S1A(t,b);for(const q of[5,6,7])volley(q,[-30,9,0],[P1(q)[0]+2,.1,0],9,t,{n:16,w:22,H:6,T:1.0,stay:1.5,fire:3,gnd:1})},{rel:P1,r:15,warm:.45});
// the wall of shields
const X2=-60.5;
const P2=b=>{const x=b<8.5?X2-3.6+1.9*(b-7):X2-.9;return[x,hT(x,0),0]};
const swall=(t,x0,n,o={})=>{for(let j=0;j<2;j++)for(let i=0;i<n;i++){const z=(i-(n-1)/2)*.80+j*.4;if(o.skip&&o.skip(z))continue;const p=ground(x0+j*.9,z);if(cd(p)<2.4||blk(p))continue;const k=.05*S(t*9+i);saxon({p,yaw:-PX,i:i+j*40,hip:.72,lean:.20+k,fL:[.30,0,-.14],fR:[-.34,0,.14],hL:[.44,j?1.42:1.02,-.02],hR:[.16,1.35,.3],wp:'spear',wd:[-.93,.36+.06*S(t*5+i),0],sh:i+j,lod:cd(p)>11},t)}};
const FL2=b=>{const u=cl((b-9)/3);const p=[mix(X2-.9,X2+8.5,u),0,0];p[1]=mix(2.0,hT(X2+8.5,0)+.06,u)+5.4*4*u*(1-u);return p};
const fly=(t,b)=>{const u=cl((b-9)/3),p=FL2(b);const B=tiltB(PX-2.4*PI*u,-.55*S(u*PI)+.2*u,.35*S(u*PI*2));board(p,B);ivar(add(p,B.U,.05),B,t,{sw:[mix(1.5,.1,ss(.5,1,u)),1.0],ps:{lean:.25},nk:tt=>add(FL2(tb(tt)),[0,.9,0]),wind:[-.9,.2,.1]})};
const beyond=(t,b,o={})=>mass('E',t,210,i=>{const r=i/15|0,c=i%15-7;const x=X2+2.4+r*1.5+.5*hash(i*3),z=c*1.45+.6*(hash(i)-.5);const L=FL2(12);const D=Math.hypot(x-L[0],z);if(D<(b>11.4?3.0:1.4))return null;return[x,z,Math.atan2(L[0]-x,-z),null,{up:.5+.5*S(t*6+i*2.1)}]},{tk:6});
SH(8,10,'C',[[8,[X2+1.6,1.9,7.6],[X2-.2,2.3,0],54],[10,[X2+2.0,1.5,7.4],[X2+.9,4.0,0],58]],(t,b)=>{FOC=b<9?[X2-1,2.6,0]:FL2(b);swall(t,X2+.6,17);beyond(t,b);if(b<9)carry(P2,b,t,{sw:[1.1,.5],h:BH-.35*ss(8.3,8.8,b)+.35*ss(8.85,9,b),hits:null,trail:0});else{carry(P2,b,t,{iv:0,bd:0,h:BH+.1,sw:[1,1]});fly(t,b)}back1(t,7.2+.1*(b-8));fld(t);light([X2-1.5,4,3],FI(.7*fl(t)),.08);light([X2+4,4,3],FI(.6*fl(t,3)),.08)},{r:12,warm:.45});
SH(10,12,'C',[[10,[X2+4.3,.9,4.6],[X2+2.2,6.6,0],66],[12,[X2+13.6,1.2,4.4],[X2+8.0,1.5,0],62]],(t,b)=>{FOC=add(FL2(b),[0,.9,0]);swall(t,X2+.6,17);beyond(t,b);fly(t,b);fld(t);light(add(FL2(b),[1,1.5,2.5]),FI(.8*fl(t)),.08);light([X2+8,3.6,3],FI(.6*fl(t)),.08)},{r:14,warm:.45});
// he spins like a top
const L2=()=>{const p=FL2(12);p[1]=hT(p[0],0)+.07;return p};
const spA=b=>-(b<12?0:(b-12)*PI*1.0+.35*S((b-12)*PI2));
SH(12,16,'C',[[12,[X2+8.5,2.6,6.0],[X2+8.5,1.3,0],56],[14,[X2+4.6,3.4,4.6],[X2+8.5,1.1,0],56],[16,[X2+3.0,2.7,1.5],[X2+8.9,1.1,0],58]],(t,b)=>{const p=L2(),B=tiltB(PX-2.4*PI+spA(b),.05*S(b*9),.05*C(b*7));board(p,B);ivar(add(p,B.U,.05),B,t,{sw:[-.02,1.35],ps:{lean:.22},wind:[.5*C(spA(b)),.15,.9*S(spA(b))],nk:()=>add(p,[0,.95,0])});swordTrail(bb=>{const B=basis(PX-2.4*PI+spA(bb)),d=axeD(B,-.02,1.35),c=add(p,[0,.75,0]);return[add(c,d,1.0),add(c,d,2.05)]},b,[.62,.72,1.1]);beyond(t,b);swall(t,X2+.6,17,{skip:z=>Math.abs(z)<1.6});
 quake([p[0],p[1]-.05,p[2]],12,t,.8);for(const[q,ph]of[[12,0],[13,.5],[14,0],[15,.5]])for(let k=0;k<7;k++){const a=(k+ph)/7*PI2+q;{const cx_=cam.position.x-p[0],cz_=cam.position.z-p[2],l=Math.hypot(cx_,cz_);if((C(a)*cx_+S(a)*cz_)/l>.72)continue}const e=[p[0]+C(a)*2.5,0,S(a)*2.5];e[1]=hT(e[0],e[2]);const id=q*9+k;if(b<q&&b>q-1){const u=ss(q-1,q-.1,b);const z=mix3([p[0]+C(a)*4.4,e[1],S(a)*4.4],e,u);if(cd(z)>2.4&&!blk(z))saxon({p:z,yaw:Math.atan2(-C(a),-S(a)),i:id,...runPose(t*1.9+hash(id)),hR:[0,1.75,.25],wp:k%2?'spear':'sword',lod:0},t)}else if(b>=q&&q>12)flung(add(e,[0,.3,0]),[C(a)*(5+3*hash(id)),5+3.5*hash(id+1),S(a)*(5+3*hash(id))],Tb(q)+.04*k*.5,t,id,{sax:1,floor:e[1]-.2})}
 for(const q of[13,14,15])burst(90,[p[0],1.0,0],t-Tb(q),q,9,1.3);fld(t);light(add(p,[1.5,3,2.5]),FI(.85*fl(t)),.07);light(add(p,[-2,3,-2]),[.24,.32,.62],.10)},{r:11,warm:.45});
