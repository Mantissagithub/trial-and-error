"""scene 4, the director's cut (review/script.md).  python3 s4/cut.py one two three
the lamp is the thread: on at the start, off with the hoodie, replaced by roku's eyes at the end. pages are objects in the room"""
import os, sys

import importlib.util
_s = importlib.util.spec_from_file_location("s4scene", os.path.dirname(os.path.abspath(__file__)) + "/scene.py"); Z = importlib.util.module_from_spec(_s); _s.loader.exec_module(Z)
rd, real, save, act, roku, repo, qwall, VIG, xx, yy, M, W, H, ss, view, clock, RL, math, np, cv2 = [getattr(Z, n) for n in "rd real save act roku repo qwall VIG xx yy M W H ss view clock RL math np cv2".split()]
LEN = dict(zip("abcdefghijklmnopqrst", (34, 32, 36, 34, 42, 42, 36, 12, 28, 58, 44, 30, 46, 52, 54, 62, 58, 66, 8, 52)))
cache = {}
def art(n): cache.setdefault(n, rd(n)[..., :3]); return cache[n]
def soft(n, s, k, tint=(1, 1, 1), z=1.25, cx=1024, cy=576):  # a drawing as far background: out of focus and dark
    key = (n, s, z, cx, cy)
    if key not in cache: cache[key] = M.blur(view(art(n), z, cx, cy), s * 1.6)
    return cache[key] * k * np.float32(tint)
P_ = np.random.default_rng(11).uniform(0, 1, (70, 4))
def dust(f, i, x0=0, x1=W, y0=60, y1=1000, k=.5):  # slow specks in the lamp light
    L = np.zeros((H, W), np.float32)
    for a, b, c, d in P_: cv2.circle(L, (int(x0 + (x1 - x0) * ((a + .0016 * i * (c - .3)) % 1)), int(y0 + (y1 - y0) * ((b - .0012 * i * (.4 + d)) % 1))), 1 + int(2.4 * c), .25 + .75 * d, -1, cv2.LINE_AA)
    return f + cv2.GaussianBlur(L, (0, 0), 1.4)[..., None] * np.float32([.34, .56, .78]) * k * np.clip(.25 + f.mean(2, keepdims=True) * 3, 0, 1)
def lens(f, b): return cv2.GaussianBlur(f, (0, 0), b) if b > .4 else f
def plane(f, im, c, w, yaw=0., pitch=0., roll=0., lamp=-1, lit=1., far=1.6):  # a page that stands in the room: lamp falls off across it, the far edge is out of focus
    h, k = im.shape[:2]; s = min(1, 1500 / k); t = cv2.resize(im, None, fx=s, fy=s, interpolation=cv2.INTER_AREA) if s < 1 else im.copy(); h, k = t.shape[:2]; u = np.linspace(0, 1, k, dtype=np.float32)[None, :, None]; v = np.linspace(0, 1, h, dtype=np.float32)[:, None, None]; d = u if lamp < 0 else 1 - u
    if far: q = np.clip(((u if yaw < 0 else 1 - u) - .62) / .38, 0, 1) * min(1, abs(yaw) * 4); t = t * (1 - q) + cv2.GaussianBlur(t, (0, 0), far * k / 1500) * q
    t = t * (1.06 - .26 * d ** 1.3 - .08 * v) * np.float32([.93, .98, 1.03]); cv2.rectangle(t, (0, 0), (k - 1, h - 1), (.16, .17, .19), 2); return M.put(f, np.dstack([t.astype(np.float32), np.ones((h, k), np.float32)]), c, w, (pitch, yaw, roll), lit, 34)
def black_sprite(f, im, cx, foot, h, k=1.):  # silhouette
    ys, xs = np.nonzero(im[..., 3] > .5); z = h / (ys.max() - ys.min()); u = cv2.warpAffine(im[..., 3], np.float32([[z, 0, cx - (xs.min() + xs.max()) / 2 * z], [0, z, foot - ys.max() * z]]), (W, H), flags=cv2.INTER_AREA); return f * (1 - u[..., None] * k)
