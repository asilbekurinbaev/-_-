# Pavlov's House (Павлов уйи)

3D short film (9:16, 55 s) about the 58-day defence of Pavlov's House in Stalingrad and Kamoljon Turgunov.

- `human.py`, `props.py`, `world.py`, `mocap.py` build characters, weapons, sets and motion in Blender (`bpy` 5.3)
- `film.py OUT all` renders the 26 shots, `post.py` adds sky, smoke, fire and grading
- `music.py OUT.wav` makes the score and sound effects, `titles.py PNG uz|en OUT.mp4 OUT.wav` adds captions and encodes

Data used: MakeHuman / MPFB2 body assets (CC0), CMU motion capture, FluidR3 GM soundfont, Inter font (OFL).

Final files (`pavlov_uyi_uz.mp4`, `pavlovs_house_en.mp4`): `titles.py` output re-encoded with x264 two-pass at 6.3 Mbit/s, audio passed through
`volume=-2.6dB,aresample=192000,alimiter=limit=0.63:attack=3:release=60:level=false,aresample=48000`.
