"""the car, second try: no folded paper any more, a real one. smooth lofts, gloss paint, five element front wing after his paper"""
import bpy, math, os, sys
import numpy as np
from mathutils import Vector
C = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(C)); import toon
bpy.ops.wm.read_factory_settings(use_empty=True); toon.stage(1920, 1080); sc = bpy.context.scene; col = sc.collection; KEY = bpy.data.objects["key"]; KEY.data.use_shadow = True; KEY.data.angle = .01
def paint(name, color=None, tex=None, gloss=1., lo=.30, hi=.80, shade=(.42, .40, .52)):  # drawn car paint: two tones, one hard light, and the horizon in it
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); N = lambda t: n.new("ShaderNode" + t); out, em = N("OutputMaterial"), N("Emission"); l.new(em.outputs[0], out.inputs[0])
    if tex: t = N("TexImage"); t.image = bpy.data.images.load(tex, check_existing=True); t.extension = "EXTEND"; base = t.outputs[0]
    else: c = N("RGB"); c.outputs[0].default_value = (*[(v / 255) ** 2.2 for v in color], 1); base = c.outputs[0]
    def tone(sh, stops):
        s, b, r = N("ShaderToRGB"), N("RGBToBW"), N("ValToRGB"); l.new(sh.outputs[0], s.inputs[0]); l.new(s.outputs[0], b.inputs[0]); l.new(b.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e[0].position, e[0].color = stops[0][0], (*stops[0][1], 1); e[1].position, e[1].color = stops[-1][0], (*stops[-1][1], 1)
        for p, q in stops[1:-1]: k = e.new(p); k.color = (*q, 1)
        return r.outputs[0]
    df = tone(N("BsdfDiffuse"), [(lo - .02, shade), (lo + .02, (.92, .91, .95)), (hi - .02, (.92, .91, .95)), (hi + .02, (1.12, 1.10, 1.08))]); mx = N("Mix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1; l.new(base, mx.inputs[6]); l.new(df, mx.inputs[7]); cur = mx.outputs[2]
    if gloss:
        co, sp, r = N("TexCoord"), N("SeparateXYZ"), N("ValToRGB"); l.new(co.outputs["Reflection"], sp.inputs[0]); mp = N("MapRange"); mp.inputs[1].default_value = -1; l.new(sp.outputs[2], mp.inputs[0]); l.new(mp.outputs[0], r.inputs[0]); e = r.color_ramp.elements; e[0].position, e[0].color = .505, (0, 0, 0, 1); e[1].position, e[1].color = .98, (.05, .055, .07, 1)
        for p, q in ((.52, .20), (.60, .15), (.615, .045), (.80, .03), (.815, .085)): k = e.new(p); k.color = (q * .92, q * .96, q * 1.12, 1)
        ad = N("Mix"); ad.data_type = "RGBA"; ad.blend_type = "ADD"; ad.inputs[0].default_value = gloss; l.new(cur, ad.inputs[6]); l.new(r.outputs[0], ad.inputs[7]); cur = ad.outputs[2]; g = N("BsdfGlossy"); g.inputs["Roughness"].default_value = .22; h = tone(g, [(.55, (0, 0, 0)), (.62, (.75, .78, .82))]); a2 = N("Mix"); a2.data_type = "RGBA"; a2.blend_type = "ADD"; a2.inputs[0].default_value = gloss; l.new(cur, a2.inputs[6]); l.new(h, a2.inputs[7]); cur = a2.outputs[2]
    l.new(cur, em.inputs[0]); return m
LIV, WINGT = paint("livery", tex=C + "/livery.png"), paint("wingt", tex=C + "/wing.png"); SILVER, BLACK, TEAL, CARB, TYRE, RIM = paint("silver", (206, 210, 216)), paint("black", (46, 45, 56)), paint("teal", (0, 200, 180)), paint("carbon", (34, 33, 42), gloss=.55), paint("tyre", (37, 36, 43), gloss=.10, lo=.34), paint("rim", (92, 94, 106))
DARK, LIME, GOLD, FAN, BOX = toon.toon("dark", (12, 11, 16), glow=True), toon.toon("lime", (176, 255, 0), glow=True), paint("gold", (236, 174, 40), gloss=.5), paint("fan", (128, 88, 72), gloss=.2), paint("box", (96, 90, 104), gloss=.5)
CAR = bpy.data.objects.new("car", None); col.objects.link(CAR); PART = [0]
def mesh(name, v, f, m, parent=CAR, part=None, smooth=True, uv=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v], [], [tuple(q) for q in f]); me.materials.append(m); me.update(); o = bpy.data.objects.new(name, me); col.objects.link(o); o.parent = parent; PART[0] = PART[0] % 118 + 1; o.pass_index = part or PART[0]
    if smooth: me.shade_smooth_by_angle(angle=math.radians(38)) if hasattr(me, "shade_smooth_by_angle") else [setattr(p, "use_smooth", True) for p in me.polygons]
    if uv: L = me.uv_layers.new(); [setattr(L.data[i], "uv", uv(me.vertices[me.loops[i].vertex_index].co)) for i in range(len(me.loops))]
    return o
SIDE = lambda p: ((p.x + 2.9) / 5.9, p.z / 1.15)
def curve(xs, ys, x):  # through all points, never beyond them
    xs, ys = np.array(xs, float), np.array(ys, float); h = np.diff(xs); d = np.diff(ys) / h; m = np.zeros_like(ys); m[0], m[-1] = d[0], d[-1]
    for i in range(1, len(xs) - 1): m[i] = 0 if d[i - 1] * d[i] <= 0 else (h[i - 1] + h[i]) * 3 / ((2 * h[i] + h[i - 1]) / d[i - 1] + (h[i] + 2 * h[i - 1]) / d[i])
    i = min(len(h) - 1, max(0, int(np.searchsorted(xs, x) - 1))); t = (x - xs[i]) / h[i]; return ys[i] * (1 + 2 * t) * (1 - t) ** 2 + m[i] * h[i] * t * (1 - t) ** 2 + ys[i + 1] * t * t * (3 - 2 * t) + m[i + 1] * h[i] * t * t * (t - 1)
def loft(name, key, m, ring, n=70, k=44, parent=CAR, uv=None):  # key: rows of (x, parameters ..)
    key = sorted(key); xs = [q[0] for q in key]; v = []; f = []
    for i in range(n): u = i / (n - 1); x = xs[0] + (xs[-1] - xs[0]) * u; p = [curve(xs, [q[j] for q in key], x) for j in range(1, len(key[0]))]; v += [(x, *ring(2 * math.pi * j / k, p)) for j in range(k)]
    for i in range(n - 1): f += [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for j in range(k)]
    return mesh(name, v, f + [tuple(range(k - 1, -1, -1)), tuple((n - 1) * k + j for j in range(k))], m, parent, uv=uv)
sg = lambda a, e: math.copysign(abs(a) ** e, a)
def oval(t, p): w, zb, zt, zm, nt, nb = p; c, s = math.cos(t), math.sin(t); e = 2 / (nt if s > 0 else nb); return w * sg(c, e), zm + (zt - zm if s > 0 else zm - zb) * sg(s, e)
loft("chassis", [(2.80, .040, .235, .300, .265, 2.2, 2.2), (2.74, .066, .222, .325, .270, 2.3, 2.3), (2.55, .088, .218, .368, .290, 2.5, 2.6), (2.15, .120, .226, .452, .335, 2.6, 3), (1.7, .152, .238, .545, .39, 2.7, 3.2), (1.2, .188, .232, .622, .43, 2.8, 3.4), (.8, .236, .200, .655, .43, 3.0, 3.6), (.45, .292, .160, .662, .42, 3.4, 4), (.05, .325, .140, .660, .42, 3.6, 4), (-.4, .322, .140, .655, .42, 3.2, 4), (-.9, .275, .150, .590, .38, 2.6, 3.4), (-1.4, .200, .170, .500, .33, 2.4, 3), (-1.9, .115, .215, .415, .31, 2.2, 2.4), (-2.28, .055, .270, .365, .32, 2, 2)], LIV, oval, 120, uv=SIDE)
loft("cover", [(-.285, .118, .60, 1.010, .86, 2.2, 3), (-.36, .150, .56, 1.030, .84, 2.2, 3), (-.55, .178, .48, 1.022, .78, 2.0, 3), (-.95, .168, .40, .925, .66, 1.8, 3), (-1.4, .125, .32, .765, .52, 1.7, 3), (-1.85, .078, .30, .580, .42, 1.7, 2.5), (-2.25, .038, .30, .420, .36, 1.8, 2)], LIV, oval, 90, uv=SIDE)
ell = lambda n, x, y, z, a, b, m, k=36, tilt=0., **q: mesh(n, [(x - tilt * b * math.sin(t), y + a * math.cos(t), z + b * math.sin(t)) for t in [2 * math.pi * i / k for i in range(k)]], [tuple(range(k))], m, smooth=False, **q)
ell("intake", -.278, 0, .885, .098, .098, DARK, tilt=.10); mesh("cockpit", [(.02 + .40 * math.cos(t) - .05 * math.cos(t) ** 2, .235 * sg(math.sin(t), .8), .6665) for t in [2 * math.pi * i / 48 for i in range(48)]], [tuple(range(48))], DARK, smooth=False)
def tube(name, pts, r, m, flat=1., parent=CAR, n=60, k=14):  # a bent pipe through these points
    P = [Vector(p) for p in pts]; T_ = np.linspace(0, len(P) - 1, n); q = [Vector([curve(range(len(P)), [p[a] for p in P], t) for a in range(3)]) for t in T_]; v = []; f = []
    for i in range(n): d = (q[min(n - 1, i + 1)] - q[max(0, i - 1)]).normalized(); s = d.cross(Vector((0, 0, 1))); s = s.normalized() if s.length > .05 else Vector((0, 1, 0)); u = s.cross(d); v += [q[i] + s * r * math.cos(2 * math.pi * j / k) + u * r * flat * math.sin(2 * math.pi * j / k) for j in range(k)]
    for i in range(n - 1): f += [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for j in range(k)]
    return mesh(name, v, f + [tuple(range(k - 1, -1, -1)), tuple((n - 1) * k + j for j in range(k))], m, parent)
tube("halo", [(-.44, -.262, .665), (-.36, -.285, .775), (-.18, -.287, .870), (.10, -.262, .905), (.36, -.165, .915), (.475, 0, .917), (.36, .165, .915), (.10, .262, .905), (-.18, .287, .870), (-.36, .285, .775), (-.44, .262, .665)], .031, BLACK, .85, n=110); tube("halop", [(.72, 0, .650), (.60, 0, .750), (.52, 0, .850), (.47, 0, .915)], .024, BLACK, n=20)
def strip(name, a, b, m, t=.012, parent=CAR, uv=None, part=None):  # a thin sheet between two edges
    a, b = [Vector(p) for p in a], [Vector(p) for p in b]; n = len(a); N_ = []
    for i in range(n): d = a[min(n - 1, i + 1)] - a[max(0, i - 1)]; N_.append(d.cross(b[i] - a[i]).normalized() * t / 2)
    v = [p + q for p, q in zip(a, N_)] + [p + q for p, q in zip(b, N_)] + [p - q for p, q in zip(a, N_)] + [p - q for p, q in zip(b, N_)]; f = []
    for i in range(n - 1): f += [(i, i + 1, n + i + 1, n + i), (2 * n + i, 3 * n + i, 3 * n + i + 1, 2 * n + i + 1), (i, 2 * n + i, 2 * n + i + 1, i + 1), (n + i, n + i + 1, 3 * n + i + 1, 3 * n + i)]
    return mesh(name, v, f + [(0, n, 3 * n, 2 * n), (n - 1, 3 * n - 1, 4 * n - 1, 2 * n - 1)], m, parent, uv=uv, part=part)
def flat(name, pts, z, t, m, parent=CAR): k = len(pts); return mesh(name, [(x, y, z + t) for x, y in pts] + [(x, y, z) for x, y in pts], [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, k + i, k + (i + 1) % k, (i + 1) % k) for i in range(k)], m, parent, smooth=False)
bow = lambda P, n=40: [tuple(curve(range(len(P)), [p[a] for p in P], t) for a in range(len(P[0]))) for t in np.linspace(0, len(P) - 1, n)]
for s in (-1, 1):
    def pod(t, p): yo, zt, zb, uc, nt = p; yi = .12; c, q = math.cos(t), math.sin(t); hw = (yo - yi) / 2; zm = zb + (zt - zb) * .60; e = 2 / (nt if q > 0 else 2.6); z = zm + ((zt - zm) if q > 0 else (zm - zb)) * sg(q, e); y = (yi + yo) / 2 + hw * sg(c, e); low = max(0, (zm - z) / max(1e-4, zm - zb)); return s * (y - uc * low ** 1.4 * max(0, (y - yi) / (yo - yi))), z
    key = [(.205, .672, .612, .388, .02, 3.6), (.17, .700, .630, .345, .05, 3.6), (.02, .738, .636, .235, .15, 3.4), (-.3, .745, .618, .135, .25, 3.2), (-.7, .690, .560, .100, .24, 3.0), (-1.1, .550, .455, .095, .15, 2.8), (-1.5, .370, .350, .110, .06, 2.6), (-1.85, .235, .285, .150, 0, 2.4), (-2.05, .170, .260, .180, 0, 2.2)]; loft(f"pod{s}", key, LIV, pod, 100, uv=SIDE)
    r_ = [pod(2 * math.pi * i / 40, (.650, .595, .405, .02, 3.6)) for i in range(40)]; mesh(f"mouth{s}", [(.209, y if abs(y) > .335 else s * .335, z) for y, z in r_], [tuple(range(40))], DARK, smooth=False)
    strip(f"edge{s}", [(x, s * y, z) for x, y, z in bow([(.62, .56, .075), (.3, .765, .085), (-.4, .800, .075), (-1.15, .775, .085), (-1.32, .66, .10)])], [(x, s * y, z) for x, y, z in bow([(.60, .53, .150), (.3, .735, .155), (-.4, .775, .135), (-1.15, .745, .145), (-1.32, .64, .15)])], CARB, .014)
    tube(f"mirs{s}", [(.40, s * .30, .64), (.41, s * .40, .72), (.40, s * .50, .752)], .010, CARB, n=14); loft(f"mir{s}", [(.36, .066, .728, .802, .765, 3, 3), (.40, .070, .724, .806, .765, 3, 3), (.47, .034, .742, .788, .765, 2, 2)], SILVER, lambda t, p: (lambda y, z: (s * .565 + y, z))(*oval(t, p)), 16, 24)
    # rear wing, its side
    fw = bow([(-2.02, .478, .36), (-2.04, .482, .60), (-2.02, .484, .82), (-2.00, .470, .955), (-2.03, .425, 1.005)]); bk = bow([(-2.26, .478, .40), (-2.40, .482, .62), (-2.50, .484, .84), (-2.52, .470, .965), (-2.49, .425, 1.010)]); strip(f"rend{s}", [(x, s * y, z) for x, y, z in fw], [(x, s * y, z) for x, y, z in bk], WINGT, .014, uv=lambda p: ((p.x + 2.55) / .58, (p.z - .36) / .66))
