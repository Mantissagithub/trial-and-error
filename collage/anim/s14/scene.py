"""scene 14, december 31: sunrise, the last one.  python3 s14/scene.py a b ..   (RG=from:to for a part)
a a knot. b along the thread. c twenty three cards. d one guesses, one checks. e the wing. f gone. g the year. h everybody. i he smiles. j january. k the desk, again. l a breath. m enter. n it thinks. o they look at each other. p trial and"""
import importlib.util, json, os, sys
S14 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(S14); _s = importlib.util.spec_from_file_location("s13", A + "/s13/scene.py"); C = importlib.util.module_from_spec(_s); _s.loader.exec_module(C)
M, G, N, K, J, D, W, H, ss, xx, yy, VIG, math, np, cv2, cam, ez, fnt, TYPE, tex, lay, INKC, CREAM, Image, ImageDraw, V, VR, T, mix, body, hands, LIME, runner, out, shake, star, glint, paper, simple = [getattr(C, n) for n in "M G N K J D W H ss xx yy VIG math np cv2 cam ez fnt TYPE tex lay INKC CREAM Image ImageDraw V VR T mix body hands LIME runner out shake star glint paper simple".split()]
P = M.P = G.P = C.P = A + "/../s14_sunrise/"; C.R = R = S14 + "/raw"; LEN = dict(a=48, b=60, c=60, d=72, e=78, f=18, g=96, h=96, i=48, j=84, k=108, l=40, m=56, n=168, o=110, p=106); C.LEN = LEN; C.ORD = ORD = {k: f"{i + 1:02d}{k}" for i, k in enumerate(LEN)}
G.SRC.update({n: "s14" for n in "seen wave hang hush lol peek".split()}, spat="s9", cheer="s7", scribble="s9", back="s9", tells="s13", nope="s12", afraid="s13", hope="s9")
def frames(k): return range(*map(int, os.environ.get("RG", f"0:{LEN[k]}").split(":")))
C.frames = frames; IM = {}
def full(n): return M.full(n)
def mk(n, f): return IM.setdefault(n, f()) if n not in IM else IM[n]
def green(n):  # the sweatshirt keeps its colour, quietly
    def go(): q = cv2.cvtColor(full(n), cv2.COLOR_BGR2HSV); m = ((q[..., 0] > 95) & (q[..., 0] < 170) & (q[..., 1] > .38) & (q[..., 2] > .05) & (q[..., 2] < .62)).astype(np.float32); m[:int(m.shape[0] * .33)] = 0; m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3))); return np.dstack([cv2.GaussianBlur(cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((7, 7))), (0, 0), 1.4)] * 3)
    return mk("g" + n, go)
# ---- pages of his, photographed at 1.5
def pg(n): return mk("pg" + n, lambda: cv2.imread(P + "pages/" + n + ".png")[..., :3].astype(np.float32) / 255)
def crop15(n, x, y, w, h, marks=(), u=0., k=1.5, dark=True):
    a = pg(n)[int(k * y):int(k * (y + h)), int(k * x):int(k * (x + w))].copy(); a = np.clip((a - .03) * 1.45 + .055, 0, 1) if dark else a * np.float32([.86, .94, 1.]) * .95
    if u > 0: m = C.sweep(a.shape, [(k * (b[0] - x), k * (b[1] - y), k * b[2], k * b[3]) for b in marks], u); l = a.max(2, keepdims=True); a = a * (1 - m) + m * (np.clip(N.LIME * .62 * (1 - l) + l * .98, 0, 1) if dark else a * np.float32([.38, 1., .80]))
    cv2.rectangle(a, (0, 0), (a.shape[1] - 1, a.shape[0] - 1), (.20, .24, .28), 4); return np.dstack([a, np.ones(a.shape[:2], np.float32)]).astype(np.float32)
def hung(f, t, x, y, w, r, on, z=1.):  # a sheet that really hangs there: shadow, two pins, the light of the wall on it
    if on <= 0: return f
    h = w * t.shape[0] / t.shape[1]; f = f * (1 - .5 * on * np.exp(-((xx - x - 14) / (w * .505)) ** 14 - ((yy - y - 20) / (h * .55)) ** 10)[..., None]); g = (.80 + .30 * np.clip(1 - (np.arange(t.shape[1]) / t.shape[1]), 0, 1))[None, :, None].astype(np.float32); q = t.copy(); q[..., :3] = q[..., :3] * g * np.float32([.90, .97, 1.04]) + np.float32([.018, .022, .028]); f = lay(f, q * on, x, y, w, r, lit=1.); f = f.copy()
    for s_ in (-1, 1): cv2.circle(f, (int(x + s_ * w * .485), int(y - h * .40 + s_ * w * .485 * r)), 9, (.10, .14, .62), -1, cv2.LINE_AA); cv2.circle(f, (int(x + s_ * w * .485) - 3, int(y - h * .40 + s_ * w * .485 * r) - 3), 3, (.35, .42, .85), -1, cv2.LINE_AA)
    return f
def show(f, t, y, w, on): return lay(f, t * on, 960, y, w, lit=1.) if on > 0 else f
# ---- the wall. everything hangs where it will hang at the end, the camera only comes closer
IT = [('0%', 300, 512, 112, 0.007), ('@prl', 118, 452, 140, 0.015), ('free', 268, 372, 92, 0.018), ('@pr', 120, 290, 142, 0.027), ('proof', 262, 212, 90, 0.014), ('@dream', 420, 126, 146, 0.025), ('@cp', 420, 300, 140, -0.028), ('sorry', 424, 440, 84, -0.002), ('@spec', 622, 420, 172, 0.027), ('@alpha', 622, 284, 172, 0.009), ('@rl', 594, 120, 128, -0.03), ('@=rlq', 757, 99, 128, -0.02), ('@he', 763, 217, 128, 0.011), ('@ns', 751, 337, 128, -0.0), ('@mc', 745, 460, 128, -0.033), ('@m37', 900, 445, 128, -0.019), ('@kib', 904, 345, 128, -0.01), ('@=attn', 898, 218, 128, 0.039), ('@good', 896, 108, 128, -0.01), ('@k3', 1070, 103, 128, 0.015), ('@=kda', 1066, 225, 128, 0.032), ('@q0', 1068, 332, 128, -0.035), ('@shape', 1076, 454, 128, -0.024), ('@sao', 1076, 571, 128, 0.018), ('@=msa', 1074, 682, 128, -0.011), ('@lean', 1232, 679, 128, 0.021), ('@crn', 1215, 573, 128, 0.016), ('@=mla', 1234, 460, 128, 0.0), ('@llm', 1217, 332, 128, 0.002), ('@tl', 1224, 214, 128, 0.032), ('@=rope', 1224, 110, 128, -0.022), ('@jcat', 1376, 97, 128, -0.013), ('@cri', 1377, 221, 128, -0.01), ('@=mhc', 1389, 345, 128, -0.026), ('@mopd', 1380, 448, 128, 0.013), ('@kl', 1392, 565, 128, 0.021), ('@=mua', 1378, 677, 128, 0.021), ('@muon', 1537, 680, 128, -0.005), ('@energy', 1534, 568, 128, -0.004), ('@=mub', 1538, 456, 128, -0.017), ('@elo', 1531, 331, 128, -0.031), ('@=fab', 1540, 219, 128, 0.025), ('@ppo', 1540, 110, 128, 0.038), ('@=pc', 1688, 97, 128, -0.029), ('@=cpp', 1695, 223, 128, 0.02)]
MORE = [('by rfl', 1696, 345, 88, -0.07), ('8 × 2', 1703, 449, 88, 0.053), ('sorted', 1691, 577, 88, 0.036), ('primes', 1706, 687, 88, -0.045), ('by simp', 1864, 685, 88, -0.058), ('by ring', 1858, 570, 88, -0.004)]
MORE += [('2025', 112, 622, 116, -0.04), ('@=y_edge', 246, 632, 122, 0.004), ('@=y_nvfp', 390, 638, 122, -0.003), ('@=y_mab', 110, 718, 122, 0.011), ('@=y_bpe', 257, 728, 122, -0.024), ('@=y_alpha', 388, 728, 122, 0.05), ('@=y_muon', 108, 819, 122, 0.034), ('@=y_pccl', 250, 823, 122, 0.014), ('@=y_dsm', 387, 826, 122, 0.013), ('@=y_mcts', 114, 913, 122, -0.011), ('@=y_frugal', 243, 923, 132, 0.028)]  # the year before
MORE += [('@+scribe', 124, 128, 142, -0.03)]  # the other merged one, over the bend one
NEXT = [('2027', 1740, 800, 124, 0.035), ('@+slime', 1566, 806, 160, -0.022), ('@+flash', 1388, 800, 160, 0.02), ('@+kittens', 1392, 914, 160, -0.03), ('@+puffer', 1568, 918, 160, 0.016), ('@+slowrun', 1744, 912, 160, -0.02)]  # still open. they go along
MORE += NEXT
def tail():  # the thread goes on from the last page, past the new year, and nobody has tied it yet
    a = [(1695, 185), (1762, 262), (1784, 400), (1782, 560), (1778, 690)] + [(x, y - (.27 if n[0] != "@" or n[1] == "+" else .30) * w) for n, x, y, w, _ in NEXT] + [(1836, 900), (1858, 948), (1842, 976), (1866, 990)]
    def go():
        P_ = np.float32([a[0]] + a + [a[-1]]); o = []
        for k in range(1, len(P_) - 2): v = np.linspace(0, 1, 40, endpoint=False)[:, None]; p0, p1, p2, p3 = P_[k - 1:k + 3]; o.append(.5 * (2 * p1 + (p2 - p0) * v + (2 * p0 - 5 * p1 + 4 * p2 - p3) * v ** 2 + (3 * p1 - p0 - 3 * p2 + p3) * v ** 3))
        return np.concatenate(o)
    return mk("tail", go)
