"""scene 4, the workshop.  python3 s4/scene.py build interview after   (frames in s4/raw, colour and bars come later in post.py)
rules from the review: one light source, one accent, slow pushes, hold the frame, no glow, almost no shake"""
import importlib.util, math, os, re, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sp = importlib.util.spec_from_file_location("morning", A + "/s2/scene.py"); M = importlib.util.module_from_spec(sp); sp.loader.exec_module(M)
from scene import W, H, ss, view, over, clock
R, F4, RL = A + "/s4/raw", A + "/../s04_workshop/final/", A + "/../s04_workshop/real/"; FONT = A + "/../../pilot/fonts/ComicNeue-Bold.ttf"
def rd(n): return cv2.imread(F4 + n + ".png", -1).astype(np.float32) / 255
def real(n): return cv2.imread(RL + n + ".png")[..., :3].astype(np.float32) / 255
def save(k, i, f): cv2.imwrite(f"{R}/{k}_{i:03d}.png", (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); VIG = 1 - .45 * ss(.75, 1.5, np.hypot((xx - 960) / 960, (yy - 540) / 600))[..., None]
def shot(k, n, im, z0, z1, cx, cy, px=None, focus=0, fx=None):  # one slow push. focus = blur that clears in the first frames
    for i in range(n):
        t = i / max(1, n - 1); a = im(i) if callable(im) else im; f = view(a, z0 + (z1 - z0) * t * (2 - t) if z1 < z0 else z0 + (z1 - z0) * t, cx, cy, px=px)
        b = focus * (1 - ss(0, 8, i)); f = cv2.GaussianBlur(f, (0, 0), b) if b > .4 else f; f = f * VIG; save(k, i, fx(f, i) if fx else f)
def paper_on_black(im, w, cx, cy, z, tilt=0., lit=1.):  # a real page floating in the dark, its own light only
    f = np.zeros((H, W, 3), np.float32) + np.float32([.030, .022, .020]); tex = np.dstack([im, np.ones(im.shape[:2], np.float32)]); return M.put(f, tex, (cx, cy), w * z, (0, 0, tilt), lit)
def page(k, n, im, w, cx=960, cy=540, dz=.05, dy=0, tilt=0., fade=5):
    for i in range(n): t = i / max(1, n - 1); f = paper_on_black(im, w, cx, cy + dy * ss(0, 1, t), 1 + dz * t, tilt); save(k, i, f * ss(-1, fade, i))
ACT = {}
def act(name, i):  # roku's puppet, already inked. every pose is held for two frames
    f = i // 2 * 2
    if (name, f) not in ACT: a = cv2.imread(f"{A}/s4/acts/{name}_{f:03d}_ink.png", -1).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]; ACT[name, f] = a
    return ACT[name, f]
def roku(f, name, i, cx, ground, k, floor=True):  # 1080 px of the 2048 art is his ground line
    if floor: f = f + np.exp(-((xx - cx) / 330) ** 2 - ((yy - ground) / 26) ** 2)[..., None] * np.float32([.05, .085, .11])
    u = cv2.warpAffine(act(name, i), np.float32([[k, 0, cx - 1024 * k], [0, k, ground - 1080 * k]]), (W, H), flags=cv2.INTER_AREA); u[int(ground) + 26:] = 0; return f * (1 - np.clip(u[..., 3:], 0, 1)) + u[..., :3]
def duo(k, n, im, w, name, cx=590, cy=530, rx=1490, rk=.80, pan=None):  # the page on the left, roku at work on the right
    for i in range(n): t = i / max(1, n - 1); y = pan(i) if pan else cy; f = paper_on_black(im, w, cx, y, 1 + .025 * t); f = roku(f, name, i, rx, 965, rk); save(k, i, f * ss(-1, 5, i))
