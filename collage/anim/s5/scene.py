"""scene 5, july: the duel.  python3 s5/scene.py a b c ..   (frames in s5/raw, colour and bars come later in post.py)
the graphs are his real numbers (kibitzer logbook D43 D52 D59 D60 D61 D63 D67). roku has to live on them"""
import importlib.util, json, os, sys
import cv2, numpy as np
from PIL import Image, ImageDraw, ImageFont
S5 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(S5); _s = importlib.util.spec_from_file_location("cut4", A + "/s4/cut.py"); C = importlib.util.module_from_spec(_s); _s.loader.exec_module(C)
M, W, H, ss, view, xx, yy, VIG, math, plane, dust, lens = [getattr(C, n) for n in "M W H ss view xx yy VIG math plane dust lens".split()]
cv2.setNumThreads(2); D5 = A + "/../s05_duel/"; R = S5 + "/raw"
LEN = dict(a=72, az=84, b=108, c=106, d=80, e=30, f=66, g=56, h=62, i=76, j=130, k=94, l=176, m=84, ma=202, mb=72, mz=96, n=138)
def save(k, i, f): cv2.imwrite(f"{R}/{k}_{i:03d}.png", (np.clip(f, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def rd(n):
    a = cv2.imread(D5 + "final/" + n + ".png", -1).astype(np.float32) / 255
    if a.shape[2] == 4: a[..., 3] = np.clip((a[..., 3] - .55) / .4, 0, 1); a[..., :3] *= a[..., 3:]
    return a
def real(n): return cv2.imread(D5 + "real/" + n + ".jpg").astype(np.float32) / 255
def over(f, u): return f * (1 - np.clip(u[..., 3:], 0, 1)) + u[..., :3]
def warp(im, k, ax, ay, x, y, rot=0., flip=False, sx=1., sy=1.):  # art point (ax, ay) lands on (x, y)
    c, s = math.cos(rot), math.sin(rot); q = -1 if flip else 1; m = np.float32([[c * k * q * sx, -s * k * sy, 0], [s * k * q * sx, c * k * sy, 0]]); m[0, 2] = x - m[0, 0] * ax - m[0, 1] * ay; m[1, 2] = y - m[1, 0] * ax - m[1, 1] * ay; return cv2.warpAffine(im, m, (W, H), flags=cv2.INTER_AREA if k < .9 else cv2.INTER_LINEAR)
ACT = {}
def act(n, i, src="s5"):
    f = i // 2 * 2
    if (n, f) not in ACT: a = cv2.imread(f"{A}/{src}/acts/{n}_{f:03d}_ink.png", -1).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]; ACT[n, f] = a
    return ACT[n, f]
def roku(f, n, i, x, y, k, rot=0., flip=False, shade=True, pivot=1080, src="s5", tint=None, sx=1., sy=1.):
    if shade: f = f * (1 - .55 * np.exp(-((xx - x) / (330 * k)) ** 2 - ((yy - y) / (34 * k)) ** 2)[..., None])
    u = warp(act(n, i, src), k, 1024, pivot, x, y, rot, flip, sx, sy)
    if tint is not None:
        g = u[..., :3].mean(2, keepdims=True); b = np.clip((u[..., 0] - np.maximum(u[..., 1], u[..., 2]) * 1.25 - .10) / .12, 0, 1)[..., None]; u = np.dstack([g * np.float32(tint) * (1 - b) + u[..., :1] * np.float32([.22, .68, .90]) * b, u[..., 3:]])  # the medal is blue in his drawings, here it becomes gold
    return over(f, u)
FT = {}
def font(s, b="SemiBold"):
    if (s, b) not in FT: FT[s, b] = ImageFont.truetype(os.path.expanduser(f"~/.local/share/fonts/JetBrainsMonoNerdFont-{b}.ttf"), s)
    return FT[s, b]
def text(im, s, x, y, size, col=(.90, .93, .95), a=1., anchor="mm", b="SemiBold"):
    f = font(int(size), b); w = int(f.getlength(s)) + 20; h = int(size * 1.6); t = Image.new("L", (w, h), 0); ImageDraw.Draw(t).text((w // 2, h // 2), s, font=f, fill=255, anchor="mm"); t = np.asarray(t).astype(np.float32)[..., None] / 255 * a; x0 = int(x - (w / 2 if anchor[0] == "m" else 10)); y0 = int(y - h / 2)
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(im.shape[1], x0 + w), min(im.shape[0], y0 + h)
    if X1 > X0 and Y1 > Y0: t = t[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; im[Y0:Y1, X0:X1] = im[Y0:Y1, X0:X1] * (1 - t) + np.float32(col) * t
    return im
# ---------- the graph as a landscape ----------
INKB = np.float32([.055, .043, .040]); ROCK = np.float32([.17, .145, .14])
class Graph:  # points in world px. everything is drawn through the camera so lines stay sharp
    def __init__(s, pts, labels, xl, title, y0, grid=()): s.p, s.l, s.xl, s.t, s.y0, s.g = [np.float32(q) for q in pts], labels, xl, title, y0, grid
    def y(s, x): return float(np.interp(x, [q[0] for q in s.p], [q[1] for q in s.p]))
    def cam(s, cx, cy, z): s.z = z; s.ox, s.oy = 960 - cx * z, 540 - cy * z; return s
    def X(s, x, y): return x * s.z + s.ox, y * s.z + s.oy
    def draw(s, upto=1e9, flags=(), title=True, back=True, f=None, x0=None, xe=None):
        z = s.z
        if back:
            f = np.zeros((H, W, 3), np.float32) + INKB; f += np.exp(-((xx - 1250) / 900) ** 2 - ((yy - 260) / 620) ** 2)[..., None] * np.float32([.050, .062, .080])
            for v, gy in s.g: _, Y = s.X(0, gy); cv2.line(f, (0, int(Y)), (W, int(Y)), (.13, .115, .11), 2, cv2.LINE_AA); 0 < Y < H and text(f, v, 76, Y - 22, 28, (.46, .46, .48))
        P = [q for q in s.p if q[0] <= upto]
        if upto < s.p[-1][0]: P.append(np.float32([upto, s.y(upto)]))
        if len(P) < 2: return f
        L = np.float32([s.X(*q) for q in P]); poly = np.vstack([L, [L[-1][0], H + 400], [L[0][0], H + 400]]); m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32(poly * 8)], 1., cv2.LINE_AA, 3)
        d = np.clip((yy - np.interp(xx[0], L[:, 0], L[:, 1])[None, :]) / (620 * z), 0, 1); hatch = ((xx - s.ox * 1. + (yy - s.oy)) / (26 * max(z, .4)) % 1 < .10) * .035 * (1 - d); f = f * (1 - m[..., None]) + ((ROCK * (1 - .80 * d[..., None])) + hatch[..., None]) * m[..., None]
        cv2.polylines(f, [np.int32(L * 8)], False, (.02, .015, .015), int(max(4, 20 * z)), cv2.LINE_AA, 3); cv2.polylines(f, [np.int32(L * 8)], False, (.80, .88, .92), int(max(2, 9 * z)), cv2.LINE_AA, 3)
        for j, q in enumerate(s.p):
            if q[0] > upto + 1: break
            X, Y = s.X(*q); cv2.circle(f, (int(X), int(Y)), int(17 * z) + 2, (.02, .015, .015), -1, cv2.LINE_AA); cv2.circle(f, (int(X), int(Y)), int(12 * z) + 1, (.80, .88, .92), -1, cv2.LINE_AA)
            st = (s.p[j + 1][1] - q[1]) / max(1, s.p[j + 1][0] - q[0]) if j + 1 < len(s.p) else 0; pv = (q[1] - s.p[j - 1][1]) / max(1, q[0] - s.p[j - 1][0]) if j else 0; X += (-95 if st > .7 else 150 if pv < -.7 else 0) * max(z, .62); s.l[j] and text(f, s.l[j], X, Y + 62 * max(z, .62), max(38, 50 * z)); s.xl[j] and text(f, s.xl[j], X, Y + 112 * max(z, .62), max(26, 28 * z), (.55, .56, .58))
        for j, a in flags: s.flag(f, *s.p[j], a)
        if title and s.t: T_ = s.t.split("|"); text(f, T_[0], 118, 128, 40, anchor="lm"); len(T_) > 1 and text(f, T_[1], 118, 178, 27, (.58, .60, .62), anchor="lm"); 
        return f
    def flag(s, f, x, y, a, wave=0.):  # pops up, wobbles
        z = s.z; X, Y = s.X(x, y); h = 210 * z * a; cv2.line(f, (int(X), int(Y)), (int(X), int(Y - h)), (.02, .015, .015), int(16 * z) + 3, cv2.LINE_AA); cv2.line(f, (int(X), int(Y)), (int(X), int(Y - h)), (.36, .52, .66), int(9 * z) + 1, cv2.LINE_AA)
        w = 120 * z * min(a, 1); p = np.int32([[X, Y - h], [X + w, Y - h + 34 * z + 8 * z * math.sin(wave)], [X, Y - h + 70 * z]]); cv2.fillPoly(f, [p], (.16, .92, .72), cv2.LINE_AA); cv2.polylines(f, [p], True, (.02, .015, .015), max(2, int(6 * z)), cv2.LINE_AA)
def spring(t): return 0 if t < 0 else [.45, 1.18, .90, 1.05, .98, 1.][min(int(t), 5)]
def puff(f, x, y, t, k=1., n=9, seed=1):  # little dust
    if 0 <= t < 12:
        L = np.zeros((H, W), np.float32); r = np.random.default_rng(seed)
        for a, v, s in zip(r.uniform(-math.pi, 0, n), r.uniform(9, 26, n), r.uniform(10, 26, n)): cv2.circle(L, (int(x + math.cos(a) * v * t ** .8 * k), int(y + math.sin(a) * v * .45 * t ** .8 * k)), int(s * k * (1 - t / 13)) + 1, 1., -1, cv2.LINE_AA)
        f = f * (1 - .75 * L[..., None]) + L[..., None] * np.float32([.36, .38, .41])
    return f
# ---------- the room ----------
def quad(f, im, q, lit=1.):
    h, w = im.shape[:2]; m = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(q)); a = cv2.warpPerspective(im, m, (f.shape[1], f.shape[0]), flags=cv2.INTER_AREA); k = cv2.warpPerspective(np.ones((h, w), np.float32), m, (f.shape[1], f.shape[0]))[..., None]; return f * (1 - k) + a * lit * k
def screen(f, im, q, z, cx, cy, px=(960, 540), lit=1.):  # a page on the laptop, laid in after the zoom so it stays sharp
    k = W / 2048 * z; P = (np.float32(q) - np.float32([cx, cy])) * k + np.float32(px); w = np.hypot(*(P[1] - P[0])); n = min(1., 1.25 * w / im.shape[1]); im = cv2.resize(im, None, fx=n, fy=n, interpolation=cv2.INTER_AREA) if n < 1 else im; h, w = im.shape[:2]; m = cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), np.float32(P))
    a = cv2.warpPerspective(im, m, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); e = np.full((h, w), 1., np.float32); a_ = cv2.warpPerspective(e, m, (W, H), flags=cv2.INTER_LINEAR)[..., None]; return f * (1 - a_) + (a * lit) * a_
