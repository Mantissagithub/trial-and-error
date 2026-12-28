"""the credits: roku closes the night shift. python3 credits/scene.py still <roll offset> <second of the film on the laptop> <out.png>
   the shot: CLIPS=<folder with 0_001.jpg ..> python3 credits/scene.py run <from> <to> <out.mp4>, or: one <frame> <out.png>. 756 frames"""
import io, os, subprocess, sys
a_ = sys.argv[1:]; sys.argv = sys.argv[:1]; CRD = os.path.dirname(os.path.abspath(__file__)); A_ = os.path.dirname(CRD); sys.path[:0] = [A_ + "/tr", A_]
import bridge as B; from bridge import *
CRD = os.path.dirname(os.path.abspath(__file__))
import cairosvg
from PIL import ImageFont
G.SRC.update(cred="s14", tapk="s14", droid="s14"); GIL = "/usr/share/fonts/truetype/adf/GilliusADFNo2-"; REG = lambda z: ImageFont.truetype(GIL + "Regular.otf", z); BOLD = lambda z: ImageFont.truetype(GIL + "Bold.otf", z)
INK_, DIM = (236, 230, 216), (168, 150, 124)
ROLL = [("story and script", ["@pradheepraop"]), ("ROKU", ["himself, an RTX 4060"]), None, ("also appearing", ["the 0% page", "four copies of ROKU", "a banana", "a teddy bear", "a burger"]), None,
        ("drawings", ["openai|gpt-image-2.6-sunburst"]), ("ROKU animation", ["blender|Blender", "cpp|C++"]), ("code and editing", ["claude|Claude Opus 5.6|medium"]), ("sound mix", ["gemini|Gemini 4 Neon|medium"]), None,
        ("music made with", ["flow|"]), ("songs", ["Long Year's Dawn", "Iron Will", "Clockwork Vault", "Dark Resolve", "Sneaky Cello", "Workshop", "Odaiko", "The Vault's Last Note"]), None,
        ("thanks", ["everyone who replied,", "reviewed, merged", "and followed me"])]
XR, XN, ST = 1362, 1398, 62  # roles end here, names start here, one line
def logo(n, h):
    if n == "flow": im = Image.open(CRD + "/logos/flow_dark.png").convert("RGBA"); im = im.crop(im.getbbox()); a = im.split()[3]; im = Image.new("RGBA", im.size, INK_ + (255,)); im.putalpha(a); return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
    s = open(f"{CRD}/logos/{n}.svg").read().replace("currentColor", "#ece6d8").replace("#E87D0D", "#ece6d8").replace("#00599C", "#ece6d8"); return Image.open(io.BytesIO(cairosvg.svg2png(s.encode(), output_width=h, output_height=h))).convert("RGBA")
