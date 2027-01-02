sed 's/^const vis=.*//' gen_head.js > /dev/null
cat gen_head.js world.js gen_mid.js shots.js frame.js > film.js
