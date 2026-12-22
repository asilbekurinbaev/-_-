#!/bin/bash
# contact sheet of test shots: sheet.sh <dir> <out.jpg> [cols]
cd "$1"; L=($(ls s*.jpg | sort -V)); C=${3:-9}; ffmpeg -v error -y $(printf -- '-i %s ' "${L[@]}") -filter_complex "$(for i in ${!L[@]}; do echo -n "[$i]"; done)xstack=inputs=${#L[@]}:fill=black:layout=$(for i in ${!L[@]}; do x=0; y=0; for((j=0;j<i%C;j++)); do x="$x+w0"; done; for((j=0;j<i/C;j++)); do y="$y+h0"; done; echo -n "${x}_${y}|"; done | sed 's/|$//')" -frames:v 1 -q:v 3 "$2"
