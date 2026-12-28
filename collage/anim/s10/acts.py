"""scene 10, the shape. roku pays per word.  -> s10/acts/<act>_###.png every 2nd frame, s10/hands/<act>.json (left hand, right hand, left and right end of his comb: that is where the meter sits)"""
import os
__file__ = os.path.abspath(__file__); _x = open(os.path.dirname(os.path.dirname(__file__)) + "/s9/acts.py").read(); exec(_x[:_x.index("\ndef back():")])
ss_ = lambda f, a, b: max(0., min(1., (f - a) / (b - a)))
def rec(name, bl=lambda f: 0):
    def go(f):
        blush(bl(f)); pt = lambda v: (lambda q: [round(q.x * 2048, 1), round((1 - q.y) * 1152, 1)])(wcv(sc, co, v)); o_ = [bpy.data.objects[n] for n in ("comb0", sorted(o.name for o in bpy.data.objects if o.name.startswith("comb"))[-1])]
        HN[f] = [pt(hand(s, None)) for s in "lr"] + [pt(q.matrix_world @ (sum((Vector(c) for c in q.bound_box), Vector()) / 8)) for q in o_]; json.dump(HN, open(f"{S9}/hands/{name}.json", "w"))
    HN.clear(); return go
UP = (.02, .085)  # eyes on the thing on his head
def count():  # fruit, on his fingers. talks with everything he has
    K_ = {f: b_(1.1, (.42 + .16 * (-1) ** (f // 6), -.88, .10 + .20 * (f // 6 % 2)), (-.70 + .06 * (-1) ** (f // 6), -.62, -.34 + .16 * ((f // 6 + 1) % 2)), .03 * (-1) ** (f // 6), 2 * (-1) ** (f // 6), 4 * (-1) ** (f // 12), yaw=34, e=(.05 * (-1) ** (f // 12), .03)) for f in range(0, 49, 6)}; return 48, K_, rec("count")
def free():  # it stopped? ... it stopped. oh.
    n_ = lambda o, e, pit=0, yaw=30, z=0, h=-.36, q=1., roll=0: P_(z, q=q, r=(roll, pit, yaw), o=o, e=e, hl=(-.58, -.36, h), hr=(.62, -.36, h), **FT)
    return 48, {0: b_(1.1, (.58, -.88, .10), (-.30, -.86, .10), .03, 2, 4, yaw=34, e=(.05, .03)), 4: n_(1.7, UP, -4, z=.02), 12: n_(1.6, UP, -10), 18: n_(1.6, UP, -10, roll=5), 24: n_(1.5, (.05, .02), 0, 4, roll=5), 29: n_(1.5, (-.05, .02), 0, 4), 34: n_(1.2, (0, .02), 0, 0, q=.98), 38: n_(.42, (0, .0), 3, 0, h=-.30), 48: n_(.40, (0, .0), 4, 0, -.03, h=-.28)}, rec("free", lambda f: ss_(f, 36, 42))
def babble():  # leans back. so, anyway
    K_ = {f: P_(-.04 + .03 * math.sin(f / 24 * 4 * pi), r=(5 * math.sin(f / 24 * 2 * pi), 1, 26), o=.44, e=(.02 * math.cos(f / 24 * 2 * pi), -.01), hl=(-.72 - .18 * math.cos(f / 24 * 2 * pi), -.62, .30 + .26 * math.sin(f / 24 * 2 * pi)), hr=(.78 + .18 * math.cos(f / 24 * 2 * pi + 1.2), -.62, .26 + .26 * math.sin(f / 24 * 2 * pi + 1.2)), an=.2, fl=(-.34, 0), fr=(.36, -.06)) for f in range(0, 25, 3)}; return 24, K_, rec("babble", lambda f: .8)
def sweat():  # every tick costs. twelve! it is twelve!
    n_ = lambda s, z=0, o=1.6, e=UP, q=.95: P_(z, q=q, r=(3 * s, -4, 28), o=o, e=e, hl=(-.20, -.86, -.50 + .03 * s), hr=(.22, -.86, -.50 - .03 * s), an=-.2, **FT)
    K_ = {f: n_((-1) ** (f // 4), -.03 * (f // 4 % 2)) for f in range(0, 29, 4)}; K_[32] = n_(0, -.14, .2, (0, 0), .90); K_[36] = b_(1.7, (.50, -.70, .92), (-.52, -.42, -.40), .12, -8, yaw=26, q=1.05, e=(.02, .04)); K_[42] = b_(1.5, (.50, -.72, .86), (-.52, -.42, -.40), 0, -4, yaw=26, e=(.02, .03)); K_[50] = b_(1.5, (.50, -.72, .88), (-.52, -.42, -.40), 0, -4, yaw=26, e=(.02, .03)); K_[60] = b_(.42, (.60, -.46, -.10), (-.56, -.42, -.40), -.05, 6, yaw=14, e=(0, 0)); return 60, K_, rec("sweat", lambda f: ss_(f, 54, 58))
def bears():  # a hundred and one?
    n_ = lambda o, e, pit=0, yaw=30, z=0, roll=0, h=-.36: P_(z, r=(roll, pit, yaw), o=o, e=e, hl=(-.58, -.36, h), hr=(.62, -.36, h), **FT); hd = lambda s, o=1.7: P_(.02 * s, r=(8 * s, -2, 18 + 26 * s), o=o, e=(.05 * s, .02), hl=(-.90, -.34, .70), hr=(.96, -.34, .70), fl=(-.30, 0), fr=(.32, 0), flz=.25 + .14 * (s > 0), frz=.25 + .14 * (s < 0)); K_ = {0: n_(1.1, (.05, .02)), 8: n_(1.1, (.05, .02)), 12: n_(1.8, (.05, .03), -6, z=.05), 18: n_(1.6, (.05, .03), -2, roll=6)}
    for j, f in enumerate(range(24, 49, 4)): K_[f] = hd((-1) ** j)
    return 48, K_, rec("bears")
def up(): return 24, walk(24, 20, 62, .50, .34, .08, lambda a: ((-.40, -.70 - .20 * a, .10 + .18 * a), (.46, -.70 + .20 * a, .10 - .18 * a)), per=24., o=.8, e=(.04, .06)), rec("up")
def rush(): return 8, walk(8, 26, 64, .62, .52, .16, lambda a: ((-.46, -.52 * a, -.05), (.52, .52 * a, -.05)), per=8., o=1.7, e=(.04, .07)), rec("rush")
def tick_():  # one down
    w_ = lambda x, h, z=0, o=.8, e=(.05, .02): b_(o, (x, -.80, h), (-.56, -.40, -.42), z, 4, yaw=42, an=.2, e=e); K_ = {0: w_(.34, -.48, o=1.1), 6: w_(.32, -.44, .02), 9: w_(.36, -.62, -.03), 14: w_(.48, -.30, .04, 1.2), 20: P_(0, r=(0, -7, 20), o=1.2, e=(0, .04), **HIPS, **FT), 26: P_(.03, r=(0, -9, 14), o=.44, e=(0, .02), **HIPS, **FT), 40: P_(0, r=(3, -8, 14), o=.42, e=(0, .02), **HIPS, **FT)}; return 40, K_, rec("tick_", lambda f: ss_(f, 20, 26))
ALL = dict(tick_=tick_, count=count, free=free, babble=babble, sweat=sweat, bears=bears, up=up, rush=rush)
_v = _u[_u.index('only = os.environ.get("ONLY")'):]; exec(_v)
