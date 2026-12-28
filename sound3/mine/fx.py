"""sound design from an empty file. places with their own air, hits in layers, a robot with a voice.  python3 fx.py  -> effects.npy (float32)"""
import os, math, numpy as np
from scipy.signal import butter, fftconvolve, sosfilt, sosfiltfilt
os.chdir(os.path.dirname(os.path.abspath(__file__))); SR = 48000; N = 26020000; pi = np.pi; R = np.random.default_rng(2026); S = lambda t: int(round(t * SR)); F = np.float32
tt = lambda d: np.arange(S(d), dtype=F) / SR; wn = lambda d: R.normal(size=S(d)).astype(F); U = R.uniform
def bp(x, a, b, o=2): return sosfilt(butter(o, [max(20, a), min(23000, b)], "band", fs=SR, output="sos"), x).astype(F)
def lp(x, f, o=2): return sosfilt(butter(o, f, "low", fs=SR, output="sos"), x).astype(F)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x).astype(F)
def norm(x): return x / (np.abs(x).max() + 1e-6)
def env(d, pts): return np.interp(tt(d), *zip(*pts)).astype(F)
def pink(d): n = S(d); X = np.fft.rfft(R.normal(size=n)); f = np.arange(len(X)) + 1.; x = np.fft.irfft(X / np.sqrt(f), n); return (x / x.std()).astype(F)
def pad(*L): n = max(map(len, L)); o = np.zeros(n, F); [o.__setitem__(slice(0, len(x)), o[:len(x)] + x) for x in L]; return o
def late(x, d): return np.concatenate([np.zeros(S(d), F), x])
def sat(x, k=2.): return np.tanh(x * k) / math.tanh(k)
# ---- matter
def modal(f0, ratios, dec, d, tilt=.7, exc=.004, jit=.02):  # a body, struck. partials are never quite where they should be
    t = tt(d); o = np.zeros(len(t), F)
    for q, r in enumerate(ratios): f = f0 * r * (1 + U(-jit, jit)); o += (np.sin(2 * pi * f * t + U(0, 6)) * np.exp(-t * dec * (1 + .55 * q) * U(.8, 1.25)) * U(.6, 1.) * (q + 1) ** -tilt).astype(F) if f < 18000 else 0
    e = wn(exc + .012) * np.exp(-tt(exc + .012) / exc); return norm(np.convolve(o, np.ones(3, F) / 3, "same") + pad(bp(e, 900, 9000) * .5, np.zeros(len(t), F))[:len(t)])
IRON, WOOD, PLATE, GLASS_ = (1, 1.51, 2.32, 2.97, 4.11, 5.43, 6.79), (1, 2.57, 4.65, 6.9), (1, 1.19, 1.83, 2.41, 2.66, 3.32, 4.05, 5.2), (1, 2.76, 5.40, 8.93)
def iron(size, d=None): d = d or .25 + 1.9 * size; return modal(900 / (1 + 14 * size) * U(.93, 1.07), IRON, 14 / (1 + 6 * size), d, .55)
def wood(size): return modal(420 / (1 + 4 * size) * U(.92, 1.08), WOOD, 34 / (1 + 1.5 * size), .10 + .35 * size, .9, .003)
def stone(size): return pad(modal(300 / (1 + 4 * size), WOOD, 60, .25, 1.1), lp(wn(.18), 1500) * np.exp(-tt(.18) * 38) * .35)
def sub(f0, f1, d, k=4.): t = tt(d); f = f1 + (f0 - f1) * np.exp(-t * 14); return sat((np.sin(2 * pi * np.cumsum(f) / SR) * np.exp(-t * k)).astype(F), 1.6)
def crack(d=.05, a=700, b=9000): return norm(bp(wn(d), a, min(b, 6500)) * np.exp(-tt(d) * 5 / d) * np.minimum(1, tt(d) * 1800))
def whoosh(d, f0=300, f1=2500, peak=.6, air=1.):  # something large goes past
    n = S(d); u = np.linspace(0, 1, n, dtype=F); e = np.where(u < peak, (u / peak) ** 2.2, ((1 - u) / (1 - peak)) ** 1.5); x = pink(d); o = np.zeros(n, F); K = 10
    for k in range(K): c = (k + .5) / K; w = np.maximum(0, 1 - np.abs(u - c) * K); f = f0 * (f1 / f0) ** (1 - abs(c - peak) / max(peak, 1 - peak)); o += bp(x, f * .55, f * 1.7, 1) * w.astype(F)
    return norm(o * e.astype(F) * air)
