# finish.sh dir last sound out : waits for all frames, joins, captions, encode
cd /tmp/claude-0/s/015346635774/scratchpad/$1; N=$(($2+1))
while [ $(ls full 2>/dev/null | grep -c jpg) -lt $N ]; do sleep 10; done; sleep 15
python3 ../trans.py full full capt tr cuts.json > tr.log 2>&1 && python3 ../cap.py full capt tr fin cuts.json 0 $2 > cap.log 2>&1
ls fin | wc -l
ffmpeg -v error -y -framerate 30 -i fin/%04d.jpg -i $3 -af volume=-1.2dB -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -maxrate 10.5M -bufsize 16M -c:a aac -b:a 256k -shortest -movflags +faststart $4
ffprobe -v error -count_packets -select_streams v -show_entries stream=nb_read_packets -of csv=p=0 $4; ls -la $4; tail -2 tr.log cap.log
