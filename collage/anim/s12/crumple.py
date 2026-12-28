"""what a no turns into: a real sheet, folded at random planes until it fits into a fist. every fold keeps the paper as long as it was.  blender -b -P s12/crumple.py -- 0 1 2 ..  -> s12/crumple/<n>.png"""
import bpy, math, os, sys, numpy as np
S = os.path.dirname(os.path.abspath(__file__)); NS = [int(a) for a in sys.argv[sys.argv.index("--") + 1:]]; SIZE = 340
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; r = sc.render; r.engine = "CYCLES"; sc.cycles.device = "CPU"; sc.cycles.samples = 40; sc.cycles.use_denoising = False; r.resolution_x = r.resolution_y = SIZE; r.film_transparent = True; r.image_settings.file_format, r.image_settings.color_mode = "PNG", "RGBA"; sc.view_settings.view_transform = "Standard"; r.threads_mode, r.threads = "FIXED", 4
w = bpy.data.worlds.new("w"); sc.world = w; w.use_nodes = True; w.node_tree.nodes["Background"].inputs[0].default_value = (.30, .27, .33, 1)
c = bpy.data.cameras.new("c"); c.type = "ORTHO"; c.ortho_scale = 1.25; co = bpy.data.objects.new("c", c); sc.collection.objects.link(co); co.location = (0, -6, 1.6); co.rotation_euler = (math.radians(90 - 14.9), 0, 0); sc.camera = co
l = bpy.data.lights.new("l", "SUN"); l.energy, l.angle = 3.4, .12; lo = bpy.data.objects.new("l", l); sc.collection.objects.link(lo); lo.rotation_euler = (math.radians(38), math.radians(-52), 0)  # the candle is on the left
def sheet(n):
    g = np.random.default_rng(100 + n); a, b = 420, 270; u, v = np.meshgrid(np.linspace(0, 1, a), np.linspace(0, 1, b)); p = np.stack([(u - .5) * 2.5, 0 * u, (v - .5) * 1.6], -1).reshape(-1, 3); m = 60
    for k in range(7):  # creased all over before it is squeezed
        t = g.uniform(0, math.pi); f = g.uniform(1.5, 3.6); p[:, 1] += g.uniform(.10, .19) * (1 if k % 2 else -1) * np.abs(((p[:, 0] * math.cos(t) + p[:, 2] * math.sin(t)) * f + g.uniform()) % 2 - 1)
    for k in range(m):
        d = g.normal(size=3); d /= np.linalg.norm(d); h = 1.0 * (1 - k / m) ** 1.3 + .40 * g.uniform(.80, 1.10); q = p @ d; o = q > h; p[o] -= 2 * (q[o] - h)[:, None] * d * g.uniform(.93, 1.)
        if k % 6 == 5: p -= p.mean(0)
    for k in range(14):  # small dents
        d = g.normal(size=3); d /= np.linalg.norm(d); e = g.normal(size=3); e /= np.linalg.norm(e); f = g.uniform(1.6, 3.4); p += .030 * d * np.abs(((p @ e) * f + g.uniform()) % 2 - 1)[:, None]
    p -= (p.max(0) + p.min(0)) / 2; p /= max(np.abs(p).max(0)[[0, 2]]) * 1.72; i = np.arange(a * b).reshape(b, a); F = np.stack([i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]], -1).reshape(-1, 4); me = bpy.data.meshes.new("s"); me.from_pydata(p.tolist(), [], F.tolist()); L = me.uv_layers.new(); uv = np.stack([u, v], -1).reshape(-1, 2)[F.reshape(-1)]; L.data.foreach_set("uv", uv.reshape(-1).astype(np.float32)); ob = bpy.data.objects.new("s", me); sc.collection.objects.link(ob); return ob
def mat(n):
    m = bpy.data.materials.new("m"); m.use_nodes = True; q = m.node_tree; b = q.nodes["Principled BSDF"]; b.inputs["Roughness"].default_value = 1; t = q.nodes.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(f"{S}/crumple/page{n % 3}.png", check_existing=True); q.links.new(t.outputs[0], b.inputs["Base Color"]); return m
for n in NS:
    o = sheet(n); o.data.materials.append(mat(n)); r.filepath = f"{S}/crumple/{n}.png"; bpy.ops.render.render(write_still=True); bpy.data.objects.remove(o, do_unlink=True)
