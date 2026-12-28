"""the last round: only the shots he asked about, already graded.  python3 fix2/fix.py NAME ..  (RG=from:to)  -> fix2/raw/<name>_###.png.  where they go is written in fix2/plan.py"""
import os, sys
F2 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(F2); sys.path.insert(0, A + "/tr"); import bridge as B
from bridge import *
import bridge; load = B.load; R = F2 + "/raw"; CF = CO + "fix2/"; N_ = dict(tlab=36, muon=42, topk=124, power=52, card=24, void=86, banana=61, give=34, board=130, q0=60, tape=92, why=66, tries=127)
B.G.SRC.update(dash="s13", beaten="s7", cheer="s7", nod="s4", swap="s4", bend="s4", offer="s12", up="s10", huff="sj", hush="s14", peer="s11", topk="s4", clamb="s14", gauge="s14", scratch="s14", hugb="s14")
def frames(k): return range(*map(int, os.environ.get("RG", f"0:{N_[k]}").split(":")))
def save(k, i, f): f = np.clip(f, 0, 1); f[:60] = 0; f[-60:] = 0; cv2.imwrite(f"{R}/{k}_{i:03d}.png", (f * 255 + .5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
LX = lambda z, w="SemiBold": Z.J.ImageFont.truetype(os.path.expanduser(f"~/.local/share/fonts/tiny-prl/Lexend-{w}.ttf"), int(z))
def words(f, s, x, y, z, col=(236, 230, 218), anchor="lm", w="SemiBold", a=1.):  # drawn straight onto the frame
    im = Image.new("L", (W, H), 0); ImageDraw.Draw(im).text((x, y), s, font=LX(z, w), fill=255, anchor=anchor); m = np.asarray(im).astype(np.float32)[..., None] / 255 * a; return f * (1 - m) + np.float32(col[::-1]) / 255 * m
def dustup(f, i): return C.dust(f.astype(np.float32), i, 0, 1900, 100, 900, .3) if hasattr(C, "dust") else f
def room(n, l=.26): return mk("rm" + n, lambda: cv2.GaussianBlur(VR(pl(n), 1.25, 960, 540), (0, 0), 20) * l * post.V)
# ---- the two repos, the whole page
def repo(k, n, bg, act, na, rx, rk_):
    a = mk(n, lambda: np.clip((cv2.imread(CF + f"pages/{n}.png")[2 * 62:2 * 752, :, :3].astype(np.float32) / 255 - .02) * 1.25 + .045, 0, 1)); a[:3] = a[-3:] = a[:, :3] = a[:, -3:] = (.30, .28, .26); t4 = np.dstack([simple(a), np.ones(a.shape[:2], np.float32)])
    for i in frames(k):
        u = 1 - (1 - min(1, i / 9.)) ** 3; f = room(bg).copy(); w = 1270 * (1 + .025 * i / 40.); f = S2.put(f, t4, (mix(300, 672, u), 520), w, (0, mix(-.9, -.13, u), 0), .96, 34); f = rk(f, act, min(na - 1, i), rx, 985, rk_); save(k, i, dustup(f, i) * ss(-2, 4, i))
def tlab(): repo("tlab", "transformer-lab", "s04_workshop/final/tune_c.png", "swap", 36, 1620, .66)
def muon(): repo("muon", "muon_exps", "s04_workshop/final/muon.png", "bend", 36, 1590, .60)
# ---- top-k. everybody looks through his own lane, then only the best few stay
def box(f, x, y, s, col, lit=1.):  # a cube, (x, y) in the middle of its bottom edge
    x, y, s = float(x), float(y), float(s); d = s * .30; c = np.float32(col) * lit; f = f if f.flags.writeable else f.copy()
    for q, l in (([(x - s / 2, y - s), (x + s / 2, y - s), (x + s / 2 + d, y - s - d), (x - s / 2 + d, y - s - d)], 1.35), ([(x + s / 2, y), (x + s / 2 + d, y - d), (x + s / 2 + d, y - s - d), (x + s / 2, y - s)], .62), ([(x - s / 2, y), (x + s / 2, y), (x + s / 2, y - s), (x - s / 2, y - s)], 1.)): q = (np.float32(q) * 8).astype(np.int32); cv2.fillPoly(f, [q], tuple(float(v) for v in np.clip(c * l, 0, 1)), cv2.LINE_AA, 3); cv2.polylines(f, [q], True, (.05, .045, .05), max(2, int(s * .05)), cv2.LINE_AA, 3)
    return f
GREY_, LIM_ = (.27, .24, .25), (.13, .84, .66)
def topk():
    x_ = mk("xp", lambda: cv2.imread(CO + "s04_workshop/real/msa_embed.png")[0:948, 6:1646, :3].astype(np.float32) / 255); x4 = np.dstack([simple(x_), np.ones(x_.shape[:2], np.float32)]); rng = np.random.default_rng(11); L, D_ = 8, 6; val = rng.uniform(.30, .80, (L, D_)); peak = [.98, .72, .90, .66, 1.06, .70, .78, .62]; at_ = [2, 4, 1, 3, 5, 2, 4, 3]
    for n in range(L): val[n] = np.minimum(val[n], peak[n] - .10); val[n, at_[n]] = peak[n]
    order = sorted(range(L), key=lambda n: -peak[n]); WIN = order[:3]
    P3 = lambda n, d: (lambda s: (1462 + (n - 3.5) * 112 * s, 968 - 960 * (1 - s), s))(1 / (1 + .095 * d))  # lane, depth -> place and size
    for i in frames("topk"):
        f = room("s04_workshop/final/msa.png", .20).copy(); f = f + np.exp(-((xx - 1470) / 560) ** 2 - ((yy - 760) / 420) ** 2)[..., None] * np.float32([.035, .055, .07]); f = S2.put(f, x4, (560, 520), 880 * (1 + .02 * i / 124.), (0, 0, 0), .96, 30); lanes = ss(8, 18, i) * (1 - ss(74, 84, i))
        for n in range(L + 1):
            a, b = P3(n - .5, 0), P3(n - .5, D_ + .4); cv2.line(f, (int(a[0]), int(a[1])), (int(b[0]), int(b[1])), tuple(float(v) for v in f[int(b[1]), int(b[0])] * (1 - lanes) + np.float32([.16, .17, .18]) * lanes), 2, cv2.LINE_AA)
        dep = np.interp(i, [18, 58, 64, 78], [0, D_ + .3, D_ + .3, 0]); done = i >= 78
        if i < 14: f = rk(f, "nod", i % 24, 1470, 985, .60)
        for d in range(D_, -1, -1):  # from far to near
            for n in range(L):
                if d >= 1 and lanes > .05:  # what lies in the lanes
                    v = val[n, d - 1]; x, y, s = P3(n, d); got = i < 64 and dep >= d or i >= 64
                    if not (got and v >= val[n, :d].max()): f = box(f, x, y, 76 * s * v * ss(10 + d, 16 + d, i), GREY_, (.45 if got else 1.) * (.3 + .7 * lanes))
                if i >= 13 and int(np.clip(round(dep), 0, D_)) == d:
                    t = -1
                    up = i < 61; x, y, s = P3(n, dep); k = .195 * s; g = (i * 2 + 3 * n)
                    if i < 18 or done: win = n in WIN; t = i - 86 - 3 * WIN.index(n) if win else i - 88; a, g = ("cheer", g % 12) if done and win and t >= 0 else ("beaten", g % 24) if done and not win and t >= 0 else ("nod", g % 24); hop = 20 * abs(math.sin(t * .42)) if done and win and t >= 0 else 0
                    else: a, g, hop = ("dash" if up else "run", g % 8 if up else g % 12, 0)
                    q = int(np.floor(dep)) if i < 64 else D_; best = val[n, :max(1, q)].max() if q >= 1 else 0; f = rk(f, a, g, x, y - hop, k, flip=not up and not done and n > 3)
                    if best > 0:
                        w = n in WIN and done; lim = ss(0, 4, t) if w else 0; drop = max(0, i - 90) if done and not w else 0; pop = 1 + .30 * math.exp(-max(0, t) / 2.) * (w and t >= 0); f = box(f, x + (60 if drop else 0) * min(1, drop / 5.), (y - 164 * s - hop if not drop else min(y, y - 164 * s + 2.6 * drop ** 2)), 78 * s * best * pop, mix(np.float32(GREY_) * 1.25, np.float32(LIM_), lim), 1. if not drop else max(.45, 1 - drop * .06))
        f = puffs(f, 1470, 900, i - 12, 1.7, 26, 7); save("topk", i, dustup(f, i) * ss(-2, 4, i) * (1 - ss(120, 124, i)))
# ---- what he is made of now
def power():
    NM = [("transformer-lab", 805, 300, 690, "r"), ("muon_exps", 893, 300, 800, "r"), ("RL interview questions", 1067, 1610, 800, "l"), ("MSA top-k", 1156, 1610, 690, "l")]
    for i in frames("power"):
        o = cv2.imread(f"{A}/s4/raw/t_{i:03d}.png")[..., :3].astype(np.float32) / 255; f = simple(o) * post.V; u = i / 47.; z = lambda q: 1.26 - .14 * min(1, q) * (2 - min(1, q)); zz = z(u) / z(35 / 47.)
        for n, (s, cx, tx, ty, side) in enumerate(NM):
            t = i - 7 - 6 * n
            if t < 0: continue
            x, y = 960 + (cx - 960) * zz, 580 + (596 - 580) * zz; g = math.exp(-t / 4.); f = f + np.exp(-((xx - x) / 60) ** 2 - ((yy - y) / 26) ** 2)[..., None] * np.float32([.5, 1., .8]) * g * .9; w = LX(44).getlength(s) + 56; x0, x1 = (tx - w / 2 + 40, tx + w / 2 + 40) if side == "r" else (tx - w / 2 - 40, tx + w / 2 - 40); ex = x1 if side == "r" else x0; e = 1 - (1 - min(1, t / 6.)) ** 3; kx = x + (ex - x) * .30; pts = [(x, y + 14), (kx, ty), (ex, ty)]; d1, d2 = math.hypot(kx - x, ty - y - 14), abs(ex - kx); r = e * (d1 + d2); f = f.copy()
            a = np.float32(pts[0]); b = a + (np.float32(pts[1]) - a) * min(1, r / d1); cv2.line(f, tuple(map(int, a)), tuple(map(int, b)), LIM_, 4, cv2.LINE_AA)
            if r > d1: cv2.line(f, tuple(map(int, b)), (int(kx + (ex - kx) * (r - d1) / d2), ty), LIM_, 4, cv2.LINE_AA)
            on = ss(4, 7, t)
            if on > 0: h = f.copy(); cv2.rectangle(h, (int(x0), ty - 38), (int(x1), ty + 38), (.055, .05, .055), -1); cv2.rectangle(h, (int(x0), ty - 38), (int(x1), ty + 38), LIM_, 4, cv2.LINE_AA); f = f * (1 - on) + words(h, s, (x0 + x1) / 2, ty - 2, 44, anchor="mm") * on
        save("power", i, f if i >= 0 else f)
# ---- game 98, as it looks on a good page
def card():
    S5 = mk("s5m", lambda: load("s5")); pc = mk("pcs", lambda: cv2.imread(CO + "s05_duel/real/pieces.png", -1).astype(np.float32) / 255); g = S5.games()[97]; mv = list(g.mainline_moves()); bd = g.board(); [bd.push(m) for m in mv[:-2]]; m1, m2 = mv[-2:]; Q = 104; X0, Y0 = 128, 540 - 4 * Q
    def sprite(p, s): k = "PNBRQKpnbrqk".index(p); a = pc[(k // 12) * 200:200, k * 200:(k + 1) * 200] if pc.shape[1] == 2400 else pc; a = cv2.resize(a, (s, s), interpolation=cv2.INTER_AREA).copy(); a[..., :3] *= a[..., 3:]; return a
    def pt(sq): return X0 + Q * (sq % 8), Y0 + Q * (7 - sq // 8)
    for i in frames("card"):
        f = np.zeros((H, W, 3), np.float32) + np.float32([.052, .044, .044]); b = bd.copy(); u1, u2 = ez((i - 2) / 4.), ez((i - 8) / 4.); mov = None
        if i >= 6: b.push(m1); mov = m2 if i < 12 else None
        elif i >= 2: mov = m1
        if i >= 12: b.push(m2)
        hot = [m2.from_square, m2.to_square] if i >= 8 else [m1.from_square, m1.to_square] if i >= 2 else []
        for sq in range(64): x, y = pt(sq); c = np.float32([.36, .43, .53]) if (sq + sq // 8) % 2 == 0 else np.float32([.62, .71, .77]); c = c * .5 + np.float32([.18, .74, .58]) * .5 if sq in hot else c; f[y:y + Q, x:x + Q] = c
        for sq, p in b.piece_map().items():
            x, y = pt(sq); 
            if mov and sq == mov.from_square: xb, yb = pt(mov.to_square); u = u1 if mov == m1 else u2; x, y = int(mix(x, xb, u)), int(mix(y, yb, u))
            s = sprite(p.symbol(), Q); x, y = max(0, x), max(0, y); f[y:y + Q, x:x + Q] = f[y:y + Q, x:x + Q] * (1 - s[..., 3:]) + s[..., :3] * .95
        cv2.rectangle(f, (X0 - 5, Y0 - 5), (X0 + 8 * Q + 4, Y0 + 8 * Q + 4), (.20, .19, .19), 5, cv2.LINE_AA); x, xr = 1072, 1800; gy = (150, 146, 142); on = ss(0, 4, i)
        f = words(f, "game 98 of 171", x, 196, 36, gy, w="Regular"); f = words(f, "Kibitzer", x, 316, 84); f = words(f, "2581", xr, 316, 84, anchor="rm"); f = words(f, "Stockfish", x, 436, 84, gy); f = words(f, "2700", xr, 436, 84, gy, "rm"); f[516:519, x:xr] = (.24, .22, .22)
        if i >= 13: v = i - 13; f = words(f, "1-0", x - 8, 676, 250 * (1 + .22 * math.exp(-v / 1.6)), (176, 240, 60)); f = words(f, "Kibitzer wins", x, 862, 62, a=ss(0, 3, v)); f = shake(f.astype(np.float32), v, 8)
        save("card", i, f * post.V)
# ---- nothing. in every direction
def void():
    S5 = mk("s5m", lambda: load("s5")); S5.grid = lambda *a: 0.; s0 = S5.stars; deep = np.random.default_rng(77).uniform(0, 1, (900, 4)); near = np.random.default_rng(5).uniform(0, 1, (46, 4))
    def stars(i, k=1.):
        L = np.zeros((H, W), np.float32)
        for a, b, c, d in deep: x, y = (a * W * 1.1 + i * .25 * d) % W, (b * H * 1.1 + i * .06) % H; L[int(y), int(x)] = max(L[int(y), int(x)], .10 + .42 * c * c)
        for a, b, c, d in near: r = (.10 + .90 * ((c + i * .006 * (.5 + d)) % 1)) * 1350; q = a * 2 * math.pi; x, y = 960 + math.cos(q) * r, 500 + math.sin(q) * r * .8; e = 1 + .018 * r / 100; cv2.line(L, (int(x), int(y)), (int(960 + (x - 960) * e), int(500 + (y - 500) * e)), (.35 + .6 * b) * min(1, r / 500), 2, cv2.LINE_AA) if 0 < x < W and 0 < y < H else None
        return cv2.GaussianBlur(L, (0, 0), .6)[..., None] * np.float32([1., .95, .90]) * 1.5 * k + s0(i, k * .8)
    S5.stars = stars; want = {46 + v for v in range(*map(int, os.environ.get("RG", "0:86").split(":")))}
    def sv(k, i, f): i in want and save("void", i - 46, simple(np.clip(f, 0, 1).astype(np.float32)) * post.V)
    S5.save = sv; S5.l_()
# ---- "buy more bananas"
def banana():  # it comes from above. nobody knows why
    b = pl("s11_titan/watch.png"); BN = cut("fix2/banana.png"); k = .50; X, Y = 1592, 988; base = cv2.resize(b, (W, H), interpolation=cv2.INTER_AREA); s = 232 / 1426.; TOP = Y - 372; h8 = hands("hugb", 8, X, Y, k, True); hx, hy = (h8[0][0] + h8[1][0]) / 2, (h8[0][1] + h8[1][1]) / 2 - 22
    for i in frames("banana"):
        f = K.shade(base.copy(), X, Y, k); f = rk(f, "peer", min(i, 20), X, Y, k, flip=True, shade=False, L0=(.80, .95, 1.06), L1=(.46, .48, .52)) if i < 23 else rk(f, "hugb", min(39, i - 23), X, Y, k, flip=True, shade=False, L0=(.80, .95, 1.06), L1=(.46, .48, .52))
        if 13 <= i < 23: u = (i - 13) / 10.; f = D.over(f, D.warp(BN, s, 1030, 592, X + 6, mix(-160, TOP, u ** 1.7), -.5 + 1.1 * u))
        elif 23 <= i < 31: u = (i - 23) / 8.; f = D.over(f, D.warp(BN, s, 1030, 592, mix(X + 6, hx, u), mix(TOP, hy, u) - 4 * 150 * u * (1 - u), .6 + 5.6 * u))
        if 23 <= i < 28: v = i - 23; f = f.copy(); [cv2.line(f, (int(X + math.cos(q) * (70 + 16 * v)), int(TOP + 10 + math.sin(q) * (46 + 14 * v))), (int(X + math.cos(q) * (104 + 22 * v)), int(TOP + 10 + math.sin(q) * (70 + 20 * v))), (.62, .84, .92), max(1, 7 - v), cv2.LINE_AA) for q in (-2.75, -2.2, -.95, -.4)]
        f = shake(f.astype(np.float32), i - 23, 7); f = cam(f.astype(np.float32), 1.0 + .05 * min(i, 44) / 44., 1150, 700) if "cam" in globals() else C.cam(f.astype(np.float32), 1.0 + .05 * min(i, 44) / 44., 1150, 700); save("banana", i, dustup(f, i) * post.V)
# ---- his own words, and then exactly that happens
def s12_(): S12 = mk("s12m", lambda: load("s12")); return S12
def why():
    S12 = s12_(); import json; j = json.load(open(CO + "s12_dreamer/pages/dv2.json")); A1, B1 = j["a"][0], j["b"][0]; pg_ = S12.G.page("dv2"); pg_[:2 * 408] = pg_[2 * 412:2 * 412 + 1, 60:61]
    for i in frames("why"):
        u = ez((i - 14) / 15.); cx, cy, s_, sy = 550, mix(438, 664, u), mix(1.62, 1.775, u), mix(500, 480, u); f = S12.pageview("dv2", cx, cy, s_, 960, sy); bx = lambda b, d=3: (960 + (b[0] - 3 - cx) * s_, sy + (b[1] - d - cy) * s_, (b[2] + 6) * s_, (b[3] + 2 * d) * s_)
        for b, t0 in ((A1, 29), (B1, 43)):
            if i >= t0: m = S12.sweep(f.shape, [bx(b)], ss(t0, t0 + 11, i)); l = f.max(2, keepdims=True); f = f * (1 - m) + m * np.clip(B.Z.G.N.LIME * .62 * (1 - l) + l * .98, 0, 1)
        q = ss(27, 34, i); f = f * (1 - .72 * q * np.clip((abs(yy - sy) - 122) / 30, 0, 1)[..., None]); f = np.clip(S12.dust(f.astype(np.float32), i, 0, 1900, 100, 900, .3), 0, 1).astype(np.float32); save("why", i, simple(np.clip(f * S12.VIG, 0, 1).astype(np.float32)) * post.V * ss(-3, 4, i) * (1 - ss(61, 66, i)))
def tries():  # one, two, three, four
    S12 = s12_(); BT = S12.BEAT
    def slate(f, x, y, w, tok, num, hot=0.):
        n, st = num; k_ = ("try", n, st, round(hot, 1))
        if k_ not in S12.CH:
            im = Image.new("RGBA", (620, 560), (12, 10, 14, 255)); d = ImageDraw.Draw(im); d.rectangle((8, 8, 611, 551), fill=(128, 84, 50, 255)); d.rectangle((40, 40, 579, 519), fill=(30, 28, 36, 255), outline=(12, 10, 14, 255), width=6); c = tuple(int(mix(a, b, hot)) for a, b in zip((232, 226, 212), (176, 230, 60))) + (255,); g = (190, 184, 176, 255); d.text((310, 104), "attempt", font=S12.fnt(88), fill=g, anchor="mm"); d.text((310, 270), str(n), font=S12.fnt(230), fill=c, stroke_width=3, stroke_fill=c, anchor="mm"); st and d.text((310, 446), st, font=S12.fnt(100), fill=c if st != "no" else g, anchor="mm"); S12.CH[k_] = tex(im)
        f = K.shade(f, x, y, w / 620); return S12.lay(f, S12.CH[k_], x, y - w * 280 / 620, w, -.03, lit=.90)
    def count(i): n = max(q for q in range(4) if i >= BT[q][0] or q == 0); last = n == 3; return "", (n + 1, ("yes" if last else "no") if i >= BT[n][1] + (3 if last else 2) else "")
    def fin(k, i, f, fade=1., m=.4): o = np.clip(S12.dust(f.astype(np.float32), i, 0, 1900, 100, 900, m), 0, 1).astype(np.float32) * S12.VIG * fade * S12.flick(i); o = np.clip(o, 0, 1).astype(np.float32); save("tries", i, post.blush(o, simple(o)) * post.V)
    S12.slate, S12.count, S12.finish = slate, count, fin; L = list(frames("tries")); S12.frames = lambda k: L; S12.g_()
# ---- how one holds a card
def give():
    S12 = mk("s12m", lambda: load("s12")); S12.IM["give"] = cv2.imread(CF + "give2.png")[..., :3].astype(np.float32) / 255
    def fin(k, i, f, fade=1., m=.4): o = np.clip(S12.dust(f.astype(np.float32), i, 0, 1900, 100, 900, m), 0, 1).astype(np.float32) * S12.VIG * fade * S12.flick(i); o = np.clip(o, 0, 1).astype(np.float32); i in L and save("give", i, post.rust(o, post.blush(o, simple(o))) * post.V)
    L = list(frames("give")); ct = S12.card_text; S12.card_text = lambda: (lambda im: Image.fromarray(np.roll(np.asarray(im), 42, 1)))(ct()); S12.finish = fin; S12.frames = lambda k: L; S12.t_()
# ---- the best at one is not the best at eight
P8 = dict(oracle="25.8%", teacher="35.9%", **{"player-solution": "44.5%", "step-coach": "26.6%", "calm-judge": "23.4%", "angry-judge": "7.8%"})
def board():
    BW, BH = 1480, 850; x0, y0 = 960 - BW // 2, 540 - BH // 2; c1, c2 = x0 + 1010, x0 + BW - 52; col = (226, 217, 198, 255)
    def num(f, s, x, y, c, a, z=70):
        if a <= 0: return f
        w = D.warp(C.txt(s, z, c, 330, "rm"), 1, 330, z * .78, x, y); return D.over(f, w * a)
    for i in frames("board"):
        j = i; f = np.zeros((H, W, 3), np.float32) + np.float32([.030, .026, .034]); op = ez((j + 1) / 6.); cv2.rectangle(f, (x0, y0), (x0 + BW, y0 + BH), (.045, .05, .06), -1); cv2.rectangle(f, (x0, y0), (x0 + BW, y0 + BH), (.20, .30, .40), 8, cv2.LINE_AA); s = ez((j - 30) / 15.); top = ss(47, 52, j); e8 = ss(60, 68, j); t8 = ss(94, 100, j)
        f = D.over(f, D.warp(C.txt("how often it wins", 50, col, 700), 1, 0, 0, x0 + 50, y0 + 38)); g_ = (150, 144, 136, 255); f = num(f, "pass@1", c1, y0 + 62, col, 1., 44); f = num(f, "one try", c1, y0 + 104, g_, 1., 28); f = num(f, "pass@8", c2, y0 + 62, col, e8, 44); f = num(f, "best of 8 tries", c2, y0 + 104, g_, e8, 28); mk_ = np.zeros_like(f)
        for r, (c, name, _, v) in sorted(enumerate(C.ROW), key=lambda q: q[1][0] == "step-coach"):
            y = y0 + 188 + 115 * mix(r, C.RANK[r], s); best = c == "step-coach"; b8 = c == "player-solution"; cv2.line(f, (x0 + 40, int(y + 56)), (x0 + BW - 40, int(y + 56)), (.10, .11, .13), 2, cv2.LINE_AA)
            def mark(xa, xb, q): cv2.rectangle(f, (int(xa), int(y - 50)), (int(xb), int(y + 50)), tuple(float(w) for w in mix(np.float32([.045, .05, .06]), np.float32([.05, .20, .14]), q)), -1); cv2.rectangle(f, (int(xa), int(y - 50)), (int(xb), int(y + 50)), tuple(float(w) for w in mix(np.float32([.045, .05, .06]), np.float32(LIM_), q)), 4, cv2.LINE_AA)
            best and top > 0 and mark(c1 - 250, c1 + 22, top); b8 and t8 > 0 and mark(c2 - 250, c2 + 22, t8)
            p = D.warp(mk('ch' + c, lambda: (lambda a: (a.__setitem__((..., slice(0, 3)), a[..., :3] * a[..., 3:]), a)[1])(cv2.imread(CO + f's13_court/chibi_{c}.png', -1).astype(np.float32) / 255)), .205 * (1 + .10 * (top * (1 - e8) if best else t8 if b8 else 0) * abs(math.sin(j * .5))), 300, 300, x0 + 110, y); f = D.over(f, p); mk_ = np.maximum(mk_, p[..., 3:] * np.ones(3, np.float32)); f = D.over(f, D.warp(C.txt(name, 54, col, 700), 1, 0, 0, x0 + 200, y - 40)); LG = (176, 240, 70, 255); f = num(f, v, c1, y + 4, LG if best and top > .5 else col, min(1, max(0, (j - 8 - 2.5 * r) / 3.)))
            q = min(1., max(0., (j - 68 - 2.2 * C.RANK[r]) / 14.)); f = num(f, f"{float(P8[c][:-1]) * (1 - (1 - q) ** 3):.1f}%", c2, y + 4, LG if b8 and t8 > .5 else col, min(1, q * 4))
        z = 1.0 + .03 * ez((j - 46) / 50.); f, mk_ = [C.cam(q.astype(np.float32), z, 960, 540) for q in (f, mk_)]; o = np.clip(f * op, 0, 1).astype(np.float32); g = simple(o); m3 = mk_ * op; yl = o.mean(2, keepdims=True); g = g * (1 - m3) + (yl + (o - yl) * .78) * .95 * m3; save("board", i, shake(g.astype(np.float32), j, 12) * post.V)
# ---- first the paper itself, with his own yellow in it
def q0():
    pg = mk("q0p", lambda: cv2.imread(CF + "q0-01.png")[:2360, :, :3].astype(np.float32) / 255); S7 = mk("s7m", lambda: load("s7")); bg = mk("q0b", lambda: simple(cv2.GaussianBlur(S7.rd("track"), (0, 0), 24) * .42) * post.V); w0, h0 = pg.shape[1], pg.shape[0]; nxt = mk("q0n", lambda: (lambda c: (c.set(1, 362), c.read()[1])[1])(cv2.VideoCapture(f"{A}/out/scene7.mp4")).astype(np.float32) / 255)
    T0 = (478, 246, 1722, 330)  # the title
    for i in frames("q0"):
        a = pg.copy(); u = ss(9, 19, i); x0, y0, x1, y1 = T0
        if u > 0: e = int(x0 + (x1 - x0) * u); a[y0:y1, x0:e] *= np.float32([.22, .98, .82])
        g = simple(a) * np.float32([.76, .83, .87]); e = ez((i - 21) / 13.); s = mix(1180, 1700, e) / w0 * (1 + .015 * i / 60.); cy = mix(560, 1010, e); drop = 1 - (1 - min(1, (i + 1) / 8.)) ** 3; rot = .16 * (1 - drop) - .008 * (1 - e); top = 540 - cy * s - 1150 * (1 - drop); cx = 960; c, q = math.cos(rot), math.sin(rot); P4 = [(0, 0), (w0, 0), (w0, h0), (0, h0)]; mid = (w0 / 2, h0 / 2); Q = [(cx + ((x - mid[0]) * c - (y - mid[1]) * q) * s, top + mid[1] * s + ((x - mid[0]) * q + (y - mid[1]) * c) * s) for x, y in P4]
        f = bg.copy(); f = quad(f, g * 0, np.float32(Q) + (22, 26), 1., .5, 16); f = quad(f, g, Q, 1.04 - .10 * (xx[..., None] / W)); f = shake(f.astype(np.float32), i - 7, 6) * post.V; up = ez((i - 51) / 8.)
        if up > 0: y = int(960 * (1 - up)) + 60; k = nxt[60:60 + 1020 - y]; f = f.copy(); f[max(60, y - 26):y] *= .55; f[y:1020] = k[:1020 - y]
        save("q0", i, dustup(f, i) if i < 59 else nxt)
# ---- how big is he, and how big is my laptop
def ruler(f, x, y0, y1, w, lit=1., bend=0.):  # from (x, y0) up to y1. marks, no numbers. bend: it gives way at the top
    n = max(2, int(abs(y0 - y1) / (w * .5))); f = f.copy(); L = abs(y0 - y1); pt = lambda u: (x + bend * L * u ** 3, y0 - (L * u) * (1 - .35 * abs(bend) * u ** 2)); P5 = [pt(q / 40.) for q in range(41)]; a = np.float32([(p[0] - w / 2, p[1]) for p in P5] + [(p[0] + w / 2, p[1]) for p in P5[::-1]]); cv2.fillPoly(f, [(a * 8).astype(np.int32)], tuple(float(v) for v in np.float32([.20, .66, .84]) * lit), cv2.LINE_AA, 3)
    for q in range(1, n): p = pt(q / n); l = w * (.62 if q % 5 == 0 else .34); cv2.line(f, (int(p[0] - w / 2), int(p[1])), (int(p[0] - w / 2 + l), int(p[1])), (.05, .06, .07), max(1, int(w * .07)), cv2.LINE_AA)
    cv2.polylines(f, [(a * 8).astype(np.int32)], True, (.04, .04, .05), max(2, int(w * .09)), cv2.LINE_AA, 3); return f
def reel(f, x, y, s): f = f.copy(); [cv2.rectangle(f, (int(x - s), int(y - 1.5 * s)), (int(x + s), int(y)), c, t, cv2.LINE_AA) for c, t in (((.16, .15, .16), -1), ((.04, .04, .05), max(2, int(s * .12))))]; cv2.circle(f, (int(x), int(y - .75 * s)), int(s * .42), (.13, .84, .66), -1, cv2.LINE_AA); cv2.circle(f, (int(x), int(y - .75 * s)), int(s * .42), (.04, .04, .05), max(2, int(s * .10)), cv2.LINE_AA); return f
def tape():
    G1 = pl("s11_titan/awake.png"); LP = pl("s11_titan/lap.png"); nxt = mk("tpn", lambda: (lambda c: (c.set(1, 176), c.read()[1])[1])(cv2.VideoCapture(f"{A}/out/scene11.mp4")).astype(np.float32) / 255); S1, S2 = 40, 72; LX_, FL, KN = 1492, 1012, 560; SCR = np.float32([(1375 - 361, 634 - 218), (1375 + 362, 634 - 218), (1375 + 362, 634 + 218), (1375 - 361, 634 + 218)]); LE = dict(L0=(.55, .86, 1.10), L1=(.34, .40, .50))
    for i in frames("tape"):
        if i < S1:
            go = ez(i / 9.) * (1 - ez((i - 25) / 12.)); up = ez((i - 9) / 15.); yr = mix(FL, KN, up); z = 1.05 + 1.05 * go; cy = mix(544, mix(800, 620, up), min(1, go * 1.2)); cx = mix(960, 1440, go); t = T(z, cx, cy); f = VR(G1, z, cx, cy) * post.V; p = 1 + .05 * math.sin(i * .7); X_, Y_ = t(960, 494); f = f + np.exp(-((xx - X_) ** 2 + (yy - Y_) ** 2) / (360. * z) ** 2)[..., None] * np.float32([.02, .10, .20]) * p
            for n, x in enumerate((705, 838, 985)): X, Y = t(x, 1006); f = rk(f, "nod", (i + 8 * n) % 24, X, Y, .235 * z, flip=n > 1, **LE)
            if i >= 9: X, Y0_ = t(LX_ + 34, FL); Y1_ = t(0, yr - 34)[1]; f = ruler(f, X, Y0_, Y1_, 17 * z, .95); f = reel(f, X, Y0_ + 4 * z, 15 * z)
            if i < 9: X, Y = t(mix(1158, LX_, i / 9.), 1008); f = rk(f, "run", (i * 2) % 12, X, Y, .235 * z, **LE); f = reel(f, X + 30 * z, Y - 60 * z, 13 * z)
            elif i < 24: X, Y = t(LX_, yr); f = rk(f, "clamb", ((i - 9) * 2) % 12, X, Y + 30 * z, .235 * z, shade=False, **LE)
            else: X, Y = t(LX_, KN); f = rk(f, "gauge", min(20, 2 * (i - 20)), X, Y + 6, .235 * z, shade=False, **LE)
            f = puffs(f, *t(LX_ + 34, FL), i - 9, .9, 10, 3); f = shake(f.astype(np.float32), i - 9, 6)
        else:
            j = i - S1; zo = ez((i - 77) / 13.); ctr = SCR.mean(0); z = math.exp(mix(math.log(1.0 + .03 * min(1, j / 30.)), math.log(2.66), zo)); cx, cy = mix(960, ctr[0], min(1, zo * 1.25)), mix(540, ctr[1], min(1, zo * 1.25)); t = T(z, cx, cy); f = VR(LP, z, cx, cy) * post.V; on = ss(S2 - 2, S2 + 2, i) * (1. if i not in (S2, S2 + 1) else .6); q = np.float32([t(*v) for v in SCR]); full = ez((i - 80) / 11.)
            if on > 0: f = quad(f, np.zeros((8, 8, 3), np.float32) + np.float32(nxt[500, 60]), q, 1., on); m = q.mean(0); w = q[1, 0] - q[0, 0]; pq = [(q[0, 0], m[1] - w / 4), (q[1, 0], m[1] - w / 4), (q[1, 0], m[1] + w / 4), (q[0, 0], m[1] + w / 4)]; f = quad(f, nxt[60:1020], mixq(pq, rect(0, 60, 1920, 960), full), 1., on)
            X, Y = t(1012, 1003); hop = 0; k = .40 * z; tx_ = 1012 + 142; fall = max(0, j - 26)
            if zo < .7:
                a, g = ("gauge", min(34, int(j * 1.35))) if j < 20 else ("scratch", ((j - 20) * 1) % 16); hh = hands(a, g, X, Y, k, False); tX = max(h[0] for h in hh); grow = 1 - (1 - min(1, (j + 2) / 6.)) ** 3; b0 = (.012 * math.sin(j * .7) if fall == 0 else -.02 - .10 * (fall / 6.) ** 2); y1 = mix(t(0, 700)[1], t(0, -140)[1], grow); f = ruler(f, tX, t(0, 1004)[1], y1, 21 * z, .95, b0) if fall < 9 else f; f = reel(f, tX, t(0, 1008)[1], 19 * z); f = rk(f, a, g, X, Y, k, L0=(.80, .92, 1.06), L1=(.46, .46, .52))
            f = shake(f.astype(np.float32), j, 5)
        save("tape", i, dustup(f, i) if i < 91 else nxt)
if __name__ == "__main__": os.makedirs(R, exist_ok=True); [globals()[q]() for q in sys.argv[1:]]