flat("floor", [(.95, -.22), (.72, -.44), (.55, -.58), (.28, -.745), (-.4, -.785), (-1.18, -.76), (-1.30, -.60), (-1.42, -.52), (-2.05, -.50), (-2.30, -.42), (-2.30, .42), (-2.05, .50), (-1.42, .52), (-1.30, .60), (-1.18, .76), (-.4, .785), (.28, .745), (.55, .58), (.72, .44), (.95, .22)], .052, .022, CARB)
for y in (-.30, -.15, 0, .15, .30): strip(f"dif{y}", [(-2.02, y, .06), (-2.36, y, .08)], [(-2.02, y, .12), (-2.40, y, .25)], CARB, .01)
strip("difr", [(-1.9, y, .10) for y in np.linspace(-.44, .44, 9)], [(-2.40, y, .27) for y in np.linspace(-.44, .44, 9)], CARB, .014); ell("light", -2.30, 0, .335, .03, .045, toon.toon("rl", (150, 34, 34), glow=True))
def airfoil(name, y0, y1, le, z, chord, ang, m, parent, sweep=0., dip=0., ny=30, camber=.13, th=.085, tip=0., uv=None):
    q = 12; v = []; f = []
    for i in range(ny + 1):
        y = y0 + (y1 - y0) * i / ny; u = abs(y) / max(abs(y0), abs(y1)); cu = math.sqrt(u * u + .012) - .10; c = chord * (1 - tip * u ** 3); x0 = le - sweep * cu; z0 = z - dip * (1 - cu); R = []
        for j in list(range(q)) + [q + i_ for i_ in range(q)]: k = j / (q - 1) if j < q else 1 - (j - q) / (q - 1); T_ = th * 2.6 * (math.sqrt(max(k, 0)) - k) * (1 if j < q else -.25); b = -camber * 4 * k * (1 - k) * (1.15 - .3 * k) * -1; px, pz = c * k, c * (T_ - b); R.append((x0 - px * math.cos(ang) + pz * math.sin(ang) * -1, y, z0 + px * math.sin(ang) + pz * math.cos(ang)))
        v += R
    k = 2 * q
    for i in range(ny): f += [(i * k + j, i * k + (j + 1) % k, (i + 1) * k + (j + 1) % k, (i + 1) * k + j) for j in range(k)]
    return mesh(name, v, f + [tuple(range(k - 1, -1, -1)), tuple(ny * k + j for j in range(k))], m, parent, uv=uv)
