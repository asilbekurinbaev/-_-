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

## Fourth film: Wojtek, the soldier bear

`film_bear.py OUT all` renders it (54 s); `bear.py` builds the bear (smooth body, combed fur tufts, own rig). The music is an own composition: `music_bear.py out.wav` makes the track, the sound effects and `out.wav.kicks.json`. Picture and sound share one clock, `beats_bear.py`: 120 bpm at 24 fps, so a beat is exactly 12 frames. Cuts, steps, guns, explosions, captions and the screen kick all sit on it. Set `STORY=bear` for `titles.py` (`captions_bear.py`) and give it the track as fifth argument.
Final files (stored without sound): `wojtek_uz.mp4`, `wojtek_en.mp4`.

What is well documented: the cub from Iran (1942), the 22nd Artillery Supply Company, milk from a vodka bottle, wrestling, beer, enlistment as a private so that he could board the ship to Italy, Monte Cassino, the emblem of a bear with a shell, corporal, Edinburgh Zoo from 1947, death in 1963. What rests on the memories of soldiers and is partly disputed: how much he carried, that the crates were full and that he never dropped one, the tree. The film says "the men said" for that. The scenes themselves, for example the salute, are illustrations.
Sources: [Wikipedia](https://en.wikipedia.org/wiki/Wojtek_(bear)), [Time](https://time.com/4731787/wojtek-the-bear-history/), [Snopes](https://www.snopes.com/articles/464800/wojtek-the-bear-wwii-polish-soldier/), [Culture.pl](https://culture.pl/en/article/one-photo-one-story-wojtek-the-soldier-bear), [IPN](https://eng.ipn.gov.pl/en/news/9982,On-15-November-1947-Wojtek-the-bear-was-moved-from-the-Anders-Army-to-the-Edinbu.html).