def suck(d=.5): n = S(d); u = np.linspace(0, 1, n, dtype=F); return norm((bp(pink(d), 180, 3800, 1) * u ** 3.2 + np.sin(2 * pi * np.cumsum(46 + 90 * u ** 2) / SR) * u ** 2 * .5) * np.where(u > .985, (1 - u) / .015, 1)).astype(F)
def grains(d, n, a, b, fall=0., lo=.002, hi=.012):  # a handful of small things
    o = np.zeros(S(d) + S(.05), F)
    for t0 in np.sort(U(0, 1, n)) ** (1 + fall) * d: g = U(lo, hi); f = U(a, b); x = bp(wn(g + .01), f * .7, f * 1.4, 1) * np.exp(-tt(g + .01) / g * 2.2); i = S(t0); o[i:i + len(x)] += x[:len(o) - i] * U(.25, 1)
    return norm(o)
def page(d=.35, big=1.): e = env(d, [(0, 0), (.02, .8), (d * .35, .35), (d * .6, 1), (d, 0)]); return norm((bp(wn(d), 700, 5200, 1) * .55 + grains(d, int(70 * big), 1200, 7500)[:S(d)] * 1.2) * e * (1 + .4 * np.sin(2 * pi * U(17, 26) * tt(d))))
def cloth(d=.4): return norm(bp(wn(d), 250, 2600, 1) * np.sin(pi * np.linspace(0, 1, S(d))) ** 1.5 * (1 + .5 * lp(wn(d), 14) * 30)).astype(F)
def debris(d=1.2, n=26, size=.05): o = np.zeros(S(d + .5), F); [(lambda x, i: o.__setitem__(slice(i, i + len(x)), o[i:i + len(x)] + x[:len(o) - i] * U(.1, .8) * (1 - i / len(o))))(iron(size * U(.2, 1.5), .22) if U() < .5 else crack(.03), S(U(0, 1) ** 1.6 * d)) for _ in range(n)]; return norm(o)
def scratch(d, rate=7.): t = tt(d); return norm(bp(wn(d), 2200, 7800, 1) * (np.maximum(0, np.sin(2 * pi * rate * t + 1.5 * np.sin(2 * pi * 1.3 * t))) ** .7 + .06) * (1 + .5 * lp(wn(d), 60) * 14)).astype(F)
def motor(d, pts, rough=.25): t = tt(d); f = np.interp(t, *zip(*[(a * d, b) for a, b in pts])); f = f * (1 + .012 * np.sin(2 * pi * 23 * t)); ph = 2 * pi * np.cumsum(f) / SR; x = np.sin(ph) + .42 * np.sin(2 * ph + .4) + .22 * np.sin(3.01 * ph) + .12 * np.sin(5 * ph); x = x * (1 + rough * np.sin(2 * pi * f / 9 * t)) + bp(wn(d), 900, 4200, 1) * .5; return norm(lp(x.astype(F), 3600) * np.minimum(1, np.minimum(t * 60, (d - t) * 25)).astype(F))
# ---- roku. motor for the tone, fan for the breath
def roku(mood, key=293.7):
    k = key * U(.985, 1.015); V = dict(curious=(.34, [(0, 1), (.4, 1.06), (.75, 1.5), (1, 1.62)]), hm=(.42, [(0, 1.19), (.3, 1), (.6, .94), (1, 1.26)]), proud=(.40, [(0, 1), (.34, 1), (.36, 1.5), (1, 1.52)]), joy=(.52, [(0, 1.19), (.2, 1.5), (.38, 1.26), (.6, 2.), (1, 2.02)]), scared=(.46, [(0, 1.78), (.5, 1.5), (1, 1.41)]), ouch=(.40, [(0, 2.1), (.18, 1.5), (1, .62)]), sad=(.7, [(0, 1.19), (.5, 1.), (1, .75)]), love=(.95, [(0, 1.), (.25, 1.5), (.5, 1.42), (.75, 1.55), (1, 1.5)]), sleep=(1.3, [(0, .30), (.5, .36), (1, .27)]), wow=(.8, [(0, .9), (.6, 1.8), (1, 1.9)]), effort=(.5, [(0, .7), (.7, 1.05), (1, .9)]), blink=(.09, [(0, 1.9), (1, 1.5)]))
    d, p = V[mood]; d *= U(.92, 1.1); x = motor(d, [(a, b * k) for a, b in p], .5 if mood in ("scared", "ouch", "effort") else .2); t = tt(d)[:len(x)]
    if mood in ("love", "scared"): x = x * (1 + .5 * np.sin(2 * pi * (6.5 if mood == "love" else 15) * t)).astype(F)
    fan = bp(wn(d + .15), 400, 2400, 1) * np.concatenate([np.sin(pi * np.linspace(0, 1, len(x))), np.zeros(S(.15))])[:S(d + .15)].astype(F); fan = pad(fan, np.zeros(S(d + .15), F)); return norm(pad(x * .8, fan * (.9 if mood in ("sleep", "sad") else .35)))
