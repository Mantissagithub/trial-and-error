"""the papers that fall through his room, only them, on nothing.  blender -b -t 4 --python-exit-code 1 -P s2/papers.py -- first last  -> last/papers/####.png"""
import bpy, math, os, random, sys
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, A + "/title"); import paper
a, b = map(int, sys.argv[sys.argv.index("--") + 1:]); bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; r = sc.render; r.engine = "BLENDER_EEVEE"; r.resolution_x, r.resolution_y = 1920, 1080; r.fps = 24; r.image_settings.file_format = "PNG"; r.image_settings.color_mode = "RGBA"; r.film_transparent = True; sc.view_settings.view_transform = "Standard"; r.dither_intensity = 0; sc.eevee.taa_render_samples = 32; r.use_motion_blur = True; r.motion_blur_shutter = .30; sc.eevee.motion_blur_steps = 4
lin = lambda c: tuple((v / 12.92 if v <= .04045 else ((v + .055) / 1.055) ** 2.4) for v in c); T = A + "/title/"; F = [T + "pages/" + n for n in sorted(os.listdir(T + "pages"))]; random.Random(7).shuffle(F); F = F[:28] + [T + "tex/" + n for n in sorted(os.listdir(T + "tex"))]; random.Random(4).shuffle(F); M = [paper.mat(n, lin) for n in F]; g = random.Random(12); W0 = 2.1
for q, w in enumerate(sorted(g.uniform(95, 430) for _ in range(34))):
    x, y, v = g.uniform(-50, 1970), g.uniform(-950, 880), w * g.uniform(.105, .15); rot = [g.uniform(-1.0, .45), g.uniform(-.6, .6), g.uniform(-.8, .8)]; dr = [g.uniform(-.035, .035), 0, g.uniform(-.05, .05)]; s, om, sway = g.uniform(0, 6.28), g.uniform(.20, .30), g.uniform(.16, .34); d = 1600 * W0 / w; cu = paper.Curl(g, 1.05)
    def at(f):  # it slides to one side, tips up, stops for a moment and slides back
        o = om * f + s; X = x + w * sway * math.sin(o) * 1.6; Y = y + v * 1.1 * (f + 1.1 * math.sin(2 * o)  * .8); return ((X - 960) * d / 1600, (540 - Y) * d / 1600, -d), [rot[0] + dr[0] * f + .20 * math.sin(2 * o), rot[1] + .55 * math.cos(o), rot[2] + dr[2] * f + .16 * math.cos(o)], 1.
    paper.sheet(sc, M[q], W0, W0 * 1.294, cu, at, -1, 23)
c = bpy.data.objects.new("cam", bpy.data.cameras.new("cam")); sc.collection.objects.link(c); sc.camera = c; c.data.sensor_width = 36; c.data.lens = 36 * 1600 / 1920; c.data.clip_end = 200
sc.frame_start, sc.frame_end = a, b; r.filepath = A + "/last/papers/"; bpy.ops.render.render(animation=True)
