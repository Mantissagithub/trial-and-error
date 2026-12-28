"""november, the last thing: leanstral. after the dreamer, before the smoke.  python3 s12/lean.py p w t b tries  (RG=from:to for a part)  -> s12/lean/<name>_###.png, graded
p his notes. w roku writes proofs until the candle is gone. t what is on his screen, every line of it is from lean itself. b the flame goes out, he goes on. tries the four attempts from before, with real paper"""
import os, sys
S_ = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(S_) + "/fix2"); import fix as F
from fix import *
OUT = F.R = S_ + "/lean"; os.makedirs(OUT, exist_ok=True); LEN_ = F.N_; LEN_.update(p=62, w=106, t=48, b=82); S12 = F.s12_(); S12.G.SRC.update(typea="s12", typeo="s12", typet="s12"); fnt = S12.fnt
def grade(f, i, m=.3): o = np.clip(S12.dust(f.astype(np.float32), i, 0, 1900, 100, 900, m), 0, 1).astype(np.float32) * S12.VIG * S12.flick(i); o = np.clip(o, 0, 1).astype(np.float32); return post.blush(o, simple(o)) * post.V
# ---- his notes
def p():
    pg = S12.page("lean"); q_ = pg[688:752, 524:1060].copy(); pg[688:752, 318:1060] = pg[660, 340]; pg[688:752, 332:868] = q_  # he read it in july, here he comes back to it
    M = [(500, 861.75, 390.5, 20)]; sc, s1 = 1420 / 780., 1420 / 800.; e_ = lambda j: ez((j - 17) / 15.)
    for i in frames("p"):
        u = e_(i); cx, cy = mix(540, 550, u), mix(250, 872, u); s_ = mix(sc, s1, u); sy = mix(500, 520, u); f = S12.pageview("lean", cx, cy, s_, 960, sy, 622 * s_ * (e_(i + 1) - u))
        if u > .98: m = S12.sweep(f.shape, [(960 + (x - cx) * s_, sy + (y - cy) * s_, w_ * s_, h * s_) for x, y, w_, h in M], ss(33, 45, i)); l = f.max(2, keepdims=True); f = f * (1 - m) + m * np.clip(S12.N.LIME * .62 * (1 - l) + l * .98, 0, 1)
        q = ss(33, 40, i); f = f * (1 - .72 * q * np.clip((abs(yy - sy) - 60) / 30, 0, 1)[..., None]); save("p", i, grade(f, i) * ss(-3, 4, i) * (1 - ss(58, 62, i)))
# ---- the desk of books
COOL, RED, OK_ = np.float32([.62, .60, .56]), np.float32([.10, .14, .95]), np.float32([.08, .85, .62])
GO = 34  # up to here the first try, then we look at his screen
FL = [(26, 0)] + [(GO + a, k) for a, k in ((3, 1), (14, 0), (24, 0), (33, 1), (45, 0), (54, 1), (62, 0))]  # when lean answers. 1 = no errors
def scr(i):  # what his screen throws at him
    c = COOL * (.92 + .08 * math.sin(i * 2.1))
    for a, k in FL: v = i - a; c = mix(c, OK_ if k else RED, (1 - ss(5, 10, v))) if 0 <= v < 10 else c
    return c
def left(i): return .95 if i < GO else float(np.interp(i, [GO, LEN_["w"] - 6], [.80, .055]))
def score(i): return ("50k tokens", 44) if i < GO + 4 else ("1M tokens", int(mix(44, 493, ez((i - GO - 4) / 16.)))) if i < GO + 32 else ("4M tokens", int(mix(493, 587, ez((i - GO - 32) / 22.))))
def slate(f, x, y, w, tok, num):
    k_ = ("ls", tok, num)
    if k_ not in S12.CH:
        im = Image.new("RGBA", (640, 660), (12, 10, 14, 255)); d = ImageDraw.Draw(im); d.rectangle((8, 8, 631, 651), fill=(128, 84, 50, 255)); d.rectangle((40, 40, 599, 619), fill=(30, 28, 36, 255), outline=(12, 10, 14, 255), width=6); c, g = (232, 226, 212, 255), (190, 184, 176, 255); d.text((320, 106), "Leanstral", font=fnt(98), fill=c, anchor="mm"); d.line((110, 168, 530, 164), fill=g, width=4); d.text((320, 306), str(num), font=fnt(212), fill=c, stroke_width=3, stroke_fill=c, anchor="mm"); d.text((320, 456), "of 672 solved", font=fnt(72), fill=g, anchor="mm"); d.text((320, 552), tok, font=fnt(82), fill=c, anchor="mm"); S12.CH[k_] = tex(im)
    f = K.shade(f, x, y, w / 640); return S12.lay(f, S12.CH[k_], x, y - w * 325 / 640, w, .025, lit=.92)
