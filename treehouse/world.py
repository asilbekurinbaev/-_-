"""Scene building: materials, forest, hero tree, treehouse parts, furniture."""
import bpy, bmesh, math, random
import numpy as np
from mathutils import Vector as V, Matrix as M, noise
R = random.Random(7)
H = 4.0            # platform height
HERO = True        # False leaves the clearing empty
FOOT = []          # [(x0, x1, y0, y1)]: grass in rect i becomes a separate object, 'grass_i'
scene = bpy.context.scene
for o in list(bpy.data.objects): bpy.data.objects.remove(o)
MATS = {}

# ---------- materials ----------
def fog_group():
    g = bpy.data.node_groups.new('Fog', 'ShaderNodeTree')
    g.interface.new_socket('S', in_out='INPUT', socket_type='NodeSocketShader')
    g.interface.new_socket('S', in_out='OUTPUT', socket_type='NodeSocketShader')
    n, l = g.nodes, g.links
    i, o = n.new('NodeGroupInput'), n.new('NodeGroupOutput')
    cd = n.new('ShaderNodeCameraData'); mr = n.new('ShaderNodeMapRange')
    mr.inputs[1].default_value = 16; mr.inputs[2].default_value = 95
    mr.inputs[3].default_value = 0; mr.inputs[4].default_value = .66
    em = n.new('ShaderNodeEmission'); em.name = 'FOG'; mx = n.new('ShaderNodeMixShader')
    l.new(cd.outputs['View Distance'], mr.inputs[0]); l.new(mr.outputs[0], mx.inputs[0])
    l.new(i.outputs[0], mx.inputs[1]); l.new(em.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], o.inputs[0])
    return g, em
FOG, FOGEM = fog_group()

def mat(name, col, rough=.6, metal=0, emit=0, kind=None, col2=None, scale=1.0, bump=.3, var=.0):
    if name in MATS: return MATS[name]
    m = bpy.data.materials.new(name); MATS[name] = m
    try: m.use_nodes = True
    except Exception: pass
    n, l = m.node_tree.nodes, m.node_tree.links
    n.clear(); out = n.new('ShaderNodeOutputMaterial'); f = n.new('ShaderNodeGroup'); f.node_tree = FOG
    l.new(f.outputs[0], out.inputs[0]); c4 = (*col, 1)
    if emit:
        e = n.new('ShaderNodeEmission'); e.name = 'E'; e.inputs[0].default_value = c4; e.inputs[1].default_value = emit
        l.new(e.outputs[0], f.inputs[0])
        try: m.cycles.emission_sampling = 'NONE'
        except Exception: pass
        return m
    matte = rough >= .8 and not metal      # plain diffuse is much cheaper to trace
    b = n.new('ShaderNodeBsdfDiffuse' if matte else 'ShaderNodeBsdfPrincipled'); CK = 'Color' if matte else 'Base Color'
    if not matte: b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal
    b.inputs[CK].default_value = c4
    l.new(b.outputs[0], f.inputs[0])
    if kind:
        tc = n.new('ShaderNodeTexCoord'); mp = n.new('ShaderNodeMapping'); oi = n.new('ShaderNodeObjectInfo')
        l.new(tc.outputs['Object'], mp.inputs[0])
        nz = n.new('ShaderNodeTexNoise'); nz.inputs['Detail'].default_value = 1
        mx = n.new('ShaderNodeMix'); mx.data_type = 'RGBA'
        A, B, F = mx.inputs[6], mx.inputs[7], mx.inputs[0]
        A.default_value = c4; B.default_value = (*(col2 or [c*.5 for c in col]), 1)
        src = nz.outputs[0]
        if kind == 'wood':      # grain runs along local X
            mp.inputs['Scale'].default_value = (1.1*scale, 16*scale, 16*scale); nz.inputs['Scale'].default_value = 1.5
            nz.inputs['Distortion'].default_value = 1.2
            ad = n.new('ShaderNodeVectorMath'); sc = n.new('ShaderNodeVectorMath'); sc.operation = 'SCALE'
            sc.inputs[0].default_value = (37, 91, 53); l.new(oi.outputs['Random'], sc.inputs['Scale'])
            l.new(mp.outputs[0], ad.inputs[0]); l.new(sc.outputs[0], ad.inputs[1]); l.new(ad.outputs[0], nz.inputs['Vector'])
        elif kind == 'bark':
            mp.inputs['Scale'].default_value = (5*scale, 5*scale, .8*scale); nz.inputs['Scale'].default_value = 1
            nz.inputs['Distortion'].default_value = .8; l.new(mp.outputs[0], nz.inputs['Vector'])
        else:
            nz.inputs['Scale'].default_value = scale; l.new(mp.outputs[0], nz.inputs['Vector'])
        r = n.new('ShaderNodeMapRange'); r.inputs[1].default_value = .36; r.inputs[2].default_value = .66
        l.new(src, r.inputs[0]); l.new(r.outputs[0], F)
        cout = mx.outputs[2]
        if var:
            hs = n.new('ShaderNodeHueSaturation'); vr = n.new('ShaderNodeMapRange')
            vr.inputs[3].default_value = 1-var; vr.inputs[4].default_value = 1+var
            l.new(oi.outputs['Random'], vr.inputs[0]); l.new(vr.outputs[0], hs.inputs['Value']); l.new(cout, hs.inputs['Color']); cout = hs.outputs[0]
        l.new(cout, b.inputs[CK])
        if bump:
            bp = n.new('ShaderNodeBump'); bp.inputs['Strength'].default_value = bump; bp.inputs['Distance'].default_value = .03
            l.new(src, bp.inputs['Height']); l.new(bp.outputs[0], b.inputs['Normal'])
    return m

def leafmat(name, c1, c2):
    m = mat(name, c1, .9, kind='n', col2=c2, scale=.9, bump=0, var=.18)
    n, l = m.node_tree.nodes, m.node_tree.links
    b = next(x for x in n if x.type == 'BSDF_DIFFUSE'); f = next(x for x in n if x.type == 'GROUP')
    col = b.inputs['Color'].links[0].from_socket
    t = n.new('ShaderNodeBsdfTranslucent'); mx = n.new('ShaderNodeMixShader'); mx.inputs[0].default_value = .4
    l.new(col, t.inputs[0]); l.new(b.outputs[0], mx.inputs[1]); l.new(t.outputs[0], mx.inputs[2]); l.new(mx.outputs[0], f.inputs[0])
    return m

