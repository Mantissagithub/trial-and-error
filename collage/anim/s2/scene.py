"""scene 2, morning.  python3 s2/scene.py room headphones stare spark wall smile write pages
frames land in s2/raw/<letter>_###.png, s2/build.sh stitches them. 12 frames = one beat of the music"""
import math, os, sys
import calendar, cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, A + "/co")
import scene as S
from scene import W, H, ss, view, over, grade, clock
cv2.setNumThreads(3); R = A + "/s2/raw"; F2 = A + "/../s02_morning/final/"; PP = A + "/../s02_morning/papers/"; SITE = A + "/../shots_site/"  # real screenshots of pradheep.dev
LIME = np.float32([.10, .98, .76])
def rd(n): return cv2.imread(F2 + n + ".png", -1).astype(np.float32) / 255
def save(k, i, f): cv2.imwrite(f"{R}/{k}_{i:03d}.png", (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def blur(a, s): return cv2.resize(cv2.GaussianBlur(cv2.resize(a, None, fx=.25, fy=.25, interpolation=cv2.INTER_AREA), (0, 0), s / 4), (a.shape[1], a.shape[0]))
def add_light(f, x, y, rx, ry, col, k): yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); g = np.exp(-((xx - x) / rx) ** 2 - ((yy - y) / ry) ** 2)[..., None]; return f + g * np.float32(col) * k

# ---------- paper: the real first pages, his own blog post gets a page in the look of his site ----------
IDEAS = [  # key, real title, title box on the page as fractions, cover on his site, sheet and quarter of the chalk drawing
    ("hc", "Hyper-Connections", (.160, .094, .465, .128), "hyperconnections.png", "a", 0), ("mhc", "mHC: Manifold-Constrained Hyper-Connections", (.185, .112, .805, .146), "mhc.png", "a", 1),
    ("kl", "KL Divergence: Forward vs Reverse, and Deriving k1, k2, k3 Estimators", (.105, .122, .632, .252), "kl.png", "a", 2), ("maxrl", "Maximum Likelihood Reinforcement Learning", (.170, .109, .830, .143), "maxrl.png", "a", 3),
    ("composer2", "Composer 2 Technical Report", (.160, .093, .505, .128), "composer2.png", "b", 0), ("dppo", "Rethinking the Trust Region in LLM Reinforcement Learning", (.160, .106, .812, .141), "dppo.png", "b", 1), ("polar", "Polar: Agentic RL on Any Harness at Scale", (.090, .093, .672, .128), "polar.png", "b", 2)]
def page(key):
    if key != "kl": a = cv2.imread(PP + key + ".png"); a = cv2.resize(a, (1000, int(1000 * a.shape[0] / a.shape[1])), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; a = a ** 1.9 * np.float32([.86, .91, .93]); y0, y1 = int(IDEAS[6][2][1] * a.shape[0]), int(IDEAS[6][2][3] * a.shape[0]); a[y0:y1] = np.where((key == 'polar') & (a[y0:y1].min(2, keepdims=True) < .6), a[y0:y1] * .35, a[y0:y1])
    else: a = np.clip(cv2.resize(cv2.imread(SITE + "kl.png"), (1000, 1294), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 * 1.25 + .02, 0, 1)
    for x0, y0, x1, y1 in {"hc": [(.17, .190, .80, .224)], "maxrl": [(.25, .226, .75, .248)], "mhc": [(.28, .912, .74, .945)], "dppo": [(.05, .895, .50, .935)]}.get(key, []): h = a.shape[0]; a[int(y0 * h):int(y1 * h), int(x0 * 1000):int(x1 * 1000)] = np.float32([.86, .91, .93])  # nobody's email goes in the film
    a = np.ascontiguousarray(a); cv2.rectangle(a, (0, 0), (a.shape[1] - 1, a.shape[0] - 1), (.05, .03, .06), 7); return np.dstack([a, np.ones(a.shape[:2], np.float32)])
def put(f, tex, c, w, rot=(0, 0, 0), lit=1., shadow=0.):  # a sheet in space: tilt x, tilt y, turn
    h = w * tex.shape[0] / tex.shape[1]; q = np.array([[-w, -h, 0], [w, -h, 0], [w, h, 0], [-w, h, 0]]) / 2; a, b, g = rot; ca, sa, cb, sb, cg, sg = [t(v) for v in (a, b, g) for t in (math.cos, math.sin)]
    M = np.array([[cg, -sg, 0], [sg, cg, 0], [0, 0, 1]]) @ np.array([[cb, 0, sb], [0, 1, 0], [-sb, 0, cb]]) @ np.array([[1, 0, 0], [0, ca, -sa], [0, sa, ca]]); p = q @ M.T; p = np.float32(p[:, :2] * (1600 / (1600 - p[:, 2:])) + c)
    if p[:, 0].max() < 0 or p[:, 0].min() > W or p[:, 1].max() < 0 or p[:, 1].min() > H or abs(cv2.contourArea(p)) < 40: return f
    k = max(1, tex.shape[1] / w / 1.6); t = cv2.resize(tex, None, fx=1 / k, fy=1 / k, interpolation=cv2.INTER_AREA); src = np.float32([[0, 0], [t.shape[1], 0], [t.shape[1], t.shape[0]], [0, t.shape[0]]]); L = cv2.warpPerspective(t, cv2.getPerspectiveTransform(src, p), (W, H), flags=cv2.INTER_LINEAR)
    if shadow: f = f * (1 - .55 * blur(cv2.warpAffine(L[..., 3], np.float32([[1, 0, shadow * .7], [0, 1, shadow]]), (W, H)), shadow)[..., None])
    return f * (1 - L[..., 3:]) + L[..., :3] * lit

MON = "january february march april may june july august september october november december".split(); INTER = "/usr/share/fonts/opentype/inter/Inter-%s.otf"
def cal(m, day=0):
    """the wall calendar, real 2026 dates, the day he published gets a red ring"""
    w, h = 460, 500; im = Image.new("RGB", (w, h), (246, 238, 222)); d = ImageDraw.Draw(im); d.rectangle((0, 0, w, 128), fill=(178, 40, 58)); f = ImageFont.truetype(S.FONT + "/ComicNeue-Bold.ttf", 84); d.text((w / 2, 66), MON[m - 1], font=f, fill=(252, 244, 230), anchor="mm"); g = ImageFont.truetype(INTER % "SemiBold", 31)
    for y, wk in enumerate(calendar.monthcalendar(2026, m)):
        for x, q in enumerate(wk):
            if q: cx, cy = 48 + x * 61, 172 + y * 58; d.text((cx, cy), str(q), font=g, fill=(178, 40, 58) if x == 6 else (52, 44, 58), anchor="mm"); (d.arc((cx - 29, cy - 27, cx + 30, cy + 28), 20, 395, fill=(214, 24, 50), width=7) if q == day else None)
    a = np.ascontiguousarray(np.asarray(im)[..., ::-1].astype(np.float32) / 255); cv2.rectangle(a, (0, 0), (w - 1, h - 1), (.05, .03, .06), 9); cv2.line(a, (0, 128), (w, 128), (.05, .03, .06), 5); [cv2.circle(a, (x, 12), 7, (.05, .03, .06), -1, cv2.LINE_AA) for x in range(50, w, 72)]
    return np.dstack([a, np.ones((h, w), np.float32)])
WHEN = {"hc": (1, 11), "mhc": (2, 7), "kl": (2, 11), "maxrl": (3, 3), "composer2": (4, 3), "dppo": (5, 21), "polar": (5, 28)}

def room(n=22):  # night runs out: the clock hands race from three to seven, the sun comes up, the papers come down
    night, day = S.rd("3a_room")[..., :3], rd("room")[..., :3]; cc, cr = (1806, 212), 57; box = (slice(cc[1] - cr, cc[1] + cr), slice(cc[0] - cr, cc[0] + cr))
    for i in range(n):
        k = ss(2, 14, i); b = night * (1 - k) + day * k; c = cv2.resize(clock(0, 3 + 4 * ss(1, 15, i)), (2 * cr, 2 * cr), interpolation=cv2.INTER_AREA); c[..., :3] *= np.float32([.50, .35, .33]) * (1 - k) + np.float32([.80, .80, .88]) * k; b = b.copy(); b[box] = over(b[box], c); jan = cv2.resize(cal(1), (138, 150), interpolation=cv2.INTER_AREA); jan[..., :3] *= np.float32([.80, .80, .88]); jan[..., 3] *= k; b[300:450, 1737:1875] = over(b[300:450, 1737:1875], jan)
        f = view(b, 1.12 - .06 * i / n, 1200, 520); f = f * ss(-3, 5, i) + np.float32([.10, .25, .42]) * .35 * math.exp(-((i - 11) / 4.) ** 2)
        p = cv2.imread(f"{A}/last/papers/{i:04d}.png", -1).astype(np.float32) / 255; p[..., :3] *= .62 + .38 * k; f = over(f, p)  # s2/papers.py
        save("a", i, grade(f, 500 + i, .12))

def headphones(n=14):  # thup. the world goes soft and quiet
    bg = blur(rd("room")[..., :3], 14); him = rd("headphones"); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = np.hypot(xx - 790, yy - 460)
    for i in range(n):
        dy = {0: 64, 1: 44, 2: 26, 3: 12, 4: 4, 5: -5, 6: 7, 7: 2}.get(i, 0); f = view(bg, 1.5 + .004 * i, 1250, 330); q = ss(5, 9, i); g = f.mean(2, keepdims=True); f = f * (1 - .35 * q) + g * .35 * q
        if i >= 6: r = (i - 5) * 120; ring = np.exp(-((d - r) / 16) ** 2)[..., None] * max(0, 1 - (i - 6) / 6); f = f + ring * .5
        f = over(f, view(him, 1.04 + .006 * i, 1000, 600, 0, dy)); f = cv2.GaussianBlur(f, (0, 0), 7 * (1 - i / 5.)) if i < 5 else f; save("b", i, grade(f, 530 + i, .12))

def eyes_shut(im, box):  # roku blinks: his lime dots become thin lines
    im = im.copy(); y0, y1, x0, x1 = box; p = im[y0:y1, x0:x1]; m = ((p[..., 1] > .6) & (p[..., 0] < .45)).astype(np.uint8); n, lab, st, ce = cv2.connectedComponentsWithStats(m)
    m = cv2.dilate(m, np.ones((11, 11), np.uint8)) > 0; p[m, :3] = (.10, .085, .09)
    for j in range(1, n):
        if st[j, 4] > 60: x, y, w, h = st[j, :4]; cv2.line(p, (int(x), int(y + h * .55)), (int(x + w), int(y + h * .55)), (.10, .85, .62, 1), 4, cv2.LINE_AA)
    return im
TURNS = [("hc", 8), ("mhc", 5), ("maxrl", 4), ("composer2", 3), ("dppo", 2), ("polar", 4)]  # frames he stays on each page, he gets faster
def reading():  # over his shoulder: real papers, one after the other. roku sulks behind the mug
    k = 1.28; q = np.float32([(627, 268), (1099, 269), (1142, 806), (546, 806)]) * k; A_, B_ = rd("ots_a")[..., :3], rd("ots_b")[..., :3]
    def sheet(im, polys, holes=()):
        m = np.zeros(im.shape[:2], np.uint8); [cv2.fillPoly(m, [np.int32(np.float32(v) * k)], 1) for v in polys]; [cv2.fillPoly(m, [np.int32(np.float32(v) * k)], 0) for v in holes]
        hi, lo = im.max(2), im.min(2); m &= ((hi > .42) & ((hi - lo) / np.maximum(hi, .01) < .30)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(lab, [v for v in range(1, n) if st[v, 4] > 2500]).astype(np.uint8); return cv2.GaussianBlur(cv2.erode(m, np.ones((3, 3), np.uint8)).astype(np.float32), (3, 3), 0)[..., None]
    full = [(627, 268), (1099, 269), (1142, 806), (546, 806)]; ma = sheet(A_, [full], [[(940, 812), (1010, 800), (1062, 770), (1098, 722), (1112, 700), (1160, 690), (1160, 820)]])
    mb = sheet(B_, [[(562, 806), (640, 772), (712, 722), (764, 650), (800, 570), (818, 480), (822, 400), (828, 330), (846, 268), (1103, 270), (1142, 806)], [(627, 268), (748, 268), (700, 312), (664, 356), (634, 420), (612, 440)]])
    tex = {n: cv2.warpPerspective(page(n)[9:-9, 9:-9, :3], cv2.getPerspectiveTransform(np.float32([[0, 0], [982, 0], [982, page(n).shape[0] - 18], [0, page(n).shape[0] - 18]]), q), (2048, 1152), flags=cv2.INTER_AREA) for n, _ in TURNS}
    pr = lambda im, m, n: im * (1 - m) + np.clip(im * tex[n] * 1.12, 0, 1) * m; i = 0; seq = []
    for v, (n, hold) in enumerate(TURNS): seq += [(A_, ma, n)] * hold + ([(B_, mb, TURNS[v + 1][0])] * 2 if v < 5 else [])
    for im, m, n in seq: save("bx", i, grade(view(pr(im, m, n), 1.02 + .0022 * i, 1000, 620, 0, 3 if im is B_ else 0), 545 + i, .22)); i += 1
    print("reading", i)
def him_at_wall(n):  # nothing in his hands. his face and roku come from the matching drawing, the body from the empty handed one
    b = rd("stare_empty"); m = (b[..., 3] > .5).astype(np.uint8); dark = (b[..., :3].max(2) < .16).astype(np.uint8); c, lab, st, _ = cv2.connectedComponentsWithStats(m); a = (lab == lab[500, 1010]).astype(np.uint8); a = cv2.morphologyEx(a, cv2.MORPH_OPEN, np.ones((7, 7), np.uint8)); c, lab, st, _ = cv2.connectedComponentsWithStats(a); a = np.minimum((lab == lab[500, 1010]), 1).astype(np.float32); a = np.minimum(cv2.GaussianBlur(a, (3, 3), 0), b[..., 3])
    v = rd(n); yy, xx = np.mgrid[0:1152, 0:2048].astype(np.float32); k = np.maximum(1 - ss(560, 625, yy), ss(880, 960, xx))[..., None]; o = b.copy(); o[..., :3] = b[..., :3] * (1 - k) + v[..., :3] * k; o[..., 3] = a; return o
def back(z, dx=0): return view(ROOM, z, 1075, 470, dx)
def stare(n=24):  # nothing happens. that is the joke
    global ROOM; ROOM = blur(rd("room")[..., :3], 9); him = him_at_wall("stare"); shut = eyes_shut(him, (380, 500, 1330, 1480))
    for i in range(n):
        f = back(1.22 + .002 * i); h = shut if i in (9, 10, 17, 18) else him; f = over(f, view(h, 1.03 + .0022 * i, 1024, 460, 0, 2.2 * math.sin(i * .5)))
        save("c", i, grade(f, 560 + i, .10))
def spark(n=10):
    global ROOM; ROOM = blur(rd("room")[..., :3], 9); a, b = him_at_wall("stare"), him_at_wall("stare_spark"); pts = [(963, 361), (1121, 361)]
    for i in range(n):
        z = 1.75 + .30 * ss(0, 9, i); f = view(ROOM, z * .9, 1024, 400); f = over(f, view(a if i < 2 else b, z, 1024, 400, px=(960, 470)))
        if i >= 2:
            g = np.zeros((H, W), np.float32); s = [0, 0, 1.5, 1.0, .75, .95, .7, .9, .7, .85][i]
            for x, y in pts: k = W / 2048 * z; X, Y = 960 + (x - 1024) * k, 470 + (y - 400) * k; [cv2.line(g, (int(X - dx * 95 * s), int(Y - dy * 95 * s)), (int(X + dx * 95 * s), int(Y + dy * 95 * s)), 1., 3, cv2.LINE_AA) for dx, dy in ((1, 0), (0, 1))]
            f = f + (cv2.GaussianBlur(g, (0, 0), 3) * .7 + blur(g, 20) * .35)[..., None] * LIME
        save("d", i, grade(f, 590 + i, .3))
def smile(n=12):
    global ROOM; ROOM = blur(rd("room")[..., :3], 9); a, b = him_at_wall("stare_spark"), him_at_wall("stare_smile")
    for i in range(n): k = float(i > 1); z = 1.45 - .22 * ss(0, 8, i); f = view(ROOM, z, 1075, 470) * (1 - .25 * (1 - k)); f = over(f, view(a * (1 - k) + b * k, z, 1024, 420, px=(960, 450))); f = add_light(f, 960, 1150, 1300, 700, LIME,   .13 * math.exp(-i / 5.) + .03); save("f", i, grade(f, 620 + i, .25))

# ---------- the wall ----------
def cells():
    out = {}
    for s in "ab":
        a = rd("ideas_" + s); a = a[..., :3] * a[..., 3:] if a.shape[2] == 4 else a; a = np.clip((a - .035) * 1.06, 0, 1)
        for j in range(4):
            y, x = j // 2 * 576, j % 2 * 1024; y -= 34 * (s == "b" and j == 3); c = a[y:y + 576, x:x + 1024].copy(); n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate((c.max(2) > .12).astype(np.uint8), np.ones((9, 9), np.uint8)))
            for q in range(1, n):  # bits of a neighbour that poke over the middle line
                if st[q, 4] < 9000 and (st[q, 1] + st[q, 3] >= 560 or st[q, 1] <= 2): c[lab == q] = 0
            out[s, j] = c
    return out
yy_, xx_ = np.mgrid[0:576, 0:1024].astype(np.float32); NOISE = cv2.resize(np.random.default_rng(4).random((72, 128)).astype(np.float32), (1024, 576), interpolation=cv2.INTER_CUBIC)
def alive(key, L, t):
    """each idea moves the way it works"""
    dx = dy = 0; L = L.copy()
    if key == "hc": L *= (1 + .9 * np.clip(np.sin(xx_ / 55 - t * 1.1), 0, 1) * ss(330, 420, xx_))[..., None]
    if key == "mhc": wild = np.clip((470 - xx_) / 330, 0, 1) * (yy_ < 400); L = cv2.remap(L, xx_, yy_ + 24 * wild * np.sin(xx_ / 42 + t * 1.9), cv2.INTER_LINEAR); L *= (1 + .8 * ((np.abs((xx_ - 560 - (t * 95) % 460)) < 40) & (xx_ > 540)))[..., None]
    if key == "kl": L *= np.where(xx_ < 540, 1.7 if t < 6 else .55, .45 if t < 6 else 1.9)[..., None].astype(np.float32)
    if key == "maxrl":
        if t < 6: arrow = L[215:345, 405:800].copy(); L[215:345, 405:655] = 0; L[180:380, 655:900] *= .35
        if t in (4, 5): x = 150 if t == 4 else 290; L[215:345, x:x + 395] = np.maximum(L[215:345, x:x + 395], arrow)
        if t < 5: [cv2.line(L, (int(430 + 90 * ((q * 37 + t * 5) % 6)), 90 + 34 * q), (int(490 + 90 * ((q * 37 + t * 5) % 6)), 84 + 36 * q), (.03, .33, .25), 2, cv2.LINE_AA) for q in range(11)]
        if t >= 6: L *= 1 + 1.6 * math.exp(-(t - 6) / 2.); dx = [18, -12, 7, -3][t - 6] if t < 10 else 0
    if key == "composer2":
        up = {0: 40, 1: 48, 2: 56, 3: 60, 4: 30}.get(t, 0) if t < 5 else {8: 25, 9: 45, 10: 20}.get(t, 0); box = (slice(0, 212), slice(478, 690))
        if up: h = L[box].copy(); L[box] = 0; L[0:212 - up, 478:690] = h[up:]
        L[345:412, 640 + int(58 * max(0, min(t - 4, 6))):1000] = 0; dy = {5: 20, 6: -12, 7: 6}.get(t, 0); L *= 1.7 if t == 5 else 1
    if key == "dppo": near = np.exp(-((xx_ - 800) / 150) ** 2); L *= (1 + near * (2.2 * math.exp(-((t - 6) / 1.8) ** 2)))[..., None]; dx = {0: -260, 1: -190, 2: -125, 3: -70, 4: -30, 5: 0, 6: 22, 7: -16, 8: 9, 9: -4}.get(t, 0)
    if key == "polar": L *= np.where((xx_ < 440) & (xx_ > 250) & (yy_ < 440), yy_ > 460 - 62 * t, 1)[..., None]; L *= (1 + 1.5 * np.exp(-((xx_ + yy_ * .25 - 380 - t * 52) / 26) ** 2) * ((xx_ > 480) & (xx_ < 700)))[..., None]
    return L, dx, dy
def draw_on(L, t):
    k = -120 + 330 * (t + 1); e = xx_ + 130 * NOISE; m = 1 - ss(k - 60, k, e); return L * m[..., None] + (np.exp(-((e - k + 30) / 26) ** 2) * (L.max(2) > .15))[..., None] * .7
def chalk(f, L, cx, cy, w, gain=1.):
    k = w / 1024; T = cv2.warpAffine(L, np.float32([[k, 0, cx - 512 * k], [0, k, cy - 288 * k]]), (W, H), flags=cv2.INTER_CUBIC if k > 1 else cv2.INTER_AREA); return f * (1 - np.clip(T.max(2, keepdims=True) * 1.1, 0, .92)) + np.clip(T, 0, 1.4) * gain + blur(T, 22) * .12 * gain
def wall(n=150):
    w = rd("wall")[..., :3]; C = cells(); start = 0; pages = {k[0]: page(k[0]) for k in IDEAS}; NOTE = {k[0]: card(k) for k in IDEAS}; seq = [(k, 24 if k[0] == "hc" else 18) for k in IDEAS] + [("bulb", 18)]; i = 0
    for m, (idea, dur) in enumerate(seq):
        for t in range(dur):
            dim = 1 - .68 * ss(0, 10, i); f = view(w, 1.30 + .0004 * i, 1052, 540, px=(960, 540)) * dim
            if idea == "bulb":  # all seven at once, then it clicks
                for q, k in enumerate(IDEAS): a = 2 * math.pi * q / 7 - math.pi / 2; pull = 1 - .10 * ss(4, 11, t); L, _, _ = alive(k[0], C[k[4], k[5]], 11); f = chalk(f, L, 960 + 720 * math.cos(a) * pull, 540 + 385 * math.sin(a) * pull, 440, .55)
                L = C["b", 3] * (1.25 + 1.2 * math.exp(-((t - 3) / 1.5) ** 2)); s = [.5, .85, 1.12, .97, 1.03][t] if t < 5 else 1 + .004 * t; f = chalk(f, draw_on(L, t + 2), 960, 545, 1180 * s, 1.1); f = add_light(f, 960, 520, 800, 600, LIME, .22)
            else:
                key, title, tb, _, sh, j = idea; L, dx, dy = alive(key, C[sh, j], t * 2 // 3 if dur == 18 else min(t, 11) if t < 12 else t); L = draw_on(L, t / 1.5)
                side = -1 if m % 2 == 0 else 1; px, sx = (505, 1405) if side < 0 else (1415, 515); s = {0: .94, 1: 1.02, 2: .99}.get(t, 1); pg = pages[key].copy(); h = pg.shape[0]; x0, y0, x1, y1 = int(tb[0] * 1000), int(tb[1] * h), int(tb[2] * 1000), int(tb[3] * h); r = ss(1, 9, t); xe = int(x0 - 12 + (x1 - x0 + 24) * r)
                if xe > x0: p = pg[y0 - 6:y1 + 6, x0 - 12:xe, :3]; pg[y0 - 6:y1 + 6, x0 - 12:xe, :3] = np.where(p.mean(2, keepdims=True) > .45, p * np.float32([.12, 1.0, .80]), p) if key != "kl" else np.where(p.mean(2, keepdims=True) > .3, p * np.float32([.10, 1.0, .78]), p)
                pg = pg[:int(.74 * h)]; sh_ = (np.linspace(1, .66, 1000)[None, :, None] if side < 0 else np.linspace(.66, 1, 1000)[None, :, None]) * (.86 if key != 'kl' else 1.05); pg[..., :3] *= sh_.astype(np.float32) * np.float32([.93, .98, 1.02]); pg = pg[:int(.54 * h), max(0, min(90, x0 - 30)):max(910, x1 + 30)]; f = add_light(f, sx, 540, 620, 460, LIME, .07); f = put(f, pg, (px, 118 + pg.shape[0] * 490 / pg.shape[1] - .5 * t), 980 * s * (1 + .002 * t), (0, .10 * -side, .035 * side), .97 if t else 1.15, 26); mo, dy_ = WHEN[key]; old = WHEN[IDEAS[m - 1][0]][0] if m else 0; f = put(f, cal(mo, dy_ if t >= 3 else 0), (sx, 182), 196, (0, 0, -.02 * side), .92, 9) if old != mo else f
                if old and old != mo and t < 7: f = put(f, cal(old), (sx + 26 * t * -side, 182 - 46 * t + 15 * t * t), 196 * (1 + .05 * t), (.42 * t, .12 * t, -.16 * t * side), .95)
                if key != "kl":  # and under the paper, what he wrote about it: the top of the real page on his site
                    e = 1 - (1 - min(1, max(0, t - 2) / 4.)) ** 3; f = put(f, NOTE[key], (px + 34 * side * -1, 1290 - 478 * e - .5 * t), 800 * (1 + .002 * t), (0, .06 * -side, -.022 * side), 1.12, 24) if t > 2 else f
                f = chalk(f, L, sx + dx, 610 + dy, 940, 1.0)
            save("e", i, grade(f, 640 + i, .05)); i += 1
    assert i == n

def write(n=36):  # the ideas leave the wall and go through his hands into the laptop, morning to evening
    a, b = rd("write")[..., :3], rd("write_b")[..., :3]; C = cells(); keys = (1050, 955); tone = [(0, (1, 1, 1)), (12, (1.05, 1.05, 1.03)), (22, (.72, .85, 1.10)), (35, (.80, .64, .76))]; lay = [alive(k[0], C[k[4], k[5]], 11)[0] for k in IDEAS]; yy, xx = np.mgrid[0:1152, 0:2048].astype(np.float32)
    hands = [0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1]; night = ss(18, 34, np.arange(n)); scr = np.exp(-((xx - 880) / 330) ** 2 - ((yy - 700) / 380) ** 2)[..., None]
    for i in range(n):
        im = b if hands[i] else a; im = eyes_shut(im, (260, 400, 280, 400)) if i in (14, 15) else im; c = np.float32([np.interp(i, [q for q, _ in tone], [v[j] for _, v in tone]) for j in range(3)]); f = im * c * (1 - .12 * night[i]); f = f + im * scr * np.float32([.34, .30, .24]) * night[i]; z = 1.02 + .0035 * i; f = view(f, z, 1000, 700); k = W / 2048 * z; KX, KY = 1000 * W / 2048 + (keys[0] - 1000) * k, 700 * H / 1152 + (keys[1] - 700) * k
        for q, L in enumerate(lay):
            t = (i - 1 - q * 3.2) / 10.
            if not 0 <= t <= 1: continue
            e = t * t * (3 - 2 * t); x0, y0 = 1250 + 210 * (q % 4), 90 + 60 * (q % 3); mx, my = 1000, 300; x = (1 - e) ** 2 * x0 + 2 * e * (1 - e) * mx + e * e * KX; y = (1 - e) ** 2 * y0 + 2 * e * (1 - e) * my + e * e * KY; f = chalk(f, L, x, y, 560 * (1 - e) ** .8 + 26, 1.1 * min(1, t * 5 + .2))
        hit = max([math.exp(-((i - 11 - q * 3.2) / 1.3) ** 2) for q in range(7)]); f = add_light(f, KX, KY, 150, 46, LIME, .25 + .8 * hit) if i > 6 else f; save("g", i, grade(f, 760 + i, .12))

def chess(n=24):  # may 8, 3:40 in the morning. he starts kibitzer
    wall_ = np.full((1152, 2048, 3), (.26, .10, .09), np.float32) * (1 + .10 * cv2.resize(np.random.default_rng(6).random((36, 64)).astype(np.float32), (2048, 1152), interpolation=cv2.INTER_CUBIC)[..., None]); C3 = A + "/../s03_masters/final/"; pa, pb = [cv2.imread(C3 + f"chess_{q}.png").astype(np.float32) / 255 for q in "ab"]; may = cal(5, 8)
    for i in range(n):
        if i < 8:
            f = view(wall_, 1.02, 1024, 576); f = add_light(f, 250, 900, 900, 800, (.10, .26, .55), .55); c = cv2.resize(clock(12 + (i >= 4) + (.35 if i == 4 else 0), 3 + 40 / 60.), (1000, 1000), interpolation=cv2.INTER_AREA); c[..., :3] *= np.float32([.72, .70, .82]) * (c[..., 3:] > .5); f = put(f, c, (720, 540), 830 * (1 + .006 * i), shadow=30); f = put(f, may, (1500, 575), 520 * (1 + .006 * i), (0, 0, .03), .78, 26)
        else:
            t = i - 8; f = pa if t < 7 else pb; z = 1.12 + .012 * t; sh = [0, 9, -6, 3][t - 6] if 6 <= t < 10 else 0; f = view(f, z, 1150, 860, 0, sh)
        save("gx", i, grade(f, 780 + i, .3))
def card(k):  # a finished page: the top of the real page on his site, illustration, title, date
    a = cv2.imread(SITE + k[3]); a = a[262:920, 190:1810]; a = np.clip(cv2.resize(a, (900, 366), interpolation=cv2.INTER_AREA).astype(np.float32) / 255 * 1.35 + .03, 0, 1); a = np.ascontiguousarray(a)
    cv2.rectangle(a, (0, 0), (899, 365), (.90, .94, .96), 15); cv2.rectangle(a, (0, 0), (899, 365), (.04, .03, .05), 5); return np.dstack([a, np.ones((366, 900), np.float32)])
SEAT = 748.
def pages(n=54):
    w = rd("wall")[..., :3]; ro = rd("roku_sit"); shut = eyes_shut(ro, (400, 640, 800, 1250)); cs = [card(k) for k in IDEAS]; pos = [(640, 204), (1280, 214), (325, 474), (960, 466), (1595, 478), (640, 872), (1280, 862)]; rot = [-.025, .02, .02, -.012, -.022, .02, -.015]
    for i in range(n):
        f = view(w, 1.12, 1100, 560) * np.float32([.74, .62, .68]) * .46; f = add_light(f, 960, 1080, 1100, 500, (.55, .30, .16), .25)
        for q, c in enumerate(cs):
            t = i - 2 * q
            if t < 0: continue
            e = min(1, (t + 1) / 4.); e = 1 - (1 - e) ** 2; s = {0: .55, 1: .95, 2: 1.12, 3: 1.05, 4: .98}.get(t, 1); f = put(f, c, (960 + (pos[q][0] - 960) * e, 1250 + (pos[q][1] - 1250) * e - 1.2 * max(0, i - 16) * .3), 606 * s, (0, 0, rot[q] + .5 * (1 - e)), 1 + .5 * (t == 3), 18)
        t = i - 17  # roku drops in and sits on the top edge of the polar page
        if t >= 0:
            dy = [-620, -330, -90, 16, -8, 3][t] if t < 6 else 0; sq = {3: .90, 4: 1.04}.get(t, 1); r = shut if t in (10, 11) else ro; k = .175; M = np.float32([[k / sq, 0, 1262 - 1024 * k / sq], [0, k * sq, SEAT + dy - .36 * max(0, i - 16) - 830 * k * sq]]); f = over(f, cv2.warpAffine(r, M, (W, H), flags=cv2.INTER_AREA))
        sh = ss(44, 53, i)  # something big steps in front of the light
        if sh: yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); edge = H * 1.25 - sh * H * 1.15 + 120 * np.abs(((xx / 320) % 1) - .5) * 2; f = f * (1 - .78 * ss(edge - 30, edge + 30, yy))[..., None]
        save("h", i, grade(f, 800 + i, .3))
if __name__ == "__main__": [globals()[a]() for a in sys.argv[1:]]
