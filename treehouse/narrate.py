"""Mix a narration track over the finished soundtrack.
usage: narrate.py MUSIC.wav PICKS.json OUT.wav [plain|energy|trailer|cartoon]   (PICKS: [[start_s, max_len_s, "take.wav"], ...])
Trims each take, speeds it up a little only if it overruns its slot, evens out loudness, ducks everything else under it."""
import sys, json, subprocess, numpy as np
from scipy.io import wavfile
from scipy.signal import fftconvolve
SR = 48000
def conv(a, b, m): return np.maximum(fftconvolve(a, b, m), 0)
STYLE = sys.argv[4] if len(sys.argv) > 4 else 'plain'
PRE = dict(plain='', energy='', trailer=',rubberband=pitch=0.88:formant=shifted', cartoon=',rubberband=pitch=1.27:formant=shifted')[STYLE]
BASE = 'equalizer=f=250:t=q:w=1:g=-1.5,equalizer=f=3500:t=q:w=1:g=2,acompressor=threshold=-20dB:ratio=3:attack=8:release=120:makeup=1.6'
POST = dict(plain=BASE, cartoon=BASE+',treble=g=1.5:f=5000', energy=BASE+',treble=g=2.5:f=6000,aecho=1:1:55|110:.13|.07',
            trailer='bass=g=4:f=110,equalizer=f=300:t=q:w=1:g=-2,equalizer=f=3200:t=q:w=1:g=5,acompressor=threshold=-24dB:ratio=4:attack=5:release=140:makeup=2,aecho=1:1:70|145:.09|.05')[STYLE]
def load(f, af='anull', ch=1): return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-af', af, '-ac', str(ch), '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32).reshape(-1, ch).astype(float)
bed = load(sys.argv[1], ch=2); N = len(bed); vo = np.zeros(N)
def trim(x):
    e = np.sqrt(conv(x**2, np.ones(960)/960, 'same')); i = np.where(e > e.max()*.012)[0]
    return x[max(0, i[0]-3400):i[-1]+3800]
for t, room, f in json.load(open(sys.argv[2])):
    x = trim(load(f, 'highpass=f=75'+PRE)[:, 0]); r = len(x)/SR/room
    if r > 1:
        wavfile.write(sys.argv[3]+'_n.wav', SR, x.astype(np.float32)); x = load(sys.argv[3]+'_n.wav', f'atempo={r:.4f}')[:, 0]
    if r > 1.15: print('WARN fast', f, round(r, 2))
    e = np.sqrt(conv(x**2, np.ones(4800)/4800, 'same')); x = x*.13/np.sqrt((x[e > e.max()*.15]**2).mean())
    k = 480; x[:k] *= np.linspace(0, 1, k); x[-k*4:] *= np.linspace(1, 0, k*4)
    i = int(t*SR); x = x[:N-i]; vo[i:i+len(x)] += x; print(f'{t:6.2f}-{t+len(x)/SR:6.2f} x{max(r, 1):.2f} {f}')
def accents():
    """Trailer hits: booms on the hook and big reveals, whooshes into new chapters, one riser into the final shot."""
    from scipy.signal import butter, sosfilt
    rs = np.random.RandomState(5); out = np.zeros((N, 2))
    def put(x, t, g):
        i = int(t*SR); x = x[:N-i]; out[i:i+len(x)] += x[:, None]*g
    def sweep(d, rise):
        t = np.arange(int(d*SR))/SR/d; n = rs.randn(len(t)); y = np.zeros(len(t)); B = 24
        for b in range(B):
            f = 250*2**(b/B*4.6); y += sosfilt(butter(2, [f, f*1.2], 'band', fs=SR, output='sos'), n)*np.exp(-((t if rise else np.sin(np.pi*t))-b/B)**2*40)
        y *= t**2 if rise else np.sin(np.pi*t)**2
        return y/np.abs(y).max()
    def boom(d=1.6): t = np.arange(int(d*SR))/SR; return np.sin(2*np.pi*(42*t+9*(1-np.exp(-t*9))))*np.exp(-t*3.2)*np.minimum(1, t/.004)
    for t, g in ((.1, .4), (20.7, .34), (31.2, .28), (55.1, .5)): put(boom(), t, g)
    for t in (3.35, 15.1, 27.3, 44.1): put(sweep(.7, False), t, .13)
    put(sweep(2.4, True), 52.7, .16)
    return out
# gentle levelling + presence, then duck the bed ~12 dB with soft edges
wavfile.write(sys.argv[3]+'_v.wav', SR, vo.astype(np.float32)); vo = load(sys.argv[3]+'_v.wav', POST)[:N, 0]
vo = np.pad(vo, (0, N-len(vo))); on = (np.sqrt(conv(vo**2, np.ones(9600)/9600, 'same')) > .006).astype(float)
w = np.hanning(int(.45*SR)); on = conv(on, w/w.sum(), 'same'); mix = bed*(1-.76*on)[:, None]+vo[:, None]*1.15+(0 if STYLE in ('plain', 'cartoon') else accents())
mix = np.tanh(mix*1.1)/1.1; mix *= .89/np.abs(mix).max(); wavfile.write(sys.argv[3], SR, mix.astype(np.float32)); wavfile.write(sys.argv[3].replace('.wav', '_voice.wav'), SR, vo.astype(np.float32))
print('voice/bed under speech dB', round(20*np.log10(np.sqrt((vo[on > .9]**2).mean())/np.sqrt(((bed*(1-.76*on)[:, None]).mean(1)[on > .9]**2).mean())), 1))
