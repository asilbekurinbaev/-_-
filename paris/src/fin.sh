export NODE_PATH=$(npm root -g); node shots.js; convert av1.png -resize 800x800 -quality 95 avatar.jpg; convert banner.png -quality 94 banner.jpg; node av.js avatar.jpg
convert banner.jpg -crop 1546x423+507+508 +repage phone.jpg; convert \( banner.jpg -resize 1546x \) phone.jpg ac.png -append q.jpg; ls -la avatar.jpg banner.jpg