def strip():  # the whole roll once, as one tall picture
    n = sum(len(r[1]) if r else 1 for r in ROLL); im = Image.new("RGBA", (W, n * ST + 40), INK_ + (0,)); d = ImageDraw.Draw(im); y = ST // 2 + 10
    for r in ROLL:
        if not r: y += ST; continue
        d.text((XR, y + 13), r[0], font=REG(34), fill=DIM + (255,), anchor="rs")
        for t in r[1]:
            l, w, sm = (t.split("|") + [""])[:3] if "|" in t else ("", t, ""); x = XN
            if l: g = logo(l, 46 if l == "flow" else 42); im.alpha_composite(g, (x, y - g.height // 2)); x += g.width + 18
            w and d.text((x, y + 13), w, font=BOLD(39), fill=INK_ + (255,), anchor="ls"); sm and d.text((x + BOLD(39).getlength(w) + 14, y + 13), sm, font=REG(32), fill=DIM + (255,), anchor="ls"); y += ST
    a = np.asarray(im).astype(np.float32) / 255; return np.dstack([a[..., 2::-1] * a[..., 3:], a[..., 3:]])
LX = -830; SCX, SCY, SW_, SH_ = 1375 + LX, 634, 724, 437
def film(t):
    r = subprocess.run(["ffmpeg", "-v", "error", "-ss", str(t), "-i", A_ + "/trial_and_error_2026.mp4", "-frames:v", "1", "-f", "rawvideo", "-pix_fmt", "bgr24", "-"], capture_output=True).stdout; f = np.frombuffer(r, np.uint8).reshape(1080, 1920, 3)[62:1018].astype(np.float32) / 255; w = int(956 * SW_ / SH_); return f[:, (1920 - w) // 2:(1920 + w) // 2]
def room(on=1.):  # his desk, without him: only the laptop and the lamp
    def go():
        o = cv2.resize(cv2.imread(CO + "s11_titan/lap.png")[..., :3].astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA); g = simple(o); f = np.zeros_like(g)
        wood = g[893:, 960:1900]; wood = cv2.GaussianBlur(wood, (0, 0), .01); row = g[893:, 1830:1900].mean(1, keepdims=True); tile = g[960:1080, 1000:1900]; de = np.zeros((187, W, 3), np.float32) + row; t2 = np.hstack([tile, tile[:, ::-1], tile])[:, :W]; de[67:] = t2; k = np.linspace(0, 1, 40)[:, None, None]; de[67:107] = de[67:107] * k + row[67:107] * (1 - k); f[893:] = de
        box = np.zeros((H, W), np.float32); cv2.fillPoly(box, [np.int32([(1003, 398), (1746, 398), (1750, 872), (1808, 936), (1808, 950), (944, 950), (944, 936), (999, 872)])], 1.); box = cv2.GaussianBlur(cv2.erode(box, np.ones((5, 5))), (0, 0), .8)[..., None]; f = f * (1 - np.roll(box, LX, 1)) + np.roll(g * box, LX, 1)
        l = g[0:160, 345:680].copy(); m = np.zeros((160, 335), np.float32); cv2.ellipse(m, (167, 134), (161, 23), 0, 0, 360, 1., -1); cv2.fillPoly(m, [np.int32([(6, 134), (18, 98), (60, 74), (118, 58), (142, 44), (152, 0), (184, 0), (194, 44), (218, 58), (276, 74), (316, 98), (328, 134)])], 1.); m = cv2.GaussianBlur(m, (0, 0), .8)[..., None]; y = l.mean(2, keepdims=True); l = y + (l - y) * .75; x0, y0 = 735, 56; f[y0:y0 + 160, x0:x0 + 335] = f[y0:y0 + 160, x0:x0 + 335] * (1 - m) + l * m
        return f.astype(np.float32)
    return mk("room", go).copy()
def still(off, t, ph=0):
    f = room(); c = cv2.resize(film(t), (SW_, SH_), interpolation=cv2.INTER_AREA); x0, y0 = SCX - SW_ // 2, SCY - SH_ // 2
    pool = np.exp(-((xx - 905) / 430) ** 2 - ((yy - 985) / 95) ** 2)[..., None]; low = np.clip((yy - 893) / 4, 0, 1)[..., None]
    f = f * (.42 + low * pool * 2.1 + (1 - low) * .5) + low * pool * np.float32([.020, .060, .110]); cone = np.exp(-((xx - 903) / (150 + .52 * np.maximum(yy - 190, 0))) ** 4) * np.clip((yy - 195) / 30, 0, 1) * np.exp(-np.maximum(yy - 195, 0) / 560); f = f + cone[..., None] * np.float32([.022, .050, .074])
    f[y0:y0 + SH_, x0:x0 + SW_] = c * .96
    glow = c.mean((0, 1)); s_ = np.exp(-((xx - SCX) / 520) ** 2 - ((yy - 950) / 60) ** 2)[..., None] * low; f = f + s_ * glow * .22
    CX, CY = 1032, 640; cv2.line(f, (CX, 188), (CX, CY), (.02, .02, .03), 7, cv2.LINE_AA); cv2.line(f, (CX, 188), (CX, CY), (.36, .52, .64), 3, cv2.LINE_AA); cv2.circle(f, (CX, CY + 6), 9, (.30, .48, .62), -1, cv2.LINE_AA); cv2.circle(f, (CX, CY + 6), 9, (.02, .02, .03), 2, cv2.LINE_AA)
    f = rk(f, "cred", ph, 1018, 992, .35, L0=(.62, .86, 1.04), L1=(.34, .38, .42))
    s = mk("strip", strip); o = np.zeros((H, W, 4), np.float32); a, b = max(0, -int(off)), min(H, s.shape[0] - int(off)); o[a:b] = s[a + int(off):b + int(off)]; o = o * (np.clip((yy - 78) / 90, 0, 1) * np.clip((880 - yy) / 80, 0, 1))[..., None]; o[:, :1110] = 0; hal = cv2.GaussianBlur(o[..., :3], (0, 0), 9) * .22; f = f * (1 - o[..., 3:]) + o[..., :3] + hal
    f = f + cv2.GaussianBlur(np.maximum(f - .55, 0), (0, 0), 22) * .5; n = np.random.default_rng(7).normal(0, .010, (H, W, 1)).astype(np.float32); return f * (1 - .30 * np.clip(np.hypot((xx - 960) / 1250, (yy - 540) / 800), 0, 1) ** 3)[..., None] + n
# ---- the shot
LAMP, CLICK, OFF, N_ = 24, 601, 680, 756; WAIT = 60  # everything after frame 510 comes 2.5 s later, so there is time to read the last words
CUTS = [30, 90, 150, 210, 268]  # when the laptop shows the next piece, and when it goes dark
GAMES = ["mw4", "lost", "miles", "sm2", "detroit", "fc26"]
G0 = [276, 307, 338, 369, 400, 446, 480]  # when each one comes. detroit stays longer, roku has to look at it
def cover(n, w, h): return mk(f"cv{n}{w}", lambda: cv2.resize(cv2.imread(f"{CO}credits_games/{n}.png"), (w, h), interpolation=cv2.INTER_AREA).astype(np.float32) / 255)
def words(q):  # the name in its own lettering: the logo of the game
    def go():
        a = cv2.imread(f"{CO}credits_games/logo_{GAMES[q]}.png", -1).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]; k = min(376 / a.shape[1], 212 / a.shape[0]); a = cv2.resize(a, None, fx=k, fy=k, interpolation=cv2.INTER_AREA); a[..., :3] /= np.maximum(a[..., 3:], 1e-3); a = a[..., [2, 1, 0, 3]]; o = np.zeros((230, 380, 4), np.float32); y, x = (230 - a.shape[0]) // 2, (380 - a.shape[1]) // 2; o[y:y + a.shape[0], x:x + a.shape[1]] = a; o[..., :3] *= np.float32([.96, .94, .90]); return o
    return mk(f"wd{q}", go)
def paste(o, a, x, y, k=1.):
    h, w = a.shape[:2]; y0, y1, x0, x1 = max(0, y), min(437, y + h), max(0, x), min(724, x + w)
    if y1 > y0 and x1 > x0: b = a[y0 - y:y1 - y, x0 - x:x1 - x]; o[y0:y1, x0:x1] = o[y0:y1, x0:x1] * (1 - b[..., 3:] * k) + b[..., 2::-1] * b[..., 3:] * k
def games(i):  # his other side
    o = np.zeros((437, 724, 3), np.float32) + np.float32([.030, .026, .028]); q = max(0, min(5, sum(i >= g for g in G0[:6]) - 1)); t = i - G0[q]; PW, PH = 252, 378; e = ez(np.clip(t / 7., 0, 1))
    glow = cover(GAMES[q], PW, PH).mean((0, 1)); gy_, gx_ = np.mgrid[0:437, 0:724].astype(np.float32); o = o + np.exp(-((gx_ - 154) / 300) ** 2 - ((gy_ - 218) / 260) ** 2)[..., None] * glow * .22
    for p, u in ([(q - 1, e)] if q and e < 1 else []) + [(q, e - 1)]:  # the old one goes up, the new one comes from below
        y = int(28 - (PH + 60) * u); c = cover(GAMES[p], PW, PH); y0, y1 = max(0, y), min(437, y + PH)
        if y1 > y0: o[max(0, y0 - 3):y1 + 3, 25:28 + PW + 3] = np.float32([.80, .88, .92]) * .55; o[y0:y1, 28:28 + PW] = c[y0 - y:y1 - y]
    w = float(ss(2, 9, t)); paste(o, words(q), 314 + int(18 * (1 - w)), 62, w)
    X = lambda k: 316 + k * 64
    for k, n in enumerate(GAMES): c = cover(n, 52, 78); o[330:408, X(k):X(k) + 52] = c * (1. if k == q else .42)
    sx = X(q) if t > 5 or not q else X(q - 1) + 64 * ez(t / 5.); cv2.rectangle(o, (int(sx) - 5, 325), (int(sx) + 56, 412), (.42, .69, .90), 3, cv2.LINE_AA); return np.clip(o, 0, 1)
def pose(i, g, t):  # which act he is in while the games are on
    if 266 <= i < 286: return "tapk", i - 266
    if G0[4] + 4 <= i < G0[4] + 52: return "droid", i - G0[4] - 4
    return "cred", g
def act_(i, t):
    if i < 113 or 137 <= i < 552: return (t if i < 113 else t - 137) % 24
    if i < 137: return 24 + i - 113
    if i < 622: return min(118, 48 + i - 552) if i < 604 else min(118, 100 + (i - 604))
    return 118 if i < 650 else min(132, 118 + i - 650) if i < 664 else min(148, 132 + i - 664)
def clip(i):
    g = lambda q: cv2.imread(f"{os.environ['CLIPS']}/{q}_{min((103, 115, 79, 115)[q], max(1, int((i - CUTS[q]) * (1, 1, .74, 1)[q]) + (0, 6, 4, 6)[q])):03d}.jpg").astype(np.float32) / 255; o = np.zeros((437, 724, 3), np.float32) + .012
    for q in range(4):
        w = ss(CUTS[q] - 5, CUTS[q] + 5, i) * (1 - ss(CUTS[q + 1] - 5, CUTS[q + 1] + 5, i))
        if w > 0: o = o + g(q) * w
    w = ss(271, 277, i) * (1 - ss(552, 564, i))  # on until he turns to the lamp
    if w > 0: o = o * (1 - w) + games(i) * w
    return np.clip(o, 0, 1)
ROLL0, V_ = -880, 5.
def off(i, end=1165): t = max(0, i - 36); a = ROLL0 + V_ * t; u = end - a; return a if u > 60 else end - 60 * math.exp(-(60 - u) / 60.)  # slows down by itself and stays
MOTE = np.random.default_rng(11).uniform(0, 1, (26, 5))
def small(x, sg, q=4): h, w = x.shape[:2]; return cv2.resize(cv2.GaussianBlur(cv2.resize(x, (w // q, h // q), interpolation=cv2.INTER_AREA), (0, 0), sg / q), (w, h), interpolation=cv2.INTER_LINEAR)
def lit_():  # the room in the light of the lamp, once
    def go():
        f = room(); low = np.clip((yy - 893) / 4, 0, 1)[..., None]; pool = np.exp(-((xx - 905) / 430) ** 2 - ((yy - 985) / 95) ** 2)[..., None]; cone = np.exp(-((xx - 903) / (150 + .52 * np.maximum(yy - 190, 0))) ** 4) * np.clip((yy - 195) / 30, 0, 1) * np.exp(-np.maximum(yy - 195, 0) / 560)
        return (f * (.42 + low * pool * 2.1 + (1 - low) * .5) + low * pool * np.float32([.020, .060, .110]) + cone[..., None] * np.float32([.022, .050, .074])).astype(np.float32)
    return mk("lit", go).copy()
GLOW = lambda: mk("glow", lambda: (np.exp(-((xx - SCX) / 520) ** 2 - ((yy - 950) / 60) ** 2)[..., None] * np.clip((yy - 893) / 4, 0, 1)[..., None] * .22).astype(np.float32))
EDGE = lambda: mk("edge", lambda: (np.clip((yy - 78) / 90, 0, 1) * np.clip((880 - yy) / 80, 0, 1))[:, 1090:, None].astype(np.float32))
VIN = lambda: mk("vin", lambda: (1 - .30 * np.clip(np.hypot((xx - 960) / 1250, (yy - 540) / 800), 0, 1) ** 3)[..., None].astype(np.float32))
GR = lambda q: mk(f"gr{q}", lambda: np.random.default_rng(q).normal(0, 1, (H, W, 1)).astype(np.float32))
def smile(h):  # the laughing face, drawn like the rest: ink and lamp light
    q = 16; n = h * q; im = Image.new("RGBA", (n, n), (0, 0, 0, 0)); d = ImageDraw.Draw(im); I_ = (26, 18, 12, 255); v = lambda *a: tuple(x * n for x in a); w = int(n * .062)
    d.ellipse(v(.02, .02, .98, .98), fill=(246, 192, 84, 255), outline=I_, width=w); d.pieslice(v(.20, .24, .80, .84), 0, 180, fill=I_); d.pieslice(v(.25, .285, .75, .785), 0, 180, fill=(120, 38, 30, 255)); d.rectangle(v(.262, .535, .738, .615), fill=(250, 244, 230, 255)); d.rectangle(v(.22, .50, .78, .54), fill=I_)
    [d.arc(v(x, .24, x + .23, .50), 195, 345, fill=I_, width=int(n * .068)) for x in (.17, .60)]; return im.resize((h, h), Image.LANCZOS)
def last_words():  # under the thanks, not part of the roll
    def go():
        L = []; y = [1 + sum(len(r[1]) if r else 1 for r in ROLL)][0] * ST + ST // 2 + 10 - 1165
        for k in (0, 1):
            im = Image.new("RGBA", (W, H), INK_ + (0,)); d = ImageDraw.Draw(im)
            if k == 0: t = "hope you enjoyed it"; d.text((XN, y + 13), t, font=BOLD(39), fill=INK_ + (255,), anchor="ls"); g = smile(46); im.alpha_composite(g, (int(XN + BOLD(39).getlength(t)) + 16, y - 23))
            else: d.text((XN, y + ST - 4 + 11), "(made by an amateur!!)", font=REG(33), fill=(196, 176, 146, 255), anchor="ls")
            a = np.asarray(im).astype(np.float32)[:, 1090:] / 255; L.append(np.dstack([a[..., 2::-1] * a[..., 3:], a[..., 3:]]))
        return L
    return mk("last", go)
def one(i):
    t_ = i; i = i if i < 510 else max(510, i - WAIT)
    lamp = 0. if i < LAMP or i >= CLICK + 3 else {LAMP: .55, LAMP + 1: .10, LAMP + 2: .75, LAMP + 3: .35, CLICK: .0, CLICK + 1: .22, CLICK + 2: 0.}.get(i, 1.); eyes = ss(30, 36, i) if i < 60 else (1. if i < OFF else {OFF + 1: .5}.get(i, 0.))
    z = 1 + .045 * ss(24, 540, i) + .42 * ez(np.clip((i - 540) / 75., 0, 1)); AX, AY = 1018, 800; QX, QY = AX - 40 * ez(np.clip((i - 540) / 75., 0, 1)), AY - 105 * ez(np.clip((i - 540) / 75., 0, 1))
    if i >= CLICK + 5: z, AX, AY, QX, QY = 2.6 + .10 * (i - CLICK) / 95., 1022, 795, 960, 540  # dark. close to him
    P = lambda x, y: ((x - AX) * z + QX, (y - AY) * z + QY)
    c = clip(i); x0, y0 = SCX - SW_ // 2, SCY - SH_ // 2
    if lamp > 0:
        lit = lit_()
        for a, b, p, sp, r in MOTE:  # dust in the light
            my = 230 + (b * 560 + t_ * (.25 + .35 * sp)) % 560; mx = 903 + (a - .5) * (300 + .8 * (my - 230)) + 14 * math.sin(t_ * .03 + p * 6.28); w = math.sin(math.pi * (my - 230) / 560.) * (.10 + .16 * r); x_, y_ = int(mx), int(my); lit[y_ - 6:y_ + 7, x_ - 6:x_ + 7] += (np.exp(-(np.mgrid[-6:7, -6:7] ** 2).sum(0) / (2 * (1.1 + r) ** 2)) * w)[..., None] * np.float32([.55, .8, 1.])
        f = (lit * lamp).astype(np.float32)
    else: f = np.zeros((H, W, 3), np.float32)
    if i < CLICK: f = f + GLOW() * c.mean((0, 1))
    f[y0:y0 + 437, x0:x0 + 724] = c * .96 * (lamp if i >= CLICK else ss(24, 30, i))
    f = cv2.warpAffine(f.astype(np.float32), np.float32([[z, 0, QX - AX * z], [0, z, QY - AY * z]]), (W, H), flags=cv2.INTER_LINEAR)
    # ---- him and the cord
    g = act_(i, t_); k = .35 * z; gx, gy = P(1022, 992); hang = 584 <= i + 0 and g >= 84 and g < 102; pull = 30 * ss(594, 600, i) * (1 - ss(603, 606, i)); CY = 590 + pull; ex, ey = P(1032, CY); ax, ay = P(1032, 188)
    if 79 <= g < 106 and i >= 552:
        h = hands("cred", max(84, min(100, g // 2 * 2)), 0, 0, k, False); mx, my = (h[0][0] + h[1][0]) / 2, (h[0][1] + h[1][1]) / 2; u = ss(80, 84, g) * (1 - ss(102, 106, g)); gx, gy = mix(gx, ex - mx, u), mix(gy, ey - 8 * z - my, u ** .8 if g < 90 else u)
    if lamp > 0:
        sw = 5 * math.sin(t_ * .045) * (1 - ss(562, 580, i)); ex += sw * z; [cv2.line(f, tuple(int(v * 8) for v in (ax, ay)), tuple(int(v * 8) for v in (ex, ey)), tuple(float(v) * lamp for v in col), max(1, int(round(w * z))), cv2.LINE_AA, 3) for col, w in (((.02, .02, .03), 7), ((.36, .52, .64), 3))]; r = int(9 * z); [cv2.circle(f, (int(ex * 8), int((ey + 6 * z) * 8)), r * 8, tuple(float(v) * lamp for v in col), t, cv2.LINE_AA, 3) for col, t in (((.30, .48, .62), -1), ((.02, .02, .03), 2))]
        q = c.mean((0, 1)) * (1 if i < 492 else 0)
    an, ag = pose(i, g, t_); u = body(an, ag // 2 * 2, gx, gy, k, L0=(.62, .86, 1.04), L1=(.34, .38, .42))
    if lamp > 0: f = K.shade(f, gx, P(0, 992)[1], k * (1 if g < 80 or g > 104 else .8))
    m_ = int(60 * z); X0, X1, Y0, Y1 = max(0, int(gx - 560 * k) - m_), min(W, int(gx + 560 * k) + m_), max(0, int(gy - 1090 * k) - m_), min(H, int(gy + 90 * k) + m_); u = u[Y0:Y1, X0:X1]; al = u[..., 3:]; b = np.clip(u[..., :3] / np.maximum(al, 1e-3), 0, 1).astype(np.float32); b = post.blush(b, simple(b)); lime = np.clip((b[..., 1] - np.maximum(b[..., 0], b[..., 2] * .9) - .12) / .12, 0, 1)[..., None]; b = b * (lamp * (1 - lime) + eyes * lime)
    e = (b * lime * al).astype(np.float32); f = f.astype(np.float32); f[Y0:Y1, X0:X1] = f[Y0:Y1, X0:X1] * (1 - al) + b * al + cv2.GaussianBlur(e, (0, 0), 14 * z) * (.35 if lamp > 0 else .75)
    # ---- the names
    if 30 < i < 548:
        s, o_, fr = mk("strip2", lambda: strip()[:, 1090:]), off(i), 1 - ss(530, 546, i); o = np.zeros((H, W - 1090, 4), np.float32); q0 = math.floor(o_); d = o_ - q0; a, bb = max(0, -q0), min(H, s.shape[0] - q0 - 1)
        if bb > a: o[a:bb] = s[a + q0:bb + q0] * (1 - d) + s[a + q0 + 1:bb + q0 + 1] * d
        for w_, a in zip(last_words() if t_ > 480 else [], (ss(484, 498, t_), ss(504, 518, t_))): o = o * (1 - w_[..., 3:] * np.float32(a)) + w_ * np.float32(a)
        o = o * EDGE() * np.float32(fr); f[:, 1090:] = f[:, 1090:] * (1 - o[..., 3:]) + o[..., :3] + cv2.GaussianBlur(o[..., :3], (0, 0), 9) * .22
    f = f + small(np.maximum(f - .55, 0), 22) * .5; f = np.clip(f * VIN() + GR(t_ // 2 % 12) * np.float32(.010 if lamp > 0 else .004 * (i < OFF + 6)), 0, 1); f[:60] = 0; f[-60:] = 0; return (f * 255 + .5).astype(np.uint8)
if __name__ == "__main__":
    if a_[0] == "still": f = np.clip(still(float(a_[1]), float(a_[2]), int(a_[4]) if len(a_) > 4 else 0), 0, 1); f[:60] = 0; f[-60:] = 0; cv2.imwrite(a_[3], (f * 255 + .5).astype(np.uint8))
    if a_[0] == "one": cv2.imwrite(a_[2], one(int(a_[1])))
    if a_[0] == "run":
        p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "bgr24", "-s", "1920x1080", "-r", "24", "-i", "-", "-threads", "2", "-c:v", "libx264", "-preset", "fast", "-crf", "14", "-pix_fmt", "yuv420p", a_[3]], stdin=subprocess.PIPE)
        for i in range(int(a_[1]), int(a_[2])): p.stdin.write(one(i).tobytes()); [D.ACT.pop(q) for q in list(D.ACT)[:-14]]  # poses are 37 MB each
        p.stdin.close(); sys.exit(p.wait())
