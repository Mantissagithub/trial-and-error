"""a folded paper racing car in silver, black and teal. three front wings, the third one is the five element wing from his paper.
blender -b -P car/car.py -- still name wing eyex eyey eyez atx aty atz lens   |   -- drive from to"""
import bpy, math, sys, random
from mathutils import Vector, Matrix
sys.path.insert(0, bpy.path.abspath("//") or "."); import os; HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE)); import toon
bpy.ops.wm.read_factory_settings(use_empty=True); toon.stage(1920, 1080); sc = bpy.context.scene; KEY = bpy.data.objects['key']; KEY.data.use_shadow = True; KEY.data.angle = .004; col = sc.collection
SILVER, BLACK, TEAL, TYRE, RIM, DARK, CREAM = [toon.toon(n, c) for n, c in (("silver", (196, 200, 206)), ("black", (58, 57, 69)), ("teal", (0, 198, 178)), ("tyre", (40, 38, 46)), ("rim", (118, 120, 130)), ("dark", (18, 17, 22)), ("cream", (226, 217, 198)))]
CAR = bpy.data.objects.new("car", None); col.objects.link(CAR); PART = [1]
def mesh(name, v, f, m, parent=CAR, part=None, mats=None):
    me = bpy.data.meshes.new(name); me.from_pydata([tuple(p) for p in v], [], f); [me.materials.append(q) for q in (mats or [m])]; me.update(); o = bpy.data.objects.new(name, me); col.objects.link(o); o.parent = parent; PART[0] = PART[0] % 118 + 1; o.pass_index = part or PART[0]; return o
def loft(name, st, m, parent=CAR, cap=True, cut=None):  # stations (x, half width low, half width mid, half width top, z low, z mid, z top): folded, never round
    v = []; f = []
    for x, a, b, c, z0, z1, z2 in st: v += [(x, -a, z0), (x, a, z0), (x, b, z1), (x, c, z2), (x, -c, z2), (x, -b, z1)]
    for i in range(len(st) - 1): f += [(6 * i + j, 6 * i + (j + 1) % 6, 6 * i + 6 + (j + 1) % 6, 6 * i + 6 + j) for j in range(6)]
    if cap: f += [tuple(range(5, -1, -1)), tuple(6 * (len(st) - 1) + j for j in range(6))]
    o = mesh(name, v, f, m, parent, mats=[m] if cut is None else [m, cut[1]]);
    if cut: [setattr(p, "material_index", 1) for p in o.data.polygons if p.center.x > cut[0]]
    return o
def plate(name, pts, t, m, parent=CAR, mats=None):  # a flat piece of card, pts in 3d, thickness along its normal
    P = [Vector(p) for p in pts]; n = (P[1] - P[0]).cross(P[2] - P[0]).normalized() * t / 2; k = len(P); return mesh(name, [p + n for p in P] + [p - n for p in P], [tuple(range(k)), tuple(range(2 * k - 1, k - 1, -1))] + [(i, k + i, k + (i + 1) % k, (i + 1) % k) for i in range(k)], m, parent)
