"""drops a real towel on roku's head and keeps the shape it falls into.  python3 s8/cloth.py  -> s8/towel.npz (in the space of his body)
plain verlet cloth on rounded boxes, no blender. z up, -y is his face"""
import numpy as np, os
S8 = os.path.dirname(os.path.abspath(__file__)); NX, NY = 60, 46; SX, SY = 1.28, .90; TOPZ = .632
BOX = [((0, -.03, .02), (.495, .275, .49), .05), ((0, .02, .57), (.40, .07, .062), .03)]  # his body, and the golden comb on top: centre, half size, rounding
an = np.radians(17); u, v = np.meshgrid(np.linspace(-.5, .5, NX + 1) * SX, np.linspace(-.5, .5, NY + 1) * SY); r = np.random.default_rng(6)
P = np.stack([u * np.cos(an) - v * np.sin(an) - .02, u * np.sin(an) + v * np.cos(an) - .035, TOPZ + .07 + .03 * np.sin(u * 7 + 1) * np.cos(v * 6) + r.normal(0, .002, u.shape)], -1); O = P.copy()
dx, dy = SX / NX, SY / NY; dg = np.hypot(dx, dy)
def fix(P, a, b, L, k):  # keep two rows of points at distance L
    d = P[b] - P[a]; n = np.linalg.norm(d, axis=-1, keepdims=True) + 1e-9; c = d * (1 - L / n) * .5 * k; P[a] += c; P[b] -= c
def links(P):
    s = np.s_
    for o in (0, 1):
        fix(P, s[:, o:-1:2], s[:, o + 1::2], dx, 1.); fix(P, s[o:-1:2, :], s[o + 1::2, :], dy, 1.)
        A = P[:-1, :-1][o::2], P[1:, 1:][o::2]
        for a, b in ((s[o:-1:2, :-1], s[o + 1::2, 1:]), (s[o:-1:2, 1:], s[o + 1::2, :-1])): fix(P, a, b, dg, .55)
    for o in range(4):
        for st, L in ((2, 2), (4, 4)):  # it is thick terry cloth, it bends in big soft folds
            if P.shape[1] - o > st: i = np.arange(o, P.shape[1] - st, 2 * st); d = P[:, i + st] - P[:, i]; n = np.linalg.norm(d, axis=-1, keepdims=True) + 1e-9; c = d * np.minimum(0, 1 - L * dx * .985 / n) * .5 * .30; P[:, i] += c; P[:, i + st] -= c
            i = np.arange(o, P.shape[0] - st, 2 * st)
            if len(i): d = P[i + st] - P[i]; n = np.linalg.norm(d, axis=-1, keepdims=True) + 1e-9; c = d * np.minimum(0, 1 - L * dy * .985 / n) * .5 * .30; P[i] += c; P[i + st] -= c
def hit(P, O, th=.020):
    for c, h, q in BOX:
        c, h = np.array(c), np.array(h) - q; d = P - c; a = np.abs(d) - h; out = np.maximum(a, 0); l = np.linalg.norm(out, axis=-1); ins = (a < 0).all(-1); s = np.where(ins, a.max(-1), l) - q - th; m = s < 0
        if not m.any(): continue
        ax = a.argmax(-1); n = np.where(ins[..., None], np.eye(3)[ax] * np.sign(d), out * np.sign(d) / (l[..., None] + 1e-9)); P[m] -= (n * s[..., None])[m]; t = P - O; tn = (t * n).sum(-1, keepdims=True) * n; O[m] += ((t - tn) * np.where(n[..., 2:] > .5, 1.0, .5))[m]  # friction
G = np.array([0, 0, -9.8]); dt = 1 / 240.
for it in range(760):
    V = (P - O) * (.992 if it < 420 else .955); O = P.copy(); P = P + V + G * dt * dt
    for _ in range(14): links(P)
    hit(P, O)
    if it % 300 == 0: print(it, P.min((0, 1)).round(2), P.max((0, 1)).round(2))
hit(P, O); F = [(j * (NX + 1) + i, j * (NX + 1) + i + 1, (j + 1) * (NX + 1) + i + 1, (j + 1) * (NX + 1) + i) for j in range(NY) for i in range(NX)]
Q = P.reshape(-1, 3); fr = Q[(Q[:, 1] < -.30) & (np.abs(Q[:, 0]) < .3)]; print("speed", np.abs(P - O).max().round(5), "front hangs to", fr[:, 2].min().round(2), "stretch", (np.linalg.norm(P[:, 1:] - P[:, :-1], axis=-1) / dx).max().round(2)); np.savez(S8 + "/towel.npz", P=Q, F=np.array(F), top=.53, NX=NX, NY=NY)
