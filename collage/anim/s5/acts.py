"""roku's gags for the duel.  blender -b --python-exit-code 1 -P s5/acts.py -- act ..  -> s5/acts/<act>_###.png every 2nd frame
same puppet, belt and helpers as roku_acts.py, only the jokes live here"""
import os, sys
S5 = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(S5); __file__ = TOP + "/roku_acts.py"
_t = open(__file__).read(); exec(_t[:_t.index("ALL = dict(")])
pi, sin, cos = math.pi, math.sin, math.cos; WOOD, GOLDM, WHITE = toon("wood", (150, 104, 66)), toon("goldm", (214, 164, 52)), toon("ivory", (238, 226, 198)); PACK = toon("pack", (112, 88, 70))
def stick(n, mat, l, w=.05): o_ = box(n, w, w, 0, l, mat); props.append(o_); return o_
def worn(o_):
    o_.parent = root
    if o_ not in props: props.append(o_)
    return o_
def lathe(n, prof, mat, m=28):  # a turned wooden piece from (radius, height)
    me = bpy.data.meshes.new(n); vs = [(r_ * cos(2 * pi * j / m), r_ * sin(2 * pi * j / m), z) for r_, z in prof for j in range(m)]; fs = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(len(prof) - 1) for j in range(m)] + [tuple(range(m))[::-1], tuple(range((len(prof) - 1) * m, len(prof) * m))]
    me.from_pydata(vs, [], fs); me.materials.append(mat); o_ = bpy.data.objects.new(n, me); sc.collection.objects.link(o_); props.append(o_); [setattr(q, "use_smooth", True) for q in me.polygons]; return o_
BASE = [(.42, 0), (.44, .10), (.36, .20), (.38, .26), (.24, .42), (.17, .80), (.15, 1.15)]
KING = BASE + [(.30, 1.22), (.30, 1.28), (.18, 1.32), (.24, 1.62), (.27, 1.66), (.10, 1.76), (.05, 1.78)]; QUEEN = BASE + [(.28, 1.20), (.28, 1.26), (.16, 1.30), (.28, 1.62), (.20, 1.60), (.10, 1.68), (.09, 1.76), (.02, 1.80)]
def king(): a = lathe("king", KING, WHITE); b = box("kx1", .07, .07, 1.74, 2.04, WHITE); c = box("kx2", .22, .07, 1.86, 1.94, WHITE); b.parent = a; c.parent = a; props.extend([b, c]); return a
def walk(n, lean, yaw, step, lift, bob, hands, per=12., **k):  # one walk cycle, per = frames for two steps
    K_ = {}
    for f in range(0, n + 1, max(1, int(per / 4))): u = f / per * 2 * pi; a = sin(u); hl, hr = hands(a); K_[f] = P_(-.06 + bob * abs(a), q=.98 + .03 * abs(a), r=(lean, 0, yaw), hl=hl, hr=hr, fl=(step * a, .20), fr=(-step * a, -.20), flz=.25 + lift * max(0, cos(u)), frz=.25 + lift * max(0, -cos(u)), **k)
    return K_
swing = lambda a: ((-.58, -.42 * a, -.42), (.62, .42 * a, -.42))
side = dict(fl=(.05, .20), fr=(-.05, -.20))
def tiptoe(): return 24, walk(24, 8, 58, .42, .42, .10, lambda a: ((-.46, -.72, .10 + .10 * a), (.50, -.72, .10 - .10 * a)), per=24., o=1.25, e=(.03, .0), fp=-24), lambda f: None
def hike():
    b = worn(box("pack", .62, .34, -.42, .34, PACK)); b.location = (0, D / 2 + .24, 0); b2 = worn(box("roll", .74, .20, .36, .54, CREAM)); b2.location = (0, D / 2 + .24, 0); pole = stick("pole", WOOD, 1.9)
    return 24, walk(24, 13, 58, .46, .22, .07, lambda a: ((-.52, -.36 * a - .1, -.40), (.56, -.70, .02 + .08 * a)), o=.8, an=.35), lambda f: at(pole, hand("r", 0) + Vector((.02, -.02, -1.15 + .10 * sin(f / 12 * 2 * pi))), (0, .16, 0))
