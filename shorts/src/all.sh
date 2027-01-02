# all.sh N frames procs
n=$1;F=$2;P=${3:-4};mkdir -p fin$n; for((k=0;k<P;k++)); do (for try in 1 2 3; do node r$n/render.js fin$n 1080 1920 3 0-$((F-1))/$P+$k && break; done) >fin$n.$k.log 2>&1 & done; wait