WOOD = mat('wood', (.60, .33, .14), .55, kind='wood', col2=(.33, .15, .055), var=.16)
WOODL = mat('woodL', (.78, .52, .27), .55, kind='wood', col2=(.55, .31, .13), var=.12)
WOODD = mat('woodD', (.27, .13, .06), .55, kind='wood', col2=(.13, .055, .025), var=.12)
BARK = mat('bark', (.30, .185, .105), .9, kind='bark', col2=(.10, .055, .03), bump=1.0)
BARK2 = mat('bark2', (.25, .16, .10), .9, kind='bark', col2=(.10, .06, .035), scale=1.4, bump=.5)
METAL = mat('metal', (.10, .19, .23), .32, .75, kind='n', col2=(.07, .14, .17), scale=2, bump=0, var=.08)
STEEL = mat('steel', (.6, .62, .65), .3, .9)
BLACK = mat('black', (.03, .03, .035), .4, .4)
LEAF = leafmat('leaf', (.20, .46, .06), (.09, .27, .035))
LEAF2 = leafmat('leaf2', (.13, .36, .06), (.055, .19, .04))
LEAF3 = leafmat('leaf3', (.33, .50, .08), (.15, .33, .045))
PINE = leafmat('pine', (.06, .23, .10), (.03, .12, .06))
GROUND = mat('ground', (.13, .27, .05), .95, kind='n', col2=(.07, .16, .03), scale=.5, bump=0)
PATHM = mat('path', (.42, .29, .17), .95, kind='n', col2=(.28, .18, .10), scale=2.2, bump=0)
ROCK = mat('rock', (.38, .38, .36), .85, kind='n', col2=(.22, .23, .21), scale=2, bump=0)
WHITE = mat('white', (.86, .84, .79), .6)
CREAM = mat('cream', (.85, .72, .53), .8)
TEAL = mat('teal', (.05, .28, .32), .8)
RED = mat('red', (.62, .10, .05), .6)
YEL = mat('yellow', (.9, .55, .06), .6)
BULB = mat('bulb', (1, .62, .24), emit=12)
GLOWWIN = mat('glowwin', (1, .6, .25), emit=0.001)
HOLO = mat('holo', (.18, .75, 1), emit=3.5)
SPARK = mat('spark', (1, .55, .15), emit=14)
MOTE = mat('mote', (1, .85, .45), emit=5)
def glassmat():
    m = mat('glass', (.5, .7, .8), .05)
    n, l = m.node_tree.nodes, m.node_tree.links; f = next(x for x in n if x.type == 'GROUP')
    t = n.new('ShaderNodeBsdfTransparent'); g = n.new('ShaderNodeBsdfGlossy'); g.inputs['Roughness'].default_value = .03
    e = n.new('ShaderNodeEmission'); e.name = 'GLOW'; e.inputs[0].default_value = (1, .6, .25, 1); e.inputs[1].default_value = 0
    t.inputs[0].default_value = (.86, .94, .97, 1)
    a = n.new('ShaderNodeMixShader'); a.inputs[0].default_value = .16; ad = n.new('ShaderNodeAddShader')
    l.new(t.outputs[0], a.inputs[1]); l.new(g.outputs[0], a.inputs[2]); l.new(a.outputs[0], ad.inputs[0]); l.new(e.outputs[0], ad.inputs[1])
    l.new(ad.outputs[0], f.inputs[0]); m.cycles.emission_sampling = 'NONE'
    return m, e
GLASS, GLASSGLOW = glassmat()
def raymat():
    m = mat('ray', (1, .85, .5), emit=1); n, l = m.node_tree.nodes, m.node_tree.links
    out = next(x for x in n if x.type == 'OUTPUT_MATERIAL'); e = n['E']; t = n.new('ShaderNodeBsdfTransparent'); a = n.new('ShaderNodeAddShader')
    tc = n.new('ShaderNodeTexCoord'); sx = n.new('ShaderNodeSeparateXYZ'); l.new(tc.outputs['UV'], sx.inputs[0])
    # soft across width (x), fades along length (y)
    def mth(op, a_, b_):
        q = n.new('ShaderNodeMath'); q.operation = op
        for k, v_ in enumerate((a_, b_)):
            if hasattr(v_, 'links'): l.new(v_, q.inputs[k])
            else: q.inputs[k].default_value = v_
        return q.outputs[0]
    w = mth('SINE', mth('MULTIPLY', sx.outputs[0], math.pi), 0); w = mth('POWER', w, 2)
    h = mth('SINE', mth('MULTIPLY', sx.outputs[1], math.pi), 0)
    l.new(mth('MULTIPLY', mth('MULTIPLY', w, h), .20), e.inputs[1])
    l.new(e.outputs[0], a.inputs[0]); l.new(t.outputs[0], a.inputs[1]); l.new(a.outputs[0], out.inputs[0]); return m
RAY = raymat()

# ---------- mesh helpers ----------
def obj(name, me, mt=None, mw=None, smooth=False):
    if mt and not me.materials: me.materials.append(mt)
    if smooth: me.polygons.foreach_set('use_smooth', [True]*len(me.polygons))
    o = bpy.data.objects.new(name, me); scene.collection.objects.link(o)
    if mw is not None: o.matrix_world = mw
    return o
def npmesh(name, verts, faces):
    me = bpy.data.meshes.new(name); verts = np.asarray(verts, np.float32); faces = np.asarray(faces, np.int32); k = faces.shape[1]
    me.vertices.add(len(verts)); me.vertices.foreach_set('co', verts.ravel())
    me.loops.add(faces.size); me.loops.foreach_set('vertex_index', faces.ravel())
    me.polygons.add(len(faces)); me.polygons.foreach_set('loop_start', np.arange(0, faces.size, k)); me.update(calc_edges=True); return me
