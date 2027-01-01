python3 - <<'P'
s=open('film3.js').read()
i=s.index('const shots=[[-9,3.55');j=s.index('\n',i)
s=s[:i]+open('brand.js').read()+"\nconst shots=[[-9,99,sB]];"+s[j:]
s=s.replace("G.exp.value=.92","G.exp.value=1.0").replace("G.vig.value=.62","G.vig.value=.35").replace("G.sat.value=1.12","G.sat.value=1.3").replace("caption(b);","")
open('filmC.js','w').write(s)
P
sed -i "s/engine.js/engineC.js/g" filmC.js; sed "s/engine.js/engineC.js/g" rig.js > rigC.js; sed -i "s/rig.js/rigC.js/g" filmC.js; npx esbuild filmC.js --bundle --outfile=bC/bundle.js --log-level=warning && cp b3/page.html b3/render.js bC/