airfoil("rw1", -.47, .47, -2.03, .840, .30, .16, BLACK, CAR, ny=8); airfoil("rw2", -.47, .47, -2.26, .905, .20, .62, TEAL, CAR, ny=8); airfoil("beam", -.47, .47, -2.10, .440, .17, .30, CARB, CAR, ny=8); [tube(f"swan{s}", [(-1.95, s * .06, .50), (-1.98, s * .06, .72), (-2.04, s * .06, .90), (-2.14, s * .06, .905), (-2.18, s * .06, .87)], .016, CARB, n=24) for s in (-1, 1)]
strip("fin", [(x, 0, z) for x, z in bow([(-.80, .955), (-1.3, .80), (-1.8, .60), (-2.08, .47)])], [(x, 0, z) for x, z in bow([(-.95, .985), (-1.35, .93), (-1.75, .885), (-2.00, .845)])], BLACK, .012)
# front wings: 0 a plank, 1 a decent one, 2 the one from the paper
WG = []
def group(k): g = bpy.data.objects.new(f"wing{k}", None); col.objects.link(g); g.parent = CAR; g.location = (2.55, 0, .20); WG.append(g); return g
g = group(0); airfoil("w0", -.80, .80, .22, -.02, .34, .02, SILVER, g, camber=0., th=.05, ny=4)
g = group(1); airfoil("w1a", -.90, .90, .30, -.07, .32, .06, SILVER, g, ny=8); airfoil("w1b", -.90, .90, .02, .00, .24, .42, BLACK, g, ny=8); [strip(f"w1e{s}", [(x, s * .905, z) for x, z in bow([(.32, -.11), (0, -.12), (-.34, -.10)], 12)], [(x, s * .905, z) for x, z in bow([(.24, .02), (0, .12), (-.34, .17)], 12)], BLACK, .014, g) for s in (-1, 1)]
g = group(2)
for j in range(5): airfoil(f"w2{j}", -.925, .925, .40 - .128 * j + .004 * j * j, -.085 + .034 * j + .0125 * j * j, .172 - .008 * j, .05 + .125 * j, (SILVER, BLACK, SILVER, BLACK, TEAL)[j], g, sweep=.17, dip=.040 + .012 * j, ny=44, camber=.12)
for s in (-1, 1):
    lo = bow([(.27, .905, -.115), (.0, .925, -.125), (-.32, .945, -.120), (-.52, .965, -.105)], 24); hi = bow([(.24, .905, -.055), (.02, .935, .045), (-.28, .960, .150), (-.50, .950, .215)], 24); strip(f"w2e{s}", [(x, s * y, z) for x, y, z in lo], [(x, s * y, z) for x, y, z in hi], BLACK, .013, g); tube(f"w2t{s}", [(x, s * (y + .002), z) for x, y, z in hi], .011, TEAL, 1., g, 30, 8)
    strip(f"w2f{s}", [(x, s * y, z) for x, y, z in lo], [(x, s * y, z) for x, y, z in bow([(.20, .930, -.115), (-.02, 1.010, -.112), (-.34, 1.045, -.095), (-.54, 1.02, -.075)], 24)], SILVER, .010, g); strip(f"w2p{s}", [(.10, s * .075, .02), (-.02, s * .080, .03), (-.12, s * .085, .04)], [(.10, s * .11, -.07), (-.02, s * .11, -.06), (-.12, s * .11, -.03)], SILVER, .018, g)
