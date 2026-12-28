"""he reads. six papers, six days.  python3 s2/read.py <shot> first last  -> last/read/<shot>_###.png, graded. pages come from read_pages.py"""
import math, os, sys
import cv2, numpy as np
A = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path[:0] = [A, A + "/co", A + "/s2"]; import read_plan as RP
from scene import W, H, ss, view, grade; from simple import simple; import post
cv2.setNumThreads(2); _rm = cv2.remap; cv2.remap = lambda f, x, y, *a, **k: _rm(f, np.asarray(x, np.float32), np.asarray(y, np.float32), *a, **k); P = A + "/../s02_reading/"; Q = A + "/s2/read/"; OUT = A + "/last/read"; YY, XX = np.mgrid[0:1152, 0:2048].astype(np.float32); QUAD = np.float32([(801, 344), (1406, 344), (1463, 1024), (704, 1027)])
im = lambda n: cv2.imread(P + n + ".png")[..., :3].astype(np.float32) / 255; g1 = lambda n: cv2.imread(Q + n + ".png", 0).astype(np.float32) / 255; IM = {}
def mk(n, f): return IM.setdefault(n, f()) if n not in IM else IM[n]
def poly(p, s=1.2): m = np.zeros((1152, 2048), np.float32); cv2.fillPoly(m, [np.int32(np.float32(p) * 8)], 1., cv2.LINE_AA, 3); return cv2.GaussianBlur(m, (0, 0), s) if s else m
def png(f): a = cv2.imread(f, -1).astype(np.float32) / 255; a[..., :3] *= a[..., 3:]; return a
def lay(f, u, l=1.): return f * (1 - u[..., 3:]) + u[..., :3] * l
HAND = [(455, 880), (530, 800), (530, 700), (600, 540), (890, 540), (890, 850), (650, 948), (597, 988)]
GOODS = dict(jan=[(1640, 160), (1985, 160), (1985, 520), (1600, 520), (1600, 380)], may1=[(1560, 130), (2047, 130), (2047, 520), (1520, 520), (1520, 400)], may2=[(1620, 200), (2010, 200), (2010, 500), (1620, 500)])
TEA = [[(1690, 425), (1793, 425), (1793, 290), (1945, 290), (1945, 525), (1690, 525)], [(1595, 297), (1793, 297), (1793, 425), (1595, 425)], [(1650, 212), (1793, 212), (1793, 297), (1650, 297)]]
MUG = [(1707, 247), (1725, 222), (1800, 208), (1875, 222), (1893, 250), (1880, 450), (1860, 468), (1800, 475), (1735, 467), (1711, 450)]; GLASS = [(1607, 286), (1640, 268), (1725, 266), (1762, 284), (1738, 462), (1690, 475), (1632, 464)]
CHEEK = [(546, 360), (546, 380), (532, 393), (597, 412), (593, 444), (584, 449), (572, 500), (559, 526), (504, 523), (498, 541), (459, 640)]; CHEEK1 = [(522, 360), (515, 377), (564, 397), (561, 424), (550, 428), (539, 462), (518, 503), (478, 506), (469, 535), (424, 640)]
def masks(k):
    def go():
        b, a = g1(k + "_body"), g1(k + "_arm"); d = im(k + "_arm_d"); blue = (d[..., 0] > d[..., 2] + .04) & (YY > 400) & (YY < 740) & (XX > 380) & ~((YY < 535) & (XX < 594) & (XX > 505)); b = np.where(cv2.dilate(blue.astype(np.uint8), np.ones((3, 3))) > 0, 0, b); m = (b > .5).astype(np.uint8); o = cv2.morphologyEx(m, cv2.MORPH_OPEN, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (21, 21))); z = ((YY > 540) & (YY < 830) & (XX > 330) & (XX < 720)) | ((XX > (597 if k != 'may1' else 560)) & (YY > 380) & (YY < 560)) | ((XX > 500) & (XX < 600) & (YY > (532 if k != 'may1' else 470)) & (YY < 560)); b = np.where(z, b * cv2.GaussianBlur(cv2.dilate(o, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.), b)
        if k != "jan": b = b * (1 - poly((CHEEK1 if k == "may1" else CHEEK) + [(560, 640), (600, 588), (650, 560), (650, 360)], 1.))  # nothing of the cloth stays at his glasses
        h = poly(HAND, 0) * b; return b * (1 - poly(HAND, 0)), h, a
    return mk("m" + k, go)
def glass():  # the panes, without the bars. bars are bright in the night and grey in the noon
    def go(): f, n = im("feb_arm_d"), im("may2_arm_d"); s = (f.max(2) - f.min(2) > .14) | (n.max(2) < .42); m = (s & (YY < 186) & (XX > 560) & (XX < 1990)).astype(np.uint8); m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((5, 5), np.uint8)); return cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2) * (1 - g1("feb_body"))
    return mk("glass", go)
