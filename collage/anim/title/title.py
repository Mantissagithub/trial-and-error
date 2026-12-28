"""the title in blender: the traced letters as real blocks. blender -b -t 4 --python-exit-code 1 -P title/title.py -- first last      frame 0 = film frame 114
0-4 error lands letter by letter (hit on 4), 4-9 trial and, 13 the slash, 17 roku opens his eyes in the o, 28 it breaks and the papers come through"""
import bpy, json, math, os, random, sys
from mathutils import Vector
D = os.path.dirname(os.path.abspath(__file__)); a, b = map(int, sys.argv[sys.argv.index("--") + 1:]); J = json.load(open(D + "/letters.json")); S = .01; Z = 26.; rnd = random.Random(5)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; r = sc.render; r.engine = "BLENDER_EEVEE"; r.resolution_x, r.resolution_y = 1920, 1080; r.fps = 24; r.image_settings.file_format = "PNG"; sc.view_settings.view_transform = "Standard"; r.dither_intensity = 0; sc.eevee.taa_render_samples = 32; r.use_motion_blur = True; r.motion_blur_shutter = .32; sc.eevee.motion_blur_steps = 4
sc.world = bpy.data.worlds.new("w"); sc.world.use_nodes = True; lin = lambda c: tuple((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in c); sc.world.node_tree.nodes["Background"].inputs[0].default_value = (*lin((.022, .018, .042)), 1)
P = lambda x, y, z=0.: Vector(((x - 1024) * S, (576 - y) * S, z))
def flat(name, col, tex=None):  # no lights: a face is its own colour, darker as it turns away, like cel paint
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear(); e = n.new("ShaderNodeEmission"); o = n.new("ShaderNodeOutputMaterial"); l.new(e.outputs[0], o.inputs[0]); g = n.new("ShaderNodeNewGeometry"); d = n.new("ShaderNodeVectorMath"); d.operation = "DOT_PRODUCT"; l.new(g.outputs["Normal"], d.inputs[0]); l.new(g.outputs["Incoming"], d.inputs[1]); ab = n.new("ShaderNodeMath"); ab.operation = "ABSOLUTE"; l.new(d.outputs["Value"], ab.inputs[0]); k = n.new("ShaderNodeMapRange"); k.inputs[1].default_value, k.inputs[2].default_value, k.inputs[3].default_value, k.inputs[4].default_value = .15, .75, .42, 1.; l.new(ab.outputs[0], k.inputs[0])
    mx = n.new("ShaderNodeVectorMath"); mx.operation = "SCALE"; l.new(k.outputs[0], mx.inputs["Scale"]); l.new(mx.outputs[0], e.inputs[0])
    if tex: t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(tex); l.new(t.outputs[0], mx.inputs[0])
    else: mx.inputs[0].default_value = lin(col)
    return m
WHITE, SIDE, LIME = flat("white", (.945, .922, .886)), flat("side", (.20, .21, .29)), flat("lime", (.725, .976, .10))
def block(shapes, name, depth=.34):  # outline with holes -> solid letter, its origin in its own middle, front face on z = 0
    xs = [p[0] for s in shapes for p in s[0]]; ys = [p[1] for s in shapes for p in s[0]]; c = P((min(xs) + max(xs)) / 2, (min(ys) + max(ys)) / 2); cu = bpy.data.curves.new(name, "CURVE"); cu.dimensions = "2D"; cu.fill_mode = "BOTH"; cu.extrude = depth / 2
    for s in shapes:
        for ring in s: sp = cu.splines.new("POLY"); sp.points.add(len(ring) - 1); sp.use_cyclic_u = True; [setattr(q, "co", (*(P(*p) - c)[:2], 0, 1)) for q, p in zip(sp.points, ring)]
    o = bpy.data.objects.new(name, cu); sc.collection.objects.link(o); dg = bpy.context.evaluated_depsgraph_get(); me = bpy.data.meshes.new_from_object(o.evaluated_get(dg)); bpy.data.objects.remove(o); me.materials.clear(); me.materials.append(WHITE); me.materials.append(SIDE)
    for f in me.polygons: f.material_index = 0 if abs(f.normal.z) > .7 else 1; f.use_smooth = False
    o = bpy.data.objects.new(name, me); sc.collection.objects.link(o); o.delta_location = (0, 0, -depth / 2); return o, c
def key(o, f, loc=None, rot=None, sca=None):
    for n, v in (("location", loc), ("rotation_euler", rot), ("scale", sca)):
        if v is not None: setattr(o, n, v); o.keyframe_insert(n, frame=f)
def show(o, f0, f1=None):  # nothing hangs around before its first frame
    o.hide_render = True; o.keyframe_insert("hide_render", frame=-10); o.hide_render = False; o.keyframe_insert("hide_render", frame=f0)
    if f1 is not None: o.hide_render = True; o.keyframe_insert("hide_render", frame=f1)
cut = Vector((1, -J["cut"][0], 0)).normalized(); nor = Vector((-cut.y, cut.x, 0)); HIT, SLASH, EYES, BREAK = 4, 13, 17, 28
def tumble(o, base, f0, v, spin, n=14):  # thrown: straight speed, gravity, its own spin
    for i in range(n + 1): t = float(i); key(o, f0 + i, base + v * t * (1.0 if i else 0) + Vector((0, -.012 * t * t, 0)), tuple(s * t for s in spin))
# error: every letter comes from behind the camera and lands flat. both halves ride together until the slash
for i in range(5):
    land = HIT - 2 + i * .5; side = (-1, 1, -1, 1, 1)[i]; off = Vector((side * 1.4, (1.2, -1.4, 1.6, -1.2, 1.4)[i], 15.)); tilt = (.5 * (-1) ** i, .7 * side, .5 * side); whole = None
    for part in ("up", "low"):
        o, c = block(J[part][i], f"{part}{i}"); whole = whole or c.copy(); o.rotation_mode = "XYZ"; arm = c - whole; show(o, max(0, int(land - 3)))
        for q in range(9):  # rigid: the lower half turns round the middle of the upper one
            u = q / 8; e = (1 - u) ** 1.6; from mathutils import Euler; R = Euler([v * e for v in tilt]).to_matrix(); key(o, land - 3 + 3 * u, whole + off * e + R @ arm, [v * e for v in tilt])
        for f, z in ((land + 1, -.42), (land + 2, .10), (land + 3, 0)): key(o, f, c + Vector((0, 0, z)), (0, 0, 0))
        s = 1 if part == "up" else -1; go = cut * .085 * s + nor * .062 * s; key(o, SLASH, c, (0, 0, 0)); key(o, SLASH + 1, c + go * 1.35, (0, 0, 0)); key(o, SLASH + 3, c + go, (0, 0, 0)); key(o, BREAK, c + go * 1.15, (0, 0, 0))
        v = Vector(((i - 2) * .16 + rnd.uniform(-.05, .05), s * rnd.uniform(.24, .36), rnd.uniform(.35, .85))); tumble(o, c + go * 1.15, BREAK, v, (rnd.uniform(.08, .2) * s, rnd.uniform(-.16, .16), rnd.uniform(-.09, .09)))
        if part == "low" and i == 3: O_, Oc = o, c
for i, sh in enumerate(J["top"]):  # trial and: dealt from above, one after the other
    o, c = block(sh, f"top{i}"); land = 4.5 + i * .5 + (.5 if i > 4 else 0); show(o, max(0, int(land - 2))); key(o, land - 3, c + Vector((.5, 4.2, 5.)), (-1.2, .2, .35)); key(o, land, c, (0, 0, 0)); key(o, land + 1, c + Vector((0, -.05, -.16)), (.05, 0, 0)); key(o, land + 2.2, c, (0, 0, 0)); key(o, BREAK, c, (0, 0, 0)); tumble(o, c, BREAK, Vector(((i - 3.5) * .11, rnd.uniform(.22, .38), rnd.uniform(.3, .9))), (rnd.uniform(-.22, .22), rnd.uniform(-.22, .22), rnd.uniform(-.1, .1)))
for i, (x, y, q) in enumerate(J["eyes"]):  # roku
    bpy.ops.mesh.primitive_circle_add(vertices=64, radius=q * S * 1.12, fill_type="NGON"); e = bpy.context.object; e.data.materials.append(LIME); e.parent = O_; e.location = P(x, y, .05) - Oc; show(e, EYES)
    for f, s in ((EYES, .08), (EYES + 1, 1.15), (EYES + 2, 1), (EYES + 6, 1), (EYES + 7, .08), (EYES + 8, .08), (EYES + 9, 1), (BREAK - 1, 1), (BREAK + 1, 1.3)): key(e, f, sca=(1.05 if s < .5 else 1, s, 1))
# the blade: one thin white streak along the cut, two frames
bpy.ops.mesh.primitive_plane_add(size=1); w = bpy.context.object; w.data.materials.append(flat("blade", (1, 1, 1))); mid = P(1024, J["cut"][0] * 1024 + J["cut"][1], .12); ang = math.atan2(cut.y, cut.x); w.rotation_euler = (0, 0, ang); show(w, SLASH - 1, SLASH + 2)
for f, x, l, h in ((SLASH - 1, -9.5, 9, .05), (SLASH, 0, 24, .11), (SLASH + 1, 9, 12, .03)): key(w, f, mid + cut * x, None, (l, h, 1))
# the papers: they come out of the gap and fly past us, real first pages
sys.path.insert(0, D); import paper
F = [f"{D}/tex/{n}" for n in sorted(os.listdir(D + "/tex"))]; G_ = [f"{D}/pages/{n}" for n in sorted(os.listdir(D + "/pages"))]; random.Random(2).shuffle(G_); pages = [paper.mat(n, lin) for n in (F + G_)[:96]]  # every sheet is another page
for i in range(96):
    u = rnd.random(); im = pages[i % len(pages)]; size = rnd.uniform(1.7, 2.5); x = 240 + 1560 * u; p0 = P(x, J["cut"][0] * x + J["cut"][1], -.5); t0 = BREAK + (0 if i < 36 else rnd.uniform(0, 5)); depth = rnd.uniform(2., 17.5) if i > 8 else rnd.uniform(17, 19.5)
    aim = Vector((rnd.uniform(-1, 1), rnd.uniform(-1, 1) * .62, 0)) * (Z - depth) * .44; end = Vector((aim.x, aim.y, depth)); rot = [rnd.uniform(-.75, .75), rnd.uniform(-.75, .75), rnd.uniform(-3, 3)]; dr = [rnd.uniform(-1.6, 1.6), rnd.uniform(-1.6, 1.6), rnd.uniform(-.8, .8)]; own = random.Random(100 + i); curl = paper.Curl(own); sw = own.uniform(0, 6.28)
    def at(f):  # the old way through the air, and it sways
        t = min(1.25, max(0., (f - t0) / (43 - t0))); e = 1 - (1 - min(1, t)) ** 1.9; g = .15 + .85 * min(1, t * 3.2); w_ = math.sin((f - t0) * .38 + sw); return p0.lerp(end, e) + Vector((.10 * w_ * (Z - depth) * .2 * e, 0, 0)), [a_ + b_ * (1 - e) + d_ for a_, b_, d_ in zip(rot, dr, (.10 * w_, .26 * math.cos((f - t0) * .38 + sw), 0))], g
    f_ = int(t0); show(paper.sheet(sc, im, size, size * 1.294, curl, at, f_, 44), f_ + 1)
for act in bpy.data.actions:
    for lay in act.layers:
        for st in lay.strips:
            for bag in st.channelbags:
                for fc in bag.fcurves: [setattr(k, "interpolation", "CONSTANT" if fc.data_path == "hide_render" else "LINEAR") for k in fc.keyframe_points]
cam = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(cam); sc.camera = cam; cam.data.sensor_width = 36; cam.data.lens = 36 * Z / 20.48; cam.data.clip_end = 200
for f in range(0, 43):  # a push all the way through, a knock on the hit and on the break
    k = [0, .16, -.10, .05, 0][f - HIT] if 0 <= f - HIT < 5 else [.12, -.08, .04][f - BREAK] if 0 <= f - BREAK < 3 else 0; key(cam, f, (k * .6, k, Z - .035 * f))
sc.frame_start, sc.frame_end = a, b; r.filepath = D + "/raw/"; bpy.ops.render.render(animation=True)
