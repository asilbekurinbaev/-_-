
const warpK=t=>{let o=0;for(const h of FREEZE){const a=t-Tb(h);if(a>=0&&a<.24)o=a<.06?a*.9:.054*(1-(a-.06)/.18)}return t-o};
window.boot=async(w,h)=>{const c=document.getElementById('c');c.width=w;c.height=h;const cc=document.createElement('canvas');cc.width=1080;cc.height=1920;cx=cc.getContext('2d');await document.fonts.load('800 60px Ba');const sc=document.createElement('canvas');sc.width=sc.height=4;E.init(c,cc,sc);build();return 1};
window.shot2=(f,sub,q)=>{window.shoot(f,sub);return document.getElementById('c').toDataURL('image/jpeg',q||.95)};
window.shoot=(f,sub=1)=>{const t=f/FPS,b=Math.max(0,(t-T0)/BT);const n=sub?sub:1;let k=0;for(const[a,p]of HITS)if(b>=a&&b-a<1.3)k=Math.max(k,p*Math.exp(-(b-a)*4.2));G.wipe.value=0;k=Math.max(k,(b>44&&b<55.5?.08:.28)*pulse(b,5));G.time.value=t+60;G.exp.value=1.07;G.ca.value=.0010*k;let fl=0;for(const h of BOOM)fl=Math.max(fl,.18*hit(b,h,7));G.blast.value=fl;G.vig.value=.55;G.sat.value=1.14;let q=0;
 E.frame(tt=>{const ta=Math.max(T0,warpK(tt));const bb=Math.min(NB+.6,(ta-T0)/BT);film(ta,bb);cam.fov*=1-.022*k;cam.updateProjectionMatrix();cam.rotateX(C(f*1.7)*.0045*k);cam.rotateY(S(f*2.1)*.0036*k);cam.rotateZ(S(f*1.3)*.004*k);cam.updateMatrixWorld();if(++q==n){if(window.NOCAP)G.capA.value=0;else overlay(bb)}},[...Array(n)].map((_,i)=>t+i/n/FPS*.45));return 1};
window.capPng=()=>null;
