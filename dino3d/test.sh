#!/bin/bash
# quick test shots: test.sh <episode> <t...>  -> out/<episode>.jpg
ep=$1; shift; T=("$@"); D=out/t_$ep; rm -rf $D; mkdir -p $D
for k in 0 1 2 3; do L=(); for i in ${!T[@]}; do [ $((i%4)) = $k ] && L+=(${T[$i]}); done; [ ${#L[@]} -gt 0 ] && timeout 170 node shot.js $ep $D ${W:-324} ${H:-576} ${L[@]} & done 2>/dev/null; wait
bash sheet.sh $D $PWD/out/$ep.jpg ${C:-9}
