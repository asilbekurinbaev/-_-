// model viewer for new assets
import * as W from './world.js';import * as P from './props.js';import * as C from './creatures.js';import * as D from './creatures2.js';const {V,s,az,look,time,sunAt}=W;
const own=g=>{s.add(g);return W.set(g)},a=own(D.makeTrike()),b=own(D.makeTrike(true)),p1=own(D.makePachy()),p2=own(D.makePachy(1)),th=own(D.makeThesc()),an=own(D.makeAnkylo()),qz=own(D.makeQuetz()),pf=own(D.makePuf()),eg=own(D.egg(.2));
const A=()=>{time('day');sunAt(V(-6,14,12),V(0,0,0))};
W.run([[0,1,t=>{A();a.visible=true;a.position.set(-1.2,0,-1);a.rotation.y=.9;a.pose({t,legs:C.walk4(.3,2.4),head:{y:2.2,z:3.5,rx:.12}});az.visible=true;az.position.set(2.4,0,2.6);az.pose({t});look(V(2,2.4,12),V(.8,1.7,0),40)}],
[1,2,t=>{A();b.visible=true;b.rotation.y=.6;b.pose({t,head:{y:2.6,z:3.3,rx:.05,rz:.15},jaw:.15});pf.visible=true;pf.position.set(1.3,0,.9);pf.rotation.y=-.3;pf.scale.setScalar(1.5);pf.pose({t,head:{y:.42,z:.5,rz:.1}});look(V(.9,1.0,4),V(.75,.5,.4),36)}],
[2,3,t=>{A();p1.visible=p2.visible=true;p1.position.x=-1.5;p1.rotation.y=Math.PI/2;p2.position.x=2.3;p2.rotation.y=-Math.PI/2;for(const p of[p1,p2])p.pose({t,head:{y:1.7,z:1.35,rx:.5},pitch:-.1,jaw:.1});look(V(.4,1.6,7),V(.4,1.2,0),40)}],
[3,4,t=>{A();an.visible=true;an.rotation.y=1.0;an.position.x=-1;an.pose({t,head:{y:1.25,z:3.2,rx:.1},tup:.7});look(V(2,2.6,10),V(-.2,1.1,0),40)}],
[4,5,t=>{A();th.visible=true;th.rotation.y=1;th.pose({t,head:{y:1.45,z:.95,rx:.05},jaw:.4,legs:C.walk2(.3,1.4)});eg.visible=true;eg.position.set(1.2,.2,.6);look(V(.9,1.3,4.6),V(.4,.8,0),38)}],
[5,6,t=>{A();qz.visible=true;qz.position.set(0,4,-2);qz.rotation.set(.1,.7,.15);qz.pose({t,flap:.5,jaw:.3,head:{rx:.2}});look(V(1,2.4,8),V(.3,4,-2),48)}],
[6,7,t=>{A();pf.visible=true;pf.scale.setScalar(1);pf.rotation.y=.7;pf.pose({t,head:{y:.42,z:.5}});look(V(.5,.7,1.9),V(.15,.28,.15),34)}]]);
