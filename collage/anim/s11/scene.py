"""scene 11, november: the titan.  python3 s11/scene.py s h t g w q b y   (RG=from:to for a part)
s his sao page. h the giant waits, then he does not. t his tiny-prl page. g the giant has to fit into a laptop. w wordle, zero percent. q the pull request. b free, too early. y the two of them. the version with the hourglasses is in scene_hourglass.py"""
import importlib.util, json, os, sys
S11 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(S11); _s = importlib.util.spec_from_file_location("s10", A + "/s10/scene.py"); N = importlib.util.module_from_spec(_s); _s.loader.exec_module(N)
K, J, D, W, H, ss, xx, yy, VIG, math, np, cv2, cam, ez, fnt, TYPE, tex, lay, dust, flick, card, card1, stand, sweep, pencil, INKC, CREAM, Image, ImageDraw = [getattr(N, n) for n in "K J D W H ss xx yy VIG math np cv2 cam ez fnt TYPE tex lay dust flick card card1 stand sweep pencil INKC CREAM Image ImageDraw".split()]
P = A + "/../s11_titan/"; R = S11 + "/raw"; LEN = dict(s=48, h=120, t=38, g=100, w=100, q=38, b=112, y=44); ORD = {k: f"{i + 1:02d}{k}" for i, k in enumerate(LEN)}
def frames(k): return range(*map(int, os.environ.get("RG", f"0:{LEN[k]}").split(":")))
def save(k, i, f, fade=1.): cv2.imwrite(f"{R}/{ORD[k]}_{i:03d}.png", (np.clip(f * VIG * fade, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def rd(n): return cv2.resize(cv2.imread(P + n + ".png")[..., :3].astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA)
def cutout(n): a = cv2.imread(P + n + ".png", -1).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]; return a
SRC = dict(rush="s10", carry="s9", snooze="s9", tapper="s9", tick_="s10"); HJ = {}
def body(n, i, x, y, k, flip=False, rot=0., L0=(.70, .86, .98), L1=(.40, .42, .46), on=1.):
    u = D.warp(D.act(n, i, SRC.get(n, "s11")), k, 1024, 1080, x, y, rot, flip); c = u[..., :3]; own = np.clip((c.max(2) - .72) / .12, 0, 1) * ((c[..., 1] - c[..., 0] > .35) | (np.minimum(c[..., 0], c[..., 2]) - c[..., 1] > .30)); own = own[..., None]; w = np.clip((y - yy) / (800 * k), 0, 1)[..., None]; L = np.float32(L0) * w + np.float32(L1) * (1 - w); return np.dstack([c * (L * (1 - own) + own) * on, u[..., 3:]])
def hands(n, i, x, y, k, flip):
    if n not in HJ: HJ[n] = json.load(open(f"{A}/{SRC.get(n, 's11')}/hands/{n}.json"))
    return [(x + (h[0] - 1024) * k * (-1 if flip else 1), y + (h[1] - 1080) * k) for h in HJ[n][str(i // 2 * 2)]]
PG = {}
def page(n):
    if n not in PG: a = cv2.imread(P + "pages/" + n + ".png").astype(np.float32) / 255; PG[n] = np.clip((a - .03) * 1.45 + .055, 0, 1)
    return PG[n]
def mark(a, boxes, u): m = sweep(a.shape, boxes, u); l = a.max(2, keepdims=True); return a * (1 - m) + m * np.clip(N.LIME * .62 * (1 - l) + l * .98, 0, 1)
def crop(n, x, y, w, h, boxes=(), u=0.):
    a = page(n)[2 * y:2 * (y + h), 2 * x:2 * (x + w)].copy()
    if n == "sao": a[2 * 1195 + 132 - 2 * y:2 * 1195 + 192 - 2 * y, 280 + 1457 - 2 * x:280 + 1580 - 2 * x] = a[12, 12]  # "And in" belongs to the next sentence
    if u > 0: a = mark(a, [(2 * (b[0] - x), 2 * (b[1] - y), 2 * b[2], 2 * b[3]) for b in boxes], u)
    cv2.rectangle(a, (0, 0), (a.shape[1] - 1, a.shape[0] - 1), (.20, .24, .28), 5); return np.dstack([a, np.ones(a.shape[:2], np.float32)]).astype(np.float32)
def pageview(n, cx, cy, sc, sx, sy, blur=0.): f = cv2.warpAffine(page(n), np.float32([[sc / 2, 0, sx - cx * sc], [0, sc / 2, sy - cy * sc]]), (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); return cv2.blur(f, (1, 1 + 2 * int(blur / 4))) if blur > 6 else f
SX, SY, SW, SH = 1375, 634, 723, 436
def y_():  # ok. good work. two arms, counted
    b = rd("bump"); dx = 40; b = np.hstack([b[:, dx:], np.repeat(b[:, -1:], dx, 1)]); k = .50; X, Y = 1385 - dx + 247, 988
    for i in frames("y"): t = i - 9; an, g = ("peer", i) if t < 0 else ("fist", min(35, t)); f = K.shade(b.copy(), X, Y, k); f = D.over(f, body(an, g, X, Y, k, True)); sh = 4 * math.exp(-(i - 23) / 1.8) * math.cos((i - 23) * 2.4) if i >= 23 else 0; off = 1. if i < 37 else .45 if i == 38 else 0.; save("y", i, dust(cam(np.roll(f, int(round(sh)), 0).astype(np.float32), 1.0 + .05 * i / 44., 1150, 700), i, 0, 1900, 100, 900, .5), off * flick(i))

# ---- pages: the title stands still, then down to one sentence, and only the sentence stays
def scrollpage(k, n, c0, box, marks, hold, sc=1420 / 780., y1=170, title=()):
    x, y, w, h = box; cx1, cy1 = x + w / 2, y + h / 2; s1 = 1420. / w; e = LEN[k]
    for i in frames(k):
        e_ = lambda j: ez((j - hold) / 16.); u = e_(i); cx, cy = c0[0] + (cx1 - c0[0]) * u, c0[1] + (cy1 - c0[1]) * u; s_ = sc + (s1 - sc) * u; sy = 500 + (y1 - 500) * u; f = pageview(n, cx, cy, s_, 960, sy, abs(cy1 - c0[1]) * s_ * (e_(i + 1) - u)); q = ss(e - 11, e - 3, i); f = f * (1 - q) + lay(np.zeros_like(f), crop(n, *box), 960, y1, 1420, lit=1.) * q; save(k, i, dust(f.astype(np.float32), i, 0, 1900, 100, 900, .3), ss(-3, 4, i))
SAOB = (150, 1202, 780, 92); SAOM = [(488, 1237.7, 349, 20)]
def s_(): scrollpage("s", "sao", (540, 250), SAOB, SAOM, 22)
PRB = (24, 188, 1060, 124)
def q_(): scrollpage("q", "pr", (550, 330), PRB, [], 10, 1.62, 160)
def t_(blank=1):  # his own page. the title, and one line under it
    a = page("tiny"); a[:, :2 * 338] = a[200:201, 20:21]
    for i in frames("t"): u = i / 38.; f = pageview("tiny", 640, 330, 1.72 + .10 * u, 960, 520); m = sweep(f.shape, [(960 + (356 - 640) * (1.72 + .10 * u), 520 + (155 - 330) * (1.72 + .10 * u), 378 * (1.72 + .10 * u), 25 * (1.72 + .10 * u))], ss(10, 22, i)); l = f.max(2, keepdims=True); f = f * (1 - m) + m * np.clip(N.LIME * .62 * (1 - l) + l * .98, 0, 1); save("t", i, dust(f.astype(np.float32), i, 0, 1900, 100, 900, .3), ss(-3, 4, i))
# ---- the hall
CR = {}
def crate(f, x, y, w, r=0., lit=1.):
    if "c" not in CR: im = Image.new("RGBA", (200, 160), (12, 10, 14, 255)); d = ImageDraw.Draw(im); d.rectangle((8, 8, 191, 151), fill=(150, 112, 72, 255)); [d.line((8, y_, 191, y_), fill=(84, 58, 40, 255), width=6) for y_ in (54, 104)]; [d.rectangle((x_, 8, x_ + 22, 151), fill=(176, 134, 88, 255), outline=(60, 42, 30, 255), width=4) for x_ in (20, 158)]; CR["c"] = tex(im)
    return lay(f, CR["c"], x, y, w, r, lit=lit)
FC = (960, 494)
def h_():  # everybody is here. almost
    A_, B_ = rd("hall"), rd("awake"); c1, c2 = card(["wait for", "all four"], 420, 230, 88), card(["go when", "you're done"], 420, 230, 72); k, FY = .235, 1006; X = [705, 838, 985, 1158]; TH = [72, 90, 97, 112]; BOOM = 84
    for i in frames("h"):
        wake = i >= BOOM; f = (B_ if wake else A_).copy(); on = ss(4, 34, i); lit_ = 1. if wake else .55 + .45 * on
        if wake: p = 1 + .5 * math.exp(-(i - BOOM) / 5.) + .05 * math.sin(i * .7); f = f + np.exp(-((xx - FC[0]) ** 2 + (yy - FC[1]) ** 2) / 360. ** 2)[..., None] * np.float32([.02, .12, .24]) * p
        if i < 80:  # the sign hangs on the furnace door
            fl = (i - 56) / 7.; s1 = abs(math.cos(math.pi * min(1, max(0, fl)))); f = lay(f, c2 if fl > .5 else c1, FC[0], FC[1] + (0 if i < 72 else 3.2 * (i - 72) ** 2), 262, .02 * math.sin(i * .3) + (.05 * (i - 72) if i > 72 else 0), 1, max(.04, s1), lit=.80)
        for n, x in enumerate(X):
            L_ = dict(L0=(.60, .72, .86), L1=(.34, .34, .42)) if not wake else dict(L0=(.42, .78, 1.10), L1=(.26, .34, .44)); cx, cy = x, FY - 815 * k - 16
            if n < 3:
                if i < TH[n] - 8: a, g = "carry", 0 if i % 26 < 20 or n == 1 else 2; x += 0; a, g = "carry", (0 if (i + 7 * n) % 30 < 22 else 6)
                else: a, g = "toss", min(23, i - TH[n] + 8)
            elif i < 62: a, g = "snooze", (i // 2 * 2) % 40
            elif i < 80: a, g = "snooze", min(58, 40 + (i - 62))
            else: a, g = ("carry", (i * 2) % 12) if i < TH[3] - 8 else ("toss", min(23, i - TH[3] + 8)); x = 1158 - 70 * ss(80, 104, i)
            f = K.shade(f, x, FY, k); f = D.over(f, body(a, g, x, FY, k, False if n < 2 else True, on=.45 + .55 * on, **L_)); hh = hands(a, g, x, FY, k, False if n < 2 else True)
            if i < TH[n]: f = crate(f, (hh[0][0] + hh[1][0]) / 2, min(hh[0][1], hh[1][1]) - 24, 66, 0., .55 + .3 * on) if a != "snooze" else crate(f, x + 4, FY - 815 * k - 10 + (8 if g % 16 < 8 else 0), 74, .06, .7)
            elif i < TH[n] + 12: u = (i - TH[n]) / 12.; f = crate(f, x + (FC[0] - x) * u, FY - 190 + (FC[1] - FY + 190) * u - 330 * u * (1 - u), 74 * (1 - .55 * u), 5 * u, 1.)
        for t in TH[1:]:
            v = i - t - 12
            if 0 <= v < 10: f = f + np.exp(-((xx - FC[0]) ** 2 + (yy - FC[1]) ** 2) / (110. + 26 * v) ** 2)[..., None] * np.float32([.10, .36, .55]) * (1 - v / 10.)
        f = f * (ss(0, 26, i) if i < 30 else 1.); sh = 13 * math.exp(-(i - BOOM) / 5.) * math.cos((i - BOOM) * 2.1) if wake else 0; z = 1.0 + .05 * ez(i / 84.) if not wake else 1.12 - .07 * ez((i - BOOM) / 30.); pn = ez((i - 36) / 10.) - ez((i - 51) / 8.); f = cam(np.roll(f, int(sh), 0).astype(np.float32), z + 1.15 * pn, 960 + 180 * pn, 620 + 420 * pn)
        if i < 40: o = 1 - ss(32, 39, i); c = crop("sao", *SAOB, SAOM, ss(6, 18, i)); c = c * o; f = lay(f, c, 960, 170, 1420, lit=1.)
        save("h", i, dust(f, i, 0, 1900, 100, 900, .8))
# ---- and now into a laptop
def screen(f, img, sx=1., sy=1., on=1.):  # something on his screen
    s_ = cv2.resize(img, (SW + 2, SH + 2), interpolation=cv2.INTER_AREA); c = np.zeros_like(s_); M = np.float32([[sx, 0, (SW + 2) * (1 - sx) / 2], [0, sy, (SH + 2) * (1 - sy)]]); c = cv2.warpAffine(s_, M, (SW + 2, SH + 2), flags=cv2.INTER_LINEAR); x0, y0 = SX - SW // 2, SY - SH // 2; f = f.copy(); f[y0:y0 + SH + 2, x0:x0 + SW + 2] = c * on; return f
def folded(): return cv2.imread(P + "folded2.png")[..., :3].astype(np.float32) / 255
def warm(f, u): return f + (np.exp(-((xx - SX) / 620) ** 2 - ((yy - SY) / 420) ** 2)[..., None] * np.float32([.015, .055, .10])) * u
def g_():  # he is a little too big
    B, F_, AR = rd("lap"), folded(), cutout("arm"); fade = np.clip((1622 - np.arange(AR.shape[1])) / 420., 0, 1)[None, :, None]; AR[..., :3] *= np.float32([.84, .94, 1.]); AR = AR * np.minimum(1, fade * 1.6); gl = np.exp(-((np.mgrid[0:SH, 0:SW][1] - SW / 2) / 260.) ** 2 - ((np.mgrid[0:SH, 0:SW][0] - SH / 2) / 170.) ** 2)[..., None].astype(np.float32) * np.float32([.05, .36, .66])
    for i in frames("g"):
        f = B.copy(); on = ss(2, 9, i) * (1 + .06 * math.sin(i * 1.3)); IN = 60
        if i < IN: f = screen(f, gl * on); f = warm(f, .7 * on)
        else:
            t = (i - IN) / 24.; w_ = math.exp(-t * 5) * math.cos(t * 26); f = screen(f, F_, 1 - .10 * w_, 1 + .12 * w_, 1.); f = warm(f, 1.); f = f * 1.
        if 8 <= i < IN: q = .20 + .22 * ez((i - 8) / 8.) if i < 24 else .42 - .05 * ss(28, 50, i) - .012 * math.sin(i * 1.05) * (28 < i < 50) - .20 * ez((i - 50) / 7.); f = D.over(f, D.warp(AR, q, 1600, 170, SX + 20, SY - 20) * (ss(7, 11, i) * (1 - ss(53, 57, i))))
        if 24 <= i < IN + 40:
            if i < 52: tip = SX + 20 - (1600 - 300) * (.42 if i < 28 else .42 - .05 * ss(28, 50, i)); x = tip - 78 + 260 * 0; x = max(x, 700); a, g = ("shove", i % 12); f = K.shade(f, x, 1012, .40); f = D.over(f, body(a, g, x, 1012, .40))
            else: x = 720; a, g = "clap", (i - 52) % 12; f = K.shade(f, x, 1012, .40); f = D.over(f, body(a, g, x, 1012, .40)) if i >= 60 else D.over(f, body("huh", 14, x, 1012, .40))
        elif i >= IN + 40: f = f
        if i >= 72: u = ss(72, 78, i); c = crop("tiny", 712, 430, 362, 146, [(728, 526.6, 105.6, 14), ], ss(80, 90, i)); f = lay(f, c * u, SX, 228 + 20 * (1 - u), 700, lit=1.)
        sh = 10 * math.exp(-(i - 20) / 3.) * math.cos((i - 20) * 2.2) if 20 <= i < 40 else 8 * math.exp(-(i - IN) / 3.) * math.cos((i - IN) * 2.2) if i >= IN else 0; z = 1.03 + .10 * (ez((i - 2) / 20.) - ez((i - 52) / 14.)); save("g", i, dust(cam(np.roll(f, int(sh), 0).astype(np.float32), z, 1180, 700), i, 0, 1900, 100, 900, .5))
GU = ["HELLO", "WORLD", "MODEL", "LEARN", "WORDS", "SORRY"]; PR_ = [8, 20, 30, 39, 47, 54]
def w_():  # and all of that to guess one word
    PX = cutout("press"); PX[..., :3] *= np.float32([.84, .94, 1.]); B, F_ = rd("laugh"), folded()
    for i in frames("w"):
        if i < 64:
            f = np.zeros((H, W, 3), np.float32) + np.float32([.030, .028, .034]); f = f + np.exp(-((xx - 1500) / 800) ** 2 - ((yy - 200) / 600) ** 2)[..., None] * np.float32([.01, .045, .08]); T_, GP = 128, 12; X0, Y0 = 470, 108; im = Image.new("RGBA", (5 * (T_ + GP), 6 * (T_ + GP)), (0, 0, 0, 0)); d = ImageDraw.Draw(im); n = sum(i >= p + 2 for p in PR_)
            for r_ in range(6):
                for c_ in range(5):
                    x, y = c_ * (T_ + GP), r_ * (T_ + GP); lt = r_ < n; typ = r_ == n and r_ < 6 and i >= (PR_[r_ - 1] + 3 if r_ else 0) + c_ * (1.1 if r_ < 3 else .7); op = 1. if not (lt and r_ == n - 1) else min(1, max(0, (i - PR_[r_] - 2 - c_ * .8) / 2.)); full = lt and op >= 1; d.rectangle((x, y, x + T_, y + T_), fill=(92, 88, 98, 255) if full else (22, 20, 26, 255), outline=(92, 88, 98, 255), width=5)
                    if lt or typ: d.text((x + T_ / 2, y + T_ / 2 + 6), GU[r_][c_], font=J.ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-Bold.otf", 84), fill=(238, 232, 222, 255), anchor="mm")
            f = D.over(f, D.warp(tex(im), 1., 0, 0, X0, Y0)); near = min(abs(i - p) for p in PR_); dn = max(0., 1 - near / 3.); kx, ky = 1330, 905; im = Image.new("RGBA", (300, 130), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 14, 299, 129), 18, fill=(10, 9, 12, 255)); o_ = int(8 * dn); d.rounded_rectangle((5, 4 + o_, 294, 108 + o_), 16, fill=(126, 120, 128, 255)); d.text((150, 62 + o_), "enter", font=TYPE(60), fill=(26, 22, 28, 255), anchor="mm"); f = lay(f, tex(im), kx, ky, 236, lit=.9); tr = .012 * math.sin(i * 2.7) * (1 - dn)
            f = D.over(f, D.warp(PX, .80, 822, 1100, kx + 20, ky - 40 - 120 * (1 - dn) + 7 * dn, tr)); save("w", i, dust(cam(f.astype(np.float32), 1.0 + .05 * i / 64., 960, 560), i, 0, 1900, 100, 900, .4))
        else:
            f = screen(B.copy(), F_, 1, 1, .85); f = warm(f, .9); u = min(1, (i - 64) / 4.); f = lay(f, card(["0%"], 400, 250, 210), SX, 610, 330 * (1 + .9 * (1 - ez(u))), -.05, lit=.97); c = crop("tiny", 344, 1129, 742, 36, [(745.5, 1137.3, 248.5, 19)], ss(72, 82, i)); f = lay(f, c, 1370, 200, 1010, lit=1.) if i >= 68 else f
            x = 975; f = K.shade(f, x, 1012, .36); f = D.over(f, body("clap", (i - 64) % 12, x, 1012, .36, True)); sh = 9 * math.exp(-(i - 64) / 3.) * math.cos((i - 64) * 2.2); save("w", i, dust(cam(np.roll(f, int(sh), 0).astype(np.float32), 1.0 + .04 * ez((i - 64) / 36.), 900, 560), i, 0, 1900, 100, 900, .5))
# ---- free
def note2(a, b, u1=0., u2=0., lime=0): im = Image.new("RGBA", (430, 250), (176, 220, 60, 255) if lime else CREAM); d = ImageDraw.Draw(im); [(d.rectangle((30, y + 34, 30 + 370 * u, y + 44), fill=INKC) if u > 0 else None, d.text((215, y), t, font=fnt(78), fill=INKC, anchor="mm")) for t, y, u in ((a, 72, u1), (b, 172, u2))]; d.rectangle((0, 0, 429, 249), outline=(12, 10, 14, 255), width=7); return tex(im)
def boxy(f, x, y, front=True):  # the slot: one note at a time
    im = Image.new("RGBA", (420, 130), (12, 10, 14, 255)); d = ImageDraw.Draw(im); d.rectangle((8, 8, 411, 121), fill=(118, 84, 56, 255)); d.rectangle((8, 8, 411, 26), fill=(150, 110, 74, 255)); [d.ellipse((x_, 60, x_ + 14, 74), fill=(30, 22, 18, 255)) for x_ in (26, 380)]; return lay(f, tex(im), x, y, 420, lit=.92)
def b_():  # he said free after half of it
    B = N.desk(1.55, 800, 960); k, XA, XB, BY = .60, 545, 1500, 975; fr = card1("free!", 96, 60); FIX = [(602.9, 825.6, 83, 19), (129, 847.5, 131.6, 19)]
    for i in frames("b"):
        s2 = i >= 58; j = i - 58 if s2 else i; f = B.copy(); f = K.shade(f, 960, BY, .9); S0, SW_ = (20, 27) if s2 else (13, 20); one, two = (0, 10) if s2 else (0, 26); r1 = ss(one, one + 9, j); r2 = ss(two, two + 9, j); new = j >= SW_ + 3
        ny = 760 + (260 * ss(SW_ - 1, SW_ + 3, j) if not new else 260 * (1 - ss(SW_ + 3, SW_ + 7, j))); t = note2("buy more", "bananas", 0, r2 if (new and not s2) else 0) if new else note2("meet me at", "the station", r1 if j < S0 + 6 else 0, r2 if s2 else 0); f_0 = f; f = lay(f, t, 960, ny, 400, .01, lit=.95); f[BY - 40:] = f_0[BY - 40:]; f = boxy(f, 960, BY - 55)
        an, g = ("shout", min(19, j - S0 + 6)) if S0 - 6 <= j < S0 + 12 else (("reads", min(23, int((j - two) * 1.2) + 12)) if not s2 and j < 38 and j >= S0 else ("reads", min(23, int(j * 1.15))) if j < S0 else ("huh", min(35, int((j - 38) * 1.7))) if not s2 else ("clap", j % 12))
        f = K.shade(f, XA, BY, k); bd = body(an, g, XA, BY, k); f = D.over(f, bd)
        if S0 + 1 <= j < S0 + 12: h = hands(an, g, XA, BY, k, False)[1]; f = lay(f, fr, h[0] + 6, h[1] - 60, 230, .04 * math.sin(j), lit=.98); f = D.over(f, bd * np.clip((30 - np.hypot(xx - h[0], yy - h[1])) / 3, 0, 1)[..., None])
        dash = ss(SW_ - 4, SW_ + 1, j) - ss(SW_ + 6, SW_ + 13, j); xb = XB - 250 * dash; mv = 0 < dash < 1 or j in range(SW_ - 4, SW_ + 13); a2, g2 = ("carry", (j * 2) % 12) if mv and j < SW_ + 2 else ("toss", min(23, 8 + (j - SW_ - 2) * 2)) if mv else ("carry", 0) if j < SW_ else ("tapper", j % 12); f = K.shade(f, xb, BY, k); f = D.over(f, body(a2, g2, xb, BY, k, True))
        if j < SW_ + 1: hh = hands(a2, g2, xb, BY, k, True); f = lay(f, note2("buy more", "bananas"), (hh[0][0] + hh[1][0]) / 2, min(hh[0][1], hh[1][1]) - 60, 250, .03, lit=.95)
        rs = 36 if not s2 else 24
        if j >= rs: u = ss(rs, rs + 4, j); f = lay(f, note2("meet me at", "the station" if s2 else "bananas", 0, 0, s2), 232, 985 - 104 * (.75 + .25 * u), 330 * (.75 + .25 * u), -.02, lit=.98) if u > 0 else f
        c = crop("pr", *PRB) if not s2 else crop("pr", 118, 812, 578, 62, FIX, ss(1, 14, j)); f = lay(f, c, 960, 160 if not s2 else 150, 1420, lit=1.); fl = math.exp(-j / 1.6) * .5 if s2 else 0; save("b", i, dust((f * (1 + fl)).astype(np.float32), i, 0, 1900, 100, 900, .4), ss(-1, 7, i) if i < 8 else 1.)
if __name__ == "__main__": os.makedirs(R, exist_ok=True); [globals()[q + "_"]() for q in sys.argv[1:]]