# body: silver nose, black behind it, one teal fold between
loft("nose", [(2.62, .05, .07, .04, .20, .25, .29), (2.1, .11, .14, .09, .22, .32, .40), (1.45, .17, .21, .14, .22, .40, .53), (.98, .22, .27, .19, .20, .44, .62)], SILVER)
loft("tub", [(.98, .22, .27, .19, .20, .44, .62), (.52, .27, .33, .23, .16, .46, .68), (.18, .30, .36, .24, .14, .46, .66)], BLACK)
loft("engine", [(-.28, .30, .36, .20, .14, .48, .80), (-.42, .30, .35, .11, .14, .52, 1.02), (-1.05, .24, .28, .07, .16, .48, .86), (-1.75, .13, .15, .04, .20, .40, .60), (-2.10, .07, .08, .03, .24, .34, .42)], BLACK)
loft("hole", [(.18, .30, .36, .24, .14, .40, .52), (-.28, .30, .36, .22, .14, .40, .52)], DARK); plate("intake", [(-.40, -.09, .84), (-.40, .09, .84), (-.41, .07, .985), (-.41, -.07, .985)], .02, DARK)
for s in (-1, 1):
    side = [(.30, .33, .34), (.05, .74, .40), (-.62, .74, .38), (-1.30, .46, .30), (-1.72, .22, .24)]; v = []; f = []
    for x, y, h in side: v += [(x, s * .26, .12), (x, s * y, .12), (x, s * (y - .02), .10 + h * .75), (x, s * (y - .16 if y > .4 else y - .03), .12 + h), (x, s * .26, .14 + h)]
    for i in range(4): f += [(5 * i + j, 5 * i + (j + 1) % 5, 5 * i + 5 + (j + 1) % 5, 5 * i + 5 + j) for j in range(5)]
    o = mesh(f"pod{s}", v, f + [(0, 1, 2, 3, 4), (24, 23, 22, 21, 20)], BLACK); plate(f"duct{s}", [(.315, s * .36, .20), (.085, s * .70, .20), (.085, s * .69, .42), (.315, s * .36, .42)], .02, DARK)
    plate(f"line{s}", [(.02, s * .762, .30), (-.62, s * .762, .29), (-1.28, s * .482, .24), (-1.28, s * .484, .275), (-.62, s * .764, .335), (.02, s * .764, .345)], .012, TEAL)
    plate(f"line2{s}", [(1.02, s * .262, .415), (.20, s * .352, .43), (.20, s * .354, .468), (1.02, s * .264, .447)], .012, TEAL)
    plate(f"fin{s}", [(-1.70, s * .52, .44), (-2.28, s * .52, .52), (-2.32, s * .52, 1.06), (-1.86, s * .52, 1.02)], .025, BLACK); plate(f"fint{s}", [(-1.875, s * .536, .955), (-2.315, s * .536, .995), (-2.32, s * .536, 1.05), (-1.865, s * .536, 1.01)], .012, TEAL)
    plate(f"mir{s}", [(.42, s * .40, .70), (.42, s * .56, .70), (.42, s * .56, .78), (.42, s * .40, .78)], .05, SILVER); plate(f"halo{s}", [(.50, 0, .92), (.30, s * .20, .93), (-.16, s * .27, .88), (-.16, s * .22, .87), (.27, s * .155, .925), (.44, 0, .92)], .055, SILVER); plate(f"halob{s}", [(-.10, s * .25, .89), (-.20, s * .25, .88), (-.40, s * .27, .62), (-.27, s * .30, .60)], .05, SILVER); plate(f"mirs{s}", [(.44, s * .27, .60), (.38, s * .27, .60), (.40, s * .47, .73), (.44, s * .47, .73)], .02, DARK)
plate("halop", [(.60, -.025, .67), (.60, .025, .67), (.47, .025, .93), (.47, -.025, .93)], .05, SILVER)
plate("floor", [(.95, -.30, .085), (.55, -.76, .085), (-1.35, -.80, .085), (-1.95, -.40, .085), (-1.95, .40, .085), (-1.35, .80, .085), (.55, .76, .085), (.95, .30, .085)], .03, DARK); plate("shark", [(-.60, 0, .98), (-1.05, 0, .84), (-1.72, 0, .58), (-1.72, 0, .82), (-1.3, 0, .98)], .02, TEAL)
def wingel(name, y0, y1, x, z, chord, ang, m, parent, sweep=0., dip=0., n=6, curve=.16, t=.022):  # one curved element, folded along the span
    v = []; f = []; q = 5
    for i in range(n + 1):
        y = y0 + (y1 - y0) * i / n; u = abs(y) / max(abs(y0), abs(y1)); xs = x - sweep * u; zs = z - dip * (1 - u)
        for j in range(q): c = j / (q - 1); a = ang * (.35 + .9 * c); v.append((xs - chord * c * math.cos(ang), y, zs + chord * c * math.sin(ang) - curve * chord * math.sin(math.pi * c)))
    k = len(v); v += [(a, b, c + t) for a, b, c in v]
    for i in range(n):
        for j in range(q - 1): p = i * q + j; f += [(p, p + 1, p + q + 1, p + q), (k + p, k + p + q, k + p + q + 1, k + p + 1)]
        f += [(i * q, (i + 1) * q, k + (i + 1) * q, k + i * q), (i * q + q - 1, k + i * q + q - 1, k + (i + 1) * q + q - 1, (i + 1) * q + q - 1)]
    f += [tuple([j for j in range(q)] + [k + j for j in range(q - 1, -1, -1)]), tuple([n * q + j for j in range(q - 1, -1, -1)] + [k + n * q + j for j in range(q)])]; return mesh(name, v, f, m, parent)