def flatpage(n, p):
    def go(): t = cv2.imread(RP.tex(n, p)).astype(np.float32) / 255; h, w = t.shape[:2]; return np.dstack([cv2.warpPerspective(t, cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [w, h], [0, h]]), QUAD), (2048, 1152), flags=cv2.INTER_AREA)])
    for q in [q for q in IM if q[0] == "F" and q != f"F{n}{p}"][3:]: IM.pop(q)
    return mk(f"F{n}{p}", go)
CURL = [(1215, 1034), (1290, 1010), (1345, 965), (1385, 900), (1404, 835), (1500, 835), (1500, 1060), (1215, 1060)]
def light(k):  # how the light falls on paper, all over the desk
    def go(): d = im(k + "_arm_d"); b, h, a = masks(k); w = cv2.erode(poly(QUAD, 0), np.ones((25, 25))) * (1 - np.maximum(np.maximum(b, h), a)) * (1 - poly(CURL, 0)); w = (w > .9).astype(np.float32); s = lambda x, r: cv2.resize(cv2.GaussianBlur(cv2.resize(x, None, fx=.125, fy=.125, interpolation=cv2.INTER_AREA), (0, 0), r / 8), (2048, 1152)); n = s(w, 150); far = np.median(d[w > 0], 0); return ((np.dstack([s(d[..., c] * w, 150) for c in range(3)]) + far * .02) / (n[..., None] + .02)).astype(np.float32)
    return mk("L" + k, go)
def roku(f, src, act, i, x, y, k, L=(1., 1., 1.), flip=False, over=None, rot=0.):
    a = mk(f"R{src}{act}{i // 2 * 2}", lambda: png(f"{A}/{src}/acts/{act}_{i // 2 * 2:03d}_ink.png")); c, s, q = k * math.cos(rot), k * math.sin(rot), -1 if flip else 1; M = np.float32([[c * q, -s, 0], [s * q, c, 0]]); M[0, 2] = x - M[0, 0] * 1024 - M[0, 1] * 1080; M[1, 2] = y - M[1, 0] * 1024 - M[1, 1] * 1080; u = cv2.warpAffine(a, M, (2048, 1152), flags=cv2.INTER_AREA); c = u[..., :3]; own = np.clip((c.max(2) - .72) / .12, 0, 1) * ((c[..., 1] - c[..., 0] > .35) | (np.minimum(c[..., 0], c[..., 2]) - c[..., 1] > .30)); sh = np.exp(-((XX - x - 30 * k * 4) / (330 * k)) ** 2 - ((YY - y) / (60 * k)) ** 2) * .5
    if over is not None: u = u * (1 - over[..., None]); sh = sh * (1 - over)
    return lay(f * (1 - sh[..., None]), np.dstack([c * (np.float32(L) * (1 - own[..., None]) + own[..., None]) * (1 if over is None else 1 - over[..., None]), u[..., 3:]]))
INK = (.42, .16, .10)
def pen(t, k, u):  # his marks, drawn while he stops. on the flat page, 1000 wide
    if u <= 0: return t
    S = dict(jan=[("o", 490, 375, 345, 92), ("_", 262, 499, 330)], feb=[("o", 505, 660, 420, 78), ("_", 235, 751, 330)], mar=[("o", 295, 165, 135, 92), ("_", 345, 541, 330), ("|", 104, 805, 95)], apr=[("o", 480, 310, 300, 215), ("_", 215, 573, 390)], may1=[("o", 235, 280, 150, 118), ("o", 758, 470, 145, 108)], may2=[("o", 520, 344, 185, 32), ("_", 190, 513, 240)])[k]; t = t.copy(); n = len(S); L = np.zeros(t.shape[:2], np.uint8)
    for j, s in enumerate(S):
        v = min(1., max(0., u * n - j))
        if v <= 0: continue
        if s[0] == "o": q = np.linspace(-2.2, -2.2 + 6.9 * v, max(2, int(60 * v))); p = np.stack([s[1] + s[3] * (1 + .02 * q) * np.cos(q), s[2] + s[4] * (1 + .03 * q) * np.sin(q)], 1)
        elif s[0] == "_": q = np.linspace(0, v, max(2, int(30 * v))); p = np.stack([s[1] + s[3] * q, s[2] + 5 * np.sin(q * 9) + 6 * q], 1)
        else: q = np.linspace(0, v, max(2, int(20 * v))); p = np.stack([s[1] + 4 * np.sin(q * 7), s[2] + s[3] * q], 1)
        cv2.polylines(L, [np.int32(p * 8)], False, 255, 7, cv2.LINE_AA, 3)
    m = cv2.GaussianBlur(L, (0, 0), .8)[..., None] / 255.; return t * (1 - .88 * m) + np.float32(INK) * .88 * m
