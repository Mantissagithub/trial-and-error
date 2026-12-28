"""scene 6, july: they replied.  python3 s6/scene.py a b c ..   (frames in s6/raw, colour, blush and bars come later in post.py)
roku reads the replies first, then runs the phone to the bed. every post is a real capture, only cropped"""
import importlib.util, json, os, sys
S6 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(S6); _s = importlib.util.spec_from_file_location("duel", A + "/s5/scene.py"); D = importlib.util.module_from_spec(_s); _s.loader.exec_module(D)
M, W, H, ss, view, xx, yy, VIG, math, plane, dust, lens, np, cv2, puff, spring = [getattr(D, n) for n in "M W H ss view xx yy VIG math plane dust lens np cv2 puff spring".split()]
P6 = A + "/../s06_replied/"; TEE = P6 + "tee/final/"; R = S6 + "/raw"; LEN = dict(a=36, b=48, c=180, d=24, e=42, f=36, g=42, h=72, j=168, k=48, l=48, la=96, m=120)
def save(k, i, f): cv2.imwrite(f"{R}/{k}_{i:03d}.png", (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def rd(n): return cv2.imread(TEE + n + ".png")[..., :3].astype(np.float32) / 255
def real(n): return cv2.imread(P6 + "real/" + n + ".png")[..., :3].astype(np.float32) / 255
def roku(f, n, i, x, y, k, rot=0., flip=False, shade=True, lamp=-1):  # lit by the room: warm on the lamp side, night on the other. eyes, cheeks and glass shine by themselves
    if shade: f = f * (1 - .70 * np.exp(-((xx - x) / (330 * k)) ** 2 - ((yy - y) / (38 * k)) ** 2)[..., None])
    u = D.warp(D.act(n, i, "s6"), k, 1024, 1080, x, y, rot, flip); c = u[..., :3]; own = np.clip((c.max(2) - .72) / .12, 0, 1) * ((c[..., 1] - c[..., 0] > .35) | (np.minimum(c[..., 0], c[..., 2]) - c[..., 1] > .30) | (c.min(2) > .72)); w = np.clip(.5 + lamp * (xx - x) / (420 * k), 0, 1)[..., None]; L = np.float32([.60, .50, .47]) * (1 - w) + np.float32([.72, .92, 1.10]) * w
    return D.over(f, np.dstack([c * (L * (1 - own[..., None]) + own[..., None]), u[..., 3:]]))
def cam(f, z, cx, cy): return cv2.warpAffine(f, np.float32([[z, 0, cx - z * cx], [0, z, cy - z * cy]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)  # the camera breathes, (cx, cy) stays put
def ez(t): t = min(1., max(0., t)); return t * t * (3 - 2 * t)
def glow(f, x, y, rx, ry, a, col=(1., .93, .86)): return f + (f * 2.2 + .10) * np.exp(-((xx - x) / rx) ** 2 - ((yy - y) / ry) ** 2)[..., None] * np.float32(col) * a  # cool phone light on what is there
POST = dict(yacine=("yacine", 0, 452, [(46, 361, 654, 434)]), avb=("avb", 0, 318, [(46, 220, 602, 288)]), penghui=("penghui", 0, 816, [(46, 220, 782, 290)]), cripo=("cripo", 0, 462, [(46, 220, 808, 290)]), julian=("julian_hd", 0, 1000, [(2020, 366, 2480, 484), (76, 487, 1850, 605)]), name=("julian_hd", 0, 1000, []))
CARD = {}; MARK = json.load(open(P6 + "real/mail_marks.json"))  # the two mails: his screenshots, wrapped narrower by mails.py
def card(n, hl=1.):  # the crop, with the words that matter marked in lime from left to right
    if n not in CARD:
        if n == "rishabh": a = real("rishabh_ss")[692:820, 24:596]; a = cv2.resize(a, None, fx=2.6, fy=2.6, interpolation=cv2.INTER_LANCZOS4); CARD[n] = np.clip(cv2.addWeighted(a, 1.5, cv2.GaussianBlur(a, (0, 0), 2.3), -.5, 0) + np.float32([.10, .075, .055]), 0, 1), [(985, 186, 1290, 240), (30, 236, 545, 290)]
        elif n.startswith("mail"): CARD[n] = real(n.replace("name", "julian")) * np.float32([.72, .74, .75]), MARK.get(n[5:], [])
        else: s, y0, y1, b = POST[n]; a = real(s); w = 2745 if s == "julian_hd" else 1647; CARD[n] = a[y0:y1, 6:w - 6].copy(), b; q = CARD[n][0]; r_ = int(.036 * w); Y, X = np.mgrid[0:r_, 0:r_]; out = np.hypot(X - r_, Y - r_) > r_ - 6; q[:r_, :r_][out] = q[r_ + 20, 20]; q[:r_, -r_:][out[:, ::-1]] = q[r_ + 20, 20]
        if n == 'mail_name': q = CARD[n][0]; q[300:] = cv2.GaussianBlur(q[300:], (0, 0), 26)  # there is more, not yet
    a, B = CARD[n]; a = a.copy(); n_ = len(B); tot = sum(b[2] - b[0] for b in B); left = hl * tot
    for x0, y0, x1, y1 in B:
        w = min(left, x1 - x0); left -= w
        if w > 4: t = a[y0:y1, x0 - 6:int(x0 - 6 + w)]; g = t.mean(2, keepdims=True); t[:] = t * np.float32([.20, .98, .80]) if n.startswith('mail') else np.float32([.05, .46, .36]) * (1 - g) + np.float32([.93, 1, .98]) * g
    return a
WORK = {}
def desk(i=0, z=1.03, cx=1024, cy=600):  # the desk from down here. he works, out of focus, his hand never quite still
    if "w" not in WORK: w = view(rd("work_low"), 1., 1024, 576, px=(960, 540)); m = (1 - ss(705, 745, yy))[..., None]; WORK["w"] = w * (1 - m) + cv2.GaussianBlur(w, (0, 0), 3.4) * m; WORK["g"] = np.exp(-((xx - 1500) / 95) ** 2 - ((yy - 655) / 45) ** 2)
    j = [0, 4, -2, 5, 1, -3, 3, 0, 5, -1][i // 2 % 10]; f = cv2.remap(WORK["w"], (xx + WORK["g"] * j * .4).astype(np.float32), (yy + WORK["g"] * j).astype(np.float32), cv2.INTER_LINEAR); return cam(f, z, 760, 760)
TYPE = [cv2.imread(f"{TEE}pose_{q}.png").astype(np.float32) / 255 for q in range(7)]; KEY = [0, 2, 5, 1, 3, 0, 4, 2, 6, 5, 1, 0, 3, 4, 2, 5, 0, 6, 1, 3, 2, 0]
def at_work(i): return view(D.C.alive(TYPE[KEY[i // 2 % 22]], i), 1., 1024, 576, px=(960, 540))
def a_():  # he works. something buzzes. he does not hear it
    for i in range(LEN["a"]):
        on = i >= 20; f = at_work(i); x, y = 168, 992; f = roku(f, "find", min(8 + (i - 20) if on else i // 4, 13), x, y, .27)
        if on: f = glow(f, x + 160, y - 2, 110, 16, .9 * (.6 + .4 * ((i // 2) % 2)))
        f = cam(f, 1 + .22 * ez(i / 40.), 150, 960); save("a", i, dust(f, i, 0, 1200, 200, 900, .5) * VIG * ss(-1, 7, i))
BX = 420
def b_():  # awake. what is that light
    for i in range(LEN["b"]):
        n = 12 + i; u = ss(34, 46, n); f = desk(i); f = glow(f, BX + 430, 960, 330, 34, .8 * (1 - u) * (.55 + .45 * ((i // 2) % 2) if n < 22 else .8)); f = roku(f, "find", n, BX, 965, .84); f = glow(f, BX + 120 * u, 720, 380, 330, .22 * u); f = cam(f, 1 + .07 * ez(i / 47.), 620, 800); save("b", i, dust(f, i, 0, 1300) * VIG)
SEQ = (("yacine", 0, 38, "read", 0), ("avb", 38, 62, "shy", 0), ("penghui", 62, 104, "cover", 0), ("mail_cripo", 104, 180, "shy", 6)); RX, RK, CX, CW = 300, .74, 1372, 985
def stage(i, name, n): f = STAGE.copy(); f = roku(f, name, n, RX, 965, RK); return glow(f, RX + 60, 700, 330, 330, .20)
STAGE = None
def lay(f, n, y, w, a=1., hl=1., x=CX, tilt=0.): return plane(f, card(n, hl), (x, y), w, -.05, .0, tilt, 1, a, 0)
def set_():
    global STAGE; STAGE = M.blur(desk(0, 1.10), 5) * .46
def c_():  # one by one. he gets shyer with every single one
    set_(); hc = lambda n, w: card(n, 0).shape[0] / card(n, 0).shape[1] * w
    for i in range(LEN["c"]):
        q = [j for j, s in enumerate(SEQ) if s[1] <= i < s[2]][0]; n, s0, s1, act, off = SEQ[q]; t = i - s0; f = stage(i, act, (t + off) % {"read": 24, "shy": 24, "cover": 36}[act]); e = 1 - (1 - min(1, t / 7.)) ** 3
        if q: p = SEQ[q - 1][0]; f = lay(f, p, 470 - 760 * e, CW, 1 - .5 * e, 1., tilt=-.03 * e)
        B = q == 3; f = lay(f, n, 470 + 700 * (1 - e) - .25 * t, (1040 if B else CW) * (1 + (.0004 if B else .0009) * t), 1.12, x=1290 if B else CX, hl= ss(5, 14, t) if q < 3 else ss(14, 38, t)); f = cam(f, 1 + .035 * i / 179., 900, 620); save("c", i, dust(f, i, 100, 1200, k=.4) * VIG)
def d_():  # one more. he reads the name. the fan stops
    set_()
    for i in range(LEN["d"]):
        e = 1 - (1 - min(1, i / 5.)) ** 3; f = stage(i, "read" if i < 7 else "stop", 6 if i < 7 else 0); f = lay(f, "mail_cripo", 450 - 760 * e, 1071, 1 - .5 * e, x=1290) if i < 6 else f; f = lay(f, "mail_name", 440 + 700 * (1 - e), CW * (1.04 + .002 * i), 1.15); save("d", i, f * (1 - .25 * ss(6, 14, i) * (xx > 0)[..., None]) * VIG if 0 else f * VIG)
def e_():  # who that is
    k = 330 / 72.; pg = real("az_page"); y0, y1, x0, x1 = [int(v * k) for v in (128, 372, 78, 548)]; pg = pg[y0:y1, x0:x1].copy(); T = (106.5, 157, 250, 175); N = (338.0, 219.6, 452.5, 234.6)
    for i in range(LEN["e"]):
        p = pg.copy()
        for (a, b, c, d), s in ((T, 5), (N, 13)):
            u = ss(s, s + 8, i); X0, X1, Y0, Y1 = int(a * k) - x0, int((a + (c - a) * u) * k) - x0, int(b * k) - y0, int(d * k) - y0
            if X1 > X0 + 2: p[Y0:Y1, X0:X1] *= np.float32([.18, .95, .74])
        t = ss(0, 41, i); f = np.zeros((H, W, 3), np.float32) + np.float32([.036, .026, .024]); z = 1720 * (1 + .16 * t); f = plane(f, p, (960 - 60 * t, 610 + 40 * t), z, .0, .03, 0, -1, .94, 0); save("e", i, dust(f, i, 0, 1900, k=.4) * ss(-2, 3, i) * VIG)
def f_():  # it reaches him
    for i in range(LEN["f"]):
        f = roku(desk(i), "hype", i, BX, 965, .82); f = glow(f, BX + 70, 700, 380, 330, .20 * (1 - ss(24, 30, i))); f = puff(f, BX, 962, i - 12, 1.1) if 12 <= i < 20 else f; f = cam(f, 1.07 - .07 * ez(i / 12.) + .05 * ez((i - 22) / 13.), 620, 760); save("f", i, dust(f, i, 0, 1300) * VIG)
def g_():  # the whole length of the desk, then up
    for i in range(LEN["g"]):
        run = max(0, i - 5); u = min(1, run / 25.); j = max(0, (i - 30) / 22.); X = BX + 1000 * u * (.35 + .65 * u) + 330 * j; k = .82 - .20 * u; Y = 965 - 95 * u - 900 * j + 330 * j * j; f = desk(i, 1.03 + .05 * u)
        f = glow(f, X, Y - 420 * k, 260, 240, .10); f = roku(f, "carry", (i * 2) % 12 if j == 0 else 4, X, Y, k, rot=-.10 * min(1, j * 3), shade=j == 0); f = puff(f, X - 90, Y, i % 6, .9, 5, i // 6) if 5 < i < 30 else f; f = puff(f, 1400, 868, i - 30, 1.4) if i >= 30 else f; f = roku(f, 'can', 0, BX, 965, .82); f = cam(f, 1 + .06 * ez(i / 41.), 1500, 640); save("g", i, dust(f, i, 0, 1300) * VIG)
def flutter(im, i, a):  # the puff goes through his hair
    g = np.exp(-((xx - 880) / 150) ** 2 - ((yy - 215) / 130) ** 2); dx = a * (np.sin(yy / 23. + i * 1.9) * .5 + 1.1) * g; dy = .45 * a * np.sin(xx / 31. + i * 2.3) * g; return cv2.remap(im, (xx + dx).astype(np.float32), (yy + dy).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
LX, LY, LK = 1335, 402, .40  # his place on the lid
def h_():  # lands on the lid, nearly goes over, turns round and holds it in front of the screen
    N = view(rd("notice"), 1., 1024, 576, px=(960, 540))
    for i in range(LEN["h"]):
        t = max(0, i - 50); f = N.copy() if i >= 55 else flutter(at_work(min(i, 49)), i, 26 * math.exp(-t / 5.)) if i >= 50 else at_work(i)
        if i < 6: q = i / 6.; f = roku(f, "carry", 4, 1130 + (LX - 1130) * q, 800 + (LY - 800) * q - 170 * q * (1 - q), LK * .92, rot=.12 * (1 - q), shade=False)
        elif i < 27: s = i - 6; w = .26 * math.exp(-s / 9.) * math.sin(s * .75); f = roku(f, "show", 4 + s % 8, LX + 60 * w, LY, LK, rot=w, flip=True, shade=False); f = puff(f, LX, LY, s, .7) if s < 10 else f
        else: on = ss(27, 36, i); f = glow(f, 960, 300, 260, 240, .10 * on); f = roku(f, "show", min(46, i - 27 if i < 46 else 19 + (i - 46) * 2 if i < 54 else i - 20), LX, LY, LK, flip=True, shade=False)
        if 50 <= i < 57: [cv2.ellipse(f, (int(1130 - 34 * t - 20 * q), int(262 - 34 * q)), (int(40 - 3 * t), 3), 6, 0, 360, (.72, .70, .66), -1, cv2.LINE_AA) for q in range(3)]
        f = cam(f, 1.02 + .10 * ez(i / 50.) + .10 * ez((i - 55) / 17.), 1000, 330); save("h", i, dust(f, i, 0, 1000, 200, 900) * VIG)
def j_():  # the whole thing, slowly
    bg = M.blur(view(rd("notice"), 1.1, 1024, 576, px=(960, 540)), 22) * .26
    for i in range(LEN["j"]):  # first his mail, then the day after, in front of everybody
        f = bg.copy(); q = i >= 84; t = i - 84 * q; e = 1 - (1 - min(1, (t + 1) / 8.)) ** 3; f = plane(f, card("mail_julian"), (960, 540 - 900 * e), 1630, .0, .0, 0, -1, 1.12 * (1 - .5 * e), 0) if q and t < 8 else f
        f = plane(f, card("julian" if q else "mail_julian", ss(16, 44, t)), (960, 540 + (700 if q else 300) * (1 - e)), 1560 * (1 + .045 * t / 83.), .0, .0, 0, -1, 1.12 * (1 if q else e), 0); save("j", i, dust(f, i, 0, 1900, k=.4) * VIG)
def whip(N, L_, s):  # the three frames in which he drops back
    d, w = ((150, 91), (70, 45), (22, 15))[s]; g = (1 - ss(860, 1000, xx))[..., None]; r = np.roll(L_, d, 1); r[:, :d] = L_[:, :1]; m = cv2.blur(r, (w, 1)); return L_ * (1 - g) + m * g
def k_():  # he falls back and looks at the ceiling. for once nobody types
    N, L_ = [view(rd(n), 1., 1024, 576, px=(960, 540)) for n in ("notice", "lean")]; n_ = LEN["k"] + LEN["l"]
    for i in range(n_):
        b = i >= 12; s = i - 12; f = (L_ if b else N).copy(); f = f if s not in (0, 1, 2) else whip(N, L_, s); f = f * (1 + .035 * math.sin(i / 9.)) if b else f; f = roku(f, "gaze" if b else "show", (i - 12) % 48 if b else 46, LX + (30 if b else 0), LY + (4 if b else 0), LK, flip=True, shade=False)
        f = cam(f, 1.20 - .02 * i / 12., 1000, 330) if not b else cam(np.roll(f, int(7 * math.exp(-s / 2.5) * math.cos(s * 1.4)), 0), 1.13 - .13 * ez(s / 70.), 560, 300); K, u = ("k", i) if i < LEN["k"] else ("l", i - LEN["k"]); save(K, u, dust(f, i, 0, 1100, 100, 900, .7) * VIG)
def la_():  # four nights, four homely shirts: one growing pile. roku only looks
    v = lambda n: view(cv2.imread(P6 + "mid/" + n + ".png")[..., :3].astype(np.float32) / 255, 1., 1024, 576, px=(960, 540)); E_ = [v(n) for n in ("kurta", "pizza", "fries", "noodles")]; C_ = ((715, 447), (718, 395), (745, 462), (733, 492))
    for i in range(LEN["la"]):
        q, t = divmod(i, 24)
        cx, cy = C_[q]; g = np.exp(-((xx - cx) / 62) ** 2 - ((yy - cy) / 48) ** 2); c = (1 - math.cos(t * 2 * math.pi / 8)) / 2; k = (.07, .03, .07, .06)[q] * c; fx, fy = xx - k * (xx - cx) * g, yy - 5 * (c - .5) * g
        if q == 3: fx = fx + 3.5 * np.sin(yy / 17. - t * 1.5) * np.exp(-((xx - 838) / 26) ** 2 - ((yy - 559) / 62) ** 2)  # slurp
        f = cv2.remap(E_[q], fx.astype(np.float32), fy.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); f = roku(f, "sideeye", i, 1255, 996, .58); f = cam(f, 1 + .012 * math.exp(-t / 2.5) + .003 * t / 6., 800, 480)
        save("la", i, dust(f, i, 0, 1100, 100, 900, .7) * VIG)
def m_():  # he gets up. the shirt was hiding a little something. the arms are still there
    A_ = view(cv2.imread(P6 + "mid/look.png")[..., :3].astype(np.float32) / 255, 1., 1024, 576, px=(960, 588)); g = np.exp(-((xx - 810) / 95) ** 2 - ((yy - 718) / 115) ** 2); col = ss(400, 470, xx) * (1 - ss(930, 1040, xx)) * (yy < 962); n_ = LEN["m"]; W_ = view(cv2.merge([cv2.imread(P6 + "junk/pile_mask.png", 0)] * 3).astype(np.float32) / 255, 1., 1024, 576, px=(960, 588)); W_ = W_ * (yy < 1079)[..., None]; J_ = view(cv2.imread(P6 + "junk/pile.png")[..., :3].astype(np.float32) / 255, 1., 1024, 576, px=(960, 588))
    ring = lambda t, a, d=6., w=1.15: a * math.exp(-t / d) * math.cos(t * w) if t >= 0 else 0.
    for i in range(n_):
        D_ = -9 * ss(20, 22, i) if i < 24 else -18 * ss(35, 40, i) + ring(i - 24, 9) if i < 43 else ring(i - 43, 22, 7.); s = 1 + .0025 * math.sin(i / 8.); fy = yy - .35 * D_ * g * np.sin((yy - 718) / 60.); fy = fy + (962 - (962 - fy) / s - fy) * col
        f = cv2.remap(A_, (xx - D_ * g).astype(np.float32), fy.astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); f = f * (1 - W_) + J_ * W_; f = roku(f, "belly", i, 1030, 992, .5, flip=True)
        f = puff(f, 1068, 992, i - 46, .8) if 46 <= i < 54 else f; f = cam(f, 1 + .03 * ez(i / 119.), 800, 480); save("m", i, dust(f, i, 0, 1100, 100, 900, .7) * VIG * (1 - ss(n_ - 12, n_ - 2, i)))
if __name__ == "__main__": os.makedirs(R, exist_ok=True); [globals()[q + "_"]() for q in sys.argv[1:]]
