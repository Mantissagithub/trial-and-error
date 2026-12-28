"""scene 10, october: the shape.  python3 s10/scene.py o p r m k b n d e f   (RG=from:to for a part)
o a list for october. p his notes page. r he reads. m the race runs on the paper. k one ticked off. b his blog, down to one sentence. n two meters under that sentence. d the dial, 87, 77. e a hundred and one bears. f his hand over his face, second tick"""
import importlib.util, json, os, sys
S10 = os.path.dirname(os.path.abspath(__file__)); A = os.path.dirname(S10); _s = importlib.util.spec_from_file_location("s9", A + "/s9/scene.py"); K = importlib.util.module_from_spec(_s); _s.loader.exec_module(K)
J, D, W, H, ss, xx, yy, VIG, math, np, cv2, cam, ez, fnt, TYPE, CARVE, tex, lay, strip, curl, dust, flick = [getattr(K, n) for n in "J D W H ss xx yy VIG math np cv2 cam ez fnt TYPE CARVE tex lay strip curl dust flick".split()]
from PIL import Image, ImageDraw
P = A + "/../s10_shape/"; R = S10 + "/raw"; LEN = dict(o=48, p=40, r=44, m=104, k=34, b=64, n=144, d=72, e=116, f=40); ORD = {k: f"{i + 1:02d}{k}" for i, k in enumerate(LEN)}; INKC = (34, 28, 34, 255); CREAM = (226, 217, 198, 255); DL = 894
def frames(k): return range(*map(int, os.environ.get("RG", f"0:{LEN[k]}").split(":")))
def save(k, i, f, fade=1.): cv2.imwrite(f"{R}/{ORD[k]}_{i:03d}.png", (np.clip(f * VIG * fade, 0, 1) * 255).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
def rd(n): return cv2.resize(cv2.imread(P + n + ".png")[..., :3].astype(np.float32) / 255, (W, H), interpolation=cv2.INTER_AREA)
def cutout(n): a = cv2.imread(P + n + ".png", -1).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]; return a
def talk(s): K.LINE = s; K.RB.clear()
FRUIT = "ok so. 3 apples. and 5 bananas. that is 8. and 6 oranges. that is 14. then 2 are gone. 14 minus 2 is 12. so 12. wait. let me check that again. 3 apples and 5 bananas. is a banana a fruit. yes. so 8. "; WALLY = "ok. the first bear is 4 dollars. then 50 cents less. so 3.50. for all of them? or less every time? then bear 9 is free. and bear 10 gives me money? wait. let me start again. "
E_ = {}
def empty():  # the desk without him
    if not E_:
        a = rd("oops"); b = np.zeros_like(a) + a[300:500, 20:200].mean((0, 1)); b[:158, 790:1130] = a[:158, 790:1130]; d = a[DL:].copy(); n = 52; d[:n, 380:1420] = d[n:2 * n, 380:1420][::-1] * np.linspace(.92, 1., n)[:, None, None]; b[DL:] = d; b[DL - 3:DL + 3] = b[DL - 3:DL + 3] * .5; E_["b"] = b; E_["lamp"] = a[:158, 790:1130]
    return E_["b"]
def desk(z, line, cx=960):  # a closer look at the same desk
    b = empty(); M = np.float32([[z, 0, cx - 960 * z], [0, z, line - DL * z]]); f = cv2.warpAffine(b, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE); return f
