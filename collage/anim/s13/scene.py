"""scene 13, december: the court.  python3 s13/scene.py a b c ..   (RG=from:to for a part)
a his page: how much of it was luck. b into roku, through his own fan. c the chase. d two roads, one wall. e the world stops for a lucky one. f one maze, four of them. g out through his eye
h his second page. i four moves in the dock. j six come in. k the judge. l one leap, six people. m what the ball sees. n painted. o the board turns. p the room explodes. q the question, on his laptop. r a gold star. s for you. no, for you. t zero percent. u the star goes to the mistake
this scene grades itself: the film's colours everywhere, only the hair of the six keeps its own"""
import importlib.util, json, os, sys
S13 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(S13); _s = importlib.util.spec_from_file_location("s12", A + "/s12/scene.py"); M = importlib.util.module_from_spec(_s); _s.loader.exec_module(M); sys.path[:0] = [A, A + "/maze"]
import post; from simple import simple; from look import look
G, N, K, J, D, W, H, ss, xx, yy, VIG, math, np, cv2, cam, ez, fnt, TYPE, tex, lay, dust, flick, INKC, CREAM, Image, ImageDraw, V, T, mix, body, hands, sweep, LIME = [getattr(M, n) for n in "G N K J D W H ss xx yy VIG math np cv2 cam ez fnt TYPE tex lay dust flick INKC CREAM Image ImageDraw V T mix body hands sweep LIME".split()]
P = M.P = G.P = A + "/../s13_court/"; R = S13 + "/raw"; LEN = dict(a=54, b=84, c=48, d=56, e=44, f=88, g=48, h=70, i=32, j=54, k=44, l=84, m=34, n=64, o=128, p=36, q=58, r=40, s=68, t=36, u=96); ORD = {k: f"{i + 1:02d}{k}" for i, k in enumerate(LEN)}
G.SRC.update({n: "s13" for n in "dash bonk orbit sleepf afraid innocent tells bored struck notme pin".split()}, party="s9", gulp="s12")
def frames(k): return range(*map(int, os.environ.get("RG", f"0:{LEN[k]}").split(":")))
IM = {}
def out(k, i, f, fade=1., m=None, d=.3, hair=.78):  # the grade. m: where hair is
    o = np.clip(dust(f.astype(np.float32), i, 0, 1900, 100, 900, d) if d else f, 0, 1).astype(np.float32); g = post.blush(o, simple(o))
    if m is not None: y = o.mean(2, keepdims=True); g = g * (1 - m) + (y + (o - y) * hair) * .95 * m
    cv2.imwrite(f"{R}/{ORD[k]}_{i:03d}.png", (np.clip(g * VIG * fade * flick(i), 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
# ---- hair, found once per drawing: boxes in 1/1000 of the picture
HAIR = dict(door=[(196, 130, 252, 330), (300, 50, 392, 200), (415, 30, 580, 690), (548, 96, 655, 275), (660, 200, 725, 610), (738, 145, 806, 410)], j1=[(445, 20, 600, 210)], j2=[(312, 120, 408, 330)], j3=[(392, 30, 622, 235)], j4=[(350, 15, 835, 600)], j5=[(395, 35, 970, 610)], j6=[(470, 0, 625, 235), (550, 110, 832, 345)], painted=[(440, 5, 925, 275)], cheer=[(92, 350, 182, 475), (255, 480, 318, 620), (352, 385, 488, 840), (518, 515, 615, 880), (685, 420, 755, 690), (360, 40, 460, 165)], team=[(130, 50, 215, 180), (272, 110, 325, 320), (358, 130, 465, 270), (490, 50, 610, 560), (650, 190, 735, 605), (828, 105, 918, 385)])
def hair(n):
    if "h" + n not in IM:
        a = M.full(n); h, w = a.shape[:2]; q = cv2.cvtColor(a, cv2.COLOR_BGR2HSV); H_, S_, V_ = q[..., 0], q[..., 1], q[..., 2]; m = np.zeros((h, w), np.float32)
        for x0, y0, x1, y1 in HAIR[n]: s = np.s_[int(y0 * h / 1000):int(y1 * h / 1000), int(x0 * w / 1000):int(x1 * w / 1000)]; hh, sa, va = H_[s], S_[s], V_[s]; cool = (hh > 150) & (hh < (345 if n == 'j5' else 322)) & (sa > .14) & (va > (.20 if n in ("door", "team", "cheer") else .27)) & ~((hh > 160) & (hh < 200) & (sa > .8) & (va > .8)); cool = cool & ~((hh > 200) & (hh < 243) & (va < .52)) if n == 'cheer' else cool; fire = ((hh < 19) | (hh > 345)) & (sa > .60) & (va > .38); gold = (hh >= 24) & (hh < 52) & (sa > .66) & (va > .55); m[s] = np.maximum(m[s], (cool | fire | gold).astype(np.float32))
        m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3))); IM["h" + n] = np.dstack([cv2.GaussianBlur(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((5, 5))), (0, 0), 1.3)] * 3)
    return IM["h" + n]
