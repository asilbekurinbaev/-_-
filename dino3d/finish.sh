#!/bin/bash
# delivery version: finish.sh <NN> <in.mp4> <folder with NNv.f32 NNr.f32> [speed] [effects gain]
# faster picture and voice, narration loud, separated music/effects quiet and ducked under the voice  -> out/final/dayNN.mp4
set -e; cd "$(dirname "$0")"; n=$1; i=$2; a=$3; k=${4:-1.25}; b=${5:-0.22}; o=out/final/day$n.mp4; mkdir -p out/final; R="-f f32le -ar 44100 -ac 2"
G="[0:a]atempo=$k,highpass=f=75,agate=threshold=0.006:ratio=3:range=0.1:attack=5:release=180,acompressor=threshold=-24dB:ratio=3:attack=8:release=150:makeup=3,asplit[v][s];[1:a]atempo=$k,acompressor=threshold=-26dB:ratio=6:attack=2:release=200,volume=$b[e];[e][s]sidechaincompress=threshold=0.03:ratio=4:attack=15:release=300[d];[v][d]amix=inputs=2:normalize=0"
m=$(ffmpeg -hide_banner -nostats $R -i $a/${n}v.f32 $R -i $a/${n}r.f32 -filter_complex "$G,loudnorm=I=-12:TP=-1:LRA=7:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')
gain=$(echo "$m" | python3 -c "import json,sys;print(round(-12-float(json.load(sys.stdin)['input_i']),2))")
ffmpeg -v error -y $R -i $a/${n}v.f32 $R -i $a/${n}r.f32 -i "$i" -filter_complex "$G,volume=${gain}dB,alimiter=limit=0.85:attack=3:release=60:level=false,aresample=48000[A];[2:v]setpts=PTS/$k,fps=30[V]" -map "[V]" -map "[A]" -c:v libx264 -preset fast -crf 20 -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart out/final/part$n.mp4
mv out/final/part$n.mp4 $o; echo "$o $(ffprobe -v error -show_entries format=duration,size -of csv=p=0 $o) $(ffmpeg -hide_banner -nostats -i $o -vn -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):' | tail -2 | tr '\n' ' ')"