def inset(q, d=5): c = np.float32(q).mean(0); return [[x + d * np.sign(c[0] - x), y + d * np.sign(c[1] - y)] for x, y in q]
CL = Graph([(300 + 620 * j, 1500 - 1500 * v) for j, v in enumerate((.25, .35, .65, .775, .825))], ["25%", "35%", "65%", "78%", "83%"], ["20 million", "40 million", "60 million", "80 million", "100 million"], "score against the same opponent|by chess positions studied", 1500, [(f"{v:.0%}", 1500 - 1500 * v) for v in (0, .25, .5, .75, 1.)])
SCR = [[1083, 215], [1851, 215], [1844, 637], [1089, 637]]
LOW = [[1084, 209], [1846, 209], [1847, 646], [1087, 646]]
def sneak(f, n, i, x, y, k, rot=0., shade=True):  # his back to us. dark, the screen in front of him only catches the edges. out of focus while he is close
    if shade: f = f * (1 - .70 * np.exp(-((xx - x) / (330 * k)) ** 2 - ((yy - y) / (38 * k)) ** 2)[..., None])
    u = warp(act(n, i, "s6"), k, 1024, 1080, x, y, rot); c = u[..., :3]; own = np.clip((c[..., 1] - c[..., 0] - .35) / .15, 0, 1)[..., None]; w = np.clip(.5 + (xx - x) / (420 * k), 0, 1)[..., None]; u = np.dstack([c * ((np.float32([.44, .50, .60]) * (1 - w) + np.float32([.86, .74, .66]) * w) * (1 - own) + own), u[..., 3:]]); b = 3.2 * max(0, k - .75) / .3; return over(f, cv2.GaussianBlur(u, (0, 0), b) if b > .5 else u)
def a_():  # everyone sleeps except one. we follow him from behind, past the sleeper, into the screen
    base = cv2.imread(A + "/../s06_replied/final/desk_low.png")[..., :3].astype(np.float32) / 255; pg = np.clip(cv2.imread(D5 + "real/repo_a.jpg").astype(np.float32) / 255 * 1.12, 0, 1)
    for i in range(LEN["a"]):
        t = ss(40, 71, i); t = t * t * (1.6 - .6 * t); z = 1.0 + .06 * i / 71 + 1.62 * t; cx, cy = 1024 + (1466 - 1024) * min(1, t * 1.25), 576 + (427 - 576) * min(1, t * 1.25); f = screen(view(base, z, cx, cy, px=(960, 540)), pg, inset(LOW, 4), z, cx, cy, (960, 540), .70 + .30 * ss(4, 20, i)); W_ = lambda x, y: (960 + (x * 1.0667 - cx) * z * .9375, 540 + (y * 1.0667 - cy) * z * .9375)
        u = min(1., i / 40.); u = u + .06 * math.sin(2 * math.pi * u); k = .98 - .52 * u
        if i < 41: x, y = W_(985 + 275 * u, 1420 - 522 * u ** .75); f = sneak(f, "sneak", i % 24, x, y, k)
        elif i < 60: q = (i - 41) / 18.; x, y = W_(1260 + 113 * q, 898 - 470 * q); f = sneak(f, "leap", i % 12, x, y - 330 * q * (1 - q), .46 * z * (1 - .90 * q ** 1.5), rot=.5 * q, shade=False)
        if 57 <= i < 64: x, y = W_(1373, 400); f = f + np.exp(-((xx - x) / 260) ** 2 - ((yy - y) / 170) ** 2)[..., None] * np.float32([.05, .22, .16]) * (1 - (i - 57) / 7.)
        save("a", i, dust(f, i, 0, 1100) * VIG)
def small(f, t): return text(f, t, 118, 985, 24, (.42, .43, .45), anchor="lm")
def foe(f, x, y, k, face=0, flip=False, lit=1.):  # the opponent: a dark pawn, never in a hurry
    f = f * (1 - .55 * np.exp(-((xx - x) / (300 * k)) ** 2 - ((yy - y) / (34 * k)) ** 2)[..., None]); u = act("foe", face).copy(); u[..., :3] *= lit; return over(f, warp(u, k, 1024, 1080, x, y, flip=flip))
def az_():  # he does not know anything yet. white, two moves, mated
    b = chess.Board(); mv = [chess.Move.from_uci(u) for u in ("f2f3", "e7e5", "g2g4", "d8h4")]; fl = floor(560, 1., 960); i = 0; at_ = [10, 20, 30, 41]
    for i in range(LEN["az"]):
        q = sum(i >= t + 7 for t in at_); bb = chess.Board(); [bb.push(m) for m in mv[:q]]; now = next((k for k, t in enumerate(at_) if t <= i < t + 7), None); hot = [mv[q - 1].from_square, mv[q - 1].to_square] if q else None; im = board(bb, mv[now] if now is not None else None, (i - at_[now] + 1) / 7. if now is not None else 1., hot=hot); mate = i - 48
        f = fl.copy(); f = foe(f, 1560, 800, .74, 2 if mate >= 3 else 0); z = 1 + .05 * i / 83; f = M.put(f, np.dstack([im, np.ones(im.shape[:2], np.float32)]), (960, 700), 640 * z, (.62, 0, 0), 1., 34)
        f = roku(f, "speech", i % 24, 350, 990, .62) if mate < 0 else roku(f, "coyote", 0, 350, 990, .62) if mate < 4 else roku(f, "read", min(29, 14 + mate - 4), 350, 990, .62, src="s4") if mate < 20 else roku(f, "staredown", 34, 350, 990, .62)
        save("az", i, dust(f, i, 300, 1700, 60, 700, .5) * VIG)
THUMB = {}
def thumb(n):  # one page of one game he studied: a real position from his tournament file
    if not THUMB: G = games(); r_ = np.random.default_rng(3); [THUMB.__setitem__(q, cv2.resize(position(G[int(r_.integers(len(G)))], int(r_.integers(12, 40))), (150, 150), interpolation=cv2.INTER_AREA)) for q in range(12)]
    return THUMB[n % 12]
