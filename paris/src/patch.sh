(cd b5 && node render.js ../s10f 1600 900 1 1005-1156) >b5/p.log 2>&1
for try in 1 2 3; do (cd rb4 && node render.js ../fin4 1600 900 1 793-1619) >rb4/p.log 2>&1; [ $(ls fin4/*.jpg|wc -l) -ge 1620 ] && break; done; ls fin4|wc -l; tail -c 300 rb4/p.log
