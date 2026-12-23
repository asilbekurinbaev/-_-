#!/bin/bash
# join the 16:9 parts into one video under the 400 MiB send limit: join.sh -> out/long.mp4
cd "$(dirname "$0")"; L=out/wide/list.txt; : > $L; for n in $(seq -w 1 15); do [ -s out/wide/day$n.mp4 ] || { echo "missing $n"; exit 1; }; echo "file 'day$n.mp4'" >> $L; done
ffmpeg -v error -y -f concat -safe 0 -i $L -c copy out/master.mp4
ffmpeg -v error -y -i out/master.mp4 -c:v libx264 -preset medium -b:v 4100k -maxrate 6500k -bufsize 13M -pix_fmt yuv420p -c:a copy -movflags +faststart out/longpart.mp4 && mv out/longpart.mp4 out/long.mp4
ls -la out/master.mp4 out/long.mp4
