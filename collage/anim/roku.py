"""roku as a 3d puppet wearing his own drawing.  blender -b -P roku.py -- [frames|all] [out dir]
units: 1 = body width = 270 px of the 2048 frame. x right, y away from camera, z up, ground z=0 (y=1080 px)"""
import bpy, math, os, sys
from mathutils import Matrix, Vector
HERE = os.path.dirname(os.path.abspath(__file__)); TEX = HERE + "/tex/"
args = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
WHICH, OUT = (args + ["all", HERE + "/frames/roku"])[:2] if len(args) < 2 else args[:2]
PX = 957.0  # texture pixels per unit
W2 = lambda x, y: ((x - 1024) / 270, (1080 - y) / 270)  # frame px to world x,z

bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene

# ---------- materials: flat base, one hard shadow step, halftone dots along it ----------
def toon(name, color=None, tex=None, glow=False, lo=.42, hi_=.78):
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    out, em = n.new("ShaderNodeOutputMaterial"), n.new("ShaderNodeEmission"); l.new(em.outputs[0], out.inputs[0])
    if tex:
        t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(TEX + tex, check_existing=True); t.extension = "EXTEND"; base = t.outputs[0]
    else:
        c = n.new("ShaderNodeRGB"); c.outputs[0].default_value = (*[(v / 255) ** 2.2 for v in color], 1); base = c.outputs[0]
    if glow: l.new(base, em.inputs[0]); return m
    d, s = n.new("ShaderNodeBsdfDiffuse"), n.new("ShaderNodeShaderToRGB"); l.new(d.outputs[0], s.inputs[0])
    bw = n.new("ShaderNodeRGBToBW"); l.new(s.outputs[0], bw.inputs[0])
    co, sep = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeSeparateXYZ"); l.new(co.outputs["Window"], sep.inputs[0])
    def wave(sock, k):
        a = n.new("ShaderNodeMath"); a.operation = "MULTIPLY"; a.inputs[1].default_value = k; l.new(sock, a.inputs[0])
        b = n.new("ShaderNodeMath"); b.operation = "SINE"; l.new(a.outputs[0], b.inputs[0]); return b.outputs[0]
    pr = n.new("ShaderNodeMath"); pr.operation = "MULTIPLY"
    l.new(wave(sep.outputs[0], math.pi * 2048 / 4), pr.inputs[0]); l.new(wave(sep.outputs[1], math.pi * 1152 / 4), pr.inputs[1])
    ma = n.new("ShaderNodeMath"); ma.operation = "MULTIPLY_ADD"; ma.inputs[1].default_value = 0.035; l.new(pr.outputs[0], ma.inputs[0]); l.new(bw.outputs[0], ma.inputs[2])
    r = n.new("ShaderNodeValToRGB"); r.color_ramp.interpolation = "CONSTANT"; e = r.color_ramp.elements
    e[0].position, e[0].color = 0, (.30, .27, .38, 1); e[1].position, e[1].color = lo, (.86, .84, .88, 1); hi = e.new(hi_); hi.color = (1.18, 1.12, 1.08, 1); l.new(ma.outputs[0], r.inputs[0])
    mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1
    l.new(base, mx.inputs[6]); l.new(r.outputs[0], mx.inputs[7]); l.new(mx.outputs[2], em.inputs[0]); return m

INK = bpy.data.materials.new("ink"); INK.use_nodes = True; INK.use_backface_culling = True
nt = INK.node_tree; nt.nodes.clear(); o, e = nt.nodes.new("ShaderNodeOutputMaterial"), nt.nodes.new("ShaderNodeEmission"); e.inputs[0].default_value = (0.002, 0.002, 0.004, 1); nt.links.new(e.outputs[0], o.inputs[0])
GREY, DARK, YEL, GOLD = toon("grey", (112, 101, 104)), toon("dark", (66, 60, 66)), toon("yellow", (247, 185, 10)), toon("gold", (226, 165, 20))
HUB, LIME = toon("hub", (26, 23, 30), glow=True), toon("lime", (190, 250, 10), glow=True)
FRONT, SIDE = toon("front", tex="front.png", lo=.14, hi_=.60), toon("side", tex="side.png", lo=.10)