def deadpan(): return 24, walk(24, 2, 58, .36, .14, .03, swing, o=.42), lambda f: None
def medal():
    m_ = worn(lathe("medal", [(.17, 0), (.17, .05)], GOLDM)); m_.rotation_euler = (pi / 2, 0, 0); m_.location = (0, -D / 2 - .06, -.16); r_ = worn(obj("ribbon", *prism([(-.05, -.02), (.05, -.02), (.20, .40), (.10, .40)], -D / 2 - .05, -D / 2 - .02), [CREAM])); r2 = worn(obj("ribbon2", *prism([(-.05, -.02), (.05, -.02), (-.10, .40), (-.20, .40)], -D / 2 - .05, -D / 2 - .02), [CREAM]))
    flex = lambda z, q, y: P_(z, q=q, r=(0, -9, y), hl=(-1.02, -.20, .52), hr=(1.08, -.20, .52), o=.55, e=(0, .05), pl=(-1, 0, -.8), pr=(1, 0, -.8)); hip = lambda z, y: P_(z, r=(0, -12, y), hl=(-.56, -.20, -.40), hr=(.62, -.20, -.40), o=.5, e=(0, .05), pl=(-1, 0, .3), pr=(1, 0, .3))
    return 36, {0: hip(0, 16), 8: hip(.03, 16), 11: flex(-.10, .92, -16), 14: flex(.05, 1.05, -16), 20: flex(0, 1, -16), 23: flex(-.08, .94, 14), 26: flex(.04, 1.04, 14), 36: flex(0, 1, 14)}, lambda f: None
BLUEM = lambda: toon("mblue", (50, 96, 250))  # on the grey robot the medal is drawn blue, scene.py turns it gold again after the tint
def token(mat):  # the practice test medal, on its own. origin in the middle of the disc
    m_ = lathe("tok", [(.17, 0), (.17, .05)], mat); r_ = obj("tokr", *prism([(-.05, -.02), (.05, -.02), (.20, .40), (.10, .40)], -.02, .01), [CREAM]); r2 = obj("tokr2", *prism([(-.05, -.02), (.05, -.02), (-.10, .40), (-.20, .40)], -.02, .01), [CREAM]); props.extend([r_, r2])
    e_ = bpy.data.objects.new("tokroot", None); sc.collection.objects.link(e_); props.append(e_); m_.parent = r_.parent = r2.parent = e_; m_.rotation_euler = (pi / 2, 0, 0); return e_
CHEST = Vector((0, -D / 2 - .10, -.36)); AWAY = Vector((0, 0, -80))
def worn_from(e_, f0, f1=999):  # rides on the chest between two frames, otherwise the caller says where
    def go(f, else_=None):
        on = f0 <= f < f1; e_.parent = root if on else None; e_.location = CHEST if on else (else_ if else_ is not None else AWAY); e_.rotation_euler = (0, 0, 0); [setattr(c, "scale", (2.1, 1, .62) if on else (1, 1, 1)) for c in e_.children if c.name.startswith("tokr")]; return on
    return go
def medalonly(): e_ = token(GOLDM); return 2, {0: P_(0, x=60, fl=(59.5, 0), fr=(60.5, 0))}, lambda f: at(e_, Vector((0, -.8, 1.2)), (0, 0, 0), 1.)
def medalfloor(): e_ = token(GOLDM); return 2, {0: P_(0, x=60, fl=(59.5, 0), fr=(60.5, 0))}, lambda f: at(e_, Vector((1.02, -.86, .10)), (-1.35, 0, .3), 1.35)
def find():  # your move, he said. then he steps on the old medal. looks at it, remembers, throws it over his shoulder
    e_ = token(GOLDM); st = lambda z=0, o=1.1, y=-4, pit=0, e=(0, 0): P_(z, r=(0, pit, y), hl=(-.62, -.3, -.45), hr=(.62, -.3, -.45), o=o, e=e); FL = Vector((1.02, -.86, .10)); look = lambda z=0., o=.75, y=16, roll=0: P_(z, r=(roll, 2, y), hl=(-.60, -.28, -.45), hr=(.66, -.80, .16), o=o, e=(.05, -.01), pr=(1, .1, -.3))
    K_ = {0: st(), 5: st(0, 1.3, 14, 14, (.05, -.06)), 11: st(0, 1.3, 14, 16, (.05, -.06)), 17: P_(-.40, q=.88, r=(8, 30, 14), hl=(-.72, -.2, -.1), hr=(1.0, -.72, -.62), o=1.1, e=(.05, -.06)), 19: P_(-.40, q=.88, r=(8, 30, 14), hl=(-.72, -.2, -.1), hr=(1.0, -.72, -.62), o=1.1, e=(.05, -.06)), 26: look(.03), 40: look(0, .7), 46: look(-.04, .35), 50: look(-.04, .35, 4), 53: look(-.04, .35, 26), 56: look(-.04, .35, 8), 59: P_(0, r=(0, 0, 0), hl=(-.60, -.28, -.45), hr=(.66, -.80, .10), o=.42), 63: P_(-.08, q=.95, r=(0, 4, 0), hl=(-.60, -.28, -.45), hr=(.62, -.84, -.25), o=.42), 66: P_(.05, q=1.05, r=(-5, -6, 0), hl=(-.60, -.28, -.45), hr=(.86, .10, .92), o=.42), 72: P_(0, r=(0, 0, 0), hl=(-.60, -.28, -.45), hr=(.62, -.3, -.45), o=.42)}
    return 72, K_, lambda f: at(e_, FL if f < 18 else hand("r", 0) + Vector((0, -.14, .02)) if f < 66 else AWAY, (-1.35, 0, .3) if f < 18 else (0, 0, .12 * sin(f / 5.)), 1.35)