def hold(name, i, last): return name, min(i, last)
def room_card(k, bgname, bz, im, w, yaw, name, last, cx=640, cy=520, rx=1480, rk=.80, bright=.36, lamp=-1, loop=0, bxy=(1024, 576), white=1.14, start=0):
    for i in range(LEN[k]):
        t = i / (LEN[k] - 1); f = soft(bgname, 14, bright, z=bz, cx=bxy[0], cy=bxy[1]); f = f + np.exp(-((xx - (300 if lamp < 0 else 1650)) / 760) ** 2 - ((yy - 160) / 620) ** 2)[..., None] * np.float32([.035, .068, .105]); f = plane(f, np.clip(im * white, 0, 1), (cx + 26 * (t - .5), cy), w * (1 + .05 * t), yaw, .04, 0, lamp); f = dust(f, i, 0, 1300)
        n = (i % loop) if loop else min(i + start, last); f = roku(f, name, n, rx, 968, rk); save(k, i, lens(f, 5 * (1 - ss(0, 4, i))) * VIG)
def one():
    a = art("bench"); lamp = np.exp(-((xx - 1190) / 760) ** 2 - ((yy - 560) / 560) ** 2)[..., None]; cold = np.float32([.17, .125, .115])
    for i in range(LEN["a"]):  # dark. click.
        t = i / 33.; f = view(a, 1.22 + .10 * t, 940, 640); on = 0 if i < 7 else [.7, .35, 1][min(i - 7, 2)]; f = f * cold * (1 - on) + f * (.30 + .80 * lamp) * on; f = dust(f, i, 700, 1700, 200, 900, .9 * on); save("a", i, f * VIG)
    p, c = art("tune"), art("tune_c")
    for i in range(LEN["b"]): f = view(p if i < 16 else c, 1.45 + .003 * i, 930, 760, px=(900, 560)); sh = {16: 3, 17: -2, 18: 1}.get(i, 0); f = np.roll(f, sh, 0); f = dust(f, i, 900, 1900, 60, 700, .6); save("b", i, f * VIG)
    tl = repo("tlab", 528, 878); tl[-66:, 380:] = tl[-3, -3]; room_card("c", "bench", 1.5, tl, 1130, -.24, "swap", 0, loop=24, cx=650)
    m = art("muon")
    for i in range(LEN["d"]): t = i / 33.; f = view(m, 1.36, 900 + 210 * ss(0, 1, t), 640, px=(960, 560)); save("d", i, dust(f, i, 500, 1500, 60, 700, .5) * VIG)
    room_card("e", "muon", 1.4, repo("muon", 528, 860), 1100, -.20, "bend", 34, cx=640, rx=1500, rk=.70, bright=.32)
