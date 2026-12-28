"""bridge 6, vault to october: he puts the lantern down next to the notes, blows it out, and pulls the cord of the lamp. the lantern stays there (fix2/lamp10.py).  python3 tr/cord.py from to [folder]"""
import os, sys
a_ = sys.argv[1:]; sys.argv = sys.argv[:1]; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import bridge as B; from bridge import *
G.SRC.update(cord="s14", tiptoe="s5"); N6 = 122; CLICK = 91; ANC = (1112, 146); LID = [(697, 698), (1229, 698), (1236, 712), (1222, 960), (1212, 966), (718, 966), (708, 960), (690, 712)]
lid = mk("lid", lambda: (lambda m: (cv2.fillPoly(m, [(np.float32(LID) * 8).astype(np.int32)], 1., cv2.LINE_AA, 3), m)[1][..., None])(np.zeros((H, W), np.float32)))
P0 = VR(pl("s10_shape/typing.png"), 1., 960, 540) * post.V; P1 = VR(pl("s10_shape/typing_lantern.png"), 1., 960, 540) * post.V; a = E("6a"); b = cv2.imread(A + "/fix2/raw/desko_007.png").astype(np.float32) / 255; SX, SY, SK = 628, 978, .186
LN = (lambda L: (lambda q: L[q[0].min():q[0].max() + 1, q[1].min():q[1].max() + 1])(np.nonzero(L[..., 3] > .5)))(cut("s09_vault/lantern.png"))
def al():  # the list and him behind it, out of the first october frame
    m = np.zeros((H, W), np.float32); d = np.abs(b - P1).max(2); d[:, :1600] = 0; d[:600] = 0; d[1019:] = 0; q = cv2.morphologyEx((d > .035).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((13, 13))); q = cv2.morphologyEx(q, cv2.MORPH_OPEN, np.ones((5, 5))); n, l, s, _ = cv2.connectedComponentsWithStats(q); k = 1 + s[1:, 4].argmax(); m[l == k] = 1; m[764:999, 1268:1639] = 1; return cv2.GaussianBlur(m, (0, 0), .7)[..., None]
AL = al(); _w = cv2.GaussianBlur(cv2.dilate(AL, np.ones((15, 15))), (0, 0), 3)[..., None]; b0 = b * (1 - _w) + P1 * _w
def who(f, n, g, X, Y, k, on, eyes=1., flip=False, rot=0., hide=None, shade=False):  # in the dark only his eyes are there
    u = body(n, g, X, Y, k, flip, rot); al_ = u[..., 3:]; c = np.clip(u[..., :3] / np.maximum(al_, 1e-3), 0, 1); c = post.blush(c, simple(c)); lime = np.clip((c[..., 1] - np.maximum(c[..., 0], c[..., 2] * .9) - .25) / .2, 0, 1)[..., None]; c = c * (on * (1 - lime) + max(on, eyes) * lime); al_ = al_ if hide is None else al_ * (1 - hide); f = K.shade(f, X, Y, k) if shade else f; return f * (1 - al_) + c * al_
