#!/bin/bash
# usage: assemble.sh FRAMES_DIR AUDIO.wav OUT.mp4  — grade + glow + upscale, 0.3 s crossfades, loudness -14 LUFS
set -e; F=$1; A=$2; O=$3; D=(4.0 4.4 3.0 5.2 3.4 2.8 3.4 4.0 4.0 3.6 3.4 3.6 3.8 3.0 3.6 4.6 7.4); X=0.3
in=(); fc=""; n=${#D[@]}
for i in $(seq 1 $n); do in+=(-framerate 24 -i "$F/s$(printf %02d $i)_%04d.png"); fc+="[$((i-1))]settb=1/24,format=gbrp[v$i];"; done
off=0; last=v1
for i in $(seq 2 $n); do off=$(python3 -c "print(round($off+${D[$((i-2))]}-$X,3))"); fc+="[$last][v$i]xfade=transition=fade:duration=$X:offset=$off[x$i];"; last=x$i; done
END=$(python3 -c "print(round($off+${D[$((n-1))]},3))")
fc+="[$last]split[a][b];[b]curves=all='0/0 0.72/0 1/0.9',gblur=sigma=11[g];[a][g]blend=all_mode=screen:all_opacity=0.45,format=yuv444p,eq=saturation=1.16:contrast=1.03:gamma=1.05,scale=1080:1920:flags=lanczos,unsharp=5:5:0.55:5:5:0,fade=t=in:d=0.4,fade=t=out:st=$(python3 -c "print($END-0.7)"):d=0.7,format=yuv420p[v]"
ffmpeg -v error -y "${in[@]}" -i "$A" -filter_complex "$fc" -map "[v]" -map "$n:a" -af loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000 -c:v libx264 -preset ${PRESET:-medium} -crf ${CRF:-17} -profile:v high -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart -map_metadata -1 -t $END "$O"
