"""scene 3, june: six masters.  python3 s3/scene.py opening lessons:0 .. lessons:5 watch finale
12 frames = one beat. 36 opening + 6 x 24 lessons + 18 watch + 42 finale = 240"""
import importlib.util, math, os, sys
import cv2, numpy as np
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sp = importlib.util.spec_from_file_location("morning", A + "/s2/scene.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
from scene import W, H, ss, view, over, grade
put, cal, blur, add_light, LIME = M.put, M.cal, M.blur, M.add_light, M.LIME
R, F3, PP, SITE = A + "/s3/raw", A + "/../s03_masters/final/", M.PP, M.SITE
def save(k, i, f): cv2.imwrite(f"{R}/{k}_{i:03d}.png", (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def rd(n): return cv2.imread(F3 + n + ".png", -1).astype(np.float32) / 255
def clean(b, a, boxes):  # the edited poses come back with haze round them. keep what the first pose covered plus the parts that moved
    solid = (b[..., 3] > .75).astype(np.uint8); hi, sat = b[..., :3].max(2), b[..., :3].max(2) - b[..., :3].min(2); zone = cv2.dilate((a[..., 3] > .5).astype(np.uint8), np.ones((7, 7), np.uint8)); new = np.zeros_like(solid)
    for x0, y0, x1, y1 in boxes: s = (slice(int(y0 * 2.048), int(y1 * 2.048)), slice(int(x0 * 2.048), int(x1 * 2.048))); q = ((hi[s] > .30) & (b[s][..., 3] > .97)).astype(np.uint8); q = cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8)); n, lab, st, _ = cv2.connectedComponentsWithStats(q); q = np.isin(lab, [j for j in range(1, n) if st[j, 4] > 300]).astype(np.uint8); new[s] |= cv2.dilate(q, np.ones((9, 9), np.uint8))
    m = solid & (zone | new); n, lab, st, _ = cv2.connectedComponentsWithStats(m); m = np.isin(lab, [j for j in range(1, n) if st[j, 4] > 1500]).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); o = b.copy(); o[..., 3] = cv2.GaussianBlur(m.astype(np.float32), (3, 3), 0); return o
def roku_back():  # the back view from his model sheet
    im = cv2.imread(A + "/../../character/roku/ROKU_LOCKED_m2_chibi.png")[60:612, 930:1430]; d = np.abs(im.astype(int) - np.median(im[:20].reshape(-1, 3), 0)).max(2); bg = (d < 26).astype(np.uint8); n, lab, st, _ = cv2.connectedComponentsWithStats(bg); m = 1 - np.isin(lab, [j for j in range(1, n) if st[j, 4] > 1500]).astype(np.uint8); m[538:] = 0
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8))); m = (lab == 1 + st[1:, 4].argmax()).astype(np.float32); return np.dstack([im.astype(np.float32) / 255 * np.float32([.86, .80, .84]), cv2.GaussianBlur(m, (3, 3), 0)])
def sprite(f, im, cx, foot, h, sx=1., tint=None, alpha=1.):  # stand a cutout on the floor
    ys, xs = np.nonzero(im[..., 3] > .5); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max(); k = h / (y1 - y0); T = np.float32([[k * sx, 0, cx - (x0 + x1) / 2 * k * sx], [0, k, foot - y1 * k]]); s = im.copy(); s[..., :3] *= s[..., 3:]; t = cv2.warpAffine(s, T, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC); a = np.clip(t[..., 3:], 0, 1); c = t[..., :3]
    if tint is not None: c = (c.mean(2, keepdims=True) * .9 + .12 * a) * np.float32(tint)
    return f * (1 - a * alpha) + c * alpha
def bgdark(z=1.0, cx=1024, cy=576, k=1., b=0): d = rd("dojo")[..., :3]; d = blur(d, b) if b else d; return view(d, z, cx, cy) * k

# ---------- the papers, his own annotated copies ----------
SIX = [  # key, title box, dark page, emails to cover, day, light colour, poses
    ("trb", (.195, .084, .805, .116), 0, [(.27, .900, .46, .926)], 4, (.42, .66, .50)), ("tropd", (.295, .094, .70, .126), 0, [(.18, .1875, .82, .2035)], 5, (.75, .45, .35)), ("eopd", (.185, .104, .79, .138), 0, [(.08, .832, .44, .862)], 6, (.85, .50, .72)),
    ("skd", (.170, .096, .832, .177), 0, [(.165, .893, .84, .930)], 8, (.45, .72, .95)), ("uld", (.110, .094, .892, .158), 0, [(.655, .176, .905, .362)], 10, (.40, .42, .85)), ("gold", (.160, .044, .842, .122), 1, [], 11, (.15, .66, 1.0))]
