"""scene 14, sunrise.  -> s14/acts/<act>_###.png every 2nd frame, s14/hands/<act>.json"""
import os
__file__ = os.path.abspath(__file__); _q = open(os.path.dirname(os.path.dirname(__file__)) + "/s10/acts.py").read(); exec(_q[:_q.index("\nUP = (")])
BK = dict(fl=(.22, 0), fr=(-.22, 0))
def seen():  # who is there? nobody. ... but there. there they are
    n_ = lambda yaw, o=1.2, e=(0, .02), pit=0, z=0, q=1., h=-.40, f=.22, **k: P_(z, q=q, r=(0, pit, yaw), o=o, e=e, hl=(-.58, -.34, h), hr=(.62, -.34, h), fl=(f, 0), fr=(-f, 0)); return 72, {0: n_(180, pit=-6), 8: n_(180, pit=-10), 14: n_(180, pit=-10, z=.06), 20: n_(90, f=0), 25: n_(4, 1.6, f=-.22), 30: n_(26, 1.6, (.05, .02), f=-.22), 38: n_(-24, 1.6, (-.05, .02), f=-.22), 44: n_(2, 1.2, (0, 0), 4, f=-.22), 48: n_(2, 1.8, (0, .06), -6, .06, 1.03, f=-.22), 54: n_(90, f=0), 59: n_(180, pit=-12), 63: n_(180, pit=-14, z=.14, q=1.05, h=.1), 72: n_(180, pit=-10)}, rec("seen")
