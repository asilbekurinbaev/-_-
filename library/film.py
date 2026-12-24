"""The Little Library: shots and rendering.
usage: python film.py OUTDIR PCT SAMPLES still shot:frac,...   |   python film.py OUTDIR PCT SAMPLES anim shot[,shot]"""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from build import *
import rig
setup_world(); C = Char(); rig.C = C
HAMMER = group([cyl((0, 0, -.09), .014, .33, WOODL), box((0, -.02, .24), (.04, .13, .045), STEEL)]); rig.HAMMER = HAMMER
CARRY = group([box((0, 0, i*.055), (2.5, .2, .045), WOODL if i % 2 else WOOD) for i in range(3)]); PLANK = group([box((0, 0, 0), (1.9, .2, .05), WOODL)])
STACK = group([obj('b', book(.055+.01*(i % 2), (.29, .27, .31, .26, .29)[i], .2, (0, 3, 2, 1, 4)[i], 1), None, T_(-.14, 0, .03+.062*i) @ M.Rotation((.1, -.12, .05, .2, -.06)[i], 4, 'Z') @ M.Rotation(math.pi/2, 4, 'Y')) for i in range(5)])
ONE = group([obj('b', book(.05, .28, .2, 7, 1), None, T_(0, 0, -.1))])
READ = group([obj('ob', openbook(.95, 0))])
SK = [box((0, 0, 0), (.46, .36, .012), WOODD, bev=.003), box((0, 0, .008), (.42, .33, .005), PAGE, bev=.001)]
for a, b in [((-.12, -.11), (.12, -.11)), ((-.12, -.11), (-.12, .03)), ((.12, -.11), (.12, .03)), ((-.16, .0), (0, .13)), ((.16, .0), (0, .13)), ((.03, -.11), (.03, 0)), ((.08, -.11), (.08, 0)), ((.03, 0), (.08, 0))]: SK.append(beam((*a, .012), (*b, .012), .007, .002, BOOKC[6], .0004))
SK.append(obj('r', ring(.028, .037, .003, BOOKC[0], 20), None, T_(-.05, -.035, .012) @ M.Rotation(math.pi/2, 4, 'X'))); SKETCH = group(SK)
TB = group([box((0, 0, .13), (.5, .24, .22), RED, bev=.02), box((0, 0, .26), (.52, .26, .05), RED, bev=.015), beam((-.13, 0, .34), (.13, 0, .34), .03, .03, BLACK), beam((-.13, 0, .26), (-.13, 0, .34), .02, .02, BLACK), beam((.13, 0, .26), (.13, 0, .34), .02, .02, BLACK)]); TB.mw = T_(-1.75, -8.5, .02) @ M.Rotation(.4, 4, 'Z')
PILE = []
for i in range(14): PILE.append((box((-3.8+.21*(i % 5), -7.6, .05+.06*(i//5)), (2.6, .19, .05), WOODL if i % 3 else WOOD, M.Rotation(math.pi/2+R.uniform(-.03, .03), 3, 'Z')), i*.045))
for i in range(6): PILE.append((obj('lg', lathe([(.11, -.9), (.12, 0), (.105, .9)], 14), BARK2, T_(-5.05+.24*(i % 3)+.12*(i//3), -7.6, .12+.2*(i//3)) @ M.Rotation(math.pi/2, 4, 'X'), True), .4+.06*i))
PILE = [(o, o.matrix_world.copy(), d) for o, d in PILE]
# rabbit
FUR = mat('fur', (.52, .36, .22), .9, kind='n', col2=(.38, .25, .15), scale=14, bump=0); FURL = mat('furl', (.86, .76, .62), .9); PINK = mat('pink', (.75, .32, .30), .6)
def sb(c, rx, ry, rz, mt, rot=0): return obj('rb', ball(rx, ry, rz, 18), mt, T_(*c) @ M.Rotation(rot, 4, 'X'), True)
_rp = [sb((0, .05, .13), .10, .15, .12, FUR, .2), sb((0, -.10, .25), .075, .085, .075, FUR), sb((0, -.155, .23), .04, .04, .035, FURL), sb((0, -.196, .245), .012, .01, .01, PINK), sb((0, .20, .13), .045, .045, .045, FURL), sb((0, -.05, .11), .07, .09, .09, FURL)]
for s in (-1, 1): _rp += [sb((s*.035, -.065, .385), .022, .014, .095, FUR, -.15), sb((s*.035, -.077, .385), .013, .008, .075, PINK, -.15), sb((s*.058, -.145, .27), .015, .012, .018, PUP), sb((s*.062, -.156, .277), .004, .004, .004, GLINT), sb((s*.05, -.10, .025), .025, .05, .025, FUR), sb((s*.075, .08, .05), .04, .09, .05, FUR)]
RAB = group(_rp)
def rabbit(p, yaw, hop=0): vis(RAB, True); RAB.mw = T_(p[0], p[1], p[2]+.16*abs(math.sin(hop*math.pi))) @ M.Rotation(yaw, 4, 'Z') @ M.Rotation(-.25*math.cos(hop*math.pi)*(abs(math.sin(hop*math.pi)) > .02), 4, 'X') @ M.Scale(1.15, 4)
# glowing plan of the library
HO = []; HOLO.node_tree.nodes['E'].inputs[0].default_value = (1, .36, .04, 1)
def hol(a, b): HO.append((beam(a, b, .055, .055, HOLO, .001), beam_mw(a, b)))
def loop(ps): [hol(ps[i], ps[(i+1) % len(ps)]) for i in range(len(ps))]
loop([(-2.4, YP, F), (2.4, YP, F), (2.4, Y1, F), (-2.4, Y1, F)])
for i in range(5): hol((-2.4, YP+.24*i, F), (2.4, YP+.24*i, F))
_t = F+WH; _r = F+RIDGE
for y in (Y1, Y0):
    for x in (-X0, X0): hol((x, y, F), (x, y, _t))
    hol((-X0, y, _t), (X0, y, _t))
for x in (-X0, X0): hol((x, YP+.12, F), (x, YP+.12, _t)); hol((x, YP, _t), (x, Y1, _t))
for i in range(5): z = F+.45*(i+.5); hol((-X0, Y0, z), (-1.8, Y0, z)); hol((1.45, Y0, z), (X0, Y0, z))
loop([(DX[0], Y0, F), (DX[1], Y0, F), (DX[1], Y0, F+2.02), (DX[0], Y0, F+2.02)])
loop([(RW[0]+RW[2]*math.cos(a), Y0, RW[1]+RW[2]*math.sin(a)) for a in np.linspace(0, 2*math.pi, 17)[:-1]])
for a in (.785, 2.356): hol((RW[0]+RW[2]*math.cos(a), Y0, RW[1]+RW[2]*math.sin(a)), (RW[0]-RW[2]*math.cos(a), Y0, RW[1]-RW[2]*math.sin(a)))
_e = F+WH-.65*RIDGE/RIDGE*(RIDGE-WH)/X0
for y in np.linspace(YP-.1, Y1+.3, 6):
    for s in (-1, 1): hol((s*2.95, y, _e), (0, y, _r))
for x, z in ((0, _r), (-2.95, _e), (2.95, _e)): hol((x, YP-.1, z), (x, Y1+.3, z))
loop([(-.3, YP-.12, _t+.45), (0, YP-.12, _t+.38), (.3, YP-.12, _t+.45), (.3, YP-.12, _t+.68), (0, YP-.12, _t+.6), (-.3, YP-.12, _t+.68)]); hol((0, YP-.12, _t+.38), (0, YP-.12, _t+.6))
FLY = [(obj('fb', openbook(1.0, i)), i) for i in range(5)]
MATS['bulb'].node_tree.nodes['E'].inputs[0].default_value = (1, .45, .12, 1)
FOOTG, OUTG, PILEG = bpy.data.objects['grass_0'], bpy.data.objects['grass_1'], bpy.data.objects['grass_2']
ENV['day'] = ((1, .84, .58), 6.6, (-.6, -.85, .75), (.95, .88, .72), (.42, .60, .90), 1.7, (.74, .78, .48), .35)
ENV['golden'] = ((1, .62, .30), 6.6, (-.8, -.75, .42), (1, .70, .40), (.50, .50, .70), 2.0, (.92, .64, .36), .35)
ENV['dusk'] = ((1, .46, .20), 3.2, (-.8, -.62, .30), (1, .46, .18), (.26, .20, .46), 1.7, (.66, .36, .28), .45)
FILL.mw = T_(0, -1.0, F+3.0); FILL.data.size = 3.4; FILL.data.size_y = 2.6

ORDER = ['base', 'floor', 'walls', 'front', 'roof', 'shingle', 'window', 'door', 'shelf', 'books', 'furn', 'out', 'lights']
def built(upto, **p):
    for i, s in enumerate(ORDER): stage(s, p.get(s, 1 if i < upto else 0))
    PILEG.hid = False; FOOTG.hid = upto > 0; OUTG.hid = upto > 11 or p.get('out', 0) > .1
    if upto >= 11: L = PIECES['door'][0]; L[0].mw = L[1] @ M.Rotation(1.15, 4, 'Z')
def lamps(k, inside=0):
    for l, pw, od, o in LAMPS: l.energy = pw*ss(k, od, od+.2); o.hid = l.energy < .01
    for l, pw, od, o in INLAMP: l.energy = pw*inside; o.hid = inside < .01
    setv(MATS['bulb'].node_tree.nodes['E'].inputs[1], 0.5+3.0*max(k, inside)); setv(GLASSGLOW.inputs[1], .03*inside if k > 0 else 0)
def reset():
    for p in (HAMMER, CARRY, PLANK, STACK, ONE, READ, SKETCH, TB, RAB): vis(p, False)
    for o in [q[0] for q in PILE+HO+FLY]+SPK+RAYS+[w for b in BIRD for w in b]: o.hid = True
    fill.energy = 0; FILL.hid = True; C.show(True); lamps(0, 0)
def pile(q):
    PILEG.hid = q > .3
    for o, m, d in PILE: e = cl((q-d)/.16); o.hid = e <= 0; o.mw = T_(0, 0, 1.6*(1-e*e)+.05*math.sin(math.pi*cl((q-d-.16)/.08))) @ m
def birds(t, c):
    for i, b in enumerate(BIRD):
        p = V(c)+V((t*2.4-i*1.1, i*1.3, .7*math.sin(i*2.1)-abs(i-2)*.4)); f = .5*math.sin(t*9+i)
        for s, w in zip((-1, 1), b): w.hid = False; w.mw = M.Translation(p) @ M.Rotation(-math.pi/2, 4, 'Z') @ M.Rotation(-s*f, 4, 'Y')
REST = dict(L=(.25, -.03, .0), R=(-.25, -.03, .0))
sin = math.sin

def s01(t, T, u):    # a walk through the forest
    env('morning'); built(0); d = 1.1*t; y = -27+d; x = pathx(y); C.walk((x, y, gh(x, y)+.03), face((x, y), (pathx(y+.5), y+.5)), d, t, look=(.5*sin(t*1.0+.4), -.10-.12*ss(u, .5, 1)))
    cam_at((x-lerp(2.6, 1.0, ss(u)), y+lerp(3.0, 4.2, u), lerp(.55, 1.35, u)), (x, y, lerp(1.05, 1.22, u)), 44); motes((x, y, 1.5), t); rays((x+1, y-5, -1))
def s02(t, T, u):    # the clearing opens up
    env('morning'); built(0); d = min(2.9, 1.15*t); y = -13.4+d; x = pathx(y); g = gh(x, y)+.03
    if d < 2.9: C.walk((x, y, g), math.pi, d, t, look=(.3*sin(t*1.6), -.1))
    else: e = ss(t, 2.52, 3.3); C.pose((x, y, g), math.pi, hip=-.01, hands=dict(L=mv(REST['L'], (.46, -.18, .28), e), R=mv(REST['R'], (-.46, -.18, .28), e)), look=(.35*sin((t-2.5)*1.5), -.15), lean=-.05*e, t=t)
    k = ss(u, .05, .95); cam_at(mv((.7, -17.0, 1.0), (.2, -18.6, 3.6), k), mv((-.35, -12.6, 1.35), (.3, -3, 2.0), k), lerp(46, 52, k)); motes((0, -8, 2), t); rays((0, -1, 0), 1.6, 17)
    rabbit((2.6-.8*max(0, t-1.5), -6.5+.1*t, .0), -math.pi/2, max(0, t-1.5)*1.9)
def s03(t, T, u):    # imagining it
    env('morning'); built(0); C.pose((1.5, -10.4, .02), math.pi-.1, hip=-.01, hands=dict(L=(.22, -.36, .16), R=(-.22, -.36, .16)), look=(0, lerp(.42, -.12, ss(u, .28, .42))), t=t)
    vis(SKETCH, True); SKETCH.mw = C.chest.mw @ T_(0, -.42, .17) @ M.Rotation(math.pi, 4, 'Z') @ M.Rotation(.55, 4, 'X')
    k = ss(u, .16, .55); cam_at(mv((.72, -11.45, 2.35), (-.2, -17.3, 2.9), k), mv((1.52, -10.0, 1.2), (.55, -2, 1.75), k), lerp(46, 50, k)); n = len(HO); q = ss(u, .28, .72)
    for i, (o, m) in enumerate(HO):
        v = cl(q*n*1.12-i); o.hid = v <= 0
        if v > 0: o.mw = m @ M.Diagonal((max(.01, v), 1, 1, 1))
    for o, i in FLY:   # books drifting toward the glowing house
        e = ss(u, .55+.05*i, .75+.05*i); o.hid = e <= 0; a = t*.8+i*1.26; o.mw = T_(2.9*math.cos(a), -2.4+1.6*sin(a), 2.1+.5*sin(a*1.3+i)+.25*i) @ M.Rotation(a+1.57, 4, 'Z') @ M.Rotation(.45+.2*sin(t*3+i), 4, 'X') @ M.Scale(max(.02, e*2.2), 4)
    setv(HOLO.node_tree.nodes['E'].inputs[1], 1.25+.2*sin(t*7)); motes((0, -8, 2), t)
def s04(t, T, u):    # carrying timber
    env('day'); built(0); d = 1.0*t; y = -18.5+d; x = pathx(y); g = gh(x, y)+.03; C.walk((x, y, g), face((x, y), (pathx(y+.4), y+.4)), d, t, look=(.25, 0), hands=dict(R=(-.22, -.25, .46)))
    vis(CARRY, True); CARRY.mw = C.chest.mw @ T_(-.21, .0, .515) @ M.Rotation(math.pi/2, 4, 'Z') @ M.Rotation(-.05, 4, 'Y')
    k = ss(u); cam_at((x-lerp(3.6, 2.2, k), y+lerp(2.4, 4.3, k), lerp(1.7, .9, k)), (x, y+.1, 1.12), 46); motes((x, y, 1.5), t); rabbit((x+1.0, y+.3, gh(x+1, y+.3)), math.pi, d*2.0)
def s05(t, T, u):    # the pile
    env('day'); built(0); pile(.12+u*1.05); vis(TB, True); p = V((-2.05, -7.4, .02)); yw = -math.pi/2; e = ss(t, .25, .95); z = lerp(1.12, .42, e); hold_ = t < 1.0
    if hold_: C.pose(p, yw, hip=-.05-.26*e, lean=.15+.75*e, wh=dict(L=(-2.62, -7.62, z), R=(-2.62, -7.16, z)), look=(0, .2), feet=dict(L=(.16, 0, 0), R=(-.16, .1, 0)), t=t)
    else: e = ss(t, 1.0, 1.6); C.pose(p, lerp(yw, -.4, e), hip=lerp(-.31, 0, e), lean=lerp(.9, 0, e), hands=dict(L=mv((.24, -.4, -.05), (.245, .02, .02), e), R=mv((-.24, -.4, -.05), (-.245, .02, .02), e)), look=(.0, -.05), t=t)
    vis(PLANK, True); PLANK.mw = T_(-2.78, -7.39, max(z, .22) if hold_ else .22) @ M.Rotation(math.pi/2, 4, 'Z')
    k = ss(u); cam_at(mv((-7.2, -12.0, 1.1), (-2.9, -12.9, 2.0), k), mv((-2.9, -7.5, .8), (-2.55, -7.3, .9), k), 41); motes((-3, -8, 1.5), t)
def s06(t, T, u):    # foundation
    env('day'); built(1, base=.05+1.25*ss(u, 0, .6), floor=cl((u-.42)/.5)); FOOTG.hid = u > .3; hammer((-1.3, -3.72, .02), math.pi, t, (-1.2, YP-.02, F-.0), 1.9, .36, look=(0, .25))
    k = ss(u); cam_at(mv((-6.4, -8.8, 3.6), (2.6, -11.0, 3.6), k), mv((-.6, -1.8, .6), (-.3, -1.8, .6), k), 47); motes((0, -4, 2), t)
def s07(t, T, u):    # walls
    env('day'); built(2, walls=.04+1.0*u, front=.02+1.0*ss(u, .1, .98)); hammer((1.95, -2.72, F), math.pi, t, (1.9, Y0-.05, F+1.2), 1.9)
    k = ss(u); cam_at(mv((5.6, -9.4, 1.6), (-3.2, -11.6, 3.6), k), mv((.5, -1.4, 1.6), (.4, -1.0, 1.7), k), 48); motes((0, -4, 2), t)
def s08(t, T, u):    # roof and shakes
    env('day', 'golden', .3); built(4, roof=.04+1.05*ss(u, 0, .55), shingle=cl((u-.40)/.57)); hammer((-1.85, -2.72, F), math.pi, t, (-1.95, -2.28, F+1.80), 1.9, look=(0, -.35))
    k = ss(u); cam_at(mv((-7.4, -9.6, 5.6), (4.4, -11.6, 6.4), k), mv((0, -1.0, 2.5), (0, -.8, 2.5), k), 46); motes((0, -4, 4), t)
def s09(t, T, u):    # round window
    env('day'); built(6); o, fm, off, _ = PIECES['window'][0]; pr = ss(t, .4, 1.8); vis(o, True); y = lerp(-.95, 0, pr); o.mw = T_(0, y, 0) @ fm; e = ss(t, 2.1, 2.7); wy = Y0-.14+y; a = sin(pr*7)*.09*(0 < pr < 1)
    o, fm, off, _ = PIECES['window'][1]; q = cl((t-2.2)/.5); vis(o, q > 0); o.mw = T_(*(off*(1-back(q)))) @ fm
    C.pose((RW[0], Y0-.62+y*.55, F), lerp(math.pi, math.pi+2.3, e), hip=-.05*(1-e), lean=.10*(1-e), wh=None if e > .02 else dict(L=(RW[0]-.52, wy-.04, RW[1]-.50), R=(RW[0]+.52, wy-.04, RW[1]-.50)), hands=dict(L=(.245, .02, .02), R=mv((-.45, -.3, .4), (-.22, -.33, .36), e)), feet=dict(L=(.13, a, 0), R=(-.13, -a, 0)), look=(0, -.08), t=t)
    k = ss(u); cam_at(mv((1.7, -6.9, 1.25), (-3.0, -7.4, 2.1), k), mv((-.95, -2.2, 1.6), (-.7, -2.0, 1.75), k), 42); motes((-1, -5, 2), t)
def s10(t, T, u):    # door and sign
    env('day'); built(7); L = PIECES['door']; pr = ss(t, .2, 1.2); vis(L[0][0], True); op = ss(t, 2.0, 2.7)*1.15; L[0][0].mw = T_(0, -.6*(1-pr), 0) @ L[0][1] @ M.Rotation(op, 4, 'Z')
    for i, (o, fm, off, _) in enumerate(L[1:]):
        q = cl((t-(.2 if i < 3 else 1.35))/.5); vis(o, q > 0) if o.type == 'EMPTY' else setattr(o, 'hid', q <= 0); o.mw = M.Translation(off*(1-back(q))) @ fm
    z = F+1.05; yb = -.6*(1-pr); e = ss(t, 1.2, 1.7); g = V((DX[0]+.84*math.cos(op), Y0-.12+.84*sin(op), F+.95))
    if e < .03: C.pose((.95, Y0-.62+yb*.35, F), math.pi, hip=-.05, lean=.1, wh=dict(L=(.62, Y0-.13+yb, z), R=(1.2, Y0-.13+yb, z)), feet=dict(L=(.13, .08, 0), R=(-.13, -.08, 0)), t=t)
    else: w = ss(t, 1.75, 2.05); C.pose((mv((.95, Y0-.62, F), (1.55, Y0-.75, F), e)), lerp(math.pi, .25, e), hands=dict(L=(.245, .02, .02), R=mv(REST['R'], (-.52, -.28, .42), w)), look=(-.15*w, -.03), t=t)
    k = ss(u); cam_at(mv((3.6, -7.2, 1.5), (.1, -9.0, 1.9), k), mv((1.0, -2.3, 1.55), (.7, -2.2, 1.95), k), 45); motes((0, -5, 2), t)
def interior(li, **p):
    env('golden'); built(8, front=0, door=0, **p); [vis(o, False) if o.type == 'EMPTY' else setattr(o, 'hid', True) for o, *_ in PIECES['door'][:5]+PIECES['window'][:1]+PIECES['roof'][3:4]]; lamps(0, li); fill.energy = 38; fill.color = (1, .86, .70); FILL.hid = False
def s11(t, T, u):    # bookcases
    interior(.0, shelf=.04+1.0*ss(u, 0, .9)); hammer((-.15, .92, F), math.pi-.1, t, (-.1, 1.50, F+1.29), 1.9)
    k = ss(u); cam_at(mv((1.3, -3.4, 1.35), (-.1, -3.75, 2.0), k), mv((-.75, 1.3, 1.45), (-.55, 1.3, 1.5), k), 50); motes((0, -1, 2), t, None, False)
def s12(t, T, u):    # filling the shelves
    interior(.15, shelf=1, books=.03+.99*ss(u, 0, .88)); p = V((.0, .98, F)); f = (t*.62) % 1; r = ss(f, .1, .45)*(1-ss(f, .62, .95)); n = int(t*.62); tg = V(((-.42, .38, -.15)[n % 3], 1.46, F+(1.42, 1.05, 1.80)[n % 3])); nr = V((-.28, .62, F+.98))
    C.pose(p, math.pi+.25*sin(t*1.2), hip=.02*r, wh=dict(R=nr.lerp(tg, r)), hands=dict(L=(.10, -.30, .02)), look=(.2*sin(t*1.2), -.12), t=t)
    vis(STACK, True); STACK.mw = C.chest.mw @ T_(.06, -.33, .04) @ M.Rotation(.2, 4, 'Z')
    if r > .05 and f < .55: vis(ONE, True); ONE.mw = M.Translation(C.tip['R']+V((0, .05, .05)))
    k = ss(u); cam_at(mv((-1.5, -2.6, 2.3), (1.0, -3.7, 1.6), k), mv((-.2, 1.5, 1.45), (-.45, 1.3, 1.5), k), 50); motes((0, -1, 2), t, None, False)
def s13(t, T, u):    # table, chairs, lamps
    li = ss(u, .55, .75); interior(li, shelf=1, books=1, furn=.03+1.0*ss(u, 0, .72)); f = ss(u, .70, .80); a = .05*sin(t*5)
    C.pose((-.60, -.75, F), lerp(1.75, -.15, f), hip=.03*abs(sin(t*6))*f*(1-ss(u, .9, 1)), hands=dict(L=mv((.38, -.32, .40+a), (.40, -.10, .76), f), R=mv((-.34, -.34, .38-a), (-.40, -.10, .76), f)), look=(0, -.05), t=t)
    k = ss(u); cam_at(mv((1.2, -3.9, 2.5), (-.3, -4.9, 1.8), k), mv((-.12, .9, 1.25), (.05, .9, 1.38), k), 51); motes((0, -1, 2), t, None, False)
def s14(t, T, u):    # the reading corner outside
    env('golden'); built(11, out=.03+1.0*ss(u, 0, .80), lights=cl((u-.45)/.45)); a = .05*sin(t*5); f = ss(u, .72, .84); hd = dict(L=mv((.34, -.34, .30+a), REST['L'], f), R=mv((-.34, -.34, .30-a), (-.34, -.10, .70+.0*t), f))
    C.pose((-1.75, -5.05, .02), lerp(-1.9, -.45, f), hands=hd, look=(0, -.02), t=t); rabbit((-5.9+.75*min(t, 3.2), -5.4, .0), math.pi/2, min(t, 3.2)*1.875)
    k = ss(u); cam_at(mv((-1.2, -10.6, 1.4), (-5.4, -11.0, 2.6), k), mv((-2.9, -3.2, 1.35), (-2.5, -3.0, 1.45), k), 49); motes((-3, -6, 2), t)
def sit(t, rd=1.0, up=0.0):
    C.pose(LSEAT, .10, hip=-.235, lean=.02, hands=dict(L=(.13, -.30, .10), R=(-.13, -.30, .10)), feet=dict(L=(.11, -.40, 0), R=(-.11, -.38, 0)), look=(.06*sin(t*.9), lerp(.34, -.05, up)), t=t)
    vis(READ, True); READ.mw = C.chest.mw @ T_(0, -.36, .13) @ M.Rotation(.62, 4, 'X')
def s15(t, T, u):    # evening, first page
    env('golden', 'dusk', ss(u, 0, .8)); built(13); lamps(.05+1.2*ss(u, .10, .8), ss(u, .05, .55)*1.4); sit(t, up=ss(u, .52, .66)*(1-ss(u, .88, 1))); h = min(1, t/1.6)
    rabbit((-3.75+.42*h, -5.3+1.35*h, .02), lerp(math.pi-.3, -.9, ss(t, 1.6, 2.1)), h*3)
    k = ss(u); cam_at(mv((-5.6, -6.9, 1.1), (-4.1, -8.7, 1.6), k), mv((-4.0, -3.2, .95), (-3.55, -2.9, 1.35), k), 42); motes((-3.5, -6, 1.5), t, 'fire', False)
def s16(t, T, u):    # the library at sunset
    env('dusk'); built(13); lamps(1.3, 1.6); sit(t); rabbit((-3.33, -3.95, .02), -.9); k = ss(u*.93+.03); a = lerp(-.42, .40, k); r = lerp(9.5, 17.0, k)
    cam_at((-.6*(1-k)+r*math.sin(a), -2-r*math.cos(a), lerp(1.7, 6.6, k)), (lerp(-1.5, -.4, k), -1.6, lerp(1.6, 2.6, k)), lerp(48, 47, k)); motes((-.5, -6, 2.5), t, 'fire', False); birds(t, (-14, 10, 17))
SHOTS = [(s01, 4.2), (s02, 5.0), (s03, 6.0), (s04, 3.6), (s05, 3.0), (s06, 4.4), (s07, 4.4), (s08, 4.8), (s09, 4.0), (s10, 3.8), (s11, 4.0), (s12, 5.0), (s13, 5.0), (s14, 5.2), (s15, 5.2), (s16, 8.2)]
INSIDE = (10, 11, 12)
def setf(i, fr): fn, T = SHOTS[i]; n = round(T*FPS); reset(); fn(fr/FPS, T, fr/(n-1)); flush()
def prep(i):
    n = round(SHOTS[i][1]*FPS); cs = []
    for f in np.linspace(0, n-1, 14).astype(int): setf(i, int(f)); cs.append((rig.CP.copy(), rig.CT.copy()))
    for o in TREES:
        p = o.location; s = o.scale.x; bush = o.name.startswith('bush'); rad, ht = (1.0*s+.5, 1.2*s) if bush else (3.6*s, 13*s); hd = False
        for c, t in cs:
            a = V((c.x, c.y)); d = V((t.x, t.y))-a; q = V((p.x, p.y))-a; k = cl(q.dot(d)/max(d.length_squared, .01), 0, .97); z = lerp(c.z, t.z, k)
            if (q-d*k).length < rad+(1.0+1.2*k)*(not bush) and z-(1 if bush else 3) < ht+p.z: hd = True
        o.hid = hd or (i in INSIDE and p.y < -4)
def setup(pct, spp):
    r = scene.render; r.engine = 'CYCLES'; r.resolution_x, r.resolution_y, r.resolution_percentage = 1080, 1920, pct; r.fps = FPS; r.use_persistent_data = True; c = scene.cycles
    c.device = 'CPU'; c.samples = spp; c.use_adaptive_sampling = False; c.use_denoising = True; c.denoiser = 'OPENIMAGEDENOISE'; c.denoising_input_passes = 'RGB_ALBEDO_NORMAL'; c.denoising_prefilter = 'FAST'; c.denoising_quality = 'BALANCED'
    c.max_bounces = 2; c.diffuse_bounces = 1; c.glossy_bounces = 1; c.transmission_bounces = 2; c.transparent_max_bounces = 7; c.caustics_reflective = c.caustics_refractive = False; c.sample_clamp_indirect = 2.5; c.sample_clamp_direct = 12; c.blur_glossy = 1; c.seed = 0
    r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'; r.image_settings.compression = 20
    v = scene.view_settings; v.view_transform = 'AgX'
    for lk in ('AgX - Medium High Contrast', 'Medium High Contrast'):
        try: v.look = lk; break
        except Exception: pass
if __name__ == '__main__':
    out, pct, spp, mode, what = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], sys.argv[5]; os.makedirs(out, exist_ok=True); setup(pct, spp); scene.render.threads_mode = 'FIXED'; scene.render.threads = int(os.environ.get('TH', 4)); t0 = time.time()
    if mode == 'still':
        for w in what.split(','):
            i, f = w.split(':'); i = int(i)-1; prep(i); setf(i, int(float(f)*(round(SHOTS[i][1]*FPS)-1))); scene.render.filepath = f'{out}/s{i+1:02d}_{f}.png'; t1 = time.time(); bpy.ops.render.render(write_still=True); print('T', w, round(time.time()-t1, 1), flush=True)
    else:
        for w in what.split(','):
            i = int(w)-1; prep(i); n = round(SHOTS[i][1]*FPS); t1 = time.time(); k = 0
            for f in range(n):
                p = f'{out}/s{i+1:02d}_{f:04d}.png'
                if os.path.exists(p): continue
                setf(i, f); scene.render.filepath = p+'.tmp.png'; bpy.ops.render.render(write_still=True); os.replace(p+'.tmp.png', p); k += 1
            print('SHOT', i+1, n, round((time.time()-t1)/max(1, k), 2), 's/frame', round(time.time()-t0), flush=True)
