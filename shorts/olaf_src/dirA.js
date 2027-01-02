const dd=(b,a,e,i=.3,o=.3)=>ss(a,a+i,b)*(1-ss(e-o,e,b));
// ================= direction : list of shots, plain cuts
const SHOTS=[],HITS=[],BOOM=[],FREEZE=[];const Hh=(...l)=>{for(const[b,p]of l){HITS.push([b,p]);if(p>=3.6)BOOM.push(b)}};
const SH=(a,b,set,ck,fn,o={})=>SHOTS.push({a,b,set,P:PATH(ck),fn,o});
const TR3=ks=>{const f=PATH(ks.map(([b,p])=>[b,p,p]));return b=>f(cl(b,ks[0][0],ks[ks.length-1][0]))[0]};
const LNR=ks=>b=>{let i=0;while(i<ks.length-2&&b>ks[i+1][0])i++;return mix3(ks[i][1],ks[i+1][1],cl((b-ks[i][0])/(ks[i+1][0]-ks[i][0])))};
const JMP=(a,c,H,b0,b1)=>b=>{const u=cl((b-b0)/(b1-b0)),p=mix3(a,c,u);p[1]+=H*4*u*(1-u);return p};
const VEL=(P,b)=>sub(P(b+.05),P(b-.05)).map(x=>x/.1);
function LK(b,o){let f=o.flash||0;for(const[h,p]of HITS)if(b>=h&&b<h+1.2&&p>=2.4)f+=.07*p*hit(b,h,6);const w=o.warm??.26;
 mood('night','night',0,{moon:1,top:[.004,.009,.030],hor:mix3([.018,.030,.066],[.095,.040,.030],w),amT:mix3([.062,.082,.165],[.085,.078,.135],w),amB:mix3([.016,.020,.040],[.040,.022,.020],w),key:[.52,.64,1.10],rim:mix3([.07,.10,.24],[.16,.10,.15],w),fog:mix3([.014,.024,.054],[.052,.027,.030],w),fd:.0042,cl:.95,cc:mix3([.016,.024,.052],[.085,.036,.030],w),star:.9,fire:[.16*w,.046*w,.014*w],fh:6,vd:0,hk:0,fh0:-50,...o.m,flash:f*.28});K.moonR.value=o.mR??.060}
const heroK=(ps={})=>({...Q_,...ps});
const nkOf=(p,yaw,ps,s=1.1)=>{const l=ps.lean||0,f=(ps.hf||0)+.60*S(l);return[p[0]+S(yaw)*f*s,p[1]+((ps.hip??.86)+.60*C(l))*s,p[2]+C(yaw)*f*s]};
// the hero : stands / acts at p ; o.sw direction of the blade in world
const HS=1.10;
function hero(p,yaw,ps,t,o={}){ps=heroK(ps);const w=stick({p,yaw,B:o.B,com:o.com,col:WHITE,em:.26,...ps,s:HS});if(o.sw){const d=nrm(o.sw),e=nrm(cross(Math.abs(d[2])>.9?[1,0,0]:[0,0,1],d));kilij(w.h[1],d,e.map(x=>x*(o.se||1)),1.25)}else if(o.sheath){const a=add(w.hip,w.R,-.13);caps.add(add(a,w.F,.1),add(add(a,w.F,-.62),[0,-.38,0]),.030,.012,[.45,.50,.62],.12)}
 if(o.shield)bigShield(o.shield[0],nrm(o.shield[1]),o.shield[2]||.62);
 scarf(o.nk||(()=>w.nk),t,o.wind||[-S(yaw)*.75,.14,-C(yaw)*.75+.2],{seed:1.3,L:o.L||2.1,lag:.2,floor:o.floor??-99});return w}
