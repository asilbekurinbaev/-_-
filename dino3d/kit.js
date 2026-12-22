// Shared staging helpers for episodes
import * as W from './world.js';import * as P from './props.js';
const {T,V,lerp,cl,ss,s,az,look,time,sunAt,set}=W;
export const own=(g,p=s)=>{p.add(g);return set(g)};
export const aim=(g,pos,dir)=>{g.visible=true;g.position.copy(pos);g.quaternion.setFromUnitVectors(V(0,1,0),dir.clone().normalize());return g};
export const day=(n='day',x=0,z=0)=>{time(n);sunAt(V(x-6,14,z+12),V(x,0,z))};
export const moon=(x,hi)=>{W.sd.position.set(x+(hi?12:9),hi?33:30,-95);W.rim.position.set(x-8,14,-26)};
export const at=(g,x,z,ry=0,dy=0)=>{g.visible=true;g.position.set(x,W.gh(x,z)+dy,z);g.rotation.set(0,ry,0);return g};
export const SIT={hip:.2,fl:V(-.2,.04,.52),fr:V(.2,.04,.52),kup:1.2},SEAT={hip:.58,fl:V(-.15,.04,.42),fr:V(.15,.04,.42),kup:.3};
export const run2=(t,f=9,a=.34)=>({fl:V(-.12,.04+.16*Math.max(0,Math.cos(t*f)),a*Math.sin(t*f)),fr:V(.12,.04+.16*Math.max(0,-Math.cos(t*f)),-a*Math.sin(t*f)),hl:V(-.28,.72-.05*Math.sin(t*f),-.3*Math.sin(t*f)+.08),hr:V(.28,.72+.05*Math.sin(t*f),.3*Math.sin(t*f)+.08),hip:.55+.035*Math.abs(Math.sin(t*f))});
export const seat=own(W.rock([.5,.36,.42],7,'#8a7466',3,.25));
let bk,pn,a1,a2;
// close-up: a hand draws stroke number n into the notebook; d seconds since start
export function note(n,d,k,p=V(30.1,9.05,1.4),t0=.5){if(!bk){bk=own(P.notebook(15));pn=own(P.pen());a1=P.stickArm();a2=P.stickArm()}const{x,y,z}=p;bk.visible=pn.visible=true;bk.position.copy(p);bk.rotation.set(-.42,.06,.03);const q=ss(t0,t0+1.1,d);bk.marks(n-1+q);bk.updateMatrixWorld();const i=n-1,mx=-.17+(i%8)*.047,my=.13-Math.floor(i/8)*.21,tip=bk.localToWorld(V(mx+.004*Math.sin(d*30)*(q>0&&q<1),my+lerp(.075,-.075,q)+.1*ss(t0+1.3,t0+1.9,d),.02+.1*ss(t0+1.2,t0+1.7,d))),dir=V(.8,.62,.3).normalize();pn.quaternion.setFromUnitVectors(V(0,1,0),dir);pn.position.copy(tip).addScaledVector(dir,.16);a1.show(V(x+.75,y-.62,z+.35),V(x+.52,y-.2,z+.34),tip.clone().addScaledVector(dir,.13));a2.show(V(x-.8,y-.7,z+.3),V(x-.62,y-.34,z+.22),bk.localToWorld(V(-.27,-.16,.01)));look(V(x+.12,y+.5,z+lerp(2.15,1.8,k)),V(x+.02,y,z),36)}