# wheels and what holds them
WHEEL = []
def lathe(name, prof, m, ax, part, N=72): k = len(prof); v = [(r * math.cos(2 * math.pi * i / N), y, r * math.sin(2 * math.pi * i / N)) for i in range(N) for r, y in prof]; return mesh(name, v, [(i * k + j, i * k + j + 1, ((i + 1) % N) * k + j + 1, ((i + 1) % N) * k + j) for i in range(N) for j in range(k - 1)], m, ax, part=part)
def wheel(x, y, r, w, steer):
    piv = bpy.data.objects.new("piv", None); col.objects.link(piv); piv.parent = CAR; ax = bpy.data.objects.new("ax", None); col.objects.link(ax); ax.parent = piv; s = 1 if y > 0 else -1; h = w / 2; rr = .245; lathe("tyre", [(rr, -h * .92), (rr + .02, -h), (r * .86, -h * 1.02), (r * .955, -h * .93), (r * .99, -h * .72), (r, -h * .3), (r, h * .3), (r * .99, h * .72), (r * .955, h * .93), (r * .86, h * 1.02), (rr + .02, h), (rr, h * .92)], TYRE, ax, 121)
    o = s * h; lathe("ring", [(r * .800, o * 1.022), (r * .822, o * 1.026), (r * .822, o * 1.018)], TEAL, ax, 124); lathe("lip", [(rr, o * .92), (rr - .012, o * .97), (rr - .025, o * .90)], RIM, ax, 123); lathe("cap", [(rr - .025, o * .88), (.15, o * .74), (.055, o * .66), (.0005, o * .66)], CARB, ax, 122); lathe("nut", [(.045, o * .67), (.040, o * .80), (.0005, o * .82)], TEAL, ax, 123, 24)
    for k in range(10): a = 2 * math.pi * k / 10; P = [(q * math.cos(a + .55 * (q - .06) / .16), q * math.sin(a + .55 * (q - .06) / .16), yy) for q, yy in ((.060, o * .685), (.11, o * .725), (.16, o * .775), (.214, o * .885))]; strip(f"sp{k}", [(px - .012 * math.sin(a), py, pz + .012 * math.cos(a)) for px, pz, py in P], [(px + .012 * math.sin(a), py, pz - .012 * math.cos(a)) for px, pz, py in P], RIM, .010, ax, part=123)
    for k in range(3): a = 2 * math.pi * k / 3; mesh("mark", [(q * math.cos(a + t), o * 1.03, q * math.sin(a + t)) for q, t in [(r * .875, t / 10 * .42) for t in range(11)] + [(r * .915, .42 - t / 10 * .42) for t in range(11)]], [tuple(range(22))], SILVER, ax, part=124, smooth=False)
    WHEEL.append((piv, ax, r, steer, x, y))
