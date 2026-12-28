"""roku finds the replies.  blender -b --python-exit-code 1 -P s6/acts.py -- act ..  -> s6/acts/<act>_###.png every 2nd frame
same puppet and jokes kit as s5/acts.py, plus a phone and a blush (pure magenta here, post.py turns it into a soft pink)"""
import os, sys
S6 = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(S6); __file__ = TOP + "/s5/acts.py"
_u = open(__file__).read(); exec(_u[:_u.index("\nALL = dict(")]); S5 = S6; os.makedirs(S6 + "/acts", exist_ok=True)
BL = toon("blush", (255, 0, 255), glow=True); cheeks = [disc(f"cheek{i}", .052, -D / 2 - .080, BL, uv=False) for i in (0, 1)]
for c_ in cheeks: c_.parent = root
def blush(k):  # sits under the eyes and follows them
    for i, (c_, e_) in enumerate(zip(cheeks, eyes)): t = e_.matrix_basis.translation; c_.matrix_basis = Matrix.Translation(Vector((t.x + (-.045 if i == 0 else .045), 0, t.z - .088))) @ Matrix.Diagonal((1.15 * max(k, .001), 1, .55 * max(k, .001), 1)); c_.hide_render = k < .05
GLASS = toon("glass", (222, 236, 244), glow=True); CASE = toon("case", (58, 54, 66)); PH, PW, PT = 1.75, .86, .10
def phone():  # origin in the middle of the bottom edge, stands along z, screen looks to -y
    a = box("phone", PW, PT, 0, PH, CASE, bevel=.03); g_ = box("glass", PW * .88, .012, .07, PH - .07, GLASS); g_.parent = a; g_.location = (0, -PT / 2 - .004, 0); l_ = box("cam", .24, .04, PH - .42, PH - .12, DARKP); l_.parent = a; l_.location = (-.22, PT / 2 + .02, 0); props.extend([a, g_, l_]); return a
CANB, SILV = toon("canb", (34, 31, 40)), toon("silv", (196, 194, 206))
def mug(x):  # something for the phone to lean on: an empty energy drink can
    r0 = .30; m_ = lathe("can", [(r0 - .04, 0), (r0, .05), (r0, 1.66), (r0 - .05, 1.76)], CANB, 32); at(m_, Vector((x, -.30, .02))); t_ = lathe("canr", [(r0 - .05, 1.75), (r0 - .02, 1.78), (r0 - .02, 1.82), (r0 - .07, 1.80)], SILV, 32); at(t_, Vector((x, -.30, .02))); b_ = lathe("canb2", [(r0 - .05, -.01), (r0 + .004, .03), (r0 + .004, .07)], SILV, 32); at(b_, Vector((x, -.30, .02)))
    for q, (dx, z0, z1) in enumerate(((-.13, .62, 1.30), (0, .48, 1.34), (.13, .66, 1.28))): c_ = obj(f"claw{q}", *prism([(dx - .035, z1), (dx + .04, z1 - .03), (dx + .025, (z0 + z1) / 2), (dx + .035, (z0 + z1) / 2 - .06), (dx + .005, z0), (dx - .03, (z0 + z1) / 2)], -r0 - .012, -r0 + .03), [LIM2]); c_.location = (x, -.30, .02); props.append(c_)
    return m_