# ---------- mesh helpers ----------
def obj(name, verts, faces, mats, fm=None, uv=None, ink=.021, bevel=0):
    me = bpy.data.meshes.new(name); me.from_pydata(verts, [], faces); [me.materials.append(m) for m in mats]
    if fm: [setattr(p, "material_index", fm[i]) for i, p in enumerate(me.polygons)]
    if uv:
        lay = me.uv_layers.new()
        for p in me.polygons:
            for li in p.loop_indices: lay.data[li].uv = uv(p.index, me.vertices[me.loops[li].vertex_index].co)
    ob = bpy.data.objects.new(name, me); sc.collection.objects.link(ob)
    if bevel:
        b = ob.modifiers.new("b", "BEVEL"); b.width, b.segments, b.harden_normals = bevel, 4, True
        for p in me.polygons: p.use_smooth = True
    if False:
        me.materials.append(INK); s = ob.modifiers.new("ink", "SOLIDIFY"); s.thickness, s.offset, s.use_flip_normals, s.use_even_offset = ink, 1, True, True
        s.material_offset = len(mats); s.thickness_clamp = 0
    return ob
def prism(poly, y0, y1):  # poly in x,z counterclockwise seen from the camera
    n = len(poly); v = [(x, y0, z) for x, z in poly] + [(x, y1, z) for x, z in poly]
    return v, [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [((i + 1) % n, i, i + n, (i + 1) % n + n) for i in range(n)]
def box(name, sx, sy, z0, z1, mat, top=1, **k):  # z0..z1 along the limb, top = taper
    a, b, c, d = sx / 2, sy / 2, sx / 2 * top, sy / 2 * top
    v = [(-a, -b, z0), (a, -b, z0), (a, b, z0), (-a, b, z0), (-c, -d, z1), (c, -d, z1), (c, d, z1), (-c, d, z1)]
    return obj(name, v, [(3, 2, 1, 0), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)], [mat], **k)
def tube(name, r0, r1, z0, z1, mat, n=20, **k):
    ring = lambda r, z: [(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n), z) for i in range(n)]
    ob = obj(name, ring(r0, z0) + ring(r1, z1), [tuple(range(n - 1, -1, -1)), tuple(range(n, 2 * n))] + [(i, (i + 1) % n, (i + 1) % n + n, i + n) for i in range(n)], [mat], **k)
    for p in ob.data.polygons: p.use_smooth = len(p.vertices) == 4
    ob.data.set_sharp_from_angle(angle=math.radians(40)); return ob
def disc(name, r, y, mat, cx=1017, cy=623, n=64, uv=True, thick=0):
    v, f = prism([(r * math.cos(2 * math.pi * i / n), r * math.sin(2 * math.pi * i / n)) for i in range(n)], y, y + (thick or .004))
    return obj(name, v, f, [mat], uv=(lambda pi, c: ((cx + c.x * PX) / 2048, 1 - (cy - c.z * PX) / 1152)) if uv else None, ink=.012 if thick else 0)
def ball(name, r, mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=16, ring_count=10, radius=r); ob = bpy.context.object; ob.name = name; ob.data.materials.append(mat)
    for p in ob.data.polygons: p.use_smooth = True
    return ob

# ---------- body ----------
D = .48; h, w, ch = .508, .492, .075
root = bpy.data.objects.new("body", None); sc.collection.objects.link(root)
octo = [(-w + ch, -h), (w - ch, -h), (w, -h + ch), (w, h - ch), (w - ch, h), (-w + ch, h), (-w, h - ch), (-w, -h + ch)]
v, f = prism(octo, -D / 2, D / 2)
def body_uv(pi, c):
    if pi == 0: return ((1023.5 + c.x * PX) / 2048, 1 - (636 - c.z * PX) / 1152)
    u = (c.y + D / 2) / D; tx = 1060 + 165 * u
    return (tx / 2048, 1 - (575 - c.z / h * 545) / 1152)
