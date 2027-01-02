# same film, plain cuts
cd /tmp/claude-0/s/015346635774/scratchpad/$1; rm -rf fin0 tr00; mkdir tr00
P=2 python3 ../cap.py full capt tr00 fin0 cuts.json 0 $2; ls fin0|wc -l
ffmpeg -v error -y -framerate 30 -i fin0/%04d.jpg -i $3 -af volume=-1.2dB -c:v libx264 -preset medium -crf 20 -pix_fmt yuv420p -maxrate 10.5M -bufsize 16M -c:a aac -b:a 256k -shortest -movflags +faststart clean.mp4
