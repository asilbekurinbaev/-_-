Hannibal, 217 BC: 51.2 s, 1080x1920, 30 fps, 84.375 BPM.
1. `npm i` then `npx esbuild film.js --bundle --outfile=bundle.js`
2. `bash all.sh` renders the frames to `fin/` (Playwright + Chromium)
3. `python3 music.py` (needs fluidsynth, FluidR3_GM.sf2, numpy, scipy, mido) writes `music.wav`
4. Join frames and music with ffmpeg.
