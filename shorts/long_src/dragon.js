// ================= dragon
const DC=[.135,.050,.058],DB=[.36,.20,.11],DH=[.42,.38,.33];
const spl=(P,n)=>{const r=[];const m=P.length-1;const q=j=>P[cl(j,0,m)];for(let i=0;i<=n;i++){const u=i/n*m,k=Math.min(m-1,Math.floor(u)),f=u-k;const a=q(k-1),b=q(k),c=q(k+1),d=q(k+2);r.push([0,1,2].map(j=>.5*((2*b[j])+(-a[j]+c[j])*f+(2*a[j]-5*b[j]+4*c[j]-d[j])*f*f+(-a[j]+3*b[j]-3*c[j]+d[j])*f*f*f)))}return r};
const frameOf=(d,up=[0,1,0])=>{const F=nrm(d);let R=cross(F,up);if(len(R)<.05)R=[0,0,1];R=nrm(R);return{F,R,U:cross(R,F)}};
// P control points from the root to the back of the skull
function neckTube(P,r0,r1,t,o={}){const n=o.n||34,Q=spl(P,n),m=14;const rows=[],bel=[];let up=o.up||[0,1,0];
 for(let i=0;i<=n;i++){const u=i/n,d=sub(Q[Math.min(n,i+1)],Q[Math.max(0,i-1)]);const B=frameOf(d,up);up=B.U;const r=mix(r0,r1,Math.pow(u,.8))*(1+.05*S(i*2.1))*(1+.05*S(t*2.2-i*.35));const g=(a,k=1)=>add(add(Q[i],B.R,C(a)*r*k*.92),B.U,S(a)*r*k);
  rows.push([...Array(m+1)].map((_,j)=>g(-.9+j/m*(PI2-1.34))));bel.push([...Array(6)].map((_,j)=>g(-PI/2-.78+j/5*1.56,1.03+(i%2?.05:0))));
  if(i%2==0&&i<n){const h=r*(.75+.25*S(i*1.7))*(o.sp||1);const a=g(PI/2,.93);caps.add(a,add(add(a,B.U,h),B.F,-h*.75),r*.16,r*.02,DH,.03)}
  for(let j=0;j<7;j++){const a=-.35+j/6*(PI+.7)+(i%2)*.22;const p=g(a,.97);const nn=nrm(sub(p,Q[i]));caps.add(add(p,B.F,r*.10),add(add(p,B.F,-r*.34),nn,r*.09),r*.17,r*.05,[DC[0]*(1.1+.5*hash(i*7+j)),DC[1]*(1.1+.5*hash(i*3+j)),DC[2]*1.2],.02)}}
 cloth.grid(rows,DC,.02);cloth.grid(bel,DB,o.heat?.15+.5*o.heat:.04);
 if(o.heat)for(let i=6;i<=n;i+=2){const k=o.heat*(.4+.6*S(t*14-i*.6)**2);E.glows.add(add(Q[i],[0,-.2,.5]),1.5,[hash(i),0,.35*k,1.5])}
 return Q}
