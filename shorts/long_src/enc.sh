A="-af volume=-1.2dB,alimiter=limit=.84:level=false -c:a aac -b:a 256k -ar 48000 -pix_fmt yuv420p -movflags +faststart"
ffmpeg -nostdin -v error -y -framerate 30 -i full/%04d.jpg -i snd.wav -c:v libx264 -preset medium -crf 19 -maxrate 9M -bufsize 18M $A out.mp4 && ls -la out.mp4 && echo ENCDONE