def noise(s, w, h, k): return cv2.resize(np.random.default_rng(s).random((h, w)).astype(np.float32), None, fx=k, fy=k, interpolation=cv2.INTER_CUBIC)
def weather(f, k, i, L_):
    f = f.astype(np.float32)
    G = glass()[..., None]
    if k == "jan": n = mk("fog", lambda: noise(3, 40, 4, 80)); q = n[:200, int(2.2 * i):int(2.2 * i) + 2048]; q = np.pad(q, ((0, 1152 - 200), (0, 0)))[..., None]; f = f + G * (q * .30) * (np.float32([.80, .76, .72]) - f)
    if k == "mar": e = float(ss(4, 52, i)); sky = np.exp(-((YY - 150) / 90) ** 2)[..., None]; u = G * (1 - e) * np.clip((f.max(2, keepdims=True) - .20) / .16, 0, 1); f = f * (1 + u * (.25 + sky * np.float32([.1, .8, 1.5]))) + u * sky * np.float32([.03, .08, .16]); f = f * (np.float32([1.16, 1.10, 1.06]) * (1 - e) + np.float32([.80, .84, .90]) * e)
    if k in ("feb", "apr"): h = cv2.cvtColor(np.clip(f, 0, 1), cv2.COLOR_BGR2HSV); m = ((h[..., 0] > 62) & (h[..., 0] < 165) & (YY < 190)).astype(np.float32)[..., None] * G; y = f.mean(2, keepdims=True); f = f * (1 - m) + (y + (f - y) * .30) * np.float32([.94, .86, .84]) * m
    if k == "apr":  # the air shivers, the fan runs
        w = np.clip((190 - YY) / 60, 0, 1) * glass(); f = cv2.remap(f, XX + 2.2 * w * np.sin(YY * .16 + i * .9), YY + 1.2 * w * np.sin(XX * .05 + i * .7), cv2.INTER_LINEAR); d = np.hypot((XX - 1996) / .72, YY - 148); a = np.arctan2(YY - 148, (XX - 1996) / .72); m = np.clip((132 - d) / 6, 0, 1) * np.clip((d - 34) / 6, 0, 1); o = np.zeros_like(f); [np.add(o, cv2.remap(f, (1996 + .72 * d * np.cos(a + j * .11 + i * 1.9)).astype(np.float32), (148 + d * np.sin(a + j * .11 + i * 1.9)).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT), out=o) for j in range(6)]; f = f * (1 - m[..., None]) + o / 6 * m[..., None]
    if k == "may1":
        r = np.random.default_rng(100 + i); R = np.zeros((1152, 2048), np.float32)
        for x, y, l in zip(r.uniform(560, 2000, 130), r.uniform(-30, 190, 130), r.uniform(18, 52, 130)): cv2.line(R, (int(x), int(y)), (int(x - .28 * l), int(y + l)), float(r.uniform(.25, .75)), 1, cv2.LINE_AA)
        fl = {15: 1., 16: .35, 17: .75, 18: .3, 19: .1}.get(i, 0.); f = f + G * (R[..., None] * .34 + fl * np.float32([.42, .36, .32])); f = f + (1 - f) * f * fl * np.float32([.62, .54, .48]) * np.clip(1.25 - YY / 1100, .3, 1)[..., None]  # bright things stay readable
    return f
def steam(f, k, i):  # what was drawn, breathing
    x0, y0, y1 = (1805, 135, 290) if k == "jan" else (1672, 130, 290); w = np.exp(-((XX - x0) / 55) ** 2) * np.clip((y1 - YY) / 110, 0, 1); return cv2.remap(f, XX + 7 * w * np.sin(YY * .045 + i * .42), YY + 3 * w * np.sin(i * .3), cv2.INTER_LINEAR)