_box = {}
def boxmesh(x, y, z, mt, bev=.012):
    key = (round(x, 3), round(y, 3), round(z, 3), mt.name)
    if key in _box: return _box[key]
    bm = bmesh.new(); bmesh.ops.create_cube(bm, size=1); bmesh.ops.scale(bm, vec=(x, y, z), verts=bm.verts)
    b = min(bev, x*.3, y*.3, z*.3); bmesh.ops.bevel(bm, geom=bm.edges[:], offset=b, segments=1, affect='EDGES')
    me = bpy.data.meshes.new('box'); bm.to_mesh(me); bm.free(); me.materials.append(mt); _box[key] = me; return me
def box(c, d, mt, rot=None, bev=.012, name='box'):
    m = M.Translation(c)
    if rot is not None: m = m @ rot.to_4x4()
    return obj(name, boxmesh(*d, mt, bev), None, m)
def beam_mw(a, b):
    a, b = V(a), V(b); x = (b-a).normalized(); up = V((0, 0, 1)) if abs(x.z) < .95 else V((0, 1, 0))
    y = up.cross(x).normalized(); z = x.cross(y)
    return M.Translation((a+b)/2) @ M((x, y, z)).transposed().to_4x4()
def beam(a, b, w, h, mt, bev=.015):
    return obj('beam', boxmesh((V(b)-V(a)).length, w, h, mt, bev), None, beam_mw(a, b))
def lathe(profile, seg=24, sy=1.0, name='lathe', rf=None):
    vs, fs = [], []
    for r, z in profile:
        for i in range(seg):
            a = 2*math.pi*i/seg; rr = r*(rf(a, z) if rf else 1); vs.append((rr*math.cos(a), rr*math.sin(a)*sy, z))
    n = len(profile)
    for j in range(n-1):
        for i in range(seg): k = (i+1) % seg; fs.append((j*seg+i, j*seg+k, (j+1)*seg+k, (j+1)*seg+i))
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs+[tuple(range(seg-1, -1, -1)), tuple((n-1)*seg+i for i in range(seg))]); return me
def ball(rx, ry, rz, seg=24):
    bm = bmesh.new(); bmesh.ops.create_uvsphere(bm, u_segments=seg, v_segments=seg*2//3, radius=1); bmesh.ops.scale(bm, vec=(rx, ry, rz), verts=bm.verts)
    me = bpy.data.meshes.new('ball'); bm.to_mesh(me); bm.free(); return me
def capsule(r1, r2, L, seg=20):
    p = [(max(1e-3, r1*math.cos(a)), r1*math.sin(a)) for a in np.linspace(math.pi/2, 0, 7)]
    p += [(max(1e-3, r2*math.cos(a)), -L-r2*math.sin(a)) for a in np.linspace(0, math.pi/2, 7)]
    return lathe(p[::-1], seg)
def tube(pts, rads, seg=10):
    vs, fs = [], []; pts = [V(p) for p in pts]
    for j, p in enumerate(pts):
        d = (pts[min(j+1, len(pts)-1)]-pts[max(j-1, 0)]).normalized(); u = d.cross(V((.3, .1, 1))).normalized(); w = d.cross(u)
        for i in range(seg): a = 2*math.pi*i/seg; vs.append(p+(u*math.cos(a)+w*math.sin(a))*rads[j])
    for j in range(len(pts)-1):
        for i in range(seg): k = (i+1) % seg; fs.append((j*seg+i, j*seg+k, (j+1)*seg+k, (j+1)*seg+i))
    me = bpy.data.meshes.new('tube'); me.from_pydata(vs, [], fs); return me

# ---------- ground ----------
def pathx(y): return 1.3*math.sin((y+6)*.23)+.8 if y < -6 else .8
def gh(x, y):
    r = math.hypot(x, y); s = max(0, min(1, (r-17)/28)); s = s*s*(3-2*s)
    s *= max(0, min(1, (abs(x-pathx(y))-2)/6)) if y < 0 else 1
    return s*(2.2+3.0*noise.noise(V((x*.05, y*.05, 3))))+.05*noise.noise(V((x*.5, y*.5, 0)))
def build_ground():
    n = 180; g = np.linspace(-1, 1, n); c = np.sign(g)*np.abs(g)**1.6*110
    vs = [(x, y, gh(x, y)) for y in c for x in c]
    fs = [(j*n+i, j*n+i+1, (j+1)*n+i+1, (j+1)*n+i) for j in range(n-1) for i in range(n-1)]
    obj('ground', npmesh('ground', vs, fs), GROUND, smooth=True)
    ys = np.linspace(-60, -5.5, 140); vs = []
    for y in ys:
        w = .85+.18*noise.noise(V((y*.7, 0, 0)))
        for k in (-1, -.5, 0, .5, 1): vs.append((pathx(y)+k*w, y, gh(pathx(y)+k*w, y)+.035*(1-k*k)+.004))
    fs = [(j*5+i, j*5+i+1, (j+1)*5+i+1, (j+1)*5+i) for j in range(len(ys)-1) for i in range(4)]
    obj('path', npmesh('path', vs, fs), PATHM, smooth=True)
    # grass blades, denser near the action
    rs = np.random.RandomState(3); N = 150000; N2 = 70000
    r = 34*np.sqrt(rs.rand(N))**1.15; a = rs.rand(N)*2*np.pi; x, y = r*np.cos(a), r*np.sin(a)
    ye = -26-34*rs.rand(N2); xe = np.array([pathx(q) for q in ye])+rs.normal(size=N2)*6; x, y = np.r_[x, xe], np.r_[y, ye]; r = np.r_[r, np.full(N2, 30.)]; N += N2
    px = np.array([pathx(t) for t in y]); keep = ~((np.abs(x-px) < .85+.25*rs.rand(N)) & (y < -5.3)) & (r > 1.7); x, y = x[keep], y[keep]; N = len(x)
    z = np.array([gh(p, q) for p, q in zip(x, y)]); h = .13+.2*rs.rand(N)**2; w = .012+.012*rs.rand(N); t = rs.rand(N)*2*np.pi
    lx, ly = np.cos(t), np.sin(t); b = rs.rand(N)*2*np.pi; bx, by = np.cos(b)*h*.45, np.sin(b)*h*.45
    P = np.stack([np.stack([x-lx*w, y-ly*w, z-.02], 1), np.stack([x+lx*w, y+ly*w, z-.02], 1),
                  np.stack([x+lx*w*.7+bx*.35, y+ly*w*.7+by*.35, z+h*.6], 1), np.stack([x+bx, y+by, z+h], 1)], 1).reshape(-1, 3)
    gm = leafmat('grassm', (.30, .52, .07), (.13, .33, .04)); rest = np.ones(N, bool); V4 = P.reshape(-1, 4, 3)
    def patch(nm, k): v = V4[k]; obj(nm, npmesh(nm, v.reshape(-1, 3), np.arange(len(v)*4).reshape(-1, 4)), gm)
    for i, (x0, x1, y0, y1) in enumerate(FOOT): q = rest & (x > x0) & (x < x1) & (y > y0) & (y < y1); rest &= ~q; patch('grass_%d' % i, q)
    patch('grass', rest)

# ---------- trees ----------
def cluster_np(seed, n, size, squash=.8):
    rs = np.random.RandomState(seed); d = rs.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]
    c = d*(.72+.33*rs.rand(n))[:, None]; nn = d+rs.normal(size=(n, 3))*.55; nn /= np.linalg.norm(nn, axis=1)[:, None]
    u = np.cross(nn, rs.normal(size=(n, 3))); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(nn, u); s = size*(.7+.6*rs.rand(n))[:, None]
    P = np.stack([c-u*s, c-v*s*.55+nn*s*.12, c+u*s, c+v*s*.55+nn*s*.12], 1).reshape(-1, 3); P[:, 2] *= squash
    return P, np.arange(n*4).reshape(-1, 4)
