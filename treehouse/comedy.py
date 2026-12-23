"""comedy.py IN.wav TIMES.txt CAPTIONS.ass OUT.wav : cartoon sound gags timed to the narration (all synthesised)."""
import sys, re, numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt
SR, x = wavfile.read(sys.argv[1]); x = x.astype(float); N = len(x); rs = np.random.RandomState(3)
T = [tuple(map(float, l.split())) for l in open(sys.argv[2])]; tt = lambda d: np.arange(int(d*SR))/SR
def put(y, t, g):
    i = int(t*SR); y = y[:max(0, N-i)]; x[i:i+len(y)] += y[:, None]*g
ph = lambda f: 2*np.pi*np.cumsum(f)/SR
def pop(k=1.): t = tt(.07); return np.sin(ph(420*k+900*k*t/.07))*np.exp(-t*45)
def boing(): t = tt(.75); return np.sin(ph(190+70*np.sin(2*np.pi*(9-3*t)*t)+90*t))*np.exp(-t*4.5)
def ding(f=1568): t = tt(1.1); return sum(a*np.sin(2*np.pi*f*m*t)*np.exp(-t*d) for m, a, d in ((1, 1, 4), (2.76, .4, 8), (5.4, .15, 14)))
def wah():  # sad trombone
    out = []
    for f, d in ((233, .26), (220, .26), (208, .26), (196, .7)):
        t = tt(d); v = f*(1+.018*np.sin(2*np.pi*6*t)*(t > .15)); p = ph(v); y = sum(np.sin(p*h)/h**1.1 for h in range(1, 9))
        out.append(y*np.minimum(1, t/.03)*np.minimum(1, (d-t)/.05)*.4)
    return sosfilt(butter(2, 1500, 'low', fs=SR, output='sos'), np.concatenate(out))
def squeak(): t = tt(.11); return np.sin(ph(2300+1500*np.sin(np.pi*t/.11)))*np.sin(np.pi*t/.11)**2
def slide(a, b, d): t = tt(d); return np.sin(ph(a*(b/a)**(t/d)))*np.sin(np.pi*t/d)**.6
def flash(): t = tt(.5); return sosfilt(butter(2, [500, 5000], 'band', fs=SR, output='sos'), rs.randn(len(t)))*np.exp(-((t-.25)/.09)**2)
for l in open(sys.argv[3]):  # a tiny pop on each highlighted caption
    m = re.match(r'Dialogue: 0,0:(\d+):([\d.]+),[^,]+,H', l)
    if m: put(pop(1.2), int(m[1])*60+float(m[2]), .10)
end = lambda i: T[i-1][1]
put(flash(), 1.72, .5); put(ding(), .12, .10)
put(boing(), end(3)-.05, .20); put(slide(300, 1300, .45), 14.9, .08); put(wah(), end(6)-.05, .17)
put(boing(), end(8)-.1, .14); put(ding(1760), end(11)-.05, .16); put(slide(1500, 260, .75), end(12)-.55, .10)
put(ding(1318), end(15)-.1, .13); put(ding(1047), 52.0, .12)
for k in range(5): put(squeak(), end(17)+.05+.13*k+(.18 if k > 2 else 0), .13)
x = np.tanh(x*1.05)/1.05; x *= .89/np.abs(x).max(); wavfile.write(sys.argv[4], SR, x.astype(np.float32))
