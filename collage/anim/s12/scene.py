"""scene 12, november: the dreamer and the verifier.  python3 s12/scene.py d r v l g t e   (RG=from:to for a part)
d his blog. r the dreamer, eyes closed. c a sheet slips out of his hand, over the gap, into the verifier's. v it gets one word, then it falls on roku. l his notes. g no, no, no, yes. the candle is the clock. t he gives roku a rule, roku tries, reads the rule again, and throws everything out. e the dreamer opens his eyes, and he adds the line that was missing"""
import importlib.util, json, os, sys
S12 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(S12); _s = importlib.util.spec_from_file_location("s11", A + "/s11/scene.py"); G = importlib.util.module_from_spec(_s); _s.loader.exec_module(G)
N, K, J, D, W, H, ss, xx, yy, VIG, math, np, cv2, cam, ez, fnt, TYPE, tex, lay, dust, flick, card, sweep, INKC, CREAM, Image, ImageDraw = [getattr(G, n) for n in "N K J D W H ss xx yy VIG math np cv2 cam ez fnt TYPE tex lay dust flick card sweep INKC CREAM Image ImageDraw".split()]
P = G.P = A + "/../s12_dreamer/"; R = G.R = S12 + "/raw"; LEN = G.LEN = dict(d=40, r=74, c=66, v=151, l=66, g=127, t=204, e=186); ORD = G.ORD = {k: f"{i + 1:02d}{k}" for i, k in enumerate(LEN)}
SRC = G.SRC; SRC.update({n: "s12" for n in "offer nope gulp tada mount sly".split()}, scribble="s9", party="s9", shove="s11", reads="s11")
frames, save, cutout, body, hands, page, mark, crop, pageview = G.frames, G.save, G.cutout, G.body, G.hands, G.page, G.mark, G.crop, G.pageview
FN = lambda n, z: J.ImageFont.truetype(f"{S12}/fonts/{n}.ttf", int(z)); MATH = lambda z: FN("Meddon", z * .62); HIS = lambda z: FN("MrDeHaviland-Regular", z)  # the dreamer's ink, the verifier's fountain pen
def MINE(s, w): return FN("LaBelleAurore", 200 * w / FN("LaBelleAurore", 200).getlength(s))  # and his own hand, as wide as it may be
IM = {}
def full(n):
    if n not in IM: IM[n] = cv2.imread(P + n + ".png")[..., :3].astype(np.float32) / 255
    return IM[n]
# ---- one camera for a big drawing. z zoom, (cx, cy) what is in the middle, all in 1920 x 1080
def V(n, z, cx, cy, inter=cv2.INTER_CUBIC): a = full(n) if isinstance(n, str) else n; s = z * W / a.shape[1]; q = W / a.shape[1]; return np.clip(cv2.warpAffine(a, np.float32([[s, 0, W / 2 - cx * z], [0, s, H / 2 - cy * z]]), (W, H), flags=inter if s > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE), 0, 1)
def T(z, cx, cy): return lambda x, y: (W / 2 + (x - cx) * z, H / 2 + (y - cy) * z)
mix = lambda a, b, u: a + (b - a) * u
def runs(q, z):  # the old hand has no minus, no root, no pi, no sum, and an e and a k nobody can read today: those come from others
    for c in q: yield c, (FN("ReenieBeanie", z * 1.05), max(1, int(z / 48))) if c in "√π∑~" else (FN("LaBelleAurore", z * .92), max(1, int(z / 60))) if c in "−ek" else (MATH(z), max(1, int(z / 60)))
def wide(q, z): return sum(f[0].getlength(c) for c, f in runs(q, z))
def write(d, x, y, q, z, col):
    for c, (f, w) in runs(q, z): d.text((x, y), c, font=f, fill=col, anchor="lm", stroke_width=w, stroke_fill=col); x += f.getlength(c)
    return x
# ---- writing: a line of mathematics. parts are text, ("^", up), ("/", above, below)
def math_(parts, z, col, font=MATH):
    im = Image.new("RGBA", (int(z * 40), int(z * 3.4)), col[:3] + (0,)); d = ImageDraw.Draw(im); x, m = z * .4, z * 1.7
    for q in parts:
        if isinstance(q, str): x = write(d, x, m, q, z, col)
        elif q[0] == "^": x = write(d, x + z * .02, m - z * .36, q[1], z * .62, col) + z * .05
        elif isinstance(q[1], list):  # a fraction with exponents in it
            a, b = [math_(v, z * .80, col, font) for v in q[1:]]; w = max(a.width, b.width); im.alpha_composite(a, (int(x + z * .1 + (w - a.width) / 2), int(m - z * .12 - a.height))); im.alpha_composite(b, (int(x + z * .1 + (w - b.width) / 2), int(m + z * .16))); d.line((x, m + z * .02, x + w + z * .2, m), fill=col, width=max(2, int(z / 18))); x += w + z * .25
        else: zz = z * .80; l1, l2 = wide(q[1], zz), wide(q[2], zz); w = max(l1, l2); write(d, x + z * .1 + (w - l1) / 2, m - z * .46, q[1], zz, col); write(d, x + z * .1 + (w - l2) / 2, m + z * .50, q[2], zz, col); d.line((x, m + z * .02, x + w + z * .2, m), fill=col, width=max(2, int(z / 18))); x += w + z * .25
    return im.crop(im.getbbox())
