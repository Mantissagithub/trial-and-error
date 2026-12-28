"""a sheet of real paper: it only bends like a rolled page, it never stretches. used by title/title.py and s2/papers.py"""
import bpy, math
import numpy as np
from mathutils import Euler
NU, NV = 28, 36
def mat(tex, lin, light=(-.42, .62, .66), edge=0., tint=1.):  # printed on one side, the print shines through a little on the back. the light comes from the upper left
    m = bpy.data.materials.new(tex); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); N = lambda t, **k: (lambda q: [setattr(q, a, b) for a, b in k.items()] and q or q)(n.new("ShaderNode" + t))
    t = N("TexImage"); t.image = bpy.data.images.load(tex); g = N("NewGeometry"); d = N("VectorMath", operation="DOT_PRODUCT"); 
    l.new(g.outputs["Normal"], d.inputs[0])
    s = math.sqrt(sum(v * v for v in light)); d.inputs[1].default_value = [v / s for v in light]
    k = N("MapRange", interpolation_type="SMOOTHSTEP"); [setattr(k.inputs[i], "default_value", v) for i, v in ((1, -.35), (2, .85), (3, .30), (4, 1.))]; ab = N("Math", operation="ABSOLUTE"); l.new(d.outputs["Value"], ab.inputs[0]); l.new((ab if edge else d).outputs[0 if edge else "Value"], k.inputs[0])
    if edge: [setattr(k.inputs[q], "default_value", v) for q, v in ((1, 0.), (2, .86), (3, .34 * tint), (4, tint))]  # both sides get the same light
    b = N("Mix", data_type="RGBA"); b.inputs[7].default_value = (*lin((.90, .885, .86)), 1); b.inputs[0].default_value = 0; w = N("Math", operation="MULTIPLY"); w.inputs[1].default_value = .86; l.new(g.outputs["Backfacing"], w.inputs[0]); l.new(w.outputs[0], b.inputs[0]); l.new(t.outputs[0], b.inputs[6])
    top = b.outputs[2]
    if edge:  # an ink line round the sheet, on both sides
        uv = N("SeparateXYZ"); l.new(N("TexCoord").outputs["UV"], uv.inputs[0]); M = lambda op, p, q: (lambda n_: ([l.new(v, n_.inputs[i]) if hasattr(v, "links") else setattr(n_.inputs[i], "default_value", v) for i, v in enumerate((p, q))], n_.outputs[0])[1])(N("Math", operation=op)); near = lambda c, k: M("LESS_THAN", M("SUBTRACT", .5, M("ABSOLUTE", M("SUBTRACT", c, .5), 0.)), k); e_ = M("MAXIMUM", near(uv.outputs[0], edge), near(uv.outputs[1], edge * .72)); c = N("Mix", data_type="RGBA"); l.new(e_, c.inputs[0]); l.new(top, c.inputs[6]); c.inputs[7].default_value = (*lin((.13, .11, .13)), 1); top = c.outputs[2]
    x = N("VectorMath", operation="SCALE"); l.new(top, x.inputs[0]); l.new(k.outputs[0], x.inputs["Scale"]); e = N("Emission"); l.new(x.outputs[0], e.inputs[0]); o = N("OutputMaterial"); l.new(e.outputs[0], o.inputs[0]); return m
class Curl:
    def __init__(s, r, amount=1.):
        s.phi = r.choice((r.uniform(-.5, .5), r.uniform(.5, 1.1), r.uniform(-1.1, -.5), math.pi / 2 + r.uniform(-.35, .35))); s.k0 = r.choice((-1, 1)) * r.uniform(.45, 1.15) * amount; s.k1 = r.uniform(.7, 1.5) * amount; s.w = r.uniform(.26, .42); s.p = r.uniform(0, 6.28); s.turn = r.uniform(-.018, .018)
        s.c = [(r.choice((-1, 1)), r.choice((-1, 1)), r.uniform(.10, .30) * amount, r.uniform(.3, .5), r.uniform(0, 6.28)) for _ in range(2)]
    def points(s, w, h, t):  # the angle of the page is summed up along the roll, so every length stays what it is
        u, v = np.meshgrid(np.linspace(-.5, .5, NU) * w, np.linspace(-.5, .5, NV) * h); a = s.phi + s.turn * t; ca, sa = math.cos(a), math.sin(a); q = u * ca + v * sa; p = -u * sa + v * ca; L = math.hypot(w, h) / 2; g = np.linspace(-L, L, 201); d = g[1] - g[0]
        kap = (s.k0 * (1 + .35 * math.sin(s.w * .6 * t + s.p)) + s.k1 * np.sin(s.w * t + s.p - 2.6 * g / L)) / L; th = np.cumsum(kap) * d; th -= np.interp(0, g, th); X, Z = np.cumsum(np.cos(th)) * d, np.cumsum(np.sin(th)) * d; X -= np.interp(0, g, X); Z -= np.interp(0, g, Z); x, z = np.interp(q, g, X), np.interp(q, g, Z)
        for cx, cy, k, f, o in s.c: e = np.clip(cx * u / w + cy * v / h - .42, 0, None); z = z + k * (1 + .6 * math.sin(f * t + o)) * w * 6 * e ** 2  # a loose corner
        o = np.stack([x * ca - p * sa, x * sa + p * ca, z], -1).reshape(-1, 3); return o - o.mean(0)
def sheet(sc, m, w, h, curl, at, f0, f1, step=1.):  # at(frame) -> place, turn, size. every frame is one shape, blender goes from one to the next
    F = np.arange(f0, f1 + step / 2, step); v0 = [(i % NU, i // NU, 0) for i in range(NU * NV)]; me = bpy.data.meshes.new("p"); me.from_pydata(v0, [], [(j * NU + i, j * NU + i + 1, (j + 1) * NU + i + 1, (j + 1) * NU + i) for j in range(NV - 1) for i in range(NU - 1)]); uv = me.uv_layers.new(); uv.data.foreach_set("uv", np.float32([(v0[q.vertex_index][0] / (NU - 1), v0[q.vertex_index][1] / (NV - 1)) for q in me.loops]).ravel()); me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.materials.append(m); o = bpy.data.objects.new("p", me); sc.collection.objects.link(o)
    for f in F: c, r, k = at(f); P = curl.points(w * k, h * k, f) @ np.array(Euler(r).to_matrix()).T + np.array(c); b = o.shape_key_add(name=str(f), from_mix=False); b.interpolation = "KEY_LINEAR"; b.data.foreach_set("co", np.float32(P).ravel())
    s = me.shape_keys; s.use_relative = False; T = [b.frame for b in s.key_blocks]
    for f, t in zip(F, T): s.eval_time = t; s.keyframe_insert("eval_time", frame=float(f))
    for lay in s.animation_data.action.layers:
        for st in lay.strips:
            for bag in st.channelbags:
                for fc in bag.fcurves: [setattr(k, "interpolation", "LINEAR") for k in fc.keyframe_points]
    return o