def repo(n, y0, y1):  # the two lines that matter on a github page: the name and what it is
    a = real(n); nm = a[378:430, 30:760]; ab = a[y0:y1, 1935:2545]; k = 1.5; nm = cv2.resize(nm, None, fx=1.25, fy=1.25, interpolation=cv2.INTER_CUBIC); w = max(nm.shape[1], ab.shape[1]) + 60; o = np.zeros((nm.shape[0] + ab.shape[0] + 90, w, 3), np.float32) + a[600, 2530]; o[30:30 + nm.shape[0], 40:40 + nm.shape[1]] = nm; o[60 + nm.shape[0]:60 + nm.shape[0] + ab.shape[0], 40:40 + ab.shape[1]] = ab; return o
def build():
    shot("a", 30, rd("bench")[..., :3], 1.0, 1.07, 900, 640)
    a, c = rd("tune")[..., :3], rd("tune_c")[..., :3]; shot("b", 24, lambda i: a if i < 12 else c, 1.42, 1.50, 930, 760, (900, 560))
    duo("c", 36, repo("tlab", 528, 878), 900, "swap")
    m = rd("muon")[..., :3]; shot("d", 24, m, 1.18, 1.26, 1000, 640, (960, 560))
    duo("e", 36, repo("muon", 528, 860), 900, "bend", rx=1455, rk=.72)
def questions():
    t = open(os.path.expanduser("~/dark-notion-folio/src/data/dossier/rl/rl_interview_questions_2026.mdx")).read(); return [q.strip() for q in re.findall(r"^### \d+\.\s*(.+)$", t, re.M)]