RX_, RY_, RK_ = 575, 985, .47
def pose(i):
    if i < 26: return "typea", i % 24
    if i < GO: return "typeo", min(14, i - 26)
    j = i - GO; return ("typea", (j * 2) % 24) if j < 30 else ("typet", j % 24)
LIT = {}
def lit(n, g):
    k_ = (n, g // 2 * 2)
    if len(LIT) > 3: LIT.clear(); S12.D.ACT.clear()  # six gigabytes are enough for everybody
    if k_ not in LIT: a = cv2.imread(f"{S_}/acts/{n}_lit_{k_[1]:03d}.png", -1).astype(np.float32) / 255; ink_ = D.act(n, k_[1], "s12"); LIT[k_] = np.dstack([ink_[..., :3] * .9 + .10 * ink_[..., 3:], ink_[..., 3]]) * np.clip(cv2.GaussianBlur(a[..., 1] * a[..., 3], (0, 0), 1.5) * 1.1, 0, 1)[..., None]
    return D.warp(LIT[k_], RK_, 1024, 1080, RX_, RY_)[..., :3]
def shot(i, on, tired=None):  # the picture without his screen, and what the screen adds
    n, g = tired or pose(i); f = S12.ground_().copy(); hp = S12.heap(); f = D.over(f, np.dstack([hp[..., :3] * .62, hp[..., 3:]])); f = slate(f, 1085, 1006, 330, *score(min(i, LEN_["w"] - 1))); f = S12.candle(f, 772, 1004, .46, left(i), i, on); f = K.shade(f, RX_, RY_, RK_); f = K.shade(f, RX_ - 170, RY_ + 14, RK_ * 1.2); f = D.over(f, S12.body(n, g, RX_, RY_, RK_, L0=(.62, .78, .92), L1=(.42, .46, .52))); return f, lit(n, g)
def glow(i, L, k=1.):  # light of the screen, after the colour rule, so that red is red
    c = scr(i); r_ = np.exp(-((xx - RX_ + 150) ** 2 / 300. ** 2 + (yy - 800) ** 2 / 230. ** 2))[..., None]; return (L * 1.05 + r_ * .030) * c * k
def w():
    for i in frames("w"):
        f, L = shot(i, 1.); g = grade(f, i, .4) + glow(i, L, .75); z = 1.12 - .12 * ez(i / 60.) if i < GO else 1.0; g = C.cam(g.astype(np.float32), z, 700, 760) if z > 1.001 else g
        for a, k in FL:  # his whole desk jumps a little when lean says no
            v = i - a; g = np.roll(g, int(5 * math.exp(-v / 1.6) * math.cos(v * 2.2)), 0) if not k and 0 <= v < 6 else g
        save("w", i, g * ss(-2, 4, i))
# ---- lean itself
MONO = lambda z, b=0: S12.J.ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/DejaVuSansMono{'-Bold' if b else ''}.ttf", int(z))
HEAD = [[("theorem ", 1), ("sort_ok (l : List Nat) :", 0)], [("    l.mergeSort.Pairwise (· ≤ ·) ∧", 0)], [("    l.mergeSort.Perm l := ", 0), ("by", 1)]]
TRY = [(0, 5, 8, "simp", "error: `simp` made no progress"), (15, 22, 25, "simp [List.mergeSort_perm]", "error: unsolved goals"), (31, 38, 41, "exact ⟨List.pairwise_mergeSort' _ l, l.mergeSort_perm _⟩", "no errors")]  # starts, typed, lean answers. it compiles
def t():
    for i in frames("t"):
        a, b, c, s, m = next(q for q in TRY[::-1] if i >= q[0]); ok = m == "no errors"; hit = i >= c; im = Image.new("RGB", (W, H), (17, 16, 21)); d = ImageDraw.Draw(im); y = 235
        for ln in HEAD:
            x = 230
            for w_, k in ln: d.text((x, y), w_, font=MONO(50, k), fill=(238, 232, 220) if k else (186, 180, 172), anchor="lm"); x += MONO(50, k).getlength(w_)
            y += 80
        n = int(len(s) * min(1, max(0, (i - a + 1) / (b - a)))); f_ = MONO(50 if len(s) < 40 else 39, 1); d.text((230 + 60, y), s[:n], font=f_, fill=(250, 244, 232), anchor="lm"); xe = 290 + f_.getlength(s[:n])
        if i // 4 % 2 == 0 or n < len(s): d.rectangle((xe + 5, y - 28, xe + 27, y + 28), fill=(236, 226, 204))
        d.line((230, 610, 1690, 610), fill=(58, 54, 64), width=3); f = np.asarray(im)[..., ::-1].astype(np.float32) / 255
        if hit:
            col = (70, 226, 172) if ok else (70, 74, 232); col = (176, 226, 60) if ok else (236, 82, 70); im2 = Image.new("RGB", (W, H)); d2 = ImageDraw.Draw(im2); d2.text((290, 700), m, font=MONO(58, 1), fill=col, anchor="lm"); d2.rectangle((230, 662, 244, 738), fill=col); g2 = np.asarray(im2)[..., ::-1].astype(np.float32) / 255; f = np.maximum(f, g2); v = i - c; f = f + np.float32(col[::-1]) / 255 * (.16 * math.exp(-v / 2.5) + .02) * np.exp(-((yy - 700) / 330) ** 2)[..., None]
        f = f * (1 - .30 * np.clip(np.hypot((xx - 960) / 1250, (yy - 520) / 800), 0, 1) ** 2)[..., None]; f = f * (1 - .035 * (np.sin(yy * math.pi / 2.) > 0))[..., None]
        save("t", i, shake(C.cam(np.clip(f, 0, 1).astype(np.float32), 1.0 + .05 * i / 48., 960, 480), i - c, 5).astype(np.float32) if hit and not ok else C.cam(np.clip(f, 0, 1).astype(np.float32), 1.0 + .05 * i / 48., 960, 480))
# ---- out. he does not notice. and then it is december (tr/bridge.py b9 with a short candle)
YT = 1004 - (30 + 300 * .055) * .46; TIP_ = YT - 7
def b():
    end = E("9b"); O = 9; GO_ = 50; LINE = [1300 - 1700 * ss(9, 20, q) for q in range(32)]; N0 = LEN_["w"]
    for i in frames("b"):
        n, g = "typet", ((N0 - 1 - GO) % 24 + 1 + i) % 24; pan = 900 * ez((i - 18) / 24.); u = ss(O, O + 3, i)
        if i < 44:
            a1, L = shot(N0 + i, 1. if i < O else 0., (n, g)); a1 = grade(a1, N0 + i, .4); f = a1 * (1 - u) + a1.mean(2, keepdims=True) * np.float32([.34, .24, .22]) * .8 * u
            if i < O: f = f * (1 - .12 * abs(math.sin(i * 1.9)) * (i > 4))
            else: f = f + (np.exp(-((xx - 772) ** 2 + (yy - TIP_) ** 2) / 9.) + .22 * np.exp(-((xx - 772) ** 2 + (yy - TIP_) ** 2) / 90.))[..., None] * np.float32([.08, .34, 1.]) * math.exp(-(i - O) / 9.)
            f = f + glow(N0 + i, L, mix(.75, 1., u))
        else: f = np.zeros((H, W, 3), np.float32)
        wall = np.zeros((H, W, 3), np.float32) + np.float32([.085, .058, .052]); q = int(pan); f = np.vstack([wall, f])[H - q:2 * H - q].copy(); e = ss(20, 30, i)
        if q > 60: hz = np.clip((yy - q - 62) / 420., 0, 1)[..., None]; f = f * hz + wall * (1 - hz)
        if i > 18: f = f + np.exp(-((xx - 1010) / 520) ** 2 - ((yy - (pan - 350)) / 460) ** 2)[..., None] * np.float32([.075, .072, .078]) * e; f = B.leafoff(f, 11, 12, i - 47, 1010, pan - 350, 500, .60, -.015)
        if i > O: k = B.sim("thread", i, W, H, .8)[..., None]; k = 1 - np.exp(-1.15 * k); f = f * (1 - .55 * k) + np.float32([.66, .61, .59]) * k * .80
        if i >= GO_: A_, Z_ = [np.clip(B.sim(q_, i - GO_, 480, 270, .6), 0, 1)[..., None] for q_ in ("cloudA", "cloudS")]; m = np.clip((yy - LINE[i - GO_]) / 260 + .5, 0, 1)[..., None]; m = m * m * (3 - 2 * m); f = f * (1 - m) + end * m; A_ = A_ * (1 - ss(74, 81, i)); f = f * (1 - A_) + np.float32([.50, .47, .455]) * (.12 + .95 * Z_) * A_
        save("b", i, f if i < 81 else end)
def tries(): F.tries()
if __name__ == "__main__": [globals()[q]() for q in sys.argv[1:]]
