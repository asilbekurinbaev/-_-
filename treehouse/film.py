"""Character rig, shot direction and rendering.
usage: python film.py OUTDIR PCT SAMPLES still shot:frac,shot:frac...   |   python film.py OUTDIR PCT SAMPLES anim shot[,shot]"""
import sys, os, time
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from world import *
from world import _box
FPS = 24
# Deferred state: only real changes reach Blender, so Cycles re-syncs little per frame.
_want, _have, _wm, _hm = {}, {}, {}, {}
bpy.types.Object.hid = property(lambda o: _want.get(o.name, o.hide_render), lambda o, v: _want.__setitem__(o.name, bool(v)))
bpy.types.Object.mw = property(lambda o: _wm.get(o.name) or o.matrix_world, lambda o, m: _wm.__setitem__(o.name, m.copy()))
def flush():
    ob = bpy.data.objects
    for k, v in _want.items():
        if _have.get(k) != v: ob[k].hide_render = v; _have[k] = v
    for k, m in _wm.items():
        if k in _hm and _hm[k] == m: continue
        if ob[k].type == 'MESH' and _want.get(k): continue
        ob[k].matrix_world = m; _hm[k] = m
def setv(sock, v):
    c = sock.default_value; c = tuple(c) if hasattr(c, '__len__') else c
    if (max(abs(a-b) for a, b in zip(c, v)) if isinstance(c, tuple) else abs(c-v)) > 1e-4: sock.default_value = v
def cl(x, a=0., b=1.): return max(a, min(b, x))
def ss(x, a=0., b=1.): x = cl((x-a)/(b-a)); return x*x*(3-2*x)
def lerp(a, b, t): return a+(b-a)*t
def back(t): t = cl(t)-1; return 1+2.2*t**3+1.2*t**2

