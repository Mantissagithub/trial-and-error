"""scene 8, the letter. roku, still finished from the race, the tiny towel on his head.  -> s8/acts/<act>_###.png every 2nd frame, s8/hands/<act>.json"""
import json, os, sys
S8 = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(S8); __file__ = TOP + "/s6/acts.py"
_w = open(__file__).read(); _w = _w[:_w.index("\nALL = dict(")]; exec(_w); S5 = S8
from bpy_extras.object_utils import world_to_camera_view as wcv
HN = {}
def rec(name, bl=lambda f: 0):
    def go(f):
        swing(); blush(bl(f)); HN[f] = [[round(q.x * 2048, 1), round((1 - q.y) * 1152, 1)] for q in (wcv(sc, co, hand(s, None)) for s in "lr")]; json.dump(HN, open(f"{S8}/hands/{name}.json", "w"))
    HN.clear(); return go
FT = dict(fl=(-.20, .22), fr=(.24, -.20)); L0 = (-.56, -.40, -.45)
def b_(o=1., hr=(.60, -.45, -.40), hl=L0, z=0, pit=0, roll=0, yaw=44, q=1., e=(.03, .02), **k): return P_(z, q=q, r=(roll, pit, yaw), o=o, e=e, hl=hl, hr=hr, **{**FT, **k})
W1 = lambda j, o=.8, z=0: b_(o, (.42, -1.02, .22 + .09 * (-1) ** j), pit=3, z=z, an=.25)
TOWEL = toon("towel", (232, 224, 206))
import numpy as np
TW = {}; HEM = toon("hem", (196, 186, 166))
def towel():  # a real cloth, dropped on his head once by cloth.py. here it only hangs and swings
    z = np.load(S8 + "/towel.npz"); P, Q, nx, ny = z["P"], z["F"], int(z["NX"]), int(z["NY"]); fm = [1 if min(k // nx, ny - 1 - k // nx) in (4, 5, 7) else 0 for k in range(len(Q))]
    o_ = obj("towel", [tuple(v) for v in P], [tuple(int(i) for i in q) for q in Q], [TOWEL, HEM], fm); [setattr(p_, "use_smooth", True) for p_ in o_.data.polygons]; m = o_.modifiers.new("t", "SOLIDIFY"); m.thickness, m.offset = .030, 1; b_ = o_.modifiers.new("s", "SUBSURF"); b_.levels = b_.render_levels = 1; worn(o_)
    edge = np.clip((z["top"] - .03 - P[:, 2]) / .45, 0, 1.3) ** 1.35; out = np.stack([np.clip(P[:, 0] / .42, -1, 1), np.clip((P[:, 1] + .02) / .22, -1, 1)], 1); TW.update(o=o_, P=P, edge=edge, out=out, v=np.zeros(2), x=np.zeros(2), g=None)
def swing():  # gravity pulls the loose ends down, whatever his body does. they never go into him
    if "o" not in TW or TW["o"].name not in bpy.data.objects: return
    g = np.array((root.matrix_world.to_3x3().inverted() @ Vector((0, 0, -1))).normalized()[:2]) * .42; old = TW["g"] if TW["g"] is not None else g; TW["g"] = g
    if TW["g"] is None or np.allclose(TW["x"], 0): TW["x"] = g.copy()
    TW["v"] = TW["v"] * .55 + (g - TW["x"]) * .55 - (g - old) * .5; TW["x"] = TW["x"] + TW["v"]; P, e, o = TW["P"], TW["edge"], TW["out"]; d = np.zeros_like(P)
    for a in (0, 1): m = TW["x"][a] * e; free = np.where(np.sign(m) == np.sign(o[:, a]), np.abs(o[:, a]), .0) ; d[:, a] = m * free
    d[:, 2] = -.12 * np.hypot(d[:, 0], d[:, 1]) * 0 + .35 * (d[:, 0] ** 2 + d[:, 1] ** 2) / .4; TW["o"].data.vertices.foreach_set("co", (P + d).astype(np.float32).ravel()); TW["o"].data.update()
def trudge():  # one more step. and one more
    towel(); return 24, walk(24, 24, -52, .30, .10, .03, lambda a: ((-.44, -.42 + .10 * a, -.74), (.48, -.42 - .10 * a, -.74)), per=24., o=.36, e=(-.03, -.06)), rec("trudge")
def letter():  # what is this. sniff. shake. ah, a bill. back out with it
    towel(); l_ = lambda o, hl, hr, z=0, pit=0, roll=0, yaw=-34, q=1., e=(-.04, 0), **k: P_(z, q=q, r=(roll, pit, yaw), o=o, e=e, hl=hl, hr=hr, **{**FT, **k}); A1, A2 = (-.62, -.72, -.12), (.10, -.98, -.10)
    K_ = {0: l_(.4, (-.50, -.42, -.66), (.52, -.42, -.66), -.04, 18), 5: l_(1.2, (-.50, -.42, -.60), (.52, -.42, -.60), 0, 8, e=(-.05, -.05)), 9: l_(.9, (-.50, -.86, -.72), (.14, -1.0, -.72), -.40, 32, q=.94), 13: l_(1.1, A1, A2, .06, -8, q=1.06), 16: l_(1., A1, A2)}
    K_.update({19: l_(.5, A1, A2, -.06, 20, an=.2), 21: l_(.5, A1, A2, .0, 8), 23: l_(.5, A1, A2, -.06, 20, an=.2), 26: l_(1.2, A1, A2, 0, -4)}); K_.update({f: l_(1.4, (-.62, -.72, .10 if j % 2 else -.26), (.10, -.98, -.24 if j % 2 else .12), .05 * (j % 2), roll=7 * (-1) ** j) for j, f in enumerate(range(28, 41, 2))})
    K_.update({43: l_(1.3, A1, A2, yaw=-34), 46: P_(0, r=(0, 0, 2), o=.42, e=(0, 0), hl=(-.62, -.60, -.20), hr=(.40, -.70, -.20), **FT), 52: P_(0, r=(0, 0, 2), o=.40, e=(0, 0), hl=(-.62, -.60, -.20), hr=(.40, -.70, -.20), **FT)}); return 54, K_, rec("letter")
def shove():  # seen from behind
    towel(); s_ = lambda a: P_(-.26 + .05 * abs(a), q=.97, r=(0, 34, 164), hl=(-.34, -1.0, -.10), hr=(.38, -1.0, -.10), o=.4, fl=(-.24 , .55 * a), fr=(.24, -.55 * a), flz=.25 + .30 * max(0, a), frz=.25 + .30 * max(0, -a)); return 12, {f: s_(sin(f / 12 * 2 * pi)) for f in range(0, 13, 2)}, rec("shove")
def hang():  # pulls himself up at the edge of the sheet. reads, looks up at him, reads again, looks at him
    h_ = lambda o, e, z=0, pit=0, yaw=-10, q=1.: P_(z, q=q, r=(0, pit, yaw), o=o, e=e, hl=(-.80, -1.0, 1.42), hr=(.80, -1.0, 1.46), w=("hl", "hr"), fl=(-.22, -.1), fr=(.24, .1)); towel()
    return 64, {0: h_(.8, (0, -.05), pit=8), 12: h_(.9, (0, -.06), pit=12), 20: h_(1.3, (.02, -.06), pit=14), 25: h_(1.3, (-.05, .05), yaw=-38, pit=-10), 40: h_(1.4, (-.05, .07), yaw=-40, pit=-12), 45: h_(1.2, (0, -.05), pit=10), 50: h_(1.5, (-.05, .07), .03, -12, -40, 1.03), 64: h_(.6, (-.05, .07), .02, -10, -40)}, rec("hang", lambda f: 1. if f > 52 else 0)
def faint():  # looks at it, looks at him, looks at it. enough for one night
    towel(); f_ = lambda o, yaw, e, pit=0, roll=0, z=0, q=1., hl=(-.56, -.38, -.50), hr=(.60, -.38, -.50): P_(z, q=q, r=(roll, pit, yaw), o=o, e=e, hl=hl, hr=hr, fl=(-.34, .05), fr=(.36, -.05))
    return 54, {0: f_(.7, -40, (-.03, .08), -14), 14: f_(1.1, -40, (-.04, .09), -16), 20: f_(1.7, -40, (-.04, .09), -16, q=1.04, z=.05), 24: f_(1.7, 6, (0, .02), -4), 31: f_(1.7, 6, (0, .02), -4), 34: f_(1.8, -40, (-.04, .09), -16), 38: f_(1.8, -40, (-.04, .09), -16, z=.03), 41: f_(.14, -20, (0, 0), -6, 5), 44: f_(.14, -14, (0, 0), -4, -6, hl=(-.60, -.10, -.66), hr=(.64, -.10, -.66)), 54: f_(.14, -10, (0, 0), 0, 0, hl=(-.60, -.10, -.66), hr=(.64, -.10, -.66))}, rec("faint")
ALL = dict(trudge=trudge, letter=letter, shove=shove, hang=hang, faint=faint)
_v = _u[_u.index('only = os.environ.get("ONLY")'):]; exec(_v)
