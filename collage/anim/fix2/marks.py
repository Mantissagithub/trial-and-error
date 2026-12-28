"""june on the wall: how much roku grew. 52 frames, instead of the big robot.  python3 fix2/marks.py from to [folder]  -> fix2/raw/marks_###.png"""
import os, sys
a_ = sys.argv[1:]; sys.argv = sys.argv[:1]; F2 = os.path.dirname(os.path.abspath(__file__)); A_ = os.path.dirname(F2); sys.path[:0] = [A_ + "/tr", A_]
import bridge as B; from bridge import *
from PIL import ImageFont
G.SRC.update(tall="s14"); HANDF = lambda z: ImageFont.truetype(A_ + "/s10/fonts/GochiHand-Regular.ttf", int(z)); CHALK = np.float32([.74, .84, .90])
RX, RY, RK = 1245, 1000, .72; TOP = RY - (1080 - 252) * RK; NAMES = [("transformer-lab", TOP + 405), ("muon_exps", TOP + 270), ("RL interview questions", TOP + 135), ("MSA top-k", TOP)]; X0 = 250
def wall():  # his room at night, the lamp stands somewhere on the left
    def go(): w = VR(pl("s02_morning/final/wall.png"), 1.72, 1310, 803); g = w.mean(2, keepdims=True); w = (g * .25 + w * .75) * np.float32([1.10, .80, .70]); L = np.exp(-((xx - 820) / 900) ** 2 - ((yy - 420) / 620) ** 2)[..., None]; return (w * (.20 + .42 * L) + np.float32([.012, .034, .058]) * L) * post.V
    return mk("wall", go)
def chalk(pts, z=5, seed=1):  # a line by hand, a little rough
    m = np.zeros((H, W), np.float32); cv2.polylines(m, [(np.float32(pts) * 8).astype(np.int32)], False, 1., z, cv2.LINE_AA, 3); return m
def rough(m, seed=3): n = mk("n", lambda: cv2.GaussianBlur(np.random.default_rng(3).random((H, W)).astype(np.float32), (0, 0), 1.1)); return m * np.clip(.80 + (n - .5) * 2.6, .62, 1)
def mark(n, u=1., x1=1000):  # the line and what it stands for
    s, y = NAMES[n]; r = np.random.default_rng(n + 5); xs = np.linspace(X0 - 20, X0 - 20 + (x1 - X0 + 20) * u, 24); m = chalk([(x, y + 2.2 * math.sin(x / 90. + n) + r.normal(0, .5)) for x in xs]); im = Image.new("L", (W, H), 0); d = ImageDraw.Draw(im); q = HANDF(79); a, _, c = s.partition("_"); d.text((X0, y - 28), a, font=q, fill=255, anchor="ls"); e = X0 + q.getlength(a); c and (d.line((e + 3, y - 25, e + 37, y - 26), fill=255, width=6), d.text((e + 41, y - 28), c, font=q, fill=255, anchor="ls")); t = np.asarray(im).astype(np.float32) / 255; return rough(np.maximum(m, t))
PEN = lambda: mk("pen", lambda: cut("s12_dreamer/write.png"))
def tip(i):  # in from the right, along the line over his head, a dot at the end, and it waits
    u = ez((i - 7) / 7.); v = ez((i - 15) / 17.); x = mix(1780, 1085, u) if i < 15 else mix(1085, 1440, v); y = TOP + 2.2 * math.sin(x / 90. + 3); return x, y - 150 * (1 - u) ** 1.4 - 14 * math.sin(math.pi * u) * (i < 15) - (5 * ss(33, 36, i) - 5 * ss(33, 34, i) * (i < 35)), x if i >= 15 else 1085
def lines():
    def go(): m = np.zeros((H, W), np.float32); [np.maximum(m, mark(n), out=m) for n in range(3)]; return m, mark(3, 1., 1440)
    return mk("lines", go)
def one(i):
    f = wall().copy(); a, l = lines(); tx, ty, end = tip(i); l = l.copy(); l[:, int(end):] = 0; m = np.maximum(a, l)[..., None] * .92; f = f * (1 - m) + CHALK * (.72 + .28 * np.exp(-((xx - 700) / 900) ** 2))[..., None] * m
    b = body("tall", min(48, i // 2 * 2), RX, RY, RK); sh = cv2.GaussianBlur(np.roll(np.roll(b[..., 3], 46, 1), 10, 0), (0, 0), 9)[..., None] * .55; f = f * (1 - sh); g = np.exp(-((xx - RX) / 170) ** 2 - ((yy - RY - 2) / 15) ** 2)[..., None] * .7; f = f * (1 - g)
    c = np.clip(b[..., :3] / np.maximum(b[..., 3:], 1e-3), 0, 1); c = post.blush(c, simple(c)); f = f * (1 - b[..., 3:]) + c * b[..., 3:]
    if i >= 5: p = PEN(); k = .78; M = np.float32([[k, 0, tx - 417 * k], [0, k, ty - 550 * k]]); q = cv2.warpAffine(p, M, (W, H), flags=cv2.INTER_AREA); s = cv2.GaussianBlur(np.roll(np.roll(q[..., 3], 34, 1), 26, 0), (0, 0), 10)[..., None] * .45; f = f * (1 - s); f = f * (1 - q[..., 3:]) + q[..., :3] * .86
    z = 1 + .035 * ez(i / 51.); return C.VR(f.astype(np.float32), z, 1180 + (960 - 1180) / z, 500 + (540 - 500) / z) * ss(-2, 3, i)
if __name__ == "__main__":
    R = a_[2] if len(a_) > 2 else F2 + "/raw"
    for i in range(int(a_[0]), int(a_[1])): f = np.clip(one(i), 0, 1); f[:60] = 0; f[-60:] = 0; cv2.imwrite(f"{R}/marks_{i:03d}.png", (f * 255 + .5).astype(np.uint8))