# ---------------- character ----------------
SKIN = mat('skin', (.90, .60, .44), .5); HAIR = mat('hair', (.012, .011, .014), .58); HOOD = mat('hoodie', (.035, .16, .55), .85, kind='n', col2=(.028, .13, .46), scale=30, bump=0)
HOODD = mat('hoodieD', (.02, .10, .36), .85); TROU = mat('trousers', (.035, .038, .055), .8); EYEW = mat('eyew', (.9, .9, .9), .2); IRIS = mat('iris', (.12, .05, .02), .15); PUP = mat('pupil', (.004, .004, .005), .1)
SHOE = mat('shoe', (.75, .76, .78), .5); SHOEB = mat('shoeb', (.04, .13, .42), .5); LIP = mat('lip', (.42, .12, .09), .6); GLINT = mat('glint', (1, 1, 1), emit=2.5)
class Char:
    HIP = .80; UL = .37; LL = .37; UA = .26; FA = .25
    def __init__(s):
        E = lambda n: (lambda o: (scene.collection.objects.link(o), o)[1])(bpy.data.objects.new(n, None))
        s.pel, s.chest, s.head = E('pel'), E('chest'), E('head'); s.all = []
        def add(me, mt, par=None, mw=M(), sm=True):
            o = obj('ch', me, mt, mw, sm); o.parent = par; s.all.append(o); return o
        T = lambda x, y, z: M.Translation((x, y, z))
        add(ball(.165, .125, .13), TROU, s.pel, T(0, 0, .0))
        # chest origin = waist
        add(lathe([(.01, -.075), (.155, -.07), (.172, -.05), (.172, .0), (.186, .02), (.188, .12), (.186, .25), (.176, .36), (.14, .44), (.085, .49), (.03, .50)], 32, .74), HOOD, s.chest)
        add(lathe([(.176, -.078), (.182, -.06), (.182, -.012), (.176, .0)], 32, .75), HOODD, s.chest)
        add(ball(.135, .10, .075), HOOD, s.chest, T(0, .075, .455) @ M.Rotation(-.35, 4, 'X')); add(ball(.10, .06, .05), HOODD, s.chest, T(0, .05, .50))
        bm = tube([(.105*math.cos(a), .02+.085*math.sin(a), .475+.022*math.sin(a)) for a in np.linspace(-math.pi*.98, math.pi*.02, 14)], [.03]*14, 10); add(bm, HOOD, s.chest)
        add(ball(.115, .04, .07), HOODD, s.chest, T(0, -.118, .10))
        for k in (-1, 1): add(tube([(k*.035, -.10, .46), (k*.045, -.135, .40), (k*.045, -.146, .32)], [.007]*3, 8), WHITE, s.chest)
        add(capsule(.062, .062, .1), SKIN, s.chest, T(0, 0, .57))
        h = s.head      # origin at neck top; skull centre z=.19
        add(ball(.205, .195, .215, 36), SKIN, h, T(0, 0, .19)); add(ball(.15, .12, .09), SKIN, h, T(0, -.055, .075))
        for k in (-1, 1):
            add(ball(.03, .045, .055), SKIN, h, T(k*.203, .01, .18))
            add(ball(.05, .026, .062), EYEW, h, T(k*.078, -.172, .205) @ M.Rotation(k*.35, 4, 'Z'))
            add(ball(.034, .014, .042), IRIS, h, T(k*.074, -.191, .203) @ M.Rotation(k*.3, 4, 'Z')); add(ball(.019, .01, .025), PUP, h, T(k*.073, -.2015, .203)); add(ball(.009, .005, .010), GLINT, h, T(k*.073+.012, -.209, .218))
            add(tube([(k*.03, -.198, .285), (k*.075, -.195, .305), (k*.125, -.168, .288)], [.009, .013, .005], 8), HAIR, h)
        s.lids = [add(ball(.054, .031, .066), SKIN, h, T(k*.078, -.17, .205) @ M.Rotation(k*.35, 4, 'Z')) for k in (-1, 1)]
        add(ball(.026, .03, .024), SKIN, h, T(0, -.208, .145))
        add(tube([(-.058, -.183, .095), (-.03, -.197, .078), (0, -.2, .073), (.03, -.197, .078), (.058, -.183, .095)], [.004, .009, .011, .009, .004], 8), LIP, h)
        # hair cap + swept tufts
        cap = ball(.222, .212, .228, 40); bm = bmesh.new(); bm.from_mesh(cap)
        dl = [v for v in bm.verts if v.co.z < (.115 if v.co.y < -.09 else lerp(.115, -.10, cl((v.co.y+.09)/.17)))]; bmesh.ops.delete(bm, geom=dl, context='VERTS'); bm.to_mesh(cap); add(cap, HAIR, h, T(0, .008, .195))
        r = random.Random(2)
        tf = lathe([(.002, -.115), (.012, -.09), (.027, -.045), (.034, 0), (.028, .035), (.012, .055), (.002, .06)], 12, .55); q0 = V((0, .03, .20))
        for k in range(64):
            a = k*2.39996; th = .16+1.62*math.sqrt(k/64); fr = max(0, -math.sin(a)); lim = lerp(1.75, 1.02, fr**.6)
            if th > lim: th = lim*r.uniform(.86, 1.0)
            n_ = V((math.sin(th)*math.cos(a), math.sin(th)*math.sin(a), math.cos(th))); dn = V((math.cos(th)*math.cos(a)+.35*fr, math.cos(th)*math.sin(a), -math.sin(th))); dn = (dn-n_*dn.dot(n_)+n_*r.uniform(.05, .30)).normalized()
            zz = -dn; yy = (n_-zz*n_.dot(zz)).normalized(); xx = yy.cross(zz); p_ = V((0, .008, .195))+V((n_.x*.224, n_.y*.214, n_.z*.232)); sc = r.uniform(.95, 1.35)
            add(tf, HAIR, h, M.Translation(p_) @ M((xx, yy, zz)).transposed().to_4x4() @ M.Scale(sc, 4))
        for k in (-1, 1): add(ball(.022, .04, .07), HAIR, h, T(k*.2, -.04, .235))
        s.limb = {}
        for k in 'LR':
            s.limb[k] = dict(ua=add(capsule(.078, .06, s.UA), HOOD), fa=add(capsule(.058, .05, s.FA-.05), HOOD), cuff=add(lathe([(.045, 0), (.055, .006), (.055, .045), (.045, .05)], 20), HOODD), hand=s.hand(add, k),
                ul=add(capsule(.092, .072, s.UL), TROU), ll=add(capsule(.072, .058, s.LL-.03), TROU), foot=s.shoe(add))
    def hand(s, add, k):
        e = bpy.data.objects.new('hand', None); scene.collection.objects.link(e); x = 1 if k == 'L' else -1
        add(ball(.04, .028, .046), SKIN, e, M.Translation((0, 0, -.045)))
        for i in range(4): add(tube([(-.028+.019*i, 0, -.075), (-.03+.02*i, -.012, -.10), (-.028+.019*i, -.032, -.112)], [.0125, .0125, .010], 8), SKIN, e); add(ball(.011, .011, .011, 10), SKIN, e, M.Translation((-.028+.019*i, -.034, -.112)))
        add(capsule(.014, .012, .04, 10), SKIN, e, M.Translation((-x*.035, -.012, -.035)) @ M.Rotation(x*.7, 4, 'Y')); return e
    def shoe(s, add):
        e = bpy.data.objects.new('foot', None); scene.collection.objects.link(e)
        add(ball(.062, .125, .062), SHOEB, e, M.Translation((0, -.055, .045))); add(ball(.055, .06, .07), SHOEB, e, M.Translation((0, .02, .075)))
        add(ball(.066, .135, .03), SHOE, e, M.Translation((0, -.055, .02))); add(ball(.052, .045, .045), SHOE, e, M.Translation((0, -.142, .042)))
        for q in range(3): add(tube([(-.028, -.075-.025*q+.03, .098-.008*q), (.028, -.075-.025*q+.03, .098-.008*q)], [.006]*2, 6), WHITE, e)
        return e
    @staticmethod
    def seg(o, a, b):
        d = (V(a)-V(b)).normalized(); o.mw = M.Translation(a) @ d.to_track_quat('Z', 'Y').to_matrix().to_4x4()
    @staticmethod
    def ik(a, c, l1, l2, pole):
        a, c = V(a), V(c); d = c-a; L = min(d.length, (l1+l2)*.999); u = d.normalized(); c = a+u*L
        x = (l1*l1-l2*l2+L*L)/(2*L); h = math.sqrt(max(0, l1*l1-x*x)); p = V(pole); p = (p-u*p.dot(u)).normalized(); return a+u*x+p*h, c
    def pose(s, pos, yaw=0, hip=0, lean=0, twist=0, side=0, look=(0, 0), hands=None, wh=None, feet=None, wf=None, blink=0, t=0):
        """hands/feet local to root (chest hands follow the torso); wh/wf are world targets."""
        root = M.Translation(pos) @ M.Rotation(yaw, 4, 'Z'); br = .004*math.sin(t*2.6)
        pel = root @ M.Translation((side, 0, s.HIP+hip)) @ M.Rotation(lean*.35, 4, 'X'); s.pel.mw = pel
        ch = pel @ M.Translation((0, 0, .06)) @ M.Rotation(lean*.65, 4, 'X') @ M.Rotation(twist, 4, 'Z') @ M.Diagonal((1, 1, 1+br*2, 1)); s.chest.mw = ch
        hd = ch @ M.Translation((0, -.01, .56)) @ M.Rotation(-lean*.6+look[1], 4, 'X') @ M.Rotation(look[0], 4, 'Z'); s.head.mw = hd
        b = max(blink, 1 if (t % 2.7) > 2.58 else 0)
        for o in s.lids: o.scale = (1, 1, 1) if b > .5 else (.6, .3, .6)
        s.tip = {}
        for k, x in (('L', 1), ('R', -1)):
            sh = ch @ V((x*.158, 0, .395)); tg = V(wh[k]) if wh and k in wh else ch @ V((hands or {}).get(k, (x*.27, -.04, -.04)))
            el, wr = s.ik(sh, tg, s.UA, s.FA, (root.to_3x3() @ V((x*.55, .6, -.7)))); q = s.limb[k]
            s.seg(q['ua'], sh, el); s.seg(q['fa'], el, wr); s.seg(q['cuff'], wr-(wr-el).normalized()*.0, el); q['cuff'].mw = M.Translation(wr) @ (el-wr).to_track_quat('Z', 'Y').to_matrix().to_4x4()
            d = (el-wr).normalized(); f = root.to_3x3() @ V((-x*.8, -.6, 0)); yy = -(f-d*f.dot(d)).normalized(); xx = yy.cross(d); q['hand'].mw = M.Translation(wr) @ M((xx, yy, d)).transposed().to_4x4(); s.tip[k] = wr-d*.075
            hp = pel @ V((x*.088, 0, -.02)); ft = V(wf[k]) if wf and k in wf else root @ V((feet or {}).get(k, (x*.11, 0, 0))); an = ft+V((0, 0, .09)); pitch = (feet or {}).get(k+'p', 0)
            kn, an = s.ik(hp, an, s.UL, s.LL, root.to_3x3() @ V((x*.18, -1, .1))); s.seg(q['ul'], hp, kn); s.seg(q['ll'], kn, an)
            q['foot'].mw = M.Translation(an-V((0, 0, .09))) @ M.Rotation(yaw+x*.14, 4, 'Z') @ M.Rotation(pitch, 4, 'X')
    def walk(s, pos, yaw, dist, t, **kw):
        S = 1.12; ph = dist/S; feet = {}
        for k, o in (('L', 0), ('R', .5)):
            f = (ph+o) % 1; x = .09 if k == 'L' else -.09
            if f < .58: u = f/.58; feet[k] = (x, lerp(-.325, .325, u), 0); feet[k+'p'] = .28*max(0, (u-.7)/.3)
            else: u = (f-.58)/.42; e = u*u*(3-2*u); feet[k] = (x, lerp(.325, -.325, e), .13*math.sin(math.pi*u)); feet[k+'p'] = .45*(1-u)*(1 if u < .8 else 0)-.2*math.sin(math.pi*u)*(u > .5)
        a = 2*math.pi*ph; sw = math.sin(a+.4)
        h = dict(L=(.25, -.05+.20*-sw, -.0+.03*abs(sw)), R=(-.25, -.05+.20*sw, .0+.03*abs(sw))); h.update(kw.pop('hands', {}) or {})
        s.pose(pos, yaw, hip=-.075+.025*math.cos(2*a), lean=.07, twist=.10*sw, feet=feet, hands=h, t=t, **kw)
    def show(s, v):
        for o in s.all: o.hid = not v