def leafcluster(seed, n, size):
    P, F = cluster_np(seed, n, size); bp = ball(.74, .74, .59, 14); vs = [v.co[:] for v in bp.vertices]
    me = bpy.data.meshes.new('cl'); me.from_pydata([tuple(p) for p in P]+vs, [], [tuple(f) for f in F]+[tuple(i+len(P) for i in p.vertices) for p in bp.polygons]); return me
TREES = []; HCL = []
def build_trees():
    cl = [[leafcluster(i, 520, .13) for i in range(3)] for _ in range(1)][0]
    def tree_mesh(seed, pine):
        r = random.Random(seed); vs, fs, mi = [], [], []
        def add(me, m, idx):
            o = len(vs); vs.extend((m @ v.co)[:] for v in me.vertices)
            for p in me.polygons: fs.append(tuple(i+o for i in p.vertices)); mi.append(idx)
        h = r.uniform(9, 13); bx, by = r.uniform(-.7, .7), r.uniform(-.7, .7)
        add(tube([(0, 0, -.5), (0, 0, .6), (bx*.4, by*.4, h*.4), (bx, by, h*.85)], [.5, .32, .24, .08], 9), M(), 0)
        if pine:
            for k in range(8):
                f = k/7; rad = 2.5*(1-f)+.35; z = h*(.2+.8*f)
                P, F = cluster_np(seed*9+k, 330, .16, 1); me = npmesh('p', P, F)
                add(me, M.Translation((bx*f, by*f, z)) @ M.Diagonal((rad, rad, .75, 1)), 1)
                add(lathe([(rad*.8, -.35), (.05, .7)], 12), M.Translation((bx*f, by*f, z)), 1)
        else:
            for k in range(11):
                a = r.uniform(0, 6.28); q = r.uniform(.3, 2.0); s = r.uniform(1.3, 2.1); z = h*r.uniform(.58, 1.0)
                add(cl[k % 3], M.Translation((bx+q*math.cos(a), by+q*math.sin(a), z)) @ M.Rotation(a, 4, 'Z') @ M.Scale(s, 4), 1)
        me = bpy.data.meshes.new('tree'); me.from_pydata(vs, [], fs); me.polygons.foreach_set('material_index', mi)
        me.materials.append(BARK2); me.materials.append(PINE if pine else [LEAF, LEAF2, LEAF3][seed % 3]); return me
    var = [tree_mesh(i, i in (3, 6)) for i in range(7)]; pos = []; tries = 0
    while len(pos) < 330 and tries < 14000:
        tries += 1; r = 12+58*R.random()**.8; a = R.uniform(0, 6.283); x, y = r*math.cos(a), r*math.sin(a)
        if y < 0 and abs(x-pathx(y)) < 3.2: continue
        if y < 3 and abs(x) < 7.5 and y > -17: continue
        if any((x-p)**2+(y-q)**2 < 9 for p, q in pos): continue
        pos.append((x, y)); s = R.uniform(.85, 1.3)
        TREES.append(obj('tree', R.choice(var), None, M.Translation((x, y, gh(x, y))) @ M.Rotation(R.uniform(0, 6), 4, 'Z') @ M.Scale(s, 4)))
    if HERO: build_hero()
    build_under()
