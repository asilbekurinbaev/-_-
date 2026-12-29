bash build.sh || exit 1
npx esbuild film.js --bundle --outfile=bundle.js --log-level=warning || exit 1
o=$1; shift; c=$1; shift; rm -rf $o; N=${N:-4}; a=("$@"); for((k=0;k<N;k++)); do l=(); for((i=k;i<${#a[@]};i+=N)); do l+=(${a[i]}); done; [ ${#l[@]} -gt 0 ] && timeout 110 node render.js $o ${W:-540} ${H:-960} ${SUB:-0} ${l[@]} 2>&1|cut -c1-900|head -20 & done; wait; montage $(ls $o/*.jpg) -tile ${c}x -geometry ${G:-330}x+3+3 $o.jpg