def put(o_, M_): o_.matrix_world = M_
R_ = lambda a, ax: Matrix.Rotation(math.radians(a), 4, ax); T_ = lambda *v: Matrix.Translation(Vector(v)); lerp = np_interp
sitting = lambda roll, pit, o, z=0, e=(0, 0), q=1., yaw=-14: P_(-.98 + z, q=q, r=(roll, pit, yaw), hl=(-.78, -.15, -.52), hr=(.84, -.15, -.52), o=o, e=e, fl=(-.45, -1.05), fr=(.55, -1.05), flz=.27, frz=.27, fp=-28, pl=(-1, .3, .2), pr=(1, .3, .2))
def find():  # asleep, buzz, awake, tips the phone up. it was face down, so the light comes out on his side
    ph = phone(); X0 = .62; mug(X0 + PH + .62); near = lambda f: X0 + PH - PH * cos(math.radians(lerp(f, [0, 34, 46, 60], [0, 0, 98, 98]))); top = lambda f: .08 + PH * sin(math.radians(lerp(f, [0, 34, 46, 60], [0, 0, 98, 98])))
    g_ = lambda f, z, o, q=1.: P_(z, x=lerp(f, [34, 46], [0, .95]), q=q, r=(8 if f < 40 else 14, 0, 50), hl=(near(f) - .05, -.55, top(f) + .02), hr=(near(f) - .02, -.10, top(f) + .02), w=("hl", "hr"), o=o, e=(.03, 0), fl=(lerp(f, [34, 46], [0, .95]) - .1, .2), fr=(lerp(f, [34, 46], [0, .95]) + .1, -.2))
    K_ = {0: sitting(-14, 18, .13, -.05, q=.97), 8: sitting(-17, 22, .13, -.05, q=.96), 13: sitting(-17, 22, .13, -.05, q=.96), 15: sitting(4, -8, 1.45, .16, q=1.10, yaw=20), 19: sitting(0, 0, 1.35, 0, yaw=34), 26: P_(0, r=(2, 6, 48), o=1.3, e=(.04, -.03), hl=(-.5, -.5, -.1), hr=(.55, -.5, -.1)), 34: g_(34, -.42, .8, .92), 37: g_(37, -.36, .35), 42: g_(42, -.10, .35), 46: g_(46, 0, 1.0, 1.05), 60: g_(46, 0, 1.1)}
    def go(f):
        an = lerp(f, [0, 34, 46, 60], [0, 0, 98, 98]); jig = .022 * (-1) ** (f // 2) if f in range(8, 20) else 0; put(ph, T_(X0 + PH + jig, -.32, .06) @ R_(an, "Y") @ R_(-90, "Y") @ R_(-90, "Z")); blush(0)
    return 60, K_, go
STAND = (T_(1.62, -.32, .02) @ R_(9, "Y") @ R_(-68, "Z"))  # leaning a little, we see a slice of the screen
def reading(K_, n, bl):
    def make():
        ph = phone(); mug(2.30)
        def go(f): put(ph, STAND); blush(bl(f))
        return n, K_, go
    return make
foot_ = dict(fl=(-.25, .15), fr=(.22, -.2))
r_ = lambda z, o, hl, hr, roll=0, yaw=30, q=1., **k: P_(z, q=q, r=(roll, 0, yaw), hl=hl, hr=hr, o=o, e=(.045, .02), **{**foot_, **k})
read = reading({0: r_(0, 1.0, (-.5, -.5, -.3), (.55, -.5, -.3)), 6: r_(.03, 1.15, (-.5, -.5, -.3), (.55, -.5, -.3), 3), 12: r_(0, 1.0, (-.5, -.5, -.3), (.55, -.5, -.3), 5), 15: r_(0, .1, (-.5, -.5, -.3), (.55, -.5, -.3), 5), 18: r_(0, 1.1, (-.5, -.5, -.3), (.55, -.5, -.3), 5), 24: r_(0, 1.0, (-.5, -.5, -.3), (.55, -.5, -.3))}, 24, lambda f: 0)
tw = lambda a, z, o=.42: r_(z, o, (-.10, -.84, -.56 + .05 * a), (.12, -.84, -.56 - .05 * a), 5 * a, 14, fr=(.18 + .05 * a, -.42), frz=.25)
shy = reading({0: tw(-1, 0), 6: tw(0, .03), 12: tw(1, 0), 18: tw(0, .03), 24: tw(-1, 0)}, 24, lambda f: 1.)
cv = lambda up, o, roll, yaw=12: r_(0 if up else -.05, o, (-.17, -.84, .02 - .50 * (1 - up)), (.19, -.84, .02 - .50 * (1 - up)), roll, yaw)
cover = reading({0: cv(1, .9, 0), 8: cv(1, .9, -4), 14: cv(1, .9, 4), 18: cv(.1, .9, 6, 22), 26: cv(.1, 1.1, 6, 22), 30: cv(1, .3, 0), 36: cv(1, .9, 0)}, 36, lambda f: 1.15)
stop = reading({0: r_(0, 1.55, (-.5, -.5, -.3), (.55, -.5, -.3)), 2: r_(0, 1.55, (-.5, -.5, -.3), (.55, -.5, -.3))}, 2, lambda f: 0)
def hype():  # it reaches him. jumps, runs on the spot, then grabs the phone and lifts it
    ph = phone(); mug(2.30); K_ = {0: r_(0, 1.55, (-.5, -.5, -.3), (.55, -.5, -.3)), 3: r_(-.30, 1.5, (-.6, -.3, -.5), (.65, -.3, -.5), q=.84, yaw=10)}; arms = dict(hl=(-.86, -.3, .62), hr=(.92, -.3, .62))
    for f, z, a in ((7, .85, 1), (10, .80, -1), (13, -.15, 1), (16, .50, -1), (19, -.10, 1)): K_[f] = P_(z, q=1.14 if z > .3 else .9, r=(6 * a, -6, 10 * a), o=1.5, fl=(-.5, 0), fr=(.5, 0), flz=.25 + max(0, z) + .1 * a, frz=.25 + max(0, z) - .1 * a, fp=25 if z > .3 else 0, **arms)
    grab = dict(w=("hl", "hr")); K_[23] = P_(-.40, x=.35, q=.92, r=(10, 6, 34), hl=(1.35, -.62, .55), hr=(1.70, -.05, .55), o=.9, an=.6, fl=(.0, .2), fr=(.45, -.2), **grab); K_[25] = {**K_[23]}; up = lambda z, a: P_(z, x=.35, q=1.02, r=(5 * a, -4, 30), hl=(-.52, -.12, .78), hr=(.58, -.12, .78), o=1.45, fl=(-.05, .2), fr=(.75, -.2)); K_[31] = up(.06, 1); K_[33] = up(-.06, -1); K_[36] = up(0, 1)
    def go(f):
        blush(min(1.2, max(0, (f - 3) / 4.)))
        if f <= 24: put(ph, STAND)
        else: m = (hand("l", 0) + hand("r", 0)) / 2 + Vector((0, 0, .16)); u = min(1, (f - 24) / 6.); put(ph, T_(*(Vector((1.62, -.32, .02)).lerp(m, u))) @ R_(9 - 99 * u, "Y") @ R_(-68 * (1 - u) - 90 * u, "Z") @ T_(0, 0, -PH / 2 * u))
    return 38, K_, go
def carry():  # full speed, phone over his head like a stretcher
    ph = phone(); K_ = walk(12, 12, 58, .62, .46, .16, lambda a: ((-.50, -.10, .78 + .05 * a), (.56, -.10, .78 - .05 * a)), o=1.4, e=(.03, .03))
    def go(f): blush(1.1); a = sin(f / 12 * 2 * pi); m = (hand("l", 0) + hand("r", 0)) / 2 + Vector((0, 0, .15 + .05 * abs(a))); put(ph, T_(*m) @ R_(90 + 6 * a, "Y") @ R_(-90, "Z") @ T_(0, 0, -PH / 2))
    return 12, K_, go
def trip():  # face first into the sheet. the phone stays up
    ph = phone(); fl = lambda z, roll, x, o, k, y=58: P_(z, x=x, q=.94, r=(roll, 0, y), hl=(x + .62 * k, -.34, 1.55 + .25 * (1 - k)), hr=(x + .66 * k, .10, 1.55 + .25 * (1 - k)), w=("hl", "hr"), o=o, fl=(x - .6 - .5 * k, .2), fr=(x - .3 - .7 * k, -.2), flz=.3 + .35 * k, frz=.3 + .9 * k, fp=30 * k)
    K_ = {0: fl(-.05, 14, 0, 1.4, .0, 112), 4: fl(-.25, 34, .25, 1.6, .4, 74), 8: fl(-1.10, 76, .55, .1, 1), 10: fl(-1.02, 72, .58, .1, 1), 12: fl(-1.12, 78, .6, .1, 1), 24: fl(-1.12, 78, .6, .1, 1)}
    def go(f): blush(1.); m = (hand("l", 0) + hand("r", 0)) / 2 + Vector((0, 0, .17)); wob = 5 * math.exp(-max(0, f - 8) / 5.) * sin(f * 1.3) if f > 6 else 0; put(ph, T_(*m) @ R_(90 + wob, "Y") @ R_(-90, "Z") @ T_(0, 0, -PH / 2))
    return 24, K_, go
def show():  # holds it up for him, looks round the side, then one polite puff from the fan
    ph = phone(); b_ = lambda z, roll, o, e=(.04, .0), q=1., x=0: P_(z, x=x, q=q, r=(roll, 0, 40), hl=(-.48, -.55, -.30), hr=(.93, -.24, 1.30), w=("hr",), o=o, e=e, fl=(-.3, .2), fr=(.2, -.2))
    K_ = {0: b_(0, 0, 1.3), 4: b_(.06, 2, 1.4), 8: b_(0, 4, 1.3), 12: b_(.06, 2, 1.4), 16: b_(0, 4, 1.3), 21: b_(.06, -14, .35, q=1.06, x=-.15), 24: b_(.06, -15, .3, q=1.07, x=-.15), 27: b_(-.06, 15, 1.2, q=.95, x=.12), 32: b_(-.04, 12, 1.2, q=.97, x=.12), 40: b_(0, 3, 1.4), 48: b_(.04, 3, 1.4)}
    def go(f): blush(1.); put(ph, T_(1.30, -.30, .02) @ R_(-6, "Y") @ R_(62, "Z"))
    return 48, K_, go
def faint():  # hands on the cheeks, sway, then straight over backwards
    ck = lambda roll, o, z=0: P_(z, r=(roll, -6, 18), hl=(-.40, -.72, -.34), hr=(.43, -.72, -.34), o=o, e=(0, .05)); K_ = {0: ck(-5, .5), 6: ck(5, .45, .03), 12: ck(-5, .4), 18: ck(6, .35, .03), 22: ck(4, .12), 24: ck(2, .12)}
    return 24, K_, lambda f: blush(1.35)
def flat():  # only the phone, lying on the sheet, screen up
    ph = phone(); return 2, {0: P_(0, x=60, fl=(59.5, 0), fr=(60.5, 0))}, lambda f: (blush(0), put(ph, T_(PH / 2, 0, .06) @ R_(6, 'X') @ R_(-90, 'Y') @ R_(90, 'Z')))
# ---- seen from behind: the camera sits at his back, he works into the picture
def back():  # a real backplate: vents, screws, a yellow stripe, the lime power line
    y0 = D / 2 + .012; o = []
    for q in range(5): b_ = box(f"slat{q}", .46, .03, -.16 + .085 * q, -.115 + .085 * q, GREY2); b_.location = (-.10, y0, 0); o.append(b_)
    o.append(obj("bstripe", *prism([(.22, -.33), (.30, -.33), (.47, .10), (.47, .28)], y0, y0 + .02), [toon("bstripe", (214, 164, 52))])); l_ = box("bline", .62, .03, -.285, -.255, LIM2); l_.location = (-.08, y0, 0); o.append(l_); chip = box("chip", .20, .03, .30, .42, DARKP, bevel=.01); chip.location = (-.23, y0, 0); o.append(chip)
    for x in (-.42, .42):
        for z in (-.32, .44): c_ = ball(f"scr{x}{z}", .030, DARKP); c_.location = (x, y0, z); o.append(c_)
    [worn(q) for q in o]
def away(yaw): a = math.radians(yaw); return sin(a), -cos(a)
def bwalk(n, yaw, lean, step, lift, bob, hands, per=12., **k):
    dx, dy = away(yaw); K_ = {}
    for f in range(0, n + 1, max(1, int(per / 4))): u = f / per * 2 * pi; a = sin(u); hl, hr = hands(a); K_[f] = P_(-.06 + bob * abs(a), q=.98 + .03 * abs(a), r=(4 * a, lean, yaw), hl=hl, hr=hr, fl=(step * a * dx + .24 * dy, step * a * dy - .24 * dx), fr=(-step * a * dx - .24 * dy, -step * a * dy + .24 * dx), flz=.25 + lift * max(0, cos(u)), frz=.25 + lift * max(0, -cos(u)), **k)
    return K_
def sneak(): back(); return 24, bwalk(24, 142, 6, .42, .42, .10, lambda a: ((-.50, -.66, .10 + .12 * a), (.54, -.66, .10 - .12 * a)), per=24., o=1.25), lambda f: blush(0)
def leap():  # arms first, into the light
    back(); b_ = lambda a: P_(.55, q=1.10, r=(8 * a, -10, 168), hl=(-.56, -.30, .84), hr=(.60, -.30, .84), fl=(.45, -.10), fr=(-.45, .10), flz=.90 + .25 * a, frz=.90 - .25 * a, fp=30, o=1.5); return 12, {0: b_(0), 3: b_(1), 6: b_(0), 9: b_(-1), 12: b_(0)}, lambda f: blush(0)
def bcarry():
    back(); ph = phone(); K_ = bwalk(12, 128, 10, .60, .46, .16, lambda a: ((-.50, -.10, .78 + .05 * a), (.56, -.10, .78 - .05 * a)), o=1.4)
    def go(f): blush(1.1); a = sin(f / 12 * 2 * pi); m = (hand("l", 0) + hand("r", 0)) / 2 + Vector((0, 0, .15 + .05 * abs(a))); put(ph, T_(*m) @ R_(38, "Z") @ R_(90 + 6 * a, "Y") @ R_(-90, "Z") @ T_(0, 0, -PH / 2))
    return 12, K_, go
def bshow():  # holds it up for the sleeper, on his toes. leans back, one puff, then hops with joy
    back(); ph = phone(); Y = 146; dx, dy = away(Y); turn = lambda f: lerp(f, [0, 8, 48], [66, 146, 146]); b_ = lambda z, pit, roll=0, q=1., y=146: P_(z, q=q, r=(roll, pit, y), hl=(-.40, -.40, .74), hr=(.44, -.40, .74), o=1.3, fl=(.44 * dy, -.44 * dx), fr=(-.44 * dy, .44 * dx), flz=.25 + max(0, z - .02), frz=.25 + max(0, z - .02), fp=14 if z > .03 else 0)
    K_ = {0: b_(-.40, 14, q=.86, y=66), 4: b_(-.10, 6, q=.96, y=106), 8: b_(.08, -4, q=1.05), 12: b_(0, 0, 3), 15: b_(.04, 0, -3), 20: b_(.05, -16, q=1.07), 24: b_(.05, -18, q=1.08), 27: b_(-.08, 14, q=.93), 32: b_(-.04, 10, q=.97), 37: b_(0, 0), 41: b_(.24, -4, 4, 1.06), 45: b_(-.08, 2, 0, .93), 48: b_(.03, 0)}
    def go(f): blush(1.); m = (hand("l", 0) + hand("r", 0)) / 2 + Vector((dx * .10, dy * .10, .30)); put(ph, T_(*m) @ R_(turn(f), "Z") @ R_(-7, "X") @ T_(0, 0, -PH / 2))
    return 48, K_, go
def gaze():  # sits on the lid, legs over the edge, phone beside him like a surfboard, looks up at the same ceiling
    ph = phone(); K_ = {}
    for f in range(0, 49, 6): a = sin(f / 48 * 2 * pi); b = sin(f / 24 * 2 * pi); K_[f] = P_(-1.0 + .015 * a, r=(2 * a, -15, -24), hl=(-.74, -.16, -.50), hr=(1.06, .54, .36), o=.95, e=(-.02, .085), fl=(-.42, -.80 - .10 * b), fr=(.34, -.90 + .10 * b), flz=-.50 + .10 * b, frz=-.50 - .10 * b, fp=-20, pl=(-1, .3, .2), pr=(1, .3, .2))
    def go(f): blush(1.); put(ph, T_(1.42, -.46, -.06) @ R_(4, "Y") @ R_(-24, "Z"))
    return 48, K_, go
def belly():  # he is up. what is that. poke. poke, and it throws him back. looks at us, then shows what he has got
    f_ = dict(fl=(-.28, .15), fr=(.20, -.2)); up = (.045, .07); rest = dict(hl=(-.5, -.5, -.3), hr=(.58, -.45, -.3)); st = lambda z, o, e=(.045, .0), roll=0, yaw=46, q=1., **k: P_(z, q=q, r=(roll, 0, yaw), o=o, e=e, **{**f_, **rest, **k})
    pk = lambda x, hx, o, roll, q=1.: P_(0, x=x, q=q, r=(roll, 0, 46), hl=(-.5, -.5, -.3), hr=(hx, -.30, 2.02), w=("hr",), o=o, e=(.05, .0), fl=(-.28, .15), fr=(.24, -.2))
    K_ = {0: st(0, 1.1, up), 8: st(.02, 1.2, up), 13: st(0, 1.35, (.05, -.01), 6), 17: st(-.04, 1.2, (.05, -.01), 2, hr=(.35, -.35, .1), q=.97), 20: pk(.12, 1.32, 1.2, 10), 22: pk(.12, 1.52, 1.3, 12), 26: pk(.02, .80, 1.45, 4), 32: st(-.03, .7, (.05, -.01), 2, hr=(.30, -.30, .1), q=.96), 35: pk(.20, 1.34, .8, 14), 40: pk(.26, 1.52, .55, 18, .98)}
    K_.update({43: P_(.16, x=-.18, q=1.10, r=(-16, 0, 40), hl=(-.86, -.3, .45), hr=(.92, -.3, .5), o=1.55, e=(.04, .02), fl=(-.45, 0), fr=(.10, -.1), flz=.42, frz=.55), 47: P_(-.18, x=-.20, q=.88, r=(-6, 0, 36), hl=(-.75, -.4, -.1), hr=(.8, -.4, -.1), o=1.4, e=(.04, .02), fl=(-.48, .1), fr=(.05, -.15)), 51: st(0, 1.3, x=-.20, fl=(-.48, .1), fr=(.05, -.15)), 55: st(0, .42, (0, 0), 0, 2, x=-.20, fl=(-.55, .05), fr=(.12, -.1)), 67: st(0, .42, (0, 0), 0, 2, x=-.20, fl=(-.55, .05), fr=(.12, -.1))})
    k2 = dict(x=-.20, fl=(-.48, .1), fr=(.05, -.15)); K_.update({71: st(0, 1.0, up, -3, **k2), 78: st(.01, 1.0, up, -3, **k2)})
    fx = lambda z, a, o=.5, q=1., u=1.: {**P_(z, q=q, r=(3 * a, 0, 8), hl=(-.90, -.30, -.12 + .20 * u), hr=(.62, -.55, -.34), pl=(-1, -.1, -.9), o=o, e=(-.045, .03), fl=(-.62, .05), fr=(.20, -.05)), "c": (-.20, hipz + z)}
    K_.update({82: fx(0, 0, 1.0, u=0), 86: fx(-.10, -1, .6, .94, .2), 90: fx(.06, 1, .35, 1.07), 94: fx(0, 0, .30), 102: fx(.02, 1, .30, 1.02), 106: fx(.02, -1, 1.2, 1.02), 112: fx(0, 0, .32), 120: fx(0, 0, .32)}); m_ = ball("muscle", .185, DARKP); props.append(m_)
    def go(f):
        blush(min(1., max(0., (f - 88) / 8.))); u = lerp(f, [0, 90, 94, 98, 120], [0, 0, 1.25, 1., 1.]) if f > 90 else 0; u += .10 * sin(f * 1.6) if f > 98 else 0
        at(m_, AL.a[0].matrix_world @ Vector((0, 0, .21)) + Vector((-.02, -.08, .13 * u)), (0, 0, 0), max(.02, u) * 1.1); m_.hide_render = u < .05
    return 120, K_, go
def sideeye():  # four nights. he only looks. the body never turns, the eyes do
    b_ = lambda o, ex, z=0, roll=0, yaw=16, **k: P_(z, r=(roll, 0, yaw), o=o, e=(ex, .012), **{**dict(hl=(-.60, -.40, -.42), hr=(.64, -.38, -.42), fl=(-.40, .05), fr=(.40, -.05)), **k}); hips_ = dict(hl=(-.50, -.42, -.46), hr=(.52, -.42, -.46), pl=(-1, .2, .1), pr=(1, .2, .1)); arms = dict(hl=(.20, -.78, -.50), hr=(-.20, -.90, -.44), pl=(-1, -.2, -.8), pr=(1, -.2, -.8)); L = -.052
    K_ = {0: b_(.95, .0), 7: b_(.95, .0), 10: b_(.60, L), 23: b_(.60, L), 24: b_(.52, L, 0, 4, 20, **hips_), 35: b_(.52, L, .015, 4, 20, **hips_), 47: b_(.52, L, 0, 4, 20, **hips_), 48: b_(.46, L, 0, 0, 24, **arms), 57: b_(.46, L, .015, 0, 24, **arms), 59: b_(.06, L, 0, 0, 24, **arms), 62: b_(.40, L, 0, 0, 24, **arms), 71: b_(.40, L, 0, 0, 24, **arms), 72: b_(.36, L, 0, 5, 24, **arms), 82: b_(.36, L, 0, 5, 24, **arms), 85: b_(.42, .0, 0, 0, 4, **arms), 96: b_(.42, .0, 0, 0, 4, **arms)}
    return 96, K_, lambda f: blush(0)
def watch():  # on the plastic chair by the net. left, right, left. ducks under the smash. then he looks at us
    b_ = lambda yaw, o=1.1, z=0, up=0., q=1., roll=0, **k: P_(z, q=q, r=(roll, 0, yaw), o=o, e=(.03 if yaw > 5 else -.03 if yaw < -5 else 0, up), **{**dict(hl=(-.58, -.42, -.40), hr=(.62, -.40, -.40), fl=(-.30, .05), fr=(.30, -.05)), **k})
    K_ = {0: b_(-38), 8: b_(-38, 1.2), 14: b_(20, 1.2, up=.05), 23: b_(40, 1.1, up=.03), 24: b_(40, 1.1), 27: b_(40, 1.1), 32: b_(-40, 1.3, up=-.01), 35: b_(-40, 1.3), 42: b_(38, 1.2, up=.04), 47: b_(42, 1.1, up=.02),
          48: b_(-30, 1.1, up=.06), 57: b_(-34, 1.45, up=.07, roll=4), 60: b_(-20, 1.5, -.62, q=.78, hl=(-.36, -.70, .52), hr=(.38, -.70, .52)), 66: b_(-20, .1, -.62, q=.80, hl=(-.36, -.70, .52), hr=(.38, -.70, .52)), 71: b_(-26, 1.2, -.40, q=.9, hl=(-.36, -.70, .40), hr=(.38, -.70, .40)),
          72: b_(-36, .55), 84: b_(-36, .50), 88: b_(0, .42), 96: b_(0, .42)}
    return 96, K_, lambda f: blush(0)
def can(): mug(2.30); return 2, {0: P_(0, x=60, fl=(59.5, 0), fr=(60.5, 0))}, lambda f: blush(0)
ALL = dict(watch=watch, sideeye=sideeye, belly=belly, can=can, gaze=gaze, sneak=sneak, leap=leap, bcarry=bcarry, bshow=bshow, flat=flat, find=find, read=read, shy=shy, cover=cover, stop=stop, hype=hype, carry=carry, trip=trip, show=show, faint=faint)
_v = _u[_u.index('only = os.environ.get("ONLY")'):]; exec(_v)
