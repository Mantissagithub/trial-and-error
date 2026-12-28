"""july, roku and his own reflection.  blender -b --python-exit-code 1 -P sj/acts.py -- act ..  -> sj/acts/<act>_###.png every 2nd frame
everybody faces right here, scene.py flips the ones in the mirror. sj/hands/<act>.json = where both hands are in the picture"""
import json, os, sys
SJ = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(SJ); __file__ = TOP + "/s6/acts.py"
_w = open(__file__).read(); _w = _w[:_w.index("\nALL = dict(")]; exec(_w); S5 = SJ
from bpy_extras.object_utils import world_to_camera_view as wcv
HN = {}
def rec(name, bl=lambda f: 0):
    def go(f):
        blush(bl(f)); HN[f] = [[round(q.x * 2048, 1), round((1 - q.y) * 1152, 1)] for q in (wcv(sc, co, hand(s, None)) for s in "lr")]; json.dump(HN, open(f"{SJ}/hands/{name}.json", "w"))
    HN.clear(); return go
FT = dict(fl=(-.20, .22), fr=(.24, -.20)); L0 = (-.56, -.40, -.45)
def b_(o=1., hr=(.60, -.45, -.40), hl=L0, z=0, pit=0, roll=0, yaw=44, q=1., e=(.03, .02), **k): return P_(z, q=q, r=(roll, pit, yaw), o=o, e=e, hl=hl, hr=hr, **{**FT, **k})
W1 = lambda j, o=.8, z=0: b_(o, (.42, -1.02, .22 + .09 * (-1) ** j), pit=3, z=z, an=.25)
def write(): return 24, {f: W1(f // 3) for f in range(0, 25, 3)}, rec("write")
def teach():  # copies him like a mirror should. then sees what he wrote
    HL = (-.52, -.80, -.36); K_ = {f: W1(f // 3) for f in range(0, 13, 3)}
    K_.update({15: b_(1.65, (.62, -.50, .05), HL, .05, -7, q=1.04), 20: b_(1.6, (.62, -.50, .05), HL, .02, -5), 24: b_(.55, (.42, -1.02, .20), HL, 0, 8, an=.7), 27: b_(.55, (.42, -1.04, .40), HL, 0, 8, an=.7), 30: b_(.55, (.42, -1.04, .05), HL, 0, 9, an=.7)})
    K_.update({f: b_(.6, (.42, -1.04, .14 + .10 * (-1) ** (f // 3)), HL, 0, 8, an=.3) for f in range(32, 40, 3)}); K_.update({43: b_(.8, hl=HL), 58: b_(.8, hl=HL), 62: b_(1., hl=HL, e=(.0, .09), pit=-6), 66: b_(.45, hl=HL, e=(-.05, .09), pit=-8, roll=-4), 72: b_(.40, hl=HL, e=(-.06, .07), pit=-6, roll=-5)}); return 72, K_, rec("teach")
def pupil():  # writes it, waits, does the next one alone, very proud
    HIP_ = dict(hl=(-.60, -.16, -.36), hr=(.64, -.16, -.36), pl=(-1, 0, .3), pr=(1, 0, .3)); K_ = {f: W1(f // 3) for f in range(0, 13, 3)}
    K_.update({16: b_(1., (.60, -.50, -.30)), 26: b_(1.5, (.62, -.50, -.10), z=.03, pit=-4), 36: b_(1.3, (.62, -.50, -.20)), 40: b_(.5, (.42, -1.0, .05), an=.5)}); K_.update({f: b_(.55, (.42, -1.02, .02 + .09 * (-1) ** (f // 3)), an=.5, pit=4) for f in range(42, 56, 3)})
    K_.update({58: P_(-.12, q=.92, r=(0, 6, 10), o=.6, **HIP_), 62: P_(.12, q=1.07, r=(0, -10, 6), o=.35, e=(0, .05), **HIP_), 67: P_(.0, r=(0, -8, 6), o=.40, e=(0, .05), **HIP_), 72: P_(.03, r=(0, -9, 6), o=.40, e=(0, .05), **HIP_)}); return 72, K_, rec("pupil", lambda f: 1. if f >= 60 else 0)
def rage():  # hates his own sheet, off it goes. then: what, one was right?
    up = lambda s: b_(.45, (.92, -.35, .72 + .05 * s), (-.86, -.35, .72 - .05 * s), .05, -8, 5 * s, 24, 1.03, an=1.); K_ = {0: b_(.9, pit=8, e=(.03, -.02)), 3: b_(.5, pit=10, an=.8), 6: up(1), 8: up(-1), 10: up(1), 13: b_(.4, (.50, -1.04, .10), (-.30, -1.0, .10), 0, 6, an=1.), 16: b_(.4, (.80, .30, .70), (-.40, -.90, .20), .04, -14, yaw=20, q=1.05, an=1.), 19: b_(.4, (.40, -1.05, .30), (-.60, .20, -.10), -.02, 18, yaw=56, an=1.), 23: b_(.4, (.40, -.90, -.10), (-.60, .1, -.20), 0, 10, yaw=56, an=.8)}
    cr = lambda y, o, z=0: P_(z, r=(-3, -6, y), hl=(.22, -.72, -.42), hr=(-.16, -.76, -.34), o=o, e=(-.03, .04), an=.5, **FT); K_.update({28: cr(-26, .25), 34: cr(-26, .25, .03), 38: b_(1.6, (.70, -.45, .10), (-.80, -.40, -.05), .10, -5, yaw=40, q=1.06), 48: b_(1.5, (.66, -.45, 0), (-.76, -.40, -.12), 0, -3, yaw=42)}); return 48, K_, rec("rage")
def catch():
    H2 = lambda h, o, p=0, y=-.86, **k: b_(o, (.44, y, h), (-.34, y, h), pit=p, yaw=34, **k); K_ = {0: b_(1.2, e=(.05, 0)), 10: b_(1.4, e=(.05, .02)), 17: H2(.62, 1.6, -6, z=.08), 20: H2(.34, .5, 4, z=-.12, q=.93), 24: H2(.30, .9), 28: b_(.7, (.30, -1.0, .34), (-.34, -.86, .30), yaw=34, pit=3), 32: b_(.7, (.52, -1.0, .34), (-.34, -.86, .30), yaw=34, pit=3), 35: H2(.36, .5, 2, an=.6), 37: b_(.4, (.60, -.70, -.40), (-.34, -.86, .34), yaw=34, pit=6, an=.8), 42: b_(.8, hl=(-.10, -1.05, .30), yaw=40), 48: b_(.8, hl=(-.10, -1.05, .28), yaw=40)}; return 48, K_, rec("catch")
def lean():  # the one for sums
    K_ = {0: b_(.6), 10: b_(.6), 14: b_(1.3, (.62, -.35, .85), z=.06, q=1.04, yaw=30), 18: b_(1.0, (.62, -.35, .80), yaw=30), 22: b_(.6, (.42, -1.02, .25), pit=8)}; K_.update({f: b_(.6, (.42, -1.04, .16 + .10 * (-1) ** (f // 3)), pit=8, an=.3) for f in range(24, 36, 3)}); K_.update({39: b_(.4, pit=10), 42: b_(.6, pit=-3), 48: b_(.6)}); return 48, K_, rec("lean")
def huff():  # not his job. fine. he did not want to anyway
    c = lambda y, o, e, z=0: P_(z, r=(0, -4, y), hl=(.22, -.72, -.42), hr=(-.16, -.76, -.34), o=o, e=e, an=.4, **FT); return 48, {0: c(20, .7, (.02, 0)), 14: c(24, .8, (.05, 0)), 18: c(30, 1.4, (.05, .02), .04), 23: c(30, .45, (.05, 0)), 27: c(-40, .25, (-.04, .06), .03), 31: c(-44, .22, (-.04, .06)), 48: c(-44, .22, (-.04, .06))}, rec("huff")
def sulk():  # me, me, me. oh
    up = lambda s: P_(.10 * (s > 0), r=(4 * s, -4, 16), hl=(-.56, -.35, -.40), hr=(.60 + .12 * s, -.30, .92), o=1.3, e=(.03, .04)); K_ = {0: up(-1), 4: up(1), 8: up(-1), 12: up(1), 16: up(-1), 20: P_(0, r=(0, -2, 18), hl=(-.56, -.35, -.40), hr=(.62, -.35, .50), o=1.5, e=(.05, 0)), 27: P_(-.16, q=.92, r=(6, 22, 14), hl=(-.46, -.36, -.68), hr=(.50, -.36, -.68), o=.35, e=(0, -.06)), 48: P_(-.20, q=.90, r=(8, 26, 14), hl=(-.46, -.36, -.70), hr=(.50, -.36, -.70), o=.30, e=(0, -.07))}; return 48, K_, rec("sulk")
def nodder():  # writes 54, gets it back, oh. thumbs in the air
    K_ = {f: W1(f // 3) for f in range(0, 13, 3)}; K_.update({16: b_(1., (.60, -.50, -.30)), 25: b_(1.4, (.62, -.50, -.10), pit=-4), 34: b_(1.4, (.62, -.50, -.10), pit=-4), 37: b_(.4, pit=14), 40: b_(1., (.96, -.35, .62), (-.90, -.35, .60), .16, -8, yaw=20, q=1.06), 44: b_(.8, (.92, -.35, .55), (-.86, -.35, .55), -.04, -4, yaw=20, q=.96), 48: b_(.8, (.94, -.35, .60), (-.88, -.35, .58), .02, -6, yaw=20)}); return 48, K_, rec("nodder", lambda f: .9 if f > 38 else 0)
def coder():  # still offended. wait, that one is mine. throws the missing bracket over the heads of everybody
    c = lambda y, o, e, z=0: P_(z, r=(0, -4, y), hl=(.22, -.72, -.42), hr=(-.16, -.76, -.34), o=o, e=e, an=.4, **FT); HP = dict(hl=(-.60, -.16, -.36), hr=(.64, -.16, -.36), pl=(-1, 0, .3), pr=(1, 0, .3))
    return 60, {0: c(-44, .22, (-.04, .06)), 13: c(-44, .22, (-.04, .06)), 16: c(-20, .9, (.05, .02)), 19: b_(1.6, (.70, -.40, .20), (-.70, -.40, .10), .10, -6, yaw=34, q=1.05), 23: b_(.6, (.62, -.60, .0), yaw=40, an=.6), 27: b_(.5, (.80, .30, .80), (-.40, -.90, .20), .06, -14, yaw=16, q=1.05, an=.8), 30: b_(.5, (.40, -1.05, .45), (-.60, .20, -.10), 0, 16, yaw=56, an=.8), 34: b_(.8, (.40, -.95, .05), (-.60, .1, -.20), -.04, 12, yaw=56), 40: b_(.8, yaw=44), 45: P_(.10, q=1.06, r=(0, -9, 14), o=.38, e=(.02, .05), **HP), 49: P_(0, r=(0, -7, 14), o=.42, e=(.02, .05), **HP), 60: P_(.03, r=(0, -8, 14), o=.42, e=(.02, .05), **HP)}, rec("coder")
def rest():  # math did his part. looks up when something flies past
    return 60, {0: b_(.6), 10: b_(.55, z=.03), 20: b_(.6), 28: b_(1.2, e=(-.02, .06), pit=-6, yaw=30), 32: b_(1.7, e=(0, .09), pit=-12, yaw=30, z=-.08, q=.95), 37: b_(1.6, e=(.05, .05), pit=-6, yaw=44), 46: b_(.7, yaw=44), 60: b_(.6, z=.03, yaw=44)}, rec("rest")
def seeker():  # nobody ever asks him. now somebody asks him
    low = P_(-.20, q=.90, r=(8, 26, 14), hl=(-.46, -.36, -.70), hr=(.50, -.36, -.70), o=.30, e=(0, -.07)); jump = lambda z, q: P_(z, q=q, r=(0, -8, 16), hl=(-.86, -.3, .80), hr=(.92, -.3, .80), o=1.6, e=(0, .04), flz=.25 + max(0, z), frz=.25 + max(0, z), fp=20 if z > 0 else 0)
    K_ = {0: low, 11: low, 14: P_(0, r=(0, -2, 16), hl=(-.56, -.35, -.40), hr=(.62, -.35, -.40), o=1.7, e=(.03, .03), q=1.04), 17: jump(-.16, .90), 20: jump(.42, 1.10), 23: jump(-.14, .92)}
    for f in range(25, 38, 2): u = (f - 25) / 8. * 2 * pi; a_ = sin(u); K_[f] = P_(-.04 + .14 * abs(a_), r=(18, 0, 58), o=1.2, an=.2, e=(.03, .01), hl=(-.60, .5 * a_, -.15), hr=(.50, -.80, .62), fl=(.62 * a_, .20), fr=(-.62 * a_, -.20), flz=.25 + .45 * max(0, cos(u)), frz=.25 + .45 * max(0, -cos(u)))
    K_.update({39: b_(.8, (.50, -.75, .75), pit=-10), 42: b_(.5, (.42, -1.05, -.06), pit=14, z=-.05, an=.5), 47: b_(.6, (.42, -1.02, .02), pit=8)}); K_.update({f: jump(*((-.12, .93) if j % 2 else (.34, 1.08))) for j, f in enumerate((51, 55, 59, 63))}); K_[70] = P_(0, r=(0, -8, 16), hl=(-.82, -.3, .62), hr=(.88, -.3, .62), o=.9); return 70, K_, rec("seeker", lambda f: 1. if f >= 50 else 0)
def pushed():  # something ran through his mirror
    return 70, {0: b_(.6, yaw=44), 22: b_(.6, yaw=44), 26: b_(1.4, yaw=-10, e=(-.05, .02)), 31: b_(1.7, (.90, -.30, .50), (-.86, -.30, .50), .10, -10, 12, 0, 1.05), 36: b_(1.5, (.80, -.35, .10), (-.76, -.35, .10), -.06, 2, -8, 20, .95), 44: b_(1.2, yaw=34), 54: b_(.45, yaw=34, pit=4), 70: b_(.45, yaw=34, pit=2)}, rec("pushed")
def looker():  # code watches him go by, claps in the end
    cl = lambda w: b_(.7, (.12 + w, -.92, .02), (-.02 - w, -.92, .02), yaw=26); K_ = {0: b_(.45, yaw=14), 20: b_(.6, yaw=-24, e=(-.05, 0)), 24: b_(1.5, yaw=-24, e=(-.05, .02), z=.04), 30: b_(1.6, yaw=20, q=.95, z=-.06), 34: b_(1.4, yaw=48, e=(.05, .02)), 46: b_(1.1, yaw=48, e=(.05, .02))}; K_.update({f: cl(.22 if j % 2 == 0 else 0) for j, f in enumerate(range(50, 71, 3))}); K_[70] = cl(.1); return 70, K_, rec("looker")
ALL = dict(seeker=seeker, pushed=pushed, looker=looker, coder=coder, rest=rest, write=write, teach=teach, pupil=pupil, rage=rage, catch=catch, lean=lean, huff=huff, sulk=sulk, nodder=nodder)
_v = _u[_u.index('only = os.environ.get("ONLY")'):]; exec(_v)
