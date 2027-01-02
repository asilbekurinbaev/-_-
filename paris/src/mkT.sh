python3 - <<'P'
s=open('film6.js').read()
i=s.index('const shots=[[-9,5,s1');j=s.index('\n',i)
T=open('thumb.js').read()
s=s[:i]+T+"\nconst shots=[[-9,99,sT]];"+s[j:]
s=s.replace("G.exp.value=.92","G.exp.value=1.02").replace("G.vig.value=.62","G.vig.value=.35").replace("G.sat.value=1.12","G.sat.value=1.35").replace("caption(b);","")
open('filmT.js','w').write(s)
P
npx esbuild filmT.js --bundle --outfile=bT/bundle.js --log-level=warning && cp b6/page.html b6/render.js bT/