wingel("rw1", -.51, .51, -1.86, .90, .34, .30, BLACK, CAR, n=2); wingel("rw2", -.51, .51, -2.12, 1.04, .20, .75, SILVER, CAR, n=2); plate("pyl", [(-1.72, 0, .50), (-1.98, 0, .44), (-2.08, 0, .92), (-1.94, 0, .92)], .04, BLACK)
GOLD = toon.toon("gold", (232, 172, 40)); LIME = toon.toon("lime", (176, 255, 0), glow=True); FAN = toon.toon("fan", (128, 88, 72)); BOX = toon.toon("box", (92, 84, 92)); HUB = toon.toon("hubk", (16, 14, 20), glow=True)
ROKU = bpy.data.objects.new("roku", None); col.objects.link(ROKU); ROKU.parent = CAR; ROKU.location = (-.02, 0, .72); ROKU.scale = (1.22,) * 3
def cube(n, x0, x1, y, z0, z1, m, par=ROKU, c=.03): b_ = [(-y + c, z0), (y - c, z0), (y, z0 + c), (y, z1 - c), (y - c, z1), (-y + c, z1), (-y, z1 - c), (-y, z0 + c)]; v = [(x, a, b) for x in (x0, x1) for a, b in b_]; return mesh(n, v, [tuple(range(7, -1, -1)), tuple(range(8, 16))] + [(i, (i + 1) % 8, 8 + (i + 1) % 8, 8 + i) for i in range(8)], m, par)
def disc(n, x, r, m, sy=1., cy=0., cz=.20, k=28): return mesh(n, [(x, cy + r * sy * math.cos(2 * math.pi * i / k), cz + r * math.sin(2 * math.pi * i / k)) for i in range(k)], [tuple(range(k))], m, ROKU)
cube("rbox", -.16, .05, .205, 0, .41, BOX); cube("rcomb", -.09, -.01, .13, .41, .455, GOLD, c=.005); disc("rwell", .053, .175, DARK)
for k in range(9):
    a = 2 * math.pi * k / 9; pts = [(.056, .05 * math.cos(a), .05 * math.sin(a)), (.060, .11 * math.cos(a + .30), .11 * math.sin(a + .30)), (.056, .168 * math.cos(a + .42), .168 * math.sin(a + .42)), (.056, .168 * math.cos(a + .86), .168 * math.sin(a + .86)), (.060, .11 * math.cos(a + .84), .11 * math.sin(a + .84)), (.056, .05 * math.cos(a + .64), .05 * math.sin(a + .64))]; mesh("rbl", [(x, y, z + .20) for x, y, z in pts], [tuple(range(6))], FAN, ROKU, part=119)
disc("rhub", .064, .074, HUB); EYE = [disc(f"reye{s}", .069, .033, LIME, .60, s * .029) for s in (-1, 1)]; [plate(f"rst{s}", [(.052, s * .205, .335), (.052, s * .165, .405), (.052, s * .125, .405), (.052, s * .205, .295)], .006, GOLD, ROKU) for s in (-1,)]
for s in (-1, 1): plate(f"rarm{s}", [(-.04, s * .21, .10), (.05, s * .24, .06), (.30, s * .16, .06), (.30, s * .12, .10), (.05, s * .19, .12)], .05, BOX, ROKU); cube(f"rfist{s}", .27, .36, .045, .04, .12, GOLD, ROKU, .01).location = (0, s * .14, 0)
# the wings
WG = []
def group(k): g = bpy.data.objects.new(f"wing{k}", None); col.objects.link(g); g.parent = CAR; g.location = (2.55, 0, .22); WG.append(g); return g
g = group(0); plate("w0", [(.12, -.72, -.05), (.12, .72, -.05), (-.24, .72, -.05), (-.24, -.72, -.05)], .03, SILVER, g)  # one flat strip. confident
g = group(1); wingel("w1a", -.86, .86, .22, -.09, .30, .10, SILVER, g, n=4); wingel("w1b", -.86, .86, -.06, -.01, .22, .62, BLACK, g, n=4); [plate(f"w1e{s}", [(.26, s * .87, -.14), (-.32, s * .87, -.12), (-.32, s * .87, .16), (.06, s * .87, .12)], .025, BLACK, g) for s in (-1, 1)]
g = group(2)  # the one from the paper: five of them, swept, lowest in the middle, hooked end plates
for j in range(5): wingel(f"w2{j}", -.95, .95, .34 - .135 * j, -.075 + .043 * j + .016 * j * j / 2, .185, .10 + .13 * j, (SILVER, BLACK, SILVER, BLACK, TEAL)[j], g, sweep=.20, dip=.085, n=8, curve=.14)
for s in (-1, 1):
    plate(f"w2e{s}", [(.20, s * .965, -.10), (-.60, s * .965, -.09), (-.64, s * .965, .30), (-.44, s * .965, .34), (-.10, s * .965, .16)], .026, BLACK, g); plate(f"w2t{s}", [(-.62, s * .981, .235), (-.44, s * .981, .275), (-.10, s * .981, .115), (-.10, s * .981, .155), (-.44, s * .981, .335), (-.635, s * .981, .295)], .012, TEAL, g)
    plate(f"w2f{s}", [(.10, s * .97, -.095), (-.50, s * .97, -.095), (-.56, s * 1.13, -.075), (-.02, s * 1.10, -.085)], .02, SILVER, g); plate(f"w2p{s}", [(.06, s * .15, -.10), (-.14, s * .15, -.10), (-.20, s * .11, .08), (0, s * .11, .08)], .03, SILVER, g)
