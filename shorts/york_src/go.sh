# go.sh OUT COLS beats...
o=$1;c=$2;shift 2
cat core.js kit.js wkit.js act.js world.js dir.js iv.js $(ls ch*.js | LC_ALL=C sort) frame.js > f4.js
mkdir -p w; npx esbuild f4.js --bundle --outfile=w/bundle.js --log-level=warning || exit 1
sed "s#node_modules/@f#../node_modules/@f#g" page.html > w/page.html; cp render.js w/; rm -rf $o; fr=($(python3 -c "import sys;print(*[round(13*float(b)) for b in sys.argv[1:]])" "$@"))
N=4;for((k=0;k<N;k++)); do l=(); for((i=k;i<${#fr[@]};i+=N)); do l+=(${fr[i]}); done; [ ${#l[@]} -gt 0 ] && V=$V timeout 300 node w/render.js $o ${W:-360} ${H:-640} ${SUB:-0} ${l[@]} 2>&1|cut -c1-700|head -6 & done; wait; montage $(ls $o/*.jpg) -tile ${c}x -geometry ${G:-300}x+3+3 $o.jpg
