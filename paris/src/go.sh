# go.sh CH OUT COLS beats...
c=$1; o=$2; n=$3; shift 3; bash build.sh $c || exit 1
a=($(python3 -c "import sys;print(*[max(0,min(1619,round((.105+.7109*float(b))*30+.3))) for b in sys.argv[1:]])" $@)); rm -rf $o; N=4
for((k=0;k<N;k++)); do l=(); for((i=k;i<${#a[@]};i+=N)); do l+=(${a[i]}); done; [ ${#l[@]} -gt 0 ] && (cd b$c && V=$V timeout 110 node render.js ../$o ${W:-640} ${H:-360} ${SUB:-0} ${l[@]} 2>&1|cut -c1-600|head -12) & done; wait
montage $(ls $o/*.jpg) -tile ${n}x -geometry ${G:-480}x+3+3 $o.jpg
