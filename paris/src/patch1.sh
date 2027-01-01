for k in 0 1; do (cd b1 && node render.js ../s5f 1600 900 1 457-616/2+$k) > b1/p$k.log 2>&1 & done; wait
