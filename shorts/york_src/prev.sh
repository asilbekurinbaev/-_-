rm -rf pv; mkdir -p pv; for k in 0 1 2 3; do node w/render.js pv 288 512 0 $((k*9))-1871/36 & done; wait
ls pv | wc -l
