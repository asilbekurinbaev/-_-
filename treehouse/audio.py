"""Original score + sound design, fully synthesised. usage: audio.py out.wav"""
import sys, numpy as np
from scipy.signal import fftconvolve, butter, sosfilt
SR = 48000; rs = np.random.RandomState(5)
DUR = [4.0, 4.4, 3.0, 5.2, 3.4, 2.8, 3.4, 4.0, 4.0, 3.6, 3.4, 3.6, 3.8, 3.0, 3.6, 4.6, 7.4]; X = .3
ST = [sum(DUR[:i])-X*i for i in range(len(DUR))]; TOT = ST[-1]+DUR[-1]; N = int((TOT+.5)*SR)
fx = np.zeros((N, 2)); mus = np.zeros((N, 2)); amb = np.zeros((N, 2))
def filt(x, kind, f): return sosfilt(butter(2, np.array(f)/(SR/2), kind, output='sos'), x)
def put(buf, x, t, g=1., pan=0.):
    i = int(t*SR)
    if i >= N or i < 0: return
    x = x[:N-i]; buf[i:i+len(x), 0] += x*g*np.sqrt((1-pan)/2)*1.41; buf[i:i+len(x), 1] += x*g*np.sqrt((1+pan)/2)*1.41
def tt(d): return np.arange(int(d*SR))/SR
def noise(d): return rs.randn(int(d*SR))
# ---- sfx voices ----
def hammer():
    t = tt(.28); f = rs.uniform(.94, 1.07); x = sum(a*np.sin(2*np.pi*q*f*t)*np.exp(-t*k) for q, a, k in ((190, .9, 28), (430, .6, 38), (960, .35, 55), (2850, .22, 45), (4300, .10, 60)))
    return x+filt(noise(.28), 'high', 1500)*np.exp(-t*160)*.6
def clack():
    t = tt(.2); f = rs.uniform(.8, 1.35); x = sum(a*np.sin(2*np.pi*q*f*t)*np.exp(-t*k) for q, a, k in ((310, .7, 34), (690, .5, 45), (1240, .3, 60)))
    return x+filt(noise(.2), 'band', [700, 4000])*np.exp(-t*90)*.35
def thud():
    t = tt(.35); return np.sin(2*np.pi*(70+60*np.exp(-t*30))*t)*np.exp(-t*13)+filt(noise(.35), 'low', 500)*np.exp(-t*25)*1.2
def step(wood=False):
    t = tt(.16); return (filt(noise(.16), 'band', [250, 2600])*np.sin(np.pi*np.minimum(1, t/.16))**1.5*np.exp(-t*14))*.8+(np.sin(2*np.pi*95*t)*np.exp(-t*40)*.5)
def whoosh(d=.5):
    t = tt(d); return filt(noise(d), 'band', [350, 2400])*np.sin(np.pi*t/d)**2.5
def sheet():
    t = tt(.7); f = rs.uniform(.9, 1.1); x = sum(a*np.sin(2*np.pi*q*f*t+3*np.sin(2*np.pi*7*t)*np.exp(-t*4))*np.exp(-t*k) for q, a, k in ((240, .5, 9), (517, .4, 9), (893, .35, 11), (1610, .22, 14), (2730, .13, 18)))
    return x+filt(noise(.7), 'high', 2500)*np.exp(-t*22)*.4
def drill(d=.62):
    t = tt(d); e = np.minimum(1, t/.07)*np.minimum(1, (d-t)/.09); f = 95+75*np.minimum(1, t/.12)-22*np.maximum(0, t/d-.6); p = np.cumsum(f)/SR
    x = 2*((p*1) % 1)-1+.6*(2*((p*3.01) % 1)-1)+.5*np.sin(2*np.pi*p*11); return filt(x+.5*noise(d), 'band', [300, 5200])*e
def bell(f, d=1.4): t = tt(d); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*2.76*t)*np.exp(-t*6)+.2*np.sin(2*np.pi*f*5.4*t)*np.exp(-t*12))*np.exp(-t*4)
def switch(): t = tt(.05); return filt(noise(.05), 'high', 1800)*np.exp(-t*190)
def chirp():
    out = []; b = rs.uniform(2600, 4600)
    for _ in range(rs.randint(2, 6)):
        d = rs.uniform(.05, .13); t = tt(d); f = b*(1+rs.uniform(-.2, .25)*np.sin(np.pi*t/d*rs.uniform(.6, 2))); out += [np.sin(2*np.pi*np.cumsum(f)/SR)*np.sin(np.pi*t/d)**2, np.zeros(int(rs.uniform(.03, .09)*SR))]
    return np.concatenate(out)
def spread(i, a, b, n, fn, g, pan=.5):
    for t in np.linspace(a, b, n): put(fx, fn(), ST[i]+t+rs.uniform(-.03, .03), g*rs.uniform(.7, 1.1), rs.uniform(-pan, pan))
