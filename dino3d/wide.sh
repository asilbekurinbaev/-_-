#!/bin/bash
# 16:9 parts for the long video: wide.sh <folder with the source videos> <NN...>  -> out/wide/dayNN.mp4 (sound comes from out/final/dayNN.mp4)
cd "$(dirname "$0")"; U=$1; shift; mkdir -p out/wide; exec 9>out/lock
for n in "$@"; do until [ -s out/final/day$n.mp4 ]; do sleep 10; done; flock 9; echo "== $n $(date +%T)"
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$(ls "$U"/*Day$n* | head -1)"); N=$(python3 -c "print(round($D*24))"); FO=$(python3 -c "print($D-.45)"); F=out/w_day$n; mkdir -p $F
sed -E 's/^PlayResX:.*/PlayResX: 1920/;s/^PlayResY:.*/PlayResY: 1080/;s/^(Style: S,[^,]*,)[^,]*(.*),40,40,[0-9]+,1$/\154\2,220,220,56,1/;s/^(Style: D,.*),40,40,[0-9]+,1$/\1,40,40,60,1/;/^Dialogue: 0/s/\\N/ /g' subs/day$n.ass > $F.ass
for k in 0 1 2 3; do node shot.js day$n $F 1920 1080 range 0 $N $k 4 & done; wait; echo "frames $(ls $F | wc -l)/$N"
if [ "$(ls $F | wc -l)" = "$N" ]; then ffmpeg -v error -y -framerate 24 -i $F/%04d.jpg -i out/final/day$n.mp4 -filter_complex "[0:v]ass=$F.ass,fade=t=in:d=0.3,fade=t=out:st=$FO:d=0.4,setpts=PTS/1.25,fps=30[v]" -map "[v]" -map 1:a -c:v libx264 -preset medium -crf 21 -maxrate 6M -bufsize 12M -pix_fmt yuv420p -c:a aac -b:a 192k -ar 48000 -shortest out/wide/day$n.mp4 && ffmpeg -v error -y -i out/wide/day$n.mp4 -vf "fps=24/($D/1.25),scale=480:-2,tile=6x4" -frames:v 1 out/wide/day${n}.jpg && rm -rf $F; ls -la out/wide/day$n.mp4; fi; flock -u 9; done; date +%T