def y25(s="2025"):
    im = Image.new("RGBA", (420, 230), CREAM); d = ImageDraw.Draw(im); d.text((210, 118), s, font=fnt(190), fill=INKC, anchor="mm"); d.rectangle((0, 0, 419, 229), outline=(24, 20, 26, 255), width=8); return tex(im)
def tx(n):
    if n in ("2025", "2027"): return mk("y" + n, lambda: y25(n))
    if n[0] != "@": return paper(n)
    def go():
        k = n[1:]
        if k == "spec": a = pg("research")[int(1.5 * 218):int(1.5 * 490), int(1.5 * 84):int(1.5 * 1014)]
        elif k == "alpha": a = pg("research")[int(1.5 * 518):int(1.5 * 790), int(1.5 * 84):int(1.5 * 1014)]
        elif k == "pr": a = cv2.imread(A + "/../s11_titan/pages/pr.png")[340:1500, 40:2160].astype(np.float32) / 255
        elif k[0] == "+": a = cv2.imread(A + "/../fix2/pages/pr_" + k[1:] + ".png")[370:1620, 40:2160, :3].astype(np.float32) / 255
        elif k[0] == "=": a = cv2.imread(A + "/../fix2/pages/" + k[1:] + ".png")[0 if k == "=y_frugal" else 60:, :, :3].astype(np.float32) / 255; a = a * np.float32([.70, .74, .78]) + np.float32([.15, .175, .20]) if k[:3] == "=y_" else a; a[620:] = a[620:] * .0 + a[600:601] if k == "=mub" else a[620:]; c_ = {"=kda": .76, "=msa": .76, "=mla": .73, "=pc": .88}.get(k, 1.); a = a.copy(); a[int(c_ * len(a)):] = a[4:5, 4:5]
        else: a = pg(k)[60:]
        a = a.copy() if k == "ns" else np.clip((a - .03) * 1.45 + .055, 0, 1); a = a * (.92 if k == "ns" else 1); cv2.rectangle(a, (0, 0), (a.shape[1] - 1, a.shape[0] - 1), (.30, .34, .38), 8); return np.dstack([a, np.ones(a.shape[:2], np.float32)]).astype(np.float32)
    return mk("tx" + n, go)
MIP = {}
def put(f, n, x, y, w, rot=0., lit=.93, a=1.):  # small versions are made properly, so nothing flickers
    if w < 3 or not (-w < x < W + w and -w < y < H + w): return f
    t = tx(n); q = min(t.shape[1], max(16, int(math.ceil(w / 24.) * 24))); k = (n, q)
    if MIP.get(n, (0,))[0] != q: MIP[n] = (q, cv2.resize(t, (q, max(8, int(q * t.shape[0] / t.shape[1]))), interpolation=cv2.INTER_AREA).astype(np.float32) / 255)
    m = MIP[n][1]; h = w * m.shape[0] / m.shape[1]; r = .55 * math.hypot(w, h) + 6; x0, x1, y0, y1 = int(max(0, x - r)), int(min(W, x + r + 14)), int(max(0, y - r)), int(min(H, y + r + 14))
    if x1 <= x0 or y1 <= y0: return f
    c, s = math.cos(rot) * w / q, math.sin(rot) * w / q; M_ = np.float32([[c, -s, 0], [s, c, 0]]); M_[0, 2] = x - x0 - M_[0, 0] * q / 2 - M_[0, 1] * m.shape[0] / 2; M_[1, 2] = y - y0 - M_[1, 0] * q / 2 - M_[1, 1] * m.shape[0] / 2; u = cv2.warpAffine(m, M_, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR); d = max(1.5, w * .035); Ms = M_.copy(); Ms[:, 2] += (d, d * 1.2); sh = cv2.GaussianBlur(cv2.warpAffine(m[..., 3], Ms, (x1 - x0, y1 - y0)), (0, 0), max(.6, w * .02))[..., None]
    b = f[y0:y1, x0:x1] * (1 - .42 * sh * a); f[y0:y1, x0:x1] = b * (1 - u[..., 3:] * a) + u[..., :3] * lit * a; return f
def pins(): return [(x, y - (.27 if n[0] != "@" else .30) * w) for n, x, y, w, _ in IT]
def thread():
    def go(): q = M.N.spline(pins(), 900) if hasattr(M.N, "spline") else np.float32(pins()); return np.float32(q)
    return mk("thr", go)
def dirblur(f, dx, dy):
    L = math.hypot(dx, dy)
    if L < 5: return f
    L = min(110, L); n = int(L) | 1; k = np.zeros((n, n), np.float32); a = math.atan2(dy, dx); c = n // 2; cv2.line(k, (int(round(c - c * math.cos(a))), int(round(c - c * math.sin(a)))), (int(round(c + c * math.cos(a))), int(round(c + c * math.sin(a)))), 1.); return cv2.filter2D(f, -1, k / k.sum())
def court(f, z, t):  # every night: his racket against the wall, a shuttlecock on the floor
    a = mk("court", lambda: (lambda q: np.dstack([q[..., :3] * q[..., 3:], q[..., 3:]]))(cv2.imread(A + "/../s14_court/props.png", -1).astype(np.float32) / 255))
    for x0, x1, ax, ay, x, y, s, r in ((460, 960, 530, 1143, 985, 1013, .205, .02), (1120, 1800, 1250, 984, 1088, 1012, .072, 0.)):
        k = s * z; q = max(k, .02); b = cv2.resize(a[:, x0:x1], None, fx=q, fy=q, interpolation=cv2.INTER_AREA if q < 1 else cv2.INTER_LINEAR); X, Y = t(x, y)
        if not (-900 < X < W + 900 and -400 < Y < H + 1600): continue
        c, n = math.cos(r), math.sin(r); px, py = (ax - x0) * q, ay * q; go = lambda im, X, Y: cv2.warpAffine(im, np.float32([[c, -n, X - c * px + n * py], [n, c, Y - n * px - c * py]]), (W, H), flags=cv2.INTER_LINEAR)
        sh = cv2.GaussianBlur(go(b[..., 3], X + 9 * z, Y + 3 * z), (0, 0), 2.4 * z); f = f * (1 - .42 * sh[..., None]); f = f * (1 - .5 * np.exp(-((xx - X - 6 * z) / (17 * z)) ** 2 - ((yy - Y) / (3.5 * z)) ** 2))[..., None]
        u = go(b, X, Y); f = f * (1 - u[..., 3:]) + u[..., :3] * np.float32([.98, .95, .93])
    return f.astype(np.float32)
