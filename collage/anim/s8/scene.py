"""scene 8, august: the letter.  python3 s8/scene.py a b c d e   (frames in s8/raw, RG=from:to for a part)
a the envelope comes under the door. b roku thinks it is a bill. c he reads it. d what it says. e the key"""
import importlib.util, json, os, sys
S8 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(S8); _s = importlib.util.spec_from_file_location("six", A + "/s6/scene.py"); X = importlib.util.module_from_spec(_s); _s.loader.exec_module(X)
D, W, H, ss, view, xx, yy, VIG, math, dust, np, cv2, puff, cam, ez = [getattr(X, n) for n in "D W H ss view xx yy VIG math dust np cv2 puff cam ez".split()]
P8 = A + "/../s08_letter/"; R = S8 + "/raw"; LEN = dict(a=54, b=112, c=78, d=86, e=46); HZ, FX, DOOR = 482., 1493., 618  # horizon, focal length, foot of the door
def frames(k): return range(*map(int, os.environ.get("RG", f"0:{LEN[k]}").split(":")))
def save(k, i, f): cv2.imwrite(f"{R}/{k}_{i:03d}.png", (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def rd(n): return view(cv2.imread(P8 + n + ".png")[..., :3].astype(np.float32) / 255, 1., 1024, 576, px=(960, 540))
def cut(n):  # cut-out, tight, premultiplied
    a = cv2.imread(P8 + n + ".png", -1).astype(np.float32) / 255; m = a[..., 3] > .5; y, x = np.nonzero(m.any(1))[0], np.nonzero(m.any(0))[0]; a = a[y[0]:y[-1] + 1, x[0]:x[-1] + 1]; a[..., :3] *= a[..., 3:]; return a
HAND = {}
def hands(n, i):
    if n not in HAND: HAND[n] = json.load(open(f"{S8}/hands/{n}.json"))
    return HAND[n][str(i // 2 * 2)]
def body(n, i, x, y, k, rot=0., back=0.):  # the hallway light is behind him, a little window light in front
    u = D.warp(D.act(n, i, "s8"), k, 1024, 1080, x, y, rot); c = u[..., :3]; own = np.clip((c.max(2) - .72) / .12, 0, 1) * ((c[..., 1] - c[..., 0] > .35) | (np.minimum(c[..., 0], c[..., 2]) - c[..., 1] > .30)); own = own[..., None]
    w = np.clip(.55 - (xx - x) / (420 * k), 0, 1)[..., None]; L = np.float32([.58, .68, .80]) * w + np.float32([.62, .54, .50]) * (1 - w); L = L * (1 - .25 * back); return np.dstack([c * (L * (1 - own) + own), u[..., 3:]])
def at(n, i, s, x, y, k): h = hands(n, i)["lr".index(s)]; return x + (h[0] - 1024) * k, y + (h[1] - 1080) * k
def shade(f, x, y, k, a=.55): return f * (1 - a * np.exp(-((xx - x) / (330 * k)) ** 2 - ((yy - y) / (34 * k)) ** 2)[..., None])
def ground(X_, Z): d = FX / Z; return 960 + X_ * d, HZ + d  # a point of the floor -> picture
def lie(f, tex, Zn, X_, w, rot=0., lit=1.):  # something flat on the floor, nearest edge at depth Zn. behind the door nobody sees it
    h = w * tex.shape[0] / tex.shape[1]; c, s = math.cos(rot), math.sin(rot); q = [(X_ + c * u - s * v, Zn + h / 2 + s * u + c * v) for u, v in ((-w / 2, h / 2), (w / 2, h / 2), (w / 2, -h / 2), (-w / 2, -h / 2))]; p = np.float32([ground(a, max(.6, b)) for a, b in q]); pw, ph = max(40, np.ptp(p[:, 0])), max(12, np.ptp(p[:, 1])); t = cv2.resize(tex, (int(min(tex.shape[1], pw * 1.3)), int(min(tex.shape[0], ph * 1.6))), interpolation=cv2.INTER_AREA); t = cv2.copyMakeBorder(t, 3, 3, 3, 3, cv2.BORDER_CONSTANT, value=0)
    M = cv2.getPerspectiveTransform(np.float32([[0, 0], [t.shape[1], 0], [t.shape[1], t.shape[0]], [0, t.shape[0]]]), p); u = cv2.warpPerspective(t, M, (W, H), flags=cv2.INTER_LINEAR); u = u * (yy > DOOR)[..., None]; sh = cv2.GaussianBlur(np.roll(u[..., 3], 5, 0), (0, 0), 7)[..., None] * (yy > DOOR)[..., None]; f = f * (1 - .55 * sh)
    y_ = p[:, 1].mean(); g = np.float32([.60, .80, .98]) * (1.02 - .22 * (y_ - DOOR) / (H - DOOR)) * lit; u[..., :3] *= g; return D.over(f, u)
def feet(f, a, dx=0.):  # somebody stands outside
    if a <= 0: return f
    m = np.zeros((H, W), np.float32)
    for x in (872 + dx, 1012 + dx):
        l, r = x - 34, x + 34; pt = lambda v, y: (int(960 + (v - 960) * (y - HZ) / (DOOR - HZ)), int(y)); cv2.fillPoly(m, [np.int32([pt(l, 606), pt(r, 606), pt(r, 1080), pt(l, 1080)])], 1., cv2.LINE_AA)
    s = 1 + (yy - DOOR).clip(0) / 24; b1, b2 = cv2.GaussianBlur(m, (0, 0), 3), cv2.GaussianBlur(m, (0, 0), 26); w = np.clip((yy - DOOR) / 260, 0, 1); m = (b1 * (1 - w) + b2 * w) * np.clip(1 - (yy - DOOR) / 430, 0, 1) * (yy > 604); return f * (1 - .80 * a * m[..., None])
def a_():  # three seconds after the knock. somebody stands there, the envelope comes in, somebody leaves
    T, E = rd("door"), cut("env")
    for i in frames("a"):
        t = np.clip((i - 9) / 25., 0, 1); e = 1 - (1 - t) ** 3; f = feet(T.copy(), 1 - ss(42, 50, i), 420 * ss(37, 49, i) ** 1.4 + 3 * math.sin(i / 5.)); f = lie(f, E, 11.0 - (11.0 - 3.45) * e, -.05 + .10 * e, 1.55, .55 - .43 * e) if t > 0 else f
        save("a", i, dust(cam(f.astype(np.float32), 1.0 + .07 * i / 54., 960, 760), i, 0, 1900, 300, 1000, .5) * VIG * ss(-1, 9, i))
def over_hands(f, u, pts, r): m = np.max([np.clip((r - np.hypot(xx - x, yy - y)) / 3, 0, 1) for x, y in pts], 0)[..., None]; return D.over(f, u * m)
def b_():  # sniff. shake. a bill. out with it
    T, E, HN = rd("door"), cut("env"), cut("hand"); k, Y, x1 = .50, 988, 1395; Ew = 590 / E.shape[1]
    for i in frames("b"):
        f = T.copy(); g = min(53, int((i - 21) * 1.28) if i < 30 else int(11 + (i - 30) * .55) if i < 37 else int(15 + (i - 37) * 1.45)) if i >= 21 else -1
        if i < 21: f = lie(f, E, 3.45, .05, 1.55, .12); x = 2080 - (2080 - x1) * (i / 21.); f = shade(f, x, Y, k); f = D.over(f, body("trudge", (i * 1.15).__int__() % 24, x, Y - 3 * abs(math.sin(i * .15)), k))
        elif i < 65:
            u = body("letter", g, x1, Y, k); f = shade(f, x1, Y, k)
            if i < 28: f = lie(f, E, 3.45, .05, 1.55, .12); f = D.over(f, u)
            else:  # it stands between his hands now
                up = ss(28, 38, i); h_ = [at("letter", g, s, x1, Y, k) for s in "lr"]; jit = (28 <= g < 41) * (-1) ** (g // 2); cx, cy = min(h_[0][0], h_[1][0]) + 34 - 295 + 10 * jit, Y - 6 - 166 * max(.12, up) - (12 if jit > 0 else 0); lean = -.05 * up + .085 * jit; f = shade(f, cx, Y, .8, .5); f = D.over(f, u)
                e_ = E.copy(); e_[..., :3] *= np.float32([.56, .70, .82]); f = D.over(f, D.warp(e_, Ew, E.shape[1] / 2, E.shape[0] / 2, cx, cy, lean, sy=max(.12, up))); f = over_hands(f, u, h_, 44) if g < 45 else f
        elif i < 71:  # tips over
            v = ((i - 65) / 6.) ** 2; f = shade(f, x1, Y, k); hx = min(at("letter", 53, q, x1, Y, k)[0] for q in "lr"); cx = hx + 34 - 295; sy = max(.16, 1 - v); e_ = E.copy(); e_[..., :3] *= np.float32([.56, .70, .82]); f = shade(f, cx, Y, .8, .5); f = D.over(f, D.warp(e_, Ew * (1 + .06 * v), E.shape[1] / 2, E.shape[0], cx, Y - 4, -.05 * (1 - v), sy=sy)); f = D.over(f, body("letter", 53, x1, Y, k))
        else:  # new angle. out with it. two fingers say no
            t = i - 71; dn = ss(11, 16, t); Zn = 3.75 + 1.35 * min(1, t / 14.) ** .8; slip = t >= 14; f = lie(f, E, Zn, 0, 1.55, .02 * math.sin(t * 1.4) * (1 - dn)); d = FX / (Zn - .28); rx, ry = ground(.34, Zn - .28); kk = k * d / (Y - HZ)
            if dn > 0: fx, fy = ground(-.42, Zn + .30); q = .72; bob = 9 * math.exp(-(t - 16) / 3.) * math.cos((t - 16) * 1.5) if t > 16 else 0; h_ = HN.copy(); h_[..., :3] *= (np.float32([.62, .70, .78]) * (1 - .25 * (1 - np.clip((np.arange(h_.shape[0]) / h_.shape[0]), 0, 1)))[:, None, None]); f = shade(f, fx, fy, .34, .5 * dn); f = D.over(f, D.warp(h_, q, 222, HN.shape[0], fx, fy - 620 * (1 - dn) - bob * .4, 0))
            f = shade(f, rx, ry, kk); f = D.over(f, body("shove", int(t * (2 if not slip else 2.6)) % 12, rx, ry + 4 * slip, kk, back=1.) if t < 30 else body("faint", min(19, 4 + (t - 30)), rx, ry, kk)); f = puff(f, rx + 60 * kk, ry, t % 6 + 1, 1.1 * kk / k, 6, t // 6) if t < 30 else f
            save("b", i, dust(cam(f.astype(np.float32), 1.34 + .05 * ez(t / 34.), 930, 800), i, 0, 1900, 300, 1000, .5) * VIG); continue
        save("b", i, dust(cam(f.astype(np.float32), 1.07 + .05 * ez((i - 21) / 30.), 1080, 800), i, 0, 1900, 300, 1000, .5) * VIG)
def flow(a, b): g = [cv2.cvtColor((v * 255).astype(np.uint8), cv2.COLOR_BGR2GRAY) for v in (a, b)]; return cv2.GaussianBlur(cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM).calc(g[0], g[1], None), (0, 0), 4)
def c_():  # tired. then nothing moves. then he cannot hide it
    P = [rd(n) for n in ("read", "still", "smile")]; q = np.float32([[930, 680], [1470, 665], [1412, 832], [1512, 832], [1512, 1152], [826, 1152], [866, 900]]) * .9375; m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(q)], 255, cv2.LINE_AA); m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), .8)[..., None]; k, rx = .43, 1120; FL = [(flow(P[j], P[j + 1]), flow(P[j + 1], P[j])) for j in (0, 1)]
    def mix(j, u):  # the face really moves from one drawing to the next
        u = float(u)
        if u <= 0 or u >= 1: return P[j + (u >= 1)]
        (a1, b1), wp = FL[j], lambda im, fl, w: cv2.remap(im, xx - fl[..., 0] * w, yy - fl[..., 1] * w, cv2.INTER_LINEAR); return wp(P[j], a1, u) if u < .5 else wp(P[j + 1], b1, 1 - u)  # never both at once, that smears
    for i in frames("c"):
        S = mix(0, ss(24, 29, i)) if i < 40 else mix(1, ss(48, 60, i)); f = S.copy()
        if i >= 12:
            g = min(63, i - 2); hy = np.mean([hands("hang", g)[j][1] for j in (0, 1)]); e = 1 - (1 - min(1, (i - 12) / 9.)) ** 3; ry = 640 - (hy - 1080) * k + 250 * (1 - e) + (5 * math.exp(-(i - 21) / 3.) * math.cos(i * 1.1) if i > 21 else 0); u = body("hang", g, rx, ry, k); f = D.over(f, u); f = f * (1 - m) + S * m; ry = 640 - (hy - 1080) * k; f = over_hands(f, body("hang", g, rx, ry, k), [at("hang", g, s, rx, ry, k) for s in "lr"], 34)  # the hands come first
        warm = ss(50, 68, i) * .10 * np.exp(-((xx - 760) / 620) ** 2 - ((yy - 560) / 620) ** 2)[..., None] * np.float32([.55, .85, 1.1]); f = f * (1 + warm * 2)
        save("c", i, dust(cam(f.astype(np.float32), 1.0 + .13 * (i / 78.) ** .9, 850, 330), i, 0, 1900, 100, 900, .5) * VIG)
def letter_(u1, u2):  # his own words from his own page, on the sheet
    a = cv2.imread(P8 + "about.png")[96 * 4:356 * 4, 6 * 4:418 * 4].astype(np.float32) / 255; a = np.clip(1 - (1 - a) * 1.5 + .02, 0, 1); a = np.ascontiguousarray(a)
    for (x0, y0, x1, y1), u in (((70, 216, 236, 240), u1), ((256, 216, 367, 240), u2)):
        X0, X1 = (x0 - 6) * 4, int((x0 - 6 + (x1 - x0) * u) * 4)
        if u > 0: a[(y0 - 96) * 4:(y1 - 96) * 4, X0:X1] *= np.float32([.22, .98, .82])
    h, w = a.shape[:2]; v = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]; fold = 1 - .10 * np.exp(-((v - .335) / .006) ** 2) - .10 * np.exp(-((v - .668) / .006) ** 2) - .05 * ((v % .3335) / .3335); a = a * fold * np.float32([.84, .92, .97]); cv2.rectangle(a, (0, 0), (w - 1, h - 1), (.04, .03, .04), 12); return np.dstack([a, np.ones((h, w), np.float32)])
