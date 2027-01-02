# go.sh N outdir cols beats...
n=$1;o=$2;c=$3;shift 3;mkdir -p w$n;cat core.js kit.js $([ $n = 2 ] && echo shipkit.js; [ $n = 3 ] && echo romkit.js; [ $n = 4 ] && echo greekkit.js) s$n.js frame.js > f$n.js; npx esbuild f$n.js --bundle --outfile=w$n/bundle.js --log-level=warning || exit 1
sed "s#node_modules/@f#../node_modules/@f#" page.html > w$n/page.html; cp render.js w$n/; rm -rf $o; fr=(); for b in "$@"; do fr+=($(python3 -c "print(round((.05+.7109*$b)*30))")); done
N=4;for((k=0;k<N;k++)); do l=(); for((i=k;i<${#fr[@]};i+=N)); do l+=(${fr[i]}); done; [ ${#l[@]} -gt 0 ] && timeout 110 node w$n/render.js $o ${W:-540} ${H:-960} ${SUB:-0} ${l[@]} 2>&1|cut -c1-700|head -12 & done; wait; montage $(ls $o/*.jpg) -tile ${c}x -geometry ${G:-300}x+3+3 $o.jpg