def world(z, cx, cy, u=1., more=1., sun=0., head=True, on=1., nights=False):
    f = VR(full("wide"), z, cx, cy) if z < 1.5 else cv2.GaussianBlur(VR(full("wide"), z, cx, cy), (0, 0), min(6, z * .8)); t = T(z, cx, cy); f = f.astype(np.float32)
    f = court(f, z, t) if nights else f
    q = thread(); k = max(2, int(len(q) * u)); p = np.float32([t(*v) for v in q[:k]]); keep = (np.abs(p[:, 0] - 960) < 6000) & (np.abs(p[:, 1] - 540) < 6000); th = max(1.6, 1.5 * z ** .72)
    if keep.any():
        g = np.zeros_like(f); i0 = np.nonzero(keep)[0]; seg = p[i0[0]:i0[-1] + 1]; cv2.polylines(f, [((seg + (th * .8, th * 1.1)) * 8).astype(np.int32)], False, (.10, .08, .09), int(th + 1), cv2.LINE_AA, 3); cv2.polylines(g, [(seg * 8).astype(np.int32)], False, (.20, .95, .70), int(max(1, round(th))), cv2.LINE_AA, 3); m = g.max(2, keepdims=True); f = f * (1 - np.clip(m * 1.1, 0, 1)) + g + cv2.GaussianBlur(g, (0, 0), 5 + th) * .5
        if head and u < 1: f = f + np.exp(-((xx - p[-1][0]) ** 2 + (yy - p[-1][1]) ** 2) / (16 + 6 * z) ** 2)[..., None] * np.float32([.3, 1., .8])
    if more > 0 and on > 0:
        q = tail(); g = np.zeros_like(f)
        for q in (q[:max(2, int(len(q) * on))], [(124, 90), (113, 170), (112, 215), (120, 248)]): p = np.float32([t(*v) for v in q]); cv2.polylines(f, [((p + (th * .8, th * 1.1)) * 8).astype(np.int32)], False, (.10, .08, .09), int(th + 1), cv2.LINE_AA, 3); cv2.polylines(g, [(p * 8).astype(np.int32)], False, (.20, .95, .70), int(max(1, round(th))), cv2.LINE_AA, 3)
        m = g.max(2, keepdims=True); f = f * (1 - np.clip(m * 1.1, 0, 1)) + g + cv2.GaussianBlur(g, (0, 0), 5 + th) * .5
    for n, x, y, w, r in IT + (MORE if more > 0 else []): f = put(f, n, *t(x, y), w * z, r, a=more if (n, x, y, w, r) in MORE else 1.)
    for n, x, y, w, _ in IT + (MORE if more > .5 else []): X, Y = t(x, y - (.27 if n[0] != "@" or n[1] == "+" else .30) * w); 0 < X < W and 0 < Y < H and cv2.circle(f, (int(X * 8), int(Y * 8)), int(max(1.4, 1.7 * z ** .8) * 8), (.12, .16, .66), -1, cv2.LINE_AA, 3)
    X, Y = t(341, 482); return star(f, X, Y, 14 * z) if -200 < X < W + 200 and -200 < Y < H + 200 else f
def fly(Kf, i):  # keys (frame, x, y, z). returns place and speed on the screen
    def at(j):
        k = max(n for n in range(len(Kf) - 1) if Kf[n][0] <= j or n == 0); a, b = Kf[k], Kf[k + 1]; u = ez((j - a[0]) / (b[0] - a[0])); z = math.exp(mix(math.log(a[3]), math.log(b[3]), u)); return mix(a[1], b[1], u), mix(a[2], b[2], u), z
    x, y, z = at(i); x1, y1, _ = at(i + 1); x0, y0, _ = at(i - 1); return x, y, z, (x1 - x0) * z * .30, (y1 - y0) * z * .30
def a_():  # one knot, and the year hangs together
    b = full("knot"); h, w = b.shape[:2]; hs = cv2.cvtColor(b, cv2.COLOR_BGR2HSV); pm = ((hs[..., 1] < .40) & (hs[..., 2] > .30)).astype(np.float32); pm[:int(.35 * h)] = 0; pm = cv2.GaussianBlur(cv2.morphologyEx(pm, cv2.MORPH_CLOSE, np.ones((9, 9))), (0, 0), 1.5); im = Image.new("L", (w, h), 0); ImageDraw.Draw(im).text((w * .495, h * .72), "0%", font=fnt(int(h * .42)), fill=255, anchor="mm"); t = np.asarray(im).astype(np.float32) / 255 * pm; b = b * (1 - .84 * t[..., None])
    for i in frames("a"):
        z = 1.05 + .06 * i / 48.; f = VR(b.astype(np.float32), z, 960, 520); q = ss(8, 20, i); X, Y = T(z, 960, 520)(1500, 470); sh = cv2.GaussianBlur(f, (0, 0), 7) if q < 1 else f; f = f * q + sh * (1 - q); s_ = star(f, X, Y, 78); f = s_ * (1 - q * .85) + cv2.GaussianBlur(s_, (0, 0), 6) * q * .85 if q > 0 else s_; f = np.where((np.hypot(xx - X, yy - Y) < 130)[..., None], f, VR(b.astype(np.float32), z, 960, 520) * q + sh * (1 - q)) if q > 0 else f; f = glint(f, X, Y - 50, 60, .8 * math.exp(-((i - 6) / 3.) ** 2)); u = (i - 26) / 10.
        if u > 0: x0, y0 = T(z, 960, 520)(975, 392); x1, y1 = T(z, 960, 520)(1920, 284); px = x0 + (x1 - x0) * u; f = f + np.exp(-((xx - px) / 170) ** 2 - ((yy - (y0 + (y1 - y0) * (xx - x0) / (x1 - x0))) / 13) ** 2)[..., None] * np.float32([.3, 1.2, .9]) * (xx > x0 - 20)[..., None]
        w_ = 1 - ss(0, 10, i); f = f * (1 - w_) + np.float32([.60, .84, .98]) * w_; out("a", i, shake(f, i - 26, 7), d=.6)
FLY = [(0, 302, 508, 7.8), (6, 298, 504, 7.6), (15, 118, 452, 9.6), (25, 119, 449, 9.8), (31, 266, 372, 7.8), (37, 121, 290, 9.6), (45, 122, 288, 9.8), (50, 262, 214, 7.2), (55, 420, 126, 9.4), (64, 421, 124, 9.6)]
def b_():
    for i in frames("b"): x, y, z, dx, dy = fly(FLY, i); f = world(z, x, y, float(np.interp(i, [0, 14, 30, 36, 49, 54, 60], [.0, .05, .10, .13, .175, .21, .23])), 0.); out("b", i, dirblur(f, dx, dy), d=.3)
def f_():
    for i in frames("f"): x, y, z, dx, dy = fly([(0, 622, 284, 7.4), (4, 680, 250, 6.), (17, 1840, 330, 3.6), (20, 2050, 340, 3.4)], i); f = dirblur(world(z, x, y, .40 + .02 * i, 0.), dx * 1.3, dy * 1.3); w = ss(8, 18, i); out("f", i, f * (1 - w) + np.float32([.60, .84, .98]) * w, d=0)
def clock(f, x, y, r, a, smear):
    c = mk("clock", lambda: C.cutout(A + "/../s01_cold_open/final/3_clock") if False else (lambda q: (q.__setitem__((..., slice(0, 3)), q[..., :3] * q[..., 3:]), q)[1])(cv2.imread(A + "/../s01_cold_open/final/3_clock.png", -1).astype(np.float32) / 255)); f = D.over(f, D.warp(c, r / 430., 1020, 578, x, y)); g = f.copy()
    for L, w, sp, n in ((.80, 9, 1., 9), (.52, 13, 1 / 12., 1)):
        for k in range(n): t = a * sp - k * smear * .11; o = g.copy(); cv2.line(o, (int(x), int(y)), (int(x + r * L * math.sin(t)), int(y - r * L * math.cos(t))), (.06, .05, .07), max(2, int(w * r / 120.)), cv2.LINE_AA); al = 1. if n == 1 else (1 - k / n) * .55; g = g * (1 - al) + o * al
    return g