def wave():  # hello
    n_ = lambda s, z=0: P_(z, r=(3 * s, -10, 180), o=1., hl=(-.60 - .22 * s, -.20, 1.02), hr=(.62, -.34, -.40), **BK); return 24, {f: n_((-1) ** (f // 4), .05 * (f // 4 % 2)) for f in range(0, 25, 4)}, rec("wave")
def hang():  # up with the new year. higher. straight. step back
    n_ = lambda z, h, yaw=180, q=1., roll=0, w=.5, pit=0, f=.22: P_(z, q=q, r=(roll, pit, yaw), o=1., hl=(-w, -.42, h), hr=(w + .04, -.42, h), fl=(f, 0), fr=(-f, 0)); return 72, {0: n_(0, .30), 6: n_(.12, 1.06, q=1.05), 12: n_(.06, 1.04, roll=3), 18: n_(.12, 1.08, q=1.05, roll=-3), 24: n_(.04, 1.02), 30: n_(-.08, .2, q=.95), 36: n_(0, -.40), 46: n_(0, -.42, pit=-12), 72: n_(0, -.42, pit=-14)}, rec("hang")
def hush():  # beside the laptop. waits with his whole body
    n_ = lambda s, o=1.5: P_(0, q=.97 + .015 * s, r=(0, -6, 38), o=o, e=(.05, .05), hl=(-.12, -.88, -.20 + .02 * s), hr=(.14, -.88, -.20 - .02 * s), an=-.2, **FT); return 48, {f: n_((-1) ** (f // 6), .1 if f == 30 else 1.5) for f in range(0, 49, 6)}, rec("hush")
def lol():  # nothing. nothing. then everything
    n_ = lambda yaw=0, o=1.4, pit=0, z=0, q=1., roll=0, e=(0, .02), hl=(-.58, -.34, -.40), hr=(.62, -.34, -.40), fl=(-.26, 0), fr=(.28, 0), **k: P_(z, q=q, r=(roll, pit, yaw), o=o, e=e, hl=hl, hr=hr, fl=fl, fr=fr, **k); B_ = dict(hl=(-.14, -.86, -.34), hr=(.18, -.86, -.34)); K_ = {0: n_(44, 1.6, e=(.06, .03)), 10: n_(44, 1.6, e=(.06, .03)), 14: n_(-14, 1.6, -8, e=(-.03, .08)), 34: n_(-14, 1.6, -8, e=(-.03, .08)), 36: n_(-14, .1, -8, e=(-.03, .08)), 38: n_(-14, 1.6, -8, e=(-.03, .08)), 46: n_(-10, .9, -6, e=(-.02, .06))}
    for j, f in enumerate(range(50, 71, 4)): K_[f] = n_(-6 + 8 * (-1) ** j, .36, 10 if j % 2 else -10, -.08 if j % 2 else .08, .94 if j % 2 else 1.05, 5 * (-1) ** j, **B_)
    K_[76] = n_(0, .30, -40, .10, 1.04, 6, hl=(-.8, -.2, .6), hr=(.84, -.2, .6), fl=(-.3, -.5), fr=(.3, -.6)); K_[82] = n_(0, .30, -58, -.50, .96, 0, **B_, fl=(-.30, -1.0), fr=(.30, -1.05), flz=.45, frz=.30)
    for j, f in enumerate(range(86, 111, 4)): K_[f] = n_(4 * (-1) ** j, .30, -58, -.52 + .03 * (j % 2), 1., 5 * (-1) ** j, **B_, fl=(-.30, -1.0), fr=(.30, -1.05), flz=.30 + .5 * (j % 2), frz=.30 + .5 * ((j + 1) % 2))
    return 110, K_, rec("lol", lambda f: ss_(f, 48, 54))
def peek():  # looks round the corner of the word. sticks it on. there
    n_ = lambda x, h, z=0, o=.5, q=1., pit=0: P_(z, q=q, r=(0, pit, 30), o=o, e=(.04, .04), hl=(-.56, -.34, -.40), hr=(x, -.80, h), **FT); return 40, {0: n_(.4, -.2, o=1.2), 8: n_(.5, .8, .12, 1.3, 1.05, -8), 12: n_(.46, .62, -.05, .6, .95, 6), 18: n_(.52, .66, .02, .5), 26: n_(.6, -.3, 0, .42, 1., -6), 40: n_(.6, -.32, 0, .42, 1., -8)}, rec("peek", lambda f: ss_(f, 18, 24))
def clamb():  # up a very large shin
    n_ = lambda a, z: P_(z, r=(5 * a, 8, 180), o=1.2, hl=(-.50, -.55, 1.02 if a > 0 else .10), hr=(.50, -.55, .10 if a > 0 else 1.02), fl=(.24, -.15), fr=(-.24, -.15), flz=.55 if a > 0 else .12, frz=.12 if a > 0 else .55); return 12, {0: n_(1, .05), 3: n_(1, .16), 6: n_(-1, .05), 9: n_(-1, .16), 12: n_(1, .05)}, rec("clamb")
def gauge():  # holds it straight. follows it up. and up. looks at us
    n_ = lambda yaw, pit, o=1.3, e=(0, .02), z=0, q=1.: P_(z, q=q, r=(0, pit, yaw), o=o, e=e, hl=(-.50, -.34, -.38), hr=(.86, -.62, .42), fl=(-.26, 0), fr=(.28, 0)); return 36, {0: n_(20, 6, 1.2, (.04, -.02), -.06, .95), 5: n_(24, 0), 10: n_(26, -20, 1.5, (.05, .08), .04, 1.03), 20: n_(26, -26, 1.6, (.05, .09), .06, 1.04), 25: n_(-4, 0, .1, (0, 0)), 28: n_(-8, 2, 1.6, (-.02, .0)), 36: n_(-8, 2, 1.6, (-.02, .0))}, rec("gauge")
def scratch():  # hm
    n_ = lambda s, o=.9: P_(0, r=(9, -3, -6), o=o, e=(.03, .05), hl=(-.20 + .09 * s, -.40, .86 + .04 * s), hr=(.86, -.62, .42), fl=(-.26, 0), fr=(.28, 0)); return 16, {f: n_((-1) ** (f // 4), .1 if f == 12 else .9) for f in range(0, 17, 4)}, rec("scratch")
def hugb():  # bonk. oh. a banana. mine
    YEL, BRN = toon("ban", (255, 222, 96)), toon("bant", (92, 58, 30)); n, m = 18, 10; V_, F_, M_ = [], [], []
    for a in range(n + 1):
        u = a / n; th = math.radians(-52 + 104 * u); R0 = .74; r = .150 * (math.sin(math.pi * min(1, max(0, .10 + .80 * u))) ** .55) if .05 < u < .95 else .045; cx, cz = R0 * math.sin(th), R0 * (1 - math.cos(th)) - .12
        for b in range(m): ph = 2 * math.pi * b / m; o = r * math.cos(ph); V_.append((cx - o * math.sin(th), r * math.sin(ph), cz + o * math.cos(th)))
    for a in range(n):
        for b in range(m): F_.append((a * m + b, a * m + (b + 1) % m, (a + 1) * m + (b + 1) % m, (a + 1) * m + b)); M_.append(1 if a < 1 or a >= n - 1 else 0)
    F_ += [tuple(range(m))[::-1], tuple(n * m + b for b in range(m))]; M_ += [1, 1]; ban = obj("banana", V_, F_, [YEL, BRN], M_); props.append(ban)
    n_ = lambda hl, hr, z=0, o=1.3, e=(.04, .02), pit=0, q=1., roll=0: P_(z, q=q, r=(roll, pit, 34), o=o, e=e, hl=hl, hr=hr, **FT); A1, B1 = (-.40, -.84, -.12), (.44, -.84, -.12); A2, B2 = (-.20, -.80, .20), (.24, -.80, -.30)
    K_ = {0: n_((-.58, -.40, -.36), (.62, -.40, -.36), -.20, .1, q=.82), 4: n_((-.50, -.60, .0), (.54, -.60, .0), .05, 1.6, (.03, .10), -14, 1.05), 8: n_(A1, B1, 0, 1.6, (.04, .04), -4), 11: n_(A1, B1, -.07, 1.6, (.04, -.05), 9, .95), 18: n_(A1, B1, 0, 1.6, (.04, -.05), 9), 23: n_(A2, B2, .06, .35, (.03, .0), -6, 1.04, 7)}
    for j, f in enumerate(range(27, 41, 4)): K_[f] = n_(A2, B2, .03 * (j % 2), .32, (.03, .0), -4, 1.02 if j % 2 else .98, 7 * (-1) ** (j + 1))
    base = rec("hugb", lambda f: ss_(f, 18, 24)); from mathutils import Quaternion
    def go(f):
        base(f); a, b = hand("l", None), hand("r", None); mid = (a + b) / 2; back = Vector((-mid.x, -mid.y, 0)); back = back.normalized() if back.length > 1e-3 else Vector((0, 1, 0)); X_ = (b - a).normalized(); Z_ = Vector((0, 0, 1)); Z_ = (Z_ - X_ * Z_.dot(X_)).normalized(); q0 = Matrix((X_, Z_.cross(X_), Z_)).transposed().to_quaternion(); X2 = Vector((.16, 0, 1)).normalized(); Z2 = (-back - X2 * (-back).dot(X2)).normalized(); q1 = Matrix((X2, Z2.cross(X2), Z2)).transposed().to_quaternion(); u = ss_(f, 18, 23); q = q0.slerp(q1, u); p = mid + Vector((0, 0, .10)) * (1 - u) + back * .20 * u; ban.matrix_world = Matrix.Translation(p) @ q.to_matrix().to_4x4() @ Matrix.Scale(1.08, 4); ban.hide_render = f < 8
    return 40, K_, go
ALL = dict(hugb=hugb, clamb=clamb, gauge=gauge, scratch=scratch, seen=seen, wave=wave, hang=hang, hush=hush, lol=lol, peek=peek)
_v = _u[_u.index('only = os.environ.get("ONLY")'):]; exec(_v)