def VR(a, z, cx, cy): s_ = z * W / a.shape[1]; return np.clip(cv2.warpAffine(a, np.float32([[s_, 0, W / 2 - cx * z], [0, s_, H / 2 - cy * z]]), (W, H), flags=cv2.INTER_LINEAR if s_ > 1 else cv2.INTER_AREA, borderMode=cv2.BORDER_REFLECT_101), 0, 1)
def soft(n):  # the drawing runs out into its own darkness, so there is no edge
    if "s" + n not in IM: a = M.full(n); h, w = a.shape[:2]; y, x = np.mgrid[0:h, 0:w].astype(np.float32); d = np.minimum(np.minimum(x, w - 1 - x) / 110., np.minimum(y, h - 1 - y) / 34.); q = np.clip(d, 0, 1)[..., None]; IM["s" + n] = (a * q + np.median(a[60:200, -260:-60].reshape(-1, 3), 0) * (1 - q)).astype(np.float32)
    return IM["s" + n]
def P_(n, z, cx, cy): return VR(M.full(n) if n == "cheer" else soft(n), z, cx, cy) if n == "cheer" else V(soft(n), z, cx, cy, cv2.INTER_LINEAR), VR(hair(n), z, cx, cy)
def crop(n, box, marks, u, f, y, w, on=1.):
    if on <= 0: return f
    a = G.crop(n, *box, marks, u)
    if n == "runs": a[2 * 125 - 180:2 * 157 - 180, 240 + 409 - 300:-8, :3] = a[12, 12, :3]  # the next sentence is not part of it
    return lay(f, a * on, 960, y, w, lit=1.)
def rush(f, a, n=9):  # zoom blur
    return f if a < .004 else sum(cam(f, 1 + a * q / (n - 1.), 960, 540) for q in range(n)) / n
def shake(f, j, a, k=3., w=2.3): return np.roll(f, int(a * math.exp(-j / k) * math.cos(j * w)), 0) if 0 <= j < 5 * k else f
def pagego(k, n, c0, sc, t0, t1, c1, s1, marks, m0, m1, fade, dim=105):
    for i in frames(k):
        e = lambda j: ez((j - t0) / (t1 - t0)); u = e(i); cx, cy, s = mix(c0[0], c1[0], u), mix(c0[1], c1[1], u), mix(sc, s1, u) * (1 + .02 * max(0, i - t1) / 30.); f = G.pageview(n, cx, cy, s, 960, 520, abs(c1[1] - c0[1]) * s * (e(i + 1) - u))
        if i > t1: q = sweep(f.shape, [(960 + (x - cx) * s, 520 + (y - cy) * s, w * s, h * s) for x, y, w, h in marks], ss(m0, m1, i)); l = f.max(2, keepdims=True); f = f * (1 - q) + q * np.clip(N.LIME * .62 * (1 - l) + l * .98, 0, 1); f = f * (1 - .74 * ss(m0, m0 + 7, i) * np.clip((abs(yy - 520) - dim) / 30, 0, 1)[..., None])
        out(k, i, f, ss(-3, 4, i) * (1 - ss(LEN[k] - fade, LEN[k], i)))
# ---- the chip. flown in blender, inked here
TR = {}
def fly(k, i):
    a = cv2.imread(f"{A}/maze/fly/{k}_{i:03d}.jpg"); return look(cv2.resize(a, (W, H), interpolation=cv2.INTER_CUBIC), cv2.imread(f"{A}/maze/fly/{k}_{i:03d}_n.jpg"))
def track(k, i, m):  # foot on the screen, and how large he is there
    if k not in TR: TR[k] = json.load(open(f"{A}/maze/fly/track_{k}0.json"))
    v = TR[k][f"{k}{i}"][m]; return v[0] * W, (1 - v[1]) * H, (v[4] - v[1]) * H / 815
def runner(f, a, g, x, y, k, flip=False, on=1., **q): f = K.shade(f, x, y, k); return D.over(f, body(a, g, x, y, k, flip, on=on, **q))
SIDE = dict(L0=(.90, 1.15, 1.35), L1=(.55, .60, .68))
def a_(): pagego("a", "crn_top", (540, 262), 1.62, 15, 29, (545, 934), 1.72, [(872, 931, 35, 20), (166, 959, 203, 20)], 32, 45, 6)
def desk(z, cx, cy): return V("desk6", z, cx, cy)
HUB = (1020, 590); RX, RY, RK = 1040, 1000, .74
def face(i, g, z, cx, cy):  # roku on the desk, seen from the front
    f = V(DESK(), z, cx, cy); X, Y = T(z, cx, cy)(RX, RY); return runner(f, "sleepf", g, X, Y, RK * z, L0=(.62, .82, 1.0), L1=(.36, .36, .42))
def DESK():
    if "desk6" not in IM: IM["desk6"] = cv2.GaussianBlur(cv2.imread(A + "/../s06_replied/final/desk.png")[..., :3].astype(np.float32) / 255, (0, 0), 2.2)
    return IM["desk6"]