def build_hero():
    def rf(a, z): return 1+(.20*math.sin(5*a+.6)+.10*math.sin(9*a+2))*math.exp(-z*.75)+.035*math.sin(7*a+z*.7)+.02*math.sin(13*a-z)
    prof = [(2.35, -.4), (2.0, .05), (1.62, .4), (1.38, .9), (1.2, 1.7), (1.08, 3), (1.0, 5), (.93, 7), (.86, 9), (.74, 11), (.55, 13), (.3, 15.5)]
    zz = np.linspace(-.4, 15.5, 60); rr = np.interp(zz, [p[1] for p in prof], [p[0] for p in prof])
    obj('hero', lathe(list(zip(rr, zz)), 64, rf=rf), BARK, smooth=True)
    for k in range(7):   # roots
        a = k*.9+.3; L = R.uniform(1.8, 3.0)
        if abs(math.atan2(math.sin(a+1.57), math.cos(a+1.57))) < .3: continue
        pts = [(math.cos(a+.15*q)*(1.2+L*q), math.sin(a+.15*q)*(1.2+L*q), .55*(1-q)**2-.12*q) for q in np.linspace(0, 1, 7)]
        obj('root', tube(pts, [.42*(1-q)+.06 for q in np.linspace(0, 1, 7)]), BARK, smooth=True)
    big = [leafcluster(20+i, 900, .105) for i in range(4)]
    def cl_at(p, s):
        o = obj('hcl', big[len(HCL) % 4] if len(HCL) % 5 else big[0], LEAF, None); o.data.materials.clear() if not o.data.materials else None
        mw = M.Translation(p) @ M.Rotation(R.uniform(0, 6), 4, 'Z') @ M.Diagonal((s, s, s*.85, 1)); o.matrix_world = mw; HCL.append((o, mw.copy(), R.uniform(0, 6)))
    for i, b in enumerate(big): b.materials.append([LEAF, LEAF, LEAF3, LEAF][i])
    for k in range(12):
        a = k*2.4+.4; z0 = 9.3+k*.42; L = R.uniform(4.2, 6.2)*(1-.035*k); e = V((math.cos(a)*L, math.sin(a)*L, z0+R.uniform(1.6, 3)))
        s = V((0, 0, z0)); m1 = s.lerp(e, .5)+V((0, 0, -.35)); pts = [(s*(1-t)**2+m1*2*t*(1-t)+e*t*t) for t in np.linspace(0, 1, 8)]
        obj('br', tube(pts, [.34*(1-t)+.07 for t in np.linspace(0, 1, 8)]), BARK, smooth=True); cl_at(e, 2.1); cl_at(pts[5]+V((R.uniform(-1, 1), R.uniform(-1, 1), .9)), 1.7)
    for k in range(80):
        ph = math.acos(1-1.45*(k+.5)/80); a = k*2.39996; q = R.uniform(.78, 1.05)
        p = V((7.0*math.sin(ph)*math.cos(a)*q, 7.0*math.sin(ph)*math.sin(a)*q, 13.0+5.2*math.cos(ph)*q))
        if p.z < 11.3 and math.hypot(p.x, p.y) < 4.6: continue
        cl_at(p, R.uniform(1.5, 2.2))
def build_under():
    bush = leafcluster(50, 380, .16); bush.materials.append(LEAF2); bush2 = leafcluster(51, 380, .16); bush2.materials.append(LEAF3)
    for k in range(330):
        r = R.uniform(7, 40); a = R.uniform(0, 6.283); x, y = r*math.cos(a), r*math.sin(a)
        if k > 170: y = R.uniform(-58, -12); x = pathx(y)+R.choice((-1, 1))*R.uniform(2.6, 14)
        if (y < 0 and abs(x-pathx(y)) < 1.9) or (abs(x) < 6.5 and -12 < y < 4): continue
        s = R.uniform(.35, .9); TREES.append(obj('bush', R.choice((bush, bush2)), None, M.Translation((x, y, gh(x, y)+s*.3)) @ M.Rotation(R.uniform(0, 6), 4, 'Z') @ M.Scale(s, 4)))
    rk = bpy.data.meshes.new('rock'); bm = bmesh.new(); bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1)
    for v in bm.verts: v.co *= 1+.35*noise.noise(v.co*1.3)
    bm.to_mesh(rk); bm.free(); rk.materials.append(ROCK)
    for k in range(60):
        y = R.uniform(-30, -5); x = pathx(y)+R.choice((-1, 1))*R.uniform(1.1, 6); s = R.uniform(.08, .42)
        a = R.uniform(0, 6)
        if -6.2-s < x < -2.2+s and -9.3-s < y < -5.9+s: continue  # keep the material piles clear
        obj('rock', rk, None, M.Translation((x, y, gh(x, y)+s*.2)) @ M.Rotation(a, 4, 'Z') @ M.Diagonal((s, s*.8, s*.6, 1)), True)
    # flowers
    for ci, c in enumerate([(.9, .85, .9), (.95, .5, .08), (.55, .25, .8), (.95, .3, .4)]):
        vs, fs = [], []
        for k in range(130):
            y = R.uniform(-28, 5); x = R.uniform(-13, 13); 
            if (y < 0 and abs(x-pathx(y)) < 1) or math.hypot(x, y) < 2.4: continue
            z = gh(x, y)+R.uniform(.2, .32); q = R.uniform(.035, .06)
            for p in range(5):
                a = p*1.2566; o = len(vs); u = V((math.cos(a), math.sin(a), .35)); w = V((-math.sin(a), math.cos(a), 0))
                vs += [(x, y, z), tuple(V((x, y, z))+u*q+w*q*.5), tuple(V((x, y, z))+u*q*1.7), tuple(V((x, y, z))+u*q-w*q*.5)]; fs.append((o, o+1, o+2, o+3))
        obj('flw', npmesh('flw', vs, fs), mat('fl%d' % ci, c, .6))