def foot(): return norm(pad(modal(U(720, 980), PLATE, 55, .12, .8, .002), modal(U(170, 230), WOOD, 60, .1) * .8, crack(.012, 2500, 9000) * .3))
def tick(): return norm(modal(U(1900, 2600), WOOD, 160, .05, .7, .0015))
def key(big=1.): return norm(pad(modal(U(260, 330) / big, WOOD, 55, .14, .9, .003), late(modal(U(420, 520), WOOD, 80, .08) * .4, U(.055, .075)), crack(.012, 1800, 7000) * .5))
def piece(): return norm(pad(wood(.18), late(wood(.05) * .35, .035), crack(.01, 1500, 6000) * .3))
def boom(size=1., metal=0., w=0.): d = 1.2 + 1.6 * size; return norm(pad(crack(.05) * .55, lp(wn(.35), 900) * np.exp(-tt(.35) * 15) * 1.3, sub(120 - 40 * size, 38 - 8 * size, d, 3.6 / size) * 1.25, iron(size) * metal if metal else np.zeros(9, F), wood(size) * w if w else np.zeros(9, F)))
# ---- places: what the room answers, and what the air does
def room(rt, bright, pre, early, width=1., comb=0.):
    n = S(rt * 1.15); t = np.arange(n) / SR; o = np.zeros((n, 2), F)
    for c in (0, 1):
        x = R.normal(size=n) * 10 ** (-3 * t / rt); x[:S(pre)] = 0; x = lp(x, bright, 1) * .7 + hp(x, 900, 1) * np.exp(-t * 3 / rt).astype(F) * .3
        for q in range(early): i = S(pre * .3 + U(.002, .012 + pre * 1.6)); x[i] += U(.5, 1.) * (6 if early < 8 else 4) * (-1) ** q * .8 ** q
        if comb: i = S(comb); x[i:] += .55 * x[:-i]
        o[:, c] = hp(x, 90, 1)
    return o / np.sqrt((o ** 2).sum(0).mean())