def b_():  # he sleeps. in we go
    hx, hy = RX + (HUB[0] - 1024) * RK, RY + (HUB[1] - 1080) * RK
    for i in frames("b"):
        q = max(0, (i - 5) / 17.); z = 1.04 + .02 * i / 5. if q == 0 else 1.06 * (13. ** (min(1, q) ** 1.5)); u = min(1, q * 1.6); cx, cy = mix(960, hx, ez(u)), mix(540, hy - 6 / z, ez(u))
        if i < 24: f = face(i, i % 24 // 2 * 2, z, cx, cy); f = cv2.GaussianBlur(f, (0, 0), .4 + .5 * max(0, z - 4)) if z > 4 else f
        if i >= 18: g = fly("b", i - 20 if i >= 20 else 0); o = ss(18, 24, i); f = g if i >= 24 else f * (1 - o) + g * o
        out("b", i, f, ss(-2, 5, i))
def c_():  # down here it is loud
    for i in frames("c"): f = fly("c", i); x, y, k = track("c", i, "r"); f = f + np.exp(-((xx - x) ** 2 + ((yy - y + 300 * k) * 1.2) ** 2) / (520 * k) ** 2)[..., None] * np.float32([.02, .10, .07]); f = runner(f, "dash", i % 8, x, y, k, **SIDE); z = 1 + .012 * math.sin(i * .9); out("c", i, cam(f.astype(np.float32), z, 960, 540))
LUCK = (168, 456, 782, 65); LUCKM = [(459, 465, 474, 20), (184, 493, 272, 20)]
def d_():  # both of them run as well as they can
    for i in frames("d"):
        f = fly("d", i); x, y, k = track("d", i, "l"); k *= 1.75; f = runner(f, "dash" if i < 43 else "party", i % 8 if i < 43 else (i - 43) * 2 % 24, x, y, k, **SIDE); x, y, k = track("d", i, "r"); k *= 1.75; bk = i - 21; f = runner(f, "dash" if bk < 0 else "bonk", (i + 3) % 8 if bk < 0 else min(38, int(bk * 1.25)), x, y, k, **SIDE)
        out("d", i, shake(f, bk, 8), d=.2)
def e_():  # everything stops. he is so good. is he
    for i in frames("e"):
        q = min(39, i); f = fly("e", q); x, y, k = track("e", q, "o"); k *= 1.42; rng = np.random.default_rng(4); y += 96
        for a, b, c, e in rng.uniform(0, 1, (46, 4)): px, py = 960 + (a - .5) * 1900 + (c - .5) * 900 * (q / 40. - .5), 60 + 900 * b; s = 5 + 9 * c; pts = np.float32([[-s, -s * .5], [s, -s * .5], [s, s * .5], [-s, s * .5]]) @ np.float32([[math.cos(e * 6), -math.sin(e * 6)], [math.sin(e * 6), math.cos(e * 6)]]) + (px, py); cv2.fillPoly(f, [(pts * 8).astype(np.int32)], (.30 + .3 * c, .55 + .3 * c, .70 + .25 * c), cv2.LINE_AA, 3)
        f = f + np.exp(-((xx - x) ** 2 + (yy - y + 330 * k) ** 2) / (620 * k) ** 2)[..., None] * np.float32([.05, .14, .16]); f = D.over(f, body("orbit", min(40, int(q * 1.02)), x, y, k, L0=(.70, .90, 1.0), L1=(.36, .40, .48))); f = crop("luck", LUCK, LUCKM, ss(8, 30, i), f, 930, 1420, ss(2, 6, i)); out("e", i, f * (1 + .5 * math.exp(-i / 1.5)), d=0)
# ---- one maze, four of them
def mz():
    if "mz" not in IM:
        m = json.load(open(A + "/maze/fly/maze.json")); op = {tuple(map(tuple, q)) for q in m["open"]}; key = lambda a, b: (min(a, b), max(a, b)); nb = lambda c: [e for e in ((c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)) if key(c, e) in op]
        def way(a, b):
            from collections import deque; q, pr = deque([a]), {a: None}
            while q:
                c = q.popleft()
                if c == b: break
                for e in nb(c):
                    if e not in pr: pr[e] = c; q.append(e)
            p = [b]
            while pr[p[-1]] is not None: p.append(pr[p[-1]])
            return p[::-1]
        best = [tuple(c) for c in m["path"]]; ways = [best]
        for s, stops in ((3, 3), (8, 3), (14, 2)):  # they take the wrong turn now and then
            g = np.random.default_rng(s); at = best[(6, 26, 44)[(3, 8, 14).index(s)]]; p = best[:best.index(at) + 1]
            for _ in range(stops): t = at; [t := (lambda L: L[int(g.integers(0, len(L)))])(nb(t)) for _ in range(90)]; p += way(at, t)[1:]; at = t
            ways.append(p + way(at, best[-1])[1:])
        IM["mz"] = (m, ways)
    return IM["mz"]
SAME = (168, 484, 782, 65); SAMEM = [(771, 493, 136, 20), (184, 521, 580, 20)]; RUNS = (150, 90, 800, 72)
def f_():  # the same luck for everybody
    m, ways = mz(); s = 1920 * 17.5 / 36 / 42; X = lambda c: (960 + (c[0] + .5 - m["W"] / 2) * s, 540 - (c[1] + .5 - m["H"] / 2) * s); gx, gy = X(m["goal"]); L = len(ways[0])
    for i in frames("f"):
        f = fly("f", i % 20) * .62; g = np.zeros_like(f); n = (i - 8) * L / 52.; heads = []; COL = [(.22, .95, .70), (.44, .60, .76), (.34, .47, .60), (.27, .37, .48)]
        for w in (3, 2, 1, 0):
            p = ways[w]; t = max(0., min(len(p) - 1.001, n * (1., .97, 1.03, .94)[w])); a = int(t); q = [X(c) for c in p[:a + 1]]; q.append(tuple(mix(np.float32(X(p[a])), np.float32(X(p[a + 1])), t - a))); o = (w - 1.5) * 2.2; q = np.float32(q) + (o, o); cv2.polylines(g, [(q * 8).astype(np.int32)], False, COL[w], 7 if w == 0 else 5, cv2.LINE_AA, 3); h = q[-1]; cv2.circle(g, tuple(map(int, h)), 9, tuple(min(1., c * 1.3) for c in COL[w]), -1, cv2.LINE_AA); heads.append((h, w, a))
        k = g.max(2, keepdims=True) > .05; f = np.where(k, g, f) + cv2.GaussianBlur(g, (0, 0), 9) * (.9 if 1 else 0); win = i - 60
        if win >= 0: r = 20 + 34 * win; f = f + np.exp(-((np.hypot(xx - gx, yy - gy) - r) / 26.) ** 2)[..., None] * np.float32([.10, .55, .38]) * math.exp(-win / 6.); f = f + np.exp(-((xx - gx) ** 2 + (yy - gy) ** 2) / 90. ** 2)[..., None] * np.float32([.10, .5, .36])
        for h, w, a in heads: f = D.over(f, body(*(("dash", (i + 2 * w) % 8) if win < 0 or w else ("party", i % 24)), h[0] + (w - 1.5) * 14, h[1] + 16, .085, L0=(1.9, 2.1, 2.3), L1=(1.5, 1.5, 1.6)))
        sx, sy = X(m["start"]); u = ez(i / 60.); f = cam(f.astype(np.float32), 1.42 - .10 * u, mix((sx + gx) / 2 + 10, (sx + gx) / 2 + 60, u), mix(610, 570, u))
        f = crop("luck", SAME, SAMEM, ss(8, 30, i), f, 930, 1420, ss(2, 6, i) * (1 - ss(60, 63, i))); f = crop("runs", RUNS, [(254, 100.7, 137, 20)], ss(68, 76, i), f, 930, 1420, ss(63, 66, i)); out("f", i, f, d=0)
def g_():  # it was only his chip. he opens an eye
    ex, ey = RX + (985 - 1024) * RK, RY + (560 - 1080) * RK
    for i in frames("g"):
        if i < 24: f = fly("g", i); q = max(0, (i - 17) / 7.); f = f * (1 - q) + np.float32([.10, .95, .72]) * q
        else: j = i - 24; e = 1 - (1 - min(1, j / 11.)) ** 3; z = mix(15., 1.06, e); u = ez(j / 11.); f = face(i, min(58, 30 + j), z, mix(ex, 960, u), mix(ey, 540, u)); q = max(0, 1 - j / 4.); f = f * (1 - q) + np.float32([.10, .95, .72]) * q
        out("g", i, f, 1 - ss(44, 48, i))
# ---- the court
def h_(): pagego("h", "llm_top", (540, 262), 1.62, 17, 32, (545, 5092), 1.86, [(520, 5135.5, 56, 15)], 38, 46, 6, 190)
BX = [500, 805, 1115, 1420]; ACT = ["afraid", "innocent", "tells", "bored"]; TILE = ["7 + 1", "8 × 2", "16 + 4", "20 − 7"]; BY, BK = 772, .60
def bar():
    if "bar" not in IM: a = M.full("dock"); h, w = a.shape[:2]; m = np.zeros((h, w), np.float32); r = lambda x0, y0, x1, y1: cv2.rectangle(m, (int(x0 * w), int(y0 * h)), (int(x1 * w), int(y1 * h)), 1., -1); r(.118, .432, .154, .90); r(.846, .432, .884, .90); r(.15, .478, .85, .529); IM["bar"] = np.dstack([cv2.GaussianBlur(m, (0, 0), 1.2)] * 3)
    return IM["bar"]
def tile(t): im = Image.new("RGBA", (330, 170), CREAM); d = ImageDraw.Draw(im); d.text((165, 92), t, font=TYPE(104), fill=INKC, stroke_width=2, stroke_fill=INKC, anchor="mm"); d.rectangle((0, 0, 329, 169), outline=(24, 20, 26, 255), width=7); return tex(im)
def dock(i, z, cx, cy, acts=None, fall=0.):
    f = V("dock", z, cx, cy) * .92; t = T(z, cx, cy); b = V(bar(), z, cx, cy, cv2.INTER_LINEAR); wood = f.copy(); x0, y0 = map(int, t(330, BY - 14)); x1, y1 = map(int, t(1590, BY + 34)); cv2.rectangle(f, (x0, y0), (x1, y1), (.10, .17, .27), -1); cv2.rectangle(f, (x0, y0), (x1, int(mix(y0, y1, .35))), (.17, .29, .45), -1); cv2.rectangle(f, (x0, y0), (x1, y1), (.03, .03, .04), max(2, int(5 * z)))
    for x in (400, 1520): p, q = t(x, BY + 34), t(x + 44, BY + 128); cv2.rectangle(f, tuple(map(int, p)), tuple(map(int, q)), (.08, .14, .22), -1); cv2.rectangle(f, tuple(map(int, p)), tuple(map(int, q)), (.03, .03, .04), max(2, int(5 * z)))
    for n in range(4): a, g, dx, dy = (acts or {}).get(n, (ACT[n], (i + 5 * n) % 24, 0, 0)); X, Y = t(BX[n] + dx, BY + dy); f = runner(f, a, g, X, Y, BK * z)
    f = f * (1 - b) + wood * b
    for n in range(4): dr = fall if n == 1 else 0; X, Y = t(BX[n], 648 + 9 * dr * dr); f = lay(f, tile(TILE[n]), X, Y, 214 * z, .02 * math.sin(i * .2 + n) + .10 * dr, lit=.95)
    return f
def i_():  # one of them did it
    for i in frames("i"): u = ez(i / 30.); f = dock(i, mix(1.02, 1.22, u), mix(960, 905, u), mix(545, 560, u)); out("i", i, f, ss(-2, 5, i))
WHEN = [(.345, 14), (.225, 19), (.605, 24), (.692, 29), (.775, 34), (.492, 39)]
def j_():  # they are loud before you see them
    a = M.full("door"); l = a.max(2, keepdims=True); IM["dk"] = np.clip(a * (np.clip((l - .80) / .16, 0, 1) * .95 + .030), 0, 1); x_ = (np.arange(a.shape[1]) / a.shape[1])[None, :, None]
    for i in frames("j"):
        lit = np.zeros((1, a.shape[1], 1)); [lit := np.maximum(lit, np.exp(-np.abs((x_ - x) / .058) ** 4) * ss(t, t + 2, i)) for x, t in WHEN]; al = ss(43, 47, i); lit = (np.maximum(lit, al)).astype(np.float32); f = IM["dk"] * (1 - lit) + a * lit; z = 1.10 - .13 * ez((i - 5) / 44.); cx, cy = 910, 512; w = ss(4, 6, i)
        g = VR(f.astype(np.float32), z, cx, cy); m = VR((hair("door") * lit).astype(np.float32), z, cx, cy); hit = [i - t for _, t in WHEN] + [i - 5]; g = g * w * (1 + .5 * math.exp(-(i - 5) / 2.)) if i >= 5 else g * 0
        for h in hit: g = shake(g, h, 7, 1.6); m = shake(m, h, 7, 1.6)
        out("j", i, g, 1., m)
def k_():  # silence in court
    for i in frames("k"):
        if i < 22: u = ez(i / 22.); f = V("judge_up", mix(1.75, 1.04, u), mix(700, 960, u), mix(330, 540, u))
        else: j = i - 22; f = V("judge_hit", 1.04 + .10 * math.exp(-j / 3.) + .02 * j / 22., 960, 560 + 20 * math.exp(-j / 3.)); f = shake(f * (1 + 5e-1 * math.exp(-j / 1.2)), j, 26, 3.4)
        out("k", i, f, ss(-3, 3, i))
SUN = dict(j1=(425, 212, 170), j2=(349, 214, 123), j3=(417, 205, 166), j4=(429, 195, 162), j5=(423, 172, 163), j6=(456, 174, 155))
def leap(n, i):  # every drawing is moved until its sun lies on the same spot
    q = f"j{n}"; x, y, r = [v / 858.7 * 1920 for v in SUN[q]]; g = 1.0 + .16 * i / 84.; z = g * (338. / (r if n != 2 else 330)); X, Y = 960 - 10 * math.sin(i * .05), 505 - 26 * math.sin(math.pi * i / 84.); return P_(q, z, x + (960 - X) / z, y + (540 - Y) / z)
def l_():  # one leap
    for i in frames("l"):
        n = min(5, i // 14); j = i - 14 * n; f, m = leap(n + 1, i)
        if n and j < 4:  # the lamp behind them flares up, and it is somebody else
            q = (1., .55, .25, .08)[j]; r = np.hypot(xx - 960, yy - 505); f = f * (1 + .8 * q) + (np.exp(-(r / 620.) ** 2)[..., None] * np.float32([.42, .74, .95]) * q if j else np.exp(-(r / 900.) ** 2)[..., None] * np.float32([.62, .90, 1.])); m = m * (1 - q)
        out("l", i, f, ss(-1, 3, i), m)
def m_():  # the ball has made up its mind
    for i in frames("m"):
        u = min(1, i / 33.); z = 1.0 + 3.4 * u ** 2.6; q = ez(u * 1.3); f = dock(i, z, mix(960, BX[1] + 6, q), mix(545, 500, q), {1: ("innocent", (i * 1) % 24, 0, 0) if i < 21 else ("gulp", min(38, 26 + (i - 21)), 0, 0)}); n = np.hypot((xx - 960) / 960, (yy - 540) / 540)[..., None]; r = 1 + .035 * u * (1 + math.sin(i * 1.9))
        f = rush(f.astype(np.float32), .16 * u ** 2) * (1 - .55 * u * np.clip(n - .45, 0, 1)); out("m", i, cam(f.astype(np.float32), r, 960, 540))
def n_():  # and there it stays for a moment, like a picture on a wall
    for i in frames("n"):
        if i < 34: f, m = P_("painted", .935 + .035 * i / 34., 945, 520); f = f * (1 + 1.6 * math.exp(-i / 1.3)); out("n", i, f, 1., m, d=0)
        else: j = i - 34; f = dock(i, 1.42 - .10 * j / 30., 850, 560, {1: ("struck", min(34, int(j * 1.25)), 0, 0), 0: ("afraid", i % 24, -20 * ss(0, 4, j), 0), 2: ("tells", i % 24, 0, 0)}, min(9, max(0, j - 2) * .8)); out("n", i, shake(f * (1 + .6 * math.exp(-j / 1.5)), j, 16))
# ---- the board
FIG = (146, 92, 808, 470); ROW = [("oracle", "Oracle", 32, "22.5%"), ("teacher", "OPD, the teacher", 16, "20.1%"), ("player-solution", "OPSD", 14, "14.4%"), ("step-coach", "Step rewards", 5, "22.8%"), ("calm-judge", "Discounted RL", 2, "20.4%"), ("angry-judge", "Normal RL", 0, "7.8%")]; RANK = [1, 3, 4, 0, 2, 5]
def chibi(n):
    if n not in IM: a = cv2.imread(P + f"chibi_{n}.png", -1).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]; IM[n] = a
    return IM[n]
def txt(s, z, col, w, anchor="lm"): im = Image.new("RGBA", (w, int(z * 1.5)), col[:3] + (0,)); ImageDraw.Draw(im).text((0 if anchor[0] == "l" else w, z * .78), s, font=TYPE(z), fill=col, anchor=anchor); return tex(im)
def o_():  # right five times. best of them all
    for i in frames("o"):
        if i < 46:  # his own figure
            u = ss(0, 6, i); f = np.zeros((H, W, 3), np.float32) + np.float32([.030, .026, .034]); a = G.crop("fig", *FIG); f = lay(f, a, 960, 540 + 24 * (1 - u), 1400 * (1 + .02 * i / 46.), lit=1.); m = (np.float32(np.abs(cv2.cvtColor(np.clip(f, 0, 1), cv2.COLOR_BGR2HSV)[..., 1]) > .35) * (yy > 220))[..., None]; m = np.dstack([m] * 3); out("o", i, f * u, 1., m, d=0, hair=.62); continue
        j = i - 46; f = np.zeros((H, W, 3), np.float32) + np.float32([.030, .026, .034]); mk = np.zeros_like(f); BW, BH = 1300, 830; x0, y0 = 960 - BW // 2, 540 - BH // 2; op = ez(j / 6.)
        cv2.rectangle(f, (x0, y0), (x0 + BW, y0 + BH), (.045, .05, .06), -1); cv2.rectangle(f, (x0, y0), (x0 + BW, y0 + BH), (.20, .30, .40), 8, cv2.LINE_AA); f = D.over(f, D.warp(txt("solved on the first try", 62, (226, 217, 198, 255), 900), 1, 0, 0, x0 + 50, y0 + 28)); f = D.over(f, D.warp(txt("pass@1", 40, (150, 144, 136, 255), 300, "rm"), 1, 0, 0, x0 + BW - 350, y0 + 42))
        s = ez((j - 30) / 15.); top = ss(47, 52, j)
        for r, (c, name, _, v) in sorted(enumerate(ROW), key=lambda q: q[1][0] == "step-coach"):
            y = y0 + 180 + 115 * mix(r, RANK[r], s); best = c == "step-coach"; cv2.line(f, (x0 + 40, int(y + 56)), (x0 + BW - 40, int(y + 56)), (.10, .11, .13), 2, cv2.LINE_AA)
            if best and s > 0: cv2.rectangle(f, (x0 + 26, int(y - 55)), (x0 + BW - 26, int(y + 55)), tuple(float(q) for q in mix(np.float32([.075, .08, .09]), np.float32([.05, .20, .14]), top)), -1); cv2.rectangle(f, (x0 + 26, int(y - 55)), (x0 + BW - 26, int(y + 55)), tuple(float(q) for q in np.float32(LIME) * (.25 + .75 * top)), 4, cv2.LINE_AA)
            p = D.warp(chibi(c), .205 * (1 + .10 * top * abs(math.sin(j * .5)) if best else 1), 300, 300, x0 + 115, y); f = D.over(f, p); mk = np.maximum(mk, p[..., 3:] * np.ones(3, np.float32)); col = (226, 217, 198, 255); f = D.over(f, D.warp(txt(name, 58, col, 760), 1, 0, 0, x0 + 210, y - 43))
            on = min(1, max(0, (j - 8 - 2.5 * r) / 3.)); w = lay(np.zeros_like(f), txt(v, 74, (176, 240, 70, 255) if best and top > .5 else col, 330, "rm"), x0 + BW - 225, y + 4, 330, 0, 1, max(.02, on), lit=1.); f = np.maximum(f, w)
        z = 1.0 + .05 * ez((j - 46) / 30.); f, mk = [cam(q.astype(np.float32), z, 960, 330) for q in (f, mk)]; out("o", i, shake(f * op, j - 46, 12), 1., mk * op, d=0)
def p_():  # the smallest room in town
    for i in frames("p"): f, m = P_("cheer", 1.08 - .075 * (1 - (1 - i / 36.) ** 3), 960 + 6 * math.sin(i * 1.1), 528 - 7 * abs(math.sin(i * .55))); f = f * (1 + .8 * math.exp(-i / 1.6)); out("p", i, shake(f, i, 14, 4.), 1. - ss(31, 36, i), shake(m, i, 14, 4.))
# ---- morning
SCR = (904, 303, 1466, 620); PAGE = (138, 122, 596, 337)
def q_():  # his own question, where he wrote it
    pg = G.page("llm_top"); x, y, w, h = PAGE; a = pg[2 * y:2 * (y + h), 2 * x:2 * (x + w)].copy(); sw, sh = (SCR[2] - SCR[0]) * 3, (SCR[3] - SCR[1]) * 3; a = cv2.resize(a, (sw, sh), interpolation=cv2.INTER_AREA); yy_, xx_ = np.mgrid[0:sh, 0:sw].astype(np.float32); e = np.clip(np.minimum(np.minimum(xx_, sw - xx_) / 40., np.minimum(yy_, sh - yy_) / 34.), 0, 1)[..., None]; a = (cv2.GaussianBlur(a, (0, 0), 1.1) * .84 + cv2.GaussianBlur(a, (0, 0), 14) * .55 + np.float32([.075, .062, .055])) * (1 - .30 * np.clip((xx_ / sw + yy_ / sh - .9), 0, 1))[..., None] * (.35 + .65 * e)
    base = cv2.resize(M.full("lap"), (W, H), interpolation=cv2.INTER_AREA); big = M.full("lap"); k = big.shape[1] / 1920.
    for i in frames("q"):
        u = ez((i - 14) / 34.); z = mix(2.75, 1.0, u); cx, cy = mix(1185, 960, u), mix(470, 540, u); on = 1 - ss(42, 53, i) * 1.; on *= 1 + .02 * math.sin(i * 2.2); f = VR(big, z, cx, cy); t = T(z, cx, cy); sx, sy = t((SCR[0] + SCR[2]) / 2, (SCR[1] + SCR[3]) / 2); f = f + np.exp(-((xx - sx) / (620 * z)) ** 2 - ((yy - sy - 150 * z) / (330 * z)) ** 2)[..., None] * np.float32([.13, .11, .10]) * on
        g = lay(np.zeros_like(f), np.dstack([a, np.ones(a.shape[:2], np.float32)]).astype(np.float32), sx, sy, (SCR[2] - SCR[0]) * z, 0, lit=1.); m = lay(np.zeros_like(f), np.ones((sh, sw, 4), np.float32), sx, sy, (SCR[2] - SCR[0]) * z, 0, lit=1.); f = f * (1 - m * on) + (f * .25 + g) * m * on; out("q", i, f, ss(-1, 5, i), d=.2)
def glint(f, x, y, r, a): return f + (np.exp(-np.abs(xx - x) / (r * 1.0) - np.abs(yy - y) / (r * .05)) + np.exp(-np.abs(yy - y) / (r * 1.0) - np.abs(xx - x) / (r * .05)) + .5 * np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / (r * .5) ** 2))[..., None] * np.float32([.55, .85, 1.]) * a
def r_():  # she gave it to everybody who came a little closer
    for i in frames("r"): z = 1.05 + .05 * i / 40.; f = VR(M.full("face"), z, 940, 545); x, y = T(z, 940, 545)(556, 528); f = f + np.exp(-((xx - x) ** 2 + (yy - y) ** 2) / 420. ** 2)[..., None] * np.float32([.02, .07, .10]) * (1 + .3 * math.sin(i * .3)); f = glint(f, x - 6, y - 70, 60, .9 * math.exp(-((i - 14) / 4.) ** 2)); out("r", i, f, 1., d=.5)
