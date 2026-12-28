"""scene 6, july: they replied.  python3 s6/scene.py a b c ..   (frames in s6/raw, colour, blush and bars come later in post.py)
roku reads the replies first, then runs the phone to the bed. every post is a real capture, only cropped"""
import importlib.util, os, sys
S6 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(S6); _s = importlib.util.spec_from_file_location("duel", A + "/s5/scene.py"); D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
M, W, H, ss, view, xx, yy, VIG, math, plane, dust, lens, np, cv2, puff, spring = [getattr(D, n) for n in "M W H ss view xx yy VIG math plane dust lens np cv2 puff spring".split()]
P6 = A + "/../s06_replied/"; R = S6 + "/raw"; LEN = dict(a=36, b=48, c=144, d=24, e=42, f=36, g=42, h=72, j=84, k=48, l=48)
def save(k, i, f): cv2.imwrite(f"{R}/{k}_{i:03d}.png", (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def rd(n): return cv2.imread(P6 + "final/" + n + ".png")[..., :3].astype(np.float32) / 255
def real(n): return cv2.imread(P6 + "real/" + n + ".png")[..., :3].astype(np.float32) / 255
def roku(f, n, i, x, y, k, rot=0., flip=False, shade=True, lamp=-1):  # lit by the room: warm on the lamp side, night on the other. eyes, cheeks and glass shine by themselves
    if shade: f = f * (1 - .70 * np.exp(-((xx - x) / (330 * k)) ** 2 - ((yy - y) / (38 * k)) ** 2)[..., None])
    u = D.warp(D.act(n, i, "s6"), k, 1024, 1080, x, y, rot, flip); c = u[..., :3]; own = np.clip((c.max(2) - .72) / .12, 0, 1) * ((c[..., 1] - c[..., 0] > .35) | (np.minimum(c[..., 0], c[..., 2]) - c[..., 1] > .30) | (c.min(2) > .72)); w = np.clip(.5 + lamp * (xx - x) / (420 * k), 0, 1)[..., None]; L = np.float32([.60, .50, .47]) * (1 - w) + np.float32([.72, .92, 1.10]) * w
    return D.over(f, np.dstack([c * (L * (1 - own[..., None]) + own[..., None]), u[..., 3:]]))
def cam(f, z, cx, cy): return cv2.warpAffine(f, np.float32([[z, 0, cx - z * cx], [0, z, cy - z * cy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)  # the camera breathes, (cx, cy) stays put
def ez(t): t = min(1., max(0., t)); return t * t * (3 - 2 * t)
def glow(f, x, y, rx, ry, a, col=(1., .93, .86)): return f + (f * 2.2 + .10) * np.exp(-((xx - x) / rx) ** 2 - ((yy - y) / ry) ** 2)[..., None] * np.float32(col) * a  # cool phone light on what is there
POST = dict(yacine=("yacine", 0, 452, [(46, 361, 654, 434)]), avb=("avb", 0, 318, [(46, 220, 602, 288)]), penghui=("penghui", 0, 816, [(46, 220, 782, 290)]), cripo=("cripo", 0, 462, [(46, 220, 808, 290)]), julian=("julian_hd", 0, 1000, [(2020, 366, 2480, 484), (76, 487, 1850, 605)]), name=("julian_hd", 0, 1000, []))
CARD = {}
def card(n, hl=1.):  # the crop, with the words that matter marked in lime from left to right
    if n not in CARD:
        if n == "rishabh": a = real("rishabh_ss")[692:820, 24:596]; a = cv2.resize(a, None, fx=2.6, fy=2.6, interpolation=cv2.INTER_LANCZOS4); CARD[n] = np.clip(cv2.addWeighted(a, 1.5, cv2.GaussianBlur(a, (0, 0), 2.3), -.5, 0) + np.float32([.10, .075, .055]), 0, 1), [(985, 186, 1290, 240), (30, 236, 545, 290)]
        else: s, y0, y1, b = POST[n]; a = real(s); w = 2745 if s == "julian_hd" else 1647; CARD[n] = a[y0:y1, 6:w - 6].copy(), b; q = CARD[n][0]; r_ = int(.036 * w); Y, X = np.mgrid[0:r_, 0:r_]; out = np.hypot(X - r_, Y - r_) > r_ - 6; q[:r_, :r_][out] = q[r_ + 20, 20]; q[:r_, -r_:][out[:, ::-1]] = q[r_ + 20, 20]
        if n == 'name': q[335:] = cv2.GaussianBlur(q[335:], (0, 0), 30)  # there is more, not yet
    a, B = CARD[n]; a = a.copy(); n_ = len(B); tot = sum(b[2] - b[0] for b in B); left = hl * tot
    for x0, y0, x1, y1 in B:
        w = min(left, x1 - x0); left -= w
        if w > 4: t = a[y0:y1, x0 - 6:int(x0 - 6 + w)]; g = t.mean(2, keepdims=True); t[:] = np.float32([.05, .46, .36]) * (1 - g) + np.float32([.93, 1, .98]) * g
    return a
def desk(z=1.18, cx=1060, cy=640, k=1.):  # he is asleep in the bed at the back, out of focus like the rest of the room
    d, r = rd("desk"), rd("room_ng"); m = np.zeros(r.shape[:2], np.float32); cv2.fillPoly(m, [np.int32(np.float32([(778, 262), (800, 232), (840, 224), (872, 236), (880, 268), (915, 312), (958, 336), (958, 420), (690, 420), (700, 340), (735, 288)]) * 2.1333)], 1.); T = np.float32([[.80, 0, 1300 - 1790 * .80], [0, .80, 400 - 600 * .80]]); s = [cv2.GaussianBlur(cv2.warpAffine(q, T, (2048, 1152)), (0, 0), 7) for q in (r * .62, m)]; a = s[1] * (1 - ss(612, 632, np.mgrid[0:1152, 0:2048][0])); return view(d * (1 - a[..., None]) + s[0] * a[..., None], z, cx, cy, px=(960, 560)) * k
def a_():  # everybody sleeps. something buzzes
    r = rd("room_ng")
    for i in range(LEN["a"]):
        t = i / 35.; z = 1.02 + .20 * t * t * (3 - 2 * t); cx, cy = 1080, 560; k = W / 2048 * z; X = lambda x, y: (960 + (x - cx) * k, 520 + (y - cy) * k); f = view(r, z, cx, cy, px=(960, 520)); x, y = X(1010, 640); on = i >= 22
        n = 8 + (i - 22) if on else i // 4; f = roku(f, "find", min(n, 13), x, y, .150 * z)
        if on: f = glow(f, x + 62 * z, y - 4, 60, 16, .9 * (.6 + .4 * ((i // 2) % 2)))
        save("a", i, dust(f, i, 500, 1300, 200, 700, .5) * VIG * ss(-1, 7, i))
def b_():  # awake. what is that light
    d = desk()
    for i in range(LEN["b"]):
        n = 12 + i; u = ss(34, 46, n); f = d * (1 + .0); f = glow(f, 1190, 960, 330, 34, .8 * (1 - u) * (.55 + .45 * ((i // 2) % 2) if n < 22 else .8)); f = roku(f, "find", n, 760, 965, .86); f = glow(f, 760 + 120 * u, 720, 380, 330, .30 * u); f = cam(f, 1 + .09 * ez(i / 47.), 900, 760); save("b", i, dust(f, i, 200, 1300) * VIG)
SEQ = (("yacine", 0, 38, "read", 0), ("avb", 38, 62, "shy", 0), ("penghui", 62, 104, "cover", 0), ("cripo", 104, 144, "shy", 6)); RX, RK, CX, CW = 300, .74, 1372, 985
def stage(i, name, n): f = STAGE.copy(); f = roku(f, name, n, RX, 965, RK); return glow(f, RX + 60, 700, 330, 330, .20)
STAGE = None
def lay(f, n, y, w, a=1., hl=1., x=CX, tilt=0.): return plane(f, card(n, hl), (x, y), w, -.05, .0, tilt, 1, a, 0)
def set_():
    global STAGE; STAGE = M.blur(desk(1.18, 1140, 640), 5) * .50
def c_():  # one by one. he gets shyer with every single one
    set_(); hc = lambda n, w: card(n, 0).shape[0] / card(n, 0).shape[1] * w
    for i in range(LEN["c"]):
        q = [j for j, s in enumerate(SEQ) if s[1] <= i < s[2]][0]; n, s0, s1, act, off = SEQ[q]; t = i - s0; f = stage(i, act, (t + off) % {"read": 24, "shy": 24, "cover": 36}[act]); e = 1 - (1 - min(1, t / 7.)) ** 3
        if q: p = SEQ[q - 1][0]; f = lay(f, p, 470 - 760 * e, CW, 1 - .5 * e, 1., tilt=-.03 * e)
        f = lay(f, n, 470 + 700 * (1 - e) - .25 * t, CW * (1 + .0009 * t), 1.12, ss(5, 14, t)); f = cam(f, 1 + .035 * i / 143., 900, 620); save("c", i, dust(f, i, 100, 1200, k=.4) * VIG)
def d_():  # one more. he reads the name. the fan stops
    set_()
    for i in range(LEN["d"]):
        e = 1 - (1 - min(1, i / 5.)) ** 3; f = stage(i, "read" if i < 7 else "stop", 6 if i < 7 else 0); f = lay(f, "cripo", 470 - 760 * e, CW, 1 - .5 * e) if i < 6 else f; f = lay(f, "name", 440 + 700 * (1 - e), CW * (1.04 + .002 * i), 1.15); save("d", i, f * (1 - .25 * ss(6, 14, i) * (xx > 0)[..., None]) * VIG if 0 else f * VIG)
def e_():  # who that is
    k = 330 / 72.; pg = real("az_page"); y0, y1, x0, x1 = [int(v * k) for v in (128, 372, 78, 548)]; pg = pg[y0:y1, x0:x1].copy(); T = (106.5, 157, 250, 175); N = (338.0, 219.6, 452.5, 234.6)
    for i in range(LEN["e"]):
        p = pg.copy()
        for (a, b, c, d), s in ((T, 5), (N, 13)):
            u = ss(s, s + 8, i); X0, X1, Y0, Y1 = int(a * k) - x0, int((a + (c - a) * u) * k) - x0, int(b * k) - y0, int(d * k) - y0
            if X1 > X0 + 2: p[Y0:Y1, X0:X1] *= np.float32([.18, .95, .74])
        t = ss(0, 41, i); f = np.zeros((H, W, 3), np.float32) + np.float32([.036, .026, .024]); z = 1720 * (1 + .16 * t); f = plane(f, p, (960 - 60 * t, 610 + 40 * t), z, .0, .03, 0, -1, .94, 0); save("e", i, dust(f, i, 0, 1900, k=.4) * ss(-2, 3, i) * VIG)
def f_():  # it reaches him
    d = desk()
    for i in range(LEN["f"]):
        f = roku(d.copy(), "hype", i, 760, 965, .82); f = glow(f, 830, 700, 380, 330, .26 * (1 - ss(24, 30, i))); f = puff(f, 760, 962, i - 12, 1.1) if 12 <= i < 20 else f; f = cam(f, 1.09 - .09 * ez(i / 12.) + .06 * ez((i - 22) / 13.), 860, 700); save("f", i, dust(f, i, 200, 1300) * VIG)
def g_():  # off the desk, over the gap, onto the bed
    r = rd("room_ng"); z = 1.9
    for i in range(LEN["g"]):
        run = max(0, i - 6); u = min(1, run / 15.); j = min(1, max(0, (i - 21) / 27.)); l_ = max(0, i - 60); ax = 985 + 385 * u + 235 * j + 9 * l_; ay = 640 - 14 * u + 78 * j - 560 * j * (1 - j) + (0 if not l_ else -10 * math.exp(-l_ / 2.) * abs(math.sin(l_ * 1.3)))
        cx = min(1505, ax + 130 - 60 * ez(i / 41.)); cy = 560 - 40 * math.sin(math.pi * j) + 70 * ez((i - 34) / 12.); k = W / 2048 * z; X, Y = 960 + (ax - cx) * k, 540 + (ay - cy) * k; f = view(r, z, cx, cy, px=(960, 540)); f = cv2.blur(f, (int(1 + 16 * math.sin(math.pi * j)), 1)) if 0 < j < 1 else f; s = (.165 + .05 * max(j, 0)) * z
        f = glow(f, X, Y - 150, 130, 120, .22); f = roku(f, "carry", (i * 2) % 12 if j in (0, 1) else 4, X, Y, s, rot=(-.16 * math.sin(math.pi * j)), shade=j in (0, 1)); f = puff(f, X - 40, Y, i % 6, .45, 5, i // 6) if 0 < i < 20 else f; save("g", i, dust(f, i, 100, 1200) * VIG)
def flutter(im, i, a):  # the puff goes through his hair
    g = np.exp(-((xx - 1075) / 105) ** 2 - ((yy - 345) / 95) ** 2); dx = -a * (np.sin(yy / 23. + i * 1.9) * .5 + 1.1) * g; dy = .45 * a * np.sin(xx / 31. + i * 2.3) * g; return cv2.remap(im, (xx + dx).astype(np.float32), (yy + dy).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
def behind(f, n, i, x, y, k, rot=0., shade=True): return D.sneak(f, n, i, x, y, k, rot, shade)
def h_():  # we stand behind roku. the phone is the only light he gets
    A_, B_ = [view(rd(n), 1.02, 1024, 576, px=(960, 540)) for n in ("bed_low", "bed_low_b")]; near = np.clip(np.exp(-((xx - 1130) / 620) ** 2 - ((yy - 520) / 420) ** 2) * 1.25, 0, 1)[..., None]
    for i in range(LEN["h"]):
        t = max(0, i - 50); on = ss(30, 43, i); base = B_ if i >= 60 else flutter(A_, i, 30 * math.exp(-t / 5.)) if i >= 50 else A_; f = base * (1 - near * .52 * (1 - on)) * (.97 + .03 * math.sin(i * .9) * on)
        if i < 15: dr = max(0, 1 - i / 6.); f = behind(f, "bcarry", (i * 2) % 12, 250 + 19 * i, 1130 - 5 * i - 760 * dr ** 1.6, .92 - .010 * i, rot=.20 * dr, shade=i >= 5); f = puff(f, 330, 1095, i - 6, 1.5) if 6 <= i < 14 else f
        elif i < 33: s = i - 15; f = roku(f, "trip", min(22, s), 520 + 120 * (1 - math.exp(-s / 5.)), 1062, .78); f = puff(f, 800, 1035, s - 7, 1.4) if 7 <= s < 15 else f
        else: f = glow(f, 800, 480, 260, 240, .16 * on); f = behind(f, "bshow", min(46, i - 33 if i < 47 else 14 + (i - 47) * 2 if i < 54 else i - 26), 610, 1066, .78)
        if 51 <= i < 59: [cv2.ellipse(f, (int(850 + 40 * (t - 1) + 24 * q), int(520 - 74 * q - 16 * t)), (int(50 - 3 * t), 3), -18, 0, 360, (.70, .68, .64), -1, cv2.LINE_AA) for q in range(3)]
        f = cam(f, 1 + .05 * ez(i / 59.), 1050, 560) if i < 60 else cam(f, 1.05 + .12 * ez((i - 60) / 14.), 1250, 300); save("h", i, dust(f, i, 0, 1300) * VIG)
def j_():  # the whole thing, slowly
    bg = M.blur(view(rd("bed_low_b"), 1.1, 1024, 576, px=(960, 540)), 22) * .26
    for i in range(LEN["j"]): t = i / 83.; e = 1 - (1 - min(1, i / 8.)) ** 3; f = plane(bg.copy(), card("julian", ss(16, 44, i)), (960, 540 + 300 * (1 - e)), 1560 * (1 + .045 * t), .0, .0, 0, -1, 1.12 * e, 0); save("j", i, dust(f, i, 0, 1900, k=.4) * VIG)
def k_():  # he hides it. roku turns round to us, and goes
    B_, C_ = [view(rd(n), 1.02, 1024, 576, px=(960, 540)) for n in ("bed_low_b", "bed_low_c")]
    for i in range(LEN["k"]):
        f = (B_ if i < 12 else C_).copy(); f = roku(f, "flat", 0, 900, 962, .62); s = max(0, i - 22); th = min(math.pi / 2, .028 * s * s) if s < 9 else math.pi / 2 - .16 * math.exp(-(s - 9) / 2.) * abs(math.sin((s - 9) * 1.2)); x = 610 + 60 * (th / 1.57)
        f = roku(f, "faint", min(22, i), x, 1066 - 150 * .78 * math.sin(th), .78, rot=-th, shade=th < .2); f = puff(f, 330, 1040, s - 8, 1.5) if 8 <= s < 17 else f; f = cam(f, 1.05 - .05 * ez((i - 6) / 34.), 1230, 380); save("k", i, dust(f, i, 0, 1300) * VIG)
def l_():  # the room again, wide. the phone goes dark by itself, only the rain is left
    r = rd("room_end_ng")
    for i in range(LEN["l"]):
        t = ez(i / 60.); z = 1.42 - .34 * t; cx, cy = min(2040 - 1024 / z, 1400 - 300 * t), 600 - 20 * t; k = W / 2048 * z; X, Y = 960 + (1990 - cx) * k, 540 + (805 - cy) * k; f = view(r, z, cx, cy, px=(960, 540)); f = glow(f, X - 185 * z, Y - 60 * z, 130 * z, 80 * z, .34 * (1 - ss(20, 25, i))); f = f * (1 - .6 * np.exp(-((xx - X + 72 * z) / (85 * z)) ** 2 - ((yy - Y - 8 * z) / (20 * z)) ** 2)[..., None]); f = roku(f, "faint", 22, X, Y - 118 * .15 * z, .15 * z, rot=-math.pi / 2, shade=False); save("l", i, dust(f, i, 200, 1200) * VIG * (1 - ss(34, 46, i)))
if __name__ == "__main__": os.makedirs(R, exist_ok=True); [globals()[q + "_"]() for q in sys.argv[1:]]
