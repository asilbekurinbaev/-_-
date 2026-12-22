#!/bin/bash
# full vertical render: render.sh <NN> <source.mp4 with the narration>  -> out/dayNN.mp4 + out/dayNN_check.jpg
set -e; cd "$(dirname "$0")"; n=$1; src=$2; ep=day$n; F=out/f_$ep; mkdir -p $F
D=$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$src"); N=$(python3 -c "print(round($D*24))"); FO=$(python3 -c "print($D-.45)")
for k in 0 1 2 3; do node shot.js $ep $F 1080 1920 range 0 $N $k 4 & done; wait; echo "frames $(ls $F | wc -l)/$N"
ffmpeg -v error -y -framerate 24 -i $F/%04d.jpg -i "$src" -map 0:v -map 1:a -vf "ass=subs/$ep.ass,fade=t=in:d=0.3,fade=t=out:st=$FO:d=0.4" -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out/$ep.mp4
ffprobe -v error -show_entries stream=codec_name,width,height,duration,nb_frames:format=size -of csv=p=0 out/$ep.mp4
ffmpeg -v error -y -i out/$ep.mp4 -vf "fps=30/$D,scale=250:-2,tile=10x3" -frames:v 1 out/${ep}_check.jpg; rm -rf $F
