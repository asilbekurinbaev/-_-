for k in 0 1 2; do (for a in 1 2 3; do node render.js fin 1080 1920 1 0-1535/3+$k && break; done) & done; wait; ls fin/*.jpg | wc -l