def mcatch():  # something golden comes flying. mine
    e_ = token(BLUEM()); w_ = worn_from(e_, 16); tap = lambda up: P_(0, r=(0, -4, 20), o=.7, e=(.04, .03), frz=.25 + .22 * up, **HIP); up = lambda z, q=1.: P_(z, q=q, r=(-4, -10, 12), hl=(-.62, -.3, -.40), hr=(.92, -.40, .86), o=1.25, e=(.05, .07)); flex = lambda roll, z=0, q=1.: P_(z, q=q, r=(roll, -10, 4), hl=(-1.02, -.20, .52), hr=(1.08, -.20, .52), o=.5, e=(0, .05), pl=(-1, 0, -.8), pr=(1, 0, -.8))
    def go(f): w_(f, hand("r", 0) + Vector((0, -.14, 0)) if 11 <= f < 16 else None)
    return 68, {0: tap(0), 4: up(0), 9: up(.10, 1.06), 11: up(-.06, .95), 14: P_(0, r=(0, 4, 8), hl=(-.40, -.72, -.1), hr=(.42, -.74, -.05), o=.9, e=(0, -.05)), 18: flex(0, .08, 1.06), 21: flex(0), 28: flex(8), 35: flex(-8), 42: flex(6), 48: tap(0), 52: tap(1), 56: tap(0), 60: tap(1), 64: tap(0), 68: tap(0)}, go
def coyote():  # the ground is gone. he has not noticed. now he has
    h = dict(hl=(-.66, -.25, -.35), hr=(.70, -.25, -.35), flz=.55, frz=.55, fp=20)
    return 40, {0: P_(.30, r=(0, -8, -8), o=.6, e=(0, .04), **h), 8: P_(.30, r=(0, -8, -8), o=.6, e=(0, .04), **h), 11: P_(.30, r=(0, 24, -8), o=.9, e=(0, -.08), **h), 20: P_(.30, r=(0, 24, -8), o=.9, e=(0, -.08), **h), 23: P_(.30, r=(0, -4, -4), o=1.4, **h), 32: P_(.30, r=(0, -4, -4), o=1.4, **h), 35: P_(.30, r=(0, -4, -4), o=1.4, hl=(-.66, -.25, -.35), hr=(.98, -.35, .55), flz=.55, frz=.55, fp=20), 40: P_(.30, r=(0, -4, -4), o=1.4, hl=(-.66, -.25, -.35), hr=(1.08, -.35, .60), flz=.55, frz=.55, fp=20)}, lambda f: None
def fall():
    K_ = {}
    for f in range(0, 13, 2): a = sin(f / 12 * 2 * pi); b = cos(f / 12 * 2 * pi); K_[f] = P_(.55, q=1.06, r=(6 * a, -10, 8 * b), hl=(-.92, -.25, .62 + .34 * a), hr=(.98, -.25, .62 - .34 * a), fl=(-.55 + .1 * b, -.25), fr=(.55 + .1 * b, -.25), flz=.95 + .30 * a, frz=.95 - .30 * a, fp=30, o=1.5)
    return 12, K_, lambda f: None
def fly():  # fan turned propeller
    hub_ = worn(box("mast", .07, .07, .5, .86, DARKP)); bl_ = [worn(box(f"rot{i}", 1.5, .17, .84, .88, GREY2)) for i in range(2)]; K_ = {}
    for f in range(0, 13, 2): a = sin(f / 12 * 2 * pi); K_[f] = P_(.28, q=1.04, r=(5 + 3 * a, 0, -10), hl=(-.86, -.35, .20 + .22 * a), hr=(.92, -.35, .20 - .22 * a), fl=(-.30, -.30 * a), fr=(.34, .30 * a), flz=.66 + .28 * a, frz=.66 - .28 * a, fp=28, o=1.45, e=(0, .06))
    def go(f): [setattr(b, "rotation_euler", (0, 0, f * .9 + i * pi / 2)) for i, b in enumerate(bl_)]
    return 12, K_, go
def bow():  # so polite that he tips over. the last part is done with a turn in the scene
    s_ = lambda pit, z=0, o=.8, **k: P_(z, r=(pit, 0, 58), hl=(-.30, -.62, -.10), hr=(.34, -.62, -.10), o=o, **side, **k)
    return 40, {0: P_(0, r=(0, -26, 20), o=1.4, e=(.03, .08)), 14: P_(0, r=(0, -28, 20), o=1.4, e=(.03, .08)), 18: s_(0), 22: s_(4), 30: s_(34, -.12), 34: s_(42, -.16, .5), 40: s_(46, -.18, 1.4)}, lambda f: None