body = obj("shell", v, f, [FRONT, DARK, SIDE], fm=[0, 1] + [1, 1, 2, 1, 1, 1, 2, 1], uv=body_uv)
parts = [body]
fan = disc("fan", 414 / PX, -D / 2 - .012, FRONT); hub = disc("hub", 180 / PX, -D / 2 - .07, HUB, uv=False, thick=.06)
eyes = [disc(f"eye{i}", .060, -D / 2 - .078, LIME, uv=False) for i in (0, 1)]
lids = [disc(f"lid{i}", .085, -D / 2 - .084, HUB, uv=False) for i in (0, 1)]
FC = Vector(((1017 - 1023.5) / PX, 0, (636 - 623) / PX))
strip = obj("strip", *prism([(.485, -.36), (.56, -.31), (.56, .31), (.485, .36)], -D / 2 + .02, .06), [LIME], ink=.018)
comb = [obj(f"comb{i}", *prism([(x0, h - .005), (x1, h - .005), (x1, z), (x0, z)], -.07, .07), [FRONT, GOLD], fm=[0, 1, 1, 1, 1, 1],
            uv=lambda pi, c: ((1023.5 + c.x * PX) / 2048, 1 - (636 - c.z * PX) / 1152), ink=.016) for i, (x0, x1, z) in enumerate(((-.395, -.29, .632), (-.28, .28, .632), (.285, .392, .632)))]
hips = obj("hips", *prism([(-.25, -.70), (.25, -.70), (.36, -.49), (-.36, -.49)], -.17, .17), [DARK]); parts.append(hips)
parts.remove(hips); hips.parent = root
for ob in [*parts, fan, hub, *eyes, *lids, strip, *comb]: ob.parent = root

# ---------- limbs: every piece points along +z, fist and boot at the end ----------
class Limb:
    def __init__(s, n, arm):
        s.arm = arm; s.L = (.30, .27) if arm else (.27, .27)
        s.a = [tube(n + "up", .088, .084, 0, s.L[0], GREY)]; s.j = ball(n + "joint", .100 if arm else .125, GREY); s.root = ball(n + "root", .105 if arm else .125, DARK)
        if arm:
            s.b = [tube(n + "fore", .086, .098, 0, s.L[1], GREY), tube(n + "cuff", .135, .145, s.L[1] - .14, s.L[1] - .01, YEL)]
            z = s.L[1]; s.b += [box(n + "palm", .23, .20, z, z + .12, GREY, bevel=.035)]
            s.b += [box(f"{n}f{i}", .056, .225, z + .03, z + .19, GREY, bevel=.026) for i in range(4)]
            for i in range(4): s.b[-4 + i]["dx"] = -.087 + .058 * i
            s.b += [box(n + "thumb", .12, .05, z + .04, z + .11, GREY, bevel=.024)]; s.b[-1]["dy"] = -.125
        else:
            s.b = [tube(n + "shin", .100, .135, 0, s.L[1] - .06, GREY), tube(n + "ring", .122, .128, .075, .11, DARK)]
            boot = [(-.16, 0), (.16, 0), (.16, .10), (.12, .20), (-.12, .20), (-.16, .10)]
            s.foot = [obj(n + "boot", *prism(boot, -.27, .13), [GREY]), obj(n + "sole", *prism([(-.175, 0), (.175, 0), (.175, .045), (-.175, .045)], -.285, .14), [DARK], ink=.016),
                      obj(n + "toe", *prism([(-.168, .05), (.168, .05), (.168, .11), (.125, .185), (-.125, .185), (-.168, .11)], -.282, -.10), [YEL], ink=.014)]
    def pose(s, p, q, pole, sc_, front=(0, -1, 0), foot=None):
        l0, l1 = s.L[0] * sc_, (s.L[1] + (.08 if s.arm else 0)) * sc_; d = q - p; L = max(d.length, 1e-4); u = d / L
        stretch = max(1, L / (l0 + l1) * 1.001); l0 *= stretch; l1 *= stretch; L = max(L, abs(l0 - l1) + 1e-3)
        a = (l0 * l0 - l1 * l1 + L * L) / (2 * L); hgt = math.sqrt(max(l0 * l0 - a * a, 0)); pv = Vector(pole); pv = (pv - u * pv.dot(u)).normalized(); k = p + u * a + pv * hgt
        def aim(fr, to, l):
            z = (to - fr).normalized(); y = -(Vector(front) - z * Vector(front).dot(z))
            if y.length < .05: y = -(Vector((0, 0, 1)) - z * z.z)
            y.normalize(); x = y.cross(z); return Matrix.Translation(fr) @ Matrix((x, y, z)).transposed().to_4x4() @ Matrix.Diagonal((sc_, sc_, sc_ * l, 1))
        ma, mb = aim(p, k, stretch), aim(k, q, 1 if s.arm else stretch)
        for o_ in s.a: o_.matrix_world = ma
        if s.arm and stretch > 1.02:  # rubber hose reach: tube stretches, cuff and fist keep their shape at the far end
            nat = (s.L[1] + .08) * sc_; mb = aim(q - (q - k).normalized() * nat, q, 1); s.b[0].matrix_world = aim(k, q, (q - k).length / nat)
        for o_ in (s.b[1:] if s.arm and stretch > 1.02 else s.b): o_.matrix_world = mb @ Matrix.Translation((o_.get("dx", 0), o_.get("dy", 0), 0))
        s.j.matrix_world = Matrix.Translation(k) @ Matrix.Scale(sc_, 4); s.root.matrix_world = Matrix.Translation(p) @ Matrix.Scale(sc_, 4)
        if not s.arm:
            for o_ in s.foot: o_.matrix_world = Matrix.Translation(q) @ foot @ Matrix.Scale(sc_, 4) @ Matrix.Translation((0, 0, -.17))