def s_():  # you. no: you
    for i in frames("s"):
        f = VR(M.full("offer"), 1.10, 990, 575); t = T(1.10, 990, 575); X, Y = t(1330, 982); f = runner(f, "notme", min(62, i), X, Y, .42 * 1.10, True, L0=(.92, 1.0, 1.1), L1=(.50, .48, .54)); x, y = t(984, 636); f = glint(f, x, y - 14, 26, .5 * math.exp(-((i - 8) / 3.) ** 2)); out("s", i, f, d=.5)
QUAD = np.float32([[440, 173], [1483, 176], [1468, 797], [421, 808]])
def t_():  # november. it had looked so bad
    im = Image.new("RGBA", (1000, 600), INKC[:3] + (0,)); ImageDraw.Draw(im).text((500, 318), "0%", font=fnt(470), fill=INKC, anchor="mm"); t = np.asarray(im)[..., 3].astype(np.float32) / 255; mk = cv2.warpPerspective(t, cv2.getPerspectiveTransform(np.float32([[0, 0], [1000, 0], [1000, 600], [0, 600]]), QUAD), (W, H)); b = cv2.resize(M.full("unfold"), (W, H), interpolation=cv2.INTER_AREA); l = cv2.GaussianBlur(b.mean(2), (0, 0), 3); gx, gy = cv2.Sobel(l, cv2.CV_32F, 1, 0), cv2.Sobel(l, cv2.CV_32F, 0, 1); mk = cv2.remap(mk, xx + gx * 60, yy + gy * 60, cv2.INTER_LINEAR); f0 = b * (1 - .86 * mk[..., None]) + b * np.float32([.13, .10, .12]) * .86 * mk[..., None]
    for i in frames("t"): z = 1.03 + .07 * ez(i / 36.); out("t", i, cam(f0, z, 950, mix(500, 480, i / 36.)), d=.4)
