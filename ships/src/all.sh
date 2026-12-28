for k in 0 1 2 3; do (for try in 1 2 3; do node render.js fin 1080 1920 3 0-1619/4+$k && break; done) >fin$k.log 2>&1 & done; wait; ls fin/*.jpg|wc -l; cat fin?.log
