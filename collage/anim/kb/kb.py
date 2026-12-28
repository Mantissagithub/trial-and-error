"""his laptop keyboard, the way a real one is laid out. one unit = one letter key.  blender -b -P kb/kb.py -- name press eyex eyey eyez atx aty atz lens / .."""
import bpy, math, os, sys
from mathutils import Vector
C = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(C)); import toon
bpy.ops.wm.read_factory_settings(use_empty=True); toon.stage(1920, 1080); sc = bpy.context.scene; col = sc.collection; KEY = bpy.data.objects["key"]; KEY.data.use_shadow = True; KEY.data.angle = .02; KEY.data.energy = 3.6; KEY.rotation_euler = (math.radians(20), math.radians(-52), 0)
CAP, DECK, PAD, INKW = toon.toon("cap", (58, 56, 68), lo=.30, hi=.86), toon.toon("deck", (78, 75, 88), lo=.30, hi=.95), toon.toon("pad", (66, 64, 76), lo=.30, hi=.95), toon.toon("leg", (206, 200, 190), glow=True)
ROWS = [(0., .62, [(1, "esc")] + [(1, f"f{k}") for k in range(1, 13)] + [(1, "prt"), (1, "del")]),
 (.80, 1, [(1, c) for c in "`1234567890-="] + [(2, "backspace")]), (1.80, 1, [(1.5, "tab")] + [(1, c) for c in "QWERTYUIOP[]"] + [(1.5, chr(92))]), (2.80, 1, [(1.75, "caps")] + [(1, c) for c in "ASDFGHJKL;'"] + [(2.25, "enter")]), (3.80, 1, [(2.25, "shift")] + [(1, c) for c in "ZXCVBNM,./"] + [(2.75, "shift ")]), (4.80, 1, [(1.25, "ctrl"), (1, "fn"), (1, "win"), (1.25, "alt"), (5.5, "space"), (1.25, "alt "), (1.25, "ctrl "), (.833, "<"), (.833, "v"), (.834, ">")])]
def slab(n, x0, x1, y0, y1, z0, z1, m, r=.10, b=.05, part=1):  # a cap with round corners and a slightly smaller top
    v = []
    for z, i in ((z0, 0), (z1 - b, .02), (z1, .02 + b)):
        for cx, cy, a0 in ((x1 - r, y1 - r, 0), (x0 + r, y1 - r, 90), (x0 + r, y0 + r, 180), (x1 - r, y0 + r, 270)):
            for k in range(6): a = math.radians(a0 + 18 * k); v.append((cx + (r - i) * math.cos(a), cy + (r - i) * math.sin(a), z))
    k = 24; f = [tuple(range(2 * k, 3 * k)), tuple(range(k - 1, -1, -1))] + [(j * k + i, j * k + (i + 1) % k, (j + 1) * k + (i + 1) % k, (j + 1) * k + i) for j in (0, 1) for i in range(k)]
    me = bpy.data.meshes.new(n); me.from_pydata(v, [], f); me.materials.append(m); o = bpy.data.objects.new(n, me); col.objects.link(o); o.pass_index = part; return o
KEYS = {}; n = 0
for y, h, row in ROWS:
    x = 0.
    for w, name in row:
        n += 1; g = .055; o = slab(name, x + g, x + w - g, -y - h + g, -y - g, -.10, .13, CAP, part=2 + n * 3 % 240); KEYS[name] = o; t = name.strip()
        if t not in ("space",):
            big = len(t) == 1; c = bpy.data.curves.new("t", "FONT"); c.body = {"win": "+", "<": "<", ">": ">", "v": "v"}.get(t, t); c.font = bpy.data.fonts.load("/usr/share/fonts/opentype/inter/Inter-Medium.otf", check_existing=True); c.size = .34 if big else .19; c.align_x, c.align_y = "CENTER" if big or w <= 1 else "LEFT", "CENTER"; q = bpy.data.objects.new("t", c); col.objects.link(q); q.parent = o; q.location = ((x + w / 2) if big or w <= 1 else x + .24, -y - h / 2, .134); c.materials.append(INKW); q.pass_index = o.pass_index
        x += w
W = 15.; slab("well", -.12, W + .12, -5.92, .12, -.14, -.10, toon.toon("well", (26, 24, 32)), r=.12, b=.01, part=250); slab("deck", -2.2, W + 2.2, -13., 2.2, -.32, -.02, DECK, r=.6, part=251); slab("deck2", 0, 0, 0, 0, 0, 0, DECK) if False else None
# the hole in the deck for the keys: four plates instead of one
bpy.data.objects.remove(bpy.data.objects["deck"]); [slab(f"d{i}", *q, -.30, 0., DECK, r=.001, b=.0, part=251) for i, q in enumerate(((-2.4, -.12, -13, 2.4), (W + .12, W + 2.4, -13, 2.4), (-.12, W + .12, .12, 2.4), (-.12, W + .12, -13, -5.92)))]; slab("pad", 4.4, 9.9, -11.2, -7.3, -.02, .015, PAD, r=.22, b=.01, part=252)
def bar(x0, y0, x1, y1, w): d = (Vector((x1, y1)) - Vector((x0, y0))).normalized(); me = bpy.data.meshes.new("b"); me.from_pydata([(x0 - d.y * w, y0 + d.x * w, 7), (x1 - d.y * w, y1 + d.x * w, 7), (x1 + d.y * w, y1 - d.x * w, 7), (x0 + d.y * w, y0 - d.x * w, 7)], [], [(0, 1, 2, 3)]); me.materials.append(DECK); o = bpy.data.objects.new("b", me); col.objects.link(o); o.visible_camera = False  # the window grill
[bar(-30 + 4.4 * k, -30, -26 + 4.4 * k, 30, .28) for k in range(14)]; [bar(-40, -20 + 8 * k, 40, -22 + 8 * k, .28) for k in range(6)]
if __name__ == "__main__":
    from bpy_extras.object_utils import world_to_camera_view as wcv; import json
    for q in " ".join(sys.argv[sys.argv.index("--") + 1:]).split("/"):
        nm, pr, *e = q.split(); e = list(map(float, e)); KEYS["enter"].location.z = -.11 * float(pr); toon.look(e[:3], e[3:6], e[6]); toon.render(f"{C}/out/{nm}"); p = wcv(sc, sc.camera, Vector((13.75, -3.3, .13))); print("ENTER", nm, round(p.x * 1920), round((1 - p.y) * 1080))
