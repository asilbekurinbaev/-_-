# full.sh CH : render one chapter (resumable), encode it with its sound
c=$1; [ -f b$c/bundle.js ] || bash build.sh $c; mkdir -p fin$c
for try in 1 2 3; do for k in 0 1 2; do (cd b$c && node render.js ../fin$c 1600 900 1 0-1619/3+$k) > b$c/r$k.log 2>&1 & done; wait; [ $(ls fin$c/*.jpg | wc -l) -ge 1620 ] && break; done
bash enc.sh $c
