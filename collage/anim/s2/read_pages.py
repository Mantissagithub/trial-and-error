"""the pages that fly from his thumb.  blender -b -t 4 --python-exit-code 1 -P s2/read_pages.py -- <shot> <air|low|pile> first last  -> s2/read/<shot>_<pass>_####.png
the desk is x to the right, y up the page, z towards us. a page is 1 wide. its left edge stays where it is, his left hand lies on it"""
import bpy, math, os, random, sys
import numpy as np
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [A + "/title", A + "/s2"]; import paper, read_plan as RP
from mathutils import Matrix
k, ps, a, b = sys.argv[sys.argv.index("--") + 1:]; a, b = int(a), int(b); n, N, LEN = RP.SHOT[k][:3]; g = random.Random(len(k) * 7 + N); ASP = 1.414
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; r = sc.render; r.engine = "BLENDER_EEVEE"; r.resolution_x, r.resolution_y = 2048, 1152; r.fps = 24; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"; r.image_settings.compression = 20; r.film_transparent = True; sc.view_settings.view_transform = "Standard"; r.dither_intensity = 0; sc.eevee.taa_render_samples = 24; r.use_motion_blur = ps != "pile"; r.motion_blur_shutter = .20; sc.eevee.motion_blur_steps = 4
rv, tv, f_ = np.array([2.331971, .021919, -.069809]), np.array([-.424097, .594942, 3.975716]), 3000.
th = np.linalg.norm(rv); u = rv / th; Kx = np.array([[0, -u[2], u[1]], [u[2], 0, -u[0]], [-u[1], u[0], 0]]); R = np.eye(3) + math.sin(th) * Kx + (1 - math.cos(th)) * Kx @ Kx; C = -R.T @ tv; Q = R.T @ np.diag([1, -1, -1])
c = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(c); sc.camera = c; c.matrix_world = Matrix([[*Q[i], C[i]] for i in range(3)] + [[0, 0, 0, 1]]); c.data.sensor_width = 36; c.data.lens = 36 * f_ / 2048; c.data.clip_end = 100
lin = lambda c: tuple((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in c); MT = {}
def mat(f): return MT.setdefault(f, None) or MT.__setitem__(f, paper.mat(f, lin, (.44, .40, .80), .0045, random.Random(f).uniform(.86, 1.))) or MT[f]
NU, NV = 44, 14; TH = .00075
def ss(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def shape(t, z0, z1, q):  # t 0 flat on the right, 1 flat on the left. the thumb side goes first, the rest of the page follows it
    s = np.linspace(0, 1, NU); v = np.linspace(0, 1, NV); P = np.zeros((NV, NU, 3)); lag, tilt = q["lag"], q["tilt"]
    for j, w in enumerate(v):
        p = t * (1 + lag + tilt) - lag * (1 - s) - tilt * w; ang = math.pi * ss(p) + q["rip"] * math.sin(math.pi * min(1, max(0, t))) * np.sin(6.0 * s - 9 * t + q["ph"] + 1.2 * w); am = .5 * (ang[1:] + ang[:-1]); d = 1 / (NU - 1); x = np.concatenate([[0], np.cumsum(np.cos(am)) * d]); z = np.concatenate([[0], np.cumsum(np.sin(am)) * d]); z = np.maximum(z, 0)
        e = ss(t); P[j, :, 0] = x + q["dx"] * e; P[j, :, 1] = w * ASP + q["dy"] * e + q["rot"] * e * -x; P[j, :, 2] = z + z0 * (1 - e) + z1 * e + .002
    return P.reshape(-1, 3)
F = [(j * NU + i, j * NU + i + 1, (j + 1) * NU + i + 1, (j + 1) * NU + i) for j in range(NV - 1) for i in range(NU - 1)]; UV = np.float32([(i / (NU - 1), j / (NV - 1)) for j in range(NV) for i in range(NU)])
def mesh(m, P):
    me = bpy.data.meshes.new("p"); me.from_pydata([tuple(q) for q in P], [], F); uv = me.uv_layers.new(); uv.data.foreach_set("uv", np.float32([UV[q.vertex_index] for q in me.loops]).ravel()); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.materials.append(m); o = bpy.data.objects.new("p", me); sc.collection.objects.link(o); return o
def show(o, on, off):
    for f, h in ((-20, on > -20), (on, False), (off, True)):
        if f < 9000: o.hide_render = h; o.keyframe_insert("hide_render", frame=f)
def step(o):
    for idb in (o, o.data.shape_keys):
        if not idb or not idb.animation_data: continue
        for lay in idb.animation_data.action.layers:
            for st in lay.strips:
                for bag in st.channelbags:
                    for fc in bag.fcurves: [setattr(kf, "interpolation", "CONSTANT" if fc.data_path == "hide_render" else "LINEAR") for kf in fc.keyframe_points]
if ps == "pile":  # what he has finished, on his right. every earlier paper with its own thickness, first page up
    z = 0.; pg = random.Random(5)
    for e in RP.ORDER[:RP.ORDER.index(k)]:
        m, M = RP.SHOT[e][:2]; ox, oy, ro = 1.42 + pg.uniform(-.04, .06), -.60 + pg.uniform(-.05, .05), pg.uniform(-.10, .07); S = max(3, M // 4)
        for i in range(S):
            top = i == S - 1; x, y = [q.ravel() for q in np.meshgrid(np.linspace(0, 1, NU), np.linspace(0, ASP, NV))]; w = ro + pg.uniform(-.012, .012); jx, jy = pg.uniform(-.008, .008), pg.uniform(-.008, .008); mesh(mat(RP.tex(m, 1 if top else 2 + i)), np.stack([ox + jx + x * math.cos(w) - y * math.sin(w), oy + jy + x * math.sin(w) + y * math.cos(w), np.full(len(x), z + .001)], -1)); z += TH * 1.6 * M / S
else:
    T, D = RP.turns(k)
    for i, t0 in enumerate(T):
        if t0 > b + 2 or t0 > LEN + 1: continue
        gap = min(1.4, T[min(i + 1, len(T) - 1)] - t0 if i + 1 < len(T) else 1.4); d = D * g.uniform(.92, 1.1) * (.72 + .28 * max(0, min(1, (gap - .5) / .9))); q = dict(lag=g.uniform(1.05, 1.5), tilt=g.uniform(.08, .34), rip=g.uniform(.03, .13), ph=g.uniform(0, 6), dx=g.uniform(-.012, .006), dy=g.uniform(-.012, .012), rot=g.uniform(-.012, .012)); z0, z1 = 0., TH * (i + 1) * 1.6; split = t0 + d * .80
        lead = 0 if i else 5; K = np.unique(np.concatenate([[t0 - lead - 1], np.arange(math.floor(t0 - lead), math.ceil(t0 + d) + 1.1, .5)]))  # the very first page is lifted a little before it goes
        def tt(f): x = (f - t0) / d; base = .10 * ss(np.float64((f - t0 + lead) / lead)) if lead else 0.; y = min(1, max(0, x)); y = y ** 1.25 * (1 - .25 * y) + .25 * y ** 2; return float(max(base, y) if lead and y < .10 else y)
        o = mesh(mat(RP.tex(n, i + 1)), shape(0, z0, z1, q))
        for f in K: kb = o.shape_key_add(name=str(f), from_mix=False); kb.interpolation = "KEY_LINEAR"; kb.data.foreach_set("co", np.float32(shape(tt(f), z0, z1, q)).ravel())
        sk = o.data.shape_keys; sk.use_relative = False
        for f, kb in zip(K, list(sk.key_blocks)): sk.eval_time = kb.frame; sk.keyframe_insert("eval_time", frame=float(f))
        on = math.floor(t0 - lead) if lead else math.ceil(t0); sp = math.ceil(split); ln = T[i + 6] + d if i + 6 < len(T) and i % 5 else 9999
        show(o, on, sp) if ps == "air" else show(o, sp, math.ceil(ln)); step(o)
sc.frame_start, sc.frame_end = a, b; r.filepath = f"{A}/s2/read/{k}_{ps}_"; bpy.ops.render.render(animation=True)
