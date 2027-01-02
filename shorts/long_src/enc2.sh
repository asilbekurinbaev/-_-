V="-c:v libx264 -preset medium -b:v 2330k -maxrate 6M -bufsize 12M -pix_fmt yuv420p"
ffmpeg -nostdin -v error -y -i out.mp4 $V -pass 1 -an -f null - && ffmpeg -nostdin -v error -y -i out.mp4 $V -pass 2 -c:a aac -b:a 160k -movflags +faststart lite.mp4 && ls -la lite.mp4
