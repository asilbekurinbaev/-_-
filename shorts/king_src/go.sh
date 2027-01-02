o=$1;c=$2;shift 2;sed 's|^const NBT=60/142;let BT=NBT;const T0=.05,|const NBT=.59394;let BT=NBT;const T0=.02,|' core.js | cat - kit.js world.js dragon.js act.js film.js frame.js > f4.js
mkdir -p w; npx esbuild f4.js --bundle --outfile=w/bundle.js --log-level=warning || exit 1
sed "s#node_modules/@f#../node_modules/@f#g" page.html > w/page.html; cp render.js w/; rm -rf $o; fr=(); for b in "$@"; do fr+=($(python3 -c "print(round((.02+.59394*$b)*30))")); done
N=${N:-4};for((k=0;k<N;k++)); do l=(); for((i=k;i<${#fr[@]};i+=N)); do l+=(${fr[i]}); done; [ ${#l[@]} -gt 0 ] && V=$V timeout 110 node w/render.js $o ${W:-540} ${H:-960} ${SUB:-0} ${l[@]} 2>&1|cut -c1-600|head -8 & done; wait; montage $(ls $o/*.jpg) -tile ${c}x -geometry ${G:-300}x+3+3 $o.jpg