# ---------- treehouse pieces: (obj, final matrix, stage, order, offset) ----------
PIECES = {}
def P(stage, o, off=(0, 0, 2.5), spin=0.0): PIECES.setdefault(stage, []).append([o, o.matrix_world.copy() if o.parent is None else None, V(off), spin])
WX, Y0, Y1, WH = 3.3, -3.2, 1.6, 2.6; RIDGE = 4.6
def build_house():
    for x in (-4.2, 4.2):
        for y in (-4.8, 1.9): P('frame', beam((x, y, -.2), (x, y, H-.3), .28, .28, WOODD), (0, 0, 5))
    for y in (-4.8, -1.45, 1.45): P('frame', beam((-4.6, y, H-.42), (4.6, y, H-.42), .2, .26, WOODD), (-5 if y < -2 else 5, 0, .6))
    for x in (-4.2, -1.45, 1.45, 4.2): P('frame', beam((x, -5.2, H-.18), (x, 2.2, H-.18), .18, .22, WOODD), (0, 0, 3))
    for x, y in ((-3.6, -1.45), (3.6, -1.45), (-3.4, 1.45), (3.4, 1.45), (-1.45, -4.4), (1.45, -4.4)):
        P('frame', beam((x*.24, y*.24, 1.5), (x, y, H-.5), .18, .2, WOODD), (x*.8, y*.8, -.5))
    n = 25; w = 7.4/n
    for i in range(n):
        y = -5.2+w*(i+.5)
        if abs(y) < .95:
            for s in (-1, 1): P('floor', box((s*2.72, y, H-.03), (3.76, w-.012, .07), WOOD), (0, 0, 1.6), .15*s)
        else: P('floor', box((0, y, H-.03), (9.2, w-.012, .07), WOOD), (0, 0, 1.8), .12)
    # stairs
    ns = 15; a, b = V((0, -9.9, 0)), V((0, -5.2, H))
    for x in (2.6, 3.8): P('stairs', beam((x, a.y, .0), (x, b.y, H-.12), .09, .3, WOODD), (0, -2, 2))
    for i in range(ns):
        q = a.lerp(b, (i+.7)/ns); P('stairs', box((3.2, q.y, q.z), (1.2, .33, .06), WOOD), (1.6, 0, 1))
    for x in (2.56, 3.84):
        for i in range(5): q = a.lerp(b, (i+.4)/5); P('stairs', beam((x, q.y, q.z-.1), (x, q.y, q.z+.95), .07, .07, WOODD), (0, 0, 1.2))
        P('stairs', beam((x, a.y+.2, 1.2), (x, b.y, H+1.0), .08, .08, WOODL), (0, 0, 1.2))
    # walls
    nr = 10; rh = WH/nr
    def row(axis, c, lo, hi, z, holes, off):
        segs = [(lo, hi)]
        for h0, h1, z0, z1 in holes:
            if z0-.02 < z < z1+.02:
                ns_ = []
                for p, q in segs:
                    if h1 <= p or h0 >= q: ns_.append((p, q)); continue
                    if h0-p > .05: ns_.append((p, h0))
                    if q-h1 > .05: ns_.append((h1, q))
                segs = ns_
        for p, q in segs:
            m = (p+q)/2
            if axis == 'x': P('walls', box((m, c, H+z), (q-p, .1, rh-.014), WOODL), off)
            else: P('walls', box((c, m, H+z), (q-p, .1, rh-.014), WOODL, M.Rotation(math.pi/2, 3, 'Z')), off)
    for x in (-WX, WX):
        for y in (Y0, Y1): P('walls', beam((x, y, H), (x, y, H+WH), .2, .2, WOODD), (0, 0, 2))
    for r in range(nr):
        z = rh*(r+.5)
        row('x', Y0, -WX, WX, z, [(1.0, 2.2, 0, 2.1), (-2.5, -.2, .75, 2.1)], (0, -2.2, .5)); row('y', -WX, Y0, Y1, z, [(-2.4, -.6, .75, 2.1)], (-2.2, 0, .5))
        row('y', WX, Y0, Y1, z, [(-2.4, -.6, .75, 2.1)], (2.2, 0, .5)); row('x', Y1, -WX, WX, z, [], (0, 2.2, .5))
    for r in range(7):
        z = WH+rh*(r+.5); hw = WX*(1-(z+rh*.4-WH)/(RIDGE-WH))
        if hw > .1:
            row('x', Y0, -hw, hw, z, [(-.55, .55, 2.9, 3.7)], (0, -2.2, .8)); row('x', Y1, -hw, hw, z, [], (0, 2.2, .8))
    # roof
    ex = 4.0; ez = WH-(ex-WX)*(RIDGE-WH)/WX; L = math.hypot(ex, RIDGE-ez); ang = math.atan2(RIDGE-ez, ex); ry0, ry1 = -4.4, 2.2
    P('roof', beam((0, ry0, H+RIDGE+.02), (0, ry1, H+RIDGE+.02), .16, .24, WOODD), (0, 0, 2.5))
    for y in np.linspace(ry0+.1, ry1-.1, 7):
        for s in (-1, 1): P('roof', beam((s*ex, y, H+ez), (0, y, H+RIDGE), .1, .16, WOODD), (s*1.5, 0, 1.8))
    nb = 11
    for k in range(nb):
        for s in (-1, 1):
            t = (k+.5)/nb; c = V((s*ex*(1-t), (ry0+ry1)/2, H+ez+(RIDGE-ez)*t+.13))
            P('roof', box(c, (ry1-ry0, L/nb-.012, .045), WOOD, M.Rotation(s*ang, 3, 'Y') @ M.Rotation(math.pi/2, 3, 'Z')), (s*1.2, 0, 1.6))
    # corrugated metal sheets
    nc = 7; sw = (ry1-ry0+.2)/nc; cs = 40; vs = []; fs = []
    for j, e in enumerate((-1, 1)):
        for i in range(cs+1): v_ = -sw*.52+i*sw*1.04/cs; vs.append((e*(L/2+.06), v_, .026*math.cos(v_/sw*2*math.pi*6)))
    fs = [(i, i+1, cs+2+i, cs+1+i) for i in range(cs)]; sh = bpy.data.meshes.new('sheet'); sh.from_pydata(vs, [], fs); sh.materials.append(METAL)
    for k in range(nc):
        for s in (-1, 1):
            c = V((s*ex/2, ry0-.1+sw*(k+.5), H+(ez+RIDGE)/2+.2))
            P('metal', obj('sheet', sh, None, M.Translation(c) @ M.Rotation(s*ang, 4, 'Y'), True), (s*2.6, 0, 1.2))
    for s in (-1, 1): P('metal', box((s*.17, (ry0+ry1)/2, H+RIDGE+.18), (ry1-ry0+.25, .4, .025), METAL, M.Rotation(s*ang, 3, 'Y') @ M.Rotation(math.pi/2, 3, 'Z')), (0, 0, 1.5))
    # windows
    def window(stage, c, w, h, rot, off):
        root = bpy.data.objects.new('win', None); scene.collection.objects.link(root); root.matrix_world = M.Translation(c) @ rot.to_4x4()
        parts = [box((0, 0, 0), (w, .02, h), GLASS, bev=.001)]
        for s in (-1, 1): parts += [box((0, 0, s*h/2), (w+.16, .18, .1), WHITE), box((s*w/2, 0, 0), (.1, .18, h+.1), WHITE)]
        parts += [box((0, 0, 0), (.05, .07, h), WHITE), box((0, 0, h*.12), (w, .07, .05), WHITE), box((0, -.1, -h/2-.05), (w+.3, .26, .05), WOODD)]
        for p in parts: p.parent = root
        PIECES.setdefault(stage, []).append([root, root.matrix_world.copy(), V(off), 0]); root['kids'] = 1
    I = M.Rotation(0, 3, 'Z')
    window('window', (-1.35, Y0-.02, H+1.42), 2.3, 1.35, I, (0, -1.6, .2)); window('window', (0, Y0-.02, H+3.3), 1.1, .8, I, (0, -1.6, .4))
    window('window', (-WX-.02, -1.5, H+1.42), 1.8, 1.35, M.Rotation(-math.pi/2, 3, 'Z'), (-1.6, 0, .2)); window('window', (WX+.02, -1.5, H+1.42), 1.8, 1.35, M.Rotation(math.pi/2, 3, 'Z'), (1.6, 0, .2))
    # door hinged at x=1.05
    root = bpy.data.objects.new('door', None); scene.collection.objects.link(root); root.matrix_world = M.Translation((1.05, Y0-.02, H)); D = []
    for i in range(5): D.append(box((.11+.22*i, 0, 1.03), (2.04, .21, .07), WOODD, M.Rotation(math.pi/2, 3, 'Y') @ M.Rotation(math.pi/2, 3, 'X')))
    D += [box((.55, -.05, z), (1.0, .05, .12), WOOD) for z in (.35, 1.7)]+[obj('knob', ball(.045, .045, .045, 12), YEL, M.Translation((.98, -.1, 1.0)), True)]
    for d in D: d.parent = root
    PIECES['door'] = [[root, root.matrix_world.copy(), V((0, -1.8, .1)), 0]]
    for a_, b_ in (((.96, 0), (.96, 2.15)), ((2.24, 0), (2.24, 2.15)), ((.9, 2.15), (2.3, 2.15))): P('door', beam((a_[0], Y0-.05, H+a_[1]), (b_[0], Y0-.05, H+b_[1]), .16, .1, WHITE), (0, -1, .5))
    # railing
    def rail(a, b, k):
        a, b = V(a), V(b); 
        for i in range(k+1): q = a.lerp(b, i/k); P('rail', beam(q, q+V((0, 0, 1.02)), .09, .09, WOODD), (0, 0, 1.2))
        P('rail', beam(a+V((0, 0, 1.03)), b+V((0, 0, 1.03)), .14, .07, WOODL), (0, 0, 1.2))
        for z in (.28, .52, .76): P('rail', beam(a+V((0, 0, z)), b+V((0, 0, z)), .035, .035, STEEL), (0, 0, 1.0))
    rail((-4.5, -5.1, H), (2.5, -5.1, H), 6); rail((3.9, -5.1, H), (4.5, -5.1, H), 1); rail((-4.5, 2.1, H), (-4.5, -5.1, H), 6); rail((4.5, -5.1, H), (4.5, 2.1, H), 6)
    build_furniture(); build_lights()

