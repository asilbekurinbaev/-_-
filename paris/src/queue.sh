# renders chapters 2..7 one after another as soon as each one is marked ready (file ready$c)
while pgrep -f "full.sh 1" >/dev/null; do sleep 10; done
for c in 2 3 4 5 6 7; do while [ ! -f ready$c ]; do sleep 10; done; mkdir -p rb$c fin$c; [ -f rb$c/bundle.js ] || cp b$c/{bundle.js,page.html,render.js} rb$c/
for try in 1 2 3; do for k in 0 1 2; do (cd rb$c && node render.js ../fin$c 1600 900 1 0-1619/3+$k) > rb$c/r$k.log 2>&1 & done; wait; [ $(ls fin$c/*.jpg | wc -l) -ge 1620 ] && break; done; echo done $c; done
