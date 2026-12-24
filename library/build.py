"""The little library: foundation, cabin, round window, shelves, books, furniture, garden."""
from rig import *
F, X0, Y0, Y1, WH, RIDGE = .36, 2.3, -1.9, 1.9, 2.25, 3.75    # floor height, half width, front, back, wall, ridge
YP = -3.1                                                    # front edge of the porch
RW = (-.95, F+1.32, .70)                                     # round window: x, z, radius
DX = (.45, 1.37)                                             # door opening
SHK = mat('shake', (.50, .20, .08), .7, kind='wood', col2=(.22, .085, .045)); SHK2 = mat('shake2', (.38, .15, .06), .7, kind='wood', col2=(.17, .065, .035)); SHK3 = mat('shake3', (.58, .27, .12), .7, kind='wood', col2=(.28, .12, .06))
SAGE = mat('sage', (.16, .33, .22), .55); GOLD = mat('gold', (.85, .55, .14), .35, .6); PAGE = mat('page', (.90, .84, .70), .8); STONE = mat('stone', (.42, .40, .37), .85, kind='n', col2=(.25, .24, .23), scale=5, bump=.3, var=.2)
BOOKC = [mat('bk%d' % i, c, .55) for i, c in enumerate([(.62, .07, .05), (.04, .22, .42), (.88, .50, .05), (.05, .33, .24), (.42, .10, .33), (.85, .72, .48), (.03, .10, .26), (.80, .25, .07), (.10, .42, .46), (.50, .30, .12)])]

def joined(parts, name='joined'):
    """parts: [(mesh, matrix, material)] -> one mesh with several materials"""
    vs, fs, mi, ms = [], [], [], []
    for me, m, mt in parts:
        o = len(vs); vs += [(m @ v.co)[:] for v in me.vertices]
        if mt not in ms: ms.append(mt)
        k = ms.index(mt)
        for p in me.polygons: fs.append(tuple(i+o for i in p.vertices)); mi.append(k)
    me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); [me.materials.append(m) for m in ms]; me.polygons.foreach_set('material_index', mi); return me
T_ = lambda x, y, z: M.Translation((x, y, z))
def bx(c, d, mt, bev=.006, rot=None): return (boxmesh(*d, mt, bev), T_(*c) @ (rot.to_4x4() if rot is not None else M()), mt)
_bk = {}
def book(w, h, d, ci, band):
    k = (w, h, d, ci, band)
    if k not in _bk:
        ps = [bx((0, 0, h/2), (w, d, h), BOOKC[ci], .006), bx((0, .012, h/2+.004), (w*.72, d-.03, h-.002), PAGE, .001)]
        if band: ps += [bx((0, -d/2+.004, h*q), (w+.002, .012, .012), GOLD, .001) for q in ((.16, .84) if band == 1 else (.7, .76, .2))]
        _bk[k] = joined(ps, 'book')
    return _bk[k]
def openbook(s=1.0, ci=0):
    ps = []
    for k in (-1, 1):
        r = M.Rotation(-k*.16, 3, 'Y'); ps += [bx((k*.105*s, 0, .012*s), (.21*s, .29*s, .01*s), BOOKC[ci], .002, r), bx((k*.10*s, 0, .028*s), (.19*s, .27*s, .022*s), PAGE, .004, r)]
        ps += [bx((k*.10*s, (-.09+.03*i)*s, (.0405)*s), (.13*s, .006*s, .001), BLACK, .0002, r) for i in range(7)]
    return joined(ps, 'openbook')
def ring(r0, r1, dep, mt, seg=48):
    """flat ring in the XZ plane"""
    vs, fs = [], []
    for i in range(seg):
        a = 2*math.pi*i/seg; c, s = math.cos(a), math.sin(a); vs += [(r0*c, -dep/2, r0*s), (r1*c, -dep/2, r1*s), (r1*c, dep/2, r1*s), (r0*c, dep/2, r0*s)]
    for i in range(seg):
        j = (i+1) % seg
        for q in range(4): p = (q+1) % 4; fs.append((i*4+q, i*4+p, j*4+p, j*4+q))
    me = bpy.data.meshes.new('ring'); me.from_pydata(vs, [], fs); me.materials.append(mt); return me