def position(g, n): b = g.board(); [b.push(m) for m in list(g.mainline_moves())[:n]]; return board(b, S=60)
def b_():  # the climb. every step up is another pile of games
    n0 = 78.; h0, h1 = [int(q) for q in os.environ.get("PART", "0,2").split(",")]
    for i in range(LEN["b"] * h0 // 2, LEN["b"] * h1 // 2):
        u = np.clip((i - 4) / n0, 0, 1); xr = 300 + 2480 * u; y = CL.y(xr); end = ss(84, 102, i); lead = ss(0, 12, i)
        cx = (xr + 150) * (1 - end) + 1720 * end; cy = (y - 130) * (1 - end) + 690 * end; z = .98 * (1 - end) + .54 * end; z = .54 + (z - .54) * lead if i < 12 else z; cx = 1500 + (cx - 1500) * lead if i < 12 else cx; cy = 760 + (cy - 760) * lead if i < 12 else cy
        fl = [(j, spring(i - (4 + n0 * j / 4.) - 1)) for j in range(4) if i > 4 + n0 * j / 4. + 1]; CL.cam(cx, cy, z); f = CL.draw(flags=fl); sl = (CL.y(xr + 20) - CL.y(xr - 20)) / 40.; X, Y = CL.X(xr, y); k = .44 * z / .98
        FX, FY = CL.X(3060, 1500 - 1500 * .87); m_ = CL.X(3420, 0)[0]; cv2.rectangle(f, (int(CL.X(2920, 0)[0]), int(FY)), (int(m_), H), (.09, .075, .072), -1); cv2.line(f, (int(CL.X(2920, 0)[0]), int(FY)), (int(m_), int(FY)), (.45, .50, .54), max(2, int(7 * z)), cv2.LINE_AA); f = foe(f, FX, FY + 3, .56 * z / .98, 0 if i < 88 else 4)
        for j in range(4):  # pages fly into the backpack
            jx = 300 + 620 * j + 330; t0 = 4 + n0 * (j + .53) / 4.
            for q in range(5):
                v = (i - (t0 - 9 + q * 2)) / 7.
                if -3 < v < 1: v = max(0, v); hx, hy = CL.X(jx - 60 + 80 * q, CL.y(jx) - 420 - 46 * (q % 2)); hx, hy = hx + (X - 60 * z - hx) * v ** 2, hy + (Y - 230 * z - hy) * v ** 2; f = M.put(f, np.dstack([thumb(j * 5 + q), np.ones((150, 150), np.float32)]), (hx, hy), 116 * z * (1 - .72 * v ** 2), (0, 0, .12 * (q - 2) + 1.6 * v ** 2), 1., 6)
        if u < 1: f = roku(f, "hike", int(i * 1.5) % 24, X, Y + 4, k, rot=sl * .35)
        else: q = i - 83; f = roku(f, "nod", min(47, 27 + q), X, Y + 4, k * 1.25, src="s4"); CL.flag(f, 2780 - 95, CL.y(2685), spring(q - 4), q * .5) if q > 4 else None
        save("b", i, dust(f, i, 200, 1800, 60, 700, .4) * VIG)
G2 = Graph([(0, 700), (900, 700), (1500, 1300), (2600, 1300)], ["", "78%", "63%", ""], ["", "old brain", "new brain", ""], "", 1500, [(f"{v:.0%}", 700 + (.775 - v) * 4000) for v in (.80, .75, .70, .65, .60)])
def c_():  # the medal, then the ground
    v = np.zeros((560, 1300, 3), np.float32) + np.float32([.80, .87, .90]); ink = (.13, .11, .12); text(v, "practice test: who is winning?", 50, 70, 46, ink, anchor="lm", b="Bold"); text(v, "mistakes", 50, 150, 34, (.36, .35, .36), anchor="lm")
    for q, (n_, w_, c_) in enumerate((("old brain", 800, (.45, .43, .44)), ("new brain", 389, (.20, .52, .38)))): text(v, n_, 50, 235 + 110 * q, 38, ink, anchor="lm"); cv2.rectangle(v, (330, 205 + 110 * q), (330 + w_, 265 + 110 * q), c_, -1)
    text(v, "half the mistakes!", 745, 345, 42, (.13, .40, .28), anchor="lm", b="Bold"); text(v, "value head error, 0.0403 to 0.0196", 50, 500, 26, (.50, .50, .50), anchor="lm"); lamp = rd("asleep")[..., :3]; bg = M.blur(view(lamp, 1.5, 700, 420), 24) * .34
    for i in range(44):
        t = i / 43.; f = plane(bg.copy(), v, (690 + 20 * t, 500), 1080 * (1 + .05 * t), -.20, .03, 0, -1); f = roku(f, "medal", min(35, i), 1520, 968, .80); f = dust(f, i, 0, 1300); gl = max(0, 1 - abs(i - 24) / 3.); X, Y = 1532, 660; cv2.line(f, (int(X - 60 * gl), Y), (int(X + 60 * gl), Y), (.9, 1, 1), 3, cv2.LINE_AA) if gl > .1 else None; cv2.line(f, (X, int(Y - 60 * gl)), (X, int(Y + 60 * gl)), (.9, 1, 1), 3, cv2.LINE_AA) if gl > .1 else None; save("c", i, lens(f, 5 * (1 - ss(0, 4, i))) * VIG)
    for i in range(62):  # the same version, in a real game
        gap = ss(3, 9, i); xr = 1010; P = [(0, 700), (900, 700), (900 + 600 * 1., 700 + 600 * gap), (2600, 700 + 600 * gap)]; G2.p = [np.float32(q) for q in P]; fall = max(0, i - 40); fy = min(1.7 * fall * fall, 1300 - 6 - 700 + 40); hit = fall > 0 and 1.7 * fall * fall >= 640; th = 40 + math.ceil(math.sqrt(640 / 1.7))
        cy = 700 - 60 + min(520, max(0, fy - 120)); G2.cam(xr + 120, cy, .90); f = G2.draw(title=False); X, Y = G2.X(xr, 700)
        if i < 40: f = roku(f, "medal", 35, X, Y + 4, .52) if i < 4 else roku(f, "coyote", min(39, i - 4), X, Y + 4, .52, shade=False)
        else:
            gx = xr; gy = G2.y(gx); land = G2.X(gx, gy)
            if G2.X(0, 700 + 1.7 * fall * fall)[1] < land[1]: f = roku(f, "fall", i % 12, X, G2.X(0, 700 + 1.7 * fall * fall)[1], .52, shade=False, rot=.05 * fall)
            else: s_ = i - 40 - math.ceil(math.sqrt((gy - 700) / 1.7)); Xs = gx + min(430, 34 * s_); p_ = G2.X(Xs, G2.y(Xs)); f = roku(f, "squash" if 0 else "fall", i % 12, p_[0], p_[1] - 40, .52, rot=1.15, shade=False, pivot=780); f = puff(f, *land, s_, 1.4)
        text(f, "score against the same opponent", 118, 128, 40, a=1 - ss(46, 50, i), anchor="lm"); w20 = 15.5 - 3. * ss(5, 38, i)
        for q in range(20): px_ = 1330 + 24.5 * q; cv2.circle(f, (int(px_), 128), 9, (.24, .23, .23), -1, cv2.LINE_AA); g_ = min(1, max(0, w20 - q)); g_ > .1 and cv2.circle(f, (int(px_), 128), int(9 * g_), (.80, .88, .92), -1, cv2.LINE_AA)
        text(f, "points from 20 real games", 1560, 176, 28, (.55, .56, .58)); save("c", 44 + i, dust(f, i, 200, 1800, 60, 700, .4) * VIG)
def d_():  # july 10. three ideas, one day
    S = 2600; Y0 = 1000; seg = [("preference repair", .294, .153), ("gumbel search", .287, .250), ("grpo", .294, .275)]; gs = []
    PL = {"preference repair": "learn what a teacher prefers", "gumbel search": "add some luck to the search", "grpo": "chase the reward"}
    for j, (n, a, b) in enumerate(seg): x = 300 + 1500 * j; ya, yb = Y0 - a * S, Y0 - b * S; gs.append((n, Graph([(x - 260, ya), (x + 160, ya), (x + 760, yb), (x + 980, yb)], ["", f"{a * 100:.0f}%", f"{int(b * 100 + .5)}%", ""], [""] * 4, "", 0, [(f"{v:.0%}", Y0 - v * S) for v in (.10, .15, .20, .25, .30)])))
    key = [(0, 26), (26, 52), (52, 80)]; cal = M.cal(7, 10)
    for i in range(LEN["d"]):
        j = 0 if i < 26 else 1 if i < 52 else 2; t = i - key[j][0]; n, g = gs[j]; x0 = g.p[0][0]; cx = 300 + 1500 * j + 330 + 1500 * (0 if j == 2 else ss(19, 26, t)); f = None
        for q, (n_, g_) in enumerate(gs):
            if abs(300 + 1500 * q + 330 - cx) < 1900: g_.cam(cx, 440, .92); f = g_.draw(f=f, back=f is None); X, Y = g_.X(300 + 1500 * q + 340, 0); text(f, PL[n_], X, 850, 46, (.84, .87, .90)); text(f, n_, X, 910, 28, (.48, .49, .51))
        w = lambda x: g.X(x, g.y(x)); xs = 300 + 1500 * j
        if j == 0:  # belly, bounce
            if t < 20: x = xs - 150 + 45 * t; X, Y = w(x); sl = .56 if xs + 160 < x < xs + 760 else 0; f = roku(f, "likes", 0, X, Y - 62, .46, rot=1.45 + sl, shade=False, pivot=915); f = puff(f, *w(x - 60), 2 + t % 3, .8, 5, t // 3)
            else: q = (t - 20) / 6.; X, Y = g.X(xs + 750 + 600 * q, g.y(xs + 750)); f = roku(f, "likes", i % 12, X, Y - 60 - 520 * q * (1 - q) - 60 * q, .46, rot=1.45 + 5 * q, shade=False, pivot=915)
        elif j == 1:  # still rolling
            if t < 20: x = xs - 150 + 45 * t; X, Y = w(x); f = roku(f, "dice", 4, X, Y - 118 - 36 * abs(math.sin(t * .7)), .46, rot=.48 * t, shade=False, pivot=880); f = puff(f, X, Y, 3 + t % 4, .8, 5, t // 4) if t % 5 < 2 else f
            else: q = (t - 20) / 6.; X, Y = g.X(xs + 750 + 600 * q, g.y(xs + 750)); f = roku(f, "dice", i % 12, X, Y - 118 - 520 * q * (1 - q) + 20 * q, .46, rot=9.6 + 3 * q, shade=False, pivot=880)
        else:  # stands up, walks on, walks off
            x = xs - 40 + 43 * t; lim = xs + 960
            if x < lim: X, Y = w(x); f = roku(f, "carrot", int(t * 2) % 24, X, Y + 4, .46)
            else: q = (x - lim) / 43.; X, Y = g.X(lim + 24 * q, g.y(xs + 900)); f = roku(f, "carrot", 0, X, Y + 4 + 26 * q * q, .46, rot=.03 * q, shade=False)
        text(f, "score against the same opponent", 118, 128, 40, anchor="lm")
        f = M.put(f, cal, (1690, 245 - 520 * ss(66, 74, i)), 300, (0, 0, .02), .85, 8) if i < 74 else f; save("d", i, f * VIG)
def e_():
    a = rd("wake_b")[..., :3]
    for i in range(LEN["e"]): t = i / 29.; f = view(a, 1.06 + .20 * ss(0, 1, t), 1010, 560, px=(960, 540)); f = f + f * np.exp(-((xx - 960) / 700) ** 2 - ((yy - 620) / 260) ** 2)[..., None] * np.float32([.30, .18, .06]) * ss(8, 16, i); save("e", i, lens(f, 10 * (1 - ss(0, 7, i))) * VIG)
G3 = Graph([(300 + 700 * j, 1500 - 1500 * v) for j, v in enumerate((.087, .287, .325, .825))], ["9%", "29%", "33%", "83%"], ["64", "128", "256", "512"], "score when he thinks longer|by positions checked before each move", 1500, [(f"{v:.0%}", 1500 - 1500 * v) for v in (0, .25, .5, .75, 1.)])
def f_():
    for i in range(LEN["f"]):
        x = 300 + 1400 * ss(0, 30, i) + 700 * ss(29, 41, i); y = G3.y(x); end = ss(44, 60, i); cx, cy, z = (x + 60) * (1 - end) + 1350 * end, (y - 160) * (1 - end) + 800 * end, .92 * (1 - end) + .60 * end; G3.cam(cx, cy, z); f = G3.draw(min(x + 4, 2401)); X, Y = G3.X(x, y); up = 90 * z + (0 if i < 42 else 3.2 * (i - 42) ** 2 * z); k = .50 * z / .92
        if 29 < i < 50: L = np.zeros((H, W), np.float32); r = np.random.default_rng(i // 2); [cv2.line(L, (int(X + q), int(Y - up + 120 + 260 * v)), (int(X + q - 22), int(Y - up + 220 + 420 * v)), .5, 3, cv2.LINE_AA) for q, v in zip(r.uniform(-150, 150, 9), r.uniform(0, 1, 9))]; f = f + L[..., None] * np.float32([.5, .55, .58])
        if Y - up > -500: f = roku(f, "fly", i % 12, X, Y - up + 26 * z * math.sin(i * .6), k, rot=.10 + (.18 if 29 < i < 42 else 0), shade=False)
        save("f", i, dust(f, i, 200, 1800, 60, 700, .4) * VIG)
# ---------- the hall of rivals ----------
def floor(yh, k=1., cx=960, dark=.30, cell=1.):  # a huge chessboard running away from us
    d = np.clip(yy - yh, 1, None); Z = 520. / d; Xw = (xx - cx) / d * 1.05; c = (np.floor(Xw * 1.6 / cell) + np.floor(Z * 5.2 / cell)) % 2; aa = np.clip(1 - Z * .055, 0, 1); t = (.5 + (c - .5) * aa)[..., None]; base = np.float32([.115, .105, .115]) * (1 - t) + np.float32([.24, .285, .33]) * t; light = np.exp(-((xx - cx) / 900) ** 2 - ((yy - 900) / 330) ** 2)[..., None]; f = np.zeros((H, W, 3), np.float32) + INKB * .8; f += np.exp(-((xx - cx) / 780) ** 2 - ((yy - yh + 40) / 420) ** 2)[..., None] * np.float32([.055, .072, .10]); return np.where((yy > yh)[..., None], base * (.18 + .95 * light) * k, f)
def plate(f, s, x, y, a=1., sub=None, size=54, w=None):
    w = w or (210 if sub is None else 300); cv2.rectangle(f, (int(x - w / 2), int(y - 40)), (int(x + w / 2), int(y + (40 if not sub else 78))), (.03, .025, .025), -1); cv2.rectangle(f, (int(x - w / 2), int(y - 40)), (int(x + w / 2), int(y + (40 if not sub else 78))), (.30, .40, .48), 3, cv2.LINE_AA); text(f, s, x, y, size, (.84, .90, .94), a, b="Bold"); sub and text(f, sub, x, y + 50, 26, (.55, .58, .60), a); return f
RV = [("2200", 196), ("2500", 484), ("2700", 800), ("2900", 1184), ("3100", 1692)]
def g_():
    r = rd("rivals"); fl = floor(690)
    for i in range(LEN["g"]):
        z = .86 - .045 * ss(0, 55, i); f = fl.copy(); X0 = 340; cols = [0, 353, 597, 991, 1368, 2048]
        for q in range(5):
            on = ss(2 + 5 * q, 5 + 5 * q, i); u = r.copy(); m = np.zeros(2048, np.float32); m[cols[q]:cols[q + 1]] = 1; u = u * m[None, :, None]; u[..., :3] *= .06 + .86 * on; k = .75; f = f * (1 - .5 * np.exp(-((xx - X0 - RV[q][1] * k) / 150) ** 2 - ((yy - 905) / 22) ** 2)[..., None]); f = over(f, warp(u, k, 0, 1120, X0, 905)); on > .5 and plate(f, RV[q][0] + " elo", X0 + RV[q][1] * k, 950, on, size=36, w=190)
        x, y, k = 185, 930, .33
        if i < 40: f = roku(f, "bow", min(39, max(0, i - 2)), x, y, k)
        else: t = ss(40, 46, i); f = roku(f, "bow", 38, x + 34 * t, y, k, rot=.95 * t * t); f = puff(f, x + 170, y, i - 45, .8, 7, 3)
        s = 1.04 + .05 * (1 - ss(0, 55, i)); f = cv2.warpAffine(f, np.float32([[s, 0, 960 * (1 - s)], [0, s, 600 * (1 - s)]]), (W, H), borderMode=cv2.BORDER_REPLICATE); save("g", i, dust(f, i, 300, 1800, 60, 800, .6) * VIG)
def duel(k, i, a, b, hit, name, frame, elo, sc, rx=560, x=1360, h=.70, dy=0, ground=940, off=0, fl=[None]):
    if fl[0] is None: fl[0] = floor(660, 1., 1100)
    f = fl[0].copy(); t = i - hit; im = b if t >= 0 else a; s = {0: 1.10, 1: .95, 2: 1.03}.get(t, 1.); f = f * (1 - .6 * np.exp(-((xx - x) / 220) ** 2 - ((yy - ground + 4) / 26) ** 2)[..., None]); f = over(f, warp(im, h, 1024, 1110, x, ground - (26 if t == 1 else 0), sx=2 - s, sy=s)); f = plate(f, elo + " elo", x + 330, 880, 1., sc, size=46); f = roku(f, name, frame, rx, ground + 26, .72); z = 1.02 + .0012 * i; f = cv2.warpAffine(f, np.float32([[z, 0, 960 * (1 - z)], [0, z, 560 * (1 - z)]]), (W, H), borderMode=cv2.BORDER_REPLICATE); return dust(f, i, 700, 1800, 60, 800, .5) * VIG
import chess, chess.pgn
PC = None
def games():
    f = open(D5 + "real/games.pgn"); G = []
    while (g := chess.pgn.read_game(f)): G.append(g)
    return G
def piece(p, S):
    global PC
    if PC is None: PC = {}
    if (p, S) not in PC: a = cv2.imread(D5 + "real/pieces.png", -1).astype(np.float32) / 255; q = "PNBRQKpnbrqk".index(p); a = a[:200, q * 200:q * 200 + 200]; a[..., :3] *= a[..., 3:]; PC[p, S] = cv2.resize(a, (S, S), interpolation=cv2.INTER_AREA)
    return PC[p, S]
def board(b, mv=None, u=1., S=130, flip=False, hot=None):  # one position. mv slides from its square to the next one, u = 0..1
    B = 34; n = 8 * S + 2 * B; im = np.zeros((n, n, 3), np.float32) + np.float32([.10, .13, .17]); XY = lambda q: ((7 - chess.square_file(q)) if flip else chess.square_file(q), chess.square_rank(q) if flip else 7 - chess.square_rank(q))
    for q in range(64): x, y = XY(q); c = np.float32([.70, .80, .85]) if (chess.square_file(q) + chess.square_rank(q)) % 2 else np.float32([.29, .40, .50]); im[B + y * S:B + y * S + S, B + x * S:B + x * S + S] = c * (np.float32([.72, 1.06, 1.02]) if hot and q in hot else 1)
    def put_(p, X, Y, k=1.):
        a = piece(p, int(S * k)); h = a.shape[0]; x0, y0 = int(round(X + S / 2 - h / 2)), int(round(Y + S / 2 - h / 2)); a = a[max(0, -y0):h - max(0, y0 + h - n), max(0, -x0):h - max(0, x0 + h - n)]; x0, y0 = max(0, x0), max(0, y0); t = im[y0:y0 + a.shape[0], x0:x0 + a.shape[1]]; t[:] = t * (1 - a[..., 3:]) + a[..., :3]
    for q, p in b.piece_map().items():
        if mv and (q == mv.from_square or (q == mv.to_square and u > .8)): continue
        x, y = XY(q); put_(p.symbol(), B + x * S, B + y * S)
    if mv:
        (x0, y0), (x1, y1) = XY(mv.from_square), XY(mv.to_square); e = u * u * (3 - 2 * u); p = b.piece_at(mv.from_square); s_ = p.symbol() if not (mv.promotion and u >= 1) else chess.Piece(mv.promotion, p.color).symbol(); put_(s_, B + (x0 + (x1 - x0) * e) * S, B + (y0 + (y1 - y0) * e) * S - 26 * math.sin(math.pi * e), 1 + .14 * math.sin(math.pi * e))
    return im
def play(k, i0, g, a, n, move=6, hold=3, last=10, flip=False, focus=None, z=(1.06, 1.22)):  # n plies of a real game, seen across the table
    b = g.board(); M_ = list(g.mainline_moves()); a = len(M_) + a if a < 0 else a; [b.push(m) for m in M_[:a]]; total = 6 + n * (move + hold) + last; bg = floor(420, .8); i = i0; hot = [b.peek().from_square, b.peek().to_square]; fx, fy = (0, 0) if focus is None else ((3.5 - focus[0]) * 70, (3.5 - focus[1]) * 62)
    def out(im, f_=0.):
        nonlocal i
        t = ss(0, 1, (i - i0) / total); zz = z[0] + (z[1] - z[0]) * t; f = M.put(bg.copy(), np.dstack([im, np.ones(im.shape[:2], np.float32)]), (960 + fx * t, 560 + fy * t), 960 * zz, (.50, .0, 0), 1., 40); f = f * (1.04 - .30 * np.clip((640 - yy) / 700, 0, 1))[..., None] * np.float32([.92, .96, 1.]) * (1 + f_); save(k, i, dust(f, i, 300, 1700, 60, 800, .4) * VIG); i += 1
    [out(board(b, flip=flip, hot=hot)) for _ in range(6)]
    for q in range(n):
        m = M_[a + q]
        for v in range(move): out(board(b, m, (v + 1) / move, flip=flip, hot=[m.from_square]))
        b.push(m); [out(board(b, flip=flip, hot=[m.from_square, m.to_square]), .10 if v == 0 else 0) for v in range(hold + (last if q == n - 1 else 0))]
    return i
def h_():  # game 55. he gives the queen, the knight takes hers back with check
    a, b = rd("ref_grandpa"), rd("grandpa_b"); G = games(); n = 0
    for i in range(8): save("h", i, duel("h", i, a, b, 99, "slam", i, "2200", "roku scores 82%", h=.66))
    i = play("h", 8, G[54], 43, 3, 5, 2, 5, flip=True, focus=(1.4, 1.2))
    for v in range(LEN["h"] - i): save("h", i + v, duel("h", v, a, b, 3, "slam", min(29, 8 + v), "2200", "game 55: won", h=.66))
def i_():  # game 115. rook in, pawn takes, new queen, mate
    a, b = rd("ref_librarian"), rd("librarian_d"); G = games()
    i = play("i", 0, G[114], -3, 3, 6, 2, 7, flip=True, focus=(4.5, .6))
    for v in range(LEN["i"] - i): save("i", i + v, duel("i", v, a, b, 20, "sneeze", min(33, v), "2500", "game 115: mate"))
def radial(f, cx, cy, i, col=(.92, .95, .98), n=70, r0=430, a=1.):  # speed lines, new ones every second frame
    r = np.random.default_rng(i // 2 + 9); L = np.zeros((H, W), np.float32)
    for q in r.uniform(0, 2 * math.pi, n): w = r.uniform(.004, .018); d = r0 * r.uniform(.9, 1.5); cv2.fillPoly(L, [np.int32([[cx + math.cos(q) * d * 1.5, cy + math.sin(q) * d], [cx + math.cos(q - w) * 2400, cy + math.sin(q - w) * 2400], [cx + math.cos(q + w) * 2400, cy + math.sin(q + w) * 2400]])], 1., cv2.LINE_AA)
    return f * (1 - L[..., None] * a) + L[..., None] * np.float32(col) * a
def impact(f): g = cv2.GaussianBlur(f.mean(2), (0, 0), 1.2); return np.repeat((1 - np.clip((g - .11) * 14, 0, 1))[..., None], 3, 2) * np.float32([.90, .94, .95])
def shake(f, a, i): return np.roll(np.roll(f, int(a * math.sin(i * 2.4)), 0), int(a * .6 * math.cos(i * 3.1)), 1) if a > .5 else f
def j_():  # 2700. a blade storm, and then game 98
    a, b, pw = rd("ref_fencer"), rd("fencer_b"), rd("fencer_p"); cap = cv2.VideoCapture(os.path.expanduser("~/dark-notion-folio/public/kibitzer/final-evaluation-game.mp4")); G = {}
    def shot(t):
        if t not in G: cap.set(0, int(t * 1000)); G[t] = cv2.resize(cap.read()[1], (2048, 1152), interpolation=cv2.INTER_CUBIC).astype(np.float32) / 255
        return G[t]
    for i in range(10): save("j", i, duel("j", i, a, b, 99, "staredown", 2, "2700", "roku scores 39%", h=.74))
    for v in range(12):  # the lunge comes at us
        t = 1 - (1 - min(1, v / 5.)) ** 3; f = np.zeros((H, W, 3), np.float32) + np.float32([.05, .04, .04]); f = radial(f, 1080, 470, v, (.34, .37, .40), 80, 380); k = .62 + .36 * t + .004 * v; f = over(f, warp(pw, k, 1024, 576, 960 + 300 * (1 - t), 540 - 160 * (1 - t))); f = impact(f) if v == 4 else f; save("j", 10 + v, f * VIG)
    rg = np.random.default_rng(12); cuts = [(rg.uniform(500, 1420), rg.uniform(330, 640), rg.uniform(-.62, .62)) for _ in range(15)]; fl = floor(660, 1., 960); far = warp(a, .46, 1024, 1110, 1560, 800)
    for v in range(30):  # every line lands a moment before you hear it
        f = over(fl.copy(), far); f = roku(f, "dodge", v, 960, 975, .78)
        if v >= 19:  # the hall itself has been cut
            for (x, y, th), o in zip(cuts[:3], (16, -12, 10)): side_ = ((yy - y) * math.cos(th) - (xx - x) * math.sin(th) > 0) & (yy < 690) & (np.abs(xx - 960) > 330); d = o * (1 - ss(24, 30, v)); f = np.where(side_[..., None], np.roll(f, int(d), 1), f)
        L = np.zeros((H, W), np.float32)
        for q, (x, y, th) in enumerate(cuts):
            u = v - 4 - q * .85
            if 0 <= u < 4 or v in (18, 19): l_ = 1500 if v < 18 else 2400; e_ = min(1, (u + 1) / 2.) if v < 18 else 1; dx, dy = math.cos(th) * l_, math.sin(th) * l_; p0 = (x - dx / 2, y - dy / 2); p1 = (x - dx / 2 + dx * e_, y - dy / 2 + dy * e_); w = [9, 6, 3, 1.5][int(u)] if v < 18 else 3; nx, ny = -math.sin(th) * w, math.cos(th) * w; m_ = ((p0[0] + p1[0]) / 2, (p0[1] + p1[1]) / 2); cv2.fillPoly(L, [np.int32([p0, (m_[0] + nx, m_[1] + ny), p1, (m_[0] - nx, m_[1] - ny)])], 1., cv2.LINE_AA)
        f = f * (1 - L[..., None]) + L[..., None] * np.float32([.97, .98, 1.]); f = impact(f) if v == 18 else f; save("j", 22 + v, shake(f, 9 if v == 19 else 4 if v == 20 else 0, v) * VIG)
    i = play("j", 52, games()[97], 66, 7, 4, 1, 0, focus=(3.2, .8), z=(1.02, 1.28))
    for v in range(24): f = view(shot(90), .86 + .0016 * v, 1024, 576, px=(960, 540)); save("j", i, f * np.float32([.86, .84, .82]) * (1 + .25 * (v == 0)) * VIG); i += 1
    for v in range(LEN["j"] - i): save("j", i + v, duel("j", v, a, b, 0, "slam", min(29, 16 + v), "2700", "game 98: 1-0", h=.74))
def k_():  # 2900. she does not blink. then the sentence
    c, pw = rd("judge_c"), rd("judge_p"); bg = floor(1200) * .8
    for i in range(34):
        if i < 8 or 18 <= i < 24: z = .98 + .003 * i + (.10 if i > 17 else 0); f = over(bg.copy(), warp(c, z, 1024, 520, 960, 505)); f = plate(f, "2900 elo", 1690, 900, 1., "roku scores 17%", size=46)
        else: j = i - 8 if i < 18 else 20 + (i - 24); sh = 3 * (-1) ** (i // 2) if j < 24 else 0; f = roku(floor(980).copy(), "staredown", min(35, 6 + j if i < 18 else j + 4), 960 + sh, 1310, 1.75, shade=False)
        save("k", i, f * VIG)
    for v in range(14): t = ss(0, 9, v); f = np.zeros((H, W, 3), np.float32) + INKB; f += np.exp(-((xx - 960) / 700) ** 2 - ((yy - 300) / 480) ** 2)[..., None] * np.float32([.07, .085, .11]); f = over(f, warp(pw, 1.02 - .06 * t, 1024, 1152, 960, 1085 + 90 * (1 - t))); f = impact(f) if v == 9 else f; save("k", 34 + v, shake(f, 6 if v in (10, 11) else 0, v) * VIG)
    fl = floor(640, 1., 960); T = [(630, 870, .80, 6, 0), (1290, 870, .80, 13, 0), (560, 1050, 1.14, 20, 1), (1360, 1050, 1.14, 27, 1)]
    for v in range(46):  # four towers. he is inside
        f = fl.copy(); sq = lambda g: ss(31, 38, v) * g
        def tower(f, x, y, k, h, fr):
            if v < h - 5: return f
            q = min(1, (v - h + 5) / 5.); xo = x + (sq(1) * (225 if fr else 60)) * (1 if x < 960 else -1); f = f * (1 - .6 * q * np.exp(-((xx - xo) / (210 * k)) ** 2 - ((yy - y) / 26) ** 2)[..., None]); f = over(f, warp(act("rook", 0), k, 1024, 1080, xo, y - 1500 * (1 - q * q), sy=1.12 if q < 1 else .95 if v == h else 1.)); return puff(f, xo, y, v - h, 1.7 * k, 11, h)
        for t_ in T[:2]: f = tower(f, *t_)
        f = roku(f, "flinch", min(39, v), 960, 965, .62)
        for t_ in T[2:]: f = tower(f, *t_)
        hit = [v - t_[3] for t_ in T if 0 <= v - t_[3] < 3]; f = shake(f, [12, 7, 3][hit[0]] if hit else 0, v); save("k", 48 + v, dust(f, v, 300, 1700, 60, 800, .5) * VIG)
ST = np.random.default_rng(21).uniform(0, 1, (420, 4))
def stars(i, k=1.):
    L = np.zeros((H, W), np.float32)
    for a, b, c, d in ST: r = (.12 + .88 * ((c + i * .0035 * (.4 + d)) % 1)) * 1350; q = a * 2 * math.pi; X, Y = 960 + math.cos(q) * r, 500 + math.sin(q) * r * .8; 0 < X < W and 0 < Y < H and cv2.circle(L, (int(X), int(Y)), 1 + int(2.6 * d * r / 1350), (.25 + .75 * b) * min(1, r / 380), -1, cv2.LINE_AA)
    return L[..., None] * np.float32([.92, .90, .86]) * k
def grid(i, yh, up):  # endless boards over and under, only their lines
    d = np.clip((yy - yh) * (-1 if up else 1), 1, None); Z = 520. / d * 5.2 + i * .10; X = (xx - 960) / d * 1.7; w = np.clip(520. / d * .055, .02, 1); e = lambda v, s: np.clip(1 - np.abs((v + .5) % 1 - .5) / s, 0, 1); g = np.maximum(e(Z, .035 + w * .5), e(X, .02 + w * .16)) * np.clip(1 - 520. / d * .10, 0, 1); c = (np.floor(X) + np.floor(Z)) % 2 * .10 * np.clip(1 - 520. / d * .10, 0, 1); return ((g * .42 + c) * (d > 1))[..., None] * np.float32([.80, .78, .74])
def void(i, td, seen=1.):  # his domain: endless boards, no floor
    f = np.zeros((H, W, 3), np.float32) + np.float32([.020, .012, .010]); f = f + stars(i) + grid(i, 560, 0) * .9 + grid(i, 470, 1) * .9; k = .92 + .0012 * i; u = warp(td, k, 1024, 420, 960, 372); f = f * (1 - .93 * seen * u[..., 3:]) + u[..., :3] * .36 * seen; ey = np.clip((u[..., :3].min(2) - .86) * 9, 0, 1)[..., None]; ey = ey * seen; f = f + ey * .8 + cv2.GaussianBlur(ey, (0, 0), 16)[..., None] * np.float32([.55, .60, .62]); return f
def l_():  # 3100. he only wanted to come a bit closer
    c = cv2.copyMakeBorder(rd("tea_b"), 0, 420, 0, 0, cv2.BORDER_REPLICATE); Y_, X_ = np.mgrid[0:1572, 0:2048].astype(np.float32); hm = np.zeros((1572, 2048), np.float32); cv2.ellipse(hm, (448, 870), (200, 185), 0, 0, 360, 1, -1); cv2.fillPoly(hm, [np.int32([(400, 900), (560, 900), (478, 1149), (346, 1149)])], 1); hm = cv2.GaussianBlur(hm, (0, 0), 7); hm[1148:] = 0
    c *= (1 - ss(930, 1130, Y_) * (1 - hm))[..., None]  # his robe goes down into the dark, there is no drawing below it
    ref, eye, td = rd("ref_tea"), rd("tea_eye")[..., :3], rd("tea_d"); fl = floor(700, 1., 900); shut = eye.copy(); m = ss(-120, 120, np.arange(2048, dtype=np.float32) - 1024)[None, :, None]; shut = eye * (1 - m) + eye[:, ::-1] * m
    def hall(v, name="tiptoe"):  # the giant sips
        f = floor(640, 1., 1200).copy(); f = f * (1 - .6 * np.exp(-((xx - 1330) / 420) ** 2 - ((yy - 930) / 34) ** 2)[..., None]); f = over(f, warp(ref, .84, 1024, 1106, 1330, 950 + 2 * math.sin(v * .2))); f = plate(f, "3100 elo", 1735, 880, 1., "roku scores 9%", size=46); return roku(f, name, int(v * 1.2) % 24, 250 + 17 * v, 1000, .36)
    for v in range(22): save("l", v, dust(hall(v), v, 500, 1800, 60, 800, .5) * VIG)
    ex, ey = EYE
    for v in range(24):  # one eye
        o = ss(6, 9, v); lid = np.clip((yy * 0), 0, 1); im = shut if v < 6 else eye if v >= 9 else shut * (1 - o) + eye * o; t = max(0, v - 13) / 10.; z = 1.26 + .004 * v + 17 * t ** 3; q = 1 - (1 - min(1, t * 1.6)) ** 2; f = view(im, z, 1024 + (ex - 1024) * q, 650 + (ey - 650) * q, px=(960, 540)); f = f * (.80 if v < 6 else 1); f = shake(f, 5 if v in (7, 8) else 0, v); w = ss(20, 23, v); f = f * (1 - w) + (stars(0) + .012) * w; save("l", 22 + v, f * VIG)
    still = hall(21)
    for v in range(12):  # the world is swallowed
        R_ = 40 + 1500 * (v / 11.) ** 2.1; d = np.hypot(xx - 1310, (yy - 560)); inn = ss(2, -2, d - R_)[..., None] if False else np.clip((R_ - d) / 3, 0, 1)[..., None]; rim = np.exp(-((d - R_) / (7 + v)) ** 2)[..., None]; f = still * (.9 - .05 * v); f = radial(f, 1310, 560, v, (.75, .78, .80), 60, R_ * .75 + 60, .5) if v > 3 else f; f = f * (1 - inn) + void(v - 12, td, 0) * inn + rim * np.float32([.95, .97, 1.]); f = impact(f) if v == 6 else f; save("l", 46 + v, shake(f, 5 if v > 5 else 0, v) * VIG)
    for v in range(66):  # where is the floor
        f = void(v, td, ss(34, 58, v)); turn = math.pi * ss(26, 44, v) + .10 * math.sin(v * .16); k = .74 - .40 * ss(28, 60, v); f = f * (1 - .5 * np.exp(-((xx - 960) / 260) ** 2 - ((yy - 640) / 260) ** 2)[..., None]); f = roku(f, "lost", min(59, v), 960 + 26 * math.sin(v * .10), 655 + 16 * math.sin(v * .17), k, rot=turn, shade=False, pivot=760); save("l", 58 + v, f * (VIG if v else impact(f) * VIG))
    for v in range(LEN["l"] - 124 - 20 - 0):  # back. one finger is enough
        i = v + 12; p = ss(16, 27, i); z = .72; rx, gy, k = 610, 985, .46; kx, top = rx + 1.55 * 270 * k * 1.02, gy - 745 * k; tx, ty = kx + 26 - 300 * (1 - p) * .10 - 10 * p, top - 120 * (1 - p) + 70 * ss(22, 28, i) - 150 * ss(33, 44, i); ox, oy = tx - 400 * z, ty - 1140 * z
        u = warp(c, z, 0, 0, ox, oy); f = np.where((yy < 700)[..., None], over(floor(700, 1., 900), u), fl); f = f * (1 - .55 * np.exp(-((yy - 706) / 26) ** 2)[..., None] * (yy >= 700)[..., None]); f = plate(f, "3100 elo", 1560, 830, 1., "roku scores 9%", size=46); f = roku(f, "squash", min(43, i), rx, gy, k)
        if i < 33: hd = np.zeros((1572, 2048, 1), np.float32); hd[760:1146, 300:640] = 1; hd = cv2.GaussianBlur(hd, (0, 0), 3)[..., None]; f = over(f, warp(c * hd, z, 0, 0, ox, oy))
        f = puff(f, rx + 10, gy, i - 28, 1.1, 10, 5); f = shake(f, {28: 9, 29: 6, 30: 3}.get(i, 0), i); w = np.clip(1 - v / 5., 0, 1); d = np.hypot(xx - 960, yy - 540); inn = np.clip((1250 * w ** 1.5 - d) / 3, 0, 1)[..., None]; f = f * (1 - inn) + roku(void(66, td), "lost", 58, 966, 645, .34 * max(.05, w), rot=math.pi, shade=False, pivot=760) * inn if w > 0 else f; save("l", 124 + v + (20 if v >= 8 else 0), dust(f, i, 500, 1800, 60, 800, .5) * VIG)
def lq_():  # game 155, the last move. his queen slides one square
    print("ends", play("l", 132, games()[154], -1, 1, 7, 3, 4, flip=True, focus=(1.2, 5.6), z=(1.12, 1.40)))
EYE = (1460, 697)
def m_():  # the number, and the king
    base = rd("king")[..., :3]; card = cv2.imread(os.path.expanduser("~/dark-notion-folio/public/kibitzer/elo_card.png")).astype(np.float32) / 255; h = int(card.shape[1] / 1.6); pad = (h - card.shape[0]) // 2; card = cv2.copyMakeBorder(card, pad, pad, 0, 0, cv2.BORDER_REPLICATE); gg = cv2.imread(D5 + "real/goodhart_lap.jpg").astype(np.float32) / 255; gg = np.clip(gg[130:130 + 1590, 168:168 + 2544] * 1.22, 0, 1); Q = inset([[70, 321], [632, 340], [681, 661], [119, 681]], 3)
    for i in range(LEN["m"]):  # push out from the rating, then the page turns while he looks at the king
        t = ss(16, 44, i); z = 2.75 - 1.62 * t; cx, cy = 376 + 560 * t, 500 + 66 * t; f = view(base, z, cx, cy, px=(960, 540)); w = ss(48, 55, i); im = card if w == 0 else gg if w == 1 else None
        if im is None: a_ = cv2.resize(card, (1600, 1000), interpolation=cv2.INTER_AREA); b_ = cv2.resize(gg, (1600, 1000), interpolation=cv2.INTER_AREA); n = int(1000 * w); im = np.vstack([a_[n:], b_[:n]])
        f = screen(f, im, Q, z, cx, cy, lit=.86 if w < .5 else 1.); k = z * .9375; f = roku(f, "sleep", (i // 2 * 2) % 24 if i % 48 < 24 else 22 - (i // 2 * 2) % 24, 960 + (1640 - cx) * k, 540 + (1010 - cy) * k, .36 * z, src="s4") if t > .25 else f; save("m", i, dust(f, i, 100, 1200, 60, 800, .5) * VIG)
BOX = dict(kda=(89.9, 73.7, 201.5, 84.5), msa=(62.4, 84.4, 314., 104.4))  # pdf points, from pdftotext -bbox
def medal(f, x, y, k, rot, spin=1.):  # the medal in the air, turning over
    return over(f, warp(act("medalonly", 0), k, 1024, MY, x, y, rot, sx=max(.45, abs(spin)) * 1.25, sy=1.25))
MY = 583
def arc(p, q, h, t): return p[0] + (q[0] - p[0]) * t, p[1] + (q[1] - p[1]) * t - 4 * h * t * (1 - t)
def hall_(): return M.blur(view(rd("asleep")[..., :3], 1.4, 700, 420), 26) * .34
def mb_():  # he stays where he is. the old medal is on the floor. he remembers what it was worth
    P = D5 + "play2/"; last = {e["k"]: e for e in json.load(open(P + "events.json"))}[31]["wait"][-1]; im = cv2.imread(f"{P}{last:04d}.jpg").astype(np.float32) / 255; z = 1.18; b0 = M.blur(cv2.warpAffine(im, np.float32([[z / 2, 0, 960 - 640 * z], [0, z / 2, 540 - 505 * z]]), (W, H), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE), 14) * .34; b1 = hall_()
    pad = np.zeros((360, 560, 3), np.float32) + np.float32([.80, .87, .90]); ink = (.13, .11, .12); text(pad, "real games", 280, 46, 38, ink, b="Bold")
    for i in range(LEN["mb"]):
        w = ss(8, 30, i); f = b0 * (1 - w) + b1 * w; f = f + np.exp(-((xx - 960) / 700) ** 2 - ((yy - 1000) / 160) ** 2)[..., None] * np.float32([.05, .07, .09]); f = roku(f, "find", i, 960, 965, .92)
        g = max(0, 1 - abs(i - 6) / 3.); X, Y = 1240, 915; g > .1 and [cv2.line(f, (int(X - dx * 55 * g), int(Y - dy * 55 * g)), (int(X + dx * 55 * g), int(Y + dy * 55 * g)), (.9, 1, 1), 3, cv2.LINE_AA) for dx, dy in ((1, 0), (0, 1))]
        a = spring(i - 25) * (1 - ss(60, 63, i))
        if a > .05:  # the thought: 78 percent, then 63. same picture as the fall
            v = pad.copy(); L = np.float32([(60, 120), (230, 120), (350, 270), (500, 270)]); t = np.clip((i - 27) / 6., 0, 1); xe = 60 + 440 * t; q = [p for p in L if p[0] <= xe] + [np.float32([xe, np.interp(xe, L[:, 0], L[:, 1])])]; cv2.polylines(v, [np.int32(np.float32(q) * 8)], False, ink, 10, cv2.LINE_AA, 3); text(v, "78%", 130, 165, 44, ink, b="Bold"); t > .8 and text(v, "63%", 440, 316, 44, ink, b="Bold")
            [cv2.circle(f, c, int(r * a), (.80, .87, .90), -1, cv2.LINE_AA) for c, r in (((700, 520), 14), ((640, 470), 24))]; m = np.zeros((360, 560), np.uint8); cv2.rectangle(m, (40, 0), (519, 359), 255, -1); cv2.rectangle(m, (0, 40), (559, 319), 255, -1); [cv2.circle(m, c, 40, 255, -1, cv2.LINE_AA) for c in ((40, 40), (519, 40), (40, 319), (519, 319))]; f = M.put(f, np.dstack([v * (m[..., None] / 255.), m / 255.]).astype(np.float32), (400, 290), 560 * a, (0, 0, 0), 1., 0)
        if i >= 66: t = (i - 65) / 7.; x, y = arc((1170, 330), (-120, 420), 330, t); f = medal(f, x, y, .92 + .3 * t, -2.2 * t, math.cos(t * 7))
        save("mb", i, dust(f, i, 200, 1800) * VIG)
def mz_():  # where the two ideas come from: the real papers, the heading in lime, and the robot that grew out of each
    hall = hall_(); k = 260 / 72.; R = []
    for n_, (x0, y0, x1, y1), (cx0, cy0, cx1, cy1) in (("msa", BOX["msa"], (52, 42, 562, 330)), ("kda", BOX["kda"], (52, 24, 562, 312))):
        a = cv2.imread(D5 + f"real/{n_}_page.png")[..., :3].astype(np.float32) / 255 * np.float32([.80, .87, .90]); hl = [int((v - o) * k) for v, o in ((x0 - 4, cx0), (y0 - 2, cy0), (x1 + 4, cx0), (y1 + 2, cy0))]; R.append((a[int(cy0 * k):int(cy1 * k), int(cx0 * k):int(cx1 * k)], hl))
    for i in range(LEN["mz"]):
        f = hall.copy()
        for q, ((a, (x0, y0, x1, y1)), t0) in enumerate(zip(R, (0, 44))):
            t = i - t0
            if t < 0: continue
            e = 1 - (1 - min(1, (t + 1) / 9.)) ** 3; im = a.copy(); xe = int(x0 + (x1 - x0) * ss(7, 15, t)); im[y0:y1, x0:xe] *= np.float32([.22, 1.06, .86]); sd = -1 if q == 0 else 1
            g = ss(22, 30, t); f = plane(f, im, (960 + sd * 468 * g + sd * 1500 * (1 - e), 370 + 190 * (1 - g)), 1560 - 700 * g + .8 * min(t, 22), -.10 * sd, .02, .008 * sd, sd, 1., 0)
        for q, t0 in enumerate((0, 44)):  # the robots stand in front of both pages
            t, sd = i - t0, -1 if q == 0 else 1
            if t >= 29: pop = {0: 260, 1: 70, 2: -26, 3: 8}.get(t - 29, 0); x = 960 + sd * 468; f = roku(f, "mcatch" if q == 0 else "wave", min(66, t - 29) if q == 0 else i % 24, x, 925 + pop, .40, tint=(.9, .92, .95) if q == 0 else None); f = plate(f, "msa" if q == 0 else "kda", x, 962, 1., size=40, w=200)
        if 30 <= i < 41: t = (i - 29) / 11.; x, y = arc((1700, -60), (572, 612), 60, t); f = medal(f, x, y, .62 - .22 * t, 2.4 * t, math.cos(t * 8))
        save("mz", i, dust(f, i, 0, 1900) * VIG)
def chart(n, head, y0, order, vals, foot):  # one half of the real plot from the site, on paper. bars wear their robot's colour. returns the page and each bar's box
    im = cv2.imread(D5 + f"real/causal-{n}.png").astype(np.float32)[45:655, :765] / 255; sat = np.ptp(im, axis=2) > .12; rows = {}
    for q, m in enumerate(order):
        r = np.zeros(im.shape[:2], bool); r[y0 - 45 + 129 * q:y0 - 45 + 129 * q + 96] = 1; hit = r & sat; X = np.where(hit.any(0))[0]; Y = np.where(hit.any(1))[0]; rows[m] = (X[0], Y[0], X[-1], Y[-1])
        im[hit] = dict(msa=(.46, .44, .44), kda=(.16, .74, .56)).get(m, (.80, .80, .80))
        im[Y[0]:Y[-1] + 1, X[-1] + 1:] = 1; im[Y[0]:Y[-1] + 1, :62] = 1  # small print goes, the same words come back bigger
    im[572:] = 1
    im = cv2.resize(im, None, fx=1.1, fy=1.1, interpolation=cv2.INTER_CUBIC).clip(0, 1); h, w = im.shape[:2]; v = np.ones((h + 150, w + 60, 3), np.float32); v[125:125 + h, 20:20 + w] = im; text(v, head, v.shape[1] / 2, 66, 50, (.03, .03, .03), b="Bold"); text(v, foot, v.shape[1] / 2, 125 + 592 * 1.1, 32, (.10, .09, .09))
    for m, u in zip(order, vals): x0, y0, x1, y1 = rows[m]; c = (.03, .03, .03) if m in ("msa", "kda") else (.60, .60, .60); Y = 125 + (y0 + y1) / 2 * 1.1; text(v, m, 57, Y, 34, c, b="Bold"); text(v, u, 20 + x1 * 1.1 + 6, Y, 34, c, anchor="lm", b="Bold")
    return v * np.float32([.80, .87, .90]), {m: (20 + x0 * 1.1, 125 + y0 * 1.1, 20 + x1 * 1.1, 125 + y1 * 1.1) for m, (x0, y0, x1, y1) in rows.items()}
def n_():  # july 29. the better test score is not the better model
    hall = hall_(); cal = M.cal(7, 29); C1 = chart("evaluation", "the test", 72, ("msa", "kda", "csa", "hca"), ("11.8", "12.7", "29.6", "33.6"), "perplexity (lower is better)"); C2 = chart("generation", "sum up a real meeting", 72, ("kda", "csa", "hca", "msa"), (".205", ".155", ".083", ".080"), "rouge-l (higher is better)"); XL, XR = 270, 1650
    def bubble(f, x, y, w, h, a, side):
        if a <= 0: return f
        w, h = w * a, h * a; o = f.copy(); cv2.ellipse(o, (int(x), int(y)), (int(w / 2), int(h / 2)), 0, 0, 360, (.80, .87, .90), -1, cv2.LINE_AA); cv2.fillPoly(o, [np.int32([[x + side * w * .06, y + h * .40], [x + side * w * .24, y + h * .34], [x + side * w * .14, y + h * .72]])], (.80, .87, .90), cv2.LINE_AA); return o
    def page(f, C, g, y, win=None, a=0.):  # g grows the bars out of the axis
        v, R_ = C; v = v.copy(); x0 = R_["kda"][0]
        for x, y0, x1, y1 in R_.values(): e = int(x0 + (x1 - x0) * g); v[int(y0) - 3:int(y1) + 4, e:int(x1) + (4 if g >= 1 else 115)] = np.float32([.80, .87, .90]) if g < 1 else v[int(y0) - 3:int(y1) + 4, e:int(x1) + 4]
        if win and a > 0: x, y0, x1, y1 = R_[win]; cv2.rectangle(v, (int(x - 90), int(y0 - 9)), (int(x1 + 108), int(y1 + 9)), tuple(float(q) for q in np.float32([.80, .87, .90]) * (1 - a) + np.float32([.06, .05, .05]) * a), 6, cv2.LINE_AA)
        return plane(f, v, (960, y), 900, .0, .0, 0, -1, 1., 0)
    for i in range(LEN["n"]):
        up = max(0, i - 52); f = hall.copy()
        if i >= 50: f = page(f, C2, ss(60, 74, i), 492, "kda", ss(84, 88, i))
        if up < 14: f = page(f, C1, ss(3, 16, i), 492 - 5.5 * up * up, "msa", ss(22, 26, i))
        f = roku(f, "msa", i, XL, 905, .46, tint=(.9, .92, .95)); f = roku(f, "kda", i, XR, 905, .46); f = bubble(f, 330, 425, 300, 150, spring(i - 62) * (i < 97), -1); f = bubble(f, 1590, 425, 320, 165, spring(i - 74) * (i < 88), 1)
        if 64 < i < 97: r = np.random.default_rng(4); n = min(1, (i - 64) / 12.); P = np.cumsum(r.normal(0, 26, (60, 2)), 0); P = (P - P.min(0)) / np.ptp(P, 0) * [180, 80] + [240, 385]; cv2.polylines(f, [np.int32(P[:max(2, int(60 * n))])], False, (.10, .09, .10), 6, cv2.LINE_AA)
        if 76 < i < 88:
            for q in range(3): w = [200, 170, 110][q] * np.clip((i - 76) / 4. - q, 0, 1); w > 2 and cv2.line(f, (1492, 392 + 33 * q), (int(1492 + w), 392 + 33 * q), (.10, .09, .10), 10, cv2.LINE_AA)
        l1, l2 = ("msa", "kda") if i < 22 or 56 <= i < 84 else ("msa: 1st", "kda: 2nd") if i < 56 else ("msa: last", "kda: best"); f = plate(f, l1, XL, 952, 1., size=40, w=330); f = plate(f, l2, XR, 952, 1., size=40, w=330)
        if i >= 84: cv2.rectangle(f, (XR - 165, 912), (XR + 165, 992), (.30, .92, .74), 4, cv2.LINE_AA)
        f = M.put(f, cal, (250, 215), 215, (0, 0, -.02), .85, 8)
        if 108 <= i < 118: t = (i - 107) / 11.; x, y = arc((400, 660), (1540, 545), 300, t); f = medal(f, x, y, .46, 5. * t, math.cos(t * 9))
        save("n", i, dust(f, i, 0, 1900) * VIG)
def cursor(f, x, y, down):
    s = 1.7 * (.86 if down else 1); P = np.float32([[0, 0], [0, 26], [6, 20.5], [10.5, 30], [14.5, 28], [10, 19], [18, 19]]) * s + [x, y]; cv2.fillPoly(f, [np.int32(P * 8)], (.97, .97, .97), cv2.LINE_AA, 3); cv2.polylines(f, [np.int32(P * 8)], True, (.02, .02, .02), 3, cv2.LINE_AA, 3); return f
def ma_():  # anyone can play. a real game on the live site, dragged by hand
    P = D5 + "play2/"; ev = {e["k"]: e for e in json.load(open(P + "events.json"))}; fr = {}; i = 0; MARK = []
    def rec(n):
        if n not in fr: len(fr) > 12 and fr.pop(next(iter(fr))); fr[n] = cv2.imread(f"{P}{n:04d}.jpg").astype(np.float32) / 255
        return fr[n]
    def cam(im, cx, cy, z, cur=None, down=False):  # page px, 2x capture
        k = z / 2; m = np.float32([[k, 0, 960 - cx * z], [0, k, 540 - cy * z]]); f = cv2.warpAffine(im, m, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE); return cursor(f, (cur[0] - cx) * z + 960, (cur[1] - cy) * z + 540, down) if cur else f
    def out(f):
        nonlocal i
        save("ma", i, f * VIG); i += 1
    def answer(e):  # the frames in which the reply slides
        w = e["wait"]; base = cv2.resize(rec(e["drop"]), (400, 265), interpolation=cv2.INTER_AREA)[60:240, 50:250]; d = [float(np.abs(cv2.resize(rec(n), (400, 265), interpolation=cv2.INTER_AREA)[60:240, 50:250] - base).mean()) for n in w]; first = next((q for q, v in enumerate(d) if v > .0015), len(w) - 1); return w[first:][:4], w[-1]
    for q in range(16): out(cam(rec(0), 800 + 1.2 * q, 235, 1.42 + .002 * q))
    for q in range(6): out(cv2.blur(cam(rec(1), 640, 505, 1.12), (1, [61, 41, 25, 13, 5, 1][q])))
    pos = [900, 700]
    for k_, fx0, fy0, z0, fx1, fy1, z1, hold in ((1, 640, 505, 1.12, 640, 505, 1.20, 4), (2, 640, 505, 1.20, 636, 505, 1.26, 4), (3, 636, 505, 1.26, 630, 505, 1.32, 6), (30, 607, 505, 1.22, 607, 505, 1.24, 3), (31, 607, 505, 1.24, 590, 520, 1.34, 16)):
        e = ev[k_]; a_, last = answer(e); seq = [(n, c, True) for n, c in e["drag"]]; before = 2 if k_ == 1 else ev[k_ - 1]["wait"][-1]; A = e["drag"][0][1]; A = [A[0], A[1]]
        if k_ != 30: seq = [(before, [pos[j] + (A[j] - pos[j]) * ss(0, 1, (v + 1) / 3.) for j in (0, 1)], False) for v in range(3)] + seq
        else: seq = [(before, A, False)] * 4 + seq
        pos = e["drag"][-1][1]; seq += [(e["drop"], pos, False)] * 2 + [(n, pos, False) for n in a_ for _ in (0,)] + [(last, pos, False)] * hold
        MARK.append((i + 3 + len(e["drag"]), i + len(seq) - hold - len(a_) + 1)); [None for _ in ()]
        for v, (n, c, dn) in enumerate(seq): t = ss(0, 1, v / max(1, len(seq) - 1)); out(cam(rec(n), fx0 + (fx1 - fx0) * t, fy0 + (fy1 - fy0) * t, z0 + (z1 - z0) * t, c, dn) * ((1 - .88 * np.clip((xx - 960 - (1003 - fx0 - (fx1 - fx0) * t) * (z0 + (z1 - z0) * t)) / 40, 0, 1))[..., None] if k_ > 9 else 1))
    print("site part", i); bg = M.blur(cam(rec(last), 640, 505, 1.18), 14) * .34; n = LEN["ma"] - i
    for v in range(n):
        f = bg.copy(); f = f + np.exp(-((xx - 960) / 700) ** 2 - ((yy - 1000) / 160) ** 2)[..., None] * np.float32([.05, .07, .09])
        f = over(f, warp(act("medalfloor", 0), .92, 1024, 1080, 960, 965))  # it has been lying there all the time
        if v < 26: pop = {0: 330, 1: 90, 2: -34, 3: 12}.get(v, 0); f = roku(f, "snatch", v % 36, 960, 965 + pop, .92)
        else: f = roku(f, "invite", min(47, v - 26), 960, 965, .92)
        save("ma", i + v, dust(f, v, 200, 1800) * VIG)
    json.dump(dict(moves=MARK, tail=i), open(S5 + "/o_marks.json", "w")); print(MARK, "tail", n)
if __name__ == "__main__": [globals()[q + "_"]() for q in sys.argv[1:]]
