mkdir -p full; for p in 1 2 3; do for k in 0 1 2 3; do node w/render.js full 1080 1920 3 $k-1871/4 & done; wait; done; echo fulldone
