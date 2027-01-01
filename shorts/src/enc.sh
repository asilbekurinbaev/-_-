# enc.sh N name
n=$1; ffmpeg -v error -y -framerate 30 -i fin$n/%04d.jpg -i snd$n.wav -c:v libx264 -preset slow -crf 17 -pix_fmt yuv420p -maxrate 24M -bufsize 40M -c:a aac -b:a 256k -shortest -movflags +faststart $2.mp4
ffprobe -v error -count_packets -show_entries stream=codec_name,width,height,nb_read_packets,duration -of csv=p=0 $2.mp4; ls -la $2.mp4