def slam():  # piece up, a breath, bang, arms up
    kn = lathe("piece", KING[:-4] + [(.16, 1.5), (.02, 1.56)], WHITE); up = dict(hl=(-.66, -.35, -.25)); T_ = Vector((1.25, -1.05, .62)); tb = box("table", .95, .8, 0, .60, WOOD); props.append(tb); at(tb, Vector((1.35, -.95, 0)))
    hit = P_(-.24, q=.90, r=(9, 14, 10), hr=tuple(T_ + Vector((0, 0, .62))), w=("hr",), o=.5, an=.8, **up)
    K_ = {0: P_(0, r=(0, 0, 4), hr=(.84, -.40, .52), o=.8, an=.3, **up), 6: P_(.08, q=1.07, r=(-7, -8, 0), hr=(.88, -.20, .84), o=.9, an=.6, **up), 9: P_(.10, q=1.08, r=(-8, -9, 0), hr=(.88, -.20, .88), o=.9, an=.7, **up), 11: hit, 14: hit, 20: P_(.22, q=1.12, r=(0, -8, -6), hl=(-.84, -.3, .80), hr=(.90, -.3, .80), flz=.5, frz=.5, fp=20, o=1.2), 24: P_(-.05, q=.94, hl=(-.84, -.3, .66), hr=(.90, -.3, .66), o=1.1), 30: P_(0, hl=(-.84, -.3, .72), hr=(.90, -.3, .72), o=1.1)}
    return 30, K_, lambda f: at(kn, hand("r", 0) + Vector((0, -.05, -.62)) if f <= 11 else T_, (0, 0, 0), .8)
def sneeze():
    n_ = dict(hl=(-.60, -.35, -.40)); return 34, {0: P_(0, o=.9, hr=(.66, -.40, -.30), **n_), 6: P_(.05, q=1.05, r=(0, -12, 4), o=.35, hr=(.40, -.75, .10), **n_), 10: P_(.02, r=(0, -6, 4), o=.6, hr=(.40, -.75, .10), **n_), 16: P_(.14, q=1.14, r=(0, -22, 4), o=.2, hr=(.42, -.72, .16), **n_), 18: P_(.14, q=1.14, r=(0, -23, 4), o=.15, hr=(.42, -.72, .16), **n_), 20: P_(-.30, q=.82, r=(6, 30, 10), o=.1, hl=(-.90, .1, .1), hr=(.95, .1, .1)), 23: P_(-.24, q=.86, r=(5, 24, 10), o=.1, hl=(-.90, .1, .1), hr=(.95, .1, .1)), 28: P_(0, r=(0, 0, 14), o=1.35, e=(.05, .03), hr=(.66, -.40, -.30), **n_), 34: P_(0, r=(0, 0, 14), o=1.35, e=(.05, .03), hr=(.66, -.40, -.30), **n_)}, lambda f: None
