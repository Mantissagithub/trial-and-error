"""scene 2b, he is his own teacher, before the six masters.  python3 sj/scene.py a b c   (frames in sj/raw)
every paper: the page and his summary big enough to read, then the camera steps back and the joke plays
a self-distilled reasoner: his reflection has the answer and corrects him. b cripo: the one good line of a bad sheet is saved. c mopd: three of him, only the right one answers"""
import importlib.util, json, os, sys
SJ = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(SJ)
def load(n, p): s = importlib.util.spec_from_file_location(n, A + p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
T3, X = load("three", "/s3/scene.py"), load("six", "/s6/scene.py")
D, W, H, ss, xx, yy, VIG, math, dust, np, cv2, puff, cam, ez = [getattr(X, n) for n in "D W H ss xx yy VIG math dust np cv2 puff cam ez".split()]
from PIL import Image, ImageDraw, ImageFont
R = A + "/sj/raw"; LEN = {"a": 144, "b": 132, "c": 288}; G0, SP = 50, {"a": .84, "b": .66, "c": .66}; NG = {"a": 72, "b": 48, "c": 48}; Z1 = 1.45; PD = os.path.expanduser("~/dark-notion-folio/public/"); SCR = "/tmp/film/"
FL = 975; HAND = {}; INK, LIM = (24, 20, 26, 255), (126, 178, 0, 255)
def save(k, i, f): cv2.imwrite(f"{R}/{k}_{i:03d}.png", (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def fnt(s): return ImageFont.truetype(T3.M.S.FONT + "/ComicNeue-Bold.ttf", s)
def tex(im): a = np.asarray(im).astype(np.float32)[..., [2, 1, 0, 3]] / 255; a = a.copy(); a[..., :3] *= a[..., 3:]; return a
def hands(n, i):
    if n not in HAND: HAND[n] = json.load(open(f"{SJ}/hands/{n}.json"))
    return HAND[n][str(i // 2 * 2)]
def body(n, i, x, y, k, flip=False, glass=False):  # one roku as a layer, lit by the lanterns. in the glass he is a little colder
    u = D.warp(D.act(n, i, "sj"), k, 1024, 1080, x, y, 0, flip); c = u[..., :3]; own = np.clip((c.max(2) - .72) / .12, 0, 1) * ((c[..., 1] - c[..., 0] > .35) | (np.minimum(c[..., 0], c[..., 2]) - c[..., 1] > .30) | (c.min(2) > .72)); L = np.float32([.86, .80, .74]) if glass else np.float32([.66, .80, .96]); own = own[..., None]; return np.dstack([c * (L * (1 - own) + own), u[..., 3:]])
def at(n, i, s, x, y, k, flip): h = hands(n, i)["lr".index(s)]; return x + (h[0] - 1024) * k * (-1 if flip else 1), y + (h[1] - 1080) * k
def shade(f, x, y, k): return f * (1 - .6 * np.exp(-((xx - x) / (330 * k)) ** 2 - ((yy - y) / (36 * k)) ** 2)[..., None])
def pen(f, x, y, d, col=(.10, .09, .12), l=96):  # a brush in the fist, tip towards the paper
    tx, ty = x + l * d, y - .34 * l; cv2.line(f, (int(x - 20 * d), int(y + 10)), (int(tx - 16 * d), int(ty + 7)), (.03, .03, .04), 13, cv2.LINE_AA); cv2.line(f, (int(x - 20 * d), int(y + 10)), (int(tx - 16 * d), int(ty + 7)), (.30, .42, .60), 7, cv2.LINE_AA); cv2.line(f, (int(tx - 16 * d), int(ty + 7)), (int(tx), int(ty)), col, 11, cv2.LINE_AA); return f
def seg(d, w, t, x, y, size, col, u=1., cross=0.):  # letters come in from left to right
    if u > 0:
        F = fnt(size); n = F.getlength(w); im = Image.new("RGBA", (int(n) + 12, size + 24), (0, 0, 0, 0)); ImageDraw.Draw(im).text((4, 4), w, font=F, fill=col); m = im.crop((0, 0, max(1, int(im.width * min(1, u))), im.height)); d._image.paste(m, (int(x), int(y)), m)
def sheet(items, w=330, h=300):  # a sheet with sums. item = (text, x, y, colour, 0..1 how far written)
    im = Image.new("RGBA", (w, h), (226, 217, 198, 255)); d = ImageDraw.Draw(im)
    for t, x, y, col, u in items:
        if t == "/=/": d.line((x, y, x + 58 * u, y - 60 * u), fill=col, width=11)
        elif t == "[]" and u > 0: m = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(m).rectangle((x, y, x + (w - 2 * x) * u, y + 78), fill=(178, 226, 44, 255)); im.paste(m, (0, 0), m)
        elif t != "[]": seg(d, t, 0, x, y, 78, col, u)
    d.rectangle((0, 0, w - 1, h - 1), outline=(12, 10, 14, 255), width=5); return tex(im)
def easel(f, s, cx, top, w):  # two posts, a bar, and the sheet hangs from it
    h = int(w * s.shape[0] / s.shape[1]) if s is not None else int(w * .9)
    for x in (cx - w / 2 - 12, cx + w / 2 + 2): cv2.rectangle(f, (int(x), top - 26), (int(x + 12), FL), (.03, .03, .04), -1); cv2.rectangle(f, (int(x + 3), top - 23), (int(x + 9), FL - 3), (.13, .20, .33), -1)
    for y in (top - 20, top + h + 40): cv2.rectangle(f, (int(cx - w / 2 - 24), y), (int(cx + w / 2 + 24), y + 14), (.03, .03, .04), -1); cv2.rectangle(f, (int(cx - w / 2 - 21), y + 3), (int(cx + w / 2 + 21), y + 10), (.20, .31, .48), -1)
    return lay(f, s, cx, top + h / 2, w) if s is not None else f
def lay(f, s, cx, cy, w, rot=0., sx=1., sy=1., lit=.86): a = s.copy(); a[..., :3] *= lit; return D.over(f, D.warp(a, w / s.shape[1], s.shape[1] / 2, s.shape[0] / 2, cx, cy, rot, sx=sx, sy=sy))
MIR = {}
def mirror(n):  # drawing, and where its glass is
    if n not in MIR:
        a = cv2.imread(A + f"/../s065_mirror/{n}.png", -1).astype(np.float32) / 255; g = ((a[..., :3].max(2) < .21) & (a[..., 3] > .5)).astype(np.uint8); g = cv2.morphologyEx(g, cv2.MORPH_OPEN, np.ones((25, 25), np.uint8)); c, lab, st, _ = cv2.connectedComponentsWithStats(g); P = sorted([tuple(st[j, :4]) for j in range(1, c) if st[j, 4] > 60000]); e_ = ((a[..., 2] - a[..., 1] > .32) & (a[..., 1] < .22)) | (a[..., 0] - a[..., 2] > .28); a[..., :3] = np.where(e_[..., None], np.float32([.05, .04, .05]), a[..., :3]); a[..., :3] *= a[..., 3:]; MIR[n] = a, P
    return MIR[n]
def stand_mirror(f, n, cx, foot, k):  # -> frame, and the glass boxes on screen
    a, P = mirror(n); x0 = cx - 1024 * k; ys = np.nonzero(a[..., 3].max(1) > .5)[0].max(); y0 = foot - ys * k; f = f * (1 - .5 * np.exp(-((xx - cx) / (.44 * 2048 * k if n == "three" else 420 * k)) ** 4 - ((yy - foot) / 20) ** 2)[..., None]); u = D.warp(a * np.float32([.80, .84, .88, 1]), k, 0, 0, x0, y0); f = D.over(f, u)
    B = [(x0 + x * k, y0 + y * k, x0 + (x + w) * k, y0 + (y + h) * k) for x, y, w, h in P]
    for q in B: m = ((xx > q[0]) & (xx < q[2]) & (yy > q[1]) & (yy < q[3]))[..., None]; sh = np.clip(1 - np.abs((xx - q[0]) + (yy - q[1]) * .55 - (q[2] - q[0]) * .85) / 46, 0, 1)[..., None]; g = np.float32([.17, .115, .10]) * (1.05 - .5 * ((yy - q[1]) / (q[3] - q[1])))[..., None] + np.float32([.07, .055, .05]) * sh; f = np.where(m, g, f)
    return f.astype(np.float32), B
def inside(f, u, q, out=None):  # what is in the glass stays in the glass, only the arm (out: x limit, y0, y1) comes out of it
    m = (xx > q[0]) & (xx < q[2]) & (yy > q[1]) & (yy < q[3])
    if out: m |= (xx <= q[0] + 2) & (yy > out[0]) & (yy < out[1])
    return D.over(f, u * m[..., None])
def through(f, u, G, out=None):  # one who runs from mirror to mirror, behind the frames
    m = np.any([(xx > q[0]) & (xx < q[2]) & (yy > q[1]) & (yy < q[3]) for q in G], 0)
    if out: m |= (xx <= G[0][0] + 2) & (yy > out[0]) & (yy < out[1])
    return D.over(f, u * m[..., None])
PAGE = {"a": ("opsd", (.215, .1105, .79, .160), "opsd-og.png", []), "b": ("crip", (.155, .125, .845, .155), "cripo.png", [(.14, .2525, .86, .272)]), "c": ("mopd", (.10, .130, .90, .178), "mopd.png", [])}
ROWS = {"opsd-og.png": 378}
def note(card):  # title, words and drawing from his page, without the row with the date
    a = cv2.imread(T3.SITE + card)[262:262 + ROWS.get(card, 434), 190:1810]; h = a.shape[0]; a = np.clip(cv2.resize(a, (1240, int(1240 * h / 1620)), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 * 1.35 + .03, 0, 1); a = np.ascontiguousarray(a); q = (a.shape[1] - 1, a.shape[0] - 1); cv2.rectangle(a, (0, 0), q, (.90, .94, .96), 16); cv2.rectangle(a, (0, 0), q, (.04, .03, .05), 5); return np.dstack([a, np.ones(a.shape[:2], np.float32)])
def close(i): u = 1 - ss(38, 58, i); return u, 1 + (Z1 - 1) * u  # 1 = close on the page, 0 = the whole hall
def page_tex(kk, a, t):  # same look as the scrolls in june
    a = a.copy(); h = a.shape[0]; x0, y0, x1, y1 = int(kk[1][0] * 1000), int(kk[1][1] * h), int(kk[1][2] * 1000), int(kk[1][3] * h); r_ = ss(8, 24, t); n = max(1, round((y1 - y0) / 45)); lh = (y1 - y0) / n
    for q in range(n):
        xe = int(x0 - 12 + (x1 - x0 + 24) * np.clip(r_ * n - q, 0, 1))
        if xe > x0: s_ = (slice(int(y0 + q * lh) - (4 if q == 0 else 0), int(y0 + (q + 1) * lh) + (4 if q == n - 1 else 0)), slice(x0 - 12, xe)); v = a[s_]; a[s_] = np.where(v.mean(2, keepdims=True) > .4, v * np.float32([.12, 1., .80]), v)
    lo, hi = max(0, min(90, x0 - 30)), min(1000, max(910, x1 + 30)); a = a[:int(.56 * h), lo:hi]; h = a.shape[0]; a = a * (np.linspace(.92, .56, h)[:, None, None] * .84).astype(np.float32) * np.float32([.90, .98, 1.04]); q_ = ss(h - 90, h - 25, np.arange(h, dtype=np.float32))[:, None, None]; a = a * (1 - q_) + np.median(a[h - 90:h - 25].reshape(-1, 3), 0) * q_
    return np.dstack([a, np.ones(a.shape[:2], np.float32)]).astype(np.float32)
BG = {}
def base(k):
    if k not in BG:
        key, tb, card, hide = PAGE[k]; a = cv2.imread(A + f"/../s065_mirror/{key}.png")
        if key == "mopd": a = a[:, int(.045 * a.shape[1]):]  # no arxiv stamp at the side
        a = cv2.resize(a, (1000, int(1000 * a.shape[0] / a.shape[1])), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; a = a ** 1.7 * np.float32([.86, .91, .93]); h = a.shape[0]
        for x0, y0, x1, y1 in hide: a[int(y0 * h):int(y1 * h), int(x0 * 1000):int(x1 * 1000)] = np.float32([.86, .91, .93])  # nobody's email goes in the film
        bg = T3.bgdark(1.35, 1130, 640, 1, 5) * .60; bg = T3.add_light(bg, 1150, 560, 900, 560, (.42, .66, .95), .09); BG[k] = bg, np.ascontiguousarray(a), (key, tb), note(card)
    return BG[k]
def paper(f, k, i, cx, w, z=1.):  # the page on its rod. z = how close the camera is
    _, a, kk, _ = base(k); t = page_tex(kk, a, i); W_ = w * z; h = W_ * t.shape[0] / t.shape[1]; top = 84 * z; x = cx * z; f = T3.put(f, t, (x, top + h / 2), W_, (0, 0, 0), .93, 22); q = lambda v: int(round(v))
    for m, c, y0, y1 in ((34, (.05, .03, .06), -16, 12), (29, (.16, .27, .46), -11, 7), (29, (.30, .46, .70), -11, -5)): cv2.rectangle(f, (q(x - W_ / 2 - m * z), q(top + y0 * z)), (q(x + W_ / 2 + m * z), q(top + y1 * z)), c, -1)
    return f
def summary(f, k, i, cx, w):  # big beside the page first, then it goes under the page
    if i < 12: return f
    m = ss(38, 58, i); e = 1 - (1 - min(1, (i - 12) / 7.)) ** 3
    if i < 40: [cv2.line(f, (q, 0), (q, max(1, 372 - int(700 * (1 - e)))), (.10, .13, .18), 5, cv2.LINE_AA) for q in (1040, 1716)]  # it hangs on two cords from the beam
    x = 1378 + (cx + 10 - 1378) * m; y = 470 + (500 - 470) * m - 700 * (1 - e); return T3.put(f, base(k)[3], (x, y), 880 + (w * .96 - 880) * m, (0, 0, .015 - .035 * m), 1. - .06 * m, 26)
def room(k, i, cx, w): f = base(k)[0].copy(); return f if close(i)[0] > 0 else summary(paper(f, k, i, cx, w), k, i, cx, w)
def gag(k, i): g = (i - G0) * SP[k]; return min(NG[k] - 1, int(g)) if g > 0 else (i // 6 % 2) * 2  # which moment of the joke this frame shows. before it starts he only fidgets
def finish(k, i, cx, w, f, z, px, py):
    u, z1 = close(i); f = f.astype(np.float32); f = summary(paper(cam(f, z1, 0, 0) * (1 - .45 * u), k, i, cx, w, z1), k, i, cx, w) if u > 0 else cam(f, z, px, py)
    save(k, i, dust(f, i, 0, 1900, 100, 900, .3) * VIG * (ss(-1, 5, i) if k == "a" else 1))
def a_():
    cx, k, rx, mx = 1085, .47, 740, 1590
    for i in range(*map(int, os.environ.get("RG", f"0:{LEN[chr(97)]}").split(":"))):
        n_ = i; i = gag("a", i); f = room("a", n_, 318, 520); f, G = stand_mirror(f, "one", mx, FL + 14, .70); q = G[0]; w1 = ss(3, 12, i); cr = np.clip((i - 26) / 4, 0, 1); w4 = ss(32, 40, i); w6 = ss(42, 55, i)
        s = sheet([("2 + 2 =", 22, 76, INK, 1), ("5", 268, 76, INK, w1)] + ([("/=/", 258, 150, LIM, cr)] if cr > 0 else []) + [("3 + 3 =", 22, 196, INK, ss(0, 1, i)), ("6", 268, 196, INK, w6)]); f = easel(f, s, cx, 520, 300)
        if w4 > 0: g4 = Image.new("RGBA", (70, 100), (0, 0, 0, 0)); seg(ImageDraw.Draw(g4), "4", 0, 4, 0, 78, LIM, w4); f = lay(f, tex(g4), cx + 108, 520 + 40, 60, lit=1.)
        out = ss(19, 25, i) * (1 - ss(41, 46, i)); tx = q[0] + 178 - 62 * out; u = body("teach", i, tx, q[3] + 6, k * 1.08, True, True); hx, hy = at("teach", i, "r", tx, q[3] + 6, k * 1.08, True); lx, ly = at("teach", i, "l", tx, q[3] + 6, k * 1.08, True)
        f = inside(f, u, q, (hy - 90, hy + 100)); ans = sheet([("2 + 2 = 4", 26, 30, LIM, 1), ("3 + 3 = 6", 26, 130, LIM, 1)], 370, 240)
        L = lay(np.zeros((H, W, 3), np.float32), ans, lx - 4, ly + 26, 146, .05); f = np.where((L.sum(2, keepdims=True) > 0) & ((xx > q[0]) & (xx < q[2]))[..., None], L, f)
        f = pen(f, hx, hy, -1, (.10, .85, .60) if 18 < i < 44 else (.10, .09, .12)) if hx < q[0] - 10 or i < 14 else f
        rx = 740 + 105 * (ss(1, 9, i) * (1 - ss(12, 17, i)) + ss(39, 52, i) * (1 - ss(55, 60, i))); f = shade(f, rx, FL, k); v = body("pupil", i, rx, FL, k); f = D.over(f, v); hx, hy = at("pupil", i, "r", rx, FL, k, False); f = pen(f, hx, hy, 1, l=120) if i < 58 else f
        finish("a", n_, 318, 520, f, 1.0 + .035 * ez((n_ - 58) / 80.), 760, 620)
SUM = [("2 + 2 = 5", 22, 20), ("3 + 3 = 6", 22, 108), ("4 + 4 = 9", 22, 196)]
def b_():
    cx, k, rx, mx = 1085, .47, 740, 1590; full = lambda u: sheet(([("[]", 10, 112, LIM, u)] if u > 0 else []) + [(t, x, y, INK, 1) for t, x, y in SUM], 350, 296)
    for i in range(*map(int, os.environ.get("RG", f"0:{LEN[chr(98)]}").split(":"))):
        n_ = i; i = gag("b", i); f = room("b", n_, 318, 520); f, G = stand_mirror(f, "one", mx, FL + 14, .70); q = G[0]; f = easel(f, full(0) if i < 13 else None, cx, 520, 300); tx = q[0] + 180; ky = k * 1.08
        u = body("catch", i, tx, q[3] + 6, ky, True, True); f = inside(f, u, q, (560, 860)); a_, b2 = at("catch", i, "l", tx, q[3] + 6, ky, True), at("catch", i, "r", tx, q[3] + 6, ky, True)
        f = shade(f, rx, FL, k); f = D.over(f, body("rage", i, rx, FL, k)); hx, hy = at("rage", i, "r", rx, FL, k, False)
        cat = (tx - 30, (a_[1] + b2[1]) / 2 - 30)
        if 13 <= i < 18: f = lay(f, full(0), hx + 20, hy - 20, 240, .3 * (i - 15), 1., .8)
        elif 18 <= i < 21: t = (i - 17) / 4.; f = lay(f, full(0), hx + (cat[0] - hx) * t, hy + (cat[1] - hy) * t - 160 * 4 * t * (1 - t) * .5, 236, 1.1 * t * 2.6, 1., .85)
        elif i < 13: pass
        elif i < 36: m = ss(27, 33, i); f = lay(f, full(m), cat[0], cat[1], 232, .03 * math.sin(i)); f = pen(f, b2[0], b2[1], 1, (.10, .85, .60), min(150, 60 + 200 * m)) if 26 <= i < 35 else f
        else:  # the strip is kept, the rest goes
            z = full(1.); t = i - 36; y0, y1 = 104, 198; e = ez(t / 7.); px, py = cat[0] + (cx - cat[0]) * e, cat[1] + (600 - cat[1]) * e
            fall = f
            for part, d in ((z[:y0], -1), (z[y1:], 1)): fall = lay(fall, part, cat[0] + d * 34 + 5 * d * t, cat[1] + d * 54 + 3 * t + 2.2 * t * t, 232, d * .11 * t, lit=.6)
            f = np.where(((xx > q[0]) & (xx < q[2]) & (yy < q[3]))[..., None], fall, f)
            f = lay(f, z[y0:y1], px, py, 232 + 58 * e, -.04 * (1 - e), lit=.98)
        finish("b", n_, 318, 520, f, 1.0 + .03 * ez((n_ - 58) / 70.), 760, 640)
def plate(t, on): im = Image.new("RGBA", (300, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 299, 89), 10, (9, 8, 11, 255)); d.rounded_rectangle((7, 7, 292, 82), 6, (186, 232, 40, 255) if on else (120, 106, 88, 255)); d.text((150, 44), t, font=fnt(62), fill=(18, 15, 20, 255), anchor="mm"); return tex(im)
P2, P3 = 118, 194  # from here on the second question, the third
def c_():  # a sum: math. a line of code: code. and at last a question for search
    cx, k, rx, mx = 852, .40, 590, 1435
    for n_ in range(*map(int, os.environ.get("RG", f"0:{LEN[chr(99)]}").split(":"))):
        i = gag("c", n_); g2 = min(59, max(0, int((n_ - P2) * .80))); two = n_ >= P2; g3 = min(69, max(0, int((n_ - P3) * .80))); tri = n_ >= P3
        f = room("c", n_, 262, 450); f, G = stand_mirror(f, "three", mx, FL + 14, .485); w1, cr, w2 = ss(2, 10, i), np.clip((i - 23) / 3, 0, 1), ss(27, 35, i)
        s1 = sheet([("7 x 8", 62, 2, INK, 1), ("=", 30, 88, INK, 1), ("54", 100, 88, INK, w1)] + ([("/=/", 116, 160, LIM, cr)] if cr > 0 else []) + [("56", 100, 176, LIM, w2)], 270, 270); land = g2 >= 37
        s2 = sheet([("print(", 24, 30, INK, ss(3, 11, g2)), ('"hi"', 40, 136, INK, ss(11, 19, g2))] + ([(")", 196, 136, LIM, 1)] if land else []), 270, 270); f = easel(f, s1, cx, 560, 210)
        if two: e = min(1, (n_ - P2 + 1) / 5.); f = lay(f, s2, cx, 560 + 105 - 330 * (1 - e) ** 2, 210, -.10 * (1 - e), sy=1.05 if e == 1 and n_ - P2 < 6 else 1.)  # the next sheet drops in front
        if tri:
            e = min(1, (n_ - P3 + 1) / 5.); stuck = g3 >= 42; s3 = Image.new("RGBA", (270, 270), (226, 217, 198, 255)); d3 = ImageDraw.Draw(s3); d3.text((135, 40), "capital of", font=fnt(47), fill=INK, anchor="mm"); d3.text((135, 92), "australia?", font=fnt(47), fill=INK, anchor="mm"); seg(d3, "sydney", 0, 46, 122, 56, INK, ss(4, 16, g3)); d3.rectangle((0, 0, 269, 269), outline=(12, 10, 14, 255), width=5)
            f = lay(f, tex(s3), cx, 560 + 105 - 330 * (1 - e) ** 2, 210, .10 * (1 - e), sy=1.05 if e == 1 and n_ - P3 < 6 else 1.)
        for j, (n, w) in enumerate(((("pushed" if tri else "rest" if two else "lean"), "math"), (("looker" if tri else "coder" if two else "huff"), "code"), (("seeker" if tri else "sulk"), "search"))):
            t = g3 if tri else g2 if two and j < 2 else min(47, g2) if two else i; q = G[j]; o = ss(17, 22, i) * (1 - ss(37, 42, i)) if j == 0 and not two else 0; kk = .30; tx = (q[0] + q[2]) / 2 + (14 if j == 0 else 0) - 26 * o; run = ss(25, 38, g3) if tri and j == 2 else 0; tx = tx + ((G[0][0] + G[0][2]) / 2 - 22 - tx) * run + (46 * ss(29, 34, g3) if tri and j == 0 else 0); u = body(n, t, tx, q[3] + 4, kk, True, True)
            on = (j == 0 and i >= 13 and g2 < 16) or (j == 1 and g2 >= 16 and g3 < 14) or (j == 2 and g3 >= 14); dim = ss(16, 22, i) * (1 - ss(12, 18, g2)) if j == 1 else ss(16, 22, i) * (1 - (ss(0, 2, g2) if two else 0)) + (ss(20, 27, g2) if two else 0) if j == 2 else ss(16, 22, g2) * .6; dim = (0 if j == 2 and g3 >= 13 else dim * .5) if tri else dim; u[..., :3] *= 1 - .25 * min(1, dim)
            hx, hy = at(n, t, "r", tx, q[3] + 4, kk, True); f = inside(f, u, q, (hy - 60, hy + 70) if j == 0 and not two else None) if not (tri and j == 2) else through(f, u, G, (hy - 70, hy + 90) if g3 >= 38 else None); f = lay(f, plate(w, on), (q[0] + q[2]) / 2, q[1] - 22, 128, lit=.95)
            f = pen(f, hx, hy, -1, (.10, .85, .60)) if j == 0 and 18 <= i < 40 and not two else f
            if j == 1 and 22 <= g2 < 30: br = (hx, hy - 26)
            if tri and j == 2: sk = (hx, hy)
        if tri and g3 >= 25:  # the strip he looked up
            im = Image.new("RGBA", (300, 84), (240, 234, 220, 255)); d4 = ImageDraw.Draw(im); d4.rectangle((0, 0, 299, 83), outline=(12, 10, 14, 255), width=6); d4.rectangle((12, 12, 287, 71), fill=(178, 226, 44, 255)); d4.text((150, 41), "canberra", font=fnt(58), fill=INK, anchor="mm"); T_ = tex(im); e = ss(38, 42, g3); hit = 1 + .25 * math.exp(-(g3 - 42) / 2.) if g3 >= 42 else 1; sx_, sy_ = sk[0] - 34, sk[1] - 34; wd = 104 + 106 * e
            L = lay(np.zeros((H, W, 3), np.float32), T_, sx_ + (cx + 2 - sx_) * e, sy_ + (744 - sy_) * e, wd * hit, (-.25 + .06 * math.sin(g3 * 1.6)) * (1 - e) - .04 * e, lit=.95); vis = (L.sum(2) > 0) & (((xx > G[0][0]) & np.any([(xx > g_[0]) & (xx < g_[2]) for g_ in G], 0)) if g3 < 34 else True); f = np.where(vis[..., None], L, f)
        if tri and 42 <= g3 < 47: [cv2.line(f, (int(cx + 118 * math.cos(a_)), int(744 + 52 * math.sin(a_))), (int(cx + (140 + 7 * (g3 - 42)) * math.cos(a_)), int(744 + (74 + 7 * (g3 - 42)) * math.sin(a_))), (.20, .85, .65), 4, cv2.LINE_AA) for a_ in np.linspace(0, 6.28, 12, endpoint=False)]
        if 22 <= g2 < 37:  # the bracket, in his hand, then over the mirror frame onto the sheet
            t = np.clip((n_ - P2 - 30 / .8) / ((37 - 30) / .8), 0, 1); x0, y0 = br; x1, y1 = cx - 105 + 210 / 270. * 210, 560 + 210 / 270. * 180; b4 = Image.new("RGBA", (60, 110), (0, 0, 0, 0)); seg(ImageDraw.Draw(b4), ")", 0, 14, 0, 78, LIM); f = lay(f, tex(b4), x0 + (x1 - x0) * t, y0 + (y1 - y0) * t - 230 * 4 * t * (1 - t), 48 + 40 * math.sin(t * math.pi) + 6 * t, 6.28 * t, lit=1.15)
        if land and g2 < 42: [cv2.line(f, (int(cx + 62 + 30 * math.cos(a_)), int(700 + 40 * math.sin(a_))), (int(cx + 62 + (44 + 5 * (g2 - 37)) * math.cos(a_)), int(700 + (56 + 6 * (g2 - 37)) * math.sin(a_))), (.20, .85, .65), 4, cv2.LINE_AA) for a_ in np.linspace(-1.2, 1.2, 5)]
        an, at_ = ("nodder", i) if not two else ("write", g2 % 24) if g2 < 20 else ("nodder", min(34, g2 - 3)) if g2 < 42 else ("pupil", min(71, 16 + g2))
        if tri: an, at_ = ("write", g3 % 24) if g3 < 18 else ("nodder", min(34, g3)) if g3 < 47 else ("nodder", min(47, g3 - 11))
        f = shade(f, rx, FL, k); f = D.over(f, body(an, at_, rx, FL, k)); hx, hy = at(an, at_, "r", rx, FL, k, False); f = pen(f, hx, hy, 1) if (i < 36 and not two) or (two and not tri and g2 < 40) or (tri and g3 < 46) else f
        finish("c", n_, 262, 450, f, 1.0 + .03 * ez((n_ - 58) / 200.), 700, 640)
if __name__ == "__main__": [globals()[q + "_"]() for q in sys.argv[1:]]
