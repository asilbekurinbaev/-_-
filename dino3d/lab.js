// model viewer for new assets
import * as W from './world.js';import * as P from './props.js';import * as C from './creatures.js';const {V,s,az,look,time,sunAt}=W;
const own=g=>{s.add(g);return W.set(g)},cr=own(C.makeCroc()),ra=own(C.makeRaptor()),ct=own(C.makeCritter()),f=P.campfire(),re=P.reeds(),lg=P.log(),gr=own(P.grub());
const A=()=>{time('day');sunAt(V(-6,14,12),V(0,0,0))};
W.run([[0,1,t=>{A();ra.visible=true;ra.rotation.y=1.0;ra.pose({t,legs:C.walk2(.4,1.6),head:{y:2.55,z:1.35,rx:.15,ry:.2},jaw:.3,arm:.35});az.visible=true;az.position.set(1.6,0,.3);az.pose({t});look(V(1,1.9,8.5),V(.4,1.3,0),38)}],
[1,2,t=>{A();ra.visible=true;ra.rotation.y=1.1;ra.pose({t,head:{y:2.55,z:1.35,rx:.15,ry:-.3},jaw:.1});look(V(2.6,2.7,2.6),V(1.25,2.45,.7),36)}],
[2,3,t=>{A();cr.visible=true;cr.rotation.y=.9;cr.pose({t,head:{y:1.5,z:3.7,rx:-.4},jaw:.7});look(V(3.4,2.2,9.5),V(1.6,1.2,1),40)}],
[3,4,t=>{A();ct.visible=true;ct.rotation.y=1;ct.pose({t,head:{y:.92,z:.55,rx:.1},legs:C.walk2(.2,.6,.15)});lg.visible=true;lg.position.set(.3,.25,-1);gr.visible=true;gr.position.set(.35,.5,-.75);gr.act(t);re.visible=true;re.position.set(-1,0,-1);look(V(.6,1.1,3.6),V(.2,.55,0),36)}],
[4,5,t=>{time('night');sunAt(V(4,14,8),V(0,0,0));f.show(V(0,0,0),t);az.visible=true;az.position.set(-.9,0,0);az.rotation.y=1.2;az.pose({t,hip:.2,fl:V(-.2,.04,.52),fr:V(.2,.04,.52),m:'smile'});look(V(.3,1.4,4.6),V(-.2,.7,0),38)}],
[5,6,t=>{time('storm');const q=P.lightning(t,[5.2],0);look(V(0,2,6),V(0,5,-20),46);P.rain(t);W.flash('#eaf0ff',q*.3)}]]);
