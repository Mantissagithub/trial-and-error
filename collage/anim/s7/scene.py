"""scene 7, august: the race. python3 s7/scene.py a b ..   (frames in s7/raw)
he poked my belly, so now he runs. two pages as hurdles, how eagle-3 guesses, 228 runs, then tuned against factory settings"""
import importlib.util, os, re, sys
S7 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(S7); _s = importlib.util.spec_from_file_location("six", A + "/s6/scene.py"); X = importlib.util.module_from_spec(_s); _s.loader.exec_module(X)
D, M, W, H, ss, view, xx, yy, VIG, math, dust, np, cv2, puff, spring, cam, ez = [getattr(X, n) for n in "D M W H ss view xx yy VIG math dust np cv2 puff spring cam ez".split()]
P7 = A + "/../s07_race/"; R = S7 + "/raw"; LEN = {"0a": 84, "0b": 56, "0c": 150, **dict(a=72, aa=60, ab=36, b=100, c=170, d=44, e=156, g=84, h=64, i=100)}; LIME = np.float32([.10, .93, .72])
def save(k, i, f): cv2.imwrite(f"{R}/{k}_{i:03d}.png", (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def rd(n): return view(cv2.imread(P7 + n + ".png")[..., :3].astype(np.float32) / 255, 1., 1024, 576, px=(960, 540))
def roku(f, n, i, x, y, k, rot=0., flip=False, shade=True, grey=False, pivot=1080):  # same room light as in scene 6. grey = straight from the factory
    if shade: f = f * (1 - .65 * np.exp(-((xx - x) / (330 * k)) ** 2 - ((yy - y) / (36 * k)) ** 2)[..., None])
    u = D.warp(D.act(n, i, "s7"), k, 1024, pivot, x, y, rot, flip); c = u[..., :3]; own = np.clip((c.max(2) - .72) / .12, 0, 1) * ((c[..., 1] - c[..., 0] > .35) | (np.minimum(c[..., 0], c[..., 2]) - c[..., 1] > .30) | (c.min(2) > .72)); w = np.clip(.5 - (xx - x) / (420 * k), 0, 1)[..., None]; L = np.float32([.60, .50, .47]) * (1 - w) + np.float32([.72, .92, 1.10]) * w; o = c * (L * (1 - own[..., None]) + own[..., None])
    if grey: o = o.mean(2, keepdims=True) * np.float32([1.12, 1.10, 1.08])
    return D.over(f, np.dstack([o, u[..., 3:]]))
def real(n): return cv2.imread(P7 + "real/" + n + ".png")[..., :3].astype(np.float32) / 255
def ink_(a, k=1.55): return np.clip(1 - (1 - a) * k + .02, 0, 1)
def dark_(a, k=1.45): return np.clip((a - .03) * k + .055, 0, 1)  # his site at night, a little louder
def mark(a, x0, y0, x1, y1): a[y0:y1, x0:x1] *= np.float32([.22, .98, .82])
def frame(a, b=34):  # a page in a thin dark frame with two feet, so that it can stand
    h, w = a.shape[:2]; o = np.zeros((h + 2 * b + 46, w + 2 * b, 4), np.float32); o[:h + 2 * b, :, :3] = (.13, .13, .16); o[:h + 2 * b, :, 3] = 1; cv2.rectangle(o, (0, 0), (w + 2 * b - 1, h + 2 * b - 1), (.03, .03, .04, 1), 8); o[b:b + h, b:b + w, :3] = a * np.float32([.76, .82, .86])
    for x in (w // 7, w + 2 * b - w // 7 - 90): o[h + 2 * b:, x:x + 90] = (.10, .10, .13, 1)
    return o
def cards():
    k = ink_(real("k3_top")[440:1150, 440:2860]); q = ink_(real("q0_top")[440:800, 440:2860]); t = ink_(real("q0_table")); q[:, 1690:] = q[30, 30]; r = t.shape[0] / 7; t = np.ascontiguousarray(t); stroke(t, oval(1512, 3.5 * r, 78, 50, None), 1, 9); t = np.vstack([t[:int(r)], t[int(2 * r):int(4 * r)]]); t = cv2.resize(t, (2420, int(t.shape[0] * 2420 / t.shape[1])), interpolation=cv2.INTER_AREA)
    e = dark_(real("eagle_top_dark")[440:1170, 440:2860], 1.7); return frame(k), frame(np.vstack([q, t])), frame(e)
def stand(f, c, x, y, w, th=0., lit=1.):  # th = 0 upright, 1 flat on the desk towards us
    h = w * c.shape[0] / c.shape[1]; a = th * math.pi / 2; q = 1 + .22 * math.sin(a); ty = y - h * math.cos(a) + .30 * h * math.sin(a)
    if ty > y: c = np.dstack([np.zeros_like(c[..., :3]) + np.float32([.15, .16, .20]), c[..., 3:]]); cv2.rectangle(c, (40, 40), (c.shape[1] - 40, c.shape[0] - 86), (.09, .10, .13, 1), 10)  # now we see its back
    s = cv2.getPerspectiveTransform(np.float32([[0, 0], [c.shape[1], 0], [c.shape[1], c.shape[0]], [0, c.shape[0]]]), np.float32([[x - w / 2 * q, ty], [x + w / 2 * q, ty], [x + w / 2, y], [x - w / 2, y]]))
    if th < .9: f = f * (1 - .6 * np.exp(-((xx - x) / (w * .56)) ** 4 - ((yy - y) / 22) ** 2)[..., None])
    u = cv2.resize(c, None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA) if w < 1300 else c; s = s @ np.diag([c.shape[1] / u.shape[1], c.shape[0] / u.shape[0], 1.]); u = np.dstack([u[..., :3] * u[..., 3:] * lit, u[..., 3:]]); return D.over(f, cv2.warpPerspective(u, s, (W, H), flags=cv2.INTER_AREA))
def smear(f, n): return cv2.blur(f, (int(n) | 1, 1)) if n > 1 else f
def rays(f, x, y, t, k=1., a0=0., a1=6.283, n=6):
    if 0 <= t < 5: [cv2.line(f, (int(x + math.cos(a) * k * (34 + 13 * t)), int(y + math.sin(a) * k * (34 + 13 * t))), (int(x + math.cos(a) * k * (66 + 19 * t)), int(y + math.sin(a) * k * (66 + 19 * t))), (.84, .90, .94), max(1, int((6 - t) * k)), cv2.LINE_AA) for a in np.linspace(a0, a1, n, endpoint=a1 - a0 < 6)]
    return f
def tape(f, x0, x1, y, h=12): cv2.rectangle(f, (int(x0), int(y - h / 2)), (int(x1), int(y + h / 2)), (.52, .62, .72), -1, cv2.LINE_AA); return f
def a_():  # you. run. who, me?
    S = rd("start")
    for i in range(LEN["a"]):
        b = ss(24, 28, i) * (1 - ss(38, 42, i)); g = np.exp(-((xx - 640) / 60) ** 2 - ((yy - 245) / 42) ** 2) * b * .10; j = b * 2.2 * (-1) ** (i // 2); f = cv2.remap(S, (xx - g * (xx - 640) - j * np.exp(-((xx - 680) / 80) ** 2 - ((yy - 260) / 70) ** 2)).astype(np.float32), (yy - g * (yy - 245)).astype(np.float32), cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
        for c in (28, 34): f = rays(f, 712, 290, i - c, .9, -.5, .9, 4)
        f = roku(f, "me", i, 1290, 950, .58); f = puff(f, 1290, 950, i - 34, .8) if 34 <= i < 44 else f; f = cam(f, 1. + .05 * ez((i - 40) / 12.), 1100, 300); save("a", i, dust(f, i, 0, 1100, 100, 900, .6) * VIG * ss(-1, 6, i))
INKP = (.20, .10, .08)
def stroke(im, p, u, w=5, col=INKP):  # a pen line, drawn up to u
    p = np.float32(p); d = np.r_[0, np.cumsum(np.hypot(*np.diff(p, axis=0).T))]; L = d[-1] * min(1, u); n = int(np.searchsorted(d, L)); q = p[:max(1, n)]; e = np.float32([np.interp(L, d, p[:, 0]), np.interp(L, d, p[:, 1])]); q = np.vstack([q, e]); cv2.polylines(im, [np.int32(q * 16)], False, col, w, cv2.LINE_AA, 4); return e
def wig(x0, y0, n, r, w=16, h=20): t = np.linspace(0, n, n * 9); return np.c_[x0 + t * w + 6 * np.sin(t * 6.28), y0 - h * .5 * np.sin(t * 6.28 + r.uniform(0, 6)) * (.6 + .4 * np.sin(t * 1.7 + r.uniform(0, 6)))]
def oval(x, y, a, b, r): t = np.linspace(-.6, 6.2, 40); return np.c_[x + a * np.cos(t) * (1 + .03 * t), y + b * np.sin(t) * (1 + .02 * t)]
def scrib(im, seed, k=1.):  # one night of margin notes
    r = np.random.default_rng(seed); h, w = im.shape[:2]
    for _ in range(r.integers(5, 9)): y = r.uniform(.10, .92) * h; x = r.uniform(.14, .45) * w; [stroke(im, np.c_[np.linspace(x, x + r.uniform(.15, .4) * w, 12), y + q * 6 + r.normal(0, 1.2, 12)], 1, 3) for q in range(r.integers(1, 3))]
    for _ in range(r.integers(2, 5)): stroke(im, oval(r.uniform(.25, .75) * w, r.uniform(.1, .9) * h, r.uniform(.05, .13) * w, r.uniform(.012, .022) * h, r), 1, 4)
    for s_ in (.012, .895):
        for _ in range(r.integers(4, 9)): stroke(im, wig(s_ * w, r.uniform(.05, .95) * h, 5, r, .018 * w, 16), 1, 3)
    return im
def paper_():  # the whole real report, 47 pages, one after the other
    for n in range(1, 48): a = cv2.imread(f"{P7}real/k3/p-{n:02d}.png")[..., :3].astype(np.float32) / 255; yield n, a
def x0a_():  # it does not end. the real report, page behind page, running towards us
    pg = [(np.ascontiguousarray(scrib(cv2.resize(a, (1003, 1298), interpolation=cv2.INTER_AREA), n) if n > 1 else cv2.resize(a, (1003, 1298), interpolation=cv2.INTER_AREA)) * 255).astype(np.uint8) for n, a in paper_()]; T1 = pg[0].astype(np.float32) / 255; L = np.vstack(pg[::-1]); L[::1298] = 120; HL = L.shape[0]
    LV = [L]; [LV.append(cv2.resize(LV[-1], None, fx=.5, fy=.5, interpolation=cv2.INTER_AREA)) for _ in range(5)]; bg = rd("track"); C0 = 34
    for i in range(LEN["0a"]):
        if i < C0: w = 1060; a = cv2.resize(T1[int(1.4 * i):][:1000], (w, 1057), interpolation=cv2.INTER_LINEAR); f = cv2.GaussianBlur(bg, (0, 0), 24) * .42; f[:, 430:430 + w] = np.vstack([a, a[-23:]])[:H] * np.float32([.76, .83, .87]) * (1.04 - .18 * np.linspace(0, 1, w, dtype=np.float32))[None, :, None]
        else:
            t = i - C0; pos = 60 * t + 6.5 * t * t; f = bg.copy(); y0 = 592; Y = np.arange(y0 + 2, H); d = (Y - 590.) / 490.; z = 1500. * (1 / d - 1); v = HL - 900 - pos - z; x_ = np.arange(W); hw = 955 * d; out = np.zeros((len(Y), W, 3), np.float32); al = np.zeros((len(Y), W), np.float32); lev = np.clip(np.round(np.log2(np.maximum(1, 1500. / (d * d) / 490. * .8))), 0, 5).astype(int)
            for q in range(6):
                m = np.nonzero((lev == q) & (v > 0))[0]
                for m in ([m] if len(m) else []):
                    k = .5 ** q; u = (x_[None] - 960) / hw[m][:, None] * .5 + .5; mv = np.clip(v[m] * k, 0, LV[q].shape[0] - 2); o0 = int(mv.min()); seg = LV[q][o0:int(mv.max()) + 3]; mp = (u * 1002 * k).astype(np.float32); my = np.repeat((mv - o0)[:, None], W, 1).astype(np.float32)
                    out[m] = cv2.remap(seg, mp, my, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE).astype(np.float32) / 255 if seg.shape[0] < 32000 else .8; al[m] = np.clip((1 - np.abs(u - .5) * 2) * hw[m][:, None] + .5, 0, 1)
            sh = (.55 + .45 * np.clip(d, 0, 1) ** .5)[:, None, None] * (1.05 - .22 * x_ / W)[None, :, None]; f[y0 + 2:] = f[y0 + 2:] * (1 - al[..., None]) + out * np.float32([.76, .83, .87]) * sh * al[..., None]; f = cam(f.astype(np.float32), 1 + .12 * (1 - ss(0, 5, t)), 960, 700)
        save("0a", i, dust(f, i, 0, 1900, k=.3) * VIG * ss(-1, 5, i))
def x0b_():  # and he writes on all of it
    a = cv2.imread(f"{P7}real/k3/p-04.png")[..., :3].astype(np.float32) / 255; a = cv2.resize(a, (1640, int(1640 * a.shape[0] / a.shape[1])), interpolation=cv2.INTER_CUBIC); hd = cv2.imread(P7 + "pen.png", -1).astype(np.float32) / 255; hd[..., :3] *= hd[..., 3:]; r = np.random.default_rng(5); o = 620; B = np.ascontiguousarray(a[o:o + H + 60])
    S_ = [np.c_[np.linspace(300, 1120, 20), 210 + r.normal(0, 1.5, 20)], np.c_[np.linspace(1120, 420, 20), 222 + r.normal(0, 1.5, 20)], oval(900, 372, 190, 34, r), np.float32([[1090, 380], [1250, 420], [1380, 470], [1350, 440], [1380, 470], [1335, 482]]), wig(1400, 520, 7, r, 26, 26), wig(1400, 565, 6, r, 26, 26), wig(1400, 610, 7, r, 26, 26), np.c_[np.linspace(260, 900, 16), 655 + r.normal(0, 1.5, 16)], oval(520, 740, 230, 36, r), wig(60, 700, 6, r, 24, 26), wig(60, 750, 6, r, 24, 26), np.float32([[210, 640], [205, 700], [212, 860], [204, 900]]), np.c_[np.linspace(300, 1200, 20), 880 + r.normal(0, 1.5, 20)]]
    T_ = np.cumsum([0] + [3.6] * len(S_)); tip = np.float32([786, 400])
    for i in range(LEN["0b"]):
        im = B.copy(); e = np.float32([300, 210])
        for q, p in enumerate(S_):
            if i + 1 > T_[q]: u = (i + 1 - T_[q]) / 3.0; e = stroke(im, p, u, 6); e = e if u <= 1 or q == len(S_) - 1 else e + (np.float32(S_[q + 1][0]) - e) * min(1, (u - 1) / .2)
        f = np.zeros((H, W, 3), np.float32) + np.float32([.05, .035, .03]); f[:, 140:1780] = im[:H] * np.float32([.76, .83, .87]); ex, ey = e[0] + 140, e[1]; sh = D.warp(hd, 1.0, tip[0], tip[1], ex + 26, ey + 34); f = f * (1 - .45 * cv2.GaussianBlur(sh[..., 3:], (0, 0), 14)[..., None]); f = D.over(f, D.warp(hd, 1.0, tip[0], tip[1], ex, ey, .03 * math.sin(i * 1.4)) * np.float32([.92, .92, .92, 1])); f = f * (1.05 - .30 * xx / W)[..., None]; save("0b", i, dust(cam(f, 1.05 + .04 * i / 56., 960, 480), i, 0, 1900, k=.3) * VIG)
def x0c_():  # roku falls asleep. slap. page 13. roku falls asleep
    N = {n: rd(n) for n in ("read", "swing", "slap")}; SL = (45, 93, 132); g = np.exp(-((xx - 455) / 95) ** 2 - ((yy - 590) / 75) ** 2); X0, Y0 = 1430, 905
    for i in range(LEN["0c"]):
        n = next(("swing" if i < s else "slap" for s in SL if s - 6 <= i < s + 6), "read"); j = [0, 9, -6, 8, -9, 5, -4, 9, -7, 3][i // 2 % 10]; f = cv2.remap(N[n], (xx - g * j).astype(np.float32), (yy - g * j * .7).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        act, m, rot = ("doze", int(i * .69), 0) if i < 45 else ("smack", i - 45, 0) if i < 70 else ("doze", min(41, 4 + int((i - 70) * 1.6)), 0) if i < 93 else ("smack", i - 93, 0) if i < 112 else ("doze", min(41, 24 + int((i - 112) * 1.6)), 0); u = max(0, min(1, (i - 120) / 8.)) ** 2; rot = u * math.pi / 2 * (1 + .06 * math.exp(-(i - 128) / 3.) * math.cos(i * 1.2) * (i > 128)); y = Y0 - 88 * u
        if rot: f = f * (1 - .5 * u * np.exp(-((xx - X0 - 150) / 230) ** 2 - ((yy - Y0 - 6) / 24) ** 2)[..., None])
        f = roku(f, act, m, X0, y, .47, rot=rot, shade=rot == 0)
        for s in SL[:2]: f = rays(f, 1430, 600, i - s, 1.5, 3.5, 5.9, 6)
        f = puff(f, 1560, Y0, i - 128, 1.2) if 128 <= i < 140 else f; s = max([q for q in SL if q <= i], default=-99); sh = (10 if s < 110 else 3) * math.exp(-(i - s) / 2.5) * math.cos((i - s) * 2.); f = np.roll(f, int(sh), 0); save("0c", i, dust(cam(f, 1.01 + .03 * i / 136., 1000, 560), i, 0, 1100, 100, 900, .6) * VIG)
def ground(k): return 590 + 453 * k
def aa_():  # his own page about q0, only the words that matter
    a = cv2.imread(P7 + "real/q0_page.png")[:7350, 390:2880].astype(np.float32) / 255; g = a.mean(2, keepdims=True); a = ink_(g + (a - g) * .45, 1.5); k = 1560 / a.shape[1]; a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); c = 3 * k; bg = cv2.GaussianBlur(rd("track"), (0, 0), 24) * .42; X0 = 180
    L = (int((411 - 130) * c), int(1812 * c) - 3, int((740 - 130) * c), int(1840 * c) - 3); o = 1842 * c - 540
    for i in range(LEN["aa"]):
        b = a.copy(); x0, y0, x1, y1 = L; e = int(x0 + (x1 - x0) * min(1, max(0, (i - 8) / 14.))); mark(b, x0, y0, e, y1) if e > x0 else None
        v = cv2.warpAffine(b, np.float32([[1, 0, 0], [0, 1, -o]]), (b.shape[1], H), flags=cv2.INTER_LINEAR); f = bg.copy(); f[:, X0:X0 + v.shape[1]] = v * np.float32([.76, .83, .87]) * (1.04 - .18 * np.linspace(0, 1, v.shape[1], dtype=np.float32))[None, :, None]
        save("aa", i, dust(cam(f, 1.14 + .10 * ss(0, 40, i), 900, 540), i, 0, 1900, k=.3) * VIG)
def ab_():  # the same thing with robots: do not push one further, save him every now and then and keep the whole team
    T = rd("track"); A_ = (("me", lambda t: min(83, 36 + t)), ("beaten", lambda t: t % 24), ("cheer", lambda t: t % 12), ("doze", lambda t: min(41, 6 + t)))
    for i in range(LEN["ab"]):
        f = T.copy()
        for q, (n, m) in enumerate(A_):
            t = i - (1 + 6 * q); x = 345 + 410 * q
            if t < 0: continue
            z = 1 - .55 * math.exp(-t / 1.8) * math.cos(t * 1.1); f = roku(f, n, m(t), x, 850, .44 * z); f = put(f, f"save {q + 1}", 0, x, 985, .72, 0, z); f = puff(f, x, 850, t, 1.) if t < 10 else f
        save("ab", i, dust(cam(f, 1.02 + .03 * i / 36., 960, 760), i, 0, 1900, 100, 900, .4) * VIG)
def b_():  # first hurdle: q0. his own test did not beat the baseline either
    T = rd("track"); _, Q, _ = cards()
    for i in range(LEN["b"]):
        u = (i - 46) / 14.; k = .08 + .20 * (i / 46.) if i < 46 else .28 + .62 * min(1, u); arc = (350 * 4 * u * (1 - u) if 0 <= u <= 1 else 0); n, m = ("front", i % 12) if i < 46 else ("over", int(8 * u * 1.4)) if i < 53 else ("tripf", min(58, i - 51)); th = max(0, min(1, (i - 54) / 8.)) ** 1.6; lay = lambda f: stand(f, Q, 960, 838 + 60 * th, 880, th); y = ground(k) - arc if i < 60 else 1006; f = T.copy(); x = 960
        if k < .56: f = roku(f, n, m, x, y, k, shade=arc == 0); f = lay(f)
        else: f = lay(f); f = roku(f, n, m, x, y, k, shade=i >= 60)
        f = rays(f, 960, 455, i - 53, 1.1, 3.4, 6.0, 5); f = puff(f, 960, 1000, i - 64, 2.2, 14) if 64 <= i < 76 else f; sh = 9 * math.exp(-(i - 64) / 3.) * math.cos((i - 64) * 2.) if i >= 64 else 0; f = np.roll(f, int(sh), 0)
        save("b", i, dust(cam(f, 1.06 - .05 * ez(i / 50.), 960, 720), i, 0, 1900, 100, 900, .4) * VIG)
SIDE = {}
def side(s):  # the desk flies past: far room slow, cloth fast, nearer rows faster
    if not SIDE:
        a = rd("side"); y0 = 706; near = a[y0:].copy(); lo = cv2.GaussianBlur(near, (0, 0), 170, borderType=cv2.BORDER_REFLECT); near = np.clip(near / (lo + .02) * lo.mean((0, 1)), 0, 1); far = cv2.GaussianBlur(a[:y0], (0, 0), 7); P = 1600
        def loop(z): w = np.linspace(0, 1, W - P, dtype=np.float32)[None, :, None]; o = z[:, :P].copy(); o[:, :W - P] = z[:, P:] * (1 - w) + z[:, :W - P] * w; return np.hstack([o, o[:, :8]])
        SIDE.update(near=loop(near), far=cv2.resize(far, None, fx=1.3, fy=1.3, interpolation=cv2.INTER_LINEAR), P=P, y0=y0)
    P, y0 = SIDE["P"], SIDE["y0"]; r = np.clip((yy - y0) / (H - y0), 0, 1); mx = (xx + s * (.62 + .55 * r)) % P; g = cv2.remap(SIDE["near"], mx[y0:], (yy[y0:] - y0), cv2.INTER_LINEAR); h = cv2.remap(SIDE["far"], (xx + min(560, 20 + s * .10))[:y0], yy[:y0] + 210, cv2.INTER_LINEAR); return np.vstack([h, g])
def go(s, v): f = side(s); f[706:] = smear(f[706:], v * .9); return f
from PIL import Image, ImageDraw, ImageFont
def font(s, b="Bold"): return ImageFont.truetype(f"/usr/share/fonts/opentype/inter/InterDisplay-{b}.otf", s)
TL = {}
def tile(w, ok):  # one word on a thick little card
    if (w, ok) not in TL:
        F = font(78); n = int(F.getlength(w)) + 84; z = Image.new("RGBA", (n, 150), (0, 0, 0, 0)); d = ImageDraw.Draw(z); d.rounded_rectangle((0, 0, n - 1, 149), 14, (8, 8, 11, 255)); d.rounded_rectangle((7, 7, n - 8, 142), 9, (188, 236, 30, 255) if ok else (212, 204, 186, 255)); d.rounded_rectangle((16, 16, n - 17, 133), 5, (222, 214, 196, 255)); d.text((n / 2, 72), w, font=F, fill=(20, 18, 24, 255), anchor="mm"); a = np.asarray(z).astype(np.float32)[..., [2, 1, 0, 3]] / 255; a[..., :3] *= a[..., 3:]; TL[w, ok] = a
    return TL[w, ok]
def put(f, w, ok, x, y, k=1., rot=0., sy=1., lit=.92):  # x, y = middle of the lower edge
    a = tile(w, ok); a = np.dstack([a[..., :3] * lit, a[..., 3:]]); return D.over(f, D.warp(a, k, a.shape[1] / 2, a.shape[0], x, y, rot, sy=sy))
GUESS = [("trial", 5, 1), ("and", 17, 1), ("banana", 31, 0), ("tree", 46, 0), ("is", 91, 1), ("how", 102, 1), ("we", 114, 1), ("learn", 127, 1)]; BIG, SM, V = 520, 1290, 20
def c_():  # the small one guesses ahead, the big one checks. one wrong word and everything after it goes too
    for i in range(LEN["c"]):
        f = go(i * V, V)
        for w, t0, ok in GUESS:
            if i < t0: continue
            x = SM + 60 - V * (i - t0); hit = t0 + (SM + 60 - BIG - 90) // V; pop = 1 - .5 * math.exp(-(i - t0) / 1.6) * math.cos((i - t0) * 1.3); late = 6 if w == "tree" else 0; t = i - (68 + late)
            if ok: f = put(f, w, i >= hit, x, 872 - 26 * math.sin(min(1, max(0, (i - hit) / 7.)) * math.pi), 1., 0, pop)
            elif t < 0: f = put(f, w, 0, x, 872, 1., 0, pop)
            elif t < 26: X0 = SM + 60 - V * (68 + late - t0); f = put(f, w, 0, X0 + (58 + 8 * (w == 'tree')) * t, 872 - 44 * t + .8 * t * t, 1. + .03 * t, .19 * t)
        if i >= 80: x = BIG + 400 - V * (i - 80); f = put(f, "error", 1, x, 872, 1., 0, 1 - .6 * math.exp(-(i - 80) / 1.8) * math.cos((i - 80) * 1.2))
        nx = [w for w, t0, _ in GUESS if t0 > i]; mx = SM + 14 * math.sin(i / 9.); f = roku(f, "mini" if nx else "minifree", i % 8, mx, 938, .27); f = put(f, nx[0], 0, mx + 22, 716 - 5 * abs(math.sin(i * .8)), .62, .05 * math.sin(i * .8)) if nx else f; f = roku(f, *(("kick", i - 60) if 60 <= i < 84 else ("run", i % 12)), BIG, 985, .60); f = rays(f, BIG + 210, 800, i - 68, 1.1, -1.3, .9, 5)
        save("c", i, dust(cam(f, 1.02, 960, 860), i, 0, 1900, 100, 900, .3) * VIG)
def d_():  # the whole sentence. guess who takes the credit
    words = "trial and error is how we learn".split(); g = 22; k = .98; w_ = [tile(w, 1).shape[1] * k for w in words]; B = side(300)
    for i in range(LEN["d"]):
        f = B.copy(); x = 960 - (sum(w_) + g * 6) / 2
        for q, (w, n) in enumerate(zip(words, w_)): t = i - 1 - 1.5 * q; f = put(f, w, 1, x + n / 2, 790 - 20 * math.sin(min(1, max(0, t / 7.)) * math.pi), k) if t >= -1 else f; x += n + g
        f = roku(f, "me", min(66, 44 + i), 640, 1008, .27); f = roku(f, "minifree", i % 8, 1240, 1008 - 26 * abs(math.sin(i / 3.8)), .16, flip=True); save("d", i, dust(cam(f, 1.0 + .05 * i / 44., 960, 860), i, 0, 1900, 100, 900, .3) * VIG)
_t = open(os.path.expanduser("~/dark-notion-folio/src/data/blogs/EnergyBandSweep.tsx")).read(); CELLS = [c for c in eval("[" + _t[_t.index("CELLS: Cell[] = [") + 17:].split("];")[0] + "]") if c[0] == 16]
GX, GY = lambda u: 1090 + (u - .91) / .095 * 690, lambda v: 700 - (v - 70) / 55 * 430
def graph(f, n, run, best):  # his own sweep at 16 requests at once: how hard he works against how fast he is
    z = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(z); ink = (24, 21, 28, 255); d.rounded_rectangle((1000, 130, 1850, 810), 12, (10, 10, 13, 255)); d.rounded_rectangle((1009, 139, 1841, 801), 6, (208, 201, 184, 255)); d.rectangle((GX(.95), 230, GX(.98), 700), fill=(178, 214, 60, 255)); d.line((1070, 230, 1070, 700, 1800, 700), fill=ink, width=4)
    F, G = font(30, "SemiBold"), font(27, "Medium"); d.text((GX(.965), 252), "sweet spot", font=F, fill=ink, anchor="mm"); d.text((1034, 184), "faster ↑" if 0 else "speed", font=F, fill=ink, anchor="lm"); d.text((1800, 184), f"run {run} of 228", font=font(40), fill=ink, anchor="rm"); d.text((1076, 728), "91% power", font=G, fill=ink, anchor="lm"); d.text((GX(1.), 728), "100%", font=G, fill=ink, anchor="mm"); d.text((1435, 768), "how hard he works", font=F, fill=ink, anchor="mm")
    for q, c in enumerate(ORDER[:n]):
        x, y = GX(c[5]), GY(c[4]); b = best and c is BESTC; r = 17 if b else 11; d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=(10, 10, 13, 255)); d.ellipse((x - r, y - r, x + r, y + r), fill=(190, 240, 30, 255) if b else (92, 86, 96, 255))
        if b: d.text((x + 30, y - 24), "best", font=font(36), fill=ink, anchor="lm")
    a = np.asarray(z).astype(np.float32)[..., [2, 1, 0, 3]] / 255; a[..., :3] *= a[..., 3:] * np.float32([.80, .86, .90]); return D.over(f, a)
LOW = [c for c in CELLS if c[5] < .95]; TOP = [c for c in CELLS if c[5] > .98]; MID = [c for c in CELLS if .95 <= c[5] <= .98]; BESTC = max(CELLS, key=lambda c: c[4]); MID.remove(BESTC); ORDER = LOW + TOP + MID + [BESTC]
def smoke(f, x, y, i, n=9):
    L = np.zeros((H, W), np.float32)
    for q in range(n): t = (i * .9 + q * 26 / n) % 26; cv2.circle(L, (int(x - 13 * t + 14 * math.sin(q * 2.1 + t / 4.)), int(y - 9 * t)), int(14 + 2.6 * t), float(.85 * (1 - t / 26)), -1, cv2.LINE_AA)
    L = cv2.GaussianBlur(L, (0, 0), 5)[..., None]; return f * (1 - L) + L * np.float32([.42, .42, .45])
def e_():  # three knobs, 228 runs. too lazy, too hot, right
    N0 = cv2.imread(P7 + "dials.png")[..., :3]; m_ = np.zeros(N0.shape[:2], np.uint8)
    for x0, y0, x1, y1 in ((676, 604, 716, 652), (1030, 604, 1066, 652), (1390, 640, 1450, 688)): b_ = N0[y0:y1, x0:x1].astype(int); m_[y0:y1, x0:x1] = ((b_.min(2) > 105) & (b_.max(2) - b_.min(2) < 75)).astype(np.uint8) * 255
    N0 = cv2.inpaint(N0, cv2.dilate(m_, np.ones((7, 7), np.uint8)), 5, cv2.INPAINT_TELEA); s = 0; KN = ((-.2, .5, .55), (.9, -.5, .95), (.35, .9, .72))
    def knobs(q, u):
        im = N0.copy(); A1 = KN[q][2] + (.55, .5, -.45)[q] * u
        for (cx, cy), a in zip(((674, 658), (1018, 658), (1378, 672)), (KN[q][0], KN[q][1], A1)): p = lambda r_: (int((cx + 92 * r_ * math.sin(a)) * 16), int((cy - 54 * r_ * math.cos(a)) * 16)); cv2.line(im, p(.42), p(.86), (190, 214, 226), 9, cv2.LINE_AA, 4)
        return view(im.astype(np.float32) / 255, 1., 1024, 576, px=(960, 540))
    a_n, b_n = len(LOW), len(LOW) + len(TOP)
    for i in range(LEN["e"]):
        cut = [q for q, (p0, p1) in enumerate(((0, 22), (54, 66), (98, 110))) if p0 <= i < p1]
        if cut:
            q = cut[0]; t = i - (0, 54, 98)[q]; n = (22, 12, 12)[q]; f = knobs(q, ez((t - 2) / (n - 5.))); f = cam(f, (1.04, 1.16, 1.28)[q] + .002 * t, 1300, 640)
        else:
            q = 0 if i < 54 else 1 if i < 98 else 2; v = (6, 32, 20)[q]; s += v; t = i - (22, 66, 110)[q]; f = go(s, v); u = min(1, t / (26., 26., 24.)[q]); n = int(a_n * u) if q == 0 else a_n + int((b_n - a_n) * u) if q == 1 else b_n + int((len(ORDER) - b_n) * u); f = graph(f, n, int(round(228 * n / len(ORDER))), q == 2 and u >= 1)
            nm, m = (("stroll", i % 24), ("hot", i % 12), ("tuned", i % 12))[q]; x = 500 + (10 * math.sin(i * 2.3) if q == 1 else 0); f = roku(f, nm, m, x, 985, .72); f = smoke(f, x - 40, 420, i, 14) if q == 1 else f; f = cam(f, 1.01, 960, 700)
        save("e", i, dust(f, i, 0, 1900, 100, 900, .3) * VIG)
def g_():  # start to finish, drawn to scale: 118.8 against 101.5 tokens a second
    B = side(300); _, _, E = cards(); x0, x1, T0 = 170, 1700, 56; r = 101.5 / 118.8
    for x, w in ((x0, 8), (x1, 0)):
        if w: cv2.line(B, (x, 740), (x - 14, 1015), (.60, .70, .80), 9, cv2.LINE_AA)
    for q in range(2):
        for j in range(12): cv2.fillPoly(B, [np.int32([[x1 + 20 * q - 1.2 * j, 742 + 23 * j], [x1 + 20 * q + 20 - 1.2 * j, 742 + 23 * j], [x1 + 20 * q + 19 - 1.2 * j, 765 + 23 * j], [x1 + 20 * q - 1 - 1.2 * j, 765 + 23 * j]])], (.66, .74, .82) if (q + j) % 2 else (.05, .05, .06), cv2.LINE_AA)
    B = stand(B, E, 1010, 735, 1240, 0, .95)
    for i in range(LEN["g"]):
        t = min(i, T0) + max(0, i - T0) * .12; f = B.copy(); xa, xb = x0 + (x1 - x0) * t / T0, x0 + (x1 - x0) * t / T0 * r; f = roku(f, "plod", int(t) % 12, xb, 880, .25, grey=True); f = roku(f, "tuned" if i < T0 else "cheer", i % 12, xa, 985, .29); save("g", i, dust(cam(f, 1. + .05 * ez((i - T0) / 24.), 1240, 640), i, 0, 1900, 100, 900, .3) * VIG)
def h_():  # his own chart
    a = dark_(real("eagle_bars_dark")) * np.float32([.90, .95, .98]); bg = side(300); bg = M.blur(bg, 16) * .45; g_ = np.clip((a[..., 1] - np.maximum(a[..., 0], a[..., 2]) - .06) / .06, 0, 1)[..., None]; a = a * (1 - g_) + np.float32([.10, .78, .62]) * g_; h0 = a.shape[0]; a = np.vstack([a[int(h0 * .03):int(h0 * .125)], a[int(h0 * .285):int(h0 * .80)]]); k = 1500 / a.shape[1]; h = a.shape[0] * k
    if h > 860: k = 860 / a.shape[0]
    a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); h, w = a.shape[:2]; cv2.rectangle(a, (0, 0), (w - 1, h - 1), (.24, .28, .32), 5)
    for i in range(LEN["h"]):
        e = 1 - (1 - min(1, (i + 1) / 8.)) ** 3; f = bg.copy(); z = 1. + .035 * i / 64.; f = D.over(f, D.warp(np.dstack([a, np.ones((h, w), np.float32)]), z, w / 2, h / 2, 960, 540 + 600 * (1 - e))); f = cam(f, 1 + .10 * ez((i - 10) / 30.), 960, 600); save("h", i, dust(f, i, 0, 1900, k=.3) * VIG)
def i_():  # good run. here. ... what was that
    S = rd("towel"); g = np.exp(-((xx - 1085) / 75) ** 2) * ss(560, 800, yy) * (1 - ss(840, 880, yy))
    for i in range(LEN["i"]):
        f = cv2.remap(S, (xx - 7 * math.sin(i / 5.) * g).astype(np.float32), yy, cv2.INTER_LINEAR); u = max(0, min(1, (i - 12) / 8.)) ** 2; b = .07 * math.exp(-(i - 20) / 2.5) * math.cos((i - 20) * 1.4) if i >= 20 else 0; f = f * (1 - .6 * np.exp(-((xx - 1690 + 260 * u) / (150 + 110 * u)) ** 2 - ((yy - 965) / 26) ** 2)[..., None])
        f = roku(f, *(("beaten", i % 24) if i < 12 else ("flat", max(0, min(i - 16, 82)))), 1690, 960 - 100 * u, .50, rot=-math.pi / 2 * (u - b), shade=False); f = puff(f, 1440, 965, i - 20, 1.4) if 20 <= i < 32 else f
        save("i", i, dust(cam(f, 1.02 + .06 * ez(i / 80.), 1080, 640), i, 0, 1100, 100, 900, .6) * VIG * (1 - ss(LEN["i"] - 12, LEN["i"] - 2, i)))
if __name__ == "__main__": os.makedirs(R, exist_ok=True); [globals()[("x" if q[0] == "0" else "") + q + "_"]() for q in sys.argv[1:]]