def prism(poly, y, th, mt):
    """polygon in local XZ (list of (x, z)) extruded along y, origin at its centre so the wood grain varies"""
    n = len(poly); cx = sum(p[0] for p in poly)/n; cz = sum(p[1] for p in poly)/n
    vs = [(x-cx, -th/2, z-cz) for x, z in poly]+[(x-cx, th/2, z-cz) for x, z in poly]
    fs = [tuple(range(n)), tuple(range(2*n-1, n-1, -1))]+[(i, i+n, (i+1) % n+n, (i+1) % n) for i in range(n)]
    me = bpy.data.meshes.new('prism'); me.from_pydata(vs, [], fs); me.materials.append(mt); return obj('prism', me, None, T_(cx, y, cz))

def build_library():
    r = random.Random(11)
    # --- foundation: stone piers, beams, joists
    for x in (-2.1, 0, 2.1):
        for y in (YP+.2, -1.0, 1.7): P('base', obj('pier', lathe([(.24, -.1), (.25, .02), (.21, .14), (.2, .16)], 10, rf=lambda a, z: 1+.06*math.sin(3*a+x)), STONE, T_(x, y, 0)), (0, 0, 1.6))
    for y in (YP+.12, -1.0, 1.75): P('base', beam((-2.4, y, .215), (2.4, y, .215), .15, .14, WOODD), (0, 0, 1.8))
    for i in range(9): x = -2.32+.58*i; P('base', beam((x, YP+.05, .285), (x, Y1, .285), .08, .1, WOOD), (0, 0, 1.6))
    n = 27; w = (Y1+.08-YP)/n
    for i in range(n): P('floor', box((0, YP+w*(i+.5), F-.02), (4.84, w-.01, .045), WOODL if i % 3 else WOOD), (0, 0, 1.5), .12)
    P('floor', box((.91, YP-.24, .19), (1.35, .4, .06), WOOD), (0, -1, .8)); P('floor', box((.91, YP-.24, .08), (1.2, .3, .16), WOODD), (0, -1, .8))
    # --- walls
    nr = 13; rh = WH/nr; th = .09
    for x in (-X0, X0):
        for y in (Y0, Y1): P('walls', beam((x, y, F), (x, y, F+WH), .17, .17, WOODD), (0, 0, 1.6))
        P('walls', beam((x*.985, YP+.12, F), (x*.985, YP+.12, F+WH-.12), .13, .13, WOODD), (0, 0, 1.6))
    def slope(z): return X0 if z <= F+WH else X0*(1-(z-F-WH)/(RIDGE-WH))
    def piece(poly, y, off):
        if max(p[0] for p in poly)-min(p[0] for p in poly) > .03: P('front' if y < 0 else 'walls', prism(poly, y, th, WOODL if r.random() < .75 else WOOD), off)
    cx, cz, rr = RW; rr += .02
    for k in range(nr+9):
        z0 = F+rh*k+.001; z1 = F+rh*(k+1)-.001
        if z1 > F+RIDGE-.06: break
        a0, a1 = slope(z0), slope(z1)
        piece([(-a0, z0), (a0, z0), (a1, z1), (-a1, z1)], Y1, (0, 1.6, .4))
        arc = [(z, math.sqrt(max(0, rr*rr-(z-cz)**2))) for z in np.linspace(z0, z1, 7)]; door = z0 < F+2.02-.02
        if max(h for _, h in arc) > 0: L = [[(-a0, z0)]+[(cx-h, z) for z, h in arc]+[(-a1, z1)], [(cx+h, z) for z, h in arc][::-1]]
        else: L = None
        if door:
            piece([(DX[1], z0), (a0, z0), (a1, z1), (DX[1], z1)], Y0, (0, -1.6, .4))
            if L: piece(L[0], Y0, (0, -1.6, .4)); piece(L[1]+[(DX[0], z0), (DX[0], z1)], Y0, (0, -1.6, .4))
            else: piece([(-a0, z0), (DX[0], z0), (DX[0], z1), (-a1, z1)], Y0, (0, -1.6, .4))
        elif L: piece(L[0], Y0, (0, -1.6, .4)); piece(L[1]+[(a0, z0), (a1, z1)], Y0, (0, -1.6, .4))
        else: piece([(-a0, z0), (a0, z0), (a1, z1), (-a1, z1)], Y0, (0, -1.6, .4))
        if k < nr:
            for s in (-1, 1):
                segs = [(Y0, Y1)] if not (s > 0 and F+.9 < (z0+z1)/2 < F+1.85) else [(Y0, -.75), (.55, Y1)]
                for a, b in segs: P('walls', box((s*X0, (a+b)/2, (z0+z1)/2), (b-a, th, z1-z0), WOODL if r.random() < .75 else WOOD, M.Rotation(math.pi/2, 3, 'Z')), (s*1.6, 0, .4))
    # --- roof
    ex = 2.95; ez = F+WH-(ex-X0)*(RIDGE-WH)/X0; top = F+RIDGE; L = math.hypot(ex, top-ez); ang = math.atan2(top-ez, ex); ry0, ry1 = YP-.12, Y1+.38; ym = (ry0+ry1)/2
    P('roof', beam((0, ry0, top+.0), (0, ry1, top+.0), .12, .18, WOODD), (0, 0, 2))
    for s in (-1, 1): P('roof', beam((s*X0, ry0+.05, F+WH-.06), (s*X0, ry1-.05, F+WH-.06), .12, .13, WOODD), (0, 0, 1.6))
    P('roof', beam((-X0, YP+.12, F+WH-.12), (X0, YP+.12, F+WH-.12), .12, .13, WOODD), (0, 0, 1.6))
    for y in np.linspace(ry0+.06, ry1-.06, 8):
        for s in (-1, 1): P('roof', beam((s*ex, y, ez), (0, y, top), .08, .12, WOODD), (s*1.2, 0, 1.5))
    nb = 9
    for k in range(nb):
        for s in (-1, 1): q = (k+.5)/nb; P('roof', box((s*ex*(1-q), ym, ez+(top-ez)*q+.09), (ry1-ry0, L/nb-.01, .035), WOOD, M.Rotation(s*ang, 3, 'Y') @ M.Rotation(math.pi/2, 3, 'Z')), (s*1.0, 0, 1.4))
    nc = 11
    for k in range(nc):          # hand-split shakes, one course per piece
        for s in (-1, 1):
            q = (k+.42)/nc; ps = []; y = ry0-.05+(k % 2)*-.1
            while y < ry1+.05:
                w = r.uniform(.17, .27); e = min(y+w, ry1+.05); a = max(y, ry0-.05)
                if e-a > .05: ps.append(bx((r.uniform(-.018, .018), (a+e)/2-ym, .028+r.uniform(0, .012)), (L/nc*1.45, e-a-.012, .03), r.choice((SHK, SHK, SHK2, SHK3)), .005, M.Rotation(s*.055, 3, 'Y')))
                y += w
            P('shingle', obj('course', joined(ps), None, T_(s*ex*(1-q), ym, ez+(top-ez)*q+.12) @ M.Rotation(s*ang, 4, 'Y')), (s*1.4, 0, 1.0))
    P('shingle', obj('cap', joined([bx((s*.09, 0, -.03), (.22, ry1-ry0+.12, .035), SHK2, .006, M.Rotation(s*ang, 3, 'Y')) for s in (-1, 1)]), None, T_(0, ym, top+.21)), (0, 0, 1.2))
    for s in (-1, 1): P('shingle', beam((s*(ex+.03), ry0-.02, ez+.03), (0, ry0-.02, top+.06), .05, .17, SAGE), (s*.8, -.8, .8))
    # --- windows and door
    e = [obj('gl', lathe([(RW[2], -.008), (RW[2], .008)], 48), GLASS, M.Rotation(math.pi/2, 4, 'X')), obj('r', ring(RW[2]-.035, RW[2]+.12, .2, SAGE)), obj('r', ring(RW[2]+.11, RW[2]+.16, .13, WOODD)), obj('r', ring(.24, .28, .06, SAGE))]
    for a in range(4): d = V((math.cos(a*math.pi/2+math.pi/4), 0, math.sin(a*math.pi/2+math.pi/4))); e.append(beam(d*.27, d*(RW[2]-.01), .045, .06, SAGE))
    grp('window', (cx, Y0-.03, cz), e, (0, -1.4, .2))
    sw = [box((0, 0, 0), (1.3, .02, .95), GLASS, bev=.001)]+[box((0, 0, s*.475), (1.46, .16, .08), SAGE) for s in (-1, 1)]+[box((s*.65, 0, 0), (.08, .16, 1.0), SAGE) for s in (-1, 1)]+[box((0, 0, 0), (.04, .06, .95), SAGE), box((0, 0, 0), (1.3, .06, .04), SAGE)]
    grp('window', (X0+.01, -.1, F+1.375), sw, (1.4, 0, .2), math.pi/2)
    D = [box((.092+.184*i, 0, .99), (1.96, .178, .06), SAGE, M.Rotation(math.pi/2, 3, 'Y') @ M.Rotation(math.pi/2, 3, 'X')) for i in range(5)]
    D += [box((.46, -.042, z), (.86, .035, .11), WOODD) for z in (.3, 1.05, 1.72)]+[obj('knob', ball(.04, .04, .04, 12), GOLD, T_(.84, -.09, .95), True)]
    grp('door', (DX[0], Y0-.03, F), D, (0, -1.4, .1))
    for a, b in (((DX[0]-.06, 0), (DX[0]-.06, 2.06)), ((DX[1]+.06, 0), (DX[1]+.06, 2.06)), ((DX[0]-.14, 2.07), (DX[1]+.14, 2.07))): P('door', beam((a[0], Y0-.06, F+a[1]), (b[0], Y0-.06, F+b[1]), .13, .1, WOODD), (0, -.8, .4))
    # sign: an open book carved on a round-edged board
    sg = [box((0, 0, 0), (1.15, .06, .5), WOODD, bev=.03), box((0, -.02, 0), (1.05, .05, .4), WOODL, bev=.02)]
    for s in (-1, 1): sg += [obj('sb', prism([(0, -.10), (s*.16, -.13), (s*.30, -.09), (s*.30, .10), (s*.16, .06), (0, .10)][::s], 0, .03, PAGE).data, None, T_(s*.155, -.055, -.01)), beam((s*.02, -.06, -.125), (s*.33, -.06, -.115), .02, .025, BOOKC[0])]
    sg.append(box((0, -.07, 0), (.022, .02, .21), BOOKC[0])); grp('door', (0, YP-.0, F+WH+.38), sg, (0, -1.0, .4))
    # --- bookcases: three bays on the back wall, one along the left wall
    zs = [.08, .50, .90, 1.29, 1.67]; S = []
    for x in (-2.18, -.78, .62, 2.02): S.append(box((x, 1.66, F+1.05), (2.1, .30, .045), WOOD, M.Rotation(math.pi/2, 3, 'Y')))
    for z in zs+[2.06]:
        for b in range(3): S.append(box((-1.48+1.4*b, 1.66, F+z), (1.36, .30, .04), WOODL))
    for y in (-1.25, .02, 1.29): S.append(box((-2.08, y, F+1.05), (2.1, .28, .045), WOOD, M.Rotation(math.pi/2, 3, 'Z') @ M.Rotation(math.pi/2, 3, 'Y')))
    for z in zs+[2.06]:
        for b in range(2): S.append(box((-2.08, -.615+1.27*b, F+z), (1.23, .28, .04), WOODL, M.Rotation(math.pi/2, 3, 'Z')))
    for k, o in enumerate(S): P('shelf', o, (0, -.9, .6) if k < 22 else (.9, 0, .6))
    def fill_(p0, ax, rot, wd, z, seed):
        q = random.Random(seed); x = .035; gap = q.random() < .45
        while x < wd-.09:
            if gap and x > wd*.62:
                if q.random() < .5:   # a flat stack
                    for j in range(3): ci = q.randrange(10); o = obj('bk', book(.05, .27, .19, ci, 0), None, T_(*(V(p0)+V(ax)*(x+.02)+V((0, 0, z+.025+.05*j)))) @ rot @ M.Rotation(math.pi/2, 4, 'Y')); B.append((o, z))
                else: grp('tmp', V(p0)+V(ax)*(x+.15)+V((0, 0, z)), plant(.42)); B.append((PIECES['tmp'][-1][0], z))
                break
            w = q.choice((.035, .045, .055, .065)); h = q.choice((.24, .27, .29, .31)); o = obj('bk', book(w, h, .19, q.randrange(10), q.choice((0, 1, 1, 2))), None, T_(*(V(p0)+V(ax)*(x+w/2)+V((0, 0, z)))) @ rot); B.append((o, z)); x += w+.003
    B = []
    for i, z in enumerate(zs):
        for b in range(3): fill_((-2.16+1.4*b, 1.62, F+.02), (1, 0, 0), M(), 1.36, z, i*7+b)
        for b in range(2): fill_((-2.04, -1.23+1.27*b, F+.02), (0, 1, 0), M.Rotation(math.pi/2, 4, 'Z'), 1.23, z, 50+i*7+b)
    PIECES.pop('tmp', None); B.sort(key=lambda t: t[1])
    for o, z in B:
        PIECES.setdefault('books', []).append([o, o.matrix_world.copy(), V((r.uniform(-.4, .7), -1.1+r.uniform(-.3, .3), .35)), r.uniform(-.7, .7)])
    # --- reading room
    f = 'furn'
    grp(f, (.55, -.05, F+.005), [cyl((0, 0, 0), 1.3, .018, BOOKC[0]), cyl((0, 0, .004), 1.16, .018, CREAM), cyl((0, 0, .008), 1.02, .018, BOOKC[3]), cyl((0, 0, .012), .5, .018, CREAM)], (0, 0, .8))
    grp(f, (.62, .1, F), [cyl((0, 0, .70), .56, .05, WOODL), cyl((0, 0, .66), .50, .04, WOODD), cyl((0, 0, .06), .07, .62, WOODD, .09)]+[beam((0, 0, .1), (math.cos(a)*.36, math.sin(a)*.36, .035), .07, .07, WOODD) for a in (.5, 2.07, 3.64, 5.21)], (0, 0, 1.2))
    def chair(col): return [box((0, 0, .44), (.44, .44, .045), WOODL, bev=.015), soft((0, 0, .485), (.40, .40, .06), col, .025)]+[beam((a, b, 0), (a*.92, b*.92, .43), .045, .045, WOOD) for a in (-.19, .19) for b in (-.19, .19)]+[beam((a, .2, .44), (a, .25, .98), .04, .04, WOOD) for a in (-.19, .19)]+[box((0, .235, z), (.42, .025, .1), WOODL, bev=.01) for z in (.70, .90)]
    grp(f, (-.22, .22, F+.02), chair(BOOKC[2]), (0, 0, 1.2), 1.72); grp(f, (1.42, .30, F+.02), chair(BOOKC[8]), (0, 0, 1.2), -1.45)
    grp(f, (.80, .28, F+.75), [cyl((0, 0, 0), .1, .025, GOLD), cyl((0, 0, .02), .014, .24, GOLD), cyl((0, 0, .22), .15, .16, BULB, .075)], (0, 0, .8))
    grp(f, (.45, -.10, F+.755), [obj('ob', openbook(1.0, 0), None, M.Rotation(.3, 4, 'Z')), obj('b', book(.055, .27, .19, 1, 1), None, T_(.42, .02, .03) @ M.Rotation(math.pi/2, 4, 'Y') @ M.Rotation(.3, 4, 'X')), cyl((.12, -.25, 0), .04, .085, WHITE, .045)], (0, 0, .7))
    grp(f, (1.80, 1.12, F), [cyl((0, 0, 0), .16, .03, BLACK), cyl((0, 0, 0), .014, 1.5, GOLD), cyl((0, 0, 1.42), .21, .26, BULB, .13)], (0, 0, 1.1))
    grp(f, (.62, .0, F+1.98), [cyl((0, 0, 0), .27, .2, SAGE, .08), bl((0, 0, .0), .085, BULB), cyl((0, 0, .2), .009, 1.4, BLACK)], (0, 0, .9))
    grp(f, (1.92, -1.35, F), plant(1.05), (0, 0, .9))
    st = []; pts = []
    for i in range(25): t = i/24; q = V((-2.0+4.0*t, 1.46, F+2.2-.14*abs(math.sin(t*math.pi*3)))); pts.append(q); st.append(bl(q-V((0, .02, .045)), .03, BULB))
    st.append(obj('w', tube(pts, [.006]*25, 5), BLACK)); grp(f, (0, 0, 0), st, (0, 0, .4))
    # --- outdoor reading corner, left of the porch
    o_ = 'out'
    grp(o_, (-3.95, -3.55, .03), [box((0, 0, 0), (2.7, 1.9, .02), BOOKC[8], bev=.004), box((0, 0, .006), (2.5, 1.7, .02), CREAM, bev=.004), box((0, 0, .012), (2.3, 1.5, .02), BOOKC[8], bev=.004)], (0, 0, .7))
    bench = [box((0, -.16+.16*i, .42), (1.7, .145, .045), WOODL) for i in range(3)]+[beam((-.85, .24, z), (.85, .24, z), .11, .035, WOODL) for z in (.62, .78, .92)]
    for s in (-1, 1): bench += [box((s*.72, 0, .2), (.09, .42, .4), WOODD), beam((s*.72, .22, .4), (s*.72, .27, 1.0), .07, .05, WOODD), box((s*.80, -.02, .62), (.07, .46, .04), WOODD), beam((s*.80, -.2, .42), (s*.80, -.2, .62), .05, .05, WOODD)]
    bench += [soft((.52, .12, .60), (.36, .13, .32), BOOKC[2]), soft((-.52, .12, .60), (.36, .13, .32), BOOKC[0])]
    grp(o_, (-4.0, -3.05, .02), bench, (0, 0, 1.2))
    grp(o_, (-2.95, -3.55, .02), [cyl((0, 0, 0), .24, .42, BARK2, .23), cyl((0, 0, .42), .23, .012, WOODL)]+[obj('b', book(.05, .27, .19, c, 1), None, T_(-.13, 0, .455+.05*i) @ M.Rotation(.3*i, 4, 'Z') @ M.Rotation(math.pi/2, 4, 'Y')) for i, c in enumerate((3, 0, 6))], (0, 0, 1.0))
    grp(o_, (-4.95, -3.95, .02), [cyl((0, 0, 0), .2, .36, BARK2, .19), cyl((0, 0, .36), .2, .012, WOODL), soft((0, 0, .41), (.34, .34, .08), BOOKC[7], .035)], (0, 0, 1.0))
    # a little book-exchange box on a post
    bxs = [beam((0, 0, 0), (0, 0, 1.0), .1, .1, WOODD), box((0, 0, 1.02), (.62, .36, .04), WOODL), box((0, .16, 1.26), (.6, .03, .45), WOODL)]+[box((s*.29, 0, 1.26), (.03, .34, .45), SAGE) for s in (-1, 1)]+[beam((s*.38, 0, 1.46), (0, 0, 1.70), .42, .035, SHK) for s in (-1, 1)]
    x = -.25
    for i in range(8): w = (.045, .055, .065)[i % 3]; bxs.append(obj('b', book(w, (.27, .31, .24, .29)[i % 4], .19, (i*3) % 10, 1), None, T_(x+w/2, .02, 1.04))); x += w+.004
    grp(o_, (2.75, -4.3, .0), bxs, (0, 0, 1.1), -.25)
    for x, y, s in ((-2.62, -2.55, 1.0), (2.72, -2.7, .9), (-5.25, -2.95, 1.1)): grp(o_, (x, y, .02), plant(s), (0, 0, .8))
    fb = [box((0, 0, 0), (1.3, .22, .2), WOODD, bev=.015)]; q = random.Random(3)
    for i in range(26): p = V((q.uniform(-.6, .6), q.uniform(-.09, .06), .1+q.uniform(.04, .16))); fb.append(obj('fl', ball(.035, .035, .028, 8), (MATS['fl0'], MATS['fl1'], MATS['fl3'])[i % 3], T_(*p), True)); fb.append(obj('lf', ball(.05, .04, .05, 6), LEAF, T_(p.x+.03, p.y, .12), True))
    grp(o_, (cx, Y0-.2, F+.38), fb, (0, -.7, .3))
    for i in range(6): y = YP-.75-.62*i; grp(o_, (.86+.07*(-1)**i, y, .0), [obj('st', lathe([(.30, -.05), (.32, .02), (.28, .045)], 9, .8, rf=lambda a, z: 1+.09*math.sin(2*a+y)), STONE)], (0, 0, .5))
    for x, y in POSTS: grp(o_, (x, y, 0), [beam((0, 0, -.1), (0, 0, 2.45), .09, .09, WOODD)], (0, 0, 1.2))
    build_lights(ez, top, ex, ry0)
