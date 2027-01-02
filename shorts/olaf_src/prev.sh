rm -rf pv; mkdir -p pv; for k in 0 1 2 3; do node w/render.js pv 252 448 0 $((k*9))-1943/36 & done; wait
