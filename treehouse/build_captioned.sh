set -e; N=$(dirname $0)
v/bin/python $N/narrate.py a.wav work/picks.json work/nar0.wav plain | tee work/nar.log
grep -oE "^ *[0-9.]+- *[0-9.]+" work/nar.log | tr '-' ' ' > work/times.txt
sed "s/'v4'/'v6'/; s/lines4/lines5/" v4/subs.py > work/subs.py; v/bin/python work/subs.py work/picks.json work/times.txt work/subs.ass
v/bin/python $N/comedy.py work/nar0.wav work/times.txt work/subs.ass work/nar.wav
Z="1+0.13*(between(t,9.1,10.5)+between(t,19.55,20.95)+between(t,36.15,37.75)+between(t,40.0,41.2)+between(t,49.55,50.7)+between(t,59.6,62.5))"
OUT=${1:-Treehouse_final.mp4}
ffmpeg -v error -y -i treehouse_short.mp4 -ss 58.6 -t 1.9 -i treehouse_short.mp4 -i work/nar.wav -filter_complex "[1:v]setpts=PTS-STARTPTS[t];[0:v][t]overlay=enable='lt(t,1.88)':eof_action=pass,scale=w='trunc(1080*($Z)/2)*2':h='trunc(1920*($Z)/2)*2':eval=frame:flags=bicubic,crop=1080:1920:'(iw-1080)/2':'(ih-1920)*0.55',drawbox=c=white@0.75:t=fill:enable='between(t,1.84,1.93)',drawbox=c=white@0.35:t=fill:enable='between(t,1.93,2.02)',ass=work/subs.ass:fontsdir=v4,format=yuv420p[v]" -map "[v]" -map 2:a -c:v libx264 -preset fast -crf 22 -maxrate 14M -bufsize 28M -af loudnorm=I=-14:TP=-1.2:LRA=9,aresample=48000 -c:a aac -b:a 256k -movflags +faststart -map_metadata -1 $OUT
ffprobe -v error -show_entries stream=codec_name,width,height,nb_frames,duration -of csv $OUT; ls -la $OUT
ffmpeg -hide_banner -i $OUT -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^ +(I|Peak):"
ffmpeg -v error -y -i $OUT -vf "select='eq(n,0)+eq(n,30)+eq(n,46)+eq(n,60)+eq(n,230)+eq(n,480)+eq(n,880)+eq(n,970)+eq(n,1200)+eq(n,1455)',scale=300:-2,tile=5x2" -fps_mode vfr -frames:v 1 work/sheet.png
HF_HUB_OFFLINE=1 asr/bin/python asr.py $OUT 2>/dev/null | grep -v "^  "