# wheels: rolled paper, twelve corners, so that you can see them turn
WHEEL = []
def wheel(x, y, r, w, steer):
    piv = bpy.data.objects.new("piv", None); col.objects.link(piv); piv.parent = CAR; piv.location = (x, y, r); ax = bpy.data.objects.new("ax", None); col.objects.link(ax); ax.parent = piv; N = 32; v = []; f = []; prof = [(r * .60, -w / 2), (r * .95, -w / 2), (r, -w * .36), (r, w * .36), (r * .95, w / 2), (r * .60, w / 2)]
    for i in range(N): a = 2 * math.pi * i / N; v += [(q * math.cos(a), h, q * math.sin(a)) for q, h in prof]
    for i in range(N): f += [(6 * i + j, 6 * i + j + 1, 6 * ((i + 1) % N) + j + 1, 6 * ((i + 1) % N) + j) for j in range(5)]
    mesh("tyre", v, f, TYRE, ax, part=121); s = 1 if y > 0 else -1; y0 = s * w * .30
    ring = [(r * .60 * math.cos(2 * math.pi * i / N), y0, r * .60 * math.sin(2 * math.pi * i / N)) for i in range(N)]; mesh("disc", ring + [(0, y0 + s * .05, 0)], [(i, (i + 1) % N, N) for i in range(N)], DARK, ax, part=122)
    for k in range(5): a = 2 * math.pi * k / 5; d, e = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a)); plate(f"spoke{k}", [(d[0] * r * .10 + e[0] * .035, y0 + s * .055, d[1] * r * .10 + e[1] * .035), (d[0] * r * .10 - e[0] * .035, y0 + s * .055, d[1] * r * .10 - e[1] * .035), (d[0] * r * .59 - e[0] * .055, y0 + s * .03, d[1] * r * .59 - e[1] * .055), (d[0] * r * .59 + e[0] * .055, y0 + s * .03, d[1] * r * .59 + e[1] * .055)], .02, TEAL if k == 0 else RIM, ax).pass_index = 123
    for k in range(0, 4): a = math.pi * k / 2; A = 2 * math.pi / 20; plate(f"mark{k}", [(r * .70 * math.cos(a), s * (w / 2 + .006), r * .70 * math.sin(a)), (r * .88 * math.cos(a), s * (w / 2 + .002), r * .88 * math.sin(a)), (r * .88 * math.cos(a + A * 2.2), s * (w / 2 + .002), r * .88 * math.sin(a + A * 2.2)), (r * .70 * math.cos(a + A * 2.2), s * (w / 2 + .006), r * .70 * math.sin(a + A * 2.2))], .008, SILVER, ax).pass_index = 124
    WHEEL.append((piv, ax, r, steer, x, y))