def paper(k):
    key, tb, dark, hide, *_ = k; a = cv2.imread(PP + key + ".png" if not dark else SITE + "gold_paper.png"); a = cv2.resize(a, (1000, int(1000 * a.shape[0] / a.shape[1])), interpolation=cv2.INTER_AREA).astype(np.float32) / 255; a = a ** 1.7 * np.float32([.86, .91, .93]) if not dark else np.clip(a * 1.2 + .02, 0, 1); h = a.shape[0]
    for x0, y0, x1, y1 in hide: a[int(y0 * h):int(y1 * h), int(x0 * 1000):int(x1 * 1000)] = np.float32([.86, .91, .93])
    a = np.ascontiguousarray(a); cv2.rectangle(a, (0, 0), (999, h - 1), (.05, .03, .06), 7); return a
def scroll(f, k, pg, cx, w, t):  # only the head of the page, lit by the lanterns from above. unrolls from a wooden rod, then the highlighter runs over the title
    a = pg.copy(); h = a.shape[0]; key, tb, dark, *_ = k; x0, y0, x1, y1 = int(tb[0] * 1000), int(tb[1] * h), int(tb[2] * 1000), int(tb[3] * h); r = ss(3, 11, t); lines = max(1, round((y1 - y0) / 45)); lh = (y1 - y0) / lines
    for q in range(lines):
        rr = np.clip(r * lines - q, 0, 1); xe = int(x0 - 12 + (x1 - x0 + 24) * rr)
        if xe > x0: s = (slice(int(y0 + q * lh) - (4 if q == 0 else 0), int(y0 + (q + 1) * lh) + (4 if q == lines - 1 else 0)), slice(x0 - 12, xe)); p = a[s]; a[s] = np.where(p.mean(2, keepdims=True) > .4, p * np.float32([.12, 1., .80]), p)
    lo, hi = (0, 1000) if dark else (min(90, x0 - 30), max(910, x1 + 30)); a = a[:int(.56 * h), max(0, lo):hi]; h = a.shape[0]; a *= (np.linspace(.92, .56, h)[:, None, None] * (1.25 if dark else .80)).astype(np.float32) * np.float32([1, 1, 1] if dark else [.90, .98, 1.04])
    if not dark: q_ = ss(h - 90, h - 25, np.arange(h, dtype=np.float32))[:, None, None]; a = a * (1 - q_) + np.median(a[h - 90:h - 25].reshape(-1, 3), 0) * q_  # fade the last lines, never slice one
    vis = int(h * np.clip([.25, .6, .92, 1.04, 1][min(t, 4)], 0, 1)); a = a[:max(vis, 40)]; k_ = w / a.shape[1]; top = 84 + [0, 0, 8, -5, 0][min(t, 4)]; tex = np.dstack([a, np.ones(a.shape[:2], np.float32)]); f = put(f, tex, (cx, top + a.shape[0] * k_ / 2), w, (0, 0, 0), .93, 22)
    cv2.rectangle(f, (int(cx - w / 2 - 34), top - 16), (int(cx + w / 2 + 34), top + 12), (.05, .03, .06), -1); cv2.rectangle(f, (int(cx - w / 2 - 29), top - 11), (int(cx + w / 2 + 29), top + 7), (.16, .27, .46), -1); cv2.rectangle(f, (int(cx - w / 2 - 29), top - 11), (int(cx + w / 2 + 29), top - 5), (.30, .46, .70), -1); return f
def opening(n=52):
    lamps = [(q * 2.048, 256) for q in (188, 312, 437, 563, 690, 815)]; ms, rb = rd("masters"), roku_back(); wall_ = np.full((H, W, 3), (.24, .09, .08), np.float32); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); d = rd("dojo")[..., :3]
    for i in range(n):
        if i < 12:  # may comes off the wall
            f = add_light(wall_.copy(), 1500, 200, 1100, 800, (.5, .28, .12), .35); z = 1 + .005 * i; f = put(f, cal(6), (960, 540), 620 * z, (0, 0, -.02), .86, 34)
            if i < 9: t = max(0, i - 1); f = put(f, cal(5), (960 + 34 * t, 540 - 70 * t + 24 * t * t), 620 * z * (1 + .03 * t), (.26 * t, .10 * t, -.02 + .10 * t), .92, 20)
        else:
            t = (i - 12) * .62; z = 1.06 - .0018 * (i - 12); f = view(d, z, 1024 - 40 + 2 * (i - 12), 700, px=(960, 656)); g = sprite(f.copy(), ms, 960, 918, 640); k = W / 2048 * z; L = np.zeros((H, W), np.float32)
            for q, (x, y) in enumerate(lamps): a = np.clip((t - 1.6 * q) / 1.6, 0, 1) * (1 + .5 * math.exp(-((t - 1.6 * q - 1.5) / 1.2) ** 2)); L += a * np.exp(-((xx - (1024 * W / 2048 + (x - 1024) * k)) / 250) ** 2)
            L = np.clip(L, 0, 1.25)[..., None]; f = g * (.05 + .95 * L) * np.where(L > .9, 1, np.float32([1.1, .9, .85])); hop = {32: 8, 33: 16, 34: 20, 35: 16, 36: 7}.get(i, 0); sq = 1.05 if i in (37, 38, 39) else 1
            f = sprite(f, rb, 960, 1052 - hop, 268 / sq, sq); f[...] = f
        save("a", i, grade(f, 900 + i, .3))
