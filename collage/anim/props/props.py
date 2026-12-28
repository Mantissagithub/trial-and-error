"""loads set.obj from props.cpp into blender.  props = load(); props["laptop_lid"] is an empty you can move or turn.
blender -b -P props.py -- [view ...]   renders the check sheets to out/"""
import bpy, math, os, sys
from mathutils import Vector
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE + "/..")
from toon import toon, stage, look, render

# no ink between these and the piece they sit on
SOFT = {"chair.weave": "chair.mesh", "laptop.keylight": "laptop.base", "laptop.keys": "laptop.base", "lamp.neck": "lamp.collar"}

def load(only=None):
    mats, cur = {}, None
    for ln in open(HERE + "/set.mtl"):
        k, *a = ln.split()
        if k == "newmtl": cur = a[0]
        elif k == "Kd": rgb = [float(x) * 255 for x in a]
        elif k == "Ke": mats[cur] = toon(cur, rgb, glow=a[0] == "1", lo=.30, hi=.80, dots=.02)
    V, T, G, parts, p = [], [], {}, [], None
    for ln in open(HERE + "/set.obj"):
        k, *a = ln.split()
        if k == "v": V.append(tuple(map(float, a)))
        elif k == "vt": T.append(tuple(map(float, a)))
        elif k == "#pivot": G[a[0]] = Vector(map(float, a[1:]))
        elif k == "o": p = dict(name=a[0], f=[], uv=[]); parts.append(p)
        elif k == "usemtl": p["mat"] = a[0]
        elif k == "f": c = [x.split("/") for x in a]; p["f"].append([int(x[0]) - 1 for x in c]); p["uv"] += [T[int(x[1]) - 1] for x in c if len(x) > 1]
    if only: G = {g: v for g, v in G.items() if g.split("_")[0] in only}
    E = {}
    for g, at in G.items(): E[g] = bpy.data.objects.new(g, None); bpy.context.scene.collection.objects.link(E[g]); E[g].location = at
    for g in E:
        if "_" in g: q = E[g.split("_")[0]]; E[g].parent = q; E[g].location = G[g] - G[g.split("_")[0]]
    for i, p in enumerate(parts):
        g = p["name"].split(".")[0]
        if g not in E: continue
        ids = sorted({v for f in p["f"] for v in f}); ix = {v: j for j, v in enumerate(ids)}
        me = bpy.data.meshes.new(p["name"]); me.from_pydata([Vector(V[v]) - G[g] for v in ids], [], [[ix[v] for v in f] for f in p["f"]]); me.materials.append(mats[p["mat"]])
        if p["uv"]: lay = me.uv_layers.new(); [setattr(lay.data[j], "uv", uv) for j, uv in enumerate(p["uv"])]
        me.polygons.foreach_set("use_smooth", [True] * len(me.polygons)); me.set_sharp_from_angle(angle=math.radians(35))
        ob = bpy.data.objects.new(p["name"], me); bpy.context.scene.collection.objects.link(ob); ob.parent = E[g]
        ob.pass_index = next(q for q, x in enumerate(parts) if x["name"] == SOFT.get(p["name"], p["name"].replace(".teeth", ".tower").replace(".ears", ".horse"))) % 249 + 1; ob.pass_index = 255 if p["name"] in ("chair.weave", "chair.mesh") else ob.pass_index
    if "laptop_lid" in E: lid(E, 112)
    return E

def lid(E, deg): E["laptop_lid"].rotation_euler.x = -math.radians(deg - 90)  # 0 shut, 112 working
def lamp(on):
    m = bpy.data.materials["shade"]; em = next(n for n in m.node_tree.nodes if n.type == "EMISSION"); l = m.node_tree.links
    src = next(n for n in m.node_tree.nodes if n.type == ("RGB" if on else "MIX")); l.new(src.outputs[0 if on else 2], em.inputs[0])

if __name__ == "__main__":
    bpy.ops.wm.read_factory_settings(use_empty=True); stage(); E = load(); want = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    VIEWS = {"laptop": [((-.36, -.80, .50), (.0, .03, .095), 48)], "laptopback": [((.48, .86, .36), (0, .06, .10), 48)], "laptopside": [((-1.2, -.02, .10), (0, .03, .115), 62)], "lamp": [((.25, -.95, .34), (0, 0, .187), 42)],
             "chair": [((-1.3, -2.1, 1.35), (0, .03, .50), 38)], "chairback": [((.35, 2.6, .95), (0, .05, .50), 38)], "bag": [((-.55, -1.15, .48), (0, 0, .235), 42)], "bagback": [((.65, 1.0, .45), (0, 0, .235), 42)],
             "mug": [((.12, -.33, .19), (.012, 0, .047), 50)], "pen": [((-.07, -.17, .13), (0, 0, .005), 50)], "chess": [((.0, -.66, .44), (0, -.01, .02), 48)], "knight": [((-.10, -.42, .11), (-.09, -.13, .045), 75)], "keys": [((-.05, -.36, .30), (0, .03, .03), 50)], "all": [((.1, -3.1, 1.35), (-.04, 0, .56), 38)]}
    for v in want or VIEWS:
        if v == "all":  # everything at once, lamp on: small things on an invisible desk at .75
            for n, at, rz in (("laptop", (0, 0, .75), 0), ("lamp", (-.42, .10, .75), 0), ("mug", (.30, -.02, .75), -20), ("pen", (.27, -.16, .75), 25), ("chess", (.66, .02, .75), -14), ("chair", (-1.05, .1, 0), 28), ("bag", (.95, .15, 0), -24)): E[n].location = at; E[n].rotation_euler.z = math.radians(rz)
            lamp(True); g = None
        else: g = {"knight": "chess", "keys": "laptop"}.get(v, v.replace("back", "").replace("side", ""))
        for ob in bpy.data.objects:
            if ob.type == "MESH": ob.hide_render = bool(g and ob.name.split(".")[0].split("_")[0] != g)
        look(*VIEWS[v][0]); sc = bpy.context.scene.render; sc.resolution_percentage = 200 if v == "all" else 100; render(f"{HERE}/out/{v}")
