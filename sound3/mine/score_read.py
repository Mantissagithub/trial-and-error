# six papers, six days. second 10 is film second 8.0, every page sounds when it leaves the thumb (collage/anim/s2/read_plan.py)
import sys; sys.path.insert(0, "../../collage/anim/s2"); import read_plan as RP
PL = [(0., "bed", None)]; t_ = 10.; LP = lambda x, f: lp(x, f, 1)
def flick(d): e = env(d, [(0, 0), (.006, 1), (d * .35, .30), (d, 0)]); return norm((bp(wn(d), 900, 6200, 1) * .7 + grains(d, int(200 * d), 1500, 7000)[:S(d)] * .8) * e)
def fade(x, a=.12): n = S(a); x = x.copy(); x[:n] *= np.linspace(0, 1, n, dtype=F); x[-n:] *= np.linspace(1, 0, n, dtype=F); return x
for k in RP.ORDER:
    n, N_, L, st, a, b, c, D = RP.SHOT[k]; T, _ = RP.turns(k); d = L / 24.; put(flick(.11), t_ + (T[0] - 4) / 24, .05, .25, .8)
    for i, q in enumerate(T):
        gap = (T[i + 1] - q) if i + 1 < len(T) else 2.
        if q < L - .5: put(LP(flick(U(.07, .10) if gap < 1.2 else U(.13, .20)), U(4200, 6500)), t_ + q / 24 + .01, (.085 if gap < .8 else .11 if gap < 1.6 else .17) * U(.7, 1.1), (.25, -.35), .75)
    put(pad(cloth(.10) * .5, late(LP(page(.16, .7), 4200), .03)), t_ + (b + D * .7) / 24, .11, -.3, .7)  # the last one lands
    m = c - b - 6; put(scratch(max(.16, m / 24 * .8), 5.), t_ + (b + 5) / 24, .045, 0., .85)  # the pen
    w = d + .10
    if k == "jan": put(fade(LP(pink(w), 420)), t_ - .05, .020, 0, .8); put(roku("curious", 330), t_ + 14 / 24, .05, .55, .6)
    if k == "feb": bird = lambda: (lambda c_, m_: norm(np.sin(2 * pi * np.cumsum(m_ * (1 + .16 * np.sin(2 * pi * 26 * tt(c_)))) / SR) * np.sin(pi * tt(c_) / c_) ** 2))(U(.06, .10), U(2800, 4000)); put(fade(bp(pink(w), 200, 2400, 1)), t_ - .05, .016, 0, .8); [put(bird(), t_ + q, .022, U(-.7, .8), .3) for q in (.25, .36, .47, .95, 1.06)]
    if k == "mar": u = tt(w); put(fade((np.sin(2 * pi * 4300 * u) * (np.sin(2 * pi * 13 * u) > .2) * (np.sin(2 * pi * 1.6 * u) > -.2)).astype(F)) * np.linspace(0, 1, S(w), dtype=F)[:len(u)], t_ - .05, .010, .6, .4); put(fade(LP(pink(w), 260)), t_ - .05, .020, 0, .8); [put(pad(modal(U(1500, 1900), GLASS_, 22, .35, .8, .002), wood(.05) * .3), t_ + q / 24, .085, .5, .6) for q in (13, 31, 48)]
    if k == "apr": u = tt(w); put(fade((bp(pink(w), 180, 900, 1) * (1 + .35 * np.sin(2 * pi * 21 * u)) / 2 + .25 * np.sin(2 * pi * 118 * u)).astype(F)), t_ - .05, .040, .6, .8); put(roku("joy", 350), t_ + 12 / 24, .045, .45, .6)
    if k == "may1":
        put(fade(hp(pink(w), 1800, 1) + LP(pink(w), 700) * .7), t_ - .05, .034, (-.3, .3), .8); [put(tick() * .6, t_ + q, U(.010, .030), U(-.8, .8), .7) for q in U(0, d, 26)]
        x = LP(pink(1.5), 260) * env(1.5, [(0, 0), (.02, 1), (.18, .55), (.3, .9), (.7, .35), (1.5, 0)]); put(pad(crack(.06, 400, 5000) * .35, norm(x)), t_ + 16 / 24, .30, (.2, -.2), .55); put(roku("scared", 360), t_ + 17 / 24, .075, .5, .6)
    if k == "may2": u = tt(w); put(fade((np.sin(2 * pi * 4150 * u) * (np.sin(2 * pi * 12 * u) > .2) * (np.sin(2 * pi * 1.4 * u) > -.1)).astype(F)), t_ - .05, .012, -.5, .4); put(fade(LP(pink(w), 200)), t_ - .05, .018, 0, .8); put(fade((bp(pink(.9), 160, 420, 1) * np.sin(pi * np.linspace(0, 1, S(.9))) ** 2).astype(F)), t_ + .25, .05, .6, .7)
    t_ += d