def qwall():  # all 35 real questions, written on the wall
    Q = questions(); S = 2; im = Image.new("L", (2600 * S // 2 * 2 // 2, 1500), 0); im = Image.new("L", (2600, 1500), 0); d = ImageDraw.Draw(im); f = ImageFont.truetype(FONT, 33); lay = []; col = 0; y = 40
    for i, q in enumerate(Q):
        words, lines, cur = q.split(), [], ""
        for w in words:
            if d.textlength((cur + " " + w).strip(), font=f) > 590: lines.append(cur); cur = w
            else: cur = (cur + " " + w).strip()
        lines.append(cur); h = 38 * len(lines) + 34
        if y + h > 1490: col += 1; y = 40
        [d.text((30 + 650 * col, y + 38 * j), s, font=f, fill=255) for j, s in enumerate(lines)]; lay.append((30 + 650 * col, y, 640, h - 20)); y += h
    print(len(Q), "questions in", col + 1, "columns"); return np.asarray(im).astype(np.float32) / 255, lay
def interview():
    x = real("xiuyu_ss"); art = cv2.resize(x[537:871, 21:587], None, fx=3, fy=3, interpolation=cv2.INTER_LANCZOS4); art = np.clip(cv2.addWeighted(art, 1.5, cv2.GaussianBlur(art, (0, 0), 2.5), -.5, 0), 0, 1); duo("f", 30, art, 920, "read", cx=600)  # the article he saw, june 6
    shot("g", 24, rd("react")[..., :3], 1.12, 1.22, 1080, 480, (960, 500), focus=9)
    ha, hb = rd("hoodie_a")[..., :3], rd("hoodie_b")[..., :3]; shot("h", 12, ha, 1.16, 1.20, 1010, 470, (960, 500)); shot("i", 18, hb, 1.24, 1.20, 960, 440, (900, 480))
    T, lay = qwall(); him = rd("wallback"); order = np.random.default_rng(3).permutation(len(lay)); n = 48
    for i in range(n):  # he sits, the questions wait. one by one he gets them
        t = i / (n - 1); g = np.full(T.shape, .26, np.float32); hotm = np.zeros(T.shape, np.float32)
        for r, q in enumerate(order): x0, y0, w, h = lay[q]; u = i - 10 - r * .95; g[y0 - 6:y0 + h, x0 - 6:x0 + w] = .26 + .50 * ss(0, 2, u); hotm[y0 - 6:y0 + h, x0 - 6:x0 + w] = ss(0, 1.5, u) * (1 - ss(3, 6, u))
        z = .80 + .07 * t; MT = np.float32([[z, 0, 960 - 1300 * z], [0, z, 470 - 750 * z]]); a = cv2.warpAffine(T * g, MT, (W, H), flags=cv2.INTER_AREA); hot = cv2.warpAffine(hotm, MT, (W, H), flags=cv2.INTER_LINEAR)[..., None]; a = a * (1 + .5 * hot[..., 0]); f = np.zeros((H, W, 3), np.float32) + np.float32([.036, .026, .024]); f = f + a[..., None] * (np.float32([.80, .88, .92]) * (1 - hot) + np.float32([.22, .92, .74]) * hot) * ss(0, 8, i)
        f = f * VIG; k = 1.0 + .10 * t; s = him.copy(); s[..., :3] *= s[..., 3:] * (.55 + .45 * ss(6, 40, i)); u = cv2.warpAffine(s, np.float32([[.62 * k, 0, 960 - 1010 * .62 * k], [0, .62 * k, 1100 - 1152 * .62 * k + 40]]), (W, H), flags=cv2.INTER_AREA); f = f * (1 - np.clip(u[..., 3:], 0, 1)) + u[..., :3]; save("j", i, f)
    ta, tb = rd("typing")[..., :3], rd("typing_b")[..., :3]; H_ = [0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0, 1, 1, 0, 0, 1, 0, 1, 1, 0, 0, 1, 1, 0, 1, 0, 0, 1, 1, 0]; shot("k", 30, lambda i: tb if H_[i] else ta, 1.10, 1.20, 980, 640, (960, 560))
    for i in range(18):  # ten in the evening to 3:05
        h_ = 10 + (17.083 - 10) * 0 + (5 + 5 / 60.) * ss(1, 15, i); c = cv2.resize(clock(0, h_ % 12), (900, 900), interpolation=cv2.INTER_AREA); c[..., :3] *= c[..., 3:] > .5; f = np.zeros((H, W, 3), np.float32) + np.float32([.05, .036, .032]); f = M.put(f, c, (960, 540), 700 * (1 + .003 * i), (0, 0, 0), .74, 26); save("l", i, f * VIG)
    nt = cv2.imread(RL + "notion_hd.png"); s_ = nt.shape[1] / 1100.; bot = np.nonzero((nt[:int(10960 * s_)].max(2) > 90).any(1))[0].max(); col = nt[:, int(150 * s_):int(950 * s_)]; k = 1240 / col.shape[1]; vh = int(H / k); end = bot + int(130 * s_)
    for i in range(54):  # the whole notion page goes past, and stops on the last line
        e = 1 - (1 - min(1, i / 27.)) ** 3; y = int((end - vh) * e); v = [abs((1 - (1 - min(1, q / 27.)) ** 3) - e) * (end - vh) * k for q in (i + 1,)][0]; f = cv2.resize(col[y:y + vh], (1240, H), interpolation=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC).astype(np.float32) / 255
        if v > 6: m = max(3, int(min(v, 90) * .5)); f = cv2.blur(f, (1, m))
        if i < 34: ly = int((bot - y - 34 * s_) * k); f[max(0, ly):] = f[-3:, :].mean((0, 1)) if ly < H else f[-1:, :]
        elif i < 42: xr = int(1240 * (.06 + .56 * (i - 33) / 9.)); ly = int((bot - y - 34 * s_) * k); f[max(0, ly):, xr:] = f[-3:, :].mean((0, 1))
        g = np.zeros((H, W, 3), np.float32) + f[-3:, :].mean((0, 1)); g[:, 340:1580] = f; save("m", i, g * VIG)
def after():
    e = real("mine_embed"); top = e[0:1052, 6:1646]; foot = e[2290:2470, 6:1646]; whole = np.vstack([top, foot])
    duo("n", 48, whole, 860, "sleep", cx=600, cy=545)
    nt = cv2.imread(RL + "notion_hd.png").astype(np.float32) / 255; s_ = nt.shape[1] / 1100.; a = nt[int(60 * s_):int(760 * s_), int(100 * s_):int(1000 * s_)]; b = real("rlq"); b = np.clip(b * 1.3 + .02, 0, 1)[60:1460, 60:1860]; a = cv2.resize(a, (1500, int(1500 * a.shape[0] / a.shape[1]))); b = cv2.resize(b, (1500, int(1500 * b.shape[0] / b.shape[1])), interpolation=cv2.INTER_AREA); h = min(a.shape[0], b.shape[0])
    for i in range(42):  # roku pushes the page over: notion on one side, the dossier page
        sx_ = -170 + (i - 2) * 58; x = int(np.clip((sx_ + 128 - 260) / 1400, 0, 1) * 1500); m = a[:h].copy(); m[:, :x] = b[:h, :x]
        if 4 < x < 1496: m[:, max(0, x - 5):x + 5] = np.float32([.20, .95, .78])
        f = paper_on_black(m, 1400, 960, 500, 1); f = roku(f, "push", (i % 12), sx_, 992, .46, False); save("o", i, f * ss(-1, 5, i))
    x = real("xiuyu_ss"); hd, p2 = x[8:62, 14:600], x[208:338, 14:600]; p = np.vstack([hd, np.zeros((8, 586, 3), np.float32) + x[70, 300], p2]); p = cv2.resize(p, None, fx=3, fy=3, interpolation=cv2.INTER_LANCZOS4); p = np.clip(cv2.addWeighted(p, 1.5, cv2.GaussianBlur(p, (0, 0), 2.5), -.5, 0), 0, 1); duo("p", 48, p, 1060, "nod", cx=600)
    a = rd("msa")[..., :3]; Y, X = np.mgrid[0:1152, 0:2048].astype(np.float32); lime = ((a[..., 1] > .45) & (a[..., 0] < .55 * a[..., 1])).astype(np.float32); lime = cv2.GaussianBlur(cv2.dilate(lime, np.ones((25, 25), np.uint8)), (0, 0), 9) * (Y > 612); claws = cv2.GaussianBlur(((Y > 520) & (Y < 612)).astype(np.float32), (0, 0), 6) * cv2.GaussianBlur((a[..., 1] > .45).astype(np.float32), (0, 0), 5)
    floor = ss(606, 640, Y); grey = a.mean(2, keepdims=True) * np.float32([.42, .34, .32])
    def topk(i):  # the scan runs up every lane, the best blocks light up behind it, then only the winners are left
        y = 1190 - 620 * ss(6, 34, i); seen = ss(y - 8, y + 30, Y); band = np.exp(-((Y - y) / 20) ** 2) * floor * (6 <= i <= 35); keep = 1 - .90 * ss(40, 50, i); m = (lime * (1 - seen * keep))[..., None]; f = a * (1 - m) + grey * m; f = f + band[..., None] * np.float32([.30, .95, .78]) * .42 * (.35 + a.max(2, keepdims=True) * 2)
        dim = (1 - .45 * ss(40, 50, i) * floor)[..., None]; up = ss(34, 42, i); c = np.clip(claws * 1.6, 0, 1)[..., None]; f = f * dim; return f * (1 - c) + (a * (.35 + .75 * up)) * c
    shot("q", 66, topk, 1.0, 1.10, 1024, 540)
    q = real("msa_embed")[0:1868, 6:1646]
    duo("r", 72, q[:948], 880, "topk", cx=560, cy=530, rx=1440, rk=.76)
    pw = rd("power")[..., :3]
    for i in range(6): save("s", i, np.zeros((H, W, 3), np.float32))
    shot("t", 48, pw, 1.26, 1.12, 1024, 620, (960, 580), fx=lambda f, i: cv2.warpAffine(f, np.float32([[1, 0, 0], [0, 1, [7, -4, 2][i] if i < 3 else 0]]), (W, H), borderMode=cv2.BORDER_REPLICATE) * (1 if i < 40 else 1 - ss(39, 47, i)))
if __name__ == "__main__": [globals()[a]() for a in sys.argv[1:]]