AL, AR, LL, LR = Limb("aL", 1), Limb("aR", 1), Limb("lL", 0), Limb("lR", 0)

# ---------- key poses. hands/feet are offsets in body space ('b') or world ('w') ----------
g = lambda x, y=0, z=0: W2(x, 1080)[0]
K = {  # frame: x,z of body centre, scale, squash, roll, pitch, yaw, hands L/R, elbow poles, hips vs chest, feet L/R, foot pitch, eye look x/z, eye open
    4:  dict(c=W2(880, 900), s=.46, q=1.30, r=(40, -6, 16), hl=("b", -.70, -.15, .62), hr=("b", .80, .05, -.50), fl=("b", -.20, .15, -1.02), fr=("b", .34, .25, -1.12), fp=45, e=(-.02, .03), o=1.1, h=(-10, 0)),
    6:  dict(c=W2(812, 735), s=.64, q=1.14, r=(20, -12, 24), hl=("b", -.95, -.10, .42), hr=("b", 1.00, .05, .20), fl=("b", -.32, -.20, -.80), fr=("b", .30, .20, -.98), fp=30, e=(-.01, .01), o=1.15, h=(-12, 10)),
    8:  dict(c=W2(770, 688), s=.75, q=1.02, r=(8, -8, 26), hl=("b", -1.0, -.10, .34), hr=("b", 1.05, .05, .34), fl=("b", -.32, -.25, -.74), fr=("b", .30, -.10, -.78), fp=20, e=(-.01, -.03), o=1.15, h=(-6, 10)),
    10: dict(c=W2(735, 725), s=.82, q=1.10, r=(-2, 4, 26), hl=("b", -.80, -.30, -.10), hr=("b", 1.08, .10, .38), fl=("b", -.34, -.05, -.98), fr=("b", .34, .0, -.98), fp=8, e=(0, -.05), o=1, h=(4, 0), pl=(-.6, .2, .8)),
    11: dict(c=W2(712, 800), s=.88, q=1.18, r=(-5, 8, 26), hl=("b", -.60, -.40, -.60), hr=("b", 1.05, .10, .42), fl=("b", -.34, -.05, -1.0), fr=("b", .34, .0, -1.0), fp=3, e=(0, -.05), o=.7, h=(6, -4), pl=(-.4, .1, 1)),
    12: dict(c=W2(692, 895), s=.97, q=.80, r=(-8, 14, 24), hl=("w", g(660), -.40, .28), hr=("b", 1.04, .10, .36), fl=("w", g(522), -0.05, .15), fr=("w", g(792), 0, .15), fp=0, e=(0, -.05), o=.4, h=(8, -8), pl=(-.5, .1, 1), pr=(.5, .3, 1)),
    14: dict(c=W2(690, 912), s=.98, q=.78, r=(-13, 17, 24), hl=("w", g(664), -.42, .13), hr=("b", 1.04, .10, .08), fl=("w", g(522), -0.05, .15), fr=("w", g(792), 0, .15), fp=0, e=(0, -.05), o=.3, h=(12, -10), pl=(-.5, .1, 1), pr=(.5, .3, 1)),
    17: dict(c=W2(690, 900), s=.97, q=.85, r=(-13, 13, 25), hl=("w", g(664), -.42, .13), hr=("b", 1.02, .05, -.12), fl=("w", g(522), -0.05, .15), fr=("w", g(792), 0, .15), fp=0, e=(0, -.03), o=.95, h=(11, -8), pl=(-.5, .1, 1), pr=(.5, .3, 1)),
    19: dict(c=W2(690, 850), s=.94, q=.98, r=(-6, 14, 25), hl=("w", g(664), -.42, .13), hr=("b", .95, .05, -.30), fl=("w", g(530), 0, .15), fr=("w", g(788), 0, .15), fp=0, e=(0, -.02), o=1, h=(-2, 6), pl=(-.3, 0, 1), pr=(.6, .2, .8)),
    22: dict(c=W2(677, 730), s=.88, q=1.12, r=(-17, 0, 33), hl=("b", -.85, -.20, -.40), hr=("b", .90, -.10, -.42), fl=("w", g(588), 0, .15), fr=("w", g(772), 0, .15), fp=0, e=(.01, .0), o=1.1, h=(6, 4), pl=(-1, 0, .3), pr=(1, 0, .3)),
    25: dict(c=W2(675, 790), s=.88, q=.95, r=(-13, -4, 31), hl=("b", -.52, -.12, -.60), hr=("b", .56, -.12, -.60), fl=("w", g(592), 0, .15), fr=("w", g(772), 0, .15), fp=0, e=(.02, .02), o=1, h=(4, 0), pl=(-1, 0, .35), pr=(1, 0, .35)),
    28: dict(c=W2(675, 770), s=.88, q=1.0, r=(-16, -8, 32), hl=("b", -.48, -.14, -.64), hr=("b", .52, -.14, -.64), fl=("w", g(592), 0, .15), fr=("w", g(772), 0, .15), fp=0, e=(.03, .055), o=1, h=(5, 0), pl=(-1, 0, .35), pr=(1, 0, .35))}