def dim(z=1.6, cx=1380, cy=560, l=.42): return cv2.GaussianBlur(VR(full("wide"), z, cx, cy), (0, 0), 5) * l
def table(f, x0, x1, y, h=70): f = f.copy(); [(cv2.rectangle(f, a, b, c, -1), cv2.rectangle(f, a, b, (.03, .03, .04), 5)) for a, b, c in (((x0 + 26, y + h), (x0 + 70, 1080), (.10, .17, .26)), ((x1 - 70, y + h), (x1 - 26, 1080), (.10, .17, .26)), ((x0, y), (x1, y + h), (.16, .27, .42)))]; cv2.rectangle(f, (x0 + 4, y + 4), (x1 - 4, y + 18), (.26, .42, .62), -1); return f
def c_():  # wrong answer on test 2. again. again
    rng = np.random.default_rng(9); PR = rng.uniform(0, 1, (23, 5))
    for i in frames("c"):
        f = dim(); f = f + np.exp(-((xx - 960) / 520) ** 2 - ((yy - 520) / 420) ** 2)[..., None] * np.float32([.04, .11, .19]); f = clock(f, 960, 226, 128, i * .55, ss(4, 16, i)); hit = i - 47
        def cards(front):
            nonlocal f
            for n in range(22):
                a, b, c, e, g = PR[n]; near = n % 3 == 0
                if near != front: continue
                u = (i - 3 - 1.75 * n) / (9 if near else 14.)
                if 0 < u < 1: w = 620 if near else 260 + 150 * b; f = put(f, "#%02d" % n, 2250 - 2700 * u, (250 + 560 * c if near else 150 + 520 * c) - 120 * math.sin(math.pi * u), w, -.5 + 1.1 * u + .2 * e, .95)
        cards(False); an, g = ("scribble", (i * 2) % 24) if hit < 0 else ("spat", min(38, 5 + hit * 2)); f = runner(f, an, g, 960, 1000, .62, L0=(.80, .98, 1.12), L1=(.44, .44, .50)); f = table(f, 660, 1260, 836, 96); f = put(f, "#22", 1010, 826, 210, .04, .9) if hit < 0 else f; cards(True)
        if -7 <= hit < 0: u = (hit + 8) / 8.; f = put(f, "#20", mix(2150, 985, u), mix(180, 600, u), 330, 2.2 * (1 - u), .97)
        elif hit >= 0: f = put(f, "#20", 985 + 3 * hit, 610 + (0 if hit < 5 else 4.2 * (hit - 5) ** 2), 330, .10 + .03 * hit, .97)
        f = hung(f, crop15("cp", 20, 82, 500, 62, [(443, 116, 62, 17)], ss(14, 24, i)), 960, 886, 500, 0, 1.); out("c", i, shake(f, hit, 14), d=.4)
_tx = tx
def tx(n):
    if n[0] == "#": return mk("tx" + n, lambda: (lambda a: (cv2.rectangle(a, (0, 0), (a.shape[1] - 1, a.shape[0] - 1), (.34, .38, .42), 9), np.dstack([a, np.ones(a.shape[:2], np.float32)]).astype(np.float32))[1])(np.clip((pg("cf" + n[1:])[140:620, 60:1010].copy() - .03) * 1.5 + .075, 0, 1).copy()))
    return _tx(n)
def tok(s, ok=0): im = Image.new("RGBA", (300, 150), CREAM if ok >= 0 else (70, 64, 74, 255)); d = ImageDraw.Draw(im); d.text((150, 78), s, font=TYPE(84), fill=INKC, anchor="mm"); d.rectangle((0, 0, 299, 149), outline=(24, 20, 26, 255) if ok <= 0 else (110, 196, 30, 255), width=6 if ok <= 0 else 14); return tex(im)
WD = [("the", 6), ("cat", 9), ("sat", 12), ("in", 15)]; CK = [27, 32, 37, 43]
def d_():  # quick guess, slow check. together they are faster
    for i in frames("d"):
        sx = 760 * (ss(18, 22, i) - ss(45, 48, i) + ss(50, 53, i) * .5); prev = 760 * (ss(18, 22, i - 1) - ss(45, 48, i - 1) + ss(50, 53, i - 1) * .5); f = dim(1.6, 1380 + .12 * sx, 560); f = f + np.exp(-((xx - 960) / 700) ** 2 - ((yy - 560) / 420) ** 2)[..., None] * np.float32([.04, .10, .17]); X = lambda x: x - sx; f = table(f, int(X(120)), int(X(2560)), 850)
        an, g = ("scribble", (i * 2) % 24) if i < 45 else ("nope", min(30, 3 + (i - 46))) if i >= 47 else ("scribble", 0); f = runner(f, an, g, X(420), 852, .46, L0=(.86, 1.02, 1.15), L1=(.46, .46, .52)); bg, gg = ("tells", (i // 2 * 2) % 24); f = runner(f, bg, gg, X(2140), 852, .92, L0=(.80, .95, 1.10), L1=(.42, .42, .48))
        for n, (w, t0) in enumerate(WD):
            if i < t0: continue
            p = min(1, (i - t0) / 5.); x = mix(560, 800 + 270 * n, ez(p)); y = 775 - 190 * math.sin(math.pi * p) * (p < 1); ok = 1 if i >= CK[n] and n < 3 else 0
            if n == 3 and i >= CK[3]: v = i - CK[3]; f = lay(f, tok(w), X(x) - 95 * v, y - 60 * v + 3.4 * v * v, 230, -.45 * v, lit=.95); f = lay(f, tok("on", 1), X(x), y, 230 * (1 + .25 * max(0, 1 - (v - 3) / 3.)), .02, lit=.97) if v >= 3 else f
            else: f = lay(f, tok(w, ok), X(x), y, 230 * (1 + .12 * math.exp(-max(0, i - CK[n]) / 1.6) * (i >= CK[n])), .02 * math.sin(n * 2.), lit=.96)
        f = dirblur(f.astype(np.float32), (sx - prev) * .8, 0); f = hung(f, crop15("research", 84, 220, 934, 206, [(935, 231, 72, 19), (884, 259, 128, 18)], ss(56, 65, i)), 800, 300 - 420 * (1 - ez((i - 49) / 5.)), 1130, .012 * math.cos((i - 49) * .7) * math.exp(-max(0, i - 54) / 6.) - .006, 1. if i >= 49 else 0.); out("d", i, shake(f, i - 48, 9), d=.3)
PL = (460, 2350, 1254, 140)
def board(f, t, sq, i):  # a hoarding beside the track. it stands there, it is lit from the window, the car goes past it
    Q = np.float32([[962, 92], [1884, 62], [1884, 330], [962, 312]]); c = Q.mean(0); Q = np.float32([[x, c[1] + (y - c[1]) * max(.02, sq)] for x, y in Q]); f = f.copy(); wood = (.09, .13, .19)
    for x, y0 in ((1050, 312), (1780, 326)): cv2.rectangle(f, (x - 11, y0 - 40), (x + 11, 452 + int((x - 900) * .012)), wood, -1); cv2.rectangle(f, (x - 11, y0 - 40), (x + 11, 452 + int((x - 900) * .012)), (.03, .03, .04), 4, cv2.LINE_AA)
    g = Q + np.float32([[-13, -13], [13, -13], [13, 13], [-13, 13]]); cv2.fillPoly(f, [(g * 8).astype(np.int32)], (.13, .19, .27), cv2.LINE_AA, 3); cv2.polylines(f, [(g * 8).astype(np.int32)], True, (.03, .03, .04), 5, cv2.LINE_AA, 3); h, w = t.shape[:2]; m = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), Q); u = cv2.warpPerspective(t[..., :3], m, (W, H), flags=cv2.INTER_AREA); a = cv2.warpPerspective(np.ones((h, w), np.float32), m, (W, H))[..., None]; l = (1.06 - .30 * np.clip((xx - 900) / 960, 0, 1))[..., None] * (1 - .22 * np.exp(-((xx - 1330 - .2 * yy) / 22) ** 2) - .22 * np.exp(-((xx - 1640 - .2 * yy) / 22) ** 2))[..., None]; return (f * (1 - a) + u * l * np.float32([.90, .97, 1.03]) * a).astype(np.float32)