POSE = None
def poses():
    A1, S1, U1 = rd("trb_a"), rd("skd_a"), rd("uld_a"); return {"trb": (A1, clean(rd("trb_b"), A1, [(178, 285, 330, 420), (560, 300, 775, 470), (235, 355, 400, 425), (380, 260, 620, 560)])), "tropd": (rd("tropd"),) * 2, "eopd": (rd("eopd"),) * 2, "skd": (S1, clean(rd("skd_b"), S1, [(345, 285, 700, 345), (30, 250, 310, 560)])), "uld": (U1, clean(rd("uld_b"), U1, [(225, 320, 310, 450), (265, 420, 680, 550), (470, 320, 625, 400)])), "gold": (rd("gold"),) * 2}
def rays(f, x, y, col, k, seed, r0=90, n=26):  # manga hit
    rng = np.random.default_rng(seed); L = np.zeros((H, W), np.uint8)
    for a in np.linspace(0, 2 * math.pi, n, endpoint=False) + rng.uniform(-.1, .1, n): r1 = r0 * rng.uniform(1.6, 5); w = rng.uniform(.012, .04); cv2.fillConvexPoly(L, np.int32([(x + r0 * math.cos(a), y + r0 * math.sin(a)), (x + r1 * math.cos(a - w), y + r1 * math.sin(a - w)), (x + r1 * math.cos(a + w), y + r1 * math.sin(a + w))]), 255, cv2.LINE_AA)
    L = L.astype(np.float32)[..., None] / 255; return f * (1 - L * k) + L * np.float32(col) * k