for s in (-1, 1):
    wheel(1.70, s * .80, .36, .28, True); wheel(-1.70, s * .765, .36, .375, False)
    for n, a, b, r in (("a", (1.95, .11, .46), (1.71, .68, .44), .013), ("b", (1.42, .15, .54), (1.68, .68, .44), .013), ("c", (1.92, .11, .27), (1.71, .68, .24), .013), ("d", (1.40, .16, .26), (1.68, .68, .24), .013), ("e", (1.60, .15, .56), (1.70, .66, .26), .011), ("f", (-1.35, .20, .40), (-1.68, .60, .44), .014), ("g", (-1.95, .10, .37), (-1.72, .60, .44), .014), ("h", (-1.35, .20, .22), (-1.68, .60, .23), .014), ("i", (-2.0, .10, .28), (-1.72, .60, .23), .014)): tube(f"arm{n}{s}", [(a[0], s * a[1], a[2]), ((a[0] + b[0]) / 2, s * (a[1] + b[1]) / 2, (a[2] + b[2]) / 2), (b[0], s * b[1], b[2])], r, CARB, .5, n=6, k=10)
# the driver
ROKU = bpy.data.objects.new("roku", None); col.objects.link(ROKU); ROKU.parent = CAR; ROKU.scale = (1.0,) * 3
def cube(n, x0, x1, y, z0, z1, m, par=ROKU, c=.035): b_ = [(-y + c, z0), (y - c, z0), (y, z0 + c), (y, z1 - c), (y - c, z1), (-y + c, z1), (-y, z1 - c), (-y, z0 + c)]; return mesh(n, [(x, a, b) for x in (x0, x1) for a, b in b_], [tuple(range(7, -1, -1)), tuple(range(8, 16))] + [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)], m, par, smooth=False)
def disc(n, x, r, m, sy=1., cy=0., cz=.21, k=36): return mesh(n, [(x, cy + r * sy * math.cos(2 * math.pi * i / k), cz + r * math.sin(2 * math.pi * i / k)) for i in range(k)], [tuple(range(k))], m, ROKU, smooth=False)
cube("rbox", -.15, .05, .215, 0, .43, BOX); cube("rcomb", -.09, -.01, .14, .43, .475, GOLD, c=.005); disc("rwell", .053, .187, DARK)
for k in range(9):
    a = 2 * math.pi * k / 9; E = lambda off: [(.055 + .008 * math.sin(math.pi * u), (.05 + .130 * u) * math.cos(a + off + .55 * u), .21 + (.05 + .130 * u) * math.sin(a + off + .55 * u)) for u in np.linspace(0, 1, 8)]; e0, e1 = E(0), E(.50); mesh("rbl", e0 + e1[::-1], [tuple(range(16))], FAN, ROKU, part=119, smooth=False)