# ---------------- props ----------------
def group(parts):
    r = bpy.data.objects.new('prop', None); scene.collection.objects.link(r)
    for p in parts: p.parent = r
    return r
def vis(o, v):
    for c in o.children: c.hid = not v
    if o.type != 'EMPTY': o.hid = not v
def face(p, q): return math.atan2(q[0]-p[0], -(q[1]-p[1]))

build_all(); C = Char()
HAMMER = group([cyl((0, 0, -.09), .014, .33, WOODL), box((0, -.02, .24), (.04, .13, .045), STEEL)])
DRILL = group([box((0, 0, -.02), (.04, .05, .13), BLACK), box((0, -.05, .06), (.055, .19, .065), YEL, bev=.015), cyl((0, 0, 0), .008, .12, STEEL)]); DRILL.children[2].matrix_local = M.Translation((0, -.14, .06)) @ M.Rotation(math.pi/2, 4, 'X')
CARRY = group([box((0, 0, i*.055), (2.7, .2, .045), WOODL if i % 2 else WOOD) for i in range(3)]); PLANK = group([box((0, 0, 0), (1.9, .2, .05), WOODL)]); LANT = group(lantern())
BLUE = mat('blueprint', (.03, .17, .50), .7); _bp = [box((0, 0, 0), (.62, .44, .004), BLUE, bev=.001)]
for a, b in [((-.2, -.05), (.2, -.05)), ((-.15, -.05), (-.15, .06)), ((.15, -.05), (.15, .06)), ((-.19, .05), (0, .16)), ((.19, .05), (0, .16)), ((-.19, .05), (.19, .05)), ((-.03, -.05), (-.03, -.18)), ((.03, -.05), (.03, -.18)), ((.05, -.05), (.05, .02)), ((.1, -.05), (.1, .02)), ((.05, .02), (.1, .02)), ((-.11, -.02), (-.03, -.02)), ((-.11, .03), (-.03, .03)), ((-.11, -.02), (-.11, .03)), ((-.03, -.02), (-.03, .03)), ((-.27, -.19), (.27, -.19)), ((-.27, .19), (.27, .19)), ((-.27, -.19), (-.27, .19)), ((.27, -.19), (.27, .19))]:
    _bp.append(beam((*a, .004), (*b, .004), .005, .002, WHITE, .0004))
