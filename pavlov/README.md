# Pavlov's House (Павлов уйи)

3D short film (9:16, 58 s) about the 58-day defence of Pavlov's House in Stalingrad and Kamoljon Turgunov.

- `human.py`, `props.py`, `world.py`, `mocap.py` build characters, weapons, sets and motion in Blender (`bpy` 5.3)
- `film.py OUT all` renders the 26 shots, `post.py` adds sky, smoke, fire and grading
- `music.py OUT.wav [TRACK.wav]` makes sound effects over a given 108 bpm music track (or its own score without one), `titles.py PNG uz|en OUT.mp4 OUT.wav` adds captions and encodes

Data used: MakeHuman / MPFB2 body assets (CC0), CMU motion capture, FluidR3 GM soundfont, Inter font (OFL).

Cut to 26 bars at 108 bpm: loud hook, quiet part, drop at 20 s, day counter, name reveal, walk-off.

Final files (`pavlov_uyi_uz.mp4`, `pavlovs_house_en.mp4`): `titles.py` output re-encoded with x264 two-pass at 6.3 Mbit/s.
They are stored here without sound, because the music track belongs to someone else.
The English version was made with the music track given to `titles.py` as a 5th argument: the screen jumps on its bass hits.

## Second film: Léo Major, Zwolle 1945

`film_leo.py OUT all` renders it with the same parts. Set `STORY=leo` for `music.py` (`sfx_leo.py`) and `titles.py` (`captions_leo.py`).
Final files (stored without sound for the same reason): `leo_major_uz.mp4`, `leo_major_en.mp4`. Both have the bass jump.
Sources differ on the number of prisoners (from ten to more than fifty) and on who set fire to the Gestapo building; the counter scenes are illustrative.

## Third film: Night Witches, Nadezhda Popova

`film_witch.py OUT all` renders it; `plane.py` holds the Po-2 biplane. `post.py` draws the searchlight beams and the spinning propellers. Set `STORY=witch` for `music.py` (`sfx_witch.py`) and `titles.py` (`captions_witch.py`).
Final files (stored without sound for the same reason): `night_witches_uz.mp4`, `night_witches_en.mp4`. Both have the bass jump.
The scenes are illustrative and the faces are not real likenesses. The crews flew without parachutes for most of the war, not all of it. The wording of the “Nadia, how did you do it?” line follows her 2010 remark, not an exact quotation.
Sources: [Popova](https://en.wikipedia.org/wiki/Nadezhda_Popova), [obituary](https://www.mishalov.com/popova-obit.html), [Night Witches](https://en.wikipedia.org/wiki/Night_Witches), [National WWII Museum](https://www.nationalww2museum.org/war/articles/night-witches-soviet-women-pilots-who-terrified-nazi-soldiers).