def frame(k, i):
    n, N, LEN, st, a_, b_, c_, D = RP.SHOT[k]; T, _ = RP.turns(k); d = im(k + "_arm_d") if ("d" + k) not in IM else IM["d" + k]; IM["d" + k] = d; body, hand, arm = masks(k); L = light(k); f = d.copy(); half = c_ if k != "may1" else a_ + 14
    if k in GOODS and i >= half: m = mk("gm" + k, lambda: poly(GOODS[k], 5))[..., None]; f = f * (1 - m) + mk("later" + k, lambda: im(k + "_later")) * m
    if k == "mar":
        e = mk("later" + k, lambda: im("mar_later"))
        for q, t in zip(range(3), (13, 31, 48)):
            if i < t: m = mk(f"tea{q}", lambda: poly(TEA[q], 2))[..., None]; f = f * (1 - m) + e * m
    if (k == "jan" and i < half) or (k == "may1" and i < half): f = steam(f, k, i)
    done = sum(t <= i - .2 for t in T); pg = min(N, 1 + done); hold = b_ + D * .55 <= i < c_ + 6 and pg >= st
    tx = flatpage(n, pg)
    if pg == st and i > b_ + 3:
        u = float(np.clip((i - b_ - 4) / max(5, c_ - b_ - 6), 0, 1)); t = pen(cv2.resize(cv2.imread(RP.tex(n, pg)), (1000, 1414)).astype(np.float32) / 255, k, u); tx = cv2.warpPerspective(t, cv2.getPerspectiveTransform(np.float32([[0, 0], [1000, 0], [1000, 1414], [0, 1414]]), QUAD), (2048, 1152), flags=cv2.INTER_AREA)
    pm = mk("pm" + k, lambda: cv2.GaussianBlur(cv2.erode(poly(QUAD, 0), np.ones((5, 5))) * (1 - poly(CURL, 0)), (0, 0), .8) * (1 - np.maximum(np.maximum(body, hand), arm)))[..., None]; under = L if k == "may1" else f; f = f * (1 - pm) + np.clip(under * tx * 1.10, 0, 1) * pm
    pile = f"{Q}{k}_pile_0000.png"
    if os.path.exists(pile):
        p = mk("pile" + k, lambda: png(pile)); s = mk("ps" + k, lambda: cv2.GaussianBlur(cv2.warpAffine(png(pile)[..., 3], np.float32([[1, 0, 14], [0, 1, 16]]), (2048, 1152)), (0, 0), 10))[..., None]; f = f * (1 - .5 * s); f = lay(f, p, L * (.96 if k != "mar" else .74))
    lw, ai = [png(f"{Q}{k}_{q}_{i:04d}.png") if i >= 4 and os.path.exists(f"{Q}{k}_{q}_{i:04d}.png") else None for q in ("low", "air")]
    if lw is not None: s = cv2.GaussianBlur(cv2.warpAffine(lw[..., 3], np.float32([[1, 0, 5], [0, 1, 9]]), (2048, 1152)), (0, 0), 7)[..., None]; f = f * (1 - .40 * s * (1 - lw[..., 3:])); day = k in ("jan", "feb", "apr"); f = lay(f, lw, L * (1.0 if day else 1.10))
    if ai is not None:
        s = cv2.GaussianBlur(cv2.warpAffine(ai[..., 3], np.float32([[1, 0, 10], [0, 1, 16]]), (2048, 1152)), (0, 0), 13)[..., None]; f = f * (1 - .30 * s * (1 - ai[..., 3:]) * float(np.clip((i - T[0] + 4) / 4, 0, 1)))
        w = 1 - float(ss(T[0] + .5, T[0] + 3.5, i)); g_ = 1.02 if k in ("jan", "feb", "apr") else 1.13; pq = mk("pq" + k, lambda: cv2.GaussianBlur(cv2.erode(poly(QUAD, 0), np.ones((5, 5))) * (1 - poly(CURL, 0)) * (1 - np.maximum(np.maximum(body, hand), arm)), (0, 0), 2.))[..., None]; lit = L * g_ if w <= 0 else L * (g_ * (1 - w) + 1.14 * w) * (1 - pq * w) + (L if k == "may1" else d) * 1.14 * pq * w; f = lay(f, ai * float(np.clip((i - math.floor(T[0] - 5) + 1) / 3., 0, 1)), lit)  # the first page is still lit like the one that lay there
    f = f * (1 - hand[..., None]) + d * hand[..., None]  # his left hand holds the pages, it stays on top
    f = who(f, k, i); f = f * (1 - body[..., None]) + d * body[..., None]; f = f * (1 - arm[..., None]) + d * arm[..., None]; f = weather(f, k, i, L)
    j = [i - t for t in T if -1.5 < i - t < 2.5]; v = (-5. * math.sin(math.pi * np.clip((min(j, key=abs) + 1.5) / 4, 0, 1)) - 1.5 * math.sin(i * 2.4)) if j else 0.; v += -4 * float(ss(T[0] - 5, T[0] - 1, i)) * (i < T[0]); g = np.exp(-((XX - 1500) / 170) ** 2 - ((YY - 860) / 200) ** 2); h = np.exp(-((XX - 280) / 330) ** 2 - ((YY - 260) / 330) ** 2); nod = 3.2 * math.sin(i * .13 + len(k)) + (4 * float(ss(b_, b_ + 6, i)) if i > b_ else 0); f = cv2.remap(f, (XX - .4 * v * g).astype(np.float32), (YY - v * g - nod * h).astype(np.float32), cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    z = 1.035 + .0011 * i; s = RP.ORDER.index(k); raw = grade(view(f.astype(np.float32), z, 1000 + (14 * i / LEN) * (-1) ** s, 40), 1200 + 97 * s + i, .16)
    o = np.clip(raw, 0, 1); q = simple(o)
    if k in ("jan", "may2"):  # wool and flannel keep some of their red
        c = view(np.maximum(body, arm)[..., None].repeat(3, 2).astype(np.float32), z, 1000 + (14 * i / LEN) * (-1) ** s, 40)[..., :1]; hs = cv2.cvtColor(o, cv2.COLOR_BGR2HSV); hue = np.abs((hs[..., 0] + 180) % 360 - 180); m = np.clip((hs[..., 1] - .34) / .14, 0, 1) * np.clip((.60 - hs[..., 2]) / .12, 0, 1) * np.clip((hs[..., 2] - .10) / .08, 0, 1) * (((hs[..., 0] > 318) | (hs[..., 0] < 6))); m = cv2.GaussianBlur(m.astype(np.float32), (0, 0), 1.2)[..., None] * c; y = o.mean(2, keepdims=True); q = q * (1 - m) + (y + (o - y) * .78) * .96 * m
    q = q * post.V; q[:60] = 0; q[-60:] = 0; return np.clip(q, 0, 1)
def who(f, k, i):  # roku, somewhere
    if k == "jan": x = 1800 - 108 * float(ss(11, 17, i)) + 100 * float(ss(27, 30, i)) - 100 * float(ss(37, 42, i)); return roku(f, "s14", "peek", 0 if i < 40 else min(18, (i - 40) * 2), x, 428, .235, (.80, .78, .76), over=mk("mug", lambda: poly(MUG, .8)))
    if k == "feb": return roku(f, "s13", "innocent", (i * 1) % 12, 1770, 400, .27, (1.02, 1., .98))
    if k == "mar": return roku(f, *(("s6", "watch", i % 48) if i < 26 else ("s13", "bored", (i // 2) % 12) if i < 40 else ("s9", "snooze", (i - 40) % 30)), 1560, 432, .235, (.50, .72, .96))
    if k == "apr": return roku(f, "s7", "hot", (i // 2 * 2) % 12, 1610, 440, .25, (.90, 1., 1.06))
    if k == "may1": j = i - 15; hop = -26 * math.sin(math.pi * j / 5) if 0 <= j < 5 else 0; return roku(f, *(("s6", "sideeye", i % 40) if j < 0 else ("s13", "afraid", (i * 2) % 24)), 1590 + (24 if j >= 5 else 0), 436 + hop, .235, (.72, .80, .92), over=mk("glassm", lambda: poly(GLASS, .8)))
    return roku(f, "s13", "sleepf", i % 30, 1850, 905, .28, (.92, .84, .78))
if __name__ == "__main__":
    k, a, b = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]); os.makedirs(OUT, exist_ok=True)
    for i in range(a, b): cv2.imwrite(f"{OUT}/{k}_{i:03d}.png", (frame(k, i) * 255 + .5).astype(np.uint8), [cv2.IMWRITE_PNG_COMPRESSION, 2])
