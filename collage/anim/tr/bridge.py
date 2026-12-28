"""what happens between the scenes: nine short bridges.  python3 tr/bridge.py 1 2 ..  (RG=from:to for a part)  -> tr/raw/<n>_###.png, already graded
each one starts on the last clean frame of a scene and ends on the first clean one of the next (tr/ends.py)"""
import importlib.util, os, sys
TR = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(TR)
def load(n): s = importlib.util.spec_from_file_location("m_" + n, f"{A}/{n}/scene.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
Z = load("s14"); C, D, K, G, W, H, ss, xx, yy, math, np, cv2, ez, fnt, tex, lay, INKC, CREAM, Image, ImageDraw, VR, T, mix, body, hands, shake, simple = [getattr(Z, n) for n in "C D K G W H ss xx yy math np cv2 ez fnt tex lay INKC CREAM Image ImageDraw VR T mix body hands shake simple".split()]; post = C.post; S2 = Z.G.K.J if hasattr(Z.G, "K") else None
S2 = load("s2"); G.SRC.update(carry="s9", leap="s6", flat="s7", lamprun="s9", up="s10", tripf="s7", run="s7", wave="s5", cheer="s7", light="s9", faint="s6")
LEN = {1: 86, 2: 51, 3: 57, 4: 88, 5: 57, 6: 122, 7: 56, 8: 82, 9: 82}; IM = {}; R = TR + "/raw"; CO = A + "/../"
def mk(n, f): return IM.setdefault(n, f()) if n not in IM else IM[n]
def E(q): return mk("e" + q, lambda: cv2.imread(f"{TR}/ends/{q}.png").astype(np.float32) / 255)
def frames(k): return range(*map(int, os.environ.get("RG", f"0:{LEN[k]}").split(":")))
def save(k, i, f): f = np.clip(f, 0, 1); f[:60] = 0; f[-60:] = 0; cv2.imwrite(f"{R}/{k}_{i:03d}.png", (f * 255 + .5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def pl(p, tee=False, res=2048):  # a drawing with the look of the film on it
    def go(): o = cv2.imread(CO + p)[..., :3].astype(np.float32) / 255; g = simple(o); return post.tee(o, g) if tee else g
    return mk("p" + p, go)
def cut(p):
    def go(): a = cv2.imread(CO + p, -1).astype(np.float32) / 255; a[..., :3] = simple(a[..., :3]); a[..., :3] *= a[..., 3:]; return a
    return mk("c" + p, go)
def rk(f, n, i, x, y, k, flip=False, rot=0., on=1., shade=True, **q):  # roku, graded by himself
    u = body(n, i, x, y, k, flip, rot, **q); a = np.maximum(u[..., 3:], 1e-3); c = np.clip(u[..., :3] / a, 0, 1); c = post.blush(c, simple(c)) * on; f = K.shade(f, x, y, k) if shade else f; return D.over(f, np.dstack([c * u[..., 3:], u[..., 3:]]).astype(np.float32))
def quad(f, im, q, lit=1., a=1., edge=0.):  # a picture on four corners
    h, w = im.shape[:2]; q = np.float32(q); s = max(np.hypot(*(q[1] - q[0])), np.hypot(*(q[2] - q[3]))) / w
    if s < .6: k = max(.05, s * 1.3); im = cv2.resize(im, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); h, w = im.shape[:2]
    m = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), q); u = cv2.warpPerspective(im[..., :3], m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); b = cv2.warpPerspective(np.ones((h, w), np.float32), m, (W, H), flags=cv2.INTER_LINEAR); b = cv2.GaussianBlur(b, (0, 0), edge) if edge else b; b = b[..., None] * a; return f * (1 - b) + u * lit * b
def rect(x, y, w, h): return [(x, y), (x + w, y), (x + w, y + h), (x, y + h)]
def mixq(a, b, u): return np.float32(a) * (1 - u) + np.float32(b) * u
def vb(f, n): return cv2.blur(f.astype(np.float32), (1, int(n) | 1)) if n > 1 else f
def hb(f, n): return cv2.blur(f.astype(np.float32), (int(n) | 1, 1)) if n > 1 else f
def month(m): return mk(f"m{m}", lambda: (lambda c: np.dstack([simple(c[..., :3]), c[..., 3:]]))(S2.cal(m)))
def leafoff(f, m0, m1, t, x, y, w, lit=.86, rot=-.02):  # the month on top comes off at t = 0
    f = S2.put(f, month(m1 if t >= 0 else m0), (x, y), w, (0, 0, rot), lit, 22)
    return S2.put(f, month(m0), (x + 26 * t, y - 40 * t + 11 * t * t), w * (1 + .02 * t), (.20 * t, .08 * t, rot + .07 * t), lit * 1.04, 14) if 0 <= t < 12 else f
def puffs(f, x, y, t, k=1., n=16, seed=1, col=(.42, .50, .58)):  # dust
    if not 0 <= t < 16: return f
    r = np.random.default_rng(seed); L = np.zeros((H, W), np.float32)
    for a, v, s in zip(r.uniform(-math.pi, .15, n), r.uniform(14, 46, n), r.uniform(26, 70, n)): cv2.circle(L, (int(x + math.cos(a) * v * t ** .7 * 2.2 * k), int(y + math.sin(a) * v * t ** .7 * k)), int(s * k * (.5 + .5 * min(1, t / 4.)) * (1 - t / 18.)) + 1, 1., -1, cv2.LINE_AA)
    L = cv2.GaussianBlur(L, (0, 0), 5 * k)[..., None] * (1 - t / 16.) ** .8 * .8; return f * (1 - L) + np.float32(col) * L
# ---- 1. june. six cards, one desk
CR = [(x, y, w, h) for y, h in ((150, 250), (418, 252)) for x, w in ((14, 602), (654, 606), (1296, 602))]
def bare():  # the dojo without cards and without him
    def go(): f = E("1a").copy(); b = cv2.GaussianBlur(f, (0, 0), 60); m = ((yy > 100) & (yy < 700)).astype(np.float32); m = np.maximum(m, ((np.abs(xx - 965) < 200) & (yy > 640)).astype(np.float32)); m = cv2.GaussianBlur(m, (0, 0), 22)[..., None]; lo = cv2.GaussianBlur(VR(pl("s03_masters/final/dojo.png"), 1., 960, 540), (0, 0), 16) * .30; return f * (1 - m) + lo * m
    return mk("bare", go)
def b1():
    HIT = 52
    for i in frames(1):
        if i < 34:
            f = bare().copy() if i >= 3 else E("1a").copy(); j = max(0, i - 26); X, Y = 965 + 16 * j + 5 * j * j, 1000 - 130 * math.sin(min(1, j / 7.) * math.pi * .55) * (j > 0); a, g = ("wave", i % 24) if i < 12 else ("carry", (i * 2) % 12 if j else 0); hh = hands('carry', 0 if a == 'wave' else g, X, Y, .45, False); hx, hy = (hh[0][0] + hh[1][0]) / 2, min(hh[0][1], hh[1][1])
            if i >= 3:
                f = rk(f, a, g, X, Y, .45)
                for n, (x, y, w, h) in enumerate(CR):
                    c = mk(f"card{n}", lambda: E("1a")[y:y + h, x:x + w].copy()); u = ez((i - 4 - 1.5 * n) / 12.); tw = 300; th = tw * h / w; q = mixq(rect(x, y, w, h), rect(hx - tw / 2 + 4 * n, hy - th * .35 - 13 * n, tw, th * .55), u); q[:, 1] -= 70 * math.sin(math.pi * u); f = quad(f, c, q, 1. + .1 * u)
            f = vb(f, 9 * max(0, i - 30) ** 1.6) if i > 30 else f
        else:  # down he comes
            v = i - HIT; B = E("1b")
            if v < 0:
                t = (i - 34) / (HIT - 34.); s = 620 * (1 - t) + 40; bg = vb(np.roll(B, int(-2400 * (1 - t) ** 1.5) % H, 0), s); f = bg * (.55 + .45 * t); k = mix(.62, .40, t); X = mix(1010, 1160, t); Y = mix(560, 1010, t ** 2.2) + 26 * math.sin(i * .9); f = rk(f, "tripf", 0, X, Y, k, rot=-.5 * t ** 2, shade=False)
                for n in range(6): c = mk(f"card{n}", lambda: E("1a")[CR[n][1]:CR[n][1] + CR[n][3], CR[n][0]:CR[n][0] + CR[n][2]].copy()); f = S2.put(f, np.dstack([c, np.ones(c.shape[:2], np.float32)]), (X + 230 * math.cos(n * 1.05 + i * .10), Y - 330 * k / .5 - 60 + 150 * math.sin(n * 1.05 + i * .10) - 14 * (i - 34)), 210, (.6 * math.sin(i * .3 + n), .7 * math.cos(i * .27 + n), n + i * .08), 1.)
            else:
                f = B.copy(); on = 1. if v > 13 else (.55, .9, .5, .5, 1., .62, .95, .7, .7, 1., .85, 1., 1., 1.)[v]; L = np.exp(-((xx - 1300) / 900) ** 2 - ((yy - 640) / 620) ** 2)[..., None]; f = f * (on * L + (.35 + .65 * on) * (1 - L))
                for n in range(6):  # and the reading comes after him
                    c = mk(f"card{n}", lambda: E("1a")[CR[n][1]:CR[n][1] + CR[n][3], CR[n][0]:CR[n][0] + CR[n][2]].copy()); y = 60 + 70 * n - 260 + v * (31 + 5 * (n % 3)); x = (1020, 1190, 1420, 1590, 1090, 1310)[n] + 60 * math.sin(v * .25 + n)
                    if y < 1200: f = S2.put(f, np.dstack([c, np.ones(c.shape[:2], np.float32)]), (x, y), 230, (.7 * math.sin(v * .3 + n), .8 * math.cos(v * .24 + n), .5 * math.sin(v * .2 + n * 2)), .95 * on, 14)
                f = puffs(f, 1180, 960, v, 1.5, 26, 3); f = shake(f.astype(np.float32), v, 26)
        save(1, i, f)
# ---- 2. june comes off, everybody is tired
def b2():
    for i in frames(2):
        a, b = E("2a"), E("2b"); g = ss(3, 13, i); pulse = 1 - .35 * abs(math.sin(i * 1.1)) * (3 < i < 13); lim = np.clip((a[..., 1] - np.maximum(a[..., 0], a[..., 2]) * .9 - .1) * 4, 0, 1)[..., None]; f = a * (mix(1., .10, g) * pulse + lim * .5 * g * (1 - ss(11, 22, i))); zz = 1 + .05 * i / 30.; f = C.VR(f, zz, 960, 480 + 60 / zz) if i < 40 else f; up = 1 - (1 - min(1, max(0, (i - 9) / 7.))) ** 3
        r = 2300 * ez((i - 36) / 12.); m = np.clip((r - np.hypot(xx - 1370, (yy - 420) * 1.2)) / 320, 0, 1)[..., None] if i > 36 else 0.
        if 9 <= i < 47: f = f + np.exp(-((xx - 960) / 620) ** 2 - ((yy - 480) / 520) ** 2)[..., None] * np.float32([.05, .07, .10]) * up; f = leafoff(f, 6, 7, i - 23, 960, mix(-340, 530, up) + 16 * math.sin((i - 16) * .7) * math.exp(-max(0, i - 16) / 3.) * (i > 16), 560, .84, -.015 + .03 * math.sin((i - 16) * .5) * math.exp(-max(0, i - 16) / 6.))
        f = f * (1 - m) + b * m; save(2, i, f)
# ---- 3. it was on his screen all the time
SQ = np.float32([(648, 190), (1268, 192), (1252, 549), (630, 541)]) * 1920 / 1400.
def b3():
    B = pl("tr_bridges/back.png", True); a, b = E("3a"), E("3b"); A3 = a[60:1020]
    for i in frames(3):
        u = ez((i - 2) / 22.); z = math.exp(mix(math.log(2.29), math.log(1.0), u)) * (1 + .03 * max(0, i - 24) / 20.); cx, cy = mix(1302, 960, u), mix(504, 540, u); t = T(z, cx, cy)
        f = VR(B, z, cx, cy); f = quad(f, A3, mixq(rect(0, 60, 1920, 960), [t(*p) for p in SQ], ss(0, 9, i)), 1.); g = np.exp(-((xx - t(1302, 504)[0]) / (620 * z)) ** 2 - ((yy - t(1302, 504)[1]) / (400 * z)) ** 2)[..., None]; f = f * (1 + .10 * g); f = a if i == 0 else f
        if i >= 41:  # round the table, to his face
            q = (i - 41) / 9.; s = int(1920 * ez(q)) if q < 1 else 1920; f = np.hstack([f[:, s:], b[:, :s]]) if s < 1920 else b.copy(); f = hb(f, 260 * math.sin(math.pi * min(1, max(.0, q)))) if q < 1 else f
        save(3, i, f.astype(np.float32))
# ---- 4. august lands on the table
def b4():
    S6 = mk("s6", lambda: load("s6")); base = mk("b4", lambda: S6.view(cv2.imread(CO + "s06_replied/junk/pile.png")[..., :3].astype(np.float32) / 255, 1., 1024, 576, px=(960, 588))); pg = mk("k3p", lambda: cv2.imread(CO + "s07_race/real/k3/p-01.png")[..., :3].astype(np.float32) / 255); pg = mk("k3g", lambda: simple(pg)); b = E("4b"); HIT = 24; FL = [(436, 752), (800, 752), (862, 872), (372, 872)]; TH = 92; tint = np.float32([.74, .82, .87]); y0 = Y0; END = [(X0, y0), (X0 + PW, y0), (X0 + PW, y0 + PW * pg.shape[0] / pg.shape[1]), (X0, y0 + PW * pg.shape[0] / pg.shape[1])]
    for i in frames(4):
        v = i - HIT; o = base.copy(); hop = 0.
        if v < 2: g = 112 + (i // 2) % 4; o = S6.roku(o, "belly", min(118, g), 1030, 992, .5, flip=True)
        else: o = S6.roku(o, "cheer" if False else "shy", 0, 1030, 992, .5, flip=True) if False else o
        g_ = simple(o); f = post.tee(o, post.blush(o, g_)); f = S6.cam(f.astype(np.float32), 1.03, 800, 480) * post.V
        if v >= 2: t = min(58, int((v - 2) * 1.6)); f = rk(f, "tripf", t, 1040, 1008, .515)
        drop = 1 - (1 - min(1, max(0, (i - 3) / 6.))) ** 3
        if i >= 3: f = leafoff(f, 7, 8, v - 3, 1010, mix(-160, 262, drop) + 9 * math.sin((i - 9) * .8) * math.exp(-max(0, i - 9) / 3.) * (i > 9), 250, .80, .02 * math.sin(max(0, v) * .8) * math.exp(-max(0, v) / 5.) * (v >= 0) - .01)
        u = ez((v - 14) / 36.) ** 1.15 if v > 14 else 0.; dy = -1100 * (1 - (max(0, i - 15) / (HIT - 15.)) ** 1.9) if v < 0 else -7 * math.exp(-v / 2.) * abs(math.sin(v * 1.2)); Q = mixq(np.float32(FL) + (0, dy), END, u); zc = 1 + 1.6 * u
        if u > 0: f = VR(f, zc, mix(960, 640, min(1, u * 1.6)), mix(540, 820, min(1, u * 1.6))); f = cv2.GaussianBlur(f, (0, 0), 1 + 20 * u) * (1 - .55 * u)
        if i >= 15:
            th = TH * (1 - u) ** 2 if u else TH * (1 - .16 * math.exp(-max(0, v) / 2.) * (v >= 0)); f = f * (1 - .55 * np.exp(-((xx - 617) / 330) ** 4 - ((yy - 965 - .0 * dy) / 60) ** 2)[..., None] * (1 - u) * (1 if v >= 0 else max(0, 1 + dy / 1100.))) if u < 1 else f
            if th > 2:  # forty seven pages from the side
                s = np.float32([Q[3], Q[2], Q[2] + (-3, th), Q[3] + (3, th)]); side = mk("side", lambda: np.dstack([np.repeat((.55 + .30 * (np.arange(94) % 4 > 0))[:, None], 200, 1).astype(np.float32)] * 3) * np.float32([.70, .80, .88])); f = quad(f, side, s, .8); cv2.polylines(f, [(s * 8).astype(np.int32)], True, (.05, .05, .06), 4, cv2.LINE_AA, 3)
            f = quad(f, pg * tint, Q, 1.); 
            if u < .8: f = f.copy(); cv2.polylines(f, [(Q * 8).astype(np.int32)], True, (.05, .05, .06), 4, cv2.LINE_AA, 3)
        for n in range(5):  # what was on the table is not on the table any more
            if v >= 0 and u < .5: x, y = 480 + 70 * n + (n - 2) * 21 * v, 860 - 58 * v + (n % 2) * 9 * v + 3.6 * v * v; f = S2.put(f, mk("nap", lambda: cut("tr_bridges/nap.png") if os.path.exists(CO + "tr_bridges/nap.png") else np.dstack([np.zeros((60, 80, 3), np.float32) + np.float32([.66, .76, .82]), np.ones((60, 80), np.float32)])), (x, y), 54, (v * .5 + n, v * .4, v * .3 + n), .9) if y < 1100 and n in (0, 4) else Z.G.N.ball(f, x, y, 20, n, .8) if hasattr(Z.G.N, "ball") and y < 1100 else f
        f = puffs(f, 617, 950, v, 1.5, 24, 5) if v >= 0 else f; f = shake(f.astype(np.float32), v, 24); w = ss(80, 87, i); save(4, i, f * (1 - w) + b * w)
X0, PW, Y0 = 428, 1060, 30
# ---- 5. a key, somewhere to put it
def b5():
    S8 = mk("s8", lambda: load("s8")); KY = mk("ky", lambda: (lambda q: np.dstack([simple(np.clip(q[..., :3] / np.maximum(q[..., 3:], 1e-3), 0, 1)) * q[..., 3:], q[..., 3:]]).astype(np.float32))(S8.cut("key").astype(np.float32))); kw, kh = KY.shape[1], KY.shape[0]; door = pl("s09_vault/wide_denim.png"); a, b = E("5a"), E("5b"); fl = mk("fl", lambda: simple(S8.cam(S8.tiles().astype(np.float32), 1.07, 960, 560)) * post.V)
    for i in frames(5):
        if i < 17:  # it goes up
            e = ez((i - 3) / 12.); f = a.copy() if i < 3 else fl.copy(); bright = 1.
            if i >= 3: k = 1080 / kw * 1.07 * (1 + .45 * e); x, y = KM[1] + 240 * e, KM[2] - 620 * e ** 1.6; r = KM[3] - .55 * e; s = D.warp(KY, k, kw / 2, kh / 2, x + 20 + 90 * e, y + 26 + 170 * e, r); f = f * (1 - .55 * (1 - .5 * e) * cv2.GaussianBlur(s[..., 3], (0, 0), 8 + 40 * e))[..., None]; f = D.over(f, D.warp(KY, k, kw / 2, kh / 2, x, y, r)); f = vb(f, 14 * max(0, i - 11))
            f = f * (1 - ss(14, 17, i) * .5)
        else:  # there is only one hole it could be for
            u = ez((i - 22) / 28.); z = math.exp(mix(math.log(5.2), 0., u)); cx, cy = mix(963, 960, u), mix(700, 540, u); t = T(z, cx, cy); f = VR(door, z, cx, cy) * post.V; f = vb(f, 40 * max(0, 20 - i)); run = min(1, (i - 24) / 25.)
            if i >= 24: X, Y = t(mix(2060, 912, run), 1012); k = .28 * z; g = (i * 2) % 12; hh = hands("lamprun", g, X, Y, k, True); mx, my = (hh[0][0] + hh[1][0]) / 2, (hh[0][1] + hh[1][1]) / 2; f = D.over(f, D.warp(KY * np.float32([1.35, 1.35, 1.35, 1]), 640 * k / kw, kw / 2, kh / 2, mx - 60 * k, my - 30 * k, .10 + .03 * math.sin(i * 1.3), True)); f = rk(f, "lamprun", g, X, Y, k, flip=True, on=1.)
            w = ss(51, 55, i); f = f * (1 - w) + b * w
        save(5, i, f)
KM = [0, 960, 560, .04]
# ---- 6. his lantern, october's lamp
def b6():
    a, b = E("6a"), E("6b"); D10 = pl("s10_shape/typing.png"); P0 = VR(D10, 1., 960, 540) * post.V; LN = mk("ln", lambda: (lambda L: (lambda q: L[q[0].min():q[0].max() + 1, q[1].min():q[1].max() + 1])(np.nonzero(L[..., 3] > .5)))(cut("s09_vault/lantern.png"))); LX, LY = 957, 118; RX, RY = 1750, 1002
    for i in frames(6):
        if i < 20:  # the archive goes dark, his lantern does not
            x, y = 735, 880; d = np.hypot(xx - x, yy - y); m = np.clip(1.25 - d / mix(2600, 260, ez(i / 15.)), 0, 1)[..., None]; f = a * m * (1 - ss(15, 19, i)); save(6, i, C.VR(f, 1 + .10 * ez(i / 18.), 960, 540)); continue
        j = i - 20; hung = i >= 56
        if i < 46: X, Y = mix(-160, 760, 1 - (1 - j / 26.) ** 1.35), 1000; n, g, fl, k = "lamprun", (i * 2) % 12, False, .5
        elif i < 50: X, Y, n, g, fl, k = 770, 1000 + 8 * (i - 46), "up", 0, False, .5
        elif i < 56: q = (i - 49) / 7.; X, Y, n, g, fl, k = mix(780, 880, q), mix(1000, 560, 1 - (1 - q) ** 2), "up", 6, False, .5
        else: q = min(1, (i - 56) / 14.); X, Y, n, g, fl, k = mix(890, RX, q), 560 - 260 * q * (1 - q) * 1.6 + (RY - 560) * q ** 1.8, "cheer", (i * 2) % 12, True, .5
        hh = hands(n if n != 'cheer' else 'up', g if n != 'cheer' else 0, X, Y, k, fl); sw = .30 * math.exp(-(i - 56) / 9.) * math.cos((i - 56) * .55) if hung else .06 * math.sin(i * .8); lx, ly = (LX, LY - 66) if hung else ((hh[0][0] + hh[1][0]) / 2 + 24, min(hh[0][1], hh[1][1]) - 8); cxl, cyl = lx - 150 * math.sin(sw), ly + 170; on = ss(56, 74, i)
        r = mix(330, 2300, on ** 1.4); L = np.clip(np.exp(-(np.hypot(xx - cxl, yy - cyl) / r) ** 2) * (.80 + .05 * math.sin(i * 2.1)), 0, 1)[..., None]; f = P0 * L * (.75 + .25 * on) + np.exp(-(np.hypot(xx - cxl, yy - cyl) / 260) ** 2)[..., None] * np.float32([.05, .14, .24]) * (1 - on)
        w = ss(68, 84, i); f = f * (1 - w) + b * w
        ln = D.warp(LN, .245, LN.shape[1] * .5, 8, lx, ly, sw); f = f + cv2.line(np.zeros_like(f), (LX, 0), (LX, LY - 60), (.10, .12, .14), 5, cv2.LINE_AA) * (1 - on) * (i > 40); f = D.over(f, ln * (1 - ss(64, 76, i)))
        if i < 72: f = rk(f, n, g, X, Y, k, flip=fl, on=.95, shade=i < 50 or i > 69)
        f = puffs(f, X, Y, i - 70, .6, 10, 2) if i >= 70 else f; save(6, i, f)
# ---- 7. october, turn over
def b7():
    a, b = E("7a"), E("7b"); x0, y0, w0, h0 = LIST; card = a[y0:y0 + h0, x0:x0 + w0].copy(); bg = a.copy(); s = slice(x0 - 12, x0 + w0 + 12); ty = 905; bg[y0 - 12:ty, s] = a[y0 - 12:ty, x0 - 130:x0 - 126].mean((0, 1)) * .2; bg[ty:, s] = a[ty:, x0 - 44:x0 - 20].mean(1, keepdims=True) * .9; bg[y0 - 12:ty, s] = np.minimum(bg[y0 - 12:ty, s], .02)
    def nov(): im = Image.new("RGBA", (760, 520), CREAM); d = ImageDraw.Draw(im); d.text((60, 78), "november", font=fnt(118), fill=INKC, anchor="lm"); d.line((58, 146, 470, 146), fill=INKC, width=7); d.rectangle((0, 0, 759, 519), outline=(24, 20, 26, 255), width=9); q = tex(im); return simple(q[..., :3]) * .92
    N_ = mk("nov", nov); cw, ch = 860, 588
    for i in frames(7):
        if i < 2: save(7, i, a); continue
        u = ez((i - 2) / 13.); q0 = mixq(rect(x0, y0, w0, h0), rect(960 - cw / 2, 540 - ch / 2, cw, ch), u); c = q0.mean(0) - (0, 60 * math.sin(math.pi * u)); q0 = q0 - q0.mean(0) + c; f = cv2.GaussianBlur(bg, (0, 0), .5 + 9 * u) * (1 - .72 * u)
        def turn(im, p, big=0.):  # p from 1 (flat) over 0 (edge on) to 1
            h = 1 + .10 * (1 - p); q = q0.copy() if big == 0 else mixq(q0, rect(0, 60, 1920, 960), big); m = q.mean(0); q[:, 0] = m[0] + (q[:, 0] - m[0]) * max(.012, p); k = (1 - p) * .16; q[0, 1] -= k * 120; q[3, 1] += k * 120; return quad(quad(f, im * 0, q + (18, 26), 1., .45 * (1 - big), 14), im, q, .55 + .45 * p + .0 * h)
        if i < 22: p = math.cos(math.pi / 2 * ez((i - 15) / 7.)); f = turn(card, p if i > 15 else 1.)
        elif i < 41: f = turn(N_, math.sin(math.pi / 2 * ez((i - 21) / 7.)) if i < 28 else 1.); f = shake(f.astype(np.float32), i - 28, 5)
        elif i < 46: f = turn(N_, math.cos(math.pi / 2 * ez((i - 40) / 6.)))
        else: f = turn(b[60:1020], math.sin(math.pi / 2 * ez((i - 45) / 6.)), ez((i - 45) / 9.))
        save(7, i, f if i < 55 else b)
LIST = (1281, 772, 382, 250)
# ---- 8. through his glasses
LL = [np.float32(q) * 1920 / 1400. for q in ([(172, 402), (612, 396), (572, 654), (205, 650)], [(790, 398), (1232, 408), (1218, 654), (836, 660)])]
def b8():
    a, b = E("8a"), E("8b"); B = pl("tr_bridges/lens.png"); pgq = b[60:1020]
    for i in frames(8):
        if i < 24: save(8, i, cv2.imread(f"{A}/fix2/raw/banana_{37 + i:03d}.png").astype(np.float32) / 255); continue
        n8, i = i, i - 24
        if i < 13: u = (i / 12.) ** 2; z = 1 + 2.4 * u; f = C.VR(a, z, mix(960, 752, min(1, u * 1.7)), mix(540, 566, min(1, u * 1.7))); f = cv2.GaussianBlur(f, (0, 0), .1 + 5 * u)
        if i >= 9:
            zo = ez((i - 33) / 21.); z = mix(.0, 1., 1) * math.exp(mix(math.log(1.03 + .05 * min(1, (i - 9) / 24.)), math.log(4.6), zo)); m = LL[1].mean(0); cx, cy = mix(960, m[0], min(1, zo * 1.5)), mix(560, m[1], min(1, zo * 1.5)); t = T(z, cx, cy); g = VR(B, z, cx, cy) * post.V; on = ss(14, 24, i); fl = .92 + .08 * math.sin(i * 1.7)
            for n, q in enumerate(LL): p = np.float32([t(*v) for v in q]); big = ez((i - 40) / 14.) if n else 0.; p = mixq(p, rect(0, 60, 1920, 960), big); lay_ = quad(np.zeros_like(g), pgq, p, 1., 1., 2.); ms = quad(np.zeros_like(g), np.ones_like(pgq), p, 1., 1., 2.); al = on * mix(.62, 1., big); g = g * (1 - ms * al * mix(.62, 1., big)) + lay_ * al * mix(1.35 * fl, 1., big)
            w = ss(9, 12, i); f = f * (1 - w) + g * w if i < 12 else g
        save(8, n8, f if i < 56 else b)
# ---- 9. out. and then it is december
def sim(n, i, w, h, k): p = f"{os.environ['SMOKE']}/{n}_{i:03d}.raw"; return cv2.resize(cv2.GaussianBlur(np.fromfile(p, np.uint16).reshape(h, w).astype(np.float32) / 65535, (0, 0), k), (W, H), interpolation=cv2.INTER_CUBIC)  # smoke/smoke.cpp, a real simulation
def b9():
    a, b = E("9a"), E("9b"); OUT = 9; CX, CY = 773, 800
    GO = 50; LINE = [1300 - 1700 * ss(9, 20, q) for q in range(32)]
    for i in frames(9):
        out_ = ss(OUT, OUT + 3, i); pan = 900 * ez((i - 18) / 24.); f = a * (1 - out_) + a.mean(2, keepdims=True) * np.float32([.34, .24, .22]) * out_
        if i >= OUT:  # the flame is gone, the wick glows a moment longer
            em = math.exp(-(i - OUT) / 9.); q = np.exp(-((xx - 772.5) / 15) ** 4 - ((yy - 832) / 32) ** 4) * np.clip((860 - yy) / 2, 0, 1); f = f * (1 - q[..., None]) + np.roll(f, 34, 1) * q[..., None]; wx = 772.5 + 2.5 * np.clip((861 - yy) / 18, 0, 1) ** 2; q = np.clip(2.6 - abs(xx - wx), 0, 1) * np.clip(yy - 843, 0, 1) * np.clip(862 - yy, 0, 1); f = f * (1 - q[..., None]) + np.float32([.17, .13, .12]) * q[..., None]
            f = f + (np.exp(-((xx - 774.5) ** 2 + (yy - 846) ** 2) / 9.) + .22 * np.exp(-((xx - 774.5) ** 2 + (yy - 846) ** 2) / 90.))[..., None] * np.float32([.08, .34, 1.]) * em
        else: f = f * (1 - .12 * abs(math.sin(i * 1.9)) * (i > 5))
        wall = np.zeros((H, W, 3), np.float32) + np.float32([.085, .058, .052]); p = int(pan); f = np.vstack([wall, f])[H - p:2 * H - p].copy(); e = ss(20, 30, i); yb = H * 0 + p
        if p > 60: hz = np.clip((yy - p - 62) / 420., 0, 1)[..., None]; f = f * hz + wall * (1 - hz)
        if i > 18: f = f + np.exp(-((xx - 1010) / 520) ** 2 - ((yy - (pan - 350)) / 460) ** 2)[..., None] * np.float32([.075, .072, .078]) * e; f = leafoff(f, 11, 12, i - 47, 1010, pan - 350, 500, .60, -.015)
        if i > OUT: t = (sim("thread", i, W, H, .8))[..., None]; t = 1 - np.exp(-1.15 * t); f = f * (1 - .55 * t) + np.float32([.66, .61, .59]) * t * .80
        if i >= GO: A_, S_ = np.clip(sim("cloudA", i - GO, 480, 270, .6), 0, 1)[..., None], np.clip(sim("cloudS", i - GO, 480, 270, .6), 0, 1)[..., None]; m = np.clip((yy - LINE[i - GO]) / 260 + .5, 0, 1)[..., None]; m = m * m * (3 - 2 * m); f = f * (1 - m) + b * m; A_ = A_ * (1 - ss(74, 81, i)); f = f * (1 - A_) + np.float32([.50, .47, .455]) * (.12 + .95 * S_) * A_  # the page is already behind the cloud
        save(9, i, f if i < 81 else b)
if __name__ == "__main__": os.makedirs(R, exist_ok=True); [globals()["b" + q](int(q)) if False else globals()["b" + q]() for q in sys.argv[1:]]