def one(i):
    if i < 20:
        d = np.hypot(xx - 735, yy - 880); m = np.clip(1.25 - d / mix(2600, 260, ez(i / 15.)), 0, 1)[..., None]; return C.VR(a * m * (1 - ss(15, 19, i)), 1 + .10 * ez(i / 18.), 960, 540)
    lamp = {CLICK: .55, CLICK + 1: .10, CLICK + 2: .75, CLICK + 3: .35}.get(i, 1. if i > CLICK else 0.); grow = ss(CLICK, CLICK + 16, i); amb = .19 * ss(44, 50, i)
    u = min(1, (i - 20) / 17.); down = ez((i - 35) / 5.); X, Y, k = mix(-160, 520, 1 - (1 - u) ** 1.3), 992, .38; g_ = (min(i, 37) * 2) % 12; lean = .13 * ss(39, 42, i); lx, ly = X + 210 * k, Y - 330 * k; run = i < 46
    if run: h = hands("lamprun", g_, X, Y, k, False); lx, ly = mix((h[0][0] + h[1][0]) / 2 + 18, SX, down), mix(min(min(h[0][1], h[1][1]) - 8, 1004 - (LN.shape[0] - 14) * SK), SY - (LN.shape[0] - 14) * SK, down)
    else: lx, ly = SX, SY - (LN.shape[0] - 14) * SK
    fl = 1. if i < 43 else {43: .55, 44: .8, 45: .25}.get(i, 0.); sw = .06 * math.sin(i * .8) * (1 - down); cx, cy = lx, ly + 690 * SK
    q = np.exp(-(np.hypot(xx - cx, yy - cy) / 330) ** 2) * (.80 + .05 * math.sin(i * 2.1)) * fl; q = q * (1 - .45 * lid[..., 0])
    on_ = 1. if i >= 41 else 0.
    r = mix(520, 2500, grow ** 1.3); p = np.exp(-(np.hypot(xx - 957, yy - 130) / r) ** 2) * lamp; L = np.clip(np.maximum(q, p) + amb * (1 - lamp * grow), 0, 1)[..., None]
    PP = P0 * (1 - on_) + P1 * on_; f = PP * L + (np.exp(-(np.hypot(xx - cx, yy - cy) / 260) ** 2) * fl)[..., None] * np.float32([.05, .14, .24]) * (1 - lid); w = ss(CLICK + 12, CLICK + 24, i); f = f * (1 - w) + b0 * w
    # ---- the cord
    CL = 178; GR = i - 62; hang = 62 <= i < 94; sg = .17 + .17 * math.exp(-GR / 11.) * math.cos(GR * .42) if hang else .17 * ss(97, 94, i) if i >= 94 else 0.; pull = {89: 8, 90: 20, 91: 30, 92: 24, 93: 14}.get(i, 0); ln = (CL + pull) * (1 - ss(93, 97, i)); gx, gy = ANC[0] + ln * math.sin(sg), ANC[1] + ln * math.cos(sg)
    if i >= 46 and ln > 6:
        lc = .16 + .84 * max(lamp, 0) if i < CLICK + 4 else 1.; e = (gx + 26 * math.sin(sg), gy + 26 * math.cos(sg)); col = np.float32([.42, .58, .70]) * lc; f = f.copy(); cv2.line(f, tuple(int(v * 8) for v in ANC), tuple(int(v * 8) for v in e), (.02, .02, .03), 7, cv2.LINE_AA, 3); cv2.line(f, tuple(int(v * 8) for v in ANC), tuple(int(v * 8) for v in e), tuple(float(v) for v in col), 3, cv2.LINE_AA, 3); cv2.circle(f, (int(e[0]), int(e[1])), 9, (.02, .02, .03), -1, cv2.LINE_AA); cv2.circle(f, (int(e[0]), int(e[1])), 6, tuple(float(v) for v in col), -1, cv2.LINE_AA)
    # ---- him
    o = .60 + .35 * lamp
    if run:
        lit = D.warp(LN, SK, 262, 8, lx, ly, sw); f = who(f, "lamprun", g_, X, Y, k, mix(.25, .95, fl), rot=lean, shade=i < 35); f = f * (1 - lit[..., 3:] * fl) + lit[..., :3] * fl if on_ else D.over(f, lit)
    elif i < 48: f = who(f, "lamprun", g_, X, Y, k, o, rot=.13 - .2 * (i - 45) / 3.)
    elif i < 55: v = (i - 48) / 7.; f = who(f, "cheer", 2, mix(X, 1120, v), mix(Y, 698, v) - 215 * math.sin(math.pi * v), mix(k, .34, v), o, rot=.12 * math.sin(math.pi * v))
    elif i < 58: f = who(f, "up", 0, 1120, 698, .34 , o)
    elif i < 62: v = (i - 57) / 5.; h = hands("cord", 0, 0, 0, .34, False); tx, ty = ANC[0] + CL * math.sin(.34) - (h[0][0] + h[1][0]) / 2, ANC[1] + CL * math.cos(.34) - (h[0][1] + h[1][1]) / 2; f = who(f, "cord", 0, mix(1120, tx, v), mix(698, ty, math.sin(math.pi * .5 * v)), .34, o)
    elif hang:
        g = min(18, GR) if i < 80 else min(38, {86: 30, 87: 32, 88: 32, 89: 34, 90: 36, 91: 36, 92: 38, 93: 38}.get(i, 20 + (i - 80))); h = hands("cord", g, 0, 0, .34, False); mx, my = (h[0][0] + h[1][0]) / 2, (h[0][1] + h[1][1]) / 2; c, s_ = math.cos(-sg), math.sin(-sg); f = who(f, "cord", g, gx - (mx * c - my * s_), gy - (mx * s_ + my * c), .34, o, rot=-sg)
    elif i < 108: v = i - 94; f = who(f, "cheer", (i * 2) % 12, 1150 + 74 * v, 640 - 34 * v + 4.2 * v * v, .34 + .008 * v, .95, rot=.16 * v)
    if 43 <= i < 59: f = puffs(f, SX, 850, i - 43, .30, 7, 4, (.12, .13, .14))
    if i >= 103: dx = 760 * (1 - ez((i - 103) / 14.)); M = np.float32([[1, 0, dx], [0, 1, 0 if dx < 2 else -5 * abs(math.sin(i * 1.1))]]); q = cv2.warpAffine(AL, M, (W, H))[..., None]; f = f * (1 - q) + cv2.warpAffine(b * AL, M, (W, H))
    return f if i < N6 - 1 else b
if __name__ == "__main__":
    B.R = a_[2] if len(a_) > 2 else B.R; os.makedirs(B.R, exist_ok=True)
    for i in (range(int(a_[0]), int(a_[1])) if a_[1] != "-" else map(int, a_[0].split(","))): B.save(6, i, one(i))