def paper(kind):
    if "pp" + kind in IM: return IM["pp" + kind]
    w, h = 420, 270; im = Image.new("RGBA", (w, h), CREAM); d = ImageDraw.Draw(im); c = lambda s, z, y=h / 2 + 8, f=fnt: d.text((w / 2, y), s, font=f(z), fill=INKC, anchor="mm")
    x = lambda: [d.line(q, fill=(34, 28, 34, 255), width=11) for q in (((70, 50), (350, 225)), ((345, 55), (75, 222)))]
    if kind == "0%": c("0%", 205)
    elif kind == "sorry": c("sorry", 150)
    elif kind == "proof": m = M.math_(M.TWELFTH, 80, INKC); m = m.resize((370, int(m.height * 370 / m.width)), Image.LANCZOS); im.alpha_composite(m, (25, 24)); d.text((w / 2, 180), "proof?", font=M.HIS(200), fill=(30, 24, 40, 255), anchor="mm")
    elif kind == "sorted": [d.text((w / 2, y), s, font=M.MINE("the output", 320), fill=INKC, anchor="mm") for s, y in (("the output", 88), ("is sorted", 186))]
    elif kind == "free": c("free!", 150)
    elif kind == "primes": c("2, 3 and 5", 82, 92); c("are primes", 82, 188)
    elif kind == "8 × 2": c("8 × 2", 128, h / 2 + 10, TYPE)
    else: c(kind, 100, h / 2 + 8, TYPE); x()
    d.rectangle((0, 0, w - 1, h - 1), outline=(24, 20, 26, 255), width=6); t = tex(im); g = np.random.default_rng(len(kind) * 7 + ord(kind[0])); k = np.ones((h, w), np.float32)
    for _ in range(9): a, b, e = g.uniform(-1, 1), g.uniform(-1, 1), g.uniform(-.5, .5); Y_, X_ = np.mgrid[0:h, 0:w].astype(np.float32); s_ = (a * (X_ / w - .5) + b * (Y_ / h - .5) + e * .3) / math.hypot(a, b); k *= 1 + .05 * np.sign(s_) - .22 * np.exp(-np.abs(s_) * 260)
    t[..., :3] *= np.clip(k, .5, 1.1)[..., None]; IM["pp" + kind] = t; return t
