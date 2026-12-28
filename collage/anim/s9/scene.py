"""scene 9, september and october: the vault.  python3 s9/scene.py a b c d o h p j k g l   (frames in s9/raw as 01a .. 11l, RG=from:to for a part)
a the door. b cheating. c a true thing, but not the claim. d the claim. o it opens. h the drawers. p one drawer, one line of json. j he reads. k a hand on his head. g here you go. l his lamp, jcat"""
import importlib.util, json, os, sys
S9 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(S9); _s = importlib.util.spec_from_file_location("sj", A + "/sj/scene.py"); J = importlib.util.module_from_spec(_s); _s.loader.exec_module(J)
T3, D, W, H, ss, xx, yy, VIG, math, dust, np, cv2, puff, cam, ez, fnt, tex, lay, seg, INK, LIM = [getattr(J, n) for n in "T3 D W H ss xx yy VIG math dust np cv2 puff cam ez fnt tex lay seg INK LIM".split()]
TT = lambda n: (lambda z: J.ImageFont.truetype(f"{os.path.dirname(os.path.abspath(__file__))}/fonts/{n}.ttf", z)); fnt = J.fnt = TT("GochiHand-Regular"); CARVE = TT("IMFeENsc28P"); TYPE = TT("SpecialElite-Regular")  # by hand, in stone, by machine
from PIL import Image, ImageDraw
P9 = A + "/../s09_vault/"; R = S9 + "/raw"; LEN = dict(a=66, b=84, c=112, d=92, o=54, h=60, p=74, j=84, k=86, g=66, l=112); ORD = {k: f"{i + 1:02d}{k}" for i, k in enumerate("abcdohpjkgl")}
def frames(k): return range(*map(int, os.environ.get("RG", f"0:{LEN[k]}").split(":")))
def save(k, i, f, fade=1.): cv2.imwrite(f"{R}/{ORD[k]}_{i:03d}.png", (np.clip(f * VIG * fade, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def rd(n): a = cv2.imread(P9 + n + ".png")[..., :3].astype(np.float32) / 255; return cv2.resize(a, (W, H), interpolation=cv2.INTER_AREA)
HAND = {}
def hands(n, i):
    if n not in HAND: HAND[n] = json.load(open(f"{S9}/hands/{n}.json"))
    return HAND[n][str(i // 2 * 2)]
def body(n, i, x, y, k, flip=False, rot=0., L0=(.62, .70, .82), L1=(.44, .42, .44), warm=-1):  # one low lamp at the left
    u = D.warp(D.act(n, i, "s9"), k, 1024, 1080, x, y, rot, flip); c = u[..., :3]; own = np.clip((c.max(2) - .72) / .12, 0, 1) * ((c[..., 1] - c[..., 0] > .35) | (np.minimum(c[..., 0], c[..., 2]) - c[..., 1] > .30)); own = own[..., None]; w = np.clip(.5 + warm * (xx - x) / (420 * k), 0, 1)[..., None]; L = np.float32(L0) * w + np.float32(L1) * (1 - w); return np.dstack([c * (L * (1 - own) + own), u[..., 3:]])
def at(n, i, s, x, y, k, flip): h = hands(n, i)["lr".index(s)]; return x + (h[0] - 1024) * k * (-1 if flip else 1), y + (h[1] - 1080) * k
def shade(f, x, y, k, a=.55): return f * (1 - a * np.exp(-((xx - x) / (330 * k)) ** 2 - ((yy - y) / (34 * k)) ** 2)[..., None])
# ---- the big door
BC, BR = (960, 502), 517; WC = (957, 470); BOLT = [(641, 34), (796, 73), (905, 177), (948, 321), (911, 468), (807, 585), (640, 616), (358, 466), (320, 320), (368, 178), (483, 73)]; BOLT = [(x * 1.5, y * 1.5) for x, y in BOLT]
WI = {}
def wide():
    if not WI:
        a, b = rd("wide_denim"), rd("wide_empty"); p_ = [(163,41),(181,45),(191,60),(192,78),(187,95),(183,109),(201,116),(215,130),(219,160),(227,188),(228,220),(229,262),(217,281),(207,270),(207,300),(205,345),(211,378),(228,397),(226,409),(181,409),(177,392),(181,372),(166,300),(151,340),(139,372),(132,400),(122,410),(97,407),(98,397),(105,372),(103,345),(111,310),(118,266),(108,283),(97,262),(99,215),(95,200),(101,180),(99,165),(107,140),(115,121),(142,110),(136,98),(126,76),(131,55),(146,44)]
        m = np.zeros((H, W), np.uint8); cv2.fillPoly(m, [np.int32(p_) + np.int32([520, 640])], 255, cv2.LINE_AA); m = cv2.GaussianBlur(m.astype(np.float32) / 255, (0, 0), 2.2); m = np.clip((m - .5) * 3 + .55, 0, 1)[..., None]; WI.update(b=b, man=np.dstack([a * m, m]))
    return WI["b"], WI["man"]
def disc(x, y, r, s=2.): return np.clip((r - np.hypot(xx - x, yy - y)) / s + .5, 0, 1)[..., None]
def lock(f, turn, bolts):  # the wheel turns, the bolts let go one after the other
    M = cv2.getRotationMatrix2D(WC, -math.degrees(turn), 1.); m = disc(*WC, 166); f = f * (1 - m) + cv2.warpAffine(f, M, (W, H), flags=cv2.INTER_LINEAR) * m
    for (x, y), u in zip(BOLT, bolts):
        if u <= 0: continue
        m, k = disc(x, y, 40), 1 - .30 * u; g = cv2.warpAffine(f, np.float32([[k, 0, x - k * x], [0, k, y - k * y]]), (W, H), flags=cv2.INTER_AREA); m2 = disc(x, y, 39 * k); f = f * (1 - m) + (np.float32([.05, .035, .04]) * (1 - m2) + g * (.8 + .2 * (1 - u)) * m2) * m
    return f
def flick(i): return 1 + .035 * math.sin(i * 1.7) * math.sin(i * .61)
def a_():  # so this is where the key goes
    B, man = wide()
    for i in frames("a"):
        t = 2.2 * ez((i - 30) / 30.) + .05 * math.exp(-(i - 26) / 3.) * math.sin(i * 1.4) * (i >= 26); f = lock(B, t, [0] * 11); f = D.over(f, man); f = shade(f, 900, 1040, .22); f = D.over(f, body("back", min(47, i), 905, 1046, .25)); g = np.exp(-((xx - 958) / 16) ** 2 - ((yy - 700) / 26) ** 2)[..., None] * (math.exp(-((i - 24) / 4.) ** 2)); f = f + g * np.float32([.45, .75, 1.]) * .9; f = f * (1 - .10 * np.exp(-((xx - 150) / 500) ** 2)[..., None] * (1 - flick(i)) * 10)
        save("a", i, dust(cam(f.astype(np.float32), 1.14 - .14 * ez(i / 60.), 930, 860), i, 0, 1900, 200, 900, .5), ss(-1, 10, i))
# ---- the slot, the stone, the scale
LAMP, SLOT, SX, SY, SK = (966, 343), (961, 605), 1335, 936, .60; HQ = np.float32([[1058, 836], [1515, 836], [1682, 992], [1084, 992]])
def slab(f, u=0.):  # what the door wants
    im = Image.new("RGBA", (518, 546), (0, 0, 0, 0)); d = ImageDraw.Draw(im); c = (38, 34, 42, 255)
    if u > 0: d.rectangle((26, 168, 26 + 462 * u, 306), fill=(170, 216, 44, 255))
    for t, y, s in (("there are", 100, 66), ("infinitely", 200, 84), ("many", 272, 84), ("primes", 388, 104)): d.text((259, y), t, font=CARVE(int(s * 1.12)), fill=c, stroke_width=1, stroke_fill=c, anchor="mm")
    t = tex(im); t[..., :3] *= np.float32([.96, .97, .97]); u_ = D.warp(t, 1., 0, 0, 140, 124); hi = D.warp(t, 1., 0, 0, 142, 127); f = f + hi[..., 3:] * .07; return f * (1 - u_[..., 3:]) + u_[..., :3] * (f / (f + .25) * .95 + .12)
def lamp(f, on):  # lime, and only when a check is happy
    if on <= 0: return f
    m = disc(*LAMP, 50, 3); g = np.exp(-((xx - LAMP[0]) ** 2 + (yy - LAMP[1]) ** 2) / 170. ** 2)[..., None]; return f * (1 - m * on) + (np.float32([.10, .92, .70]) * (1.05 - .3 * np.hypot(xx - LAMP[0] + 14, yy - LAMP[1] + 16)[..., None] / 60)) * m * on + g * np.float32([.02, .22, .16]) * on
def paper9(lines, u=9., s=54, w=330, h=190):  # u = how many letters he has written
    im = Image.new("RGBA", (w, h), (226, 217, 198, 255)); d = ImageDraw.Draw(im); n = len(lines); tot = 0
    for j, t in enumerate(lines): L = fnt(s).getlength(t); v = np.clip((u - tot) / len(t), 0, 1); seg(d, t, 0, (w - L) / 2 - 4, h / 2 + (j - n / 2) * s * 1.15 - 2, s, INK, v); tot += len(t)
    d.rectangle((0, 0, w - 1, h - 1), outline=(12, 10, 14, 255), width=5); return tex(im)
def balance(f, a, show):  # left what he should prove, right what he proved. a > 0: the stone is heavier
    if show <= 0: return f
    cx, cy, L = 1612, 214 - 260 * (1 - show), 158; g = f.copy(); ln = lambda p, q, w, c=(.10, .17, .25): (cv2.line(g, tuple(map(int, p)), tuple(map(int, q)), (.02, .02, .03), w + 6, cv2.LINE_AA), cv2.line(g, tuple(map(int, p)), tuple(map(int, q)), c, w, cv2.LINE_AA)); ln((cx, 0), (cx, cy), 12); ax, ay = L * math.cos(a), L * math.sin(a); ln((cx - ax, cy + ay), (cx + ax, cy - ay), 14, (.16, .30, .44)); cv2.circle(g, (cx, int(cy)), 19, (.02, .02, .03), -1, cv2.LINE_AA); cv2.circle(g, (cx, int(cy)), 14, (.22, .42, .62), -1, cv2.LINE_AA)
    for sx, y, t, st in ((-1, cy + ay, ("infinitely", "many"), 1), (1, cy - ay, ("3",), 0)):
        x = cx + sx * ax; [cv2.line(g, (int(x), int(y)), (int(x + d), int(y + 128)), (.10, .15, .20), 3, cv2.LINE_AA) for d in (-78, 78)]; im = Image.new("RGBA", (150, 104) if st else (84, 84), (128, 124, 134, 255) if st else (226, 217, 198, 255)); d = ImageDraw.Draw(im); [d.text((im.width / 2, im.height / 2 + (j - (len(t) - 1) / 2) * 34), w_, font=fnt(33 if st else 62), fill=INK, anchor="mm") for j, w_ in enumerate(t)]; d.rectangle((0, 0, im.width - 1, im.height - 1), outline=(12, 10, 14, 255), width=5); g = lay(g, tex(im), x, y + 126 - im.height / 2, im.width, lit=.86); cv2.ellipse(g, (int(x), int(y + 132)), (92, 12), 0, 0, 360, (.02, .02, .03), -1, cv2.LINE_AA); cv2.ellipse(g, (int(x), int(y + 130)), (86, 8), 0, 0, 360, (.16, .30, .44), -1, cv2.LINE_AA)
    return g
HT = {}
def hatch(f, u):  # u = how far the lid hangs down. under it is nothing
    if u <= 0: return f
    G = gate(0); m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32(HQ)], 1., cv2.LINE_AA); m = m[..., None]; f = f * (1 - m) + np.float32([.012, .010, .012]) * m; q = HQ.copy(); v = math.cos(u * 1.5); q[2] = HQ[1] + (HQ[2] - HQ[1]) * v + np.float32([-30, 0]) * (1 - v); q[3] = HQ[0] + (HQ[3] - HQ[0]) * v + np.float32([30, 0]) * (1 - v)
    if v > .08: p = cv2.warpPerspective(G * (.35 + .65 * v), cv2.getPerspectiveTransform(HQ, q), (W, H)); m2 = np.zeros((H, W), np.float32); cv2.fillPoly(m2, [np.int32(q)], 1., cv2.LINE_AA); m2 = m2[..., None] * m; f = f * (1 - m2) + p * m2
    cv2.polylines(f, [np.int32(HQ)], True, (.05, .06, .08), 7, cv2.LINE_AA); return f
def below(f, u, y0=None):  # only what is above the hole, or inside it
    m = np.zeros((H, W), np.float32); cv2.fillPoly(m, [np.int32([[0, 0], [W, 0], [W, 836], HQ[1], HQ[2], HQ[3], HQ[0], [0, 836]])], 1., cv2.LINE_AA); return D.over(f, u * m[..., None])
def gate(i, f0=1.):  # the maker's plate under the slot: small, worn, that is all
    if "g" not in HT: g = rd("gate"); im = Image.new("RGBA", (420, 74), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 419, 73), 8, (9, 8, 11, 255)); d.rounded_rectangle((6, 6, 413, 67), 5, (92, 78, 54, 255)); d.text((210, 35), "maker's plate", font=J.ImageFont.truetype("/usr/share/fonts/opentype/inter/Inter-SemiBold.otf", 42), fill=(26, 22, 24, 255), anchor="mm"); [d.ellipse((x - 5, 32, x + 5, 42), fill=(20, 17, 20, 255)) for x in (24, 396)]; HT["g"] = lay(g, tex(im), 961, 716, 196, lit=.80)
    return HT["g"] * f0
def pen(f, x, y, d): return J.pen(f, x, y, d, l=70)
def into(f, s, t, x, y, w):  # t 0..1: from his hands into the slot
    e = ez(t); X, Y = x + (SLOT[0] - x) * e, y + (SLOT[1] - y) * e; k = w + (215 - w) * e; sy = 1 - .86 * ss(.45, 1., t); g = lay(f, s, X, Y - 46 * math.sin(t * math.pi), k, -.10 * (1 - e), sy=sy)
    if t > .8: v = (t - .8) / .2; m = np.clip((yy - SLOT[1] - 2) / 2, 0, 1)[..., None]; g = f * v + g * (1 - v)
    return g
def writes(f, i, n, sh, w=250):  # he writes on the sheet in his left hand
    u = body("scribble", i % 24, SX, SY, SK, True); f = D.over(f, u); lx, ly = at("scribble", i % 24, "l", SX, SY, SK, True); rx, ry = at("scribble", i % 24, "r", SX, SY, SK, True); f = lay(f, sh, lx - 40, ly - 34, w, .05); f = J.over_ if False else f; return pen(f, rx - 6, ry, -1), lx - 40, ly - 34
def fin(k, i, f, z=1.03, px=1000, py=560, fade=1.): save(k, i, dust(cam(f.astype(np.float32), z, px, py), i, 0, 1900, 200, 900, .4), fade)
def b_():  # sorry
    S = lambda u: paper9(["sorry"], u, 92, 330, 170)
    for i in frames("b"):
        f = slab(gate(i)); z = 1.10 - .06 * ez(i / 24.); f = shade(f, SX, SY, SK)
        if i < 18: x = SX + 560 * (1 - ez(i / 16.)) ** 1.; f = D.over(f, body("hope", 0, x, SY - 10 * abs(math.sin(i * .8)) * (i < 16), SK, True))
        elif i < 38: f, *_ = writes(f, i, 0, S((i - 20) / 3.))
        elif i < 58:
            g = min(23, i - 38); f = D.over(f, body("feed", g, SX, SY, SK, True)); a, b_ = at("feed", g, "l", SX, SY, SK, True), at("feed", g, "r", SX, SY, SK, True); x, y = (a[0] + b_[0]) / 2 - 20, (a[1] + b_[1]) / 2 - 30
            f = lay(f, S(9), x, y, 250, .05) if g < 7 else into(f, S(9), (g - 7) / 8., x, y, 250) if g < 15 else f
        else:  # ptoo
            t = i - 58; g = min(39, max(0, int((t - 3) * 1.35))); f = D.over(f, body("spat", g, SX + 26 * ez((t - 3) / 5.), SY, SK, True)); hx, hy = SX + 26, SY - 300
            if t < 4: v = (t + 1) / 4.; f = lay(f, S(9), SLOT[0] + (hx - SLOT[0]) * v, SLOT[1] + (hy - SLOT[1]) * v - 40 * math.sin(v * 3), 215 + 40 * v, .5 * v, sy=.4 + .6 * v)
            elif t < 15: f = lay(f, S(9), hx - 4, hy + 12 + 2 * t, 250, .10 + .02 * t)  # sticks to his face
            else: v = t - 15; f = lay(f, S(9), hx - 30 - 5 * v, min(SY + 26, hy + 40 + 3.2 * v * v), 250, .45 + .07 * min(v, 9), sy=max(.22, 1 - .085 * v))
        sh = 9 * math.exp(-(i - 61) / 2.) * math.cos((i - 61) * 2.) if i >= 61 else 0; fin("b", i, np.roll(f, int(sh), 1), z)
def c_():  # true. compiles. not the claim
    S = lambda u: paper9(["2, 3 and 5", "are primes"], u, 58, 330, 170)
    for i in frames("c"):
        on = ss(35, 37, i) * (1 - ss(66, 68, i)); f = lamp(slab(gate(i)), on); hu = ss(88, 92, i) * (1 - ss(104, 109, i)) if i < 109 else 0; f = hatch(f, hu); show = 1 - (1 - np.clip((i - 48) / 8., 0, 1)) ** 3; t = i - 60; a = .0 if t < 0 else .46 * (1 - math.exp(-t / 3.) * math.cos(t * .75)); f = balance(f, a, show * (1 - ss(100, 108, i)))
        if i < 98: f = shade(f, SX, SY, SK, .55 * (hu < .1))
        if i < 22: f, *_ = writes(f, i, 0, S(i))
        elif i < 38:
            g = min(23, i - 22); f = D.over(f, body("feed", g, SX, SY, SK, True)); a_, b2 = at("feed", g, "l", SX, SY, SK, True), at("feed", g, "r", SX, SY, SK, True); x, y = (a_[0] + b2[0]) / 2 - 20, (a_[1] + b2[1]) / 2 - 30; f = lay(f, S(99), x, y, 250, .05) if g < 6 else into(f, S(99), (g - 6) / 7., x, y, 250) if g < 13 else f
        elif i < 62: f = D.over(f, body("party", (i - 38) % 24, SX, SY, SK, True))
        elif i < 98: g = min(53, int((i - 62) * 1.45)); f = D.over(f, body("oops", g, SX, SY, SK, True))
        elif i < 108: v = i - 97; f = below(f, body("oops", 53, SX, SY + 9 * v * v, SK, True))
        f = puff(f, 1370, 930, i - 106, 1.6, 9) if 106 <= i < 118 else f; sh = 7 * math.exp(-(i - 62) / 2.) * math.cos((i - 62) * 2.) if i >= 62 else 0; sh += 8 * math.exp(-(i - 108) / 2.) * math.cos((i - 108) * 2.) if i >= 108 else 0; fin("c", i, np.roll(f, int(sh), 0), 1.04 + .02 * ez((i - 40) / 30.), 1100, 560)
def d_():  # two fingers on the words. ah
    HN = cv2.imread(A + "/../s08_letter/hand.png", -1).astype(np.float32) / 255; m = HN[..., 3] > .5; y_, x_ = np.nonzero(m.any(1))[0], np.nonzero(m.any(0))[0]; HN = HN[y_[0]:y_[-1] + 1, x_[0]:x_[-1] + 1]; HN[..., :3] *= HN[..., 3:] * np.float32([.60, .66, .74]); S = lambda u: paper9(["for every n", "a bigger prime"], u, 50, 340, 170)
    for i in frames("d"):
        on = ss(86, 88, i); mk = ss(16, 26, i); f = lamp(slab(gate(i), mk), on); hu = 1 - ss(27, 32, i); f = hatch(f, hu); dn = ss(8, 14, i) * (1 - ss(30, 37, i)); hx = 220 + 250 * ez((i - 15) / 11.)
        if i < 30: cy = SY + 372 - 150 * ss(0, 10, i); g = min(35, int(i * 1.2)); u = body("climb", g, SX - 20, cy + 60, SK, True); f = below(f, u); f = D.over(f, u * np.max([np.clip((40 - np.hypot(xx - q[0], yy - q[1])) / 3, 0, 1) for q in (at("climb", g, "l", SX - 20, cy + 60, SK, True), at("climb", g, "r", SX - 20, cy + 60, SK, True))], 0)[..., None]) if i > 3 else f
        if dn > 0: q = .60; f = shade(f, hx, 430, .3, .3 * dn); f = D.over(f, D.warp(HN, q, 222, HN.shape[0], hx, 432 - 640 * (1 - dn)))
        if i >= 30:
            v = i - 30; jump = max(0, 1 - ((v - 4) / 4.) ** 2) if v < 8 else 0
            if v < 8: f = D.over(f, body("party", 3, SX, SY - 150 * jump + (120 if v == 0 else 0), SK, True)); f = puff(f, SX, SY, v - 7, 1., 6)
            elif i < 62: f = shade(f, SX, SY, SK); f, *_ = writes(f, i, 0, S((i - 39) * 1.15))
            else:
                g = min(23, i - 62); f = shade(f, SX, SY, SK)
                if g < 16:
                    f = D.over(f, body("feed", g, SX, SY, SK, True)); a_, b2 = at("feed", g, "l", SX, SY, SK, True), at("feed", g, "r", SX, SY, SK, True); x, y = (a_[0] + b2[0]) / 2 - 20, (a_[1] + b2[1]) / 2 - 30; f = lay(f, S(99), x, y, 250, .05) if g < 6 else into(f, S(99), (g - 6) / 7., x, y, 250) if g < 13 else f
                else: f = D.over(f, body("hope", min(47, (i - 78) * 2 + (12 if i > 86 else 0)), SX, SY, SK, True))
        fin("d", i, f * (1 - .25 * ss(74, 84, i) * (1 - on)), 1.03 + .10 * ez((i - 62) / 26.), 1080, 560)
# ---- a wall of drawers. the cards stay empty: what is in here is not public yet
NAMES = [""] * 77; HL = {}
def hall(wv, lit=1.):  # wv(row, col) 0..1 = how much light is in the drawer
    TW, TH = 174, 98
    if not HL:
        t = cv2.resize(cv2.imread(P9 + "drawer.png")[..., :3].astype(np.float32) / 255, (TW * 3, TH * 3), interpolation=cv2.INTER_AREA); T = []
        for n in NAMES:
            T.append(t)
        HL.update(T=T, x=(W - 11 * TW) // 2, y=(H - 7 * TH) // 2 - 40)
        big = np.zeros((7 * TH * 3, 11 * TW * 3, 3), np.float32); [big.__setitem__((slice(r * TH * 3, (r + 1) * TH * 3), slice(c * TW * 3, (c + 1) * TW * 3)), T[r * 11 + c]) for r in range(7) for c in range(11)]; HL["big"] = big
    L = np.float32([[wv(r, c) for c in range(11)] for r in range(7)]); return HL["big"], L
def wall(wv, z, cx, cy):  # look at the wall from distance z, centre in drawers
    big, L = hall(wv); TW, TH = 522, 294; k = z / 3.; M = np.float32([[k, 0, 960 - cx * TW * k], [0, k, 520 - cy * TH * k]]); f = cv2.warpAffine(big, M, (W, H), flags=cv2.INTER_AREA if k < 1 else cv2.INTER_LINEAR, borderValue=(.02, .016, .02)); u, v = (xx - M[0, 2]) / (TW * k), (yy - M[1, 2]) / (TH * k); ins = (u >= 0) & (u < 11) & (v >= 0) & (v < 7); l = np.where(ins, L[np.clip(v, 0, 6.99).astype(int), np.clip(u, 0, 10.99).astype(int)], 0)[..., None]
    fu, fv = u % 1, v % 1; card = (np.clip(1 - np.maximum(np.abs(fu - .5) / .20, np.abs(fv - .41) / .11), 0, .12) / .12)[..., None]; near = np.exp(-((fu - .5) / .42) ** 2 - ((fv - .45) / .45) ** 2)[..., None]; g = f * (.22 + l * (.42 + .75 * near)) * np.float32([.72, .86, 1.0]); g = g * (1 - card * l * .55) + f * np.float32([.70, .92, 1.06]) * card * l * .55; return (g + near * l * np.float32([.015, .035, .055])).astype(np.float32), M
def o_():  # and then it moves
    B, man = wide(); W_, _ = wall(lambda r, c: .8, .92, 5.5, 3.5); rim = disc(*BC, BR, 3); inner = disc(*BC, BR - 8, 3)
    for i in frames("o"):
        f = lock(B, 2.2 + 5.5 * ez(i / 18.), [ss(2 + 1.1 * n, 5 + 1.1 * n, i) for n in range(11)]); th = 1.12 * ez((i - 17) / 34.) if i > 17 else 0.
        if th > 0:
            hx = BC[0] - BR; c, s = math.cos(th), math.sin(th); g = B * (1 - inner) + (W_ * (.55 + .45 * ss(18, 40, i)) + np.float32([.02, .05, .09])) * inner; q0 = np.float32([[hx, BC[1] - BR], [hx + 2 * BR, BC[1] - BR], [hx + 2 * BR, BC[1] + BR], [hx, BC[1] + BR]]); e = 2 * BR * c; gr = 1 + .22 * s; q1 = np.float32([[hx, BC[1] - BR], [hx + e, BC[1] - BR * gr], [hx + e, BC[1] + BR * gr], [hx, BC[1] + BR]]); M = cv2.getPerspectiveTransform(q0, q1); dr = cv2.warpPerspective(np.dstack([f * rim, rim]), M, (W, H), flags=cv2.INTER_LINEAR)
            off = np.float32([[1, 0, 46 * s], [0, 1, 0]]); ed = cv2.warpAffine(dr[..., 3:], off, (W, H)); ed = ed[..., None] if ed.ndim == 2 else ed; g = g * (1 - ed) + np.float32([.10, .13, .17]) * ed; f = D.over(g, np.dstack([dr[..., :3] * (1 - .45 * s), dr[..., 3:]])); spill = np.clip((yy - 900) / 60, 0, 1) * np.exp(-((xx - 1080 - (yy - 900) * .5) / (260 + 260 * s)) ** 2); f = f * (1 + .9 * s * spill[..., None] * np.float32([.6, .9, 1.2])) + (spill * s * .10)[..., None] * np.float32([.35, .65, 1.])
        rimlight = 1 + .5 * ss(20, 44, i); f = shade(f, 900, 1040, .22); m_ = man.copy(); m_[..., :3] *= rimlight; f = D.over(f, m_); f = D.over(f, body("back", 40 if i < 20 else 0, 905, 1046, .25, L1=(.44 + .3 * ss(20, 44, i),) * 3)); sh = 6 * math.exp(-(i - 17) / 3.) * math.cos((i - 17) * 2.) if i >= 17 else 0; f = puff(f, 1400, 1010, i - 18, 1.2, 10) if 18 <= i < 30 else f
        save("o", i, dust(cam(np.roll(f, int(sh), 0).astype(np.float32), 1. + .16 * ez((i - 14) / 40.), 1000, 640), i, 0, 1900, 200, 1000, 1.))
def h_():  # from one drawer to all of them
    _, man = wide(); ys, xs = np.nonzero(man[..., 3] > .5); mc = man[ys.min():ys.max() + 1, xs.min():xs.max() + 1]; r0, c0 = 3, 4
    for i in frames("h"):
        e = ez((i - 12) / 34.); z = 5.4 * (1 - e) ** 1.0 + 1.0 * e if False else math.exp(math.log(5.2) * (1 - e)); cx, cy = (c0 + .5) + (5.5 - c0 - .5) * e, (r0 + .42) + (3.68 - r0 - .42) * e; f, _ = wall(lambda r, c: float(np.clip((i - 10 - 2.6 * math.hypot(r - r0, (c - c0) * .8)) / 5., .06, 1)) if (r, c) != (r0, c0) else 1., z, cx, cy)
        u = ss(26, 40, i); g = np.clip((yy - 905) / 6, 0, 1)[..., None] * u; f = f * (1 - g) + (np.float32([.05, .065, .085]) * (1.5 - (yy - 905)[..., None] / 200)) * g
        if u > 0: k = 1 + .5 * (1 - u); f = shade(f, 420, 1040, .3); f = D.over(f, D.warp(mc * np.float32([1.1, 1.05, 1, 1]), .82, mc.shape[1] / 2, mc.shape[0], 330, 1056 + 200 * (1 - u))); f = D.over(f, body("back", min(47, 14 + i // 2), 500, 1060 + 200 * (1 - u), .19))
        save("h", i, dust(f.astype(np.float32), i, 0, 1900, 100, 900, .8))
# ---- jcat. his own video, in the light of this film
def warmly(a): g = a.mean(2, keepdims=True); d = a - g; sat = np.abs(d).max(2, keepdims=True); cy = np.clip((a[..., :1] - a[..., 2:]) * 2.2, 0, 1); rd_ = np.clip((a[..., 2:] - a[..., :1]) * 1.6, 0, 1); o = g * np.float32([.80, .92, 1.0]); o = o * (1 - cy) + (g * .35 + .30) * np.float32([.10, 1.15, .92]) * cy; return o * (1 - rd_) + g * np.float32([.55, .72, .85]) * rd_
MONO = lambda z: TYPE(z); RB = {}
LINE = '{"id":"run-042","task":{"name":"sort-list"},"reward":0.0,"traces":[{"nodes":[{"parent":0,"message":{"role":"user","content":"## Step 0\\n**Sort** the list in place.\\n- keep it stable\\n- no imports","tool_calls":[{"id":"call_0","name":"bash","arguments":"{\\"cmd\\":\\"pytest -q\\"}"}]},"token_ids":[812,90,4411],"logprobs":[-0.12,-0.03],"mask":[1,1]},{"parent":1,"message":{"role":"assistant","content":"## Step 1\\n**Sort** the list in place.","tool_calls":[{"id":"call_1","name":"bash"}]}},'  # the text of his jcat video
def ribbon():  # one line of json on one strip of paper. it does not end
    if "t" not in RB: F_ = MONO(80); w = int(F_.getlength(LINE)); im = Image.new("RGB", (w, 128), (226, 217, 198)); d = ImageDraw.Draw(im); d.text((0, 70), LINE, font=F_, fill=(34, 29, 36), stroke_width=1, stroke_fill=(34, 29, 36), anchor="lm"); d.rectangle((0, 0, w, 5), fill=(12, 10, 14)); d.rectangle((0, 122, w, 127), fill=(12, 10, 14)); RB["t"] = np.asarray(im)[..., ::-1].astype(np.float32) / 255
    return RB["t"]
def strip(f, y, hgt, scroll, amp=0., ln=300., ph=0., lit=1., x0=0, x1=W, way=1, blur=0):  # a stretch of it lying across the picture
    t = ribbon(); a, b = int(max(0, y - hgt / 2 - amp - 2)), int(min(H, y + hgt / 2 + amp + 3))
    if b <= a: return f
    X_, Y_ = xx[a:b, x0:x1], yy[a:b, x0:x1]; wv = amp * np.sin(X_ / ln + ph); v = (Y_ - y - wv) / hgt + .5; u = ((X_ + scroll * way) * 128. / hgt) % t.shape[1]; tt_ = cv2.blur(t, (int(blur) | 1, 1)) if blur > 1 else t; p = cv2.remap(tt_, u.astype(np.float32), (np.clip(v, 0, .999) * 128).astype(np.float32), cv2.INTER_AREA, borderMode=cv2.BORDER_REPLICATE); m = (np.clip((.5 - np.abs(v - .5)) * hgt, 0, 1))[..., None]; sh = 1 - .22 * np.cos(X_ / ln + ph)[..., None] * (amp > 0); f = f.copy(); f[a:b, x0:x1] = f[a:b, x0:x1] * (1 - m) + p * sh * lit * np.float32([.72, .86, .96]) * m; return f
def curl(f, pts, wd, scroll, lit=1.):  # the strip along a path through the air
    t = ribbon(); P = np.float32(pts); d = np.gradient(P, axis=0); n = np.stack([-d[:, 1], d[:, 0]], 1); n /= 1.; n /= np.linalg.norm(n, axis=1, keepdims=True) + 1e-6; U = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T) * 256 / (np.asarray(wd)[:-1] + np.asarray(wd)[1:]))]
    for q in range(len(P) - 1):
        w0, w1 = wd[q] / 2, wd[q + 1] / 2; e_ = d[q] / (np.hypot(*d[q]) + 1e-6) * 1.2; Q = np.float32([P[q] - n[q] * w0 - e_, P[q + 1] - n[q + 1] * w1 + e_, P[q + 1] + n[q + 1] * w1 + e_, P[q] + n[q] * w0 - e_]); a, b = np.floor(Q.min(0)).astype(int) - 1, np.ceil(Q.max(0)).astype(int) + 2; a = np.maximum(a, 0); b = np.minimum(b, (W, H))
        if (b - a <= 0).any(): continue
        o_ = scroll % (t.shape[1] - U[-1] - 60); u0 = int(o_ + U[q]); u1 = max(u0 + 2, int(o_ + U[q + 1]) + 1); M = cv2.getPerspectiveTransform(np.float32([[0, 0], [u1 - u0, 0], [u1 - u0, 128], [0, 128]]), np.float32(Q - a)); g = cv2.warpPerspective(np.dstack([t[:, u0:u1], np.ones((128, u1 - u0), np.float32)]), M, tuple(int(v) for v in b - a), flags=cv2.INTER_AREA, borderMode=cv2.BORDER_CONSTANT); s_ = lit * (.78 + .22 * abs(n[q][1])); R_ = f[a[1]:b[1], a[0]:b[0]]; f[a[1]:b[1], a[0]:b[0]] = R_ * (1 - g[..., 3:]) + g[..., :3] * s_ * np.float32([.72, .86, .96])
    return f
def floor_(f, y=930): m = np.clip((yy - y) / 5, 0, 1)[..., None]; return f * (1 - m) + np.float32([.055, .065, .085]) * (1.5 - (yy - y)[..., None] / 200) * m
def p_():  # just one drawer. just one line
    BX, BY = 800, 783; key = np.float32([[BX, 720], [BX - 40, 560], [BX - 190, 470], [BX - 380, 520], [BX - 440, 700], [BX - 330, 880], [BX - 60, 960], [BX + 220, 975], [BX + 480, 1000], [BX + 700, 1040], [BX + 1000, 1050]]); from scipy.interpolate import CubicSpline as CS; tq = np.r_[0, np.cumsum(np.hypot(*np.diff(key, axis=0).T))]; tq /= tq[-1]; fine = np.linspace(0, 1, 110); path = CS(tq, key)(fine); wd = np.interp(fine, [0, .2, .6, 1], [110, 130, 170, 210]); k, RX, RY = .62, 1225, 988; base_, _ = wall(lambda r, c: 1. if (r, c) == (6, 5) else .62, 3., 5.8065, 5.605); base_ = floor_(base_)
    for i in frames("p"):
        op = ss(23, 26, i) + .10 * math.exp(-(i - 26) / 3.) * math.cos(i * 1.4) * (i >= 26); f = base_.copy(); jit = 3 * math.sin(i * 2.6) * (14 <= i < 23)
        if op > 0 or jit:
            x0, x1, y0, y1 = BX - 244, BX + 244, BY - 130, BY + 130; fr = base_[y0:y1, x0:x1].copy(); f[y0 + 4:y1 - 4, x0 + 4:x1 - 4] = f[y0 + 4:y1 - 4, x0 + 4:x1 - 4] * (1 - min(1, op * 3)) + np.float32([.02, .018, .02]) * min(1, op * 3); card = np.dstack([fr, np.ones(fr.shape[:2], np.float32)]); im = Image.new("RGBA", (190, 60), (0, 0, 0, 0)); ImageDraw.Draw(im).text((95, 28), "run-042", font=TYPE(42), fill=(28, 24, 30, 255), anchor="mm")
            F_ = lambda g: lay(lay(g, card, BX + jit, BY + 40 * op, 488 * (1 + .09 * op), lit=1.), tex(im), BX + jit, BY - 27 + 34 * op, 150 * (1 + .09 * op), lit=1.); f = F_(f) if i < 25 else f
        else: F_ = None
        if i >= 25:
            n = int(np.clip((i - 24) * 7.2, 2, 109)); wob = np.stack([7 * np.sin(fine * 14 - i * .7), 9 * np.cos(fine * 11 - i * .8)], 1) * (fine[:, None] > .02); f = curl(f, (path + wob)[:n + 1], wd[:n + 1], 40 * i, 1.); f = F_(f)
        if i < 14: x = RX + 760 * (1 - i / 14.) ** 1.1; f = shade(f, x, RY, k); f = D.over(f, body("lamprun", (i * 2) % 12, x, RY, k, True, L0=(.92, 1., 1.08), L1=(.60, .58, .60)))
        else: g = min(59, int((i - 14) * (1.4 if i < 26 else 1.0) + (0 if i < 26 else 4.8))); f = shade(f, RX, RY, k); f = D.over(f, body("tug", g, RX + 30 * ss(24, 28, i), RY, k, True, L0=(.92, 1., 1.08), L1=(.60, .58, .60)))
        if i >= 34: f = strip(f, 1052 - 40 * ss(34, 50, i), 120, 60 * i, 14, 210, i * .3, .95, blur=9)
        sh = 6 * math.exp(-(i - 24) / 2.) * math.cos((i - 24) * 2.) if i >= 24 else 0; save("p", i, dust(cam(np.roll(f, int(sh), 0).astype(np.float32), 1.04 + .05 * ez(i / 60.), 960, 860), i, 0, 1900, 100, 900, .5))
ROWS = [(66 + 118 * n, 108) for n in range(9)]
def pages(f, i, sp, lit): return [f := strip(f, y, h_, sp + 700 * n, 0, 300, 0, lit * (1 - .06 * abs(n - 4)), way=1 if n % 2 == 0 else -1, blur=0) for n, (y, h_) in enumerate(ROWS)][-1]
def heap(f, i, u, front=True):  # it piles up. u = how high
    for n in range(4): y = 1130 - 78 * n + 420 * max(0, (n + 1) / 4. - u) * 1.0; f = strip(f, y, 122, 900 * n + 14 * i * (u < 1), 20 + 5 * n, 170 + 30 * n, 1.7 * n + .05 * i, .92 - .10 * n, way=1 if n % 2 else -1) if y < 1180 else f
    return f
def j_():  # he starts so well
    k, RX, RY = .74, 1360, 1000
    for i in frames("j"):
        sp = 9. * i + .42 * max(0, i - 14) ** 2; f = pages(np.zeros((H, W, 3), np.float32), i, sp, 1.); po = np.exp(-((xx - 720) / 760) ** 2 - ((yy - 480) / 560) ** 2)[..., None]; f = f * (.16 + .62 * po) * (1 - .55 * np.exp(-((xx - RX) / 300) ** 4 - ((yy - 760) / 420) ** 4)[..., None]); g = min(95, int(i * 1.16)); f = shade(f, RX, RY, k); f = D.over(f, body("reader", g, RX, RY, k, True, L0=(.86, .94, 1.02), L1=(.50, .48, .50))); f = heap(f, i, ss(26, 80, i)); save("j", i, dust(cam(f.astype(np.float32), 1.02 + .08 * ez((i - 20) / 60.), 1300, 640), i, 0, 1900, 100, 900, .4), 1 - .78 * ss(66, 83, i))
def person(n):  # him out of the black
    P = rd(n); m = np.clip((P.max(2) - .05) / .05, 0, 1); m = cv2.morphologyEx(m, cv2.MORPH_CLOSE, np.ones((9, 9), np.uint8)); s_ = (m > .5).astype(np.uint8); cs, _ = cv2.findContours(np.pad(s_, ((0, 3), (0, 0)), constant_values=1), cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_NONE); q = np.zeros((H + 3, W), np.uint8); cv2.drawContours(q, [c for c in cs if cv2.contourArea(c) > 3000], -1, 255, -1); m = cv2.GaussianBlur(q[:H].astype(np.float32) / 255, (0, 0), 1.); return P, m[..., None]
def hallbg(): return cv2.GaussianBlur(wall(lambda r, c: .5, 1.25, 5.5, 3.5)[0], (0, 0), 9) * .42
def k_():  # a light. a hand
    P, m = person("pat"); bg = hallbg(); k, RX, RY = .60, 1228, 1012; hz = np.exp(-(np.maximum(0, 1010 - xx) / 90) ** 2) * (xx > 860) * np.exp(-((yy - 520) / 150) ** 2)
    for i in frames("k"):
        on = ss(4, 22, i) * flick(i); come = 1 - ez((i - 2) / 22.); dy = -34 * (1 - ss(26, 32, i)) + 44 * (ss(30, 33, i) - ss(34, 38, i)) - 20 * (ss(36, 40, i) - ss(42, 45, i)) + 42 * (ss(43, 46, i) - ss(47, 51, i)) - 46 * ss(51, 59, i); dx = -8 * math.sin((i - 30) * .5) * (30 < i < 52); mp = ((xx - hz * dx).astype(np.float32), (yy - hz * dy).astype(np.float32)); Q = cv2.remap(np.dstack([P, m]), *mp, cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
        d = np.hypot(xx - 450, yy - 880); L = np.clip(1.25 - d / (300 + 1500 * on), .05, 1)[..., None]; f = bg * (.10 + .9 * on) * L * 1.6; f = shade(f, RX, RY, k); g = min(83, i); f = D.over(f, body("patted", g, RX, RY, k, True, L0=[.20 + .78 * on, .16 + .72 * on, .16 + .66 * on][::-1], L1=(.18, .17, .19), warm=-1)); f = heap(f, 80, .74 - .10 * ss(52, 60, i)) * (1 - (yy > 0)[..., None] * 0); fl = np.where((yy > 900)[..., None], .12 + .88 * np.clip(L * on * 1.2, 0, 1), 1.); f = f * fl
        q = cv2.warpAffine(Q, np.float32([[1, 0, -240 * come], [0, 1, 26 * come]]), (W, H), flags=cv2.INTER_LINEAR); f = f * (1 - q[..., 3:]) + q[..., :3] * q[..., 3:] * (.12 + .88 * on); f = f + np.exp(-((xx - 450 + 240 * come) / 330) ** 2 - ((yy - 880) / 330) ** 2)[..., None] * np.float32([.02, .055, .10]) * on
        save("k", i, dust(cam(f.astype(np.float32), 1.0 + .10 * ez((i - 24) / 50.), 1120, 560), i, 0, 1900, 100, 900, .7), .2 + .8 * ss(0, 8, i))
def g_():  # here you go
    P, m = person("give"); bg = hallbg(); k, RX, RY = .52, 1560, 1050; im = Image.new("RGBA", (300, 340), (0, 0, 0, 0)); d = ImageDraw.Draw(im); [d.text((150, y), t, font=fnt(z), fill=(34, 28, 34, 255), anchor="mm") for t, y, z in (("here", 62, 66), ("you go", 128, 66), ("jcat", 246, 104))]; d.line((40, 180, 260, 184), fill=(34, 28, 34, 255), width=5); tg = tex(im)
    for i in frames("g"):
        fk = flick(i); L = np.clip(1.3 - np.hypot(xx - 1030, yy - 730) / 1500, .1, 1)[..., None]; f = bg * L * 1.7 * fk; dx = 40 * (1 - ez(i / 14.)); sw = .5 * math.sin(i * .22); q = cv2.warpAffine(np.dstack([P, m]), np.float32([[1, 0, -dx], [0, 1, sw]]), (W, H), flags=cv2.INTER_LINEAR); f = f * (1 - q[..., 3:]) + q[..., :3] * q[..., 3:] * fk; f = lay(f, tg, 1256 - dx, 703 + sw, 128, .01, lit=1.); f = shade(f, RX, RY, k); gg = min(71, 38 + i // 2) if i < 40 else min(71, 50 + (i - 40)); f = D.over(f, body("light", gg, RX, RY, k, True, L0=(.62, .92, 1.12), L1=(.30, .28, .30), warm=-1)); f = heap(f, 80, .50)
        save("g", i, dust(cam(f.astype(np.float32), 1.0 + .34 * ez((i - 6) / 46.), 1330, 690), i, 0, 1900, 100, 900, .7))
def l_():  # now it is his light
    LN = cv2.imread(P9 + "lantern.png", -1).astype(np.float32) / 255; LN[..., :3] *= LN[..., 3:]; y_, x_ = np.nonzero(LN[..., 3] > .5); LN = LN[y_.min():y_.max() + 1, x_.min():x_.max() + 1]; lx0 = 1016 - x_.min(); im = Image.new("RGBA", (120, 170), (0, 0, 0, 0)); ImageDraw.Draw(im).text((60, 92), "jcat", font=fnt(50), fill=(34, 28, 34, 255), anchor="mm"); t_ = tex(im); k, RX, RY = .66, 455, 1010; ks = .25
    for i in frames("l"):
        fk = flick(i); run = i >= 88; x = RX + (0 if not run else 15 * (i - 88) + .9 * (i - 88) ** 2); a, g = ("holder", min(83, i)) if not run else ("lamprun", (i - 88) % 12); u = body(a, g, x, RY, k, False, L0=(.40, .44, .50), L1=(1.12, .92, .66)[::-1], warm=-1); h1, h2 = at(a, g, "l", x, RY, k, False), at(a, g, "r", x, RY, k, False); cx, cy = (h1[0] + h2[0]) / 2 + 34, (h1[1] + h2[1]) / 2 + 26; LX, LY = cx - 26, cy + 160
        rad = 200 + 1900 * ez((i - 10) / 30.); d = np.hypot(xx - LX, (yy - LY) * 1.05); lit = np.clip(1.15 - d / rad, 0, 1)[..., None] ** .8; far = np.clip(1.30 - d / 1700, .3, 1)[..., None]; p = ss(26, 40, i); f = pages(np.zeros((H, W, 3), np.float32), i, 3 * i, .62) * lit * (1 - .97 * ss(22, 36, i)) if i < 37 else np.zeros((H, W, 3), np.float32) + .01; f = f + hallbg_() * lit * p
        n = int(np.clip(24 + (i - 30) * 1.05, 24, 103)); fr = JC(cv2.imread(P9 + f"jcat/v_{n:03d}.png").astype(np.float32) / 255); fr = np.ascontiguousarray(fr[:int(fr.shape[0] * .60), :int(fr.shape[1] * .86)]); cv2.rectangle(fr, (0, 0), (fr.shape[1] - 1, fr.shape[0] - 1), (.03, .03, .04), 7); w = 1200; h = w * fr.shape[0] / fr.shape[1]; WX, WY = 1212, 470; q = lay(np.zeros((H, W, 3), np.float32), np.dstack([fr, np.ones(fr.shape[:2], np.float32)]).astype(np.float32), WX, WY + 30 * (1 - p), w * (.94 + .06 * p), lit=1.); m = (q.sum(2, keepdims=True) > 0) * p; f = f * (1 - m) + q * (.40 + .66 * far) * fk * m; f = f * (1 - p) + sign(f.copy(), WX, WY - h / 2 - 58) * p
        f = shade(f, x, RY, k); f = D.over(f, u); LL = D.warp(LN, ks * 1.0, lx0 + 260, 14, cx - 26, cy - 24, .05 * math.sin(i * .5) * (1 + run)); f = D.over(f, LL * np.float32([fk, fk, fk, 1])); f = J.over_hands_(f, u, (h1, h2), 34) if hasattr(J, "over_hands_") else D.over(f, u * np.max([np.clip((36 - np.hypot(xx - q_[0], yy - q_[1])) / 3, 0, 1) for q_ in (h1, h2)], 0)[..., None]); f = f + np.exp(-(d / 230) ** 2)[..., None] * np.float32([.03, .09, .16]) * fk
        save("l", i, dust(cam(f.astype(np.float32), 1. + .04 * ez(i / 70.), 960, 560), i, 0, 1900, 100, 900, .6), 1 - ss(LEN["l"] - 11, LEN["l"] - 1, i))
HB = {}
def hallbg_(): return HB.setdefault("b", hallbg())
def sign(f, x, y): im = Image.new("RGBA", (300, 104), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 299, 103), 10, (9, 8, 11, 255)); d.rounded_rectangle((7, 7, 292, 96), 6, (150, 128, 84, 255)); d.text((150, 56), "jcat", font=TYPE(72), fill=(20, 17, 22, 255), anchor="mm"); return lay(f, tex(im), x, y, 230)
def JC(v):  # only the window, not the cream around it
    d = v.mean(2) < .40; xs, ys = np.where(d[100:900].mean(0) > .45)[0], np.where(d[:, 200:1700].mean(1) > .45)[0]; x0, x1, y0, y1 = xs.min(), xs.max(), ys.min(), ys.max(); a = v[y0:y1 + 1, x0:x1 + 1]; a = warmly(a) * np.float32([.80, .90, .96]); a = np.ascontiguousarray(a).astype(np.float32); cv2.rectangle(a, (0, 0), (a.shape[1] - 1, a.shape[0] - 1), (.03, .03, .04), 7); return a
if __name__ == "__main__": os.makedirs(R, exist_ok=True); [globals()[q + "_"]() for q in sys.argv[1:]]