TWELFTH = ["1 + 2 + 3 + 4 + 5 + … = −", ("/", "1", "12")]; TAXI = ["1729 = 1", ("^", "3"), " + 12", ("^", "3"), " = 9", ("^", "3"), " + 10", ("^", "3")]; PN = ["p(n) ~ ", ("/", "1", "4n√3"), " e", ("^", "π√(2n/3)")]; PI = [("/", "1", "π"), " = ", ("/", "2√2", "9801"), " ∑ ", ("/", "(4k)! (1103 + 26390k)", "(k!)⁴ 396⁴ᵏ".replace("⁴ᵏ", "^4k").replace("⁴", "^4"))]; PART = ["1, 2, 3, 5, 7, 11, 15, 22, 30, 42, 56, 77 …"]; ALM = ["e", ("^", "π√163"), " = 262537412640768743.99999999999925…"]
PI[-1] = ("/", ["(4k)! (1103 + 26390k)"], ["(k!)", ("^", "4"), " 396", ("^", "4k")])
CUBE = lambda a, b: [f"= {a}", ("^", "3"), f" + {b}", ("^", "3")]
PAGES = dict(m0=[["1 + 2 + 3"], ["+ 4 + 5 + …"], ["= −", ("/", "1", "12")]], m1=[["1729"], CUBE(1, 12), CUBE(9, 10)], m2=[["p(n) ~"], [("/", "1", "4n√3"), " e", ("^", "π√(2n/3)")]], m3=[[("/", "1", "π"), " = ", ("/", "2√2", "9801"), " ∑"], [PI[-1]]], m4=[["1, 2, 3, 5,"], ["7, 11, 15,"], ["22, 30, 42 …"]], m5=[["e", ("^", "π√163"), " ="], ["262537412640"], ["768743.999…"]])  # one thing he is famous for on every page
def stack(rows, w, hmax, gap=40):  # every line as large as it goes, in fat ink so that it can be read from afar
    from PIL import ImageFilter
    L = []
    for q in rows: m = math_(q, 150, INKC); m = Image.merge("RGBA", (*m.split()[:3], m.split()[3].filter(ImageFilter.MaxFilter(5)))); m_ = Image.new("RGBA", m.size, INKC[:3] + (0,)); m_.putalpha(m.split()[3]); k = min(w / m.width, hmax / m.height); L.append(m_.resize((max(1, int(m.width * k)), max(1, int(m.height * k))), Image.LANCZOS))
    im = Image.new("RGBA", (w, sum(m.height for m in L) + gap * (len(L) - 1)), INKC[:3] + (0,)); y = 0
    for m in L: im.alpha_composite(m, ((w - m.width) // 2, y)); y += m.height + gap
    return im
def sheet_(key):  # one loose page
    im = Image.new("RGBA", (900, 1240), CREAM); d = ImageDraw.Draw(im); d.rectangle((0, 0, 899, 1239), outline=(24, 20, 26, 255), width=9)
    if key: t = stack(PAGES[key], 790, 270); im.alpha_composite(t, (55, max(60, (1080 if key == "m0" else 1240) // 2 - t.height // 2)))
    return tex(im)
SH = {}
def leaf(f, key, parts, x, y, w, yaw=0., pitch=0., roll=0., lit=1., blur=0):  # a page in the air
    if w < 6 or not -1.2 * w - 900 < x < W + 900 + 1.2 * w: return f
    cyw, cp = math.cos(yaw), math.cos(pitch); back = cyw * cp < 0; q = min(900, max(24, int(1.6 * w / 40) * 40)); k_ = (None if back else key, q)
    if k_ not in SH: SH[k_] = cv2.resize(SH.setdefault((k_[0], "f"), sheet_(None if back else key)), (q, int(q * 1240 / 900)), interpolation=cv2.INTER_AREA)
    t = SH[k_]; h = w * 1240 / 900; c = np.float32([[-w / 2, -h / 2, 0], [w / 2, -h / 2, 0], [w / 2, h / 2, 0], [-w / 2, h / 2, 0]]); Y = np.float32([[cyw, 0, math.sin(yaw)], [0, 1, 0], [-math.sin(yaw), 0, cyw]]); X = np.float32([[1, 0, 0], [0, cp, -math.sin(pitch)], [0, math.sin(pitch), cp]]); Z = np.float32([[math.cos(roll), -math.sin(roll), 0], [math.sin(roll), math.cos(roll), 0], [0, 0, 1]]); c = c @ (Z @ X @ Y).T; s = 1 / (1 + c[:, 2] / max(1800., 3 * w)); d = np.stack([x + c[:, 0] * s, y + c[:, 1] * s], 1).astype(np.float32)
    u = cv2.warpPerspective(t, cv2.getPerspectiveTransform(np.float32([[0, 0], [t.shape[1], 0], [t.shape[1], t.shape[0]], [0, t.shape[0]]]), d), (W, H), flags=cv2.INTER_LINEAR); u[..., :3] *= np.float32([.86, .95, 1.]) * lit * (.52 + .48 * abs(cyw * cp))
    if blur: u = cv2.GaussianBlur(u, (0, 0), blur)
    return D.over(f, u)
def ink(f, parts, x, y, w, roll=0., col=INKC, z=110, a=1., font=MATH): t = tex(math_(parts, z, col, font)); return lay(f, t * a, x, y, w, roll, lit=1.)
# ---- small things that stand on the floor
BALL = {}
def ball(f, x, y, r, seed, lit=.8, rot=0.):  # a no. a real sheet, crushed (s12/crumple.py)
    n = seed % 12
    if n not in BALL:
        a = cv2.imread(f"{S12}/crumple/{n}.png", -1).astype(np.float32) / 255; a = cv2.copyMakeBorder(a, 14, 14, 14, 14, cv2.BORDER_CONSTANT, value=(0, 0, 0, 0)); c = np.clip(a[..., :3], 0, 1); g_ = c.mean(2, keepdims=True); c = c * (.55 + .45 * np.clip(np.floor(g_ * 5) / 4., 0, 1) / np.maximum(g_, .05)).clip(.4, 1.25); m = cv2.dilate(a[..., 3], cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (15, 15))); m = cv2.GaussianBlur(m, (0, 0), 1.); BALL[n] = np.dstack([c * a[..., 3:] + np.float32([.04, .04, .05]) * (1 - a[..., 3:]) * m[..., None], np.maximum(m, a[..., 3])]).astype(np.float32)
    b = BALL[n]; k = 2.55 * r / b.shape[0]
    if k < .5: b = BALL.setdefault((n, round(k, 2)), cv2.resize(b, None, fx=round(k, 2), fy=round(k, 2), interpolation=cv2.INTER_AREA)); k = 2.55 * r / b.shape[0]
    u = D.warp(b, k, b.shape[1] / 2, b.shape[0] / 2, x, y, rot); u[..., :3] *= np.float32([.72, .86, .96]) * lit; return D.over(f, u)
HEAP = [(690, 978, 19), (732, 979, 18), (652, 979, 18), (771, 978, 19), (711, 950, 18), (809, 980, 17), (750, 949, 19), (672, 951, 17), (731, 922, 18), (790, 951, 17), (620, 984, 14)]  # two from before, then three for every no
def heap_(f, t, z, i, src):  # they lie on each other. the new ones come flying from his hand
    L, F_ = [0, 1], []
    for q, b in enumerate(BEAT[:-1]):
        for m in range(3): st = b[1] + 4 + 2 * m; n = 2 + 3 * q + m; L += [n] if i >= st + 7 else []; F_ += [(n, (i - st) / 7.)] if st <= i < st + 7 else []
    for n in L: x, y, r = HEAP[n]; f = K.shade(f, *t(x, 995), r * z / 330) if y > 970 else f
    for n in sorted(L, key=lambda n: HEAP[n][1]): x, y, r = HEAP[n]; f = ball(f, *t(x, y), r * z, n, .92)
    for n, v in F_: x, y, r = HEAP[n]; X, Y = t(x, y); f = ball(f, mix(src[0], X, v), mix(src[1], Y, v ** 1.6) - 330 * v * (1 - v), r * z, n, 1., 2.6 * (v - 1))
    return f
def candle(f, x, y, k, u, i, on=1.):  # u = how much of it is left. (x, y) its foot
    h = (30 + 300 * u) * k; w = 58 * k; x0, x1, y0 = x - w / 2, x + w / 2, y - h; f = K.shade(f, x, y, k * .5); f = f.copy(); p = lambda *q: tuple(int(round(v)) for v in q); cv2.ellipse(f, p(x, y), p(74 * k, 15 * k), 0, 0, 360, (.10, .13, .17), -1, cv2.LINE_AA); cv2.ellipse(f, p(x, y), p(74 * k, 15 * k), 0, 0, 360, (.03, .03, .04), max(2, int(4 * k)), cv2.LINE_AA)
    cv2.rectangle(f, p(x0, y0), p(x1, y), (.52, .70, .80), -1); cv2.rectangle(f, p(x0 + w * .68, y0), p(x1, y), (.34, .46, .55), -1); [cv2.line(f, p(x0 + w * a, y0), p(x0 + w * a, y0 + min(h * .8, b * k)), (.60, .80, .90), max(3, int(9 * k)), cv2.LINE_AA) for a, b in ((.16, 90), (.42, 44), (.86, 70))]; cv2.rectangle(f, p(x0, y0), p(x1, y), (.03, .03, .04), max(2, int(5 * k))); cv2.line(f, p(x, y0), p(x, y0 - 16 * k), (.03, .03, .04), max(2, int(5 * k)), cv2.LINE_AA)
    if on > 0:
        s = 3.2 * math.sin(i * 1.3) * math.sin(i * .37) * k; yf = y0 - 14 * k; e = (1 + .06 * math.sin(i * 1.9)) * on
        for r, c in ((1., (.10, .50, .95)), (.62, (.45, .85, 1.)), (.32, (.9, 1., 1.))): q = np.float32([[x - 15 * k * r, yf - 12 * k], [x, yf + 2 * k], [x + 15 * k * r, yf - 12 * k], [x + s * .6 + 7 * k * r, yf - 34 * k * r * e - 8 * k], [x + s, yf - 62 * k * r * e - 6 * k], [x + s * .6 - 7 * k * r, yf - 34 * k * r * e - 8 * k]]); cv2.fillPoly(f, [(q * 8).astype(np.int32)], c, cv2.LINE_AA, 3)
        g = np.exp(-((xx - x) ** 2 + (yy - yf + 30 * k) ** 2) / (330 * k) ** 2)[..., None]; f = f + g * np.float32([.02, .10, .19]) * e + f * g * np.float32([.25, .5, .7]) * e
    return f
CH = {}
def slate(f, x, y, w, tok, num, hot=0.):  # his own numbers, in chalk
    k_ = (tok, num, round(hot, 1))
    if k_ not in CH:
        im = Image.new("RGBA", (620, 560), (12, 10, 14, 255)); d = ImageDraw.Draw(im); d.rectangle((8, 8, 611, 551), fill=(128, 84, 50, 255)); d.rectangle((40, 40, 579, 519), fill=(30, 28, 36, 255), outline=(12, 10, 14, 255), width=6); c = tuple(int(mix(a, b, hot)) for a, b in zip((232, 226, 212), (176, 230, 60))) + (255,); g = (190, 184, 176, 255); d.text((310, 104), tok, font=fnt(78), fill=g, anchor="mm"); d.text((310, 270), str(num), font=fnt(230), fill=c, stroke_width=3, stroke_fill=c, anchor="mm"); d.text((310, 450), "of 672 solved", font=fnt(74), fill=g, anchor="mm"); CH[k_] = tex(im)
    f = K.shade(f, x, y, w / 620); return lay(f, CH[k_], x, y - w * 280 / 620, w, -.03, lit=.90)
def penhand(f, x, y, k, rot=0., n="pen", tip=(466, 1074)):
    if n not in IM: a = cutout(n); a[..., :3] *= np.float32([.88, .95, 1.]); IM[n] = a
    return D.over(f, D.warp(IM[n], k, tip[0], tip[1], x, y, rot))
def stroke(f, pts, u, w, col, edge=(.05, .04, .05)):  # drawn by hand, u of it is there. returns the tip too
    pts = np.float32(pts); L = np.hypot(*np.diff(pts, axis=0).T); g = u * L.sum(); q = [pts[0]]; f = f.copy()
    for a, b, l in zip(pts[:-1], pts[1:], L):
        if g <= 0: break
        q.append(a + (b - a) * min(1, g / l)); g -= l
    q = np.int32(np.float32(q) * 8)
    if edge is not None: cv2.polylines(f, [q], False, edge, int(w * 1.7), cv2.LINE_AA, 3)
    cv2.polylines(f, [q], False, col, int(w), cv2.LINE_AA, 3); return f, q[-1] / 8.
LIME = (.10, .90, .70); INKB = (.13, .10, .12)
def finish(k, i, f, fade=1., m=.4): save(k, i, dust(f.astype(np.float32), i, 0, 1900, 100, 900, m), fade * flick(i))

def d_():  # november. his page
    for i in frames("d"):
        u = i / 40.; s = 1.62 + .12 * u; cx, cy = 520, 262; f = pageview("dv", cx, cy, s, 960, 540); X = lambda x, y, w, h: (960 + (x - cx) * s, 540 + (y - cy) * s, w * s, h * s); m = sweep(f.shape, [X(166, 162, 283, 47), X(166, 217, 160, 47)], ss(9, 27, i)); l = f.max(2, keepdims=True); f = f * (1 - m) + m * np.clip(N.LIME * .62 * (1 - l) + l * .98, 0, 1); finish("d", i, f, ss(-3, 4, i) * (1 - ss(35, 40, i)), .3)

# ---- the dreamer. everything behind him is his
def sky():  # where is he not
    if "sky" not in IM: d = cv2.imread(P + "dreamer.png"); m = np.zeros((d.shape[0] + 2, d.shape[1] + 2), np.uint8); cv2.floodFill(d, m, (40, 40), 0, (3, 3, 3), (3, 3, 3), 4 | cv2.FLOODFILL_FIXED_RANGE | cv2.FLOODFILL_MASK_ONLY | (255 << 8)); m = m[1:-1, 1:-1].astype(np.float32) / 255; m = cv2.GaussianBlur(cv2.erode(cv2.medianBlur((m * 255).astype(np.uint8), 9), np.ones((9, 9))).astype(np.float32) / 255, (0, 0), 2.5); IM["sky"] = np.dstack([m] * 3)
    return IM["sky"]
STARS = [(TAXI, 330, 150, 470, 1., 0), (PI, 1560, 170, 560, 1., 1), (PN, 300, 430, 380, .8, 2), (ALM, 1590, 360, 480, .7, 3), (PART, 1500, 40, 520, .55, 4), (TWELFTH, 380, 290, 420, .55, 5), (PART, 210, 40, 560, .5, 6), (TAXI, 1720, 640, 330, .5, 7), (PN, 120, 610, 250, .5, 8), (PI, 560, 60, 300, .35, 9), (TWELFTH, 1330, 240, 260, .35, 10)]
def stars(z, cx, cy, i, on):  # numbers instead of stars. the far ones move less
    o = np.zeros((H, W, 3), np.float32); g = np.random.default_rng(12); far = 1 + (z - 1) * .55; t = T(far, mix(960, cx, .8), mix(540, cy, .8))
    for a, b, c, d in g.uniform(0, 1, (230, 4)):
        x, y = t(-200 + 2320 * a, -80 + 900 * b); 0 <= x < W and 0 <= y < H and cv2.circle(o, (int(x), int(y)), 1 + int(2 * c * c), (.5 * d, .72 * d, .85 * d), -1, cv2.LINE_AA)
    for p_, x, y, w, a, n in STARS:
        u = ss(n * 2.2, n * 2.2 + 16, i - on); x, y = t(x + .10 * i * (1 if n % 2 else -1), y)
        if u > 0: k_ = ("s", n); SH.setdefault(k_, tex(math_(p_, 120, (255, 226, 168, 255)))); o = lay(o, SH[k_] * (u * a * (.80 + .20 * math.sin(i * .16 + n * 2))), x, y, w * far, 0, lit=1.)
    return o + cv2.GaussianBlur(o, (0, 0), 9) * .9
SHEETS = [TWELFTH, TAXI, PN, PI, PART, ALM]
def fall(f, t, z, i, n, t0, x0, y0, w, sway, sp, lit=1.):  # like snow
    j = i - t0
    if j < 0: return f
    v = 1 - math.exp(-j / 14.); x = x0 + sway * math.sin(j * .085 + n) - sway * math.sin(n) + 26 * n % 40 * v; y = y0 + sp * (j - 9 * v); X, Y = t(x, y); return leaf(f, f"m{n % 6}", SHEETS[n % 6], X, Y, w * z, .8 * math.sin(j * .11 + n), .55 + .5 * math.sin(j * .09 + 2 * n), .35 * math.sin(j * .07 + n), lit)
def r_():  # he does not look. it comes to him
    for i in frames("r"):
        a, b = ez((i - 14) / 22.), ez((i - 42) / 28.); z = mix(mix(2.05, 2.15, a), 1.0, b); cx = mix(mix(860, 965, a), 960, b); cy = mix(mix(815, 250, a), 540, b); t = T(z, cx, cy); f = V("dreamer", z, cx, cy); m = V(sky(), z, cx, cy, cv2.INTER_LINEAR)
        X, Y = t(950, 818); w_ = 640 * z; sl = tex(math_(TAXI, 120, (226, 220, 208, 255))); cut_ = int(sl.shape[1] * ss(-10, 14, i)); sl[:, cut_:] = 0; f = lay(f, sl * .92, X, Y, w_, 0, lit=1.); f = f + stars(z, cx, cy, i, 14) * m
        for n in (1, 4): f = fall(f, t, z, i, n, 16 + 9 * n, 1580, 470, 118, 46 + 12 * (n % 3), 6.4 + .7 * (n % 3), .95)
        for n, (x, y0, w, sp, t0) in enumerate(((330, -260, 330, 17, 34), (1610, -300, 350, 17, 42))): q = i - t0; f = leaf(f, ("m2", "m3")[n], 1, x + 26 * math.sin(q * .07 + n), y0 + sp * q, w, .26 * math.sin(q * .09 + n), .18 * math.sin(q * .06), .16 * math.sin(q * .06 + 2 * n) - .06, 1.12) if q > 0 else f  # these two pass close to us
        finish("r", i, f, ss(-1, 12, i), .5)

def gapsky():  # his numbers only live on his side
    if "gsky" not in IM: d = cv2.imread(P + "gap.png"); m = np.zeros((d.shape[0] + 2, d.shape[1] + 2), np.uint8); cv2.floodFill(d, m, (1020, 40), 0, (3, 3, 3), (3, 3, 3), 4 | cv2.FLOODFILL_FIXED_RANGE | cv2.FLOODFILL_MASK_ONLY | (255 << 8)); m = cv2.GaussianBlur(cv2.erode(cv2.medianBlur(m[1:-1, 1:-1], 9), np.ones((9, 9))).astype(np.float32) / 255, (0, 0), 2.5); m = m * np.clip((1010 - np.arange(d.shape[1])) / 380., 0, 1)[None]; IM["gsky"] = np.dstack([m] * 3).astype(np.float32)
    return IM["gsky"]
def path(u):  # from one hand to the other, like a feather
    return mix(838, 1098, u) , 448 - 150 * math.sin(math.pi * u) ** 1.2 * (1 - .25 * u) + 80 * u + 10 * math.sin(u * 9)
def c_():  # one dreams it. one wants to see it proved
    for i in frames("c"):
        u = ez((i - 15) / 31.); x, y = path(u); w1 = ez((i - 9) / 18.); w2 = ez((i - 48) / 15.); z = mix(mix(1.0, 2.15, w1), 1.95, w2); cx, cy = mix(mix(960, x + 20, w1), 1420, w2), mix(mix(540, y + 40, w1), 372, w2); t = T(z, cx, cy); f = V("gap", z, cx, cy); f = f + stars(z, cx, cy, i + 60, 0) * V(gapsky(), z, cx, cy, cv2.INTER_LINEAR) * .8
        fl = math.sin(math.pi * u); X, Y = t(x, y); f = leaf(f, "m0", TWELFTH, X, Y - 14 * z, 142 * z, .55 * fl * math.sin(u * 11 + .5), mix(.72, .10, ss(0, .2, u)) if u < .9 else mix(.10, .62, (u - .9) / .1), -.10 + .4 * fl * math.sin(u * 8), 1.); finish("c", i, f, 1., .5)

# ---- the verifier
VX, VY, VW = 553, 605, 292
def quote(u): return crop("dv", 150, 1040, 800, 96, [(232.4, 1079, 295.4, 20)], u)
def ver(z, cx, cy, i): f = V("verifier", z, cx, cy); X, Y = T(z, cx, cy)(568, 545); return lay(f, IM.setdefault("st", tex(stack(PAGES["m0"], 790, 270))), X + 12 * z, Y + 20 * z, 212 * z, -.035, lit=1.)
def word(f, s, font, x, y, u, col=(30, 24, 40, 255)):  # letter by letter from the left. returns where the nib is
    pad = int(font.size * .45); w = int(font.getlength(s)) + 2 * pad; x -= pad; im = Image.new("RGBA", (w, int(font.size * 2.2)), col[:3] + (0,)); ImageDraw.Draw(im).text((pad, im.height / 2), s, font=font, fill=col, anchor="lm", stroke_width=max(1, int(font.size / 170)), stroke_fill=col); t = tex(im); ink_ = np.nonzero(t[..., 3].any(0))[0]; c = int(ink_[0] + (ink_[-1] - ink_[0] + 2) * u); a = t[..., 3]; t[:, c:] = 0; col_ = np.nonzero(a[:, max(0, min(w - 1, c) - 14):min(w, c + 3)].any(1))[0]; ny = col_.mean() if len(col_) else im.height * .55; return D.over(f, D.warp(t, 1., 0, 0, x, y - im.height / 2)), (x + c, y - im.height / 2 + ny)
def proofcard():
    if "pc" not in IM: im = Image.new("RGBA", (900, 760), CREAM); dr = ImageDraw.Draw(im); dr.rectangle((0, 0, 899, 759), outline=(24, 20, 26, 255), width=12); m = math_(TWELFTH, 150, INKC); m = m.resize((800, int(m.height * 800 / m.width)), Image.LANCZOS); im.alpha_composite(m, (50, 60)); dr.text((450, 520), "proof?", font=HIS(470), fill=(30, 24, 40, 255), anchor="mm", stroke_width=3, stroke_fill=(30, 24, 40, 255)); IM["pc"] = tex(im)
    return IM["pc"]
def bigpage():  # his desk is a piece of paper
    im = Image.new("RGB", (W, H), (9, 8, 12)); d = ImageDraw.Draw(im); q = [(150, -60), (1800, -130), (1850, 1160), (190, 1210)]; d.polygon(q, fill=CREAM[:3]); d.line(q + q[:1], fill=(20, 16, 22), width=10); f = np.asarray(im)[..., ::-1].astype(np.float32) / 255; f = f * (1.02 - .42 * np.clip(np.hypot((xx - 800) / 1500, (yy - 420) / 950), 0, 1) ** 1.6)[..., None] * np.float32([.86, .95, 1.]); return f
def floorcam(n, z, cx, cy): return V(n, z, cx, cy), T(z, cx, cy)
RX, RY, RK = 470, 992, .20
def v_():  # but first
    for i in frames("v"):
        if i < 48:
            z = 1.16 - .14 * ez(i / 46.); cx, cy = mix(870, 960, ez(i / 46.)), mix(520, 540, ez(i / 46.)); f = ver(z, cx, cy, i)
            for n in range(4): f = fall(f, T(z, cx, cy), z, i + 40, n + 1, 4 * n, 90 + 90 * n if n < 2 else 1650 + 90 * n, -80 - 40 * n, 74, 40, 6.4, .5)
            u = ss(6, 10, i); f = lay(f, quote(ss(12, 27, i)) * u, 960, 915 + 14 * (1 - u), 1420, lit=1.) if u > 0 else f; fade = 1.
        elif i < 78:  # one word
            j = i - 48; f = bigpage(); f = ink(f, TWELFTH, 880, 235, 1190, -.02); u = min(1, max(0, (j - 6) / 14.)); f, (nx, ny) = word(f, "proof?", HIS(540), 560, 690, u)
            if j < 6: nx, ny = mix(1250, 460, ez(j / 6.)), mix(250, 640, ez(j / 6.))
            elif j >= 20: q = ez((j - 21) / 7.); nx, ny = 1500 + 520 * q, ny - 260 * q
            f = K.shade(f, nx + 40, ny + 24, .5, .35); f = penhand(f, nx, ny + (0 if j < 6 or j > 20 else 7 * math.sin(j * 2.4)), .92, .02 * math.sin(j * 1.7)); f = cam(f.astype(np.float32), 1.0 + .05 * j / 30., 900, 600)
        elif i < 94:  # and down it goes, to the one who sits between them
            j = i - 78; u = (j / 15.) ** 1.5; q = ez(j / 14.); x, y = mix(1096, 978, ez(u)) + 34 * math.sin(u * 7), mix(520, 884, u); z = mix(1.75, 3.0, q); cx, cy = mix(1075, 975, q), mix(520, 850, q); t = T(z, cx, cy); f = V("gap", z, cx, cy); X, Y = t(975, 996); k = .115 * z; f = candle(f, *t(905, 1000), .20 * z, 1., i); f = K.shade(f, X, Y, k); f = D.over(f, body("mount", 8 + min(16, j), X, Y, k)); f = lay(f, proofcard(), *t(x, y), 92 * z, .5 * math.sin(u * 8) * (1 - u), 1., .55 + .45 * abs(math.cos(u * 6)), lit=.95)
        else:  # it falls on somebody
            j = i - 91; z, cx, cy = 2.45, 560, 862; PAN = j - 30
            if PAN >= 0:  # up the black gown in one go, all the way to the face
                at_ = lambda p: (lambda q: (mix(2.3, 1.45, q), mix(1150, 1290, q), mix(845, 398, q)))(ez(max(0, p) / 21.)); z, cx, cy = at_(PAN); z += .04 * max(0, PAN - 21) / 9.
            f, t = floorcam("judge", z, cx, cy); X, Y = t(RX, RY); k = RK * z; sc = z / 2.45
            if PAN >= 0: sp = abs(cy - at_(PAN - 1)[2]) * z; f = cv2.blur(f, (1, 1 + 2 * int(sp / 7))) if sp > 14 else f
            else:
                g = 0 if j < 11 else min(38, int((j - 11) * 1.5)); f = K.shade(f, X, Y, k); hh = hands("gulp", g, X, Y, k, False); mx, my = (hh[0][0] + hh[1][0]) / 2, (hh[0][1] + hh[1][1]) / 2; bd = body("gulp", g, X, Y, k); f = D.over(f, bd); w = 262; h = w * 760 / 900; land = min(1, j / 6.); face = Y - 268; low = ss(10, 15, j); py = mix(-300, face, land ** 2) if j < 6 else mix(face, my + h / 2 - 4, low) - 12 * math.exp(-(j - 6) / 2.) * math.sin((j - 6) * 1.4)
                rot = .14 * (1 - land) + mix(.02, math.atan2(hh[1][1] - hh[0][1], hh[1][0] - hh[0][0]), low); f = lay(f, proofcard(), mix(X + 40 * (1 - land), mx + 4, low), py, w, rot, lit=.97)  # he holds it by the top, from behind
        finish("v", i, f)
def l_():  # his notes. the title stands, then down to the sentence everything after this is about
    M = [(895.7, 861.75, 16, 20), (166, 889.75, 562.7, 20)]; B = (150, 848, 800, 104); sc, s1 = 1420 / 780., 1420 / 800.
    for i in frames("l"):
        e_ = lambda j: ez((j - 17) / 15.); u = e_(i); cx, cy = mix(540, 550, u), mix(250, 900, u); s_ = mix(sc, s1, u); sy = mix(500, 470, u); f = pageview("lean", cx, cy, s_, 960, sy, 650 * s_ * (e_(i + 1) - u))
        if u > .98: m = sweep(f.shape, [(960 + (x - cx) * s_, sy + (y - cy) * s_, w * s_, h * s_) for x, y, w, h in M], ss(33, 52, i)); l = f.max(2, keepdims=True); f = f * (1 - m) + m * np.clip(N.LIME * .62 * (1 - l) + l * .98, 0, 1)
        q = ss(33, 40, i); f = f * (1 - .72 * q * np.clip((abs(yy - sy) - 105) / 30, 0, 1)[..., None]); finish("l", i, f, ss(-3, 4, i) * (1 - ss(61, 66, i)), .3)

# ---- it reads files, runs the build, looks at errors, edits the proof, and tries again
BEAT = [(34, 46, "by rfl"), (52, 60, "by simp"), (66, 72, "by decide"), (76, 92, "exact Nat.add_comm a b")]
def attempt(s): im = Image.new("RGBA", (760, 480), CREAM); d = ImageDraw.Draw(im); d.rectangle((0, 0, 759, 479), outline=(24, 20, 26, 255), width=10); L = s.split(" ", 1) if len(s) > 12 else [s]; z = min(150, *(150 * 670 / TYPE(150).getlength(q) for q in L)); [d.text((380, (215 if len(L) < 2 else 168) + (n - (len(L) - 1) / 2) * 120), q, font=TYPE(int(z)), fill=INKC, anchor="mm") for n, q in enumerate(L)]; return tex(im)
def left(i): return float(np.interp(i, [0, 34, 58, 72, 92, 127], [1., .97, .60, .30, .06, .04]))
def count(i): return ("50k tokens", 44) if i < 61 else ("1M tokens", int(mix(44, 493, ez((i - 61) / 11.)))) if i < 76 else ("4M tokens", int(mix(493, 587, ez((i - 76) / 16.))))
def g_():  # no. no. no. no. no
    for i in frames("g"):
        close = 34 <= i < 100; b = next((q for q in BEAT[::-1] if i >= q[0]), BEAT[0]); s0, s1, txt = b; last = b is BEAT[-1]
        if close: z = mix(2.30, 2.55, ez((i - 34) / 65.)); cx, cy = 560, 846
        elif i < 34: u = ez(i / 33.); z = mix(1.0, 1.22, u); cx, cy = mix(960, 800, u), mix(540, 620, u)
        else: u = ez((i - 100) / 27.); z = mix(1.07, 1.0, u); cx, cy = mix(985, 960, u), mix(566, 540, u)
        if i < 34:
            foc = ss(9, 18, i); z = 1.0 + .10 * i / 34.; f = V("above", z, 700, 570); X, Y = T(z, 700, 570)(522, 590); m = np.clip((xx - 60 - mix(1080, 760, np.clip(yy / 900, 0, 1)) + 40) / 60, 0, 1)[..., None]; r_ = f.copy(); r_ = candle(r_, X - 46, Y + 4, .17, .97, i); r_ = K.shade(r_, X, Y + 2, .075); r_ = D.over(r_, body("scribble", i % 24, X, Y + 2, .085)); [r_ := ball(r_, X + 54 + 19 * n, Y - 3 + 4 * (n % 2), 10, n, .85) for n in range(2)]
            near = cv2.GaussianBlur(r_, (0, 0), 11) if foc < 1 else r_; fr_ = cv2.GaussianBlur(f, (0, 0), 9); f = (r_ * foc + near * (1 - foc)) * (1 - m) + (f * (1 - foc) + fr_ * foc) * m; finish("g", i, f, ss(-2, 4, i)); continue
        nod = ss(105, 109, i); f, t = floorcam("judge", z, cx, cy)
        if nod > 0: f = f * (1 - nod) + V("nod", z, cx, cy + 7 * math.sin(min(1, (i - 105) / 10.) * math.pi)) * nod
        n = sum(i >= q[1] + 5 for q in BEAT[:-1]); X, Y = t(RX, RY); k = RK * z; q = z / 2.45
        x_, y_ = t(262, 994); f = slate(f, x_, y_, 128 * z, *count(i), hot=ss(92, 98, i)); x_, y_ = t(372, 1000); f = candle(f, x_, y_, .30 * z, left(i), i)
        f = heap_(f, t, z, i, (X + 90 * q, Y - 260 * q))  # what was not good enough
        if i < 34: a, g = "scribble", i % 24
        elif i < s1 - 7: a, g = "scribble", (i * 2) % 24
        elif i < s1 + 3 or (last and i < 95): a, g = "offer", min(34, (i - s1 + 7) * 2) if not last else min(34, int((i - s1 + 7) * 1.6) if i < s1 else 12 + (i - s1))
        elif last: a, g = "offer", 12 + (i * 2) % 22
        else: a, g = "nope", min(20, int((i - s1 - 3) * (3 if s1 > 60 else 1.6)) + 2)
        if last and 79 <= i < 95: a, g = "offer", min(34, (i - 79) * 2)
        f = K.shade(f, X, Y, k); hop = 26 * q * abs(math.sin((i - 95) * math.pi / 7.)) if last and i >= 95 else 0; Y -= hop; bd = body(a, g, X, Y, k); f = D.over(f, bd); hh = hands(a, g, X, Y, k, False)
        if a == "scribble": f = lay(f, attempt(txt if i > 34 else "by rfl"), (hh[0][0] + hh[1][0]) / 2 + 16 * q, max(hh[0][1], hh[1][1]) - 8 * q, 168 * q, .06, lit=.95); f = K.pen(f, hh[1][0] + 8 * q, hh[1][1] - 6 * q, .3) if close else f
        if a == "offer" and i < 95:
            sx, sy = (hh[0][0] + hh[1][0]) / 2, min(hh[0][1], hh[1][1]) - 62 * q; f = lay(f, attempt(txt), sx, sy, 330 * q, .02 * math.sin(i * 1.4), lit=.98); f = D.over(f, bd)
            pts = [(sx - 82, sy - 66), (sx + 78, sy + 60), (sx + 78, sy - 70), (sx - 80, sy + 66)] if not last else [(sx + 72, sy + 60), (sx + 90, sy + 82), (sx + 132, sy + 32)]; w = 11; u = min(1, max(0, (i - s1 + 1) / (3. if not last else 5.)))
            if u > 0:
                if last: f, tp = stroke(f, pts, u, w, LIME)
                else: f, t0_ = stroke(f, pts[:2], min(1, u * 2), w, INKB, None); f, tp = stroke(f, pts[2:], u * 2 - 1, w, INKB, None) if u > .5 else (f, t0_)
            else: h_ = (s1 - i) / 7. if not last else max(0, (s1 - 6 - i) / 9.); bob = 9 * math.sin(i * .5) if last else 0; tp = (pts[0][0] + 700 * max(0, h_) ** 1.4 + (60 if last and i < s1 - 1 else 0), pts[0][1] - 460 * max(0, h_) ** 1.4 + bob - (54 if last and i < s1 - 1 else 0))
            if last or i >= s1 - 7: f = penhand(f, tp[0], tp[1], .78, .015 * math.sin(i * 1.1))
        if s1 + 3 <= i < s1 + 11 and close:  # the pen leaves, the page becomes a ball
            v = (i - s1 - 3) / 8.; sx, sy = X + 40, Y - 420 * q
            if v < .7: f = penhand(f, sx + 900 * v ** 1.2 + 80, sy - 700 * v ** 1.2, .78)
        if i >= 95: sx, sy = (hh[0][0] + hh[1][0]) / 2, min(hh[0][1], hh[1][1]) - 62 * q; f = lay(f, attempt(txt), sx, sy, 330 * q, .03 * math.sin(i * .9), lit=.98); f = D.over(f, bd); f, _ = stroke(f, [(sx + 72 * q, sy + 60 * q), (sx + 90 * q, sy + 82 * q), (sx + 132 * q, sy + 32 * q)], 1, max(3, 11 * q), LIME)
        if last and 92 <= i < 101: f = f + np.exp(-((xx - X) ** 2 + (yy - Y + 420 * q) ** 2) / 520. ** 2)[..., None] * np.float32([.02, .16, .12]) * (1 - (i - 92) / 9.)
        hit = next((i - q_[1] for q_ in BEAT if 0 <= i - q_[1] < 6), None); f = np.roll(f, int(7 * math.exp(-hit / 1.6) * math.cos(hit * 2.2)), 0) if hit is not None else f; finish("g", i, f, ss(-2, 4, i) if i < 6 else 1.)

# ---- sorted
SP = [(51, 268, 255, 1049, 110, 213), (310, 476, 184, 1050, 83, 228), (517, 750, 386, 1050, 116, 200), (785, 991, 216, 1050, 101, 226), (1037, 1278, 158, 1050, 119, 251), (1322, 1524, 330, 1050, 101, 205), (1563, 1746, 204, 1048, 91, 227), (1784, 2028, 371, 1049, 122, 210)]; NUM = [7, 3, 9, 1, 3, 8, 5, 2, 9, 4]; BK = {}
def book(n):  # one volume, with its number
    if n not in BK:
        a = cutout("books"); x0, x1, y0, y1, lx, ly = SP[n % 8]; b = a[y0 - 4:y1 + 4, x0 - 6:x1 + 6].copy(); im = Image.new("RGBA", (b.shape[1], b.shape[0]), (0, 0, 0, 0)); ImageDraw.Draw(im).text((lx + 6, ly + 10), str(NUM[n]), font=TYPE(104), fill=INKC, stroke_width=3, stroke_fill=INKC, anchor="mm"); t = tex(im); BK[n] = b * (1 - t[..., 3:]) + t
    return BK[n]
def put(f, n, x, y, s, rot=0., lit=1.): b = book(n); u = D.warp(b, s, b.shape[1] / 2, b.shape[0] - 4, x, y, rot); u[..., :3] *= np.float32([.88, .95, 1.]) * lit; return D.over(f, u)
BS = .50; BW = [(SP[n % 8][1] - SP[n % 8][0]) * BS + 5 for n in range(10)]; BX = []; _x = 478.
for w_ in BW: BX.append(_x + w_ / 2); _x += w_ + 4
SY_, END = 806, 1592
def spec(two=0., w=840, h=128):  # what he asked for
    im = Image.new("RGBA", (w, h if not two else 2 * h - 16), CREAM); d = ImageDraw.Draw(im); d.text((40, 64), "the output is sorted", font=MINE("the output is sorted", 650), fill=INKC, anchor="lm"); two and (d.text((36, 168), "with exactly the same elements", font=MINE("with exactly the same elements", 740), fill=INKC, anchor="lm"), d.line([(738, 62), (756, 84), (800, 34)], fill=(110, 190, 30, 255), width=13, joint="curve")); d.rectangle((0, 0, w - 1, im.height - 1), outline=(24, 20, 26, 255), width=6); return tex(im)
def taped(f, z, t, x=700, y=896, w=560): X, Y = t(x, y); f = lay(f, spec(), X, Y, w * z, -.012, lit=.97); return lay(lay(f, tex(Image.new("RGBA", (90, 34), (190, 172, 128, 235))), *t(x - w / 2 + 6, y - 34), 62 * z, -.6, lit=.85), tex(Image.new("RGBA", (90, 34), (190, 172, 128, 235))), *t(x + w / 2 - 6, y - 36), 62 * z, .6, lit=.85)
B_, C_, D_, E_, F_, G_, H_ = 36, 76, 120, 150, 158, 174, 186  # he tries, he reads it again, out with it, there, the pen looks, the eyes look, well
AFTER = [1, 0, 2, 3, 4, 5, 6, 7, 8, 9]; BY = dict(enumerate(BX)); BY[1] = 478 + BW[1] / 2; BY[0] = 478 + BW[1] + 4 + BW[0] / 2  # two of ten are right now
def push(i): return mix(330, 1462, ez((i - D_ - 1) / 27.) ** 1.05)  # where he is
def bx(o, j): n = AFTER[o]; return max(BY[n], push(j) + 118 + sum(BW[m] + 4 for m in AFTER[:o]) + BW[n] / 2)
def books(f, z, t, i):
    for o, n in enumerate(AFTER):
        x = bx(o, i); over_ = x - END + BW[n] * .1
        if over_ <= 0: f = put(f, n, *t(x, SY_), BS * z, .02 * math.sin(i * 1.7 + n) if x > BY[n] else 0.)
        else: j0 = next(j for j in range(D_, D_ + 40) if bx(o, j) - END + BW[n] * .1 > 0); j = i - j0; f = put(f, n, *t(END + 30 + 11 * j, SY_ + 2.6 * j * j), BS * z, .10 * j) if j < 16 else f
    return f
SORT = (150, 6272, 800, 60); SORTM = [(659, 6277, 257, 20), (166, 6305, 260, 20)]
def held(f, n, x, y, s, rot): b = book(n); u = D.warp(b, s, b.shape[1] / 2, b.shape[0] / 2, x, y, rot); u[..., :3] *= np.float32([.88, .95, 1.]); return D.over(f, u)
def honest(f, z, t, j):  # the honest way. two heavy ones, one after the other
    hgt = book(0).shape[0] * BS; k = .46 * z
    if j < 5: a, g, x, fl = "reads", 12 + j, 330, False
    elif j < 10: a, g, x, fl = "carry", (j * 2) % 12, mix(330, BX[0] - 10, ez((j - 4) / 5.)), False
    elif j < 22: a, g, x, fl = "carry", (j * 2) % 12 if j > 13 else 0, mix(BX[0] - 10, BY[0] - 6, ez((j - 13) / 8.)), False
    elif j < 28: a, g, x, fl = "rush", (j * 2) % 8, mix(BY[0] - 6, 330, ez((j - 22) / 5.)), True
    else: a, g, x, fl = "nope", min(24, 12 + (j - 28)), 330, False
    for n in range(2, 10): f = put(f, n, *t(BX[n], SY_), BS * z)
    f = put(f, 1, *t(mix(BX[1], BY[1], ez((j - 14) / 5.)), SY_), BS * z, -.06 * math.sin(math.pi * min(1, max(0, (j - 14) / 5.)))); X, Y = t(x, SY_ + 8); hh = hands(a, g, X, Y, k, fl); up = ez((j - 9) / 4.) - ez((j - 20) / 3.); wob = .07 * math.sin(j * 1.9) * up
    top = min(hh[0][1], hh[1][1]) - 40 * z if 8 < j < 24 else 0; x0 = BX[0] if j < 14 else BY[0]; X0, Y0 = t(x0, SY_ - hgt / 2 + 2); bk = lambda f: held(f, 0, mix(X0, (hh[0][0] + hh[1][0]) / 2, up), mix(Y0, top, up), BS * z, -math.pi / 2 * up + wob)
    if up == 0: f = bk(f)
    f = K.shade(f, X, Y, k); f = D.over(f, body(a, g, X, Y, k, flip=fl)); return bk(f) if up > 0 else f
def t_():  # it does exactly what you say
    for i in frames("t"):
        if i < B_:  # sort these, please
            z = 1.02 + .12 * ez(i / 34.); cx, cy = mix(960, 1010, ez(i / 34.)), mix(545, 566, ez(i / 34.)); f = V("give", z, cx, cy); t = T(z, cx, cy); X, Y = t(1217, 639); c = tex(card_text()); f = lay(f, c, X, Y, 250 * z, 0, lit=1.); X, Y = t(1610, 985); k = .43 * z; a, g = ("reads", min(23, i + 2)) if i < 20 else ("party", (i - 20) % 24); f = K.shade(f, X, Y, k); f = D.over(f, body(a, g, X, Y, k, True)); finish("t", i, f, ss(-2, 4, i)); continue
        if G_ <= i < H_:  # he looks at it for a long time
            j = i - G_; f = V("veyes", 1.05 + .06 * j / 12., 940, 556); finish("t", i, f * mix(.86, 1., j / 12.)); continue
        if i < C_: z, cx, cy = 1.0 + .03 * (i - B_) / 40., 955, 545
        elif i < D_: z, cx, cy = 1.36 + .05 * (i - C_) / 44., 716, 636
        elif i < F_: z = 1.0 + .04 * ez((i - D_) / 30.); cx, cy = 960, 540 + 12 * ez((i - D_) / 30.)
        elif i < G_: z, cx, cy = 1.06, 945, 565
        else: z, cx, cy = 1.10 + .04 * (i - H_) / 18., 880, 590
        f = V("shelf", z, cx, cy); t = T(z, cx, cy); f = candle(f, *t(190, SY_ + 4), .52 * z, .14 if i < F_ else .06, i)
        if i < C_: f = honest(f, z, t, i - B_)
        elif i < F_: f = books(f, z, t, i)
        f = taped(f, z, t)
        if i >= C_:
            if i < D_: a, g, x, fl = "sly", min(46, int((i - C_) * 1.12)), 330, False
            elif i < E_: a, g, x, fl = "shove", (i * 2) % 12, push(i), False
            elif i < F_: a, g, x, fl = "tada", 18 + 2 * (i - E_), 1440, True
            else: a, g, x, fl = "tada", 26 + (i // 2 * 2) % 12, 400, False
            X, Y = t(x, SY_ + 8); f = K.shade(f, X, Y, .46 * z); f = D.over(f, body(a, g, X, Y, .46 * z, flip=fl))
        if C_ <= i < D_: j = i - C_; u = ss(1, 6, j); f = lay(f, crop("dv", *SORT, SORTM, ss(8, 26, j)) * u, 960, 128, 1420, lit=1.)
        if F_ <= i < G_:  # all the way along. nothing is in the wrong order
            j = i - F_; q = ez((j - 2) / 12.); X, Y = t(mix(590, 1500, q), SY_ - 6 - 60 * max(0, 1 - j / 3.)); f = penhand(f, X, Y, .94, .01 * math.sin(j * 1.4))
        if i >= H_:
            j = i - H_; X, Y = t(950, 896); u = min(1, max(0, (j - 5) / 4.)); pts = [(X - 26, Y - 4), (X, Y + 26), (X + 62, Y - 44)]
            if u > 0: f, tp = stroke(f, pts, u, 11, LIME)
            else: h_ = max(0, 1 - j / 4.); tp = (pts[0][0] + 400 * h_, pts[0][1] - 280 * h_ - 8)
            q = ez((j - 11) / 6.); f = penhand(f, tp[0] + 240 * q, tp[1] - 160 * q, .94)
        jt = sum(5 * math.exp(-(i - h) / 1.6) * math.cos((i - h) * 2.2) for h in (B_ + 23, D_ + 15, D_ + 19, D_ + 24, D_ + 28) if 0 <= i - h < 8); finish("t", i, np.roll(f, int(jt), 0))
def card_text(): im = Image.new("RGBA", (840, 400), (0, 0, 0, 0)); d = ImageDraw.Draw(im); [d.text((420, y), w, font=MINE("the output", 700), fill=INKC, anchor="mm", stroke_width=2, stroke_fill=INKC) for w, y in (("the output", 110), ("is sorted", 285))]; return im

# ---- somebody has to say it
def ground_():  # floor, nothing else
    if "gr" not in IM: a = cv2.resize(full("judge"), (W, H), interpolation=cv2.INTER_AREA); IM["gr"] = cv2.resize(a[:, :720], (W, H), interpolation=cv2.INTER_CUBIC)
    return IM["gr"]
def heap():  # everything he threw out
    if "heap" not in IM:
        f = np.zeros((H, W, 4), np.float32); g = np.random.default_rng(7); L = []
        for r_ in range(11): m = 12 - r_; [L.append((r_, 1400 + (j - (m - 1) / 2) * 86 + g.uniform(-26, 26), 944 - 64 * r_ + g.uniform(-10, 10), g.choice([-1, 1]) * (math.pi / 2 + g.uniform(-.38, .38)) if g.uniform() < .8 else g.uniform(-.5, .5))) for j in range(m)]
        for n, (r_, x, y, a) in enumerate(sorted(L, key=lambda q: (-q[0], abs(q[1] - 1330)))):
            b = book(int(g.integers(0, 10))); s = .34; u = D.warp(b, s, b.shape[1] / 2, b.shape[0] / 2, x, y - 30, a); u[..., :3] *= np.float32([.80, .92, 1.]) * mix(.95, .62, min(1, abs(x - 900) / 900)); f = np.dstack([f[..., :3] * (1 - u[..., 3:]) + u[..., :3], np.maximum(f[..., 3], u[..., 3])])
        IM["heap"] = f
    return IM["heap"]
SAME = (150, 6300, 800, 62); SAMEM = [(429.9, 6305, 432, 20), (166, 6333, 268, 20)]
def e_():  # the last word
    for i in frames("e"):
        if i < 36:  # he has not looked at anything until now
            z = 1.04 + .03 * i / 26. + 8.5 * max(0, (i - 25) / 11.) ** 2.6; u = ez((i - 11) / 6.); ex, ey = 453, 716; q = min(1, max(0, (i - 25) / 5.)); cx, cy = mix(960, ex, q), mix(560, ey, q); lid = lambda x, c: 716 - 168 * u * np.clip(1 - ((x - c) / 300) ** 2, 0, 1); f = full("eyes_shut")
            if u > 0: s_ = 2048 / 1920.; Y_, X_ = np.mgrid[0:1152, 0:2048].astype(np.float32) / s_; e = np.where(X_ < 960, lid(X_, 460), lid(X_, 1472)) + 6; m = np.clip((Y_ - e) / 3, 0, 1)[..., None]; f = f * (1 - m) + full("eyes_open") * m if u < 1 else full("eyes_open"); f = f * (1 - .92 * np.clip(1 - np.abs(Y_ - e) / 9, 0, 1)[..., None] * ((np.abs(X_ - np.where(X_ < 960, 460, 1472)) < 292)[..., None])) if u < 1 else f
            f = V(f, z, cx, cy, cv2.INTER_LINEAR); f = cv2.GaussianBlur(f, (0, 0), 1 + .5 * (z - 5)) if z > 5 else f; fade = ss(-2, 5, i)
        elif i < 82:  # the same little lamp, the real one
            q = 1 - (1 - min(1, (i - 36) / 27.)) ** 2.6; z = mix(5.2, 1.0, q) + .025 * max(0, i - 63) / 19.; cx, cy = mix(962, 960, q), mix(868, 540, q); o = ss(63, 69, i); f = V("look2", z, cx, cy); f = f * (1 - o) + V(PAINT, z, cx, cy) * o if o > 0 else f; fade = 1.
        elif i < 102: j = i - 82; f = V("him", 1.03 + .04 * j / 20., 945, 540); fade = 1.
        elif i < 142:
            j = i - 102; f = np.zeros((H, W, 3), np.float32) + np.float32([.045, .085, .15]) * (1.25 - .7 * np.clip(np.hypot((xx - 1100) / 1300, (yy - 420) / 800), 0, 1))[..., None]; [cv2.line(f, (0, 180 + 210 * n), (W, 168 + 210 * n), (.025, .045, .08), 4, cv2.LINE_AA) for n in range(5)]; im = Image.new("RGBA", (1500, 560), CREAM); d = ImageDraw.Draw(im); d.rectangle((0, 0, 1499, 559), outline=(24, 20, 26, 255), width=9); d.text((80, 170), "the output is sorted", font=MINE("the output is sorted", 1150), fill=INKC, anchor="lm"); f = K.shade(f, 960, 960, 1.6); f = lay(f, tex(im), 960, 660, 1500, -.012, lit=.97); f, _ = stroke(f, [(1570, 540), (1600, 578), (1668, 476)], 1, 15, LIME)
            u = min(1, max(0, (j - 5) / 24.)); f, (nx, ny) = word(f, "with exactly the same elements", MINE("with exactly the same elements", 1330), 285, 770, u, INKC); q = ez((j - 30) / 7.); nx, ny = nx + 190 * q + (70 * (1 - ez(j / 5.)) if j < 5 else 0), ny + 120 * q; f = penhand(f, nx, ny + (6 * math.sin(j * 2.6) if 5 <= j < 29 else 0), 1.04, .015 * math.sin(j * 1.9), "write", TIP); u = ss(4, 8, j); f = lay(f, crop("dv", *SAME, SAMEM, ss(8, 28, j)) * u, 960, 180, 1420, lit=1.); f = cam(f.astype(np.float32), 1.0 + .02 * j / 38., 960, 600); fade = 1.
        else:
            j = i - 142; z = 1.10 - .10 * ez(j / 40.); f = ground_().copy(); f = D.over(f * np.float32([1, 1, 1]), heap()); X, Y, k = 520, 985, .40; g = min(58, int(j * 1.45)); f = candle(f, 772, 1004, .46, .95, i); f = K.shade(f, X, Y, k); f = D.over(f, body("mount", g, X, Y, k)); f = N.stand(f, spec(1), 236, 1000, 372, -.02, .95); f = cam(f.astype(np.float32), z, 700, 700); fade = 1 - ss(37, 44, j)
        finish("e", i, f, fade)
TIP = (415, 551); PAINT = "painted2"
if __name__ == "__main__": os.makedirs(R, exist_ok=True); [globals()[q + "_"]() for q in sys.argv[1:]]
