"""Character rig, sky, camera and light helpers, shared by the library film. Copied from treehouse/film.py."""
import sys, os, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "treehouse"))
import world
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
def cam_at(pos, tgt, fov=45, roll=0):
    d = V(tgt)-V(pos); CAM.mw = M.Translation(pos) @ d.to_track_quat('-Z', 'Y').to_matrix().to_4x4() @ M.Rotation(roll, 4, 'Z'); cam.angle_y = math.radians(fov); global CP, CT; CP, CT = V(pos), V(tgt)
def mv(a, b, k): return V(a).lerp(V(b), k)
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