for s in (-1, 1): wheel(1.55, s * .80, .345, .30, True); wheel(-1.62, s * .78, .365, .40, False)
ARMS = [(x, s, plate(f"arm{x}{s}{k}", [(x + .22 * k, s * .14, z), (x + .22 * k + .05, s * .14, z), (x + .04, s * .70, .36), (x - .02, s * .70, .36)], .018, DARK)) for x in (1.55, -1.62) for s in (-1, 1) for k, z in ((-1, .40), (1, .30))]
# ---- the road: his wall, lying down
ROAD = bpy.data.objects.new("road", None); col.objects.link(ROAD); R = random.Random(4); GROUND = toon.toon("wall", (62, 60, 84)); PAP = toon.toon("paper", (214, 204, 184)); LINE = toon.toon("ln", (120, 112, 108)); THR = toon.toon("thread", (186, 240, 60), glow=True); SHA = toon.toon("sha", (24, 23, 34), glow=True)
TX = [toon.toon(f"p{k}", tex=f"{HERE}/p{k}.png") for k in range(10)]; PIN_ = toon.toon("pin", (190, 40, 40))
def road():
    mesh("ground", [(-60, -26, 0), (120, -26, 0), (120, 60, 0), (-60, 60, 0)], [(0, 1, 2, 3)], GROUND, None, part=250); q = 0; last = {}
    for i in range(150):
        lane = (-3.35, 3.3, 6.2, 9.0, 12.4)[i % 5]; x, y, a = -16 + 4.3 * (i // 5) + (i % 5) * .9 + R.uniform(-.5, .5), lane + R.uniform(-.35, .35), math.radians(47) + R.uniform(-.16, .16); w, h = 1.5, .965; c, s = math.cos(a), math.sin(a); rot = lambda u, v, z: (x + u * c - v * s, y + u * s + v * c, z); up = R.choice((0, 0, .10, .26))
        G_ = [(u / 4 * 2 - 1, v / 3 * 2 - 1) for v in range(4) for u in range(5)]; k = R.choice([t for t in range(10) if t != last.get(i % 5)]); last[i % 5] = k; o = mesh(f"pg{i}", [rot(u * w, v * h, .015 + up * max(0, u) ** 2 * max(0, -v + .4)) for u, v in G_], [(5 * v + u, 5 * v + u + 1, 5 * v + u + 6, 5 * v + u + 5) for v in range(3) for u in range(4)], TX[k], ROAD); o.pass_index = 130 + i % 110
        uv = o.data.uv_layers.new(); [setattr(uv.data[l], "uv", ((G_[o.data.loops[l].vertex_index][0] + 1) / 2, (G_[o.data.loops[l].vertex_index][1] + 1) / 2)) for l in range(len(o.data.loops))]
        mesh("pin", [rot(.07 * math.cos(t), h * .8 + .07 * math.sin(t), .07) for t in [2 * math.pi * j / 12 for j in range(12)]], [tuple(range(12))], PIN_, ROAD, part=248)
    n = 600; pts = [(-30 + i * .25, -1.42 + .10 * math.sin(i * .17), .05) for i in range(n)]; mesh("thread", [(x, y + d, z) for x, y, z in pts for d in (-.075, .075)], [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(n - 1)], THR, ROAD, part=251)
    KEY.rotation_euler = (math.radians(47), 0, math.radians(24)); KEY.data.energy = 3.5; bar = lambda x0, y0, x1, y1, w: (lambda d: mesh("bar", [(x0 - d.y * w, y0 + d.x * w, 9), (x1 - d.y * w, y1 + d.x * w, 9), (x1 + d.y * w, y1 - d.x * w, 9), (x0 + d.y * w, y0 - d.x * w, 9)], [(0, 1, 2, 3)], DARK, ROAD, part=249))((Vector((x1, y1)) - Vector((x0, y0))).normalized())
    for i in range(34):  # the window grill, between the sun and the wall. only its shadow is ever seen
        x = -24 + 4.2 * i; o = [bar(x, -30, x, 50, .13)] + ([bar(x - .1, y + 1.5, x + 1.5, y, .11) for y in range(-27, 45, 9)] + [bar(x + 1.4, y, x - .1, y - 1.5, .11) for y in range(-27, 45, 9)] + [bar(x + .1, y + 1.5, x - 1.5, y, .11) for y in range(-27, 45, 9)] + [bar(x - 1.4, y, x + .1, y - 1.5, .11) for y in range(-27, 45, 9)] if i % 2 else []); [setattr(k, "visible_camera", False) for k in o]
    for y in range(-26, 46, 9): bar(-40, y - 3.4, 120, y - 3.4, .13).visible_camera = False
def pose(dist=0., steer=0., z=0., pitch=0., roll=0., yaw=0., wing=2, off=0., bump=(0, 0, 0, 0)):
    CAR.location = (0, 0, z); CAR.rotation_euler = (roll, pitch, yaw)
    for (p, a, r, st, x, y), b in zip(WHEEL, bump): p.location = (x, y, r + b - z * .6); p.rotation_euler = (0, 0, steer if st else 0); a.rotation_euler = (0, dist / r, 0)
    for k, g in enumerate(WG):
        on = k == wing; [setattr(c, "hide_render", not on) for c in g.children]; g.location = (2.55, 0, .22); g.rotation_euler = (0, 0, 0)
        if on and off > 0: g.location = (2.55 - 7.5 * off ** 1.5, 1.7 * off, .22 + 5.2 * off - 2.8 * off * off); g.rotation_euler = (4 * off, -9 * off, 2.4 * off)
A = sys.argv[sys.argv.index("--") + 1:]
if A[0] == "still":
    for q in " ".join(A[1:]).split("/"): n, w, *e = q.split(); e = list(map(float, e)); pose(wing=int(w), steer=.16, dist=.5); toon.look(e[:3], e[3:6], e[6]); toon.render(f"{HERE}/out/{n}")
else:
    road(); ez = lambda t: (lambda t: t * t * (3 - 2 * t))(min(1., max(0., t))); X = 0.; N = 96; V = lambda f: .10 + .20 * ez(f / 10.) - .20 * (ez((f - 20) / 5.) - ez((f - 32) / 8.)) * .8 + .12 * ez((f - 32) / 8.) - .26 * (ez((f - 48) / 5.) - ez((f - 60) / 6.)) + .62 * ez((f - 62) / 26.); D = [0.]; [D.append(D[-1] + V(f)) for f in range(N)]
    for f in range(int(A[1]), int(A[2])):
        w = 0 if f < 30 else 1 if f < 58 else 2; off = max(0, (f - 19) / 11.) if w == 0 else max(0, (f - 47) / 11.) if w == 1 else 0; acc = V(f + 1) - V(f); j = lambda k: .012 * math.sin(D[f] * (3.1 + k) + k * 2) * min(1, V(f) * 3)
        lift = .16 * math.exp(-((f - 23) / 3.) ** 2) + .13 * math.exp(-((f - 51) / 3.) ** 2); land = math.exp(-max(0, f - 59) / 3.) * math.sin((f - 59) * 1.5) * .05 if f >= 59 else 0; ROAD.location = (-D[f], 0, 0)
        lean = -1.6 * acc; ROKU.rotation_euler = (.05 * math.sin(f * .4) * min(1, V(f) * 2), lean, 0); ROKU.location = (-.02 + .4 * lean * .3, 0, .72 + abs(j(1)) * 1.2 + .5 * lift); wide_ = 1.5 if (18 <= f < 29 or 46 <= f < 57) else 1.; blink = .12 if f in (9, 10, 40, 41, 72) else 1.; [setattr(e, "scale", (1, wide_ ** .5, 1)) for e in EYE]; [setattr(e, "location", (0, 0, .20 * (1 - blink * wide_))) for e in EYE]; [setattr(e, "scale", (1, wide_ ** .4, blink * wide_)) for e in EYE]
        pose(D[f], .10 * math.sin(f * .13) * (f > 60), .02 + j(0) - land * .5, -.6 * acc - lift * .9 + land, .018 * math.sin(f * .21), .035 * math.sin(f * .13), w, off, [j(k) for k in range(4)]); u = ez((f - 60) / 34.); s = ez(f / 58.)
        toon.look((6.5 - .5 * s - 1.6 * u, -4.7 - .3 * s - 1.3 * u, 1.15 + .15 * s - .55 * u), (.62 - .25 * u, .05, .62 + .02 * u), 37 - 1.5 * u); 
        import json; from bpy_extras.object_utils import world_to_camera_view as wcv; bpy.context.view_layer.update(); px = lambda v: (lambda q: [q.x * 1920, (1 - q.y) * 1080])(wcv(sc, sc.camera, Vector(v))); J_ = dict(v=V(f), ground=[[c, px((*c, 0))] for c in ((1, -3), (3, -1), (2, 3), (-3, 3))], wheels=[[[c, px(a.parent.matrix_world @ Vector((c[0], math.copysign(.15, a.parent.location.y), c[1])))] for c in ((-.3, -.3), (.3, -.3), (.3, .3), (-.3, .3))] + [r] for (p_, a, r, st, x, y) in WHEEL if y < 0]); json.dump(J_, open(f"{HERE}/out/d_{f:03d}.json", "w")); toon.render(f"{HERE}/out/d_{f:03d}")