// head : p = back of the skull, B basis, s size
function dHead(p,B,s,g,t,o={}){const{F,U,R}=B;const at=(f,u,r)=>add(add(add(p,F,f*s),U,u*s),R,r*s);
 // sections  f, half width, top, bottom
 const UP=[[-.35,.42,.34,-.42],[-.05,.58,.52,-.34],[.30,.60,.58,-.22],[.62,.50,.50,-.18],[.95,.37,.34,-.16],[1.30,.31,.25,-.16],[1.62,.29,.27,-.17],[1.84,.20,.17,-.15],[1.92,.05,.05,-.10]];
 const ring=(a,f,w,h1,h0)=>{const c=C(a),q=S(a);const e=x=>Math.sign(x)*Math.pow(Math.abs(x),.80);return at(f,(h1+h0)/2+e(q)*(h1-h0)/2,e(c)*w)};
 const m=16;cloth.grid(UP.map(([f,w,a,b])=>[...Array(m+1)].map((_,j)=>ring(j/m*PI2,f,w,a,b))),DC.map(x=>x*1.12),.03);
 // jaw
 const ja=g*.72,hx=-.02,hy=-.26;const J=(f,u,r)=>{const a=f-hx,b=u-hy;return at(hx+a*C(ja)+b*S(ja),hy-a*S(ja)+b*C(ja),r)};
 const LO=[[-.15,.40,-.20,-.50],[.25,.46,-.22,-.52],[.65,.37,-.20,-.44],[1.05,.28,-.18,-.37],[1.45,.23,-.17,-.33],[1.68,.13,-.17,-.29],[1.74,.03,-.19,-.24]];
 const e=x=>Math.sign(x)*Math.pow(Math.abs(x),.80);cloth.grid(LO.map(([f,w,a,b])=>[...Array(m+1)].map((_,j)=>{const q=j/m*PI2;return J(f,(a+b)/2+e(S(q))*(a-b)/2,e(C(q))*w)})),DC.map(x=>x*.95),.03);
 // mouth : glowing red inside + tongue
 const ht=o.heat||0;if(g>.05){const ro=[-.1,.3,.7,1.1,1.5].map(f=>[-.9,-.3,.3,.9].map(r=>at(f,-.20,r*mix(.42,.20,(f+.1)/1.6))));const rl=[-.1,.3,.7,1.1,1.45].map(f=>[-.9,-.3,.3,.9].map(r=>J(f,-.16,r*mix(.36,.16,(f+.1)/1.6))));const k=[.55+1.5*ht,.05+.6*ht,.03+.1*ht];cloth.grid(ro,k,.45+.5*ht);cloth.grid(rl,k,.45+.5*ht);let q=J(.1,-.08,0);for(let i=1;i<=7;i++){const n=J(.1+i*.20,-.08+.05*S(t*9-i)+.02*i,.05*S(t*6+i));caps.add(q,n,(.10-.008*i)*s,(.095-.010*i)*s,[.62,.08,.07],.2);q=n}
  E.glows.add(at(.5,-.35,0),(1.2+1.8*ht)*s,[.3,0,.35+1.6*ht,1.5])}
 for(const q of[-1,1]){for(let i=0;i<9;i++){const f=.35+i*.165,w=mix(.45,.19,(f-.35)/1.35);const L=[.13,.16,.11,.17,.12,.15,.12,.24,.19][i];caps.add(at(f,-.15,q*w),at(f+.02,-.17-L,q*w*.97),.042*s,.004*s,[.85,.80,.66],.14);if(i<8)caps.add(J(f+.06,-.20,q*w*.86),J(f+.06,-.19+L*.85,q*w*.84),.036*s,.004*s,[.82,.77,.62],.14)}
  // brow, eye, nostril, cheek spikes, horns
  caps.add(at(.16,.50,q*.50),at(.78,.40,q*.42),.10*s,.05*s,DC.map(x=>x*1.5),.03);caps.add(at(.78,.40,q*.42),at(.95,.30,q*.34),.05*s,.03*s,DC.map(x=>x*1.5),.03);
  if(!o.dead){const ey=at(.52,.25,q*.50);caps.add(ey,add(ey,F,.14*s),.085*s,.070*s,[2.2,1.15,.12],1);caps.add(add(add(ey,F,.07*s),[0,0,0].map((_,i)=>R[i]*q),.072*s),add(add(add(ey,F,.07*s),R,q*.072*s),U,.05*s),.018*s,.014*s,[.02,.01,.01],1);E.glows.add(add(ey,R,q*.2*s),.55*s,[.3,0,1.3,1.5])}
  caps.add(at(1.66,.17,q*.17),at(1.76,.14,q*.19),.055*s,.04*s,[.03,.012,.012]);
  for(let i=0;i<4;i++)caps.add(at(-.10-.06*i,.05-.20*i,q*.54),at(-.62-.05*i,.12-.27*i,q*(.90-.08*i)),.075*s,.008*s,DH,.03);
  let a=at(-.05,.45,q*.30);for(let i=1;i<=8;i++){const u=i/8;const b=at(-.05-1.55*u,.45+.75*Math.sin(u*2.0)*.9-.05*u,q*(.30+.34*u));caps.add(a,b,(.155-.016*(i-1))*s,(.155-.016*i)*s,i%2?DH:DH.map(x=>x*.72),.03);a=b}
  let c=at(.05,.50,q*.16);for(let i=1;i<=4;i++){const u=i/4,b=at(.05-.62*u,.50+.34*u,q*(.16+.05*u));caps.add(c,b,(.075-.016*(i-1))*s,(.075-.017*i)*s,DH,.03);c=b}}
 for(let i=0;i<5;i++)caps.add(at(.35+i*.24,.55-.065*i,0),at(.20+i*.24,.72-.085*i,0),.06*s,.008*s,DH,.03);
 return{mouth:at(1.5,-.30-.35*g*.6,0),at,F}}
// wing : shoulder a, side dir D (unit), span, flap 0..1, behind plane
function wing(a,out,up,bk,L,fl,t,sd){const q=(o,u,b)=>add(add(add(a,out,o*L),up,u*L),bk,b*L);const e=q(.30,.34+.22*fl,.05),w=q(.62,.52+.42*fl,.02);const tips=[q(1.28,.50+.55*fl,.10),q(1.16,.05+.42*fl,.22),q(.86,-.24+.28*fl,.30),q(.48,-.34+.16*fl,.34)];const M=[.075,.10,.055,.03];
 caps.add(a,e,M[1]*L*.55,M[0]*L*.5,DC,.03);caps.add(e,w,M[0]*L*.5,.028*L,DC,.03);caps.add(w,add(w,nrm(add(up,out,-.3)),.12*L),.022*L,.003*L,DH,.03);const fin=tips.map(p=>{const m=add(mix3(w,p,.5),up,.05*L);return[w,m,p]});for(const[x,m,p]of fin){caps.add(x,m,.022*L,.016*L,DC.map(x=>x*1.3),.03);caps.add(m,p,.016*L,.004*L,DC.map(x=>x*1.3),.03)}
 const edge=[...fin.map(f=>f),[a,mix3(a,q(.12,-.30,.3),.5),q(.12,-.30,.3)]];const pt=(f,v)=>v<.5?mix3(f[0],f[1],v*2):mix3(f[1],f[2],v*2-1);for(let k=0;k<edge.length-1;k++){const A=edge[k],B=edge[k+1];const rows=[];for(let i=0;i<=7;i++){const v=i/7;rows.push([0,1,2,3,4,5].map(j=>{const u=j/5;let p=mix3(pt(A,v),pt(B,v),u);const sg=S(u*PI)*v;p=add(p,mix3(w,a,.5).map((x,i)=>(x-p[i])*.0),1);p=add(p,nrm(sub(w,p)),sg*.16*L*v);p=add(p,bk,sg*(.07+.03*S(t*6+k+v*3))*L);return p}))}cloth.grid(rows,[.27,.060,.050],.07)}}