# alive while he waits: breathing, a blink, then one proud nod back at the smirk
for f_, dy, q_, pit, op, ez in ((34, 3, .99, -8, 1, .055), (40, 0, 1.0, -9, 1, .06), (42, 1, 1.0, -9, .12, .06), (44, 0, 1.0, -9, 1, .06), (47, 12, .95, 3, .8, .02), (50, -4, 1.03, -12, 1.05, .06), (53, 1, 1.0, -9, 1, .06), (59, 2, .995, -9, 1, .06)):
    K[f_] = dict(K[28], c=(K[28]["c"][0], K[28]["c"][1] - dy / 270), q=q_, r=(-16, pit, 32), o=op, e=(.03, ez))
FRAMES = list(range(4, 60, 2))
if os.environ.get("SHOT") == "punch":
    at = lambda px, py, y: ("w", (px - 1024) / 1620 * (y + 6), y, .5 + (945 - py) / 1620 * (y + 6))
    guard = dict(hl=("b", -.66, -.50, .22), pl=(-.6, .3, -1), an=1, o=1, e=(0, 0))
    K = {0: dict(guard, c=W2(930, 900), s=1.35, q=1.22, r=(6, 4, 14), hr=("b", .95, .25, -.45), pr=(1, .5, -.2), fl=("b", -.24, .10, -1.10), fr=("b", .26, .20, -1.14), fp=35, h=(0, 0)),
         3: dict(guard, c=W2(900, 560), s=1.62, q=1.03, r=(-7, -6, 26), hr=("b", .88, .42, -.20), pr=(1, .6, .1), fl=("b", -.34, -.42, -.86), fr=("b", .34, .30, -.92), fp=20, h=(6, -14)),
         7: dict(guard, c=W2(885, 575), s=1.58, q=.95, r=(-11, -9, 34), hr=("b", .84, .50, -.16), pr=(1, .6, .1), fl=("b", -.36, -.46, -.80), fr=("b", .36, .34, -.86), fp=18, h=(8, -20)),
         9: dict(guard, c=W2(900, 540), s=1.62, q=1.05, r=(-6, 2, 4), hr=at(1330, 720, -1.9), pr=(1, .3, -.4), fl=("b", -.36, .10, -.90), fr=("b", .32, .40, -.90), fp=30, h=(0, 10)),
         11: dict(guard, c=W2(860, 480), s=1.62, q=1.10, r=(-12, 8, -20), hr=at(1440, 800, -3.75), pr=(1, .3, -.4), fl=("b", -.34, .35, -.92), fr=("b", .28, .50, -.90), fp=45, h=(-4, 18))}
    FRAMES = [0, 2, 4, 6, 7, 9, 10, 11]