const runP=(P,b,k=1,cad=1.28,sd=0)=>{const v=VEL(P,b),sp=Math.hypot(v[0],v[2]);const r=runPose(b*cad+sd,k);return[Math.atan2(v[0],v[2]),mixPo({...Q_,hip:.85,hL:[.10,.84,-.2],hR:[.12,.84,.2]},{...Q_,...r},ss(.3,2,sp)),sp]};
const heroRun=(P,b,t,o={})=>{const[y,ps]=runP(P,b,o.k,o.cad);const q={...ps,...(o.ps||{})};return hero(P(b),o.yaw??y,q,t,{nk:tt=>{const bb=tb(tt);return nkOf(P(bb),o.yaw??y,q,HS)},wind:[-S(y)*.9,.14,-C(y)*.9+.15],...o})};
const fallPs=(t,s=0)=>({hip:.95,hf:0,lean:.1,fL:[.42*S(t*9+s),.22,-.2],fR:[-.4*S(t*9+1+s),.18,.2],hL:[.45*S(t*13+s),1.55+.2*C(t*13),-.45],hR:[-.35*C(t*11+s),1.6,.45]});
const heroFall=(P,b,t,rot,o={})=>hero(P(b),0,fallPs(t),t,{B:spinB(basis(o.yaw||0),o.ax||[0,0,1],rot),com:1,nk:tt=>add(P(tb(tt)),[0,1.4,0]),wind:[.1,1.3,.1],...o});
// others
const wm=(p,yaw,ps,i,t,o={})=>white(p,{...Q_,...ps},i,t,{yaw,...o});
const wmRun=(P,b,i,t,o={})=>{const[y,ps]=runP(P,b,o.k,1.28,hash(i*3.1));return wm(P(b),o.yaw??y,{...ps,...(o.ps||{})},i,t,o)};
const boy=(p,yaw,ps,t,o={})=>{const w=stick({p,yaw,B:o.B,com:o.com,col:WHITE,em:.26,...Q_,...ps,s:.72});scarf(o.nk||(()=>w.nk),t,o.wind||[-S(yaw)*.4,.05,-C(yaw)*.4+.2],{seed:4,L:.8,w:.7,lag:.15,col:[.10,.42,.85],em:.2});return w};
const tyr=(p,yaw,ps,b,t,o={})=>{const w=tyrW(p,{...Q_,...ps},b,t,{yaw,wind:[-S(yaw)*.6,.10,-C(yaw)*.6+.12],...o});if(o.sw){const d=nrm(o.sw);const e=nrm(cross(Math.abs(d[2])>.9?[1,0,0]:[0,0,1],d));axe(add(w.h[1],d,.1),d,e.map(x=>x*(o.se||1)),1.25)}return w};
const grd=(p,yaw,i,t,o={})=>man('E',p,yaw,i,t,{near:1.6,torch:i%5==0,...o});
const talk=(b,s)=>{for(const v of VO)if(v.sp==s&&b>=v.b0&&b<v.b1){return v.e[Math.min(v.e.length-1,Math.floor((b-v.b0)*BT*30))]||0}return 0};
// sparks + dust on a blow
const bang=(p,bi,t,k=1,c)=>{const a=t-Tb(bi);burst(Math.round(70*k),p,a,bi*3,7*Math.sqrt(k),1.3,9,.8,.035);if(a>0&&a<.3)light(add(p,[0,.4,.4]),FI(1.5*k*(1-a/.3)),.12)};
const dust=(p,bi,t,k=1)=>{const a=t-Tb(bi);puff(Math.round(8*k),p,a,bi*2,1.2*k,.4,1.3,1);chips(Math.round(22*k),p,a,bi*5,4.5*Math.sqrt(k),[.17,.17,.30],1.2,.045*Math.sqrt(k),.12*Math.sqrt(k))};
// fight tracks that can be swapped
let curF=null;const FT=(list)=>{const o={l:list};return o};const useF=f=>{if(curF!==f){curF=f;FIGHT(f.l)}};
const AXM={hy:mYaw,at:FM.at,floor:-99,axe:0};
const duel=(f,b,t,o={})=>{useF(f);const r=fighter(b,t,{...AXM,...o});return r};
const shakeD=(b)=>{let k=0;for(const[a,p]of HITS)if(b>=a&&b-a<1.3)k=Math.max(k,p*Math.exp(-(b-a)*4.2));return k};