def lessons(m, n=36):
    k = SIX[m]; key, col, day = k[0], np.float32(k[5]), k[4]; a, b = poses()[key]; pg = paper(k); rb = roku_back(); left = m % 2 == 0; sx = 372 if left else W - 372; bg = bgdark(1.35, 1230 if left else 820, 640, 1, 5); pan = {"trb": (1290, 880), "tropd": (1262, 860), "eopd": (1270, 850), "skd": (1290, 820), "uld": (1290, 800), "gold": (1258, 860)}[key]; cx0 = pan[0] if left else W - pan[0]; hgt = {"trb": 850, "tropd": 800, "eopd": 800, "skd": 700, "uld": 690, "gold": 840}[key]
    for T in range(n):
        t = T * 2 // 3; f = bg * (.62 - .10 * ss(0, 6, t)) * (.55 + .45 * col / col.max()); f = add_light(f, cx0, 560, 760, 560, col, .16); f = scroll(f, k, pg, sx, 690, t); dx = {0: 620, 1: 250, 2: 60, 3: -22, 4: 10}.get(t, 0) * (1 if left else -1); sq = {2: 1.05, 3: .97}.get(t, 1); im = a; foot = 1046; shake = (0, 0); fl = 0.; zz = 1 + .0018 * T
        if key in ("trb", "uld"):
            if t >= 13: im = b; sq = {13: 1.035, 14: .985}.get(t, 1); f = add_light(f, cx0, 640, 420 + 60 * (t - 13), 320 + 40 * (t - 13), col, .55 * math.exp(-(t - 13) / 3.))
        if key == "tropd":
            r = ss(4, 9, t); L = np.zeros((H, W), np.float32); cv2.ellipse(L, (int(cx0 - 235 * hgt / 800), 1006), (int(330 * r), int(50 * r)), 0, 0, 360, 1., 7, cv2.LINE_AA); f = f + (L + blur(L, 16) * 1.3)[..., None] * LIME * (1 + 1.2 * math.exp(-((t - 13) / 1.5) ** 2)) * (t >= 4)
            if t in (5, 6, 13, 14, 15): shake = [(5, -3), (-3, 2), (6, -4), (-3, 2), (1, -1)][(5, 6, 13, 14, 15).index(t)]
            dx += {11: -26, 12: -46}.get(t, 0) if t < 13 else 0
        if key == "eopd" and t >= 8:
            e = ss(8, 13, t)
            for q, (ox, sc) in enumerate(((-1.0, .86), (1.0, .86), (-.55, .94), (.55, .94))): f = sprite(f, a, cx0 + ox * 330 * e, foot - 60 + 14 * math.sin(t * .8 + q * 1.7), hgt * sc, 1 if q % 2 else -1, (1.25, .80, 1.05), .30 + .22 * ((t // 2 + q) % 3 == 0))
        if key == "skd" and t >= 10:
            if t < 14: im = b.copy(); xb = int((690 - (t - 9) * 86) * 2.048); im[:, :xb] = a[:, :xb]
            else: im = b
            if t < 16: f = add_light(f, cx0, 520, 500, 220, LIME, .25)
        if key == "gold": g_ = ss(5, 23, t); hitn = 5 if t < 14 else 14; fl = .16 if t in (5, 14) else 0; f = f + np.float32([.02, .16, .30]) * g_ * .55; shake = {5: (0, 5), 6: (0, -3), 14: (0, 6), 15: (0, -3)}.get(t, (0, 0))
        up = 26 * math.sin(t * .45) if key == "eopd" else 0
        f = sprite(f, im, cx0 + dx, foot - (95 + up if key == "eopd" else 0), hgt * sq * zz, 1)
        if key == "eopd":  # roku from behind, trying to follow all of them. at the end he can do it too
            if t >= 17: [f := sprite(f, rb, cx0 + ox * ss(16, 20, t), 1062, 300, 1, (.35, 1.25, 1.0), .5) for ox in (-250, 250)]
            f = sprite(f, rb, cx0 + (0 if t >= 17 else 9 * (-1) ** (t // 2) * (t >= 9)), 1066, 312)
        if key == "tropd": hx, hy = cx0 + dx + (-.185) * hgt * 1.62 * .62, foot - .50 * hgt; f = rays(f, hx, hy, (.85, 1, .95), .9, t, 60) if t in (5, 6, 13, 14) else f
        if key == "gold":
            hx, hy = cx0 - .165 * hgt, foot - .235 * hgt; rng = np.random.default_rng(7 + hitn); L = np.zeros((H, W), np.float32); q = t - hitn
            if q >= 0: [cv2.line(L, (int(hx + v[0] * q), int(hy + v[1] * q + 2.4 * q * q)), (int(hx + v[0] * (q + .7)), int(hy + v[1] * (q + .7) + 2.4 * (q + .7) ** 2)), 1., 4, cv2.LINE_AA) for v in np.c_[rng.normal(0, 30, 46), rng.uniform(-62, -8, 46)]]; f = f + (L * 1.2 + blur(L, 12) * 1.6)[..., None] * np.float32([.18, .72, 1.]) * max(0, 1 - q / 10.)
            f = f * (1 - .18 * g_) + f.mean(2, keepdims=True) * np.float32([.25, .95, 1.45]) * .30 * g_
        f = f * (1 - fl) + fl * (np.float32([.80, .97, 1.]) if key == "gold" else 1)
        if key == "trb" and t in (12, 13): f = f + .10
        f = cv2.warpAffine(f, np.float32([[1, 0, shake[0]], [0, 1, shake[1]]]), (W, H), borderMode=cv2.BORDER_REPLICATE) if shake != (0, 0) else f; save("bcdefg"[m], T, grade(f, 940 + 40 * m + T, .06))
def watch(n=24):  # he sees all of it. the kibitzer board is a few moves further
    w = rd("watch"); bg = bgdark(1.6, 1500, 640, .62, 7)
    for t in range(n): f = add_light(bg.copy(), 1500, 500, 800, 600, (.12, .45, .85), .16); nod = {8: 7, 9: 13, 10: 9, 11: 2}.get(t, 0); f = sprite(f, w, 980 - 1.2 * t, 1040, 985 * (1 + .0015 * t) - nod, 1 + nod / 2600); save("iz", t, grade(f, 1130 + t, .06))
def bless(n=60):  # the closure: six hands, one student. he bows, and the belt ties itself
    B4 = A + "/../s04_workshop/final/"; ms = cv2.imread(B4 + "bless.png", -1).astype(np.float32) / 255; bw = rd("bow"); pl = clean(cv2.imread(B4 + "bow_plain.png", -1).astype(np.float32) / 255, bw, []); ys, xs = np.nonzero(bw[..., 3] > .5); y0, y1, cx = ys.min(), ys.max(), (xs.min() + xs.max()) / 2
    warm = np.float32([.42, .72, 1.]); hands = [(-.304, .452), (-.150, .452), (-.050, .460), (.040, .458), (.146, .448), (.256, .448)]; yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    def belt(k): m = np.zeros((1152, 2048), np.float32); x = xs.min() - 20 + (xs.max() - xs.min() + 40) * k; m[:, :max(0, int(x))] = 1; m = cv2.GaussianBlur(m, (0, 0), 5)[..., None]; return pl * (1 - m) + bw * m
    for t in range(n):
        if t < 28:
            z = 1 + .0026 * t; lit = ss(2, 18, t); f = bgdark(z, 1024, 620, .40, 3); f = add_light(f, 960, 640, 520, 520, warm, .20 * lit); g = ms.copy(); g[..., :3] *= .62 + .38 * lit; f = sprite(f, g, 960, 978, 800 * z); L = np.zeros((H, W), np.float32)
            for q, (hx, hy) in enumerate(hands):
                e = ss(8 + 2 * q, 15 + 2 * q, t)
                if e > 0: P = [(960 + hx * W * z, hy * H), (960 + hx * W * .55, hy * H + 60), (960 + (q - 2.5) * 16, 822)]; pts = np.int32([[(1 - u) ** 2 * P[0][c] + 2 * u * (1 - u) * P[1][c] + u * u * P[2][c] for c in (0, 1)] for u in np.linspace(0, e, 30)]); cv2.polylines(L, [pts], False, 1., 2, cv2.LINE_AA)
            f = f + (L * .5 + blur(L, 10) * .35)[..., None] * warm; f = sprite(f, pl, 960, 1010, 372 * z)
        elif t < 44:  # close on the belt
            u = t - 28; f = bgdark(1.6, 1024, 640, .30, 9); f = add_light(f, 960, 560, 900, 420, warm, .16); im = belt(ss(1, 9, u)); im = im.copy(); im[..., :3] *= im[..., 3:]; k = 2.05 + .012 * u; w = cv2.warpAffine(im, np.float32([[k, 0, 960 - cx * k], [0, k, 560 - (y0 + .845 * (y1 - y0)) * k]]), (W, H), flags=cv2.INTER_CUBIC); f = f * (1 - np.clip(w[..., 3:], 0, 1)) + w[..., :3]
        else:
            u = t - 44; z = 1.10 - .003 * u; f = bgdark(z, 1024, 620, .62, 2); f = add_light(f, 960, 600, 620, 560, warm, .24); f = sprite(f, ms, 960, 985, 800 * z); d = {0: 1.03, 1: 1.02, 2: .985, 3: .955, 4: .945, 5: .95}.get(u, .955); f = sprite(f, bw, 960, 1012, 400 * d, 1 + (1 - d) * .4)
        save("i", t, grade(f, 1150 + t, .10))
def finale(n=56):  # what he wrote about them, hung in the hall. roku nods through all six, then the fist goes up
    cs = [M.card((k[0], "", None, k[0] + ".png")) for k in SIX]; bg = bgdark(1.25, 1024, 560, .30, 12); yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    for t in range(n):
        f = bg.copy(); z = 1 + .0012 * t
        for q, c in enumerate(cs): a = ss(2 * q, 2 * q + 7, t); x, y = 960 + (-600 + 600 * (q % 3)) * z, 408 + (-126 + 252 * (q // 3)) * z + 14 * (1 - a); g = put(f.copy(), c, (x, y), 566 * z, (0, [.10, 0, -.10][q % 3], 0), .94, 18); f = f * (1 - a) + g * a
        u = cv2.imread(f"{A}/s4/acts/nod_{min(t, 47) // 2 * 2:03d}_ink.png", -1).astype(np.float32) / 255; k = .37; f = f + np.exp(-((xx - 960) / 260) ** 2 - ((yy - 1000) / 20) ** 2)[..., None] * np.float32([.05, .09, .12]); w = cv2.warpAffine(np.dstack([u[..., :3] * u[..., 3:], u[..., 3]]), np.float32([[k, 0, 960 - 1024 * k], [0, k, 1002 - 1080 * k]]), (W, H), flags=cv2.INTER_AREA); f = f * (1 - np.clip(w[..., 3:], 0, 1)) + w[..., :3]
        save("j", t, grade(f, 1250 + t, .05) * (1 - ss(50, 55, t)))
if __name__ == "__main__":
    for a in sys.argv[1:]: n, *q = a.split(":"); globals()[n](*map(int, q))