def hands(n, i, x, y, k, flip): return [(x + (h[0] - 1024) * k * (-1 if flip else 1), y + (h[1] - 1080) * k) for h in K_H(n)[str(i // 2 * 2)]]
HJ = {}
def K_H(n): return HJ.setdefault(n, json.load(open(f"{S10}/hands/{n}.json")))
def body(n, i, x, y, k, flip=False, rot=0., L0=(.70, .86, .98), L1=(.40, .42, .46)):  # one lamp above
    u = D.warp(D.act(n, i, "s10"), k, 1024, 1080, x, y, rot, flip); c = u[..., :3]; own = np.clip((c.max(2) - .72) / .12, 0, 1) * ((c[..., 1] - c[..., 0] > .35) | (np.minimum(c[..., 0], c[..., 2]) - c[..., 1] > .30)); own = own[..., None]; w = np.clip((y - yy) / (800 * k), 0, 1)[..., None]; L = np.float32(L0) * w + np.float32(L1) * (1 - w); return np.dstack([c * (L * (1 - own) + own), u[..., 3:]])
MT = {}
def meter(f, n, i, x, y, k, flip, val, jolt=0., pop=0.):  # sits on his comb. returns where the paper comes out
    if "m" not in MT: MT["m"] = cutout("meter")
    h = hands(n, i, x, y, k, flip)[2:]; a, b = sorted(h); mx, my = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 10 * k - pop; r = .8 * math.atan2(b[1] - a[1], b[0] - a[0]) + jolt; im = Image.new("RGBA", (860, 236), (0, 0, 0, 0)); ImageDraw.Draw(im).text((430, 132), val, font=TYPE(230), fill=INKC, stroke_width=3, stroke_fill=INKC, anchor="mm")
    m = MT["m"].copy(); t = tex(im); s_ = m[474:710, 591:1451]; m[474:710, 591:1451] = s_ * (1 - t[..., 3:]) + t; q = 470 * k / 1272; u = D.warp(m, q, 1021, 962, mx, my, r); u[..., :3] *= np.float32([.78, .92, 1.]); c, s = math.cos(r), math.sin(r); return D.over(f, u), (mx + 116 * q * s, my - 116 * q * c)
def card(lines, w, h, z, col=CREAM):
    im = Image.new("RGBA", (w, h), col); d = ImageDraw.Draw(im); [d.text((w / 2, h / 2 + (j - (len(lines) - 1) / 2) * z * 1.05), t, font=fnt(z), fill=INKC, anchor="mm") for j, t in enumerate(lines)]; d.rectangle((0, 0, w - 1, h - 1), outline=(12, 10, 14, 255), width=6); return tex(im)
def stand(f, t, x, y, w, rot=0., lit=.9):  # a card standing on the desk
    h = w * t.shape[0] / t.shape[1]; f = K.shade(f, x, y, w / 640); return lay(f, t, x, y - h / 2, w, rot, lit=lit)
def spline(P_, n=90):
    from scipy.interpolate import CubicSpline as CS
    P_ = np.float32(P_); t = np.r_[0, np.cumsum(np.hypot(*np.diff(P_, axis=0).T))]; t /= t[-1]; return CS(t, P_)(np.linspace(0, 1, n))
def flow(f, o, i, x1, y1, side, wd, n, sc, tail):  # the receipt: out of the slot, one loop, down to the desk
    q = np.linspace(0, 1, 90); a = spline([o, (o[0] + side * 130, o[1] + 26), (o[0] + side * 290, o[1] + 6), (x1, (o[1] + y1) / 2), (x1 - side * 40, y1), *tail]); a = a + np.stack([6 * np.sin(q * 13 - i * .7), 8 * np.cos(q * 10 - i * .8)], 1) * (q[:, None] > .03); n = int(np.clip(n, 0, 89)); return curl(f.copy(), a[:n + 1], (wd * (.62 + .88 * np.minimum(1, q * 2.2)))[:n + 1], sc, 1.) if n > 1 else f
def sea(f, i, top, move=0., x0=0, x1=W, rows=16, lit=1.):  # paper, up to here
    for n in range(rows):
        y = top + 74 * n + 14 * math.sin(n * 2.1)
        if y < H + 90: f = strip(f, y, 124, 911 * n + move * (1 + .3 * (n % 3)), 24 + 7 * (n % 3), 190 + 37 * (n % 4), 1.9 * n + .04 * move * .1, lit * (.98 - .10 * (n % 3)), x0, x1, 1 if n % 2 else -1)
    return f
PG = {}
def page(n):
    if n not in PG: PG[n] = cv2.imread(P + "pages/" + n + ".png").astype(np.float32) / 255
    return PG[n]
LIME = np.float32([.10, .86, .66])
def sweep(shape, boxes, u):  # the marker, line after line. u 0..1
    m = np.zeros(shape[:2], np.float32); tot = sum(b[2] for b in boxes); g = u * tot
    for x, y, w, h in boxes:
        v = min(max(g, 0), w); g -= w
        if v > 0: cv2.rectangle(m, (int(x - 5), int(y - 3)), (int(x + v + 5), int(y + h + 3)), 1., -1)
    return m[..., None]
def crop(n, x, y, w, h, boxes=(), u=0.):  # a piece of his page in css pixels, his page is dark
    a = page(n)[2 * y:2 * (y + h), 2 * x:2 * (x + w)].copy(); a = np.clip((a - .03) * 1.45 + .055, 0, 1)
    if u > 0: m = sweep(a.shape, [(2 * (b[0] - x), 2 * (b[1] - y), 2 * b[2], 2 * b[3]) for b in boxes], u); a = a * (1 - m) + m * np.clip(LIME * .62 * (1 - a.max(2, keepdims=True)) + a.max(2, keepdims=True) * .98, 0, 1)
    cv2.rectangle(a, (0, 0), (a.shape[1] - 1, a.shape[0] - 1), (.20, .24, .28), 5); return np.dstack([a, np.ones(a.shape[:2], np.float32)]).astype(np.float32)
def paperpage(scale, px, py, sx, sy, u=0.):  # the real first page with his own marker in it. page point (px, py) lands on (sx, sy)
    a = page("paper-01"); M = np.float32([[scale, 0, sx - scale * px], [0, scale, sy - scale * py]]); f = cv2.warpAffine(a, M, (W, H), flags=cv2.INTER_AREA if scale < .8 else cv2.INTER_CUBIC, borderValue=(.02, .02, .025)); f = np.clip(f, 0, 1)
    if u > 0: m = sweep(a.shape, [(609, 904, 613, 29)], u); m = cv2.warpAffine(m, M, (W, H), flags=cv2.INTER_LINEAR)[..., None]; f = f * (1 - m) + f * np.float32([.22, .95, .74]) * m
    return f * np.float32([.76, .87, .95])
def r_():  # october, a paper
    B = rd("reading"); T0, CX, CY = 30, 972, 748
    for i0 in frames("r"):
        i = i0 + 14
        on = (1. if i >= 8 else .55 if i in (4, 5) else 0.) * flick(i); f = B * on; f = K.shade(f, 1640, 1004, .42); u = body("bears", min(10, i // 3), 1640, 1004, .42, True); u[..., :3] *= on; f = D.over(f, u); z = 1.0 + .06 * ez(i / 30.) + .9 * ez((i - 24) / 16.) ** 2; f = cam(f.astype(np.float32), z, CX, CY - 60)
        if i >= T0:  # the sheet turns round to us
            t = ez((i - T0) / 18.); w = 350 * z * (1 - t) + 1500 * t; x, y = 985 * (1 - t) + 960 * t, 770 * (1 - t) + 1000 * t; m = ss(T0 + 5, T0 + 13, i); a = page("paper-01") * m + (1 - m); a = np.dstack([a * np.float32([.76, .87, .95]), np.ones(a.shape[:2], np.float32)]).astype(np.float32); f = f * (1 - .97 * t); f = lay(f, a, x, y, w, .02 * (1 - t), lit=1.)
        save("r", i0, dust(f.astype(np.float32), i, 0, 1900, 100, 900, .5))
def card1(t, z=62, pad=44): w = int(fnt(z).getlength(t)) + pad; return card([t], w, int(z * 1.55), z)
def m_():  # increasing the number of loops during training
    NM = card1("same depth"), card1("grows"); S1, S2 = card1("small training"), card1("big training"); TY = 742; k = .40; q = k / .68
    for i in frames("m"):
        t = ez((i - 14) / 18.); sc = math.exp(math.log(1500 / 1955.) * (1 - t) + math.log(2.35) * t); px, py = 977 * (1 - t) + 915 * t, 1304 * (1 - t) + 918 * t; f = paperpage(sc, px, py, 960, 1000 * (1 - t) + 470 * t, ss(33, 43, i)); go = ez((i - 44) / 10.)
        if go > 0:  # the marker line becomes the track
            f = cv2.GaussianBlur(f, (0, 0), .1 + 7 * go) * (1 - .84 * go); y = 470 + (TY - 470) * go; h = 38 * (1 - go) + 15 * go; x0, x1 = 240 * (1 - go) - 20 * go, 1682 * (1 - go) + 1940 * go; cv2.rectangle(f, (int(x0), int(y - h)), (int(x1), int(y + h)), tuple(float(v) for v in LIME * .80), -1); run = max(0, i - 50) * 26.
            for n in range(-1, 24): v = (n * 90 - run) % 2160 - 60; cv2.rectangle(f, (int(v), int(y - 3)), (int(v + 34), int(y + 3)), (.06, .40, .30), -1) if go > .95 else None
            for card_, at in ((S1, 72), (S2, 95)): v = 960 + (at - i) * 50; f = stand(f, card_, v, TY + 176, 330) if -300 < v < 2200 else f
            e = ss(47, 54, i); gap = 0 if i < 60 else 250 * ss(60, 72, i) + 440 * ss(78, 96, i); xs, xg = 560 - .42 * gap, 860 + .58 * gap
            if e > 0:
                for who, x, nm in (("s", xs, 0), ("g", xg, 1)):
                    yb = TY - 12 - 0; f = K.shade(f, x, yb, k); four = (lambda m: 0 if who == "s" or i < 58 + 2 * m else min(1.15, (i - 57 - 2 * m) / 2.) if i < 61 + 2 * m else 1.)
                    for m, (a, b, s_) in enumerate(((-186, -440, 1), (-186, -288, 1), (-338, -440, four(0)), (-338, -288, four(1)))): f = fanbox(f, x + a * q, yb + b * q + 4 * math.sin(i * .9 + m + nm), 70 * q, i * (.5 if who == "s" or i < 60 else 1.4) + m, s_)
                    nn, g = ("up", int(i * 1.6) % 24) if who == "s" else ("up", int(i * 1.9 + 9) % 24) if i < 58 else ("rush", i % 8); f = D.over(f, body(nn, g, x, yb, k, L0=(.86, .92, .96), L1=(.50, .50, .54))); f = lay(f, NM[nm], x + 6, yb - 400 * k * 2.45, (250 if nm == 0 else 170), .02 * math.sin(i * .4 + nm), lit=.95)
                if gap > 60:  # how far ahead
                    yy_ = TY + 58; a, b = int(xs), int(xg); [cv2.line(f, p1, p2, (.62, .74, .84), 6, cv2.LINE_AA) for p1, p2 in (((a, yy_), (b, yy_)), ((a, yy_ - 16), (a, yy_ + 16)), ((b, yy_ - 16), (b, yy_ + 16)))]; big = i >= 84; im = Image.new("RGBA", (1000, 130), (0, 0, 0, 0)); ImageDraw.Draw(im).text((500, 70), ("1.55×" if big else "1.30×") + " less compute", font=TYPE(100), fill=(226, 217, 198, 255), stroke_width=2, stroke_fill=(226, 217, 198, 255), anchor="mm"); pop = 1 + .25 * math.exp(-(i - (84 if big else 68)) / 2.) if i >= 68 else 0; f = lay(f, tex(im), 960, 190, 960 * pop, lit=1.) if pop else f
        save("m", i, dust(f.astype(np.float32), i, 0, 1900, 100, 900, .4))
def olist(f, x, y, w, t1=0., t2=0.):  # two things for october
    im = Image.new("RGBA", (620, 400), CREAM); d = ImageDraw.Draw(im); d.text((40, 66), "october", font=fnt(92), fill=INKC, anchor="lm"); d.line((40, 122, 330, 118), fill=INKC, width=6)
    for n, (t, u) in enumerate((("scaling exponents", t1), ("length penalties", t2))):
        yb = 196 + 118 * n; d.rectangle((526, yb - 30, 586, yb + 30), outline=INKC, width=7); d.text((40, yb), t, font=fnt(63), fill=INKC, anchor="lm")
        if u > 0:  # down, then up
            P_ = [(530, yb - 4), (552, yb + 26), (606, yb - 54)]; a = min(1, u / .35); b = max(0, (u - .35) / .65); q = [P_[0], (P_[0][0] + (P_[1][0] - P_[0][0]) * a, P_[0][1] + (P_[1][1] - P_[0][1]) * a)] + ([(P_[1][0] + (P_[2][0] - P_[1][0]) * b, P_[1][1] + (P_[2][1] - P_[1][1]) * b)] if b > 0 else []); d.line(q, fill=INKC, width=25, joint="curve"); d.line(q, fill=(150, 206, 40, 255), width=15, joint="curve")
    d.rectangle((0, 0, 619, 399), outline=(12, 10, 14, 255), width=7); return stand(f, tex(im), x, y, w, 0, .93)
LX, LY, LW, RXL, RKL = 1450, 1000, 372, 1812, .47
def ticker(f, g, on=True):  # roku beside the list, pencil in his hand
    f = K.shade(f, RXL, 1008, RKL); bd = body("tick_", g, RXL, 1008, RKL, True); f = D.over(f, bd); h = hands("tick_", g, RXL, 1008, RKL, True)[1]
    if g < 18: f = pencil(f, h[0] - 26, h[1] + 4, 2.75, .8); f = D.over(f, bd * np.clip((21 - np.hypot(xx - h[0], yy - h[1])) / 3, 0, 1)[..., None])
    return f
def o_():  # october. two things to write about
    B = rd("typing")
    for i in frames("o"): on = (1. if i >= 7 else .55 if i in (3, 4) else 0.) * flick(i); f = ticker(olist(B.copy(), LX, LY, LW), 0) * on; save("o", i, dust(cam(f.astype(np.float32), 1. + .55 * ez((i - 12) / 22.), 1800, 1040), i, 0, 1900, 100, 900, .5 * on))
def p_():  # the first one: his notes
    B = rd("typing"); dx = 420; f0 = np.empty_like(B); f0[:, :W - dx] = B[:, dx:]; f0[:, W - dx:] = B[:, W - 1:W]; f0[DL:, W - dx:] = B[DL:, W - dx:][:, ::-1]; A_ = crop("notes", 130, 130, 840, 560); PW, X = 1010, 1375
    f0[DL - 6:, W - dx - 60:W - dx] = f0[DL - 6:, W - dx - 60:W - dx] * np.linspace(1, 0, 60)[None, :, None] + f0[DL - 6:, W - dx:W - dx + 60][:, ::-1] * np.linspace(0, 1, 60)[None, :, None]
    for i in frames("p"): a = ss(-3, 6, i); glow = np.exp(-((xx - X) / 760) ** 2 - ((yy - 500) / 480) ** 2)[..., None] * np.float32([.05, .045, .04]) * a; f = lay(f0 * (1 + .02 * math.sin(i * 2.3)) + glow, A_, X, 490 + 26 * (1 - a), PW * (.96 + .04 * a), lit=1.); save("p", i, dust(cam(f.astype(np.float32), 1.0 + .03 * i / 40., 1150, 500), i, 0, 1900, 100, 900, .5))
def k_():  # one down
    B = rd("typing")
    for i in frames("k"): g = min(39, int(i * 1.25)); f = ticker(olist(B.copy(), LX, LY, LW, ss(6, 14, i)), g); save("k", i, dust(cam(f.astype(np.float32), 1.55 + .06 * ez(i / 34.), 1800, 1040), i, 0, 1900, 100, 900, .5))
SC = 1420 / 780.
def b_():  # the second one: his own blog. down to the one sentence that everything after this is about
    a = page("blog"); a = np.clip((a - .03) * 1.45 + .055, 0, 1)
    for i in frames("b"):
        u = ez((i - 30) / 20.); cy = 262 + (936 - 262) * u; sy = 470 + (150 - 470) * u; s_ = SC / 2; f = cv2.warpAffine(a, np.float32([[s_, 0, 960 - 1080 * s_], [0, s_, sy - 2 * cy * s_]]), (W, H), flags=cv2.INTER_AREA, borderValue=(.055, .055, .055)); sp = 674 * SC * (ez((i + 1 - 30) / 20.) - u)
        if sp > 6: f = cv2.blur(f, (1, 1 + 2 * int(sp / 4)))
        q = ss(50, 60, i); box = ((np.abs(xx - 960) < 710) & (np.abs(yy - 150) < 62)).astype(np.float32)[..., None]; f = f * (1 - q * (1 - box)); f = f * (1 - q) + lay(f, crop("blog", 150, 902, 780, 68), 960, 150, 1420, lit=1.) * q; save("b", i, dust(f.astype(np.float32), i, 0, 1900, 100, 900, .3), ss(-3, 4, i))
def n_():  # both cost the same at 512. after that
    B = desk(1.55, 800, 960); talk(FRUIT); q = card(["3 apples", "5 bananas", "6 oranges", "eat 2", "how many left?"], 540, 440, 78); a12 = card(["12"], 200, 190, 150, (176, 220, 60, 255)); N1, N2 = card1("capped linear"), card1("concave"); k, XL, XR, RY = .62, 500, 1420, 978
    T = [44, 49, 55, 62, 70, 79, 89, 100]; V = [512, 526, 538, 548, 556, 562, 567, 571]; b1 = [(581.4, 911.3, 239, 20)]; b2 = [(166, 939.3, 461, 20)]
    for i in frames("n"):
        f = B.copy(); f = stand(f, q, 960, 940, 330, 0); v = int(min(512, i / 44. * 512)); LNW = 1420
        if i < 46: n1, g1 = "count", i
        elif i < 82: n1, g1 = "free", min(46, int((i - 46) * 1.35))
        else: n1, g1 = "babble", (i - 82) % 24
        g2 = (i + 6) % 24 if i < 104 else 34 + min(25, int((i - 104) * .72)); jl = .10 * math.exp(-(i - 44) / 2.5) * math.cos((i - 44) * 2.2) if i >= 44 else .012 * math.sin(i * 2.4); jj = max([n for n, t in enumerate(T) if t <= i], default=-1); vr = V[jj] if jj >= 0 else v; hit = .05 * math.exp(-(i - T[jj]) / 1.6) * (-1) ** jj if jj >= 0 else -.012 * math.sin(i * 2.1)
        for x, n_a, g, fl, val, jt, nm in ((XL, n1, g1, False, v, jl, N1), (XR, "sweat", g2, True, vr, hit, N2)):
            f = K.shade(f, x, RY, k); bd = body(n_a, g, x, RY, k, fl); f = D.over(f, bd); f, o = meter(f, n_a, g, x, RY, k, fl, str(val), jt)
            if x == XL: L = 4 + i * 1.35 if i < 44 else 64 if i <= 80 else 64 + (i - 80) * 5; run = 11. * min(i, 44) + (44. * (i - 80) if i > 80 else 0); f = flow(f, o, i if i < 44 or i > 80 else 44, 130, 930, -1, 72, L, run, [(60, 1010), (-90, 1000)])
            elif i < 110: f = flow(f, o, T[max(0, jj)] if jj >= 0 else i, 1790, 930, 1, 72, 4 + i * 1.35 if i < 44 else 64 + jj, 11. * min(i, 44) + 24 * max(0, jj), [(1850, 1010), (2010, 1000)])
            if x == XR and i < 104:
                for m in range(3): t = ((i + 5 * m) % 15) / 15.; X_, Y_ = int(x + (-1) ** m * (165 + 70 * t)), int(600 - 70 * t + 200 * t * t); [cv2.ellipse(f, (X_, Y_), (a_, int(a_ * 1.5)), 0, 0, 360, c_, -1, cv2.LINE_AA) for a_, c_ in ((11, (.03, .03, .04)), (7, (.95, .92, .86)))]
            if x == XR and i >= 110: h = hands("sweat", g, x, RY, k, fl); up = ss(110, 113, i); f = lay(f, a12, h[1][0] - 4, h[1][1] - 56 * up, 150 * (.6 + .4 * up), .05 * math.sin(i * .5), lit=.98); f = D.over(f, bd * np.clip((32 - np.hypot(xx - h[1][0], yy - h[1][1])) / 3, 0, 1)[..., None])
            f = stand(f, nm, x, 1030, 300 if x == XL else 210, 0, .95)
        f = f * ss(-1, 9, i); c = crop("blog", 150, 902, 780, 68, b1, ss(48, 58, i));
        if i >= 62: c2 = crop("blog", 150, 902, 780, 68, b2, ss(62, 78, i)); m2 = np.zeros(c.shape[:2] + (1,), np.float32); m2[2 * (936 - 902):] = 1; c = c * (1 - m2) + c2 * m2
        f = lay(f, c.astype(np.float32), 960, 150, LNW, lit=1.); z = 1.; save("n", i, dust(cam(f.astype(np.float32), z, 960, 540), i, 0, 1900, 100, 900, .4))
def flap(f, x, y, w, a, b, u):  # split flap: from a to b
    im = lambda t: tex((lambda i_: (ImageDraw.Draw(i_).rounded_rectangle((0, 0, 199, 279), 18, (38, 34, 40, 255)), ImageDraw.Draw(i_).text((100, 152), t, font=TYPE(250), fill=CREAM, stroke_width=3, stroke_fill=CREAM, anchor="mm"), i_)[2])(Image.new("RGBA", (200, 280), (0, 0, 0, 0)))); A_, B_ = im(a), im(b); t = B_.copy() if u > 0 else A_.copy()
    if 0 < u < 1:
        t[140:] = A_[140:]; h = int(140 * abs(1 - 2 * u))
        if h > 1: t[140 - h:140] = cv2.resize(A_[:140], (200, h)) * .8 if u < .5 else t[140 - h:140]; t[140:140 + h] = cv2.resize(B_[140:], (200, h)) * .8 if u >= .5 else t[140:140 + h]
    t[137:142, :, :3] = 0; return lay(f, t, x, y, w, lit=.95)
def board(f, x, y, s, u, back=False):  # correct answers out of 128
    im = Image.new("RGBA", (560, 520), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.rounded_rectangle((0, 0, 559, 519), 26, (12, 10, 14, 255)); d.rounded_rectangle((9, 9, 550, 510), 20, (92, 76, 54, 255)); d.rounded_rectangle((34, 104, 525, 412), 12, (16, 13, 18, 255)); d.text((280, 60), "correct", font=TYPE(72), fill=(30, 24, 28, 255), anchor="mm"); d.text((280, 468), "of 128", font=TYPE(60), fill=(30, 24, 28, 255), anchor="mm"); f = K.shade(f, x, y, s * .8); f = lay(f, tex(im), x, y - 260 * s, 560 * s, lit=.86); a, b = ("7", "8") if back else ("8", "7"); f = flap(f, x - 108 * s, y - 262 * s, 200 * s, a, b, u); return flap(f, x + 108 * s, y - 262 * s, 200 * s, "7", "7", 0)
def pencil(f, x, y, r, s=1.):
    im = Image.new("RGBA", (300, 60), (0, 0, 0, 0)); d = ImageDraw.Draw(im); d.polygon([(4, 12), (246, 12), (296, 30), (246, 48), (4, 48)], fill=(12, 10, 14, 255)); d.rectangle((10, 18, 36, 42), fill=(206, 120, 120, 255)); d.rectangle((38, 18, 56, 42), fill=(160, 160, 160, 255)); d.rectangle((58, 18, 242, 42), fill=(226, 168, 44, 255)); d.rectangle((58, 18, 242, 26), fill=(248, 206, 100, 255)); d.polygon([(244, 18), (282, 30), (244, 42)], fill=(230, 196, 150, 255)); d.polygon([(272, 26), (290, 30), (272, 34)], fill=(12, 10, 14, 255)); return lay(f, tex(im), x, y, 118 * s, r)
CY0, CH0 = 1514, 98
def e_():  # and for this one he pays nothing at all
    empty(); lamp = E_["lamp"]; talk(WALLY); q = card(["How much does", "Wally pay for", "101 bears?"], 560, 330, 84); BR = cutout("bear"); k, RX = .62, 960; B = desk(1.25, 850); B[:300] = B[320:321, :1]
    LM = np.zeros((420, 340, 4), np.float32); LM[-158:, :, :3] = lamp; LM[-158:, :, 3] = (cv2.GaussianBlur((lamp.max(2) > .10).astype(np.float32), (0, 0), 1.)); LM[:270, 160:178] = np.float32([.05, .05, .07, 1])
    ST = Image.new("RGBA", (420, 170), (0, 0, 0, 0)); d_1 = ImageDraw.Draw(ST); d_1.rounded_rectangle((6, 6, 413, 163), 16, fill=(226, 217, 198, 255), outline=(12, 10, 14, 255), width=10); d_1.text((210, 92), "wrong", font=TYPE(118), fill=INKC, stroke_width=3, stroke_fill=INKC, anchor="mm"); ST = tex(ST)
    for i0 in frames("e"):
        i = i0 - 8; C = 700 * ez((i - 40) / 46.); top = 1130 - 900 * ss(26, 84, i) ** 1.15; Y = lambda y: y + C  # C: how far the camera went up
        n, g = "bears", max(0, i) if i < 24 else 24 + (i - 24) % 24; RY = 985 if i < 34 else min(985, top + 235); f = np.zeros((H, W, 3), np.float32) + B[0, 0]; s_ = int(C); f[s_:] = B[:H - s_] if s_ < H else 0; glow = np.exp(-((xx - 960) / 620) ** 2 - ((yy - Y(120)) / 620) ** 2)[..., None] * np.float32([.02, .05, .09]); f = f + glow
        if C < 500: f = stand(f, q, 430, Y(960), 460, -.02); f = lay(f, ST, 600, Y(955), 300 * (1 + 1.2 * (1 - ss(19, 22, i))), -.13, lit=.98) if i >= 19 else f
        f = K.shade(f, RX, Y(RY), k, .5 * (i < 30)); f = D.over(f, body(n, g, RX, Y(RY), k)); f, o = meter(f, n, g, RX, Y(RY), k, False, "0")
        if i >= 24: f = flow(f, o, i, 1440, Y(min(1000, top + 60)), 1, 84, (i - 24) * 7, 60. * i, [(1600, Y(min(1040, top + 120))), (1990, Y(min(1030, top + 110)))])
        if i >= 26: f = sea(f, i, Y(top), 46. * i * (1 - .75 * ss(80, 96, i)))
        by = Y(RY) - 1118 * k
        if i >= 86: t = (i - 86) / 24.; T0 = .36; h = 700 * (1 - (t / T0) ** 2) if t < T0 else 34 * abs(math.sin((t - T0) * 13)) * math.exp(-(t - T0) * 9); s1 = 1 - .22 * math.exp(-(t - T0) * 14) if t >= T0 else 1; f = lay(f, BR, RX + 8, by - h - 96 * s1, 580, .10 * math.exp(-max(0, t - T0) * 5) * math.sin(t * 20), 1, s1, lit=.9)
        if C < 330: f = lay(f, crop("blog", 150, CY0, 780, CH0, [(225.3, 1552.3, 321.7, 20)], ss(-4, 8, i)), 960, 182 + C, 1420, lit=1.)
        sw = .10 * math.sin((i - 95) * .32) * (i >= 95) * math.exp(-max(0, i - 95) / 26.); f = D.over(f, D.warp(LM * np.float32([1, 1, 1, 1]), 1.25, 170, 0, 960, Y(-1000), sw))
        save("e", i0, dust(cam(f.astype(np.float32), 1.03 - .03 * ez(i / 90.), 960, 540), i, 0, 1900, 100, 900, .5))
def fanbox(f, x, y, r, a, s=1.):  # one more of what he is made of
    if s <= 0: return f
    r = r * s; b = int(r) + 8; im = np.zeros((2 * b, 2 * b, 4), np.float32); p = lambda q: tuple(int(v) for v in q); cv2.rectangle(im, (3, 3), (2 * b - 4, 2 * b - 4), (.03, .03, .04, 1), -1); cv2.rectangle(im, (8, 8), (2 * b - 9, 2 * b - 9), (.17, .16, .19, 1), -1); cv2.circle(im, (b, b), int(r * .92), (.05, .05, .06, 1), -1, cv2.LINE_AA)
    for n in range(9): t = np.linspace(0, 1, 9); th = a + n * 2 * math.pi / 9; pt = [(b + r * .86 * q * math.cos(th + .75 * q), b + r * .86 * q * math.sin(th + .75 * q)) for q in t] + [(b + r * .86 * q * math.cos(th + .42 + .75 * q), b + r * .86 * q * math.sin(th + .42 + .75 * q)) for q in t[::-1]]; cv2.fillPoly(im, [np.int32(pt)], (.24, .27, .36, 1), cv2.LINE_AA)
    cv2.circle(im, (b, b), int(r * .30), (.05, .05, .06, 1), -1, cv2.LINE_AA); cv2.rectangle(im, (8, 8), (2 * b - 9, 16), (.10, .62, .84, 1), -1); return D.over(f, D.warp(im, 1., b, b, x, y))
def d_():  # it works. so: more. ... oh
    a, b = rd("dial"), rd("oops"); T = tex
    def plate(t, dy=0.): im = Image.new("RGBA", (460, 156), (0, 0, 0, 0)); ImageDraw.Draw(im).text((230, 84 + dy), t, font=TYPE(130), fill=INKC, stroke_width=2, stroke_fill=INKC, anchor="mm"); return tex(im)
    for i in frames("d"):
        if i < 42:
            u = ss(10, 17, i); f = a.copy(); f = lay(f, plate("0.5", -150 * u), 634, 782, 225, lit=.9) if u < 1 else f; f = lay(f, plate("0.75", 150 * (1 - u)), 634, 782, 225, lit=.9) if u > 0 else f; f = board(f, 1560, 1000, .74, float(np.clip((i - 26) / 6., 0, 1))); f = lay(f, card1("strength"), 634, 688, 214, -.015, lit=.92); f = cam(f.astype(np.float32), 1.0 + .05 * ez(i / 40.), 1050, 700)
        else:
            f = b.copy(); t = (i - 48) / 24.; hold = min(i - 42, 6) / 6.; x, y, r = (868 - 14 * hold, 396 + 10 * hold, -.42 - .5 * hold) if i < 48 else (854 - 60 * t, 406 + 2100 * t * t, -.92 - 7 * t); f = pencil(f, x, y, r) if y < 1000 else f; f = cam(f.astype(np.float32), 1.66 + .16 * ez((i - 42) / 36.), 960, 400)
        save("d", i, dust(f.astype(np.float32), i, 0, 1900, 100, 900, .5))
def f_():  # and the second one. sort of
    a = rd("palm"); talk(WALLY); BR = cutout("bear")
    for i in frames("f"): f = K.shade(a.copy(), 330, 985, .5); f = lay(f, BR, 330, 850, 520, .02 * math.sin(i * .2), lit=.9); f = ticker(olist(f, LX, LY, LW, 1., ss(8, 16, i)), min(39, max(0, int((i - 2) * 1.25)))); save("f", i, dust(cam(f.astype(np.float32), 1.0 + .05 * ez(i / 40.), 1000, 560), i, 0, 1900, 100, 900, .5), 1 - ss(35, 39, i))
if __name__ == "__main__": os.makedirs(R, exist_ok=True); [globals()[q + "_"]() for q in sys.argv[1:]]