POSTS = [(-5.55, -2.5), (-5.45, -4.75), (-2.75, -4.9)]
LSEAT = (-3.95, -3.12, .02)
def build_lights(ez, top, ex, ry0):
    g = 'lights'
    def string(a, b, n, sag, k=1):
        a, b = V(a), V(b); st = []; pts = []
        for i in range(n+1): t = i/n; q = a.lerp(b, t); q.z -= sag*abs(math.sin(t*math.pi*k)); pts.append(q); st.append(bl(q-V((0, 0, .05)), .04, BULB))
        st.append(obj('w', tube(pts, [.008]*(n+1), 5), BLACK)); grp(g, (0, 0, 0), st, (0, 0, .4))
    for s in (-1, 1): string((s*ex, ry0-.06, ez-.03), (0, ry0-.06, top-.08), 13, .1, 3); string((s*ex, ry0, ez-.06), (s*ex, 2.2, ez-.06), 16, .14, 4)
    P_ = [V((x, y, 2.4)) for x, y in POSTS]; e = V((-ex, ry0+.1, ez-.02)); string(e, P_[0], 12, .35); string(P_[0], P_[1], 9, .25); string(P_[1], P_[2], 11, .3); string(P_[2], e, 8, .25)
    for x in (DX[0]-.22, DX[1]+.24): grp(g, (x, Y0-.2, F+1.62), lantern(), (0, -.6, 0))
    for x, y, z in ((-2.0, YP+.15, F), (2.05, YP+.15, F), (-2.95, -3.52, .60)): grp(g, (x, y, z+.0 if z < .5 else z), lantern(), (0, 0, .6))
    for y in (-4.6, -6.6, -8.8, -11.2, -13.8):
        for s in (-1, 1): x = pathx(y)+s*1.12; grp(g, (x, y, gh(x, y)), [cyl((0, 0, 0), .025, .42, BLACK), bl((0, 0, .47), .07, BULB)], (0, 0, .4))
    lamp((-1.0, YP-.5, 1.9), 26, .15); lamp((1.5, YP-.35, 2.1), 28, .25); lamp((-4.1, -3.9, 2.0), 34, .4); lamp((.8, -5.6, .9), 18, .6); lamp((.8, -9.5, .9), 24, .7); lamp((3.6, -1.5, 1.8), 22, .5); lamp((-2.5, -5.6, 4.4), 90, .5, r=.7)
def setup_world():
    world.HERO = False; world.FOOT = [(-2.75, 2.75, YP-.5, 2.25), (-5.3, -2.6, -4.5, -2.65), (-3.95, -2.6, -9.0, -6.25)]
    world.build_ground(); world.build_trees(); build_library()
    for p, e in (((.62, 0, F+1.88), 42), ((.80, .28, F+1.2), 12), ((1.75, 1.0, F+1.75), 14)): lamp(p, e, 0, (1, .68, .38), .2); INLAMP.append(LAMPS.pop())