def hits(i, rate, d, g=.42, pan=0.):
    k = 0
    while (k+.61)/rate < d-.1: put(fx, hammer(), ST[i]+(k+.61)/rate, g*rs.uniform(.85, 1.1), pan); k += 1
def steps(i, v, d, g=.34, a=0):
    t = 0
    while t < d: put(fx, step(), ST[i]+a+t, g*rs.uniform(.8, 1.1), rs.uniform(-.1, .1)); t += .56/v
# ---- cue sheet ----
steps(0, 1.15, 3.9); steps(1, 1.15, 1.8, .26); put(fx, whoosh(1.6), ST[1]+1.6, .22)
for t in (.9, 1.8): put(fx, thud(), ST[2]+t*.95, .16)
put(fx, filt(noise(.35), 'high', 2500)*np.sin(np.pi*tt(.35)/.35)**2*(1+np.sin(2*np.pi*23*tt(.35))), ST[3]+.15, .10)
for k in range(26): put(fx, bell([1175, 1319, 1480, 1760, 1976, 2349][(k*5) % 6], .7), ST[3]+2.0+k*.095, .035+.0006*k, rs.uniform(-.7, .7))
steps(4, 1.0, 3.3); spread(4, .5, 3.0, 5, clack, .07, .2)
put(fx, clack(), ST[5]+.95, .55); put(fx, thud(), ST[5]+.95, .4); spread(5, .25, 1.75, 11, clack, .30); spread(5, 1.75, 2.3, 3, sheet, .10)
hits(6, 1.7, 3.4, .36, -.4); spread(6, .3, 3.0, 11, thud, .34); spread(6, .3, 3.0, 9, clack, .2)
hits(7, 1.9, 4.0, .40, -.15); spread(7, .1, 3.8, 24, clack, .24)
hits(8, 1.9, 4.0, .34, .3); spread(8, .1, 3.8, 32, clack, .23)
hits(9, 1.9, 3.6, .32, -.3); spread(9, .1, 3.4, 24, clack, .25)
put(fx, whoosh(1.1), ST[10]+.5, .16); put(fx, thud(), ST[10]+1.62, .45); put(fx, clack(), ST[10]+1.64, .45)
for t in (2.1, 2.4, 2.7): put(fx, clack(), ST[10]+t, .35, rs.uniform(-.5, .5)); put(fx, bell(2093, .4), ST[10]+t, .03)
put(fx, thud(), ST[11]+1.08, .5); put(fx, switch(), ST[11]+1.12, .5); spread(11, 1.0, 3.3, 18, clack, .22)
k = 0
while k/1.1 < 3.6: put(fx, drill(), ST[12]+k/1.1, .20, .1); k += 1
spread(12, .1, 3.4, 11, sheet, .13)
for j, t in enumerate(np.linspace(.35, 2.6, 6)): put(fx, whoosh(.3), ST[13]+t-.2, .12); put(fx, thud(), ST[13]+t, .36); put(fx, clack(), ST[13]+t, .12)
for j, t in enumerate(np.linspace(.25, 2.1, 5)): put(fx, whoosh(.3), ST[14]+t-.2, .12); put(fx, thud(), ST[14]+t, .36)
put(fx, switch(), ST[15]+.9, .5); put(fx, clack(), ST[15]+.92, .2)
for k in range(13): put(fx, bell([587, 740, 880, 1175, 1480][k % 5]*(1+(k > 7)), 1.2), ST[15]+1.3+k*.21, .05, rs.uniform(-.6, .6)); put(fx, switch(), ST[15]+1.3+k*.21, .16, rs.uniform(-.6, .6))
put(fx, whoosh(3.0), ST[16]+.6, .13)
# ---- ambience ----
T = np.arange(N)/SR; dusk = np.clip((T-ST[15])/3, 0, 1); inside = np.clip((T-ST[13])/.4, 0, 1)*np.clip((ST[15]-T)/.4, 0, 1)
for c in (0, 1): amb[:, c] += filt(rs.randn(N), 'band', [180, 1500])*(.020+.010*np.sin(2*np.pi*.11*T+c))*(1-.6*inside)
t = .3
while t < TOT-1:
    g = (1-dusk[int(t*SR)])*(1-.75*inside[int(t*SR)])
    if g > .1: put(amb, chirp(), t, .045*g*rs.uniform(.4, 1.2), rs.uniform(-.9, .9))
    t += rs.uniform(.25, 1.0)
