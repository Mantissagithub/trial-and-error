"""the maze inside roku: a graphics chip. six clusters like on a real one, each its own maze from one seed, bus lanes between them, memory around.
blender -b -P maze.py -- seed out_prefix shot ..   shots: over low core fan.  writes <prefix>_<shot>.png and _n (normals) for the ink"""
import bpy, math, random, sys
from mathutils import Vector
import json
A = sys.argv[sys.argv.index("--") + 1:]; SEED, OUT, SHOTS = int(A[0]), A[1], A[2:]; R = random.Random(SEED)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; col = sc.collection
n, GAP, CX, CY = 17, 3, 3, 2  # cells per cluster, bus width, clusters
W, H = CX * n + (CX + 1) * GAP, CY * n + (CY + 1) * GAP; open_ = set(); D = ((1, 0), (-1, 0), (0, 1), (0, -1)); key = lambda a, b: (min(a, b), max(a, b))
org = [(GAP + i * (n + GAP), GAP + j * (n + GAP)) for j in range(CY) for i in range(CX)]; inside = lambda c: any(x <= c[0] < x + n and y <= c[1] < y + n for x, y in org)
for ox, oy in org:  # one maze per cluster: depth first, then a few loops, then gates to the bus
    st, seen = [(ox + n // 2, oy + n // 2)], {(ox + n // 2, oy + n // 2)}
    while st:
        c = st[-1]; q = [(c[0] + a, c[1] + b) for a, b in D if ox <= c[0] + a < ox + n and oy <= c[1] + b < oy + n and (c[0] + a, c[1] + b) not in seen]
        if q: d = R.choice(q); open_.add(key(c, d)); seen.add(d); st.append(d)
        else: st.pop()
    for _ in range(16): c = (R.randrange(ox, ox + n - 1), R.randrange(oy, oy + n - 1)); open_.add(key(c, (c[0] + 1, c[1])) if R.random() < .5 else key(c, (c[0], c[1] + 1)))
    for a, b, e in ((ox - 1, oy, 0), (ox + n - 1, oy, 0), (ox, oy - 1, 1), (ox, oy + n - 1, 1)): k = R.randrange(2, n - 2); open_.add(key((a, b + k), (a + 1, b + k)) if e == 0 else key((a + k, b), (a + k, b + 1)))
for x in range(W):
    for y in range(H):
        for d in ((x + 1, y), (x, y + 1)):
            if d[0] < W and d[1] < H and not inside((x, y)) and not inside(d): open_.add(key((x, y), d))
def solve(a, b):
    from collections import deque; q, pr = deque([a]), {a: None}
    while q:
        c = q.popleft()
        if c == b: break
        for dx, dy in D:
            e = (c[0] + dx, c[1] + dy)
            if 0 <= e[0] < W and 0 <= e[1] < H and e not in pr and key(c, e) in open_: pr[e] = c; q.append(e)
    p = [b]
    while pr.get(p[-1]) is not None: p.append(pr[p[-1]])
    return p[::-1]
START, GOAL = (org[0][0] + 1, org[0][1] + 2), (org[4][0] + n // 2, org[4][1] + n // 2); PATH = solve(START, GOAL); print("cells", W * H, "way from start to core", len(PATH), "steps, solvable", PATH[-1] == GOAL)
def mat(name, c, rough=.5, metal=0., glow=0.):
    m = bpy.data.materials.new(name); m.use_nodes = True; p = m.node_tree.nodes["Principled BSDF"]; p.inputs["Base Color"].default_value = (*c, 1); p.inputs["Roughness"].default_value = rough; p.inputs["Metallic"].default_value = metal
    if glow: p.inputs["Emission Color"].default_value = (*c, 1); p.inputs["Emission Strength"].default_value = glow
    return m
WAY, TR, SI, CU, FL, BLK, GOLD, SOL, LIME, CER = mat("way", (1., .56, .20), .3, 0, 9.), mat("trace", (1., .50, .16), .3, 0, 1.5), mat("silicon", (.060, .055, .075), .34, .25), mat("copper", (.78, .40, .17), .30, .9), mat("floor", (.022, .020, .030), .42, .2), mat("chip", (.012, .012, .015), .42), mat("gold", (.80, .52, .16), .25, 1.), mat("solder", (.55, .55, .58), .3, 1.), mat("lime", (.45, 1., .05), .4, 0, 7.), mat("ceramic", (.40, .29, .19), .6)
B = {}
def box(m, x0, x1, y0, y1, z0, z1): v, f = B.setdefault(m.name, (m, [], []))[1:]; i = len(v); v.extend([(x, y, z) for z in (z0, z1) for x, y in ((x0, y0), (x1, y0), (x1, y1), (x0, y1))]); f.extend([(i, i + 3, i + 2, i + 1), (i + 4, i + 5, i + 6, i + 7)] + [(i + a, i + (a + 1) % 4, i + 4 + (a + 1) % 4, i + 4 + a) for a in range(4)])
T = .11; hh = {}
def height(x, y): return hh.setdefault((int(x) // 3, int(y) // 3), R.choice((1.25, 1.5, 1.5, 1.8, 2.3)))
def wall(x0, x1, y0, y1, z, rim=False):
    box(SI, x0, x1, y0, y1, 0, z); e = .05; box(CU if not rim else GOLD, x0 + e, x1 - e, y0 + e, y1 - e, z, z + .035)
    if not rim and R.random() < .10: xm, ym = (x0 + x1) / 2, (y0 + y1) / 2; lx, ly = (.20, .11) if x1 - x0 > y1 - y0 else (.11, .20); box(CER, xm - lx, xm + lx, ym - ly, ym + ly, z + .03, z + .22); box(SOL, xm - lx - .06, xm - lx + .03, ym - ly, ym + ly, z + .03, z + .23) if lx > ly else box(SOL, xm - lx, xm + lx, ym - ly - .06, ym - ly + .03, z + .03, z + .23)
for x in range(W):
    for y in range(H):
        for d in ((x + 1, y), (x, y + 1)):
            i1, i2 = inside((x, y)), inside(d)
            if d[0] < W and d[1] < H and (i1 or i2) and key((x, y), d) not in open_:
                rim = i1 != i2; z = 2.6 if rim else height(x, y)
                wall(x + 1 - T, x + 1 + T, y - T, y + 1 + T, z, rim) if d[0] > x else wall(x - T, x + 1 + T, y + 1 - T, y + 1 + T, z, rim)
box(FL, -14, W + 14, -14, H + 14, -.4, 0)
for ox, oy in org: [box(CU, ox + n / 2 + k * .8 - .05, ox + n / 2 + k * .8 + .05, -.0 if oy < H / 2 else oy + n, oy if oy < H / 2 else H, .0, .02) for k in range(-6, 7)]
for k in range(5): [box(CU, 0, W, y + .55 + .45 * k, y + .63 + .45 * k, .0, .025) for y in (n + GAP, )]; [box(CU, x + .55 + .45 * k, x + .63 + .45 * k, 0, H, .0, .025) for x in (n + GAP, 2 * (n + GAP))]
k = PATH[min(len(PATH) - 1, 5)]; long_ = max(((a, b) for a in range(len(PATH)) if inside(PATH[a]) for b in range(a + 3, min(len(PATH), a + 12)) if inside(PATH[b]) if len({p[0] for p in PATH[a:b + 1]}) == 1 or len({p[1] for p in PATH[a:b + 1]}) == 1), key=lambda t: t[1] - t[0]); P0, P1 = PATH[long_[0]], PATH[long_[1]]; d_ = Vector((P1[0] - P0[0], P1[1] - P0[1], 0)).normalized(); mid = Vector((P0[0] + .5, P0[1] + .5, 0)); print("longest straight", P0, P1)
for _ in range(120):  # wires that jump over the corridors
    x, y = R.randrange(GAP, W - GAP - 4), R.randrange(GAP, H - GAP - 4)
    if inside((x, y)) and (Vector((x + 1, y + 1, 0)) - mid).length > 5:
        L = R.choice((2, 3, 4)); a = R.random() < .5; z = 2.45; w_ = .10
        for o in (0, .28): box(CU, x, x + L, y + .5 + o - w_, y + .5 + o + w_, z, z + .07) if a else box(CU, x + .5 + o - w_, x + .5 + o + w_, y, y + L, z, z + .07)
        for t in (0, L): box(SOL, x + t - .16, x + t + .16, y + .3, y + 1., 0, z) if a else box(SOL, x + .3, x + 1., y + t - .16, y + t + .16, 0, z)
[box(CU, n + GAP + .15, n + 2 * GAP - .15, y - .12, y + .12, 3.0, 3.12) for y in range(-2, H, 6)]; [box(SI, x - .14, x + .14, y - .16, y + .16, 0, 3.0) for y in range(-2, H, 6) for x in (n + GAP + .15, n + 2 * GAP - .15)]
SX, SY = 300., 0.; box(FL, SX - 30, SX + 30, SY - 14, SY + 40, -.4, 0); [box(BLK, SX + a, SX + a + 6, SY + b, SY + b + 5, 0, R.uniform(2, 5)) for a in (-27, -19, -12, 7, 14, 21) for b in (-2, 6, 14, 22, 30)]
def lane(x, y0, y1, z=2.1): wall(x - .17, x + .17, SY + y0, SY + y1, z)
lane(SX - 3.2, -6, 26); lane(SX, -6, 26, 2.5); lane(SX + 3.2, -6, 26); wall(SX, SX + 3.2, SY + 7.2, SY + 7.5, 2.3)
for y in (3, 10.5, 15, 20): wall(SX + .9 if y != 15 else SX, SX + 3.2 if y != 15 else SX + 2.2, SY + y, SY + y + .3, 1.7) if y > 8 else None
[box(TR, SX - 1.62 + d, SX - 1.58 + d, SY - 6, SY + 21, 0, .02) for d in (-.5, 0, .5)]; [box(TR, SX + 1.58 + d, SX + 1.62 + d, SY - 6, SY + 7, 0, .02) for d in (-.5, 0, .5)]
box(GOLD, SX - 2.5, SX - .7, SY + 21.4, SY + 23.2, 0, .3); box(LIME, SX - 2.1, SX - 1.1, SY + 21.8, SY + 22.8, .3, 2.0)
gx, gy = GOAL; box(GOLD, gx - .5, gx + 1.5, gy - .5, gy + 1.5, 0, .22); box(LIME, gx + .1, gx + .9, gy + .1, gy + .9, .22, 1.9)
for _ in range(520):
    x, y = R.uniform(-12, W + 12), R.uniform(-12, H + 12)
    if not inside((x, y)) and not any(inside((x + a, y + b)) for a in (-1, 1) for b in (-1, 1)): a, b = R.choice(((.34, .18), (.18, .34), (.5, .26))); z = R.uniform(.15, .4); box(R.choice((CER, BLK, BLK)), x - a, x + a, y - b, y + b, 0, z); box(SOL, x - a - .1, x - a + .05, y - b, y + b, 0, z + .01); box(SOL, x + a - .05, x + a + .1, y - b, y + b, 0, z + .01)
for ox, oy in org:
    for _ in range(9): k = R.randrange(1, n - 1); (box(TR, ox, ox + n, oy + k + .48, oy + k + .52, 0, .02) if R.random() < .5 else box(TR, ox + k + .48, ox + k + .52, oy, oy + n, 0, .02))
def tower(x0, y0, x1, y1, z, rows): box(BLK, x0, x1, y0, y1, .25, z); box(SI, x0 + .3, x1 - .3, y0 + .3, y1 - .3, z, z + .06); [(box(SOL, x0 - .35, x0 + .1, y0 + .4 + j * .8, y0 + .75 + j * .8, 0, .6), box(SOL, x1 - .1, x1 + .35, y0 + .4 + j * .8, y0 + .75 + j * .8, 0, .6)) for j in range(int((y1 - y0 - .4) / .8))]
for k in range(4): x = 1 + k * 13; tower(x, H + 2.5, x + 9, H + 9, 4.4, 1); tower(x, -9, x + 9, -2.5, 4.4, 1)
for k in range(2): tower(-10, 4 + 17 * k, -2.5, 15 + 17 * k, 4.4, 1); tower(W + 2.5, 4 + 17 * k, W + 10, 15 + 17 * k, 4.4, 1)
for a, b in zip(PATH, PATH[1:]): (x0, y0), (x1, y1) = (a, b) if a < b else (b, a); box(WAY, x0 + .47, x1 + .53, y0 + .47, y1 + .53, 0, .03)  # the right way glows. nobody down there can see that
for m, v, f in B.values(): me = bpy.data.meshes.new(m.name); me.from_pydata(v, [], f); me.materials.append(m); o = bpy.data.objects.new(m.name, me); col.objects.link(o)
for k in range(9):  # capacitors, like water towers
    for y in (H + 1.2, -1.2): bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=.75, depth=2.6, location=(2.5 + 6 * k, y, 1.3)); o = bpy.context.object; o.data.materials.append(SOL); bpy.ops.mesh.primitive_cylinder_add(vertices=40, radius=.76, depth=.7, location=(2.5 + 6 * k, y, .4)); bpy.context.object.data.materials.append(BLK)
# far above: his fan, and the lamp of the room behind it
C0 = Vector((W / 2, H / 2, 0)); FZ = 46
HUB = bpy.data.objects.new('hub', None); col.objects.link(HUB); HUB.location = (C0.x, C0.y, 0)
def blade(k):
    N_, M_ = 14, 5; vs = []; a0 = 2 * math.pi * k / 9
    for i in range(N_):
        r = 7 + 27 * i / (N_ - 1); s = .95 * (i / (N_ - 1)) ** 1.1
        for j in range(M_): t = a0 + s + (.46 - .10 * i / N_) * (j / (M_ - 1)); vs.append((C0.x + r * math.cos(t), C0.y + r * math.sin(t), FZ + 3.2 * (j / (M_ - 1) - .5)))
    me = bpy.data.meshes.new("b"); me.from_pydata(vs, [], [(i * M_ + j, i * M_ + j + 1, (i + 1) * M_ + j + 1, (i + 1) * M_ + j) for i in range(N_ - 1) for j in range(M_ - 1)]); me.materials.append(BLADE); [setattr(q, 'use_smooth', True) for q in me.polygons]; o = bpy.data.objects.new("b", me); col.objects.link(o); o.parent = HUB; o.location = (-C0.x, -C0.y, 0)
BLADE = mat("blade", (.030, .017, .011), .6, .1); [blade(k) for k in range(9)]; bpy.ops.mesh.primitive_cylinder_add(vertices=64, radius=7.6, depth=5, location=(C0.x, C0.y, FZ)); bpy.context.object.data.materials.append(BLK)
bpy.ops.mesh.primitive_torus_add(major_radius=36, minor_radius=1.7, major_segments=96, location=(C0.x, C0.y, FZ)); bpy.context.object.data.materials.append(BLK)
def lamp(kind, loc, at, e, c, size=1.): l = bpy.data.lights.new("l", kind); l.energy, l.color = e, c; o = bpy.data.objects.new("l", l); col.objects.link(o); o.location = loc; o.rotation_euler = (Vector(at) - Vector(loc)).to_track_quat("-Z", "Y").to_euler(); (setattr(l, "shadow_soft_size", size) if kind != "AREA" else setattr(l, "size", size)); return l
s_ = lamp("SPOT", (C0.x - 34, C0.y + 40, 120), C0, 7.0e6, (1, .70, .40), .8); s_.spot_size = math.radians(46); lamp("AREA", (W + 30, -30, 34), C0, 30000, (.34, .46, 1.), 16); lamp("POINT", (gx + .5, gy + .5, 3.2), C0, 420, (.55, 1., .12), .4)
lamp('POINT', mid + d_ * 1.9 + Vector((0, 0, .5)), mid, 4, (.70, 1., .22), .5); lamp('POINT', mid + d_ * 2.2 + Vector((0, 0, 3.4)), mid + d_ * 3, 60, (1, .66, .34), .6)
CU.node_tree.nodes["Principled BSDF"].inputs["Emission Color"].default_value = (1., .42, .13, 1); CU.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .22  # current in every wall
lamp('POINT', (SX - 1.6, SY + 20.4, 2.4), C0, 700, (.55, 1., .12), .4); lamp('SPOT', (SX - 16, SY + 34, 30), (SX, SY + 8, 0), 90000, (1, .72, .42), .4).spot_size = 1.1; lamp('AREA', (SX + 14, SY - 14, 14), (SX, SY + 5, 0), 1500, (.36, .48, 1.), 8)
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.006, .006, .011, 1)
bpy.ops.mesh.primitive_cube_add(size=1, location=(C0.x, C0.y, 24)); fog = bpy.context.object; fog.scale = (170, 170, 47.9); m = bpy.data.materials.new("fog"); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear(); v = nt.nodes.new("ShaderNodeVolumeScatter"); v.inputs["Density"].default_value = .00055; v.inputs["Anisotropy"].default_value = .45; nt.links.new(v.outputs[0], nt.nodes.new("ShaderNodeOutputMaterial").inputs["Volume"]); fog.data.materials.append(m)
c = bpy.data.cameras.new("c"); cam = bpy.data.objects.new("c", c); col.objects.link(cam); sc.camera = cam; c.clip_end = 600
CAM = dict(over=((C0.x - 31, -15, 17), (C0.x - 1, C0.y - 2, 0), 27), top=((C0.x + 9, C0.y - 6, 84), C0 + Vector((5, -3, 0)), 30), plan=((C0.x, C0.y - .01, 42), C0, 17.5), low=(mid - d_ * .36 + Vector((0, 0, .50)), mid + d_ * 4 + Vector((0, 0, 1.30)), 14), core=((gx - 6.4, gy - 8.2, 5.4), (gx + .5, gy + .5, .8), 26), fan=((C0.x + 13, 6, 3.0), (C0.x - 2, C0.y + 6, 22), 15))
sc.render.engine = "CYCLES"; pr = bpy.context.preferences.addons["cycles"].preferences; pr.compute_device_type = "OPTIX"; pr.get_devices(); [setattr(d, "use", d.type != "CPU") for d in pr.devices]; sc.cycles.device = "GPU"; sc.cycles.use_denoising = True; sc.cycles.denoiser = "OPTIX"; sc.render.resolution_x, sc.render.resolution_y = 1920, 1080; sc.view_settings.view_transform = "Standard"; sc.cycles.volume_bounces = 0; sc.cycles.max_bounces = 5; sc.cycles.volume_step_rate = 4
NM = bpy.data.materials.new("nm"); NM.use_nodes = True; nt = NM.node_tree; nt.nodes.clear(); ge, em, ou, vm = nt.nodes.new("ShaderNodeNewGeometry"), nt.nodes.new("ShaderNodeEmission"), nt.nodes.new("ShaderNodeOutputMaterial"), nt.nodes.new("ShaderNodeVectorMath"); vm.operation = "MULTIPLY_ADD"; vm.inputs[1].default_value = (.5, .5, .5); vm.inputs[2].default_value = (.5, .5, .5); nt.links.new(ge.outputs["Normal"], vm.inputs[0]); nt.links.new(vm.outputs[0], em.inputs[0]); nt.links.new(em.outputs[0], ou.inputs[0])
from bpy_extras.object_utils import world_to_camera_view as wcv

ez = lambda t: (lambda t: t * t * (3 - 2 * t))(min(1., max(0., t))); mx = lambda a, b, t: Vector(a) * (1 - t) + Vector(b) * t
def path(K, t):  # smooth way through (time, place, looks at, lens)
    j = max(k for k in range(len(K) - 1) if K[k][0] <= t or k == 0); a, b = K[j], K[j + 1]; p0, p3 = K[max(0, j - 1)], K[min(len(K) - 1, j + 2)]; u = min(1, max(0, (t - a[0]) / (b[0] - a[0])))
    cr = lambda q: (lambda A_, B_, C_, D_: .5 * ((2 * B_) + (C_ - A_) * u + (2 * A_ - 5 * B_ + 4 * C_ - D_) * u * u + (3 * B_ - A_ - 3 * C_ + D_) * u ** 3))(Vector(p0[q]), Vector(a[q]), Vector(b[q]), Vector(p3[q])); return cr(1), cr(2), a[3] + (b[3] - a[3]) * u
BX_ = n + 1.5 * GAP
def view(k, f):  # -> camera place, looks at, lens, fan angle, things to track {name: (point, height)}
    if k == "b":  # down through the fan and over the roofs
        K = [(0, (C0.x + 13, C0.y - 9, 104), (C0.x + 8, C0.y - 5, 0), 30), (20, (C0.x + 14, C0.y - 10, 52), (C0.x + 9, C0.y - 4, 0), 24), (34, (C0.x + 8, C0.y - 19, 21), (C0.x - 2, C0.y + 4, 0), 21), (50, (BX_ + 2.5, -13, 10.5), (BX_, 12, .5), 19), (64, (BX_, -1.0, 2.1), (BX_, 9, 1.0), 16)]; p, a, l = path(K, f); return p, a, l, .035 * f, {}
    if k == "c": y = -1.0 + 32 * (f / 48.); return Vector((BX_ + .35 * math.sin(f * .16), y, .72 + .12 * math.sin(f * .3))), Vector((BX_, y + 9, 1.15 + .3 * ez(f / 48.))), 15, .035 * (64 + f), dict(r=(Vector((BX_ + .12 * math.sin(f * .2), y + 1.95 + .55 * ez(f / 40.), 0)), .95))
    if k == "d":
        q = ez(f / 56.); L = min(20.4, -1.5 + .52 * f); r = min(6.75, -1.5 + .40 * f); return Vector((SX + .15, SY - 7.2 + 5.6 * q, 3.7 + .5 * q)), Vector((SX, SY + 7.0 + 3 * q, .2)), 22, 0, dict(l=(Vector((SX - 1.6, SY + L, 0)), .95), r=(Vector((SX + 1.6, SY + r, 0)), .95))
    if k == "e": a = -1.0 + 2.1 * (f / 40.); c_ = Vector((gx + .5, gy + .5, 6.2)); return c_ + Vector((4.4 * math.sin(a), -4.4 * math.cos(a), 1.5 - .5 * f / 40.)), c_ + Vector((0, 0, -.35)), 21, 0, dict(o=(c_ - Vector((0, 0, .75)), 1.5))
    if k == "f": return Vector((C0.x, C0.y - .01, 42)), C0, 17.5, math.radians(40) * f / 20., {}
    if k == "g": u = f / 24.; return mx((gx - 5.4, gy - 6.9, 5.0), (gx + .1, gy - .9, 1.35), ez(u) ** 1.5), Vector((gx + .5, gy + .5, 1.05)), 26 + 8 * u, 0, {}
LEN = dict(b=64, c=48, d=56, e=40, f=20, g=24)
sc.render.use_persistent_data = True; BEAUTY = 2 / 3.; js = {}
for q in SHOTS:
    k, _, rg = q.partition(":"); a0, a1 = map(int, rg.split("-")) if rg else (0, LEN[k])
    for f in range(a0, a1):
        p, a, l, fa, tr = view(k, f); cam.location = p; cam.rotation_euler = (Vector(a) - Vector(p)).to_track_quat("-Z", "Y").to_euler(); c.lens = l; HUB.rotation_euler = (0, 0, fa); bpy.context.view_layer.update(); js[f"{k}{f}"] = {m: [*wcv(sc, cam, v)[:], *wcv(sc, cam, v + Vector((0, 0, h)))[:2]] for m, (v, h) in tr.items()}
        fog.hide_render = k in "def"; sc.view_layers[0].material_override = None; sc.cycles.samples = 40; sc.render.resolution_percentage = 67; sc.render.filepath = f"{OUT}/{k}_{f:03d}.jpg"; sc.render.image_settings.file_format = "JPEG"; sc.render.image_settings.quality = 97; bpy.ops.render.render(write_still=True)
        fog.hide_render = True; sc.view_layers[0].material_override = NM; sc.cycles.samples = 3; sc.cycles.use_denoising = False; sc.render.resolution_percentage = 100; sc.render.filepath = f"{OUT}/{k}_{f:03d}_n.jpg"; bpy.ops.render.render(write_still=True); sc.cycles.use_denoising = True
    json.dump(js, open(f"{OUT}/track_{k}{a0}.json", "w")); js = {}
json.dump(dict(open=[[list(u), list(v)] for u, v in open_], path=PATH, start=START, goal=GOAL, W=W, H=H, org=org, n=n), open(f"{OUT}/maze.json", "w"))