RM = dict(bed=room(.38, 3800, .004, 7), dojo=room(1.15, 3000, .014, 8), bench=room(.24, 4600, .003, 6), hall=room(2.3, 3400, .028, 9), corr=room(.85, 3000, .009, 9, comb=.011), vault=room(4.6, 1700, .055, 10), gold=room(3.6, 2900, .045, 10), dry=room(.18, 4200, .002, 4), titan=room(3.2, 1900, .040, 12, comb=.023), void=room(6.5, 1500, .12, 0), abyss=room(5.2, 2300, .080, 3), chip=room(1.5, 6000, .010, 14, comb=.0047), court=room(1.7, 3600, .020, 9), morning=room(.45, 5200, .006, 7), wall=room(1.3, 4600, .016, 7))
PL = [(0, "bed", "night"), (4.6, "hall", None), (6.5, "morning", "birds"), (22.4, "dojo", "dojo"), (62.7, "dojo", None), (64.85, "bench", "bench"), (92.6, "chip", "hum"), (98., "hall", None), (101., "bed", "night"), (105.2, "hall", "hallair"), (143.9, "void", "void"), (147.7, "hall", "hallair"), (150., "bed", "night"), (164., "dry", "still"), (176.3, "bed", "night"), (271., "corr", "corr"), (284.7, "corr", None), (287.3, "vault", "cave"), (305.35, "gold", "gold"), (327.4, "dry", "still"), (362.4, "titan", "furnace"), (369.0, "dry", "still"), (393.3, "abyss", "abyss"), (432.4, "dry", None), (435., "chip", "hum"), (449.7, "court", "still"), (475.2, "morning", "dawn"), (487.4, "wall", "dawn"), (516.9, "morning", "dawn"), (525.4, "dry", "screen"), (532.4, "morning", "birds"), (537.3, "hall", None), (542.2, "dry", None)]
DRY = np.zeros((N, 2), F); BUS = np.zeros((N, 2), F); LOG = []
def put(x, t, g=.5, pan=0., near=.6, send=None):  # near: how much of it is direct. pan may travel
    i = S(t); x = np.asarray(x, F); x = x[max(0, -i):]; i = max(0, i); x = x[:max(0, N - i)]; n = len(x)
    if not n: return
    p = np.linspace(pan[0], pan[1], n, dtype=F) if isinstance(pan, tuple) else F(pan); l, r = np.cos((p + 1) * pi / 4), np.sin((p + 1) * pi / 4); y = np.stack([x * l, x * r], 1).astype(F) * F(g * 1.2); DRY[i:i + n] += y * F(near); BUS[i:i + n] += y * F(1 - near if send is None else send); LOG.append((t, g))
def rep(L, f, g=.4, pan=0., near=.6, j=0.): [put(f(), t + U(-j, j), g * U(.75, 1.1), pan[k % len(pan)] if isinstance(pan, list) else pan, near) for k, t in enumerate(L)]
def every(a, b, st): return np.arange(a, b, st)
def big(t, size=1., g=1., metal=0., w=0., pre=.45, deb=0., pan=0., near=.55):  # breath, nothing, hit, answer
    pre and put(suck(pre), t - pre - .03, .34 * g, pan, .7); put(boom(size, metal, w), t, .95 * g, pan, near, .75); deb and put(debris(.6 + size, int(30 * deb)), t + .05, .34 * g, pan, .45)