def two():
    x = real("xiuyu_ss"); at = cv2.resize(x[537:871, 21:587], None, fx=2.6, fy=2.6, interpolation=cv2.INTER_LANCZOS4); at = np.clip(cv2.addWeighted(at, 1.5, cv2.GaussianBlur(at, (0, 0), 2.3), -.5, 0), 0, 1); room_card("f", "react", 1.1, at, 1120, .16, "read", 28, cx=690, cy=500, rx=1560, rk=.74, lamp=1, bright=.30, white=.98)
    r = art("react")
    for i in range(LEN["g"]):  # focus travels from the knuckles to the eyes, then we move in
        t = ss(8, 35, i); f = view(r, 1.62 + .14 * t, 1190, 470, px=(1010, 500)); b = 9 * (1 - ss(5, 14, i)); g = lens(f, b); lo = ss(620, 900, yy)[..., None]; g = g * (1 - lo) + lens(f, max(b * .2, 7 * ss(6, 15, i))) * lo; save("g", i, g * (.75 + .25 * ss(0, 6, i)) * VIG)
    ha, hb = art("hoodie_a"), art("hoodie_b")
    for i in range(LEN["h"]): f = view(ha, 1.45, 1000, 560 - 13 * i, px=(960, 540)); save("h", i, cv2.blur(f, (1, 9)) * VIG if i < 3 else f * VIG)
    for i in range(LEN["i"]):  # the lamp goes out, left to right
        f = view(hb, 1.30 - .05 * ss(0, 6, i), 990, 440, px=(930, 480)); f = dust(f, i, 100, 1000, 100, 900, .7); d = ss(21, 25, i); k = np.clip(1 - 1.6 * ss(0, 1, d * 1.6 - (xx / W) * .6), 0, 1)[..., None]; save("i", i, f * (k + (1 - k) * .03 * (1 - ss(24, 27, i))) * VIG)
    T, lay = qwall(); him, rb = rd("wallback"), M3.roku_back(); order = np.random.default_rng(3).permutation(len(lay))
    for i in range(LEN["j"]):  # a cathedral of questions
        u = i - 3; t = max(0, u) / 54.; g = np.full(T.shape, .0, np.float32); hot = g.copy()
        for q_, q in enumerate(order): x0, y0, w, h = lay[q]; v = u - 6 - q_ * 1.05; s = (slice(y0 - 6, y0 + h), slice(x0 - 6, x0 + w)); g[s] = .22 * ss(0, 8, u) + .50 * ss(0, 2, v); hot[s] = ss(0, 1.5, v) * (1 - ss(3, 6, v))
        z = .69 + .05 * t; MT = np.float32([[z, 0, 960 - 1300 * z], [0, z, 560 - 750 * z]]); a = cv2.warpAffine(T * g, MT, (W, H), flags=cv2.INTER_AREA); hw = cv2.warpAffine(hot, MT, (W, H))[..., None]; a = (a * (1 + .5 * hw[..., 0]))[..., None]; f = np.zeros((H, W, 3), np.float32) + np.float32([.030, .022, .020]) * ss(0, 10, u); f = f + np.exp(-((xx - 960) / 800) ** 2 - ((yy - 420) / 420) ** 2)[..., None] * np.float32([.045, .034, .030]) * ss(0, 14, u); a = a * (ss(-10, 190, xx) * (1 - ss(1730, 1930, xx)) * ss(55, 150, yy))[..., None]; f = f + a * (np.float32([.78, .86, .90]) * (1 - hw) + np.float32([.22, .92, .74]) * hw)
        k = .40 * (1 + .12 * t); s = him.copy(); s[..., :3] *= s[..., 3:] * (.10 + .34 * ss(10, 50, u)); w_ = cv2.warpAffine(s, np.float32([[k, 0, 960 - 1010 * k], [0, k, 1040 - 1152 * k]]), (W, H), flags=cv2.INTER_AREA); f = f * (1 - np.clip(w_[..., 3:], 0, 1)) + w_[..., :3]
        top = 1040 - 1152 * k + 735 * k; f = black_sprite(f, rb, 960 + 150 * k / .40, top + 6, 74 * k / .40, .96); save("j", i, f * VIG * (u >= 0))
_y, _x = np.mgrid[0:1152, 0:2048].astype(np.float32); _g = lambda cx, cy, rx, ry: np.exp(-((_x - cx) / rx) ** 2 - ((_y - cy) / ry) ** 2); LIFE = [_g(900, 885, 150, 75), _g(1120, 870, 70, 70), _g(860, 330, 260, 300)]
def alive(im, i):  # typing is not only fingers: the hands travel over the keys, the other hand answers, the head nods along. in the 2048 art
    q = i // 2; hx = [0, 5, 9, 4, -3, -7, -2, 6, 10, 3, -5][q % 11]; hy = [0, -3, 1, -4, 0, -2, 2, -3][q % 8]; oy = [0, -6, 2, -4, 5, -5, 1][q % 7]; n = 2.2 * math.sin(i / 5.); m = 1.5 * math.sin(i / 8.); return cv2.remap(im, _x - LIFE[0] * hx - LIFE[2] * m, _y - LIFE[0] * hy - LIFE[1] * oy - LIFE[2] * n, cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)