def ease(t): return t * t * (3 - 2 * t)
def solve(f):
    ks = sorted(K); a = max([k for k in ks if k <= f] or [ks[0]]); b = min([k for k in ks if k >= f] or [ks[-1]]); t = 0 if a == b else (f - a) / (b - a)
    t = t if a < 12 else (1 - (1 - t) ** 2 if a in (12, 19) else ease(t)); A, B = K[a], K[b]; mix = lambda p, q: p + (q - p) * t
    def resolve(P):
        s = P["s"]; R = Matrix.Rotation(math.radians(P["r"][0]), 4, "Y") @ Matrix.Rotation(math.radians(P["r"][1]), 4, "X") @ Matrix.Rotation(math.radians(P["r"][2]), 4, "Z")
        M = Matrix.Translation((P["c"][0], 0, P["c"][1])) @ R @ Matrix.Scale(s, 4)
        return {k: (M @ Vector(P[k][1:]) if P[k][0] == "b" else Vector(P[k][1:])) for k in ("hl", "hr", "fl", "fr")}
    ha, hb = resolve(A), resolve(B); s, q = mix(A["s"], B["s"]), mix(A["q"], B["q"]); r = [math.radians(mix(x, y)) for x, y in zip(A["r"], B["r"])]
    R = Matrix.Rotation(r[0], 4, "Y") @ Matrix.Rotation(r[1], 4, "X") @ Matrix.Rotation(r[2], 4, "Z"); k = 1 / math.sqrt(q)
    M = Matrix.Translation((mix(A["c"][0], B["c"][0]), 0, mix(A["c"][1], B["c"][1]))) @ R @ Matrix.Diagonal((s * k, s * k, s * q, 1)); root.matrix_world = M
    spin = Matrix.Rotation(math.radians(-(f * 23 if f < 30 else 690 + (f - 30) * 14)), 4, "Y"); fan.matrix_basis = Matrix.Translation(FC) @ spin; hub.matrix_basis = Matrix.Translation(FC)
    ex, ez, op = mix(A["e"][0], B["e"][0]), mix(A["e"][1], B["e"][1]), mix(A["o"], B["o"])
    for i, eo in enumerate(eyes): eo.matrix_basis = Matrix.Translation(FC + Vector((-.086 + .172 * i + ex, 0, ez))) @ Matrix.Diagonal((1, 1, op, 1))
    an = mix(A.get('an', 0), B.get('an', 0))  # angry lids slide down over the eyes, inner corners lowest
    for i, lo_ in enumerate(lids): lo_.matrix_basis = Matrix.Translation(FC + Vector((-.086 + .172 * i + ex + (.022 if i == 0 else -.022) * an, 0, ez + .15 - .060 * an))) @ Matrix.Diagonal((1.25, 1, 1, 1)); lo_.hide_render = an < .05
    P = {n: ha[n].lerp(hb[n], t) for n in ha}; fp = Matrix.Rotation(math.radians(mix(A["fp"], B["fp"])), 4, "X")
    pl, pr_ = [Vector(A.get(n, d)).lerp(Vector(B.get(n, d)), t) for n, d in (("pl", (-1, .3, .1)), ("pr", (1, .3, .1)))]
    hv = [math.radians(mix(x, y)) for x, y in zip(A.get("h", (0, 0)), B.get("h", (0, 0)))]; H = Matrix.Translation((0, 0, -.5)) @ Matrix.Rotation(hv[0], 4, 'Y') @ Matrix.Rotation(hv[1], 4, 'Z') @ Matrix.Translation((0, 0, .5)); hips.matrix_basis = H; MH = M @ H
    AL.pose(M @ Vector((-.53, .02, -.20)), P["hl"], pl, s); AR.pose(M @ Vector((.60, .02, -.20)), P["hr"], pr_, s)
    LL.pose(MH @ Vector((-.20, 0, -.62)), P["fl"], (-1, -.35, .2), s, foot=fp @ Matrix.Rotation(math.radians(-12), 4, "Z")); LR.pose(MH @ Vector((.20, 0, -.62)), P["fr"], (1, -.35, .2), s, foot=fp @ Matrix.Rotation(math.radians(12), 4, "Z"))

