#!/bin/bash
# render several episodes one after another: queue.sh <folder with the source videos> <NN...>
cd "$(dirname "$0")"; U=$1; shift; exec 9>out/lock; flock 9; for n in "$@"; do echo "== $n $(date +%T)"; bash render.sh $n "$(ls "$U"/*Day$n* | head -1)"; done; date +%T