def e_():  # the third one holds
    a = cv2.imread(P + "pages/paper-01.png").astype(np.float32) / 255; a = a[2355:2492, 655:1908] * np.float32([.80, .90, .97])
    for i in frames("e"):
        f = cv2.imread(f"{A}/car/fin/{min(i, 101):03d}.png").astype(np.float32) / 255
        if i < 48: m = C.sweep(a.shape, [(411, 45, 817, 40), (25, 91, 408, 40)], ss(12, 34, i)); t = a * (1 - m) + m * a * np.float32([.42, 1.05, .84]); t = cv2.resize(cv2.copyMakeBorder(t.astype(np.float32), 75, 75, 0, 0, cv2.BORDER_CONSTANT, value=(.80, .90, .97)), (1253, 300))
        else: t = simple(np.float32(crop15("research", 84, 522, 934, 214, [(876, 531, 136, 20), (502, 662, 270, 21)], ss(54, 66, i))[..., :3] * 1.35))
        f = board(f, t, abs(math.cos(math.pi * ez((i - 45) / 6.))), i); f[:60] = 0; cv2.imwrite(f"{R}/{ORD['e']}_{i:03d}.png", (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
# ---- the year
def man():  # him, cut out of the wide drawing
    def go():
        a = cv2.resize((full("wide") * 255).astype(np.uint8), (W, H), interpolation=cv2.INTER_AREA); m = np.zeros((H, W), np.uint8); cv2.grabCut(a, m, (572, 540, 240, 534), np.zeros((1, 65)), np.zeros((1, 65)), 5, cv2.GC_INIT_WITH_RECT); m = ((m == 1) | (m == 3)).astype(np.uint8); m = cv2.morphologyEx(cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5))), cv2.MORPH_CLOSE, np.ones((15, 15))); n, l, st, _ = cv2.connectedComponentsWithStats(m); k = 1 + int(np.argmax(st[1:, 4])); return cv2.GaussianBlur((l == k).astype(np.float32), (0, 0), 1.)
    return mk("man", go)
RKX, RKY, RKK = 505, 1046, .165
def badges(z, cx, cy):  # "open" stays green
    L = np.zeros((H, W, 3), np.float32); t = T(z, cx, cy)
    for n, x, y, w, r in NEXT[1:]:
        a = tx(n); q = (a[:300, :210, 1] > a[:300, :210, 2] + .2) & (a[:300, :210, 1] > a[:300, :210, 0] + .2); e = np.zeros(a.shape[:2], np.float32); e[:300, :210] = cv2.dilate(q.astype(np.uint8), np.ones((15, 15))); X, Y = t(x, y); k = w * z / a.shape[1]; c, s = k * math.cos(r), k * math.sin(r); M_ = np.float32([[c, -s, 0], [s, c, 0]]); M_[0, 2] = X - c * a.shape[1] / 2 + s * a.shape[0] / 2; M_[1, 2] = Y - s * a.shape[1] / 2 - c * a.shape[0] / 2; e = cv2.GaussianBlur(e, (0, 0), .5 / k); L = np.maximum(L, cv2.warpAffine(e, M_, (W, H))[..., None])
    return L