def three():
    TY = [cv2.imread(f"{Z.A}/../s04_workshop/typing/pose_{q}.png").astype(np.float32) / 255 for q in range(7)]; KEY = [0, 2, 5, 1, 3, 0, 4, 2, 6, 5, 1, 0, 3, 4, 2, 5, 0, 6, 1, 3, 2, 0]  # one key, one finger, two frames each
    for i in range(LEN["k"]):  # three jump cuts, five hours. ends on the third mug
        s, u = divmod(i, 15) if i < 30 else (2, i - 30); z, cx, cy, py = ((1.05 + .02 * u / 14, 1024, 600, 540), (1.21 + .05 * u / 14, 905, 604, 560), (1.70 + .02 * u / 13, 1443, 810, 540))[s]; f = view(alive(TY[KEY[i // 2]], i), z, cx, cy, px=(960, py)); f = f * [1, .92, .82][s]
        if s == 0: f = roku(f, "sleep", 0 + i // 4 * 2 % 8, 330, 905, .30, False)
        save("k", i, dust(f, i, 0, 900, 100, 900, .4) * VIG)
    for i in range(LEN["l"]):  # rim of the mug, rim of the clock
        c = cv2.resize(clock(0, (10 + (5 + 5 / 60.) * ss(2, 18, i)) % 12), (900, 900), interpolation=cv2.INTER_AREA); c[..., :3] *= (c[..., 3:] > .5) * np.linspace(1.02, .62, 900, dtype=np.float32)[None, :, None] * np.float32([.86, .95, 1.02]); f = np.zeros((H, W, 3), np.float32) + np.float32([.060, .044, .040]); f = f + np.exp(-((xx - 250) / 800) ** 2 - ((yy - 900) / 700) ** 2)[..., None] * np.float32([.05, .10, .15]); f = M.put(f, c, (960, 545), 800 * (1 + .0035 * i), (0, 0, 0), .72, 30); save("l", i, dust(f, i, 0, 1500, k=.7) * VIG)
    nt = cv2.imread(RL + "notion_hd.png"); s_ = nt.shape[1] / 1100.; bot = np.nonzero((nt[:int(10960 * s_)].max(2) > 90).any(1))[0].max(); col = nt[:, int(170 * s_):int(930 * s_)]; vh = int(col.shape[1] * .42); end = bot + int(64 * s_); ease = lambda q: 1 - (1 - min(1, max(0, q) / 8.)) ** 3
    for i in range(LEN["m"]):  # the whole page flies past and stops dead on the last line
        y = int((end - vh) * ease(i)); v = (ease(i + 1) - ease(i)) * (end - vh); c = col[y:y + vh].astype(np.float32) / 255; c = cv2.blur(c, (1, int(np.clip(v * .3, 1, 35)))) if v > 5 else c; ly = int(bot - y - 32 * s_); base = c[-3:].mean((0, 1))
        if i < 13: c[max(0, ly):] = base
        elif i < 23: c[max(0, ly):, int(c.shape[1] * (.03 + .60 * (i - 12) / 10.)):] = base
        f = soft("typing", 14, .28, z=1.3); t = ss(8, 45, i); f = plane(f, np.clip(c * 1.15, 0, 1), (960, 545), 1640 * (1 + .05 * t), -.12, 0, 0, -1, 1.05, 3); g = ss(26, 38, i); f = f * (1 - .45 * g * (1 - ss(690, 790, yy))[..., None]); save("m", i, f * VIG)
    e = real("mine_embed"); whole = np.vstack([e[0:1052, 6:1646], e[2118:2215, 6:1646]]); room_card("n", "typing", 1.5, whole, 960, .16, "sleep", 46, cx=1300, cy=545, rx=440, rk=.72, lamp=1, bright=.30, white=1.22)
    nt = nt.astype(np.float32) / 255; a = nt[int(60 * s_):int(760 * s_), int(100 * s_):int(1000 * s_)]; b = np.clip(real("rlq") * 1.3 + .02, 0, 1)[60:1460, 60:1860]; a = cv2.resize(a, (1500, int(1500 * a.shape[0] / a.shape[1]))); b = cv2.resize(b, (1500, int(1500 * b.shape[0] / b.shape[1])), interpolation=cv2.INTER_AREA); h = min(a.shape[0], b.shape[0])
    for i in range(LEN["o"]):  # he walks the page over to the website
        sx = -150 + (i - 1) * 78; x = int(np.clip((sx + 92 - 250) / 1420, 0, 1) * 1500); m = np.vstack([a[:3].repeat(22, 0), a])[:h].copy(); m[:, :x] = b[:h, :x]
        if 4 < x < 1496: m[:, max(0, x - 3):x + 3] = np.float32([.24, .95, .60])
        z = 1.05 - .04 * i / 53.; f = soft("hoodie_b", 14, .26, z=1.4); f = plane(f, np.clip(m[:760] * 1.2, 0, 1), (960, 445), 1420 * z, .0, .02, 0, -1, 1, 0); f = roku(f, "push", i % 12, sx, 1002, .34); save("o", i, f * VIG)
    x = real("xiuyu_ss"); hd, p2 = x[8:62, 14:600], x[208:338, 14:600]; p = np.vstack([hd, np.zeros((8, 586, 3), np.float32) + x[70, 300], p2]); p = cv2.resize(p, None, fx=2.6, fy=2.6, interpolation=cv2.INTER_LANCZOS4); p = np.clip(cv2.addWeighted(p, 1.5, cv2.GaussianBlur(p, (0, 0), 2.3), -.5, 0) + .035, 0, 1); rb = M3.roku_back()
    for i in range(LEN["p"]):  # a monument. then it falls flat and becomes the floor
        u = i - 4; t = max(0, u) / 57.; fall = ss(47, 57, u); f = np.zeros((H, W, 3), np.float32) + np.float32([.030, .023, .021]); f = f + np.exp(-((xx - 960) / 900) ** 2 - ((yy - 520) / 520) ** 2)[..., None] * np.float32([.15, .125, .115]); f = plane(f, p, (960, 430 + 330 * fall), 1440 * (1 + .06 * t + .25 * fall), 0, .26 + 1.12 * fall, 0, -1, .95 * (1 - .75 * fall), 0); f = black_sprite(f, rb, 1420 + 8 * t, 985, 250, .97)
        if u > 4: [cv2.ellipse(f, (int(1420 + 8 * t + q), 985 - 4), (1, 1), 0, 0, 360, (.1, .5, .4), -1) for q in ()]
        save("p", i, f * VIG * (u >= 0))
def four():
    a = art("msa"); Y, X = np.mgrid[0:1152, 0:2048].astype(np.float32); lime = ((a[..., 1] > .45) & (a[..., 0] < .55 * a[..., 1])).astype(np.float32); lime = cv2.GaussianBlur(cv2.dilate(lime, np.ones((25, 25), np.uint8)), (0, 0), 9) * (Y > 612); cl = np.clip(cv2.GaussianBlur(((Y > 520) & (Y < 612)).astype(np.float32), (0, 0), 6) * cv2.GaussianBlur((a[..., 1] > .45).astype(np.float32), (0, 0), 5) * 1.6, 0, 1)[..., None]; floor = ss(606, 640, Y); grey = a.mean(2, keepdims=True) * np.float32([.42, .34, .32])
    for i in range(LEN["q"]):
        y = 1190 - 620 * ss(3, 28, i); seen = ss(y - 8, y + 30, Y); band = np.exp(-((Y - y) / 16) ** 2) * floor * (3 <= i <= 29); m = (lime * (1 - seen * (1 - .90 * ss(33, 42, i))))[..., None]; f = a * (1 - m) + grey * m; f = f + band[..., None] * np.float32([.30, .95, .78]) * .30 * (.3 + a.max(2, keepdims=True) * 2); f = f * (1 - .45 * ss(33, 42, i) * floor)[..., None]; f = f * (1 - cl) + a * (.35 + .75 * ss(28, 35, i)) * cl; g = view(f, 1.03 + .24 * ss(0, 57, i), 1024, 470, px=(960, 520)); hi = (1 - ss(60, 330, yy))[..., None]; lo = ss(700, 1000, yy)[..., None]; b = lens(g, 6); q = lo * ss(26, 40, i); save("q", i, (g * (1 - q) + b * q) * (1 - .45 * hi) * VIG)
    q = real("msa_embed")[0:948, 6:1646]; room_card("r", "msa", 1.6, q, 1010, -.17, "topk", 70, start=20, cx=600, cy=530, rx=1530, rk=.74, bright=.36, bxy=(1024, 900))
    for i in range(LEN["s"]): save("s", i, np.zeros((H, W, 3), np.float32))
    p = art("power"); ey = np.clip(((p[..., 1] > .62) & (p[..., 0] < .45 * p[..., 1])).astype(np.float32), 0, 1); ey = cv2.GaussianBlur(ey, (0, 0), 3)[..., None]
    for i in range(LEN["t"]):  # his eyes are the only light, then everything
        if i < 12: f = view(p * (.05 + ey * .95 * ss(1, 5, i)), 1.55, 1010, 420, px=(960, 500))
        else: u = i - 12; f = view(p * (1 + .14 * math.exp(-((u - 27) / 4.) ** 2) * ey), 1.10 - .0025 * u + .38 * math.exp(-u / 1.3), 1010, 600 - 130 * math.exp(-u / 1.3), px=(960 + 1.5 * math.sin(u * 2.1) * math.exp(-u / 14.), 560)); f = np.roll(f, {0: 5, 1: -3, 2: 2}.get(u, 0), 0)
        save("t", i, f * VIG * (1 - ss(48, 51, i)))
_t = importlib.util.spec_from_file_location("s3scene", Z.A + "/s3/scene.py"); M3 = importlib.util.module_from_spec(_t); _t.loader.exec_module(M3)
if __name__ == "__main__": [globals()[a]() for a in sys.argv[1:]]