disc("rhub", .066, .078, DARK); EYE = [disc(f"reye{s}", .071, .034, LIME, .60, s * .031) for s in (-1, 1)]; plate_ = mesh("rst", [(.054, -.215, .36), (.054, -.180, .43), (.054, -.130, .43), (.054, -.215, .31)], [(0, 1, 2, 3)], GOLD, ROKU, smooth=False)
for s in (-1, 1): mesh(f"rst{s}", [(.052, s * .215, .10), (.052, s * .222, .10), (.052, s * .222, .32), (.052, s * .215, .32)], [(0, 1, 2, 3)], LIME, ROKU, smooth=False) if s > 0 else None
def pose(dist=0., steer=0., z=0., pitch=0., roll=0., yaw=0., wing=2, off=0., bump=(0, 0, 0, 0), eye=(1., 1.), lean=0.):
    CAR.location = (0, 0, z); CAR.rotation_euler = (roll, pitch, yaw); ROKU.location = (.03 + .1 * lean, 0, .815); ROKU.rotation_euler = (0, lean, steer * .8)
    for e in EYE: e.scale = (1, eye[0], eye[1]); e.location = (0, 0, .21 * (1 - eye[1]))
    for (p, a, r, st, x, y), b in zip(WHEEL, bump): p.location = (x, y, r + b - z * .6); p.rotation_euler = (0, 0, steer if st else 0); a.rotation_euler = (0, dist / r, 0)
    for k, g in enumerate(WG):
        on = k == wing; [setattr(c, "hide_render", not on) for c in g.children]; g.location = (2.55, 0, .20); g.rotation_euler = (0, 0, 0)
        if on and off > 0: g.location = (2.55 - 7.5 * off ** 1.5, 1.7 * off, .20 + 5.2 * off - 2.8 * off * off); g.rotation_euler = (4 * off, -9 * off, 2.4 * off)
if __name__ == "__main__":
    KEY.rotation_euler = (math.radians(50), 0, math.radians(22)); KEY.data.energy = 3.4; os.makedirs(C + "/out", exist_ok=True)
    for q in " ".join(sys.argv[sys.argv.index("--") + 1:]).split("/"): n, w, *e = q.split(); e = list(map(float, e)); pose(wing=int(w), steer=.14, dist=.3); toon.look(e[:3], e[3:6], e[6]); toon.render(f"{C}/out/{n}")
