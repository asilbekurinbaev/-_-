# go.sh OUT COLS beats...   low quality test sheet
o=$1;c=$2;shift 2;[ -f vo.js ] || echo 'const VO=[];' > vo.js
cat core.js vo.js kit.js wkit.js act.js dragon.js world.js dir.js nums.js $(ls ch*.js | LC_ALL=C sort) frame.js > f4.js
mkdir -p w; npx esbuild f4.js --bundle --outfile=w/bundle.js --log-level=warning || exit 1
sed "s#node_modules/@f#../node_modules/@f#g" page.html > w/page.html; cp render.js w/; rm -rf $o; fr=($(python3 -c "import sys;print(*[round((.02+.59394*float(b))*30) for b in sys.argv[1:]])" "$@"))
N=4;for((k=0;k<N;k++)); do l=(); for((i=k;i<${#fr[@]};i+=N)); do l+=(${fr[i]}); done; [ ${#l[@]} -gt 0 ] && V=$V timeout 300 node w/render.js $o ${W:-640} ${H:-360} ${SUB:-0} ${l[@]} 2>&1|cut -c1-700|head -6 & done; wait; montage $(ls $o/*.jpg) -tile ${c}x -geometry ${G:-480}x+3+3 $o.jpg
