"""Score and sound design for the library film. Reuses the synth voices of treehouse/audio.py. usage: audio.py out.wav"""
import os, re
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'treehouse', 'audio.py')).read()
def sub(a, b):
    global src
    assert src.count(a) >= 1, a; src = src.replace(a, b)
src = re.sub(r'DUR = \[.*?\]; X', 'DUR = [4.2, 5.0, 6.0, 3.6, 3.0, 4.4, 4.4, 4.8, 4.0, 3.8, 4.0, 5.0, 5.0, 5.2, 5.2, 8.2]; X', src, count=1)
CUES = '''
def page(d=.38): t = tt(d); return filt(noise(d), 'high', 2200)*np.sin(np.pi*t/d)**2*(1+.8*np.sin(2*np.pi*19*t))
def bookthud():
    t = tt(.16); return np.sin(2*np.pi*rs.uniform(120, 170)*t)*np.exp(-t*34)*.8+filt(noise(.16), 'band', [400, 2600])*np.exp(-t*60)*.6
def hop(): t = tt(.12); return filt(noise(.12), 'low', 700)*np.exp(-t*38)
def saw(d=.55):
    t = tt(d); return filt(noise(d), 'band', [900, 4200])*np.sin(np.pi*t/d)**1.5*(.6+.4*np.sign(np.sin(2*np.pi*62*t)))
def creak(d=.8):
    t = tt(d); f = 240+120*np.sin(np.pi*t/d)+18*np.sin(2*np.pi*9*t); p = np.cumsum(f)/SR; return filt((2*(p % 1)-1)*(np.sin(2*np.pi*27*t) > -.3), 'band', [300, 2400])*np.sin(np.pi*t/d)
steps(0, 1.1, 4.0); steps(1, 1.15, 2.4, .26); put(fx, whoosh(2.2), ST[1]+2.4, .16)
for k in range(5): put(fx, hop(), ST[1]+1.7+k*.53, .10, .4)
put(fx, page(), ST[2]+.2, .16); put(fx, page(.3), ST[2]+.8, .10)
for k in range(30): put(fx, bell([784, 988, 1175, 1319, 1568, 1976][(k*5) % 6], .9), ST[2]+1.7+k*.095, .030+.0006*k, rs.uniform(-.7, .7))
for k in range(5): put(fx, page(.5), ST[2]+3.3+k*.35, .09, rs.uniform(-.7, .7)); put(fx, whoosh(.5), ST[2]+3.3+k*.35, .05)
steps(3, 1.0, 3.5); spread(3, .5, 3.2, 5, clack, .07, .2)
for k in range(6): put(fx, hop(), ST[3]+.3+k*.5, .10, .5)
put(fx, clack(), ST[4]+.95, .5); put(fx, thud(), ST[4]+.95, .4); spread(4, .25, 2.3, 13, clack, .28)
hits(5, 1.9, 4.4, .36, -.2); spread(5, .1, 1.9, 13, thud, .30); spread(5, 1.9, 4.0, 16, clack, .24)
for t in (.3, 1.0, 1.7): put(fx, saw(), ST[6]+t, .11, -.5)
hits(6, 1.9, 4.4, .32, .4); spread(6, .1, 4.1, 30, clack, .22)
hits(7, 1.9, 4.8, .30, -.4); spread(7, .1, 2.4, 16, clack, .25); spread(7, 2.1, 4.5, 18, clack, .15)
put(fx, whoosh(1.2), ST[8]+.5, .14); put(fx, thud(), ST[8]+1.78, .45); put(fx, clack(), ST[8]+1.80, .4); put(fx, bell(1568, .8), ST[8]+1.9, .05); put(fx, clack(), ST[8]+2.65, .25, .5)
put(fx, thud(), ST[9]+1.18, .45); put(fx, switch(), ST[9]+1.22, .5); put(fx, clack(), ST[9]+1.75, .35); put(fx, creak(), ST[9]+2.0, .10); put(fx, bell(2093, .9), ST[9]+2.6, .06)
hits(10, 1.9, 4.0, .30, .1); spread(10, .1, 3.5, 18, clack, .24)
spread(11, .15, 4.4, 40, bookthud, .20, .7); spread(11, .3, 4.3, 7, page, .06, .6)
for t in np.linspace(.3, 3.5, 9): put(fx, whoosh(.3), ST[12]+t-.2, .08); put(fx, thud(), ST[12]+t, .30, rs.uniform(-.4, .4)); put(fx, clack(), ST[12]+t, .10)
put(fx, switch(), ST[12]+2.8, .5); put(fx, bell(1175, 1.6), ST[12]+2.85, .07); put(fx, bell(1568, 1.6), ST[12]+3.0, .05)
for t in np.linspace(.3, 3.9, 11): put(fx, thud(), ST[13]+t, .24, rs.uniform(-.6, .3)); put(fx, clack(), ST[13]+t+.02, .10)
for k in range(6): put(fx, hop(), ST[13]+.3+k*.53, .11, -.4)
for k in range(12): put(fx, bell([784, 988, 1175, 1568, 1976][k % 5], 1.0), ST[13]+2.5+k*.18, .032, rs.uniform(-.6, .6))
for k in range(3): put(fx, hop(), ST[14]+.3+k*.53, .12, .3)
put(fx, page(.5), ST[14]+2.0, .15); put(fx, page(.45), ST[14]+4.4, .13)
for k in range(12): put(fx, bell([587, 784, 988, 1175, 1568][k % 5]*(1+(k > 7)), 1.3), ST[14]+.7+k*.26, .036, rs.uniform(-.6, .6)); put(fx, switch(), ST[14]+.7+k*.26, .10, rs.uniform(-.6, .6))
put(fx, page(.5), ST[15]+2.2, .08, -.4); put(fx, whoosh(3.5), ST[15]+.5, .09)
'''
a = src.index('# ---- cue sheet ----'); b = src.index('# ---- ambience ----'); src = src[:a]+CUES+src[b:]
sub('dusk = np.clip((T-ST[15])/3, 0, 1); inside = np.clip((T-ST[13])/.4, 0, 1)*np.clip((ST[15]-T)/.4, 0, 1)', 'dusk = np.clip((T-ST[14]-1)/3, 0, 1); inside = np.clip((T-ST[10])/.4, 0, 1)*np.clip((ST[13]-T)/.4, 0, 1)')
# music: slower, G major, soft kalimba lullaby
sub('BT = 60/88', 'BT = 60/74')
sub('CH = [(38, [62, 66, 69, 73]), (45, [61, 64, 69, 73]), (47, [62, 66, 71, 74]), (43, [62, 67, 71, 74])]; CH2 = [(43, [62, 67, 71, 74]), (45, [61, 64, 69, 76]), (42, [61, 66, 69, 73]), (47, [62, 66, 71, 74])]',
    'CH = [(43, [62, 67, 71, 74]), (40, [59, 64, 67, 71]), (36, [60, 64, 67, 71]), (38, [62, 66, 69, 72])]; CH2 = [(36, [60, 64, 67, 74]), (47, [62, 67, 71, 74]), (45, [60, 64, 69, 72]), (38, [62, 67, 69, 74])]')
sub('MEL = [[(0, 78), (1.5, 76), (2, 74)], [(0, 76), (1, 73), (2.5, 69)], [(0, 74), (1.5, 78), (2, 81), (3, 78)], [(0, 79), (1, 78), (2, 74)]]',
    'MEL = [[(0, 79), (1, 83), (2, 81)], [(0, 79), (1.5, 78), (2, 76)], [(0, 76), (1, 79), (2, 83), (3, 79)], [(0, 81), (1.5, 78), (2.5, 74)]]')
sub("(ro+7 if b % 2 else ro)", "(ro+7 if b % 2 else ro)"); sub('if 5 <= b < nb-3', 'if 5 <= b < nb-5')
sub('fx*(.052/rm(fx))', 'fx*(.042/rm(fx))')
exec(compile(src, 'audio', 'exec'))
