"""Mix a narration track over the finished soundtrack.
usage: narrate.py MUSIC.wav PICKS.json OUT.wav   (PICKS: [[start_s, max_len_s, "take.wav"], ...])
Trims each take, speeds it up a little only if it overruns its slot, evens out loudness, ducks everything else under it."""
import sys, json, subprocess, numpy as np
from scipy.io import wavfile
SR = 48000
def load(f, af='anull', ch=1): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', af, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).astype(float)
bed = load(sys.argv[1], ch=2); N = len(bed); vo = np.zeros(N)
def trim(x):
    e = np.sqrt(np.convolve(x**2, np.ones(960)/960, 'same')); i = np.where(e > e.max()*.02)[0]
    return x[max(0, i[0]-1400):i[-1]+3800]
for t, room, f in json.load(open(sys.argv[2])):
    x = trim(load(f, 'highpass=f=75')[:, 0]); r = len(x)/SR/room
    if r > 1:
        wavfile.write('/tmp/_n.wav', SR, x.astype(np.float32)); x = load('/tmp/_n.wav', f'atempo={r:.4f}')[:, 0]
    if r > 1.15: print('WARN fast', f, round(r, 2))
    e = np.sqrt(np.convolve(x**2, np.ones(4800)/4800, 'same')); x = x*.13/np.sqrt((x[e > e.max()*.15]**2).mean())
    k = 480; x[:k] *= np.linspace(0, 1, k); x[-k*4:] *= np.linspace(1, 0, k*4)
    i = int(t*SR); x = x[:N-i]; vo[i:i+len(x)] += x; print(f'{t:6.2f}-{t+len(x)/SR:6.2f} x{max(r, 1):.2f} {f}')
# gentle levelling + presence, then duck the bed ~12 dB with soft edges
wavfile.write('/tmp/_v.wav', SR, vo.astype(np.float32)); vo = load('/tmp/_v.wav', 'equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3500:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=1.6')[:N, 0]
vo = np.pad(vo, (0, N-len(vo))); on = (np.sqrt(np.convolve(vo**2, np.ones(9600)/9600, 'same')) > .006).astype(float)
w = np.hanning(int(.45*SR)); on = np.convolve(on, w/w.sum(), 'same'); mix = bed*(1-.76*on)[:, None]+vo[:, None]*1.15
mix = np.tanh(mix*1.1)/1.1; mix *= .89/np.abs(mix).max(); wavfile.write(sys.argv[3], SR, mix.astype(np.float32)); wavfile.write(sys.argv[3].replace('.wav', '_voice.wav'), SR, vo.astype(np.float32))
print('voice/bed under speech dB', round(20*np.log10(np.sqrt((vo[on > .9]**2).mean())/np.sqrt(((bed*(1-.76*on)[:, None]).mean(1)[on > .9]**2).mean())), 1))