def bed(kind, a, b):  # the air
    d = b - a; fade = env(d, [(0, 0), (min(.35, d / 3), 1), (d - min(.35, d / 3), 1), (d, 0)])
    if kind is None: return
    def st(f, g): DRY[S(a):S(a) + S(d)] += np.stack([f(), f()], 1)[:S(d)] * (fade * F(g))[:, None]
    slow = lambda r=.13: (1 + .35 * np.sin(2 * pi * r * tt(d) + U(0, 6))).astype(F)
    if kind in ("night", "screen"):
        st(lambda: lp(pink(d), 170, 1) * slow(), .016 if kind == "night" else .011); fan = lambda: bp(pink(d), 260, 900, 1) * (1 + .15 * np.sin(2 * pi * 11 * tt(d))).astype(F); st(fan, .010)
        if kind == "night": st(lambda: hp(pink(d), 2400, 1) * slow(.07), .0075); [put(tick() * .6, a + t, U(.008, .03), U(-.9, .9), .7) for t in U(0, d, int(7 * d))]  # rain on the window
    if kind in ("birds", "dawn"):
        st(lambda: bp(pink(d), 200, 2600, 1) * slow(.09), .009)
        for t0 in np.sort(U(.2, max(.3, d - .5), int(d * (.55 if kind == "birds" else .28)))):
            p, m = U(-.9, .9), U(2600, 4300)
            for q in range(R.integers(2, 6)): c = U(.05, .10); u = tt(c); put(norm(np.sin(2 * pi * np.cumsum(m * (1 + U(.05, .25) * np.sin(2 * pi * U(18, 34) * u) + U(-.2, .3) * u / c)) / SR) * np.sin(pi * u / c) ** 2), a + t0 + q * U(.09, .14), U(.010, .026), p, .35)
    if kind == "dojo": st(lambda: lp(pink(d), 320, 1) * slow(), .013); [put(wood(U(.4, .9)) * .5, a + t, .05, U(-.8, .8), .15) for t in U(1, d - 1, int(d / 5))]
    if kind == "bench": st(lambda: lp(pink(d), 200, 1), .012); st(lambda: hp(pink(d), 2600, 1) * slow(.08), .006); put(lp(np.sin(2 * pi * 100 * tt(d)) + .4 * np.sin(2 * pi * 200 * tt(d)), 900) * fade, a, .007, 0, .9)
    if kind == "hallair": st(lambda: lp(pink(d), 240, 1) * slow(.09), .015); st(lambda: bp(pink(d), 500, 1300, 1) * slow(.05), .004)
    if kind == "void": st(lambda: lp(pink(d), 95, 2) * slow(.21), .020); st(lambda: bp(pink(d), 900, 1500, 2) * slow(.17), .0035)
    if kind == "still": st(lambda: lp(pink(d), 260, 1), .0075)
    if kind == "corr": st(lambda: lp(pink(d), 190, 1) * slow(.11), .017); st(lambda: bp(pink(d), 420, 1000, 1) * slow(.19), .006)
    if kind in ("cave", "gold"):
        st(lambda: lp(pink(d), 120, 1) * slow(.06), .026); st(lambda: bp(pink(d), 300, 800, 2) * slow(.1), .006); [put(modal(U(900, 1500), GLASS_, 26, .3, .9, .002), a + t, U(.03, .06), U(-.8, .8), .05) for t in U(0, d, int(d / 2.2))]
        if kind == "cave": put(grains(d, int(26 * d), 500, 3200) * fade[:S(d)][: S(d)] if False else pad(grains(d, int(22 * d), 500, 3000))[:S(d)] * fade, a, .05, -.75, .4)  # the torch
        else: st(lambda: bp(pink(d), 1100, 1250, 2) * slow(.23), .006); st(lambda: bp(pink(d), 730, 800, 2) * slow(.17), .007)
    if kind == "furnace": st(lambda: lp(pink(d), 105, 2) * slow(.16), .038); st(lambda: bp(pink(d), 200, 520, 1) * slow(.31), .010)
    if kind == "abyss": st(lambda: lp(pink(d), 140, 1) * slow(.07), .020); st(lambda: bp(pink(d), 560, 760, 2) * slow(.12), .0075)
    if kind == "hum": st(lambda: lp(pink(d), 180, 1), .014); put(sat(bp(np.sin(2 * pi * 73.4 * tt(d)) + .5 * np.sin(2 * pi * 146.9 * tt(d)) + .3 * wn(d) * .2, 50, 900, 1), 1.5) * fade * (1 + .3 * np.sin(2 * pi * 2 * tt(d))).astype(F), a, .022, 0, .7); [put(tick() * .5, a + t, U(.01, .035), U(-1, 1), .3) for t in U(0, d, int(9 * d))]
import os; VAR = os.environ.get("VAR", "")  # voice / novoice: no air under it, to borrow from
exec(open(os.environ.get("SCORE", "score.py")).read().replace("put(roku(mood, k), t, g, pan, near)", "None") if VAR == "novoice" else open(os.environ.get("SCORE", "score.py")).read())
# ---- the rooms answer, one place after the other
OUT = DRY; ends = [p[0] for p in PL[1:]] + [N / SR]
for (a, rm, air), b in zip(PL, ends if not VAR else []): bed(air, a, min(b, N / SR))
for (a, rm, air), b in zip(PL, ends):
    i, j = S(a), min(N, S(b)); x = BUS[i:j]
    if j <= i or not np.abs(x).max(): continue
    ir = RM[rm]; y = np.stack([fftconvolve(x[:, c], ir[:, c]) for c in (0, 1)], 1).astype(F); e = min(N, i + len(y)); OUT[i:e] += y[:e - i] * F(.62)
OUT = np.stack([lp(OUT[:, c], 11500, 1) for c in (0, 1)], 1)  # nothing up there but needles
OUT = sosfiltfilt(butter(1, 26, "high", fs=SR, output="sos"), OUT[:, 0]).astype(F), sosfiltfilt(butter(1, 26, "high", fs=SR, output="sos"), OUT[:, 1]).astype(F); OUT = np.stack(OUT, 1); np.save(f"../best/{VAR}.npy" if VAR else "effects.npy", OUT); print("sounds", len(LOG), "peak", round(float(np.abs(OUT).max()), 2)); q = OUT[:len(OUT) // 480000 * 480000].reshape(-1, 480000, 2); print("dB per 10 s", *[round(float(10 * np.log10((v ** 2).mean() + 1e-9))) for v in q])