# ---------- camera, light, render ----------
cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co
co.location, co.rotation_euler = (0, -6, .5), (math.pi / 2, 0, 0); cam.sensor_width, cam.lens, cam.shift_y = 36, 1620 / 2048 * 36, (945 - 576) / 2048
sun = bpy.data.lights.new("key", "SUN"); sun.energy, sun.use_shadow = 3.2, False; so = bpy.data.objects.new("key", sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(48), 0, math.radians(-32))
r = sc.render; r.engine = "BLENDER_EEVEE"; r.resolution_x, r.resolution_y, r.film_transparent = 2048, 1152, True; r.image_settings.file_format, r.image_settings.color_mode = "PNG", "RGBA"
sc.view_settings.view_transform = "Standard"; sc.eevee.taa_render_samples = 24; r.dither_intensity = 0
# part map: red = which part, green/blue = which way the face points
pm = bpy.data.materials.new("partmap"); pm.use_nodes = True; n, l = pm.node_tree.nodes, pm.node_tree.links; n.clear()
o_, e_, oi, ge, sx_, cb = [n.new("ShaderNode" + t) for t in ("OutputMaterial", "Emission", "ObjectInfo", "NewGeometry", "SeparateXYZ", "CombineColor")]
vt = n.new("ShaderNodeVectorTransform"); vt.vector_type, vt.convert_from, vt.convert_to = "NORMAL", "WORLD", "CAMERA"; l.new(ge.outputs["Normal"], vt.inputs[0]); l.new(vt.outputs[0], sx_.inputs[0])
def half(sock):
    m = n.new("ShaderNodeMath"); m.operation = "MULTIPLY_ADD"; m.inputs[1].default_value = m.inputs[2].default_value = .5; l.new(sock, m.inputs[0]); return m.outputs[0]
l.new(oi.outputs["Object Index"], cb.inputs[0]); l.new(half(sx_.outputs[0]), cb.inputs[1]); l.new(half(sx_.outputs[1]), cb.inputs[2]); l.new(cb.outputs[0], e_.inputs[0]); l.new(e_.outputs[0], o_.inputs[0])
sep_ = n.new("ShaderNodeMath"); sep_.operation = "DIVIDE"; sep_.inputs[1].default_value = 64; l.new(oi.outputs["Object Index"], sep_.inputs[0]); l.new(sep_.outputs[0], cb.inputs[0])
for i, ob in enumerate(x for x in bpy.data.objects if x.type == "MESH"): ob.pass_index = i % 30 + 1
for lb in (AL, AR):
    for i, ob in enumerate(lb.b[2:]): ob.pass_index = 42 + i
os.makedirs(OUT, exist_ok=True)
for f_ in (FRAMES if WHICH == "all" else [int(x) for x in WHICH.split(",")]):
    solve(f_); bpy.context.view_layer.update(); r.filepath = f"{OUT}/{f_:03d}.png"; bpy.ops.render.render(write_still=True)
    vl = sc.view_layers[0]; vl.material_override = pm; sc.view_settings.view_transform = "Raw"; keep = sc.eevee.taa_render_samples, r.filter_size; sc.eevee.taa_render_samples, r.filter_size = 1, 0
    r.filepath = f"{OUT}/{f_:03d}_id.png"; bpy.ops.render.render(write_still=True)
    vl.material_override = None; sc.view_settings.view_transform = "Standard"; sc.eevee.taa_render_samples, r.filter_size = keep
solve(28); bpy.ops.wm.save_as_mainfile(filepath=HERE + "/roku.blend")