def grp(stage, c, parts, off=(0, 0, 1.2), rz=0):
    root = bpy.data.objects.new('g', None); scene.collection.objects.link(root); root.matrix_world = M.Translation(c) @ M.Rotation(rz, 4, 'Z')
    for p in parts: p.parent = root
    PIECES.setdefault(stage, []).append([root, root.matrix_world.copy(), V(off), 0])
def bl(c, r, mt, sq=1): return obj('b', ball(r, r, r*sq, 18), mt, M.Translation(c), True)
def cyl(c, r, h, mt, r2=None): return obj('c', lathe([(r, 0), (r if r2 is None else r2, h)], 24), mt, M.Translation(c))
def soft(c, d, mt, b=.07):
    o = box(c, d, mt, bev=b); return o
def plant(s=1.0):
    ps = [cyl((0, 0, 0), .16*s, .3*s, WHITE, .2*s)]
    for k in range(11):
        a = k*2.4; L = (.5+.25*(k % 3))*s; pts = [(math.cos(a)*L*.7*t, math.sin(a)*L*.7*t, .3*s+L*(1.5*t-.75*t*t)) for t in np.linspace(0, 1, 6)]
        ps.append(obj('lf', tube(pts, [.012, .04, .06, .06, .035, .004], 5), LEAF, None, True))
    return ps