def star(f, x, y, r, a=-.12):
    f = f.copy(); P5 = [(x + (r if n % 2 == 0 else r * .44) * math.sin(a + n * math.pi / 5), y - (r if n % 2 == 0 else r * .44) * math.cos(a + n * math.pi / 5)) for n in range(10)]; q = lambda L: (np.float32(L) * 8).astype(np.int32)
    for n in range(10): cv2.fillPoly(f, [q([(x, y), P5[n], P5[(n + 1) % 10]])], (.20, .66, .98) if n % 2 else (.42, .86, 1.), cv2.LINE_AA, 3)
    cv2.polylines(f, [q(P5)], True, (.03, .04, .06), max(2, int(r * .09)), cv2.LINE_AA, 3); return f
PIN = [("proof", 1125, 300, 14, .03), ("sorry", 1392, 372, 32, -.03), ("by rfl", 1660, 300, 46, .02), ("primes", 1010, 545, 52, -.02), ("free", 1255, 140, 57, .03), ("by simp", 925, 170, 61, -.03), ("sorted", 1680, 530, 65, -.02), ("8 × 2", 1520, 125, 68, .03), ("by ring", 1770, 165, 71, -.04)]
def u_():  # and the credit goes to
    b = cv2.resize(M.full("wall2"), (W, H), interpolation=cv2.INTER_AREA); wall = np.median(b[300:420, 760:900].reshape(-1, 3), 0); hd = np.zeros((H, W), np.float32); bx = np.s_[318:640, 560:706]; hd[bx] = (np.abs(b[bx] - wall).max(2) > .10).astype(np.float32); hd = cv2.GaussianBlur(cv2.morphologyEx(hd, cv2.MORPH_CLOSE, np.ones((9, 9))), (0, 0), 1.); hd = np.dstack([hd] * 3); chair = 1.
    man = np.clip((620 - xx + 0 * yy) / 6, 0, 1)
    for i in frames("u"):
        f = b.copy(); PP = [("0%", 790, 425, -9, -.02)] + PIN
        for kind, x, y, t0, r in PP:
            if i >= t0: p = min(1, (i - t0) / 3.); f = f * (1 - .30 * np.exp(-((xx - x - 9) / 128) ** 6 - ((yy - y - 11) / 86) ** 6)[..., None] * p); f = lay(f, paper(kind), x, y - 5 * (1 - p), (248 if kind == "0%" else 232) * (1 + .10 * (1 - p)), r, lit=.93); cv2.circle(f, (int(x), int(y - 66)), 6, (.10, .14, .62), -1, cv2.LINE_AA)
        f = f * (1 - hd) + b * hd
        g = i - 12 if i < 28 else (i - 30) if i < 66 else 30; g = max(0, g); a = ("pin", min(38, g)) if i < 28 else ("pin", min(16, g % 18)) if i < 64 else ("pin", min(38, 18 + (i - 64)))
        go = ez((i - 8) / 74.); s_ = xx + .42 * yy; edge = 560 + 2100 * go; L = 1 / (1 + np.exp(np.clip((s_ - edge) / 60., -30, 30))) * (s_ > 640); bar_ = np.minimum(np.abs((s_ - 200 * go) % 235 - 117) / 9., np.abs((yy - .30 * xx + 2000) % 300 - 150) / 9.); L = L * (.18 + .82 * np.clip(bar_ - .4, 0, 1)); L = cv2.GaussianBlur(L.astype(np.float32), (0, 0), 5) * np.clip((xx - 610) / 60., 0, 1); L = L * (1 - .75 * hd[..., 0]); f = f * (1 + L[..., None] * np.float32([.10, .62, 1.05])) + L[..., None] * np.float32([.0, .035, .055]); q = float(ss(24, 52, i)); f = runner(f, *a, 1372, 868, .37, L0=mix(np.float32((1.0, 1.02, 1.08)), np.float32((1.0, 1.35, 1.65)), q), L1=mix(np.float32((.58, .55, .62)), np.float32((.62, .78, .92)), q)); f = star(f, 900, 356, 37); f = glint(f, 895, 334, 34, .9 * math.exp(-((i - 5) / 2.5) ** 2) + .8 * math.exp(-((i - 74) / 4.) ** 2))
        z = 1.10 - .09 * ez(i / 70.); f = cam(f.astype(np.float32), z, mix(860, 960, ez(i / 70.)), 500); w = ss(82, 96, i); f = f * (1 - w) + np.float32([.60, .84, .98]) * w; out("u", i, f, d=.5)
if __name__ == "__main__": os.makedirs(R, exist_ok=True); [globals()[q + "_"]() for q in sys.argv[1:]]