def staredown():  # shaking, then the blink
    K_ = {0: P_(0, r=(0, 2, 10), hl=(-.58, -.3, -.45), hr=(.62, -.3, -.45), o=1.3, e=(.03, .03))}; [K_.__setitem__(f, P_(.0, q=1 + .012 * (-1) ** (f // 2), r=(1.6 * (-1) ** (f // 2), 2, 10), hl=(-.58, -.3, -.45), hr=(.62, -.3, -.45), o=1.5, e=(.03, .03))) for f in range(6, 25, 2)]
    return 36, {**K_, 27: P_(-.06, q=.95, r=(0, 8, 10), hl=(-.58, -.3, -.45), hr=(.62, -.3, -.45), o=.08), 30: P_(-.10, q=.92, r=(0, 16, 4), hl=(-.60, -.2, -.60), hr=(.64, -.2, -.60), o=.45, e=(0, -.05)), 36: P_(-.14, q=.90, r=(0, 20, 4), hl=(-.60, -.2, -.62), hr=(.64, -.2, -.62), o=.35, e=(0, -.06))}, lambda f: None
def squash():  # stands proudly by his king. a finger comes. he looks up, too late
    k_ = king(); hug = dict(hr=(1.0, -.32, .26)); f0 = lambda o, e=(0, 0), z=0, q=1., r=(0, -4, 4): P_(z, q=q, r=r, hl=(-.56, -.2, -.40), o=o, e=e, pl=(-1, 0, .3), **hug)
    return 44, {0: f0(.6, (0, .04)), 10: f0(.6, (0, .04)), 13: f0(1.3, (.05, .08), r=(0, -16, 10)), 21: f0(1.4, (.05, .08), r=(0, -16, 10)), 25: P_(-.10, q=.94, r=(-6, 4, 8), hl=(-.70, -.4, .2), hr=(.72, -.5, .30), o=1.5, e=(.05, .05)), 29: P_(-1.05, q=.62, r=(-14, 34, 4), hl=(-1.0, -.2, -.2), hr=(1.02, -.2, -.2), o=.1), 44: P_(-1.10, q=.60, r=(-16, 36, 4), hl=(-1.0, -.2, -.2), hr=(1.02, -.2, -.2), o=.12)}, lambda f: at(k_, Vector((1.55, -.5, .02)), (0, -(1.42 * max(0, min(1, (f - 19) / 9.)) ** 2), 0), 1.35)
def snatch():  # he took your queen
    q_ = lathe("queen", QUEEN, toon("ebony", (142, 132, 156))); K_ = {}
    for f in range(0, 37, 3): a = sin(f / 12 * 2 * pi); K_[f] = P_(.10 * abs(a), q=1 + .05 * cos(f / 6 * 2 * pi), r=(7 * a, -6, 10 * a), hl=(-.80, -.40, .56), hr=(.86, -.40, .56), o=1.25, fl=(-.46, 0), fr=(.46, 0), flz=.25 + .26 * max(0, a), frz=.25 + .26 * max(0, -a), pl=(-1, .2, -.2), pr=(1, .2, -.2))
    return 36, K_, lambda f: at(q_, (hand("l", 0) + hand("r", 0)) / 2 + Vector((.74, -.1, .16)), (0, -pi / 2, 0), .80)
def invite():  # your move
    a_ = lambda z, o=1.0: P_(0, r=(0, 2, -14), hl=(-.98, -.62, z), hr=(.62, -.25, -.45), o=o, e=(-.02, 0), pl=(-1, .2, -.2)); b_ = lambda z, y: P_(0, r=(0, 4, -4), hl=(-.62, -.3, -.45), hr=(.62, -.86, z), o=1.1, e=(0, 0), pr=(1, .2, -.4))
    return 48, {0: P_(0, o=1.), 6: a_(.05), 10: a_(-.16), 13: a_(.05), 17: a_(-.16), 20: a_(.02), 26: b_(.10, 0), 30: b_(.34, 0), 34: b_(.10, 0), 38: b_(.34, 0), 42: P_(-.03, r=(0, 10, -4), hl=(-.62, -.3, -.45), hr=(.62, -.3, -.45), o=.6), 48: P_(0, r=(0, 0, -4), hl=(-.62, -.3, -.45), hr=(.62, -.3, -.45), o=1.1)}, lambda f: None
def speech():  # explains something, very sure of himself
    g_ = lambda a, b: P_(.02, r=(0, -4, 12), hl=(-.72, -.55, a), hr=(.78, -.55, b), o=1., e=(0, .02)); return 24, {0: g_(-.2, .3), 6: g_(.3, -.2), 12: g_(-.2, .3), 18: g_(.3, -.2), 24: g_(-.2, .3)}, lambda f: None
def lost():  # floating in the void. which way is the floor
    b_ = dict(flz=.62, frz=.86, fp=24); f_ = lambda y, o, e, hl, hr, pit=0, **k: P_(.30, r=(3, pit, y), hl=hl, hr=hr, o=o, e=e, **{**b_, **k}); L1, R1 = (-.80, -.30, .05), (.86, -.30, -.05); SC = (.46, -.34, .74)
    return 60, {0: f_(-6, 1.4, (0, 0), (-.95, -.25, .35), (1.0, -.25, .35)), 6: f_(-44, 1.3, (-.05, .02), L1, R1), 13: f_(-46, 1.3, (-.05, .02), L1, R1), 18: f_(40, 1.3, (.05, .02), L1, R1, flz=.86, frz=.62), 25: f_(42, 1.3, (.05, .02), L1, R1, flz=.86, frz=.62), 30: f_(0, 1.2, (0, -.07), L1, R1, 22), 35: f_(0, 1.2, (0, .08), L1, R1, -22), 41: f_(-10, .7, (-.03, .06), (-.62, -.30, -.40), SC, pr=(1, 0, -.2)), 44: f_(-10, .7, (-.03, .06), (-.62, -.30, -.40), (.52, -.34, .66), pr=(1, 0, -.2)), 47: f_(-10, .7, (-.03, .06), (-.62, -.30, -.40), SC, pr=(1, 0, -.2)), 50: f_(-10, .7, (-.03, .06), (-.62, -.30, -.40), (.52, -.34, .66), pr=(1, 0, -.2)), 54: f_(-4, 1.1, (0, 0), (-1.0, -.45, -.02), (1.06, -.45, -.02), -6), 60: f_(-4, 1.1, (0, 0), (-1.0, -.45, .02), (1.06, -.45, .02), -6)}, lambda f: None
def dodge():  # bends backwards under everything, then straightens the belt
    lo = lambda x, z=0: P_(-.42 + z, q=.96, r=(x, -58, 0), hl=(-.98, .30, -.05), hr=(1.04, .30, -.05), o=1.3, e=(0, .06), fl=(-.58, -.35), fr=(.58, -.35), pl=(-1, .2, .3), pr=(1, .2, .3)); st = lambda o: P_(0, hl=(-.30, -.60, -.42), hr=(.34, -.60, -.42), o=o)
    return 30, {0: P_(0, o=1.4), 3: P_(.05, q=1.05, o=1.5, hl=(-.8, -.3, .2), hr=(.86, -.3, .2)), 6: lo(0), 10: lo(-9), 14: lo(9), 18: lo(-6, .04), 22: st(.8), 25: st(.45), 27: P_(.03, hl=(-.42, -.62, -.40), hr=(.46, -.62, -.40), o=.45), 30: st(.45)}, lambda f: None
def flinch():  # something huge lands. again. again
    d = lambda y: P_(-.16, q=.86, r=(0, 6, y), hl=(-.40, -.55, .42), hr=(.44, -.55, .42), o=1.5, an=0); u = lambda y: P_(0, r=(0, -8, y), hl=(-.62, -.40, -.10), hr=(.66, -.40, -.10), o=1.3, e=(0, .05))
    return 40, {0: u(0), 5: u(-24), 6: d(-24), 9: d(-20), 12: u(24), 13: d(24), 16: d(20), 19: u(-30), 20: d(-30), 23: d(-20), 26: u(30), 27: d(30), 30: d(10), 34: P_(-.05, r=(0, 4, 0), hl=(-.62, -.80, .12), hr=(.66, -.80, .12), o=.6, e=(0, -.02)), 40: P_(-.05, r=(0, 6, 0), hl=(-.62, -.80, .12), hr=(.66, -.80, .12), o=.35, e=(0, -.03))}, lambda f: None
def rook():  # a giant tower, alone in its frame
    st_ = toon("stone", (132, 126, 136)); t_ = lathe("rook", [(.62, 0), (.64, .14), (.52, .26), (.44, .40), (.40, 1.9), (.50, 2.02), (.56, 2.06), (.56, 2.34), (.40, 2.34)], st_, 32)
    for q in range(8): c_ = box(f"cr{q}", .24, .16, 2.34, 2.56, st_); c_.rotation_euler = (0, 0, q * pi / 4); c_.location = (-.48 * sin(q * pi / 4), .48 * cos(q * pi / 4), 0); c_.parent = t_; props.append(c_)
    return 2, {0: P_(0, x=60, fl=(59.5, 0), fr=(60.5, 0))}, lambda f: at(t_, Vector((0, 0, 0)), (0, 0, .3), 1.0)
def foe():  # the opponent. a big dark pawn with patient eyes. frame 2 = pleased, 4 = worried
    dk = toon("foe", (92, 86, 102)); pl_ = toon("foeeye", (232, 230, 218), glow=True); pr_ = [(.86, 0), (.90, .18), (.74, .36), (.70, .46), (.42, .80), (.34, 1.45), (.52, 1.56), (.54, 1.64), (.34, 1.72)]; b_ = lathe("foe", pr_, dk, 36); h_ = ball("foehead", .56, dk); h_.location = (0, 0, 2.12); h_.parent = b_; props.append(h_); es = []
    for sx in (-1, 1): e_ = ball(f"foee{sx}", .085, pl_); e_.parent = b_; props.append(e_); es.append((sx, e_))
    def go(f):
        for sx, e_ in es: e_.location = (sx * .21 - .04, -.55, 2.18); e_.scale = (1, .4, {0: 1.2, 2: .35, 4: 1.7}[f]); e_.rotation_euler = (0, {0: 0, 2: sx * .35, 4: 0}[f], 0)
    return 6, {0: P_(0, x=60, fl=(59.5, 0), fr=(60.5, 0))}, go
low = lambda K_: {k: {**v, "c": (v["c"][0], v["c"][1] - .5), "fl": (*v["fl"][:3], v["fl"][3] - .5), "fr": (*v["fr"][:3], v["fr"][3] - .5)} for k, v in K_.items()}
def likes():  # a yes paddle and a no paddle
    n, K_, _ = fall(); K_ = low(K_); m_ = [worn(box(f"wire{i}", .05, .05, .48, 1.0, DARKP)) for i in range(2)]; [setattr(o_, "location", (x, 0, 0)) for o_, x in zip(m_, (-.26, .26))]; c_ = [worn(lathe(f"pad{i}", [(.25, 0), (.25, .06)], m, 24)) for i, m in enumerate((LIM2, toon("nope", (176, 84, 70))))]
    for o_, x in zip(c_, (-.26, .26)): o_.rotation_euler = (pi / 2, 0, 0); o_.location = (x * 1.25, .03, 1.18)
    return n, K_, lambda f: None
def dice():
    n, K_, _ = fall(); K_ = low(K_); d_ = worn(box("die", .56, .56, .52, 1.08, WHITE, bevel=.06)); d_.rotation_euler = (0, .16, .5)
    for q, (x, z) in enumerate(((-.15, -.15), (.15, .15), (0, 0), (-.15, .15), (.15, -.15))): b_ = ball(f"pip{q}", .055, DARKP); b_.parent = d_; b_.location = (x, -.285, .80 + z); props.append(b_)
    return n, K_, lambda f: None
def carrot():  # he will catch it any moment now
    n, K_, _ = deadpan(); K_ = {k: {**v, "o": 1.3, "e": (.05, .06)} for k, v in K_.items()}; rod = worn(box("rod", .05, 1.35, .54, .60, WOOD)); rod.location = (0, -.52, .02); st_ = worn(box("string", .025, .025, .22, .56, CREAM)); st_.location = (0, -1.16, .02); c_ = worn(lathe("carrot", [(.02, -.46), (.10, -.20), (.15, .02), (.05, .08)], toon("carrot", (222, 126, 44)), 18)); c_.location = (0, -1.16, .20); g_ = worn(lathe("leaf", [(.05, 0), (.10, .12), (.02, .20)], LIM2, 10)); g_.location = (0, -1.16, .27)
    return n, K_, lambda f: (setattr(c_, "rotation_euler", (.25 * sin(f / 12 * pi), 0, 0)))
HIP = dict(hl=(-.56, -.20, -.40), hr=(.62, -.20, -.40), pl=(-1, 0, .3), pr=(1, 0, .3))
def msa():  # the medal is on his chest until the real result  # sure he has won. wins the test, talks nonsense, is last. one frame of this = one frame of shot n
    tap = lambda up: P_(0, r=(0, -4, 20), o=.7, e=(.04, .03), frz=.25 + .22 * up, **HIP); flex = lambda roll, z=0, q=1.: P_(z, q=q, r=(roll, -10, 4), hl=(-1.02, -.20, .52), hr=(1.08, -.20, .52), o=.5, e=(0, .05), pl=(-1, 0, -.8), pr=(1, 0, -.8)); bla = lambda a, b, roll, o: P_(.04 * abs(roll) / 8, q=1.02, r=(roll, -6, 10 + roll), hl=(-.86, -.45, a), hr=(.92, -.45, b), o=o)
    K_ = {f: tap(f // 4 % 2) for f in range(0, 21, 4)}; K_.update({22: P_(-.14, q=.9, r=(0, 4, 12), o=.9, **HIP), 25: flex(0, .08, 1.06), 28: flex(0), 34: flex(9), 41: flex(-9), 48: flex(7), 53: tap(0), 59: tap(0)}); K_.update({60 + 4 * j: bla(*((.72, -.35, 8, 1.3) if j % 2 else (-.35, .78, -8, .8))) for j in range(6)})
    stop_ = P_(.02, r=(0, -4, 12), hl=(-.86, -.45, .3), hr=(.92, -.45, .3), o=1.55); low_ = lambda z, roll: P_(z, q=.90, r=(roll, 24, 6), hl=(-.50, -.34, -.66), hr=(.55, -.34, -.66), o=.38, e=(0, -.06)); K_.update({84: stop_, 92: stop_, 98: low_(-.20, 0), 102: P_(-.10, q=.95, r=(0, 14, 10), hl=(-.50, -.34, -.60), hr=(.30, -.80, -.12), o=.4, e=(.02, -.06)), 105: P_(-.10, q=.95, r=(0, 12, 18), hl=(-.50, -.34, -.60), hr=(.62, -.80, -.30), o=.4, e=(.04, -.03)), 108: P_(.02, q=1.03, r=(0, 0, 22), hl=(-.50, -.34, -.60), hr=(1.02, -.62, .62), o=.6, e=(.05, .04)), 113: P_(0, r=(0, 0, 22), hl=(-.50, -.34, -.60), hr=(.98, -.60, .40), o=.6, e=(.05, .03)), 121: low_(-.26, 0), 129: low_(-.24, -3), 138: low_(-.28, 3)}); e_ = token(BLUEM()); w_ = worn_from(e_, 0, 102); return 138, K_, lambda f: w_(f, hand("r", 0) + Vector((0, -.14, 0)) if f < 108 else None)
def kda():  # not sure at all. second, fine. then he simply says it well
    wr = lambda a: P_(.02 * abs(a), r=(4 * a, 2, -20), hl=(-.10, -.84, -.56 + .05 * a), hr=(.12, -.84, -.56 - .05 * a), o=1.25, e=(-.05, .02)); st = lambda o=1., z=0, pit=0, yaw=-14: P_(z, r=(0, pit, yaw), hl=(-.58, -.34, -.52), hr=(.62, -.34, -.52), o=o, e=(-.03, 0)); shr = P_(.05, q=1.04, r=(0, -4, -6), hl=(-.88, -.45, .05), hr=(.94, -.45, .05), o=.7); cough = lambda z: P_(z, r=(0, 8, -10), hl=(-.58, -.34, -.52), hr=(.24, -.86, -.30), o=.25); ex = lambda z, roll: P_(.02, r=(roll, -3, -8), hl=(-.56, -.36, -.42), hr=(.78, -.62, z), o=1., pr=(1, .2, -.4))
    air = lambda z, a, q=1.10: P_(z, q=q, r=(6 * a, -8, 8 * a), hl=(-.86, -.3, .72), hr=(.92, -.3, .72), o=1.5, fl=(-.5, 0), fr=(.5, 0), flz=.25 + z + .1 * a, frz=.25 + z - .1 * a, fp=22); land = P_(-.22, q=.87, hl=(-.84, -.3, .45), hr=(.90, -.3, .45), o=1.2)
    K_ = {f: wr((-1) ** (f // 5)) for f in range(0, 21, 5)}; K_.update({24: st(1.3), 29: shr, 36: shr, 42: st(.8, -.06, 8), 50: st(.9), 58: st(), 68: st(1.1), 71: cough(0), 73: cough(-.04), 75: cough(0), 78: ex(.10, 0), 81: ex(.28, 3), 84: ex(.10, 0), 87: P_(-.24, q=.86, hl=(-.6, -.3, -.5), hr=(.65, -.3, -.5), o=.9), 91: air(.75, 1), 95: land, 99: air(.50, -1), 103: land, 108: P_(0, r=(0, -6, -20), hl=(-.84, -.45, .40), hr=(.66, -.40, .1), o=1.4, e=(-.05, .05)), 116: P_(.08, q=1.05, r=(4, -10, -16), hl=(-.92, -.42, .84), hr=(.70, -.35, .2), o=1.4, e=(-.05, .07)), 118: P_(-.08, q=.94, r=(4, -6, -14), hl=(-.92, -.42, .76), hr=(.70, -.35, .1), o=1.4, e=(-.05, .05)), 122: P_(0, r=(0, 8, -6), hl=(-.38, -.74, -.05), hr=(.40, -.74, -.1), o=1.1, e=(0, -.06)), 126: air(.55, 1), 130: land, 134: P_(.02, r=(4, -8, 0), hl=(-.84, -.3, .72), hr=(.90, -.3, .72), o=1.2), 138: P_(.02, r=(-4, -8, 0), hl=(-.84, -.3, .72), hr=(.90, -.3, .72), o=1.2)}); e_ = token(GOLDM); w_ = worn_from(e_, 123); return 138, K_, lambda f: w_(f, hand("l", 0) + Vector((0, -.20, 0)) if 118 <= f < 123 else None)
def wave():
    w_ = lambda x: P_(.02, r=(-4, -4, -6), hl=(-.60, -.30, -.45), hr=(x, -.42, .66), o=1.1, e=(0, .02), pr=(1, .2, -.4)); return 24, {f: w_(.62 if f // 6 % 2 else 1.0) for f in range(0, 25, 6)}, lambda f: None
ALL = dict(medalonly=medalonly, medalfloor=medalfloor, find=find, mcatch=mcatch, msa=msa, kda=kda, wave=wave, tiptoe=tiptoe, hike=hike, deadpan=deadpan, medal=medal, coyote=coyote, fall=fall, fly=fly, bow=bow, slam=slam, sneeze=sneeze, staredown=staredown, squash=squash, snatch=snatch, invite=invite, speech=speech, lost=lost, dodge=dodge, flinch=flinch, rook=rook, foe=foe, likes=likes, dice=dice, carrot=carrot)
only = os.environ.get("ONLY"); r.resolution_x, r.resolution_y = 2048, 1152
for name in (ACTS_WANTED if ACTS_WANTED != ["all"] else ALL):
    n_, K_, go = ALL[name](); K = {f + 20: v for f, v in K_.items()}; bpy.context.view_layer.update()
    for i, ob in enumerate(x for x in bpy.data.objects if x.type == "MESH"): ob.pass_index = i % 62 + 1
    for f in ([int(x) for x in only.split(",") if int(x) < n_] if only else range(0, n_, 2)):
        solve(f + 20); bpy.context.view_layer.update(); go(f); bpy.context.view_layer.update(); vl = sc.view_layers[0]; r.filepath = f"{S5}/acts/{name}_{f:03d}.png"; bpy.ops.render.render(write_still=True)
        vl.material_override = pm; sc.view_settings.view_transform = "Raw"; keep = sc.eevee.taa_render_samples, r.filter_size; sc.eevee.taa_render_samples, r.filter_size = 1, 0; r.filepath = f"{S5}/acts/{name}_{f:03d}_id.png"; bpy.ops.render.render(write_still=True); vl.material_override = None; sc.view_settings.view_transform = "Standard"; sc.eevee.taa_render_samples, r.filter_size = keep
    for o_ in props: bpy.data.objects.remove(o_, do_unlink=True)
    props.clear()