cr = np.sin(2*np.pi*4300*T)*(np.sin(2*np.pi*31*T) > 0)*((T*1.7) % 1 < .42); cr2 = np.sin(2*np.pi*3850*T)*(np.sin(2*np.pi*27*T) > 0)*((T*1.3+.4) % 1 < .38); amb[:, 0] += cr*.010*dusk+cr2*.004*dusk; amb[:, 1] += cr2*.010*dusk+cr*.004*dusk
# ---- music: 88 bpm, D major, plucked guitar + pad + bass + kalimba, soft shaker ----
BT = 60/88; BAR = 4*BT; mf = lambda m: 440*2**((m-69)/12)
def pluck(m, d=1.9, br=.5):
    n = int(SR/mf(m)); L = int(d*SR); e = np.zeros(L); b = rs.uniform(-1, 1, n); e[:n] = filt(b, 'low', 1800+3500*br)
    from scipy.signal import lfilter
    a = np.zeros(n+2); a[0] = 1; a[n] = -.4975; a[n+1] = -.4975; y = lfilter([1], a, e); return y*np.minimum(1, (L-np.arange(L))/2400)
def pad(ms, d):
    t = tt(d); x = 0
    for m in ms:
        for dt in (-.0025, .0025): x = x+np.sin(2*np.pi*mf(m)*(1+dt)*t)+.25*np.sin(4*np.pi*mf(m)*(1-dt)*t)
    return x*np.minimum(1, t/.9)*np.minimum(1, (d-t)/.9)/len(ms)
def kal(m): t = tt(1.3); f = mf(m); return (np.sin(2*np.pi*f*t)*np.exp(-t*4.5)+.25*np.sin(2*np.pi*f*3*t)*np.exp(-t*14))*np.minimum(1, t/.003)
CH = [(38, [62, 66, 69, 73]), (45, [61, 64, 69, 73]), (47, [62, 66, 71, 74]), (43, [62, 67, 71, 74])]; CH2 = [(43, [62, 67, 71, 74]), (45, [61, 64, 69, 76]), (42, [61, 66, 69, 73]), (47, [62, 66, 71, 74])]
MEL = [[(0, 78), (1.5, 76), (2, 74)], [(0, 76), (1, 73), (2.5, 69)], [(0, 74), (1.5, 78), (2, 81), (3, 78)], [(0, 79), (1, 78), (2, 74)]]
nb = int(np.ceil(TOT/BAR))
for b in range(nb):
    s = b*BAR; ro, ch = (CH2 if (b//4) % 3 == 2 else CH)[b % 4]; last = b >= nb-2
    if b == nb-1: ro, ch = CH[0]
    put(mus, pad([ro+12]+[c-12 for c in ch[:3]], BAR+.9), s, .055)
    for k, q in enumerate((0, 2, 1, 3, 2, 1, 3, 2)):
        if b == nb-1 and k > 3: break
        put(mus, pluck(ch[q]-(12 if k == 0 else 0), br=.35+.2*(k % 2 == 0)), s+k*BT/2+rs.uniform(0, .012), .20 if k % 4 == 0 else .145, -.25+.12*(k % 4))
    if b >= 2:
        t = tt(BT*1.9); put(mus, np.sin(2*np.pi*mf(ro)*t)*np.exp(-t*1.6)*np.minimum(1, t/.01), s, .17)
        if not last: put(mus, np.sin(2*np.pi*mf(ro+7 if b % 2 else ro)*t)*np.exp(-t*1.8)*np.minimum(1, t/.01), s+2.5*BT, .11)
    if b >= 3 and not last:
        for q, m in MEL[b % 4]: put(mus, kal(m+(0 if b % 8 < 4 else -5 if False else 0)), s+q*BT, .085, .3)
    if 5 <= b < nb-3:
        for k in range(8): t = tt(.07); put(mus, filt(noise(.07), 'high', 5500)*np.exp(-t*60), s+k*BT/2, .035 if k % 2 else .018, .4)
def verb(x, d, w):
    t = tt(d); out = x.copy()
    for c in (0, 1): out[:, c] += w*fftconvolve(x[:, c], rs.randn(len(t))*np.exp(-t*5/d)*np.minimum(1, t/.01))[:N]*.035
    return out
mus = verb(mus, 1.9, 1.0); fx = verb(fx, .9, .6)
env = np.sqrt(np.convolve(np.abs(fx).max(1)[::480], np.ones(25)/25, 'same')); duck = 1-.28*np.clip(np.interp(np.arange(N), np.arange(len(env))*480, env)*1.6, 0, 1)
fade = np.minimum(1, T/.4)*np.clip((TOT-T)/1.8, 0, 1)
rm = lambda x: np.sqrt((x**2).mean())
mix = (mus*duck[:, None]*(.075/rm(mus))+fx*(.052/rm(fx))+amb*(.013/rm(amb)))*fade[:, None]; mix = np.tanh(mix*1.25)/1.25; mix = mix[:int(TOT*SR)]; mix *= .89/np.abs(mix).max()
import wave
w = wave.open(sys.argv[1], 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix*32767).astype('<i2').tobytes()); w.close(); print('dur', TOT, 'bars', nb, 'rms fx/mus', rm(fx), rm(mus))
