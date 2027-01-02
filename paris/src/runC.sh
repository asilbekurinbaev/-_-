# W H SUB out beats
W=$1;H=$2;S=$3;o=$4;shift 4;rm -rf $o;for b in $@;do f=$(python3 -c "print(round((.105+.7109*$b)*30))");(cd bC;timeout 110 node render.js ../$o $W $H $S $f 2>&1|cut -c1-500|head -8)& done;wait