def build_furniture():
    F = H+.01; f = 'furn'
    rug = [cyl((0, 0, 0), 1.35, .02, CREAM), cyl((0, 0, .004), 1.15, .02, TEAL), cyl((0, 0, .008), 1.0, .02, CREAM), cyl((0, 0, .012), .35, .02, YEL)]; grp(f, (.35, -1.55, F), rug, (0, 0, 1))
    bed = [box((0, 0, .2), (1.75, 2.2, .24), WOODD), soft((0, 0, .42), (1.65, 2.1, .26), WHITE), soft((0, -.3, .5), (1.72, 1.5, .2), TEAL), soft((0, .38, .585), (1.72, .3, .08), CREAM, .03), box((0, 1.12, .6), (1.8, .1, 1.1), WOOD, bev=.03)]
    bed += [soft((s*.4, .78, .64), (.68, .42, .2), WHITE) for s in (-1, 1)]+[soft((0, .52, .68), (.42, .16, .32), YEL)]
    grp(f, (-2.3, .35, F), bed, (0, 0, 1.5))
    grp(f, (-1.12, 1.15, F), [box((0, 0, .26), (.42, .42, .5), WOODL)]+[cyl((0, 0, .52), .05, .2, YEL), cyl((0, 0, .7), .17, .22, BULB, .1)], (0, 0, 1))
    ch = [soft((0, 0, .32), (.95, .9, .3), YEL), soft((0, .38, .68), (.95, .22, .7), YEL)]+[soft((s*.46, 0, .48), (.18, .85, .42), YEL) for s in (-1, 1)]+[soft((0, .2, .6), (.4, .14, .36), CREAM)]
    ch += [cyl((a, b, 0), .03, .2, WOODD) for a in (-.4, .4) for b in (-.35, .35)]; grp(f, (2.45, -.35, F), ch, (0, 0, 1.4), -.75)
    grp(f, (1.35, -1.35, F), [cyl((0, 0, .38), .42, .05, WOODL), cyl((0, 0, 0), .05, .38, BLACK), cyl((0, 0, 0), .24, .03, BLACK), cyl((.12, .05, .43), .05, .1, RED), box((-.12, -.05, .45), (.26, .2, .04), TEAL)], (0, 0, 1.1))
    sh = [box((0, 0, z), (1.5, .3, .05), WOODD) for z in (.04, .55, 1.05, 1.55, 2.05)]+[box((s*.75, 0, 1.04), (.05, .3, 2.05), WOODD) for s in (-1, 1)]; r = random.Random(4)
    for z in (.06, .57, 1.07, 1.57):
        x = -.68
        while x < .5:
            w = r.uniform(.05, .09); h = r.uniform(.26, .4)
            if r.random() < .82: sh.append(box((x+w/2, 0, z+h/2+.01), (w-.006, .2, h), r.choice((TEAL, RED, YEL, CREAM, WHITE, WOODL)), bev=.004))
            x += w
    grp(f, (2.2, 1.38, F), sh, (0, 0, 1.4)); grp(f, (1.2, 1.15, F), plant(1.0), (0, 0, 1)); grp(f, (-2.95, -2.7, F), plant(1.25), (0, 0, 1))
    pic = [box((0, 0, 0), (.9, .04, .65), WOODD), box((0, -.025, 0), (.8, .02, .55), CREAM), bl((.15, -.03, .08), .1, YEL), box((0, -.035, -.17), (.8, .012, .2), TEAL, bev=.002)]; grp(f, (-2.2, 1.52, F+1.75), pic, (0, -.8, 0))
    pend = [cyl((0, 0, 0), .3, .24, BLACK, .08), bl((0, 0, -.01), .1, BULB), cyl((0, 0, .24), .01, 1.5, BLACK)]; grp(f, (.35, -1.5, H+2.45), pend, (0, 0, 1))
    st = []
    for s in (-1, 1):
        a, b = V((s*3.15, -3.0, H+2.45)), V((s*3.15, 1.45, H+2.45)); pts = []
        for i in range(19): t = i/18; q = a.lerp(b, t); q.z -= .16*abs(math.sin(t*math.pi*3)); pts.append(q); st.append(bl(q-V((0, 0, .05)), .035, BULB))
        st.append(obj('w', tube(pts, [.007]*19, 5), BLACK))
    pts = []
    for i in range(23): t = i/22; q = V((-3.15+6.3*t, 1.48, H+2.5-.18*abs(math.sin(t*math.pi*3)))); pts.append(q); st.append(bl(q-V((0, .02, .05)), .035, BULB))
    st.append(obj('w', tube(pts, [.007]*23, 5), BLACK)); grp(f, (0, 0, 0), st, (0, 0, .4))
LAMPS = []   # (point light, order, power)
def lamp(p, power, order, col=(1, .58, .25), r=.12):
    l = bpy.data.lights.new('pl', 'POINT'); l.color = col; l.energy = 0; l.shadow_soft_size = r; o = bpy.data.objects.new('pl', l); scene.collection.objects.link(o); o.location = p; LAMPS.append((l, power, order, o)); return o
def lantern(): return [cyl((0, 0, 0), .11, .03, BLACK), bl((0, 0, .13), .07, BULB, 1.3), cyl((0, 0, .26), .13, .09, BLACK, .03)]+[cyl((math.cos(a)*.095, math.sin(a)*.095, 0), .009, .27, BLACK) for a in (0, 1.57, 3.14, 4.71)]
def build_lights():
    g = 'lights'
    for x, y in ((-4.5, -5.1), (2.5, -5.1), (3.9, -5.1), (4.5, 2.1), (-4.5, 2.1), (-1, -5.1)): grp(g, (x, y, H+1.08), lantern(), (0, 0, .7))
    for x in (.7, 2.5): grp(g, (x, Y0-.22, H+1.75), lantern(), (0, -.7, 0))
    def string(a, b, n, sag, k):
        a, b = V(a), V(b); st = []; pts = []
        for i in range(n+1): t = i/n; q = a.lerp(b, t); q.z -= sag*abs(math.sin(t*math.pi*k)); pts.append(q); st.append(bl(q-V((0, 0, .06)), .05, BULB))
        st.append(obj('w', tube(pts, [.01]*(n+1), 5), BLACK)); grp(g, (0, 0, 0), st, (0, 0, .5))
    ez = H+2.1; string((-4.0, -4.45, ez), (0, -4.45, H+RIDGE-.12), 14, .16, 3); string((0, -4.45, H+RIDGE-.12), (4.0, -4.45, ez), 14, .16, 3)
    string((-4.0, -4.45, ez), (-4.0, 2.2, ez), 16, .22, 3); string((4.0, -4.45, ez), (4.0, 2.2, ez), 16, .22, 3); string((-4.5, -5.13, H+.9), (2.5, -5.13, H+.9), 22, .2, 5)
    for i in range(5):
        q = V((0, -9.9, 0)).lerp(V((0, -5.2, H)), (i+.4)/5); grp(g, (2.56 if i % 2 else 3.84, q.y, q.z+1.06), lantern(), (0, 0, .6))
    for y in (-11.5, -14, -16.5, -19):
        for s in (-1, 1): grp(g, (pathx(y)+s*1.15, y, gh(pathx(y)+s*1.15, y)), [cyl((0, 0, 0), .03, .5, BLACK)]+[bl((0, 0, .55), .08, BULB)], (0, 0, .5))
    lamp((-3.2, -4.6, H+1.7), 90, .1); lamp((1.6, -4.4, H+2.0), 110, .25); lamp((3.2, -7.6, 3.4), 80, .4); lamp((pathx(-12.5), -12.5, 1.2), 60, .7); lamp((-2.5, -3.2, 2.2), 90, .55); lamp((2.6, -.5, 2.0), 90, .6); lamp((-3.5, -7.5, 8.6), 260, .5, r=.8); lamp((4.5, -6.5, 8.8), 220, .6, r=.8)
INLAMP = []
def build_all():
    build_ground(); build_trees(); build_house()
    for p, e in (((.35, -1.5, H+2.2), 130), ((-1.12, 1.0, H+1.2), 35), ((2.4, .6, H+2.3), 45)):
        o = lamp(p, e, 0, (1, .68, .38), .25); INLAMP.append(LAMPS.pop())