def sheets(z, cx, cy, more=1.):  # where the dark pages are
    L = np.zeros((H, W), np.float32); t = T(z, cx, cy)
    for n, x, y, w, r in IT + (MORE if more > 0 else []):
        if n[0] == "@" and n != "@ns": X, Y = t(x, y); a = tx(n); w2, h2 = w * z / 2, w * z * a.shape[0] / a.shape[1] / 2; c, q = math.cos(r), math.sin(r); cv2.fillPoly(L, [(np.float32([(X + u * w2 * c - v * h2 * q, Y + u * w2 * q + v * h2 * c) for u, v in ((-1, -1), (1, -1), (1, 1), (-1, 1))]) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3)
    return L[..., None]
def sun(f, u, z, cx, cy, pages=1):  # light that comes over the wall from the left
    X = (xx - W / 2) / z + cx; Y = (yy - H / 2) / z + cy; e = 1 / (1 + np.exp(np.clip((X + .4 * Y - (-200 + 2900 * u)) / 130., -30, 30))); return f * (.62 + .80 * e[..., None] * np.float32([.88, 1.04, 1.18])) + e[..., None] * (np.float32([.0, .012, .022]) + (sheets(z, cx, cy) if pages else 0) * np.float32([.095, .110, .125]))
def g_():  # look what it became
    for i in frames("g"):
        u = ez(i / 82.) ** .8; z = math.exp(mix(math.log(9.), math.log(1.0), u)); cx, cy = mix(314, 960, u ** 1.6), mix(498, 540, u ** 1.6); f = world(z, cx, cy, 1., 1., head=False, on=ss(52, 90, i), nights=True); t = T(z, cx, cy); f = sun(f, ez((i - 14) / 74.), z, cx, cy); f = runner(f, "seen", 0, *t(RKX, RKY), RKK * z, L0=(1.0, 1.05, 1.12), L1=(.6, .58, .62)); w = 1 - ss(0, 8, i); out("g", i, f * (1 - w) + np.float32([.60, .84, .98]) * w, m=badges(z, cx, cy), hair=1.1, d=.4)
def sil(n):
    def go(): a = cv2.imread(P + n + ".png", -1)[..., 3].astype(np.float32) / 255; return cv2.morphologyEx(a, cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (17, 17)))
    return mk("sil" + n, go)
def cast(s, x, y, h, a, rot=0., blur=4.): k = h / 1040.; M_ = np.float32([[k * math.cos(rot), -k * math.sin(rot), 0], [k * math.sin(rot), k * math.cos(rot), 0]]); ax, ay = 1024, 1083; M_[0, 2] = x - M_[0, 0] * ax - M_[0, 1] * ay; M_[1, 2] = y - M_[1, 0] * ax - M_[1, 1] * ay; return cv2.GaussianBlur(cv2.warpAffine(s, M_, (W, H), flags=cv2.INTER_AREA), (0, 0), blur) * a
def h_():  # nobody in the room. everybody on the wall
    base = sun(world(1., 960, 540, head=False, nights=True), 1., 1., 960, 540); gb = badges(1., 960, 540); mn = man()[..., None]; tm = sil("sil_team"); n, l = cv2.connectedComponents((tm > .5).astype(np.uint8)); cs = [(np.nonzero(l == k)[1].mean(), k) for k in range(1, n) if (l == k).sum() > 20000]; co = sorted(cs)[2][1]; coach = tm * cv2.dilate((l == co).astype(np.uint8), np.ones((5, 5))); rest = tm - coach; cxm = np.nonzero(l == co)[1].mean()
    for i in frames("h"):
        br = 1 + .010 * math.sin(i * .16); S_ = np.zeros((H, W), np.float32); on = lambda a: ss(a, a + 18, i); w8 = math.sin((i - 78) * .8) * .07 * ss(76, 80, i)
        for q in (cast(sil("sil_two"), 1010, 1000, 940 * br, .34 * on(26), blur=9), cast(sil("sil_giant"), 1690, 985, 610 * br, .50 * on(18), blur=6), cast(sil("sil_masters"), 300, 975, 400 * br, .66 * on(8), blur=3.), cast(rest, 1230, 975, 430 * br, .70 * on(34), blur=2.6), cast(coach, 1230, 975, 430 * br, .70 * on(34), w8, 2.6)): S_ = np.maximum(S_, q)
        S_ = S_ * (1 - mn[..., 0]) * np.clip((985 - yy) / 14, 0, 1); f = base * (1 - S_[..., None] * np.float32([.80, .88, .92])); f = runner(f, *(("seen", i) if i < 72 else ("wave", (i - 72) % 24)), RKX, RKY, RKK, L0=(1.0, 1.05, 1.12), L1=(.6, .58, .62)); z = 1. + .10 * ez(i / 96.); out("h", i, cam(f.astype(np.float32), z, 700, 1000), m=cam(gb, z, 700, 1000), hair=1.1, d=.5)
def painty(f):
    a = (np.clip(f, 0, 1) * 255).astype(np.uint8)
    for _ in range(3): a = cv2.bilateralFilter(a, 9, 38, 9)
    g = np.random.default_rng(3).normal(0, 1, (H, W)).astype(np.float32); st = np.zeros((25, 25), np.float32); cv2.line(st, (2, 20), (22, 4), 1.); g = cv2.filter2D(cv2.GaussianBlur(g, (0, 0), 1.2), -1, st / st.sum()); g = g / g.std(); a = a.astype(np.float32) / 255; q = cv2.remap(a, xx + g * 1.1, yy + g * .8, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT); return np.clip(q * (1 + .06 * g[..., None]), 0, 1)
def i_():  # he does not turn round. he knows
    pt = None
    for i in frames("i"):
        z = 1.04 + .05 * min(i, 26) / 26. + .008 * max(0, i - 26) / 22.; f = VR(full("smile"), z, 930, 535); f = f + np.exp(-((xx - 560) / 520) ** 2 - ((yy - 420) / 460) ** 2)[..., None] * np.float32([.02, .07, .11]) * ss(4, 26, i); u = ss(26, 31, i)
        if u > 0: f = f * (1 - u) + painty(VR(full("smile"), 1.09, 930, 535) + np.exp(-((xx - 560) / 520) ** 2 - ((yy - 420) / 460) ** 2)[..., None] * np.float32([.02, .07, .11])) * u; f = cam(f.astype(np.float32), 1 + .012 * max(0, i - 31) / 17., 700, 480)
        out("i", i, f, d=.5 * (1 - u))
# ---- the new page
def cal(m, y, ring=0):
    import calendar
    im = Image.new("RGBA", (640, 700), (228, 220, 203, 255)); d = ImageDraw.Draw(im); I = lambda w, z: J.ImageFont.truetype(f"/usr/share/fonts/opentype/inter/Inter-{w}.otf", z); d.rectangle((0, 0, 640, 150), fill=(104, 74, 70, 255)); d.text((320, 76), f"{calendar.month_name[m].lower()} {y}", font=fnt(92), fill=(238, 230, 214, 255), anchor="mm"); None
    for r, wk in enumerate(calendar.monthcalendar(y, m)):
        for c, q in enumerate(wk): q and d.text((62 + 86 * c, 216 + 82 * r), str(q), font=I("Medium", 40), fill=(44, 38, 44, 255), anchor="mm")
        for c, q in enumerate(wk): q and q == ring and d.ellipse((62 + 86 * c - 36, 216 + 82 * r - 34, 62 + 86 * c + 36, 216 + 82 * r + 34), outline=(150, 60, 50, 255), width=6)
    d.rectangle((0, 0, 639, 699), outline=(24, 20, 26, 255), width=9); [d.ellipse((x - 9, 14, x + 9, 32), fill=(24, 20, 26, 255)) for x in (120, 320, 520)]; return tex(im)
def j_():  # thirty one empty boxes
    dec, jan = cal(12, 2026, 31), cal(1, 2027); G.P = A + '/../s12_dreamer/'; [M.book(b) for b in (4, 2, 6)]; G.P = P; CX_, CY_, CW = 1010, 420, 470
    for i in frames("j"):
        z = 1.06 - .05 * ez(i / 84.); f = VR(full("wide"), 2.1, 1330, 640 - 20 * i / 84.); f = sun(f, 1., 2.1, 1330, 640, 0) * .92
        for n, (b, x, r) in enumerate(((4, 1010, 1.57), (2, 1000, -1.54), (6, 1018, 1.60))): f = M.held(f, b, x, 1016 - 74 * n, .46, r) if n < 3 else f
        fy = 1016 - 74 * 2 - 38; g = 0 if i < 14 else min(70, int((i - 14) * 1.0)); hh = hands("hang", g, CX_, fy, .42, False); up = ss(14, 20, i)
        sh = lambda f, x, y: f * (1 - .34 * np.exp(-((xx - x - 16) / (CW * .52)) ** 8 - ((yy - y - 20) / (CW * .57)) ** 8)[..., None])
        if i < 14: a = max(0, i - 5); f = sh(f, CX_, CY_) if a == 0 else f; f = lay(f, dec, CX_ - 9 * a, CY_ + 5.2 * a * a, CW, -.05 * a, max(.3, math.cos(a * .22)), 1, lit=.95)
        else: y = mix(1000, CY_, ez((i - 14) / 9.)); f = sh(f, CX_, y); w9 = .035 * math.exp(-max(0, i - 24) / 7.) * math.sin((i - 24) * .8) if i >= 24 else .06 * (1 - up); f = lay(f, jan, CX_, y, CW, w9, lit=.97)
        if i > 48: q = 16 + 13 * math.sin((i - 48) * .30) * math.exp(-((i - 62) / 13.) ** 2); X, Y = CX_ + CW / 2, CY_ + CW * 700 / 640 / 2; pl = lambda L, c: cv2.fillPoly(f, [(np.float32(L) * 8).astype(np.int32)], c, cv2.LINE_AA, 3); f = f.copy(); pl([(X - 4 * q, Y + 2), (X + 2, Y - 3.4 * q), (X + 4, Y + 4)], tuple(float(v) for v in f[int(min(1079, Y + 14)), int(X + 14)])); pl([(X - 4 * q, Y), (X, Y - 3.4 * q), (X - 2.7 * q, Y - 2.4 * q)], (.62, .72, .78)); cv2.polylines(f, [(np.float32([(X - 4 * q, Y), (X, Y - 3.4 * q), (X - 2.7 * q, Y - 2.4 * q)]) * 8).astype(np.int32)], True, (.04, .04, .05), 4, cv2.LINE_AA, 3)
        f = runner(f, "hang", g, CX_, fy, .42, L0=(.95, 1.02, 1.12), L1=(.52, .50, .56)); out("j", i, cam(f.astype(np.float32), z, 1010, 560), 1 - ss(80, 84, i), d=.5)
def k_():  # it was three in the morning, here, in this chair
    night = mk("nt", lambda: cv2.resize(cv2.imread(A + "/../s01_cold_open/final/comp_3b.png")[..., :3].astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA)); day = cv2.resize(full("desk2"), (W, H), interpolation=cv2.INTER_AREA); gm = cv2.resize(green("desk2"), (W, H)); rng = np.random.default_rng(2); RN = rng.uniform(0, 1, (120, 3))
    for i in frames("k"):
        u = (i - 24) / 34.; r = 2300 * ez(u) ** 1.3; m = np.clip((r - np.hypot((xx - 1180), (yy - 330) * 1.25)) / 300., 0, 1)[..., None] if u > 0 else np.zeros((H, W, 1), np.float32); f = night * (1 - m) + day * m; e = np.exp(-(((r - np.hypot((xx - 1180), (yy - 330) * 1.25)) - 120) / 170) ** 2)[..., None] * (0 < u < 1); f = f + e * np.float32([.04, .16, .26]); d_ = max(0, i - 74); X0, Y0, X1, Y1 = 690, 1010, 848, 570
        if i >= 78: f = f * (1 - .55 * min(1, (i - 77) / 4.) * np.exp(-((xx - X1 - 8) / 34) ** 2 - ((yy - Y1 + 1) / 7) ** 2))[..., None]  # he stands on it
        if i >= 68: v = min(1, (i - 68) / 13.); k = mix(.14, .112, v); X, Y = mix(X0, X1, v), mix(Y0, Y1, v) - 190 * math.sin(math.pi * v) * (v < 1); sq = 1 + .12 * math.exp(-max(0, i - 81) / 2.) * math.sin((i - 81) * 1.6) if i >= 81 else 1.; f = runner(f, "seen", 0, X, Y, k * sq, L0=(1.35, 1.45, 1.55), L1=(.85, .85, .92))
        z = 1.0 + .10 * ez((i - 8) / 100.); out("k", i, cam(f.astype(np.float32), z, 1000, 470), ss(-1, 8, i), cam((gm * m).astype(np.float32), z, 1000, 470), d=.4, hair=.62)
def l_():
    for i in frames("l"): z = 1.05 + .07 * ez(i / 40.); f = VR(full("eyes2"), z, 960, 560); bl = 1. if (i // 7) % 2 == 0 else .55; out("l", i, f * (.96 + .04 * bl), d=.4)
def kb(n):
    def go(): b = cv2.imread(f"{A}/kb/out/{n}_ink.png", -1).astype(np.float32) / 255; f = b[..., :3] * b[..., 3:] + np.float32([.20, .12, .13]) * (1 - b[..., 3:]); L = np.clip(1.15 - (xx + .35 * yy) / 1900, 0, 1)[..., None]; return (f * (np.float32([1., 1.10, 1.22]) * (1 - L) + np.float32([1.25, 1.75, 2.25]) * L)).astype(np.float32)
    return mk("kb" + n, go)
def m_():  # all right then
    h = mk("hand", lambda: (lambda q: (q.__setitem__((..., slice(0, 3)), q[..., :3] * q[..., 3:]), q)[1])(cv2.imread(P + "hand.png", -1).astype(np.float32) / 255)); hs = cv2.cvtColor(h[..., :3], cv2.COLOR_BGR2HSV); gm = cv2.GaussianBlur(((hs[..., 0] > 95) & (hs[..., 0] < 170) & (hs[..., 1] > .35) & (h[..., 3] > .5)).astype(np.float32), (0, 0), 1.5); DOWN = 33
    for i in frames("m"):
        dn = 1 - ss(DOWN - 5, DOWN, i) + ss(DOWN + 9, DOWN + 15, i) * .8; dn = max(0, dn); br = .10 * math.sin(i * .22) * dn; n = "k0" if i < DOWN - 1 else "k5" if i < DOWN else "k1" if i < DOWN + 10 else "k5" if i < DOWN + 12 else "k0"; f = kb(n).copy(); e = 40 * (dn + br); k = .86 * (1 + .03 * dn); EX, EY = 1250, 455; pr = 6 if n == "k1" else 0; q = np.float32([[k, 0, EX + 20 * dn - 654 * k], [0, k, EY - 44 * (dn + br) + pr - 150 * k]]); u = cv2.warpAffine(h, q, (W, H), flags=cv2.INTER_AREA); gg = cv2.warpAffine(gm, q, (W, H)); s_ = q.copy(); s_[0, 2] += 8 + e; s_[1, 2] += 5 + .6 * e; sh = cv2.GaussianBlur(cv2.warpAffine(h[..., 3], s_, (W, H)), (0, 0), 4 + .25 * e)[..., None]; f = f * (1 - .6 * sh); f = D.over(f, u); z = 1.0 + .09 * ez(i / 40.); out("m", i, shake(cam(f.astype(np.float32), z, 1180, 470), i - DOWN, 6), 1., cam(np.dstack([gg] * 3), z, 1180, 470), d=.6, hair=.62)
# ---- the last word
MONO = lambda z: J.ImageFont.truetype(os.path.expanduser("~/.local/share/fonts/JetBrainsMonoNerdFont-SemiBold.ttf"), int(z))
def word(s, z, col=(232, 226, 212, 255)): im = Image.new("RGBA", (int(MONO(z).getlength(s)) + 40, int(z * 1.6)), col[:3] + (0,)); ImageDraw.Draw(im).text((20, z * .8), s, font=MONO(z), fill=col, anchor="lm"); return tex(im)
ERR = 144
def table_(n):  # the next paper is already lying there, loose
    def go():
        f = cv2.resize(full(n), (W, H), interpolation=cv2.INTER_AREA).copy(); g = cv2.resize(full("next2"), (W, H), interpolation=cv2.INTER_AREA); s_ = 1920 / 2048.
        if n == "next": m = np.exp(-(((xx - 1455) / 150) ** 6 + ((yy - 790) / 145) ** 6))[..., None]; f = f * (1 - m) + g * m
        lo = cv2.resize(mk("loose", lambda: cv2.imread(A + "/../fix2/loose.png")[..., :3].astype(np.float32) / 255), (W, H), interpolation=cv2.INTER_AREA); m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32([(676, 300), (1290, 300), (1300, 1000), (1262, 1079), (640, 1079), (640, 905), (676, 890)])], 1.); m = cv2.GaussianBlur(m, (0, 0), 5)[..., None]; f = f * (1 - m) + lo * m
        a = cv2.imread(P + "i4/p-01.png")[..., :3].astype(np.float32) / 255; a = a[:int(a.shape[0] * .90)]; h, w = a.shape[:2]; Q = np.float32([[819, 459], [1186, 444], [1225, 914], [788, 921]]) * s_; q = cv2.warpPerspective(cv2.GaussianBlur(a, (0, 0), .8), cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), Q), (W, H), flags=cv2.INTER_AREA, borderValue=(1, 1, 1)); f = f * (.10 + .90 * q)
        im = Image.new("RGBA", (300, 280), (176, 226, 92, 255)); d = ImageDraw.Draw(im); d.text((150, 140), "next", font=fnt(130), fill=INKC, anchor="mm"); d.rectangle((0, 0, 299, 279), outline=(24, 20, 26, 255), width=7); f = f * (1 - .35 * np.exp(-((xx - 1122) / 62) ** 6 - ((yy - 445) / 58) ** 6))[..., None]; f = lay(f, tex(im), 1116, 436, 112, .09, lit=.96)
        return f.astype(np.float32)
    return mk("tb" + n, go)