PRINT = group(_bp)
PILE = []
for i in range(14): PILE.append((box((-3.4+.21*(i % 5)-.4, -7.6, .05+.06*(i//5)), (2.6, .19, .05), WOODL if i % 3 else WOOD, M.Rotation(math.pi/2+R.uniform(-.03, .03), 3, 'Z')), i*.045))
for i in range(4): PILE.append((obj('sh', PIECES['metal'][0][0].data, None, M.Translation((-5.2, -7.8, .06+.03*i)) @ M.Rotation(1.57+.02*i, 4, 'Z') @ M.Scale(.55, 4)), .5+.06*i))
TB = group([box((0, 0, .13), (.5, .24, .22), RED, bev=.02), box((0, 0, .26), (.52, .26, .05), RED, bev=.015), beam((-.13, 0, .34), (.13, 0, .34), .03, .03, BLACK), beam((-.13, 0, .26), (-.13, 0, .34), .02, .02, BLACK), beam((.13, 0, .26), (.13, 0, .34), .02, .02, BLACK)]); TB.mw = M.Translation((-1.75, -8.5, .02)) @ M.Rotation(.4, 4, 'Z')
PILE0 = [(o, o.matrix_world.copy(), d) for o, d in PILE]
# hologram lines
HO = []
def hol(a, b): HO.append((beam(a, b, .055, .055, HOLO, .001), beam_mw(a, b)))
def loop(ps): [hol(ps[i], ps[(i+1) % len(ps)]) for i in range(len(ps))]
for x in (-4.2, 4.2): hol((x, -4.8, 0), (x, -4.8, H)); hol((x, 1.9, 0), (x, 1.9, H))
loop([(-4.6, -5.2, H), (4.6, -5.2, H), (4.6, 2.2, H), (-4.6, 2.2, H)])
for i in range(9): hol((-4.6, -4.4+.8*i, H), (4.6, -4.4+.8*i, H))
for x in (2.6, 3.8): hol((x, -9.9, 0), (x, -5.2, H))
for i in range(8): q = V((0, -9.9, 0)).lerp(V((0, -5.2, H)), (i+.5)/8); hol((2.6, q.y, q.z), (3.8, q.y, q.z))
for y in (Y0, Y1):
    for x in (-WX, WX): hol((x, y, H), (x, y, H+WH))
    hol((-WX, y, H+WH), (WX, y, H+WH))
loop([(1, Y0, H), (2.2, Y0, H), (2.2, Y0, H+2.1), (1, Y0, H+2.1)]); loop([(-2.5, Y0, H+.75), (-.2, Y0, H+.75), (-.2, Y0, H+2.1), (-2.5, Y0, H+2.1)])
for x in (-WX, WX): hol((x, Y0, H+WH), (x, Y1, H+WH))
for y in (-4.4, -2.2, 0, 2.2):
    for x in (-4, 4): hol((x, y, H+2.18), (0, y, H+RIDGE))
hol((0, -4.4, H+RIDGE), (0, 2.2, H+RIDGE))
for x in (-4, 4): hol((x, -4.4, H+2.18), (x, 2.2, H+2.18))
hol((-4.5, -5.1, H+1.03), (2.5, -5.1, H+1.03)); [hol((-4.5+i, -5.1, H), (-4.5+i, -5.1, H+1.03)) for i in range(8)]
SPK = [obj('spk', boxmesh(.012, .012, .05, SPARK, .001)) for _ in range(26)]
MO = [(obj('mote', ball(.007, .007, .007, 6), MOTE), V((R.uniform(-5, 5), R.uniform(-5, 5), R.uniform(-2, 3))), R.uniform(0, 6)) for _ in range(70)]
LV = [(obj('leafp', npmesh('q', [(-.05, 0, 0), (0, -.03, .01), (.05, 0, 0), (0, .03, .01)], [(0, 1, 2, 3)]), LEAF3), V((R.uniform(-6, 6), R.uniform(-6, 6), R.uniform(0, 12))), R.uniform(0, 6)) for _ in range(34)]
RAYS = []
for k in range(6):
    me = npmesh('ray', [(-.5, 0, 0), (.5, 0, 0), (.5, 0, 1), (-.5, 0, 1)], [(0, 1, 2, 3)]); uv = me.uv_layers.new(); [setattr(uv.data[i], 'uv', c) for i, c in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]
    o = obj('ray', me, RAY); o.visible_shadow = o.visible_diffuse = o.visible_glossy = False; RAYS.append(o)
BIRD = []
for k in range(5):
    m = [obj('bw', npmesh('b', [(0, -.14, 0), (0, .16, 0), (s*.75, .12, 0), (s*.5, -.08, 0)], [(0, 1, 2, 3)]), BLACK) for s in (-1, 1)]; BIRD.append(m)

# ---------------- state ----------------
sun = bpy.data.lights.new('sun', 'SUN'); sun.angle = .02; SUN = bpy.data.objects.new('sun', sun); scene.collection.objects.link(SUN)
fill = bpy.data.lights.new('fill', 'AREA'); fill.shape = 'RECTANGLE'; fill.size = 5; fill.size_y = 3.5; FILL = bpy.data.objects.new('fill', fill); scene.collection.objects.link(FILL); FILL.mw = M.Translation((0, -1, H+3.6)); FILL.visible_camera = FILL.visible_glossy = False
cam = bpy.data.cameras.new('c'); cam.sensor_fit = 'VERTICAL'; cam.clip_end = 300; cam.clip_start = .05; CAM = bpy.data.objects.new('c', cam); scene.collection.objects.link(CAM); scene.camera = CAM
W = scene.world or bpy.data.worlds.new('W'); scene.world = W
try: W.use_nodes = True
except Exception: pass
wn, wl = W.node_tree.nodes, W.node_tree.links; wn.clear()
_o = wn.new('ShaderNodeOutputWorld'); BG = wn.new('ShaderNodeBackground'); _tc = wn.new('ShaderNodeTexCoord'); _sx = wn.new('ShaderNodeSeparateXYZ'); _mr = wn.new('ShaderNodeMapRange'); _mr.inputs[1].default_value = -.02; _mr.inputs[2].default_value = .6
SKY = wn.new('ShaderNodeMix'); SKY.data_type = 'RGBA'; wl.new(_tc.outputs['Generated'], _sx.inputs[0]); wl.new(_sx.outputs[2], _mr.inputs[0]); wl.new(_mr.outputs[0], SKY.inputs[0]); wl.new(SKY.outputs[2], BG.inputs[0]); wl.new(BG.outputs[0], _o.inputs[0])
try: W.cycles.sampling_method = 'NONE'
except Exception: pass
ENV = {  # sun colour, energy, direction to sun, horizon, zenith, sky strength, fog, exposure
 'morning': ((1, .80, .52), 6.0, (-.55, -.75, .62), (.95, .85, .62), (.34, .60, .95), 1.7, (.70, .86, .52), .3),
 'day': ((1, .90, .72), 6.0, (-.6, -.85, .75), (.75, .88, .95), (.26, .55, .98), 1.8, (.50, .74, .60), .3),
 'golden': ((1, .60, .28), 6.0, (-.8, -.75, .38), (1, .66, .36), (.38, .48, .80), 2.1, (.90, .62, .36), .35),
 'dusk': ((1, .45, .24), 2.2, (-.8, -.62, .30), (1, .42, .20), (.12, .17, .50), 1.7, (.42, .27, .42), .5)}
def env(a, b='', k=0):
    A = ENV[a]; B = ENV[b] if b else A; m = lambda i: [lerp(p, q, k) for p, q in zip(A[i], B[i])] if isinstance(A[i], tuple) else lerp(A[i], B[i], k)
    sun.color = m(0); sun.energy = m(1); SUN.mw = V(m(2)).to_track_quat('Z', 'Y').to_matrix().to_4x4()
    setv(SKY.inputs[6], (*m(3), 1)); setv(SKY.inputs[7], (*m(4), 1)); setv(BG.inputs[1], m(5)); setv(FOGEM.inputs[0], (*m(6), 1)); setv(FOGEM.inputs[1], .8 if a != 'dusk' else .8); scene.view_settings.exposure = m(7)
def stage(name, p, w=.18):
    L = PIECES[name]; n = len(L)
    for i, (o, fm, off, spin) in enumerate(L):
        u = cl((p*(1+w)-i/max(1, n-1))/w) if n > 1 else cl(p); on = p > 0 and u > 0
        if o.type == 'EMPTY': vis(o, on)
        else: o.hid = not on
        if on: e = back(u); o.mw = M.Translation(off*(1-e)) @ fm @ M.Rotation(spin*(1-e), 4, 'Z') @ M.Scale(max(.02, min(1, u*4)), 4)
ORDER = ['frame', 'floor', 'stairs', 'walls', 'roof', 'window', 'door', 'rail', 'metal', 'furn', 'lights']
def built(upto, **p):
    for i, s in enumerate(ORDER): stage(s, p.get(s, 1 if i < upto else 0))
def lamps(k, inside=0):
    for l, pw, od, o in LAMPS: l.energy = pw*ss(k, od, od+.2); o.hid = l.energy < .01
    for l, pw, od, o in INLAMP: l.energy = pw*inside; o.hid = inside < .01
    setv(MATS['bulb'].node_tree.nodes['E'].inputs[1], .6+11*max(k, inside))
def cam_at(pos, tgt, fov=45, roll=0):
    d = V(tgt)-V(pos); CAM.mw = M.Translation(pos) @ d.to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ M.Rotation(roll, 4, 'Z'); cam.angle_y = math.radians(fov); global CP, CT; CP, CT = V(pos), V(tgt)
def mv(a, b, k): return V(a).lerp(V(b), k)
def reset():
    for p in (HAMMER, DRILL, CARRY, PLANK, PRINT, TB, LANT): vis(p, False)
    for o, _, _ in PILE0: o.hid = True
    for o, _ in HO: o.hid = True
    for o in SPK+RAYS+[w for b in BIRD for w in b]: o.hid = True
    fill.energy = 0; FILL.hid = True; C.show(True); lamps(0, 0)
def motes(c, t, kind='day', leaves=True):
    for o, p, a in MO:
        o.hid = kind is None or (V(c)+p-CP).length < 2.2; k = 1.5 if kind == 'fire' else .8; o.mw = M.Translation(V(c)+p+V((.4*math.sin(t*.5+a), .4*math.cos(t*.4+a*2), .3*math.sin(t*.6+a*3)))) @ M.Scale(k*(1 if kind != 'fire' else .4+.6*max(0, math.sin(t*2+a*5))), 4)
    for o, p, a in LV:
        z = (p.z-t*.7) % 12; o.hid = not leaves or (V((c[0]+p.x, c[1]+p.y, z))-CP).length < 4; o.mw = M.Translation(V((c[0]+p.x+.5*math.sin(t*1.3+a), c[1]+p.y+.4*math.cos(t+a), z))) @ M.Rotation(t*1.8+a, 4, 'X') @ M.Rotation(t*1.1+a*3, 4, 'Z')
def rays(c, wd=1.3, L=15):
    ri = CAM.mw.to_3x3() @ V((1, 0, 0))
    for k, o in enumerate(RAYS):
        o.hid = False; b = V(c)+ri*((k-2.5)*1.9)+V((0, .6*k, 0)); ax = V((-.42, 0, .9)).normalized(); nx = ax.cross(CP-b).normalized(); ny = nx.cross(ax)
        o.mw = M.Translation(b) @ M((nx*wd*(.7+.5*((k*7) % 3)), -ny, ax*L)).transposed().to_4x4()
def hold(prop, k, rot=0, extra=M()):
    vis(prop, True); prop.mw = M.Translation(C.tip[k]) @ C.pel.mw.to_3x3().normalized().to_4x4() @ M.Rotation(rot, 4, 'X') @ extra
def swing(t, rate=1.7):  # 0 raised .. 1 hit
    f = (t*rate) % 1; return ss(f, .45, .62) if f < .62 else 1-ss(f, .68, 1)
def hammer(pos, yaw, t, target, rate=1.7, crouch=0., back_=.3, look=None, feet=None, wf=None):
    k = swing(t, rate); tg = V(target); fw = V((math.sin(yaw), -math.cos(yaw), 0)); up = tg-fw*.16+V((0, 0, .06)); hi = up-fw*back_*.6+V((0, 0, .34)); hR = hi.lerp(up, k)
    C.pose(pos, yaw, hip=-.06-crouch-.015*k, lean=.12+crouch*1.0+.10*k, twist=.18*(1-k)-.05, look=look or (0, .12), wh=dict(R=hR, L=tg-fw*.12+V((fw.y*-.24, fw.x*.24, -.05))*1), feet=feet or dict(L=(.13, -.12-crouch*.2, 0), R=(-.13, .14+crouch*.3, 0)), wf=wf, t=t)
    hold(HAMMER, 'R', lerp(-.5, 1.35, k))
def wave(pos, yaw, t, **kw):
    a = math.sin(t*9)*.10; C.pose(pos, yaw, hip=-.01+.012*math.sin(t*4), hands=dict(R=(-.44+a, -.10, .70), L=(.27, -.05, -.02)), look=(0, -.08), side=.01, t=t, **kw)

# ---------------- shots ----------------
def s01(t, T, u):
    env('morning'); built(0); d = 1.15*t; y = -28.5+d; x = pathx(y); C.walk((x, y, gh(x, y)+.03), face((x, y), (pathx(y+.5), y+.5)), d, t, look=(.45*math.sin(t*1.1), -.12-.1*ss(u, .5, 1)))
    cam_at((x+lerp(1.5, -1.1, ss(u)), y+lerp(4.4, 3.4, u), lerp(.8, 1.5, u)), (x, y, 1.28), 42); motes((x, y, 1.5), t); rays((x, y-5, -1))
def s02(t, T, u):
    env('morning'); built(0); d = min(2.0, 1.15*t); y = -16.5+d; x = pathx(y); g = gh(x, y)+.03
    if d < 2: C.walk((x, y, g), math.pi, d, t, look=(0, -.35*ss(u, .1, .4)))
    else: e = ss(t, 1.75, 2.4); C.pose((x, y, g), math.pi, hip=-.01, hands=dict(L=mv((.25, -.05, 0), (.44, -.22, .22), e), R=mv((-.25, -.05, 0), (-.44, -.22, .22), e)), look=(0, -.38), lean=-.05*e, t=t)
    k = ss(u, .12, .95); cam_at(mv((1.9, -20.3, 1.0), (.4, -23.5, 2.9), k), mv((.9, -14, 1.6), (.1, 0, 8.6), k), lerp(46, 56, k)); motes((x, -15, 2), t); rays((1, -8, 0), 1.5, 17)
def s03(t, T, u):
    env('morning'); built(0); p = (.55, -2.2, .02); h = V((.30, -1.30, 1.30)); e = ss(t, .1, .7); pat = .05*max(0, math.sin((t-.9)*7))*(.9 < t < 2.3)
    C.pose(p, math.pi+.25, hip=-.02, lean=.05, wh=dict(L=mv((.2, -2.4, .85), h+V((0, -pat, 0)), e)), hands=dict(R=(-.26, -.03, -.02)), look=(0, lerp(.05, -.55, ss(u, .45, .85))), t=t, feet=dict(L=(.12, -.1, 0), R=(-.12, .12, 0)))
    k = ss(u); cam_at(mv((-1.9, -4.6, 1.0), (-2.3, -6.2, .8), k), mv((.2, -1.9, 1.35), (.35, -1.7, 2.35), ss(u, .35, 1)), 50); motes((0, -3, 1.5), t)
def s04(t, T, u):
    env('morning'); built(0); p = (1.55, -11.6, .02); yw = math.pi-.12; C.pose(p, yw, hip=-.01, hands=dict(L=(.24, -.36, .16), R=(-.24, -.36, .16)), look=(0, lerp(.42, -.25, ss(u, .38, .55))), t=t)
    vis(PRINT, True); PRINT.mw = C.chest.mw @ M.Translation((0, -.42, .17)) @ M.Rotation(math.pi, 4, 'Z') @ M.Rotation(.55, 4, 'X')
    k = ss(u, .22, .72); cam_at(mv((.62, -12.55, 2.35), (0, -21.5, 4.6), k), mv((1.60, -11.15, 1.18), (0, 0, 6.0), k), lerp(48, 50, k)); n = len(HO); q = ss(u, .38, .86)
    for i, (o, m) in enumerate(HO):
        v = cl(q*n*1.15-i, 0, 1) if q else 0; o.hid = v <= 0
        if v > 0: o.mw = m @ M.Diagonal((max(.01, v), 1, 1, 1))
    setv(HOLO.node_tree.nodes['E'].inputs[1], 2.6+.5*math.sin(t*9)); motes((0, -10, 2), t)
def s05(t, T, u):
    env('day'); built(0); d = 1.0*t; y = -19.5+d; x = pathx(y); g = gh(x, y)+.03; b = .02*math.sin(4*math.pi*d/1.12); C.walk((x, y, g), face((x, y), (pathx(y+.4), y+.4)), d, t, look=(.25, 0), hands=dict(R=(-.22, -.25, .46)))
    vis(CARRY, True); CARRY.mw = M.Translation((0, 0, b*.4)) @ C.chest.mw @ M.Translation((-.21, .0, .515)) @ M.Rotation(math.pi/2, 4, 'Z') @ M.Rotation(-.05, 4, 'Y')
    k = ss(u); cam_at((x-lerp(3.9, 2.6, k), y+lerp(1.9, 4.2, k), lerp(.9, 1.6, k)), (x, y+.1, 1.12), 46); motes((x, y, 1.5), t)
def pile(q):
    for o, m, d in PILE0:
        e = cl((q-d)/.16); o.hid = e <= 0; z = 1.6*(1-e*e)+(.05*math.sin(math.pi*cl((q-d-.16)/.08))); o.mw = M.Translation((0, 0, z)) @ m
def s06(t, T, u):
    env('day'); built(0); pile(.12+u*1.05); vis(TB, True); p = V((-2.05, -7.4, .02)); f = cl(t/1.1); yw = -math.pi/2; e = ss(t, .25, .95); z = lerp(1.12, .42, e); hold_ = t < 1.0
    if hold_: C.pose(p, yw, hip=-.05-.26*e, lean=.15+.75*e, wh=dict(L=(-2.62, -7.62, z), R=(-2.62, -7.16, z)), look=(0, .2), feet=dict(L=(.16, 0, 0), R=(-.16, .1, 0)), t=t)
    else: e = ss(t, 1.0, 1.6); C.pose(p, lerp(yw, -.5, e), hip=lerp(-.31, 0, e), lean=lerp(.9, 0, e), hands=dict(L=mv((.24, -.4, -.05), (.245, .02, .02), e), R=mv((-.24, -.4, -.05), (-.245, .02, .02), e)), look=(.0, -.05), t=t)
    vis(PLANK, True); PLANK.mw = M.Translation((-2.78, -7.39, max(z, .22) if hold_ else .22)) @ M.Rotation(math.pi/2, 4, 'Z')
    k = ss(u); cam_at(mv((.6, -12.2, .85), (-1.8, -12.8, 1.7), k), mv((-2.6, -7.5, .85), (-2.9, -7.5, .95), k), 40); motes((-3, -8, 1.5), t)
def s07(t, T, u):
    env('day'); built(0, frame=ss(u, .02, .9)*.6+u*.4); pile(9); vis(TB, True); hammer((-3.05, -5.35, .02), math.pi/2*-1-.35, t, (-4.02, -4.98, 1.15))
    k = ss(u); cam_at(mv((-9, -13, 1.5), (-1.5, -17.5, 3.8), k), mv((-1.6, -2.4, 2.4), (-.9, -1.5, 3.2), k), 54); motes((-2, -7, 2), t)
def s08(t, T, u):
    env('day'); built(1, floor=.12+.95*u, stairs=ss(u, .45, 1)); hammer((-1.0, -4.0, H), .25, t, (-.78, -4.72, H+.08), 1.9, .36, look=(0, .25))
    k = ss(u); cam_at(mv((-5.5, -11.0, 8.2), (4.5, -12.8, 7.6), k), mv((-.6, -2.6, 4.3), (.6, -3.0, 3.6), k), 58); motes((0, -4, 5), t)
def s09(t, T, u):
    env('day'); built(3, walls=.03+u*.99); hammer((2.75, -4.05, H), math.pi, t, (2.62, -3.27, H+1.25), 1.9)
    k = ss(u); cam_at(mv((7.5, -13.5, 5.2), (-4.5, -15.5, 7.4), k), mv((.6, -2.4, 5.2), (0, -1.6, 5.6), k), 58); motes((0, -4, 5), t)
def s10(t, T, u):
    env('day'); built(4, roof=.03+u*.99); hammer((-2.55, -4.1, H), math.pi, t, (-2.7, -3.55, H+1.72), 1.9, look=(0, -.35))
    k = ss(u); cam_at(mv((-9, -12.0, 10.2), (4, -15.5, 9.8), k), mv((0, -1.6, 6.6), (0, -1.4, 6.4), k), 58); motes((0, -4, 6), t)
def s11(t, T, u):
    env('day'); pr = ss(t, .5, 1.7); built(5); L = PIECES['window']; o, fm, off, _ = L[0]; vis(o, True); y = lerp(-1.15, 0, pr); o.mw = M.Translation((0, y, 0)) @ fm
    for i, (o, fm, off, _) in enumerate(L[1:]):
        q = cl((t-1.8-.3*i)/.45); vis(o, q > 0); o.mw = M.Translation(off*(1-back(q))) @ fm @ M.Scale(max(.02, min(1, q*3)), 4)
    wy = Y0-.14+y; e = ss(t, 1.9, 2.5); st = 1.15*pr; pz = V((-1.35, -4.02+y+.13, H)); a = math.sin(st*7)*.1*(0 < pr < 1)
    C.pose(pz, lerp(math.pi, math.pi+2.2, e), hip=-.06*(1-e), lean=.12*(1-e), wh=None if e > .02 else dict(L=(-1.80, wy, H+1.18), R=(-.90, wy, H+1.18)), hands=dict(L=(.245, .02, .02), R=mv((-.45, -.3, .4), (-.22, -.33, .36), e)), feet=dict(L=(.13, a, 0), R=(-.13, -a, 0)), look=(0, -.05), t=t)
    k = ss(u); cam_at(mv((1.9, -9.0, 5.1), (-3.2, -9.6, 6.0), k), mv((-1.3, -3.6, 5.15), (-1.1, -3.4, 5.6), k), 50); motes((-1, -5, 5), t)
def s12(t, T, u):
    env('day'); built(6, rail=ss(u, .22, .95)); L = PIECES['door']; pr = ss(t, .2, 1.1); vis(L[0][0], True); L[0][0].mw = M.Translation((0, -.75*(1-pr), 0)) @ L[0][1]
    for o, fm, off, _ in L[1:]: q = cl((t-.2)/.5); o.hid = q <= 0; o.mw = M.Translation(off*(1-back(q))) @ fm
    pz = V((1.6, -3.85-.75*(1-pr), H)); e = ss(t, 1.3, 1.9)
    if e < .03: C.pose(pz, math.pi, hip=-.05, lean=.12, wh=dict(L=(1.35, Y0-.13-.75*(1-pr), H+1.12), R=(1.85, Y0-.13-.75*(1-pr), H+1.12)), feet=dict(L=(.13, .08, 0), R=(-.13, -.08, 0)), t=t)
    else: C.pose(pz, lerp(math.pi, 0, e), hip=.0, hands=dict(L=(.245, .02, .02), R=mv((-.25, -.05, 0), (-.24, -.35, .42), ss(t, 1.9, 2.3))), look=(0, -.03), t=t)
    k = ss(u); cam_at(mv((4.6, -10.5, 6.3), (-1.6, -13.8, 5.6), k), mv((1.3, -4, 5.0), (.2, -4, 5.0), k), 54); motes((0, -6, 5), t)
def s13(t, T, u):
    env('day', 'golden', .45); built(8, metal=.10+.92*u); rz = lambda x: H+RIDGE+.27-abs(x)*.605; X, Y = 2.15, -3.55
    wf = dict(L=(X-.0, Y-.22, rz(X)), R=(X+.12, Y+.22, rz(X+.12))); yw = -math.pi/2+.25; tip = V((X-.62, Y-.12, rz(X-.62)+.06)); w = .02*math.sin(t*40); on = (t*1.1) % 1 < .7
    C.pose((X+.05, Y, rz(X)-.05), yw, hip=-.33, lean=.75, wh=dict(R=tip+V((.17, .02, .20)), L=tip+V((.12, -.16, .12))), wf=wf, look=(0, .15), t=t); hold(DRILL, 'R', .75, M.Translation((0, w*on, 0)))
    r = random.Random(int(t*FPS))
    for i, o in enumerate(SPK):
        a = ((t*3+i*.137) % 1); rr = random.Random(i+100*int(t*3+i*.137)); v_ = V((rr.uniform(-.3, 1.2), rr.uniform(-1.4, .6), rr.uniform(.6, 2.2))); o.hid = not on; o.mw = M.Translation(tip+v_*a*.55+V((0, 0, -2.2*a*a*.4))) @ v_.to_track_quat('Z', 'Y').to_matrix().to_4x4() @ M.Scale(1.2-a, 4)
    k = ss(u); cam_at(mv((9.2, -9.5, 10.6), (4.6, -13.0, 9.6), k), mv((1.6, -3.0, 7.5), (.6, -2.2, 7.1), k), 50); motes((1, -5, 8), t)
_f = PIECES['furn']; PIECES['furn'] = [_f[k] for k in (9, 0, 5, 3, 4, 6, 1, 2, 8, 7, 10)]
def interior(p, li): env('golden'); built(9, furn=p, lights=0); lamps(0, li); fill.energy = 90; fill.color = (1, .85, .68); FILL.hid = False
def s14(t, T, u):
    interior(.02+.55*ss(u, 0, .85), .75); a = .06*math.sin(t*5); e = ss(t, 1.7, 2.3)
    C.pose((1.2, -.45, H+.03), .35, hip=-.015+.01*math.sin(t*5), hands=dict(L=mv((.40, -.32, .42+a), (.245, .02, .02), e), R=mv((-.36, -.34, .40-a), (-.245, .02, .02), e)), look=(lerp(.55, -.1, e), -.05), t=t)
    k = ss(u); cam_at(mv((.05, -2.95, 5.35), (.55, -3.0, 5.7), k), mv((2.3, .9, 5.05), (2.35, .9, 5.0), k), 76); motes((0, -1, 5), t, None, False)
def s14b(t, T, u):
    interior(.57+.45*ss(u, 0, .62), lerp(.75, 1, u)); b = ss(u, .62, .74); C.pose((-.72, -1.0, H+.03), lerp(-.55, -.25, ss(u, .4, .6)), hip=.05*abs(math.sin(t*6))*b, hands=dict(L=mv((.245, .02, .02), (.40, -.10, .78), b), R=mv((-.245, .02, .02), (-.40, -.10, .78), b)), look=(lerp(-.7, .1, ss(u, .4, .6)), -.05), t=t)
    k = ss(u); cam_at(mv((-.45, -3.0, 5.75), (.25, -3.02, 5.45), k), mv((-2.35, .9, 4.9), (-2.1, .9, 4.95), k), 76); motes((0, -1, 5), t, None, False)
def s15(t, T, u):
    env('golden', 'dusk', ss(u, 0, .75)); built(10, lights=.08+.95*ss(u, .12, .85)); lamps(ss(u, .3, .98)*1.2, ss(u, .3, .8)*1.3); setv(GLASSGLOW.inputs[1], .35*ss(u, .3, .8))
    p = V((.75, -4.0, H)); tg = V((.70, Y0-.25, H+2.02)); e = ss(t, .1, .9); f = ss(t, 1.4, 2.1); L = PIECES['lights'][6][0]; vis(L, False)
    C.pose(p, lerp(math.pi, .15, f), hip=.0, wh=None if f > .02 else dict(R=mv((.95, -3.7, H+1.0), tg, e)), hands=dict(R=mv((-.30, -.2, .6), (-.245, .02, .02), f), L=(.245, .02, .02)), look=(0, lerp(-.3, -.05, f)), t=t); vis(LANT, True); LANT.mw = M.Translation(((C.tip['R'] if f < .02 else tg)-V((0, 0, .30)))) if e < 1 else M.Translation(tg-V((0, 0, .27)))
    k = ss(u); cam_at(mv((3.4, -9.6, 5.5), (-3.6, -14.8, 5.9), k), mv((.9, -3.7, 5.35), (0, -3, 5.4), k), 52); motes((0, -7, 4), t, 'fire', False)
def s16(t, T, u):
    env('dusk'); ks = .25+.0*u; built(11); lamps(1.3, 1.5); setv(GLASSGLOW.inputs[1], .45); k = ss(u*.92+.04); a = lerp(-.55, .62, k); wave((-1.0, -4.55, H), a, t)
    r = lerp(15.5, 27, k); cam_at((r*math.sin(a), -2-r*math.cos(a), lerp(5.6, 14.0, k)), (0, lerp(-3, -1, k), lerp(5.4, 7.4, k)), lerp(50, 52, k)); motes((0, -9, 4), t, 'fire', False)
    for i, b in enumerate(BIRD):
        c = V((-14+t*2.6-i*1.1, 10+i*1.3, 19+.7*math.sin(i*2.1)-abs(i-2)*.4)); f = .5*math.sin(t*9+i)
        for s, w in zip((-1, 1), b): w.hid = False; w.mw = M.Translation(c) @ M.Rotation(-math.pi/2, 4, 'Z') @ M.Rotation(-s*f, 4, 'Y')
SHOTS = [(s01, 4.0), (s02, 4.4), (s03, 3.0), (s04, 5.2), (s05, 3.4), (s06, 2.8), (s07, 3.4), (s08, 4.0), (s09, 4.0), (s10, 3.6), (s11, 3.4), (s12, 3.6), (s13, 3.8), (s14, 3.0), (s14b, 3.6), (s15, 4.6), (s16, 7.4)]
def setf(i, fr): fn, T = SHOTS[i]; n = round(T*FPS); reset(); fn(fr/FPS, T, fr/(n-1)); flush()
def prep(i):
    n = round(SHOTS[i][1]*FPS); cs = []
    for f in np.linspace(0, n-1, 14).astype(int): setf(i, int(f)); cs.append((CP.copy(), CT.copy()))
    for o in TREES:
        p = o.location; s = o.scale.x; bush = o.name.startswith('bush'); rad, ht = (1.0*s+.5, 1.2*s) if bush else (3.6*s, 13*s); hd = False
        for c, t in cs:
            a = V((c.x, c.y)); d = V((t.x, t.y))-a; q = V((p.x, p.y))-a; k = cl(q.dot(d)/max(d.length_squared, .01), 0, .97); z = lerp(c.z, t.z, k)
            if (q-d*k).length < rad+(1.2+1.6*k)*(not bush) and z-(1 if bush else 3) < ht+p.z: hd = True
        o.hid = hd
        if i in (13, 14): o.hid = hd or p.y < -4
    scene.cycles.use_light_tree = False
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