def d_():  # it leans at the door. he looks at it, at him, at it
    T = rd("door"); k, Y, x = .50, 992, 1412; cx, by, w = 735, 812, 1000
    for i in frames("d"):
        s = letter_(ss(7, 17, i), ss(18, 25, i)); h = w * s.shape[0] / s.shape[1]; f = T * (1 - .40 * np.exp(-((xx - cx) / 640) ** 4 - ((yy - by - 40) / 90) ** 2)[..., None]); t = cv2.resize(s, None, fx=.8, fy=.8, interpolation=cv2.INTER_AREA); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [t.shape[1], 0], [t.shape[1], t.shape[0]], [0, t.shape[0]]]), np.float32([[cx - w * .488, by - h], [cx + w * .488, by - h], [cx + w / 2, by], [cx - w / 2, by]]))
        u = cv2.warpPerspective(t, M, (W, H), flags=cv2.INTER_AREA); f = f * (1 - .5 * cv2.GaussianBlur(np.roll(u[..., 3], (8, 14), (0, 1)), (0, 0), 16)[..., None]); u[..., :3] *= .86; f = D.over(f, u)
        g = min(53, i // 2 if i < 28 else i - 14 if i < 34 else 20 + (i - 34) // 2 if i < 56 else i - 25); n_ = i - 24; v = np.clip((n_ - 43) / 7., 0, 1) ** 2; rot = v * math.pi / 2 * (1 + .05 * math.exp(-(n_ - 50) / 2.5) * math.cos((n_ - 50) * 1.3) * (n_ > 50)); f = shade(f, x + 150 * v, Y, k * (1 + .5 * v)); f = D.over(f, body("faint", g, x, Y - 92 * v, k, rot)); f = puff(f, x + 250, Y, n_ - 50, 1.3, 11) if 50 <= n_ < 62 else f; sh = 5 * math.exp(-(n_ - 50) / 2.) * math.cos((n_ - 50) * 2.) if n_ >= 50 else 0; f = np.roll(f, int(sh), 0)
        save("d", i, dust(cam(f.astype(np.float32), 1.0 + .06 * ez(i / 64.), 860, 480), i, 0, 1900, 300, 1000, .5) * VIG)
def tiles():  # the same floor from above, the hallway light lies across it
    c, s = math.cos(.13), math.sin(.13); X_, Y_ = c * xx + s * yy, -s * xx + c * yy; n = 620.; u, v = (X_ + 140) % n, (Y_ + 210) % n; e = np.minimum(np.minimum(u, n - u), np.minimum(v, n - v)); r = np.random.default_rng(4).uniform(.94, 1.06, (12, 12)).astype(np.float32); t = r[((X_ + 140) // n).astype(int) % 12, ((Y_ + 210) // n).astype(int) % 12]
    f = np.float32([.34, .20, .17]) * t[..., None] * .62; L = np.exp(-(((xx - 960) * .62 + (yy - 560) * .35) / 520) ** 4)[..., None] * (1.05 - .5 * yy / H)[..., None]; f = f * (1 - .75 * L) + np.float32([.24, .42, .60]) * t[..., None] * L * .78; j = np.clip((5 - e) / 2, 0, 1)[..., None]; return (f * (1 - .72 * j)).astype(np.float32)
def e_():  # and something heavy falls out
    T, K = tiles(), cut("key"); w0 = 1080.
    for i in frames("e"):
        f = T.copy(); t = i - 3
        if t >= 0:
            z = 1.9 * (1 - (t / 6.) ** 2) if t < 6 else .34 * 4 * ((t - 6) / 5.) * (1 - (t - 6) / 5.) if t < 11 else .07 * 4 * ((t - 11) / 3.) * (1 - (t - 11) / 3.) if t < 14 else 0; rot = -.95 + .115 * min(t, 6) if t < 6 else -.26 + .30 * (1 - math.exp(-(t - 6) / 4.)); s = w0 * (1 + .55 * z) / K.shape[1]; cx, cy = 960, 560 - 60 * z; pv = (K.shape[1] / 2, K.shape[0] / 2)
            S = D.warp(np.dstack([K[..., :3] * 0, K[..., 3:]]), s * (1 + .05 * z), *pv, cx + 16 + 170 * z, cy + 24 + 250 * z, rot)[..., 3]; f = f * (1 - .62 / (1 + .8 * z) * cv2.GaussianBlur(S, (0, 0), 7 + 42 * z)[..., None]); u = D.warp(K, s, *pv, cx, cy, rot); g = np.exp(-(((xx - 960) * .8 + (yy - 560) * .6 + 900 - 95 * (i - 18)) / 46) ** 2)[..., None] if i >= 18 else 0; u[..., :3] = u[..., :3] * np.float32([.80, .92, 1.04]) + u[..., 3:] * u[..., :3].max(2, keepdims=True) * g * np.float32([.5, .72, .85]) * .9; f = puff(f, 960, 600, t - 6, 2.6, 14) if 6 <= t < 18 else f; f = D.over(f, u); sh = 9 * math.exp(-(t - 6) / 2.) * math.cos((t - 6) * 2.) if t >= 6 else 0; f = np.roll(f, int(sh), 0)
        save("e", i, dust(cam(f.astype(np.float32), 1.0 + .07 * i / 46., 960, 560), i, 0, 1900, k=.4) * VIG)
if __name__ == "__main__": os.makedirs(R, exist_ok=True); [globals()[q + "_"]() for q in sys.argv[1:]]