NX, NB = 40, 104
def nx_(i):  # that one after this one. if this one works
    v = i - NX; f = table_("next" if v < 42 else "next2").copy(); s_ = 1920 / 2048.; im = np.zeros((560, 900, 3), np.float32) + np.float32([.062, .050, .050]); r = np.random.default_rng(4); [cv2.rectangle(im, (60, 60 + 34 * k), (60 + int(260 + 300 * r.uniform()), 74 + 34 * k), (.20, .21, .22), -1) for k in range(7)]; [cv2.circle(im, (80 + 44 * k, 390), 11, tuple(float(c) * (.25 + .75 * max(0, math.cos(((i - 14) * .22 - k * .9)))) for c in (.80, .86, .90)), -1, cv2.LINE_AA) for k in range(3)]
    Q = np.float32([[1712, 166], [2130, 219], [2130, 600], [1630, 512]]) * s_; M_ = cv2.getPerspectiveTransform(np.float32([[0, 0], [900, 0], [900, 560], [0, 560]]), Q); a = cv2.GaussianBlur(cv2.warpPerspective(np.ones((560, 900), np.float32), M_, (W, H)), (0, 0), .8)[..., None]; f = f * (1 - a) + cv2.warpPerspective(im, M_, (W, H), flags=cv2.INTER_AREA) * a; f = f * (1 - .5 * np.exp(-((xx - 1340) / 62) ** 2 - ((yy - 558) / 12) ** 2))[..., None]; f = runner(f.astype(np.float32), "hush", min(23, v // 3), 1322, 560, .20, L0=(1.0, 1.05, 1.12), L1=(.58, .56, .62)); z = 1.02 + .06 * ez(v / 64.); g = cv2.resize(green("next" if v < 42 else "next2"), (W, H)); out("n", i, cam(f.astype(np.float32), z, 960, 560), 1., cam(g.astype(np.float32), z, 960, 560), d=.4, hair=.62)
def n_():  # come on. come on
    rng = np.random.default_rng(6); LN = [(rng.uniform(0, .12) + .04 * int(rng.integers(0, 4)), rng.uniform(.18, .62)) for _ in range(9)]
    for i in frames("n"):
        if NX <= i < NB: nx_(i); continue
        f = np.zeros((H, W, 3), np.float32) + np.float32([.062, .050, .050]); f = f * (1.25 - .5 * np.clip(np.hypot((xx - 960) / 1100, (yy - 500) / 700), 0, 1))[..., None]; g = np.zeros_like(f)
        for n, (x, w) in enumerate(LN): y = 150 + 46 * n; x0 = 250 + 1400 * x; k = x0; r = np.random.default_rng(n);
        for n, (x, w) in enumerate(LN):
            r = np.random.default_rng(n); x0 = 250 + 1400 * x; x1 = x0 + 1400 * w
            while x0 < x1: L = r.uniform(22, 110); cv2.rectangle(g, (int(x0), 150 + 46 * n), (int(min(x1, x0 + L)), 170 + 46 * n), (.30, .32, .33), -1); x0 += L + 14
        f = f + cv2.GaussianBlur(g, (0, 0), 5) * (1 - .55 * ss(20, 60, i)); y = 640
        if i < ERR:
            t = i - 14
            if t > 0: [cv2.circle(f, (int(270 + 34 * k), y), 7, tuple(float(c) * (.25 + .75 * max(0, math.cos((t * .22 - k * .9)))) for c in (.80, .86, .90)), -1, cv2.LINE_AA) for k in range(3)]
            elif (i // 6) % 2 == 0: cv2.rectangle(f, (262, y - 26), (284, y + 26), (.80, .86, .90), -1)
        else:
            v = i - ERR; e = word("error", 96); f = D.over(f, D.warp(e, 1., 0, 0, 244, y - 78)); (v // 8) % 2 == 0 and cv2.rectangle(f, (262 + int(MONO(96).getlength("error")) + 16, y - 40), (262 + int(MONO(96).getlength("error")) + 58, y + 42), (.80, .86, .90), -1)
        f = cv2.GaussianBlur(f, (0, 0), .7) + cv2.GaussianBlur(f, (0, 0), 16) * .35; z = 1.0 + .16 * ez(i / 150.); f = cam(f.astype(np.float32), z, 420, 640); g_ = 0 if i < 100 else min(14, (i - 100) // 3) if i < ERR else 14; jmp = 26 * math.exp(-max(0, i - ERR) / 4.) * abs(math.sin((i - ERR) * .7)) if i >= ERR else 2.5 * math.sin(i * .35); f = runner(f, "seen", int(g_), 1330, 1235 - jmp, .74, L0=(.50, .52, .56), L1=(.30, .28, .32)); f = f + np.exp(-((xx - 1330) / 300) ** 2 - ((yy - 640) / 60) ** 2)[..., None] * 0; out("n", i, f, ss(-1, 4, i), d=.2)
SCQ = np.float32([[1478, 584], [1827, 349], [1699, 780], [1414, 863]])
def desk_(n):
    def go():
        f = cv2.resize(full(n), (W, H), interpolation=cv2.INTER_AREA); im = Image.new("RGB", (900, 560), (13, 12, 16)); d = ImageDraw.Draw(im); [d.rectangle((60, 60 + 34 * k, 60 + int(300 + 260 * abs(math.sin(k * 2.1))), 74 + 34 * k), fill=(48, 47, 50)) for k in range(7)]; d.text((60, 380), "error", font=MONO(120), fill=(232, 226, 212), anchor="lm"); a = np.asarray(im)[..., ::-1].astype(np.float32) / 255; hs = cv2.cvtColor(f, cv2.COLOR_BGR2HSV); q = ((np.abs(hs[..., 0] - 211) < 14) & (hs[..., 1] > .28) & (hs[..., 2] > .8)).astype(np.uint8); q[:, :1300] = 0; k_, l, st, _ = cv2.connectedComponentsWithStats(q); j = 1 + int(np.argmax(st[1:, 4])); m = cv2.dilate(cv2.morphologyEx((l == j).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((9, 9))), np.ones((5, 5))); c, _ = cv2.findContours(m, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE); p = np.concatenate(c)[:, 0].astype(np.float32); s_, d_ = p.sum(1), p[:, 0] - p[:, 1]; ys = p[p[:, 0] < np.percentile(p[:, 0], 22)]
        bl, tr, br = p[np.argmin(d_)], p[np.argmax(d_)], p[np.argmax(s_)]; lo = p[(p[:, 0] < bl[0] + 160)]; tl = lo[np.argmin(lo[:, 1] - .67 * -(lo[:, 0] - bl[0]) if False else lo[:, 0] * .35 + lo[:, 1])]; Q = np.float32([tl, tr, br, bl]); w = cv2.warpPerspective(a, cv2.getPerspectiveTransform(np.float32([[0, 0], [900, 0], [900, 560], [0, 560]]), Q), (W, H)); m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.)[..., None]; return (f * (1 - m) + (w + np.float32([.05, .045, .045])) * m).astype(np.float32)
    return mk("dk" + n, go)
def o_():  # no trick at all. one drawing at a time, his shoulders shake
    g0 = cv2.resize(green("look2"), (W, H)) * (1 - np.clip(1.6 - np.hypot((xx - 640) / 190, (yy - 830) / 210), 0, 1))[..., None]; w8 = np.exp(-((xx - 720) / 420) ** 4) * np.clip((880 - yy) / 420, 0, 1)
    for i in frames("o"):
        n, t0 = ("look2", 0) if i < 46 else ("laugh4", 46) if i < 64 else ("laugh3", 64) if i < 94 else ("laugh4", 94); v = i - t0; f = desk_(n); A_ = 0. if n == "look2" else (7. if n == "laugh3" else 4.5); dy = A_ * abs(math.sin(v * .62)) - (10 * math.exp(-v / 1.6) if n != "look2" else 0); f = cv2.remap(f, xx, (yy + dy * w8).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT) if abs(dy) > .05 else f
        f = runner(f, "lol", min(108, i), 640, 988, .43, L0=(.98, 1.04, 1.12), L1=(.56, .54, .60)); out("o", i, f, 1., g0, d=.4, hair=.62)
def ttl():  # the lettering of the first scene
    def go(): a = cv2.imread(P + "title.png")[..., :3].astype(np.float32) / 255; return np.clip((a.min(2) - .18) / .5, 0, 1)
    return mk("ttl", go)
def bang(u=1.):  # the stroke of the mark, cut like the letters. its dot is still missing
    def go():
        im = np.zeros((H, W), np.float32); cv2.fillPoly(im, [(np.float32([(1772, 497), (1872, 497), (1806, 772), (1748, 772)]) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3); return np.clip(cv2.GaussianBlur(im, (0, 0), 7) * 3.2 - 1.1, 0, 1)
    return mk("bang", go)
def p_():  # frames 54 to 67 came in later: he adds what was missing
    m = np.maximum(ttl(), bang()); m = cv2.warpAffine(m, np.float32([[.93, 0, 22], [0, .93, 38]]), (W, H), flags=cv2.INTER_AREA); zf = MONO(150); full_w = zf.getlength("trial and error"); x0 = 960 - full_w / 2; TY = "trial and "; DX, DY = .93 * 1771 + 22, .93 * 836 + 38
    for i in frames("p"):
        f = np.zeros((H, W, 3), np.float32) + np.float32([.020, .016, .016])
        if i < 72:
            u = ez(i / 14.); z = mix(96, 150, u) / 150.; ex = x0 + zf.getlength(TY); n = max(0, min(len(TY), int((i - 20) / 3.3) + 1 if i >= 20 else 0)); s_ = TY[:n]; v = i - 60; dip = 9 * math.exp(-v / 2.) * abs(math.cos(v * 1.1)) if v >= 0 else 0; e = word("error", 150); f = D.over(f, D.warp(e, z, 0, 0, mix(262, ex - 20, u), mix(640, 540, u) - 120 * z + dip))
            if n: f = D.over(f, D.warp(word(s_, 150), 1., 0, 0, x0 - 20, 540 - 120 + dip * .5))
            xe = x0 + full_w
            if v >= 0: k = 1 + .55 * math.exp(-v / 1.5) * math.cos(v * 1.2); w = word("!", 150); f = D.over(f, D.warp(w, 1., 0, 174, xe - 20, 540 - 120 + 174 + dip, sy=k))
            (i // 5) % 2 == 0 and cv2.rectangle(f, (int(x0 + zf.getlength(s_)) + 8, 478), (int(x0 + zf.getlength(s_)) + 20, 606), (.80, .86, .90), -1) if 16 <= i < 54 and n < len(TY) else None; f = f + cv2.GaussianBlur(f, (0, 0), 14) * .25
            if i >= 53: t = (i - 53) / 7.; Y = mix(-60, 612, min(1, t) ** 2) + (0 if v < 0 else -46 * abs(math.sin(v * .42)) * math.exp(-v / 7.)); f = runner(f, "cheer", (i * 2) % 12, xe + 205, Y, .27 * (1 if v != 0 else .94), L0=(.95, 1.0, 1.08), L1=(.5, .48, .54)); f = shake(f, v, 7)
        else:
            j = i - 72; z = 1 + .10 * math.exp(-j / 1.8) + .012 * j / 48.; q = cam(np.dstack([m] * 3), z, 960, 520); f = f + q * np.float32([.86, .92, .94]); f = f + (1. if j == 0 else 0) * .5; st = 16; f = shake(f, j, 10); ph = j - 6
            if 0 <= ph < 28: rise = ez(ph / 6.) - ez((ph - 20) / 7.); f = runner(f, "peek", min(38, int(ph * 1.25)), 1470, 1880 - 600 * rise, .52, L0=(.95, 1.0, 1.08), L1=(.5, .48, .54))
            if j >= st: v = j - st; X, Y = T(z, 960, 520)(DX, DY); f = star(f, X, Y, 66 * (1 + .55 * math.exp(-v / 1.4)), .10); f = glint(f, X, Y - 26, 60, .95 * math.exp(-((v - 5) / 3.) ** 2))  # there it is
            f = shake(f, j - st, 6)
            if j >= 34: e = mk("eyes", lambda: (lambda a: cv2.warpAffine(a * (((a[..., 1] - a[..., 0]) > .25)[..., None]), np.float32([[.93, 0, 22], [0, .93, 38]]), (W, H), flags=cv2.INTER_AREA))(cv2.imread(P + "title_eyes.png")[..., :3].astype(np.float32) / 255)); f = np.maximum(f, cam(e, z, 960, 520)) if j not in (34, 41, 42) else f  # still in there
        out("p", i, f, 1 - ss(112, 118, i), d=0)
M.tx = tx
_tx2 = tx
def tx(n):  # one small copy of each page is enough
    if "u8" + n not in IM: t = _tx2(n); IM["u8" + n] = (np.clip(t, 0, 1) * 255 + .5).astype(np.uint8); [IM.pop(q, None) for q in ("tx" + n, "pg" + n[1:], "pgcf" + n[1:])]
    return IM["u8" + n]
if __name__ == "__main__": os.makedirs(R, exist_ok=True); [globals()[q + "_"]() for q in sys.argv[1:]]
