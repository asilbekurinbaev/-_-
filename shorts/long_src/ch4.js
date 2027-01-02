// ================= 4 : seven chains
const BRK=[229,233,237,284.5,241,245,249];
Hh([219,2.2],[221,2.2],[225,2.8],[227,2.8],[229,4],[233,4],[237,4],[241,4],[245,4],[249,4.2],[255,2.4],[267,3],[269,2.6],[272,2.4],[275,2.4],[279,4],[282,2.4],[284.5,5],[287,3]);
for(const[i,q]of[[1,229],[2,233],[3,237],[4,241],[5,245],[6,249],[7,284.5]])NUMS.push([q,q+2.6,i+' / 7']);
// chains that are left : cut ones fall from the tower
const chs=(t,b,d,sag=1.1,hot=0)=>{TWR.forEach((T,i)=>{const e=[T[0]*.93,T[1]+.3,T[2]*.93],a=(b-BRK[i])*BT;if(a<=0)chainL(d.col,e,sag,.085,hot);else if(a<2.6){const u=cl(a/1.5);const q=mix3(e,[d.col[0]+(e[0]-d.col[0])*.22,.3,d.col[2]+(e[2]-d.col[2])*.22],u);q[1]=Math.max(.2,e[1]+3*a-7*a*a);if(q[1]>.3||a<1.9)chainL(d.col,q,1.6*(1-u)-.8*S(a*7)*(1-u),.085,hot)}})};
const den4=(t,b,h,hd,o={})=>{const d=den(t,h,hd,{...o,ch:0});chs(t,b,d,o.sag??.5,o.hot?.3*o.hot:0);return d};
const rage=(b)=>{let k=0;for(const q of BRK)k+=hit(b,q,.8);return Math.min(1,k)};
const wild=(t,b,o={})=>{const k=rage(b);return den4(t,b,[-2.5+2.2*S(b*.9),6.6+1.6*S(b*1.3)+1.2*k,2.4*S(b*.7)],nrm([1,.25+.6*k,.5*S(b*.7)]),{g:.25+.8*k,heat:.8*k,sag:.35,...o})};
const rimP=(a,r=AR+7.5)=>[C(a)*r,RIM+3.32,S(a)*r];
SH(217,221.5,'A',[[217,[C(1.25)*20.5,RIM+4.9,S(1.25)*20.5],[C(.75)*22.3,RIM+4.4,S(.75)*22.3],50],[221.5,[C(1.72)*20,RIM+4.9,S(1.72)*20],[C(1.25)*22.3,RIM+4.4,S(1.25)*22.3],50]],(t,b)=>{wild(t,b);crowd(t,b,{ex:1});arenaL(t);for(let k=0;k<6;k++){const A=q=>.90+.105*(q-217)-.085*k;svRun(k,q=>rimP(A(q),AR+7.5-.5*(k%2)),b,t,{tor:k==2,sw:k==2?null:[.5,.8,.1],near:1})}const H=q=>rimP(1.02+.105*(q-217),AR+7.3);heroRun(H,b,t,{sw:[.4,.9,.1]})},{r:11});
// one tower : man k , tower i , breaks it on beat q
const TP=(i,f=0,r=0,u=0)=>{const[x,y,z,a]=TWR[i];return[x-C(a)*f-S(a)*r,y+.06+u,z-S(a)*f+C(a)*r]};
const tYaw=i=>Math.atan2(-C(TWR[i][3]),-S(TWR[i][3]));
const lockAt=(i,b,t)=>{const p=TP(i,1.5,0,.25);if(b<BRK[i]){caps.add(add(p,[0,-.2,0]),add(p,[0,.35,0]),.26,.26,[.10,.10,.15],.03);caps.add(add(p,[0,.35,0]),add(p,[0,.55,0]),.15,.12,GOLD,.15)}else{chips(40,p,(b-BRK[i])*BT,i*3,6,[.35,.36,.46],1.2,.05,.10)}bang(p,BRK[i],t,2)};
const chop=(b,q)=>{const k=ss(q-1.3,q-.45,b),h=ss(q-.28,q,b),r=ss(q+.7,q+1.5,b);return mixPo(mixPo(mixPo(PO.brace,PO.wind,k),PO.slash,h),PO.up,r)};
const chopSw=(b,q,i)=>{const h=ss(q-.28,q,b),r=ss(q+.7,q+1.5,b);const a=TWR[i][3],F=[-C(a),0,-S(a)];const an=mix(mix(2.1,-.45,h),1.6,r);return[F[0]*C(an),S(an),F[2]*C(an)]};
const gfl=(i,q,t,n=2)=>{for(let j=0;j<n;j++){const p=TP(i,-.6+.9*j,(j%2?1:-1)*1.3);const a=(t-Tb(q+.5*j));if(a<0)grd(p,tYaw(i)+PI*.5*(j%2?1:-1),i*3+j,t,{torch:false,near:1.2,up:.8});else flung(p,[(hash(i+j)-.5)*6-C(TWR[i][3])*-3,6,S(TWR[i][3])*3],Tb(q+.5*j),t,i*2+j,{sax:1,floor:3})}};
const towerShot=(a,b0,i,who,cams)=>SH(a,b0,'A',cams,(t,b)=>{const q=BRK[i];wild(t,b,{});crowd(t,b,{ex:1});arenaL(t);lockAt(i,b,t);gfl(i,q-2.2,t);const p=TP(i,mix(-.6,.55,ss(q-2.2,q-1.2,b)),.05);if(who<0)hero(p,tYaw(i),chop(b,q),t,{sw:chopSw(b,q,i)});else sv(who,p,tYaw(i),chop(b,q),t,{sw:chopSw(b,q,i)});light(TP(i,-1.2,.8,2.8),FI(.7*fl(t)),.07)},{r:10});
const camO=(i,f,r,u,lf=3,lu=.6)=>[TP(i,f,r,u),TP(i,lf,0,lu)];
const tS=(a,e,i,w,c0,c1,f0=50,f1=46)=>towerShot(a,e,i,w,[[a,...camO(i,...c0),f0],[e,...camO(i,...c1),f1]]);
tS(221.5,230.9,0,-1,[-4.2,1.9,2.6,3.5,-.2],[-3.4,2.3,2.0,3.2,.5]);
tS(230.9,234.9,1,0,[5.6,2.6,1.8,0,.9],[5.0,2.2,1.5,0,1.0],46,42);
tS(234.9,238.7,2,1,[-4.0,-2.2,2.4,4,-.6],[-3.4,-2.4,2.1,4,0]);
tS(238.7,242.7,4,2,[5.2,-2.9,.9,0,1.0],[4.6,-2.5,1.0,0,1.1],46,42);
tS(242.7,246.7,5,3,[-4.2,2.0,2.8,4,-.8],[-3.5,2.4,2.2,4,-.1]);
tS(246.7,250.8,6,4,[5.2,2.8,1.3,0,.9],[4.6,2.5,1.2,0,1.0],46,42);
// ---------- the seventh tower
const K7=TWR[3];const KP=[24.0,16.56,0],BYP=[22.1,16.1,0];
const k7=(t,b,o={})=>{const q=talk(b,'king');tyr(KP,-PX,o.ps||{lean:.06,hL:[.98,1.55+.05*S(t*3),-.05],hR:[.15,1.5+.3*q,.5],fL:[.3,0,-.14],fR:[-.26,0,.14]},b,t,{sw:o.nosw?null:[.1,1,.3],wind:[.55,.1,.35]})};
const held=(t,b)=>boy([22.62,16.56-.02+.03*S(t*5),0],PX,{fL:[.15*S(t*11),.1,-.12],fR:[-.15*S(t*11+1),.14,.12],hL:[.25,1.25,-.12],hR:[.25,1.25,.12],look:.2*S(t*4)},t,{wind:[-.2,-.1,.3]});
SH(250.8,255,'A',[[250.8,[18.5,15.6,7.5],[23.4,17.2,0],44],[255,[18.0,16.3,5.6],[23.4,17.4,0],38]],(t,b)=>{wild(t,b,{g:.2});crowd(t,b,{ex:.4});arenaL(t);const r=ss(252.6,253.4,b);if(b<253)boy([mix(24.6,23.4,ss(251,252.8,b)),16.56,.1],-PX,{lean:-.35,hL:[.2,1.4,-.3],hR:[.2,1.4,.3]},t);else held(t,b);k7(t,b,{ps:b<253?{lean:.1,hL:[.5,1.2,-.05],hR:[.1,1.1,.4]}:null});light([22,19,3],FI(1.1*fl(t)),.04);torch([24.9,16.5,-1.6],[24.9,18.0,-1.6],.6,1,0,1)},{r:9});
SH(255,260.2,'A',[[255,[21.6,17.6,2.9],[23.7,18.05,0],36],[260.2,[21.9,17.7,2.4],[23.7,18.15,0],31]],(t,b)=>{k7(t,b);held(t,b);crowd(t,b,{ex:.2});arenaL(t);light([22,19,3],FI(.55*fl(t)),.05)},{r:7});
SH(260.2,264,'A',[[260.2,[21.3,16.9,1.7],[22.7,17.15,0],38],[264,[21.4,17.0,1.5],[22.7,17.2,0],34]],(t,b)=>{k7(t,b);held(t,b);crowd(t,b,{ex:.1});arenaL(t);light([21,18.4,2],FI(.5*fl(t)),.06)},{r:6});
SH(264,266.6,'A',[[264,TP(4,4.4,1.5,1.9),TP(4,.9,0,1.25),34],[266.6,TP(4,3.9,1.3,1.8),TP(4,.9,0,1.35),30]],(t,b)=>{/* the hero on the next tower */const p=TP(4,.9,0);hero(p,Math.atan2(K7[0]-p[0],K7[2]-p[2]),{...PO.brace,lean:.1,hL:[.5,1.3,-.1]},t,{sw:[.1,-.8,-.5],wind:[.3,.1,.6]});arenaL(t);crowd(t,b,{ex:0});light(add(p,[-2,2.4,-1]),FI(1*fl(t)),.06)},{r:6});
const byF=b=>{const a=(b-266.9)*BT*.62;return[22.4-5.0*a,16.5+1.2*a-2.35*a*a*1.0,.0]};
const byFall=(b,t)=>{const a=(b-266.9)*BT;boy(byF(b),PX,{...fallPs(t),hip:.95},t,{B:spinB(basis(PX),[0,0,1],a*2.4),com:1,nk:tt=>add(byF(tb(tt)),[0,1,0]),wind:[.3,.7,.1]})};
const CHA=[22.9,16.9,0];
SH(266.6,270.2,'A',[[266.6,[17.5,19.6,3.6],[21.6,16.4,0],46],[270.2,[15.8,19.4,3.0],[16.8,13.4,0],50]],(t,b)=>{wild(t,b,{g:.3,ch:0});k7(t,b,{ps:mixPo({lean:.06,hL:[.98,1.55,-.05]},{lean:.3,hL:[.9,1.1,-.5],hR:[.15,1.3,.5]},ss(266.6,267,b))});if(b<266.9)held(t,b);else byFall(b,t);crowd(t,b,{ex:.6});arenaL(t)},{r:12});
// the last chain is his road
const colL=[1.5,7.2,0];const slide=b=>{const u=cl((b-270.6)/6.6)**1.25;const p=mix3([22.6,17.3,0],[3.8,8.0,0],u);p[1]-=1.0*4*u*(1-u)*.3;return p};
const catchD=(t,b,o={})=>{const u=ss(275.4,278.6,b);const h=mix3([-1.2,6.2,-.3],[3.4,5.4,.3],u);return den4(t,b,h,nrm([1,mix(.5,.22,u),.05]),{g:.12,sag:.15,...o})};
const sldPs={fL:[.45,.1,-.1],fR:[-.35,.0,.1],hip:.62,lean:-.25,hL:[.5,1.5,-.4],hR:[-.3,1.5,.5]};
SH(270.2,275.4,'A',[[270.2,[20.5,19.8,4.2],[22.0,17.4,0],46],[272.6,[15.5,17.4,5.0],[17.4,15.2,0],44],[275.4,[9.8,13.0,5.4],[11.6,11.6,0],46]],(t,b)=>{catchD(t,b);crowd(t,b,{ex:1});arenaL(t);if(b<273)k7(t,b,{ps:{lean:.3}});if(b<274)byFall(b,t);const p=slide(b);hero(p,-PX,sldPs,t,{sw:[.4,.85,.2],nk:tt=>add(slide(tb(tt)),[.15,1.3,0]),wind:[.95,.35,.2]});for(let i=0;i<5;i++)burst(12,add(slide(b-.10*i),[0,.05,0]),.05+.06*i,i+Math.floor(b*9),4,1,9,.6,.03);light(add(p,[0,.5,.5]),FI(.9),.1)},{r:10});
const byC=b=>{const u=cl((b-275)/4);return mix3([10.5,15.0,.2],[4.9,6.35,.3],u*u)};
SH(275.4,280,'A',[[275.4,[10.5,5.2,9.0],[6.0,9.6,0],52],[278.6,[10.0,5.8,8.4],[4.6,7.0,0],46],[280,[9.4,6.0,8.0],[4.3,6.8,0],44]],(t,b)=>{const d=catchD(t,b);crowd(t,b,{ex:1});arenaL(t);const top=d.H.at(1.35,.38,0),cr=d.H.at(.55,.55,0);if(b<279)boy(byC(b),PX,fallPs(t),t,{B:spinB(basis(PX),[0,0,1],b*1.9),com:1,nk:tt=>add(byC(tb(tt)),[0,.9,0]),wind:[.1,.9,.1]});else boy(top,-PX,PO.kneel,t,{nk:()=>add(top,[0,.75,0])});const J=JMP(slide(277.1),cr,1.4,277.1,279);if(b<277.1)hero(slide(b),-PX,sldPs,t,{sw:[.4,.85,.2],nk:tt=>add(slide(tb(tt)),[.15,1.3,0]),wind:[.95,.35,.2]});else hero(b<279?J(b):cr,-PX*(b<279?1:-1),b<279?PO.leap:PO.kneel,t,{sw:[.4,.85,.2],nk:tt=>add(J(Math.min(279,tb(tt))),[.1,1.2,0]),wind:[.7,.3,.2]});bang(top,279,t,.6);puff(10,top,(b-279)*BT,3,1,.3,1)},{r:11});
// ---------- it breaks by itself
const pull=(t,b,o={})=>{const s=ss(280.6,284.3,b),f=ss(284.5,286,b);const tr=.10*S(t*37)*s*(1-f);const d=beast(t,{c:[mix(-6.5,-2.0,s*.4+f*.6),3.1+1.0*f,-.6],B:basis(PX-.04),h:[mix(1.8,-1.6,s)+tr+5*f*.6,mix(6.6,6.4,s)+2.2*f,-.4+tr],hd:nrm([1,mix(.05,-.15,s)+.8*f,.1]),s:1.25,hs:1.6,gy:0,wing:mix(.7,1.05,f),fl:mix(.35,.95,s*.3+f*.7)+.06*S(t*7),g:mix(.1,1,f)+.3*s*(1-f),heat:f,hot:.9*s*(1-f),sag:.1,...o});chs(t,b,d,mix(.3,-.02,s),.9*s*(1-f));if(f>.3)jet(d.H.mouth,nrm([1,.9,.1]),13,t,f,1.6,70);return d};
SH(280,284.2,'A',[[280,[14.2,RIM+3.2,6.4],[2,6.4,-.4],44],[284.2,[9.4,RIM+1.6,5.6],[0,6.4,-.4],38]],(t,b)=>{const d=pull(t,b);crowd(t,b,{ex:.2});arenaL(t);const p=d.H.at(.35,.58,0);hero(p,PX,PO.kneel,t,{nk:()=>add(p,[0,1,0]),wind:[-.6,.2,.3]})},{r:13});
SH(284.2,289,'A',[[284.2,[10.2,1.5,8.8],[0,5.2,-.4],62],[289,[10.9,1.2,9.3],[.2,7.0,-.4],66]],(t,b)=>{const d=pull(t,b);crowd(t,b,{ex:1});arenaL(t);const p=d.H.at(.35,.58,0);hero(p,PX,PO.rise,t,{sw:[.1,1,.1],nk:()=>add(p,[0,1.3,0]),wind:[-.6,.3,.3]});bang([2,7,0],284.5,t,3);const a=(b-284.5)*BT;chips(60,[1.5,6.6,-.4],a,7,10,[1.2,.5,.15],1.5,.08,.18);puff(20,[0,.2,1],a,4,3,.35,2,1)},{r:16});
