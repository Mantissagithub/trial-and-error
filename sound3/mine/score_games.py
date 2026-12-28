# the games on the laptop. credits frame 0 is at 10 s
PL = [(0., "bench", None)]; B = lambda f: 10. + f / 24.
blip = lambda f, d=.05: norm(np.sin(2 * pi * f * tt(d)) * np.exp(-tt(d) * 60) + .3 * np.sin(2 * pi * 2 * f * tt(d)) * np.exp(-tt(d) * 90)).astype(F)
put(cloth(.10), B(268), .05, -.2, .8); put(pad(key(.6), late(tick() * .6, .03)), B(275), .30, -.2, .8)
for q, f in enumerate((276, 307, 338, 369, 400, 446)):
    put(lp(pad(tick(), blip(520 + 40 * q)), 3800), B(f) + .02, .10, -.35, .8); put(whoosh(.18, 300, 1200), B(f), .035, -.4, .7)
put(roku("hm"), B(408), .06, .05, .6); put(roku("scared", 350), B(424), .085, .05, .6); put(foot(), B(421), .07, .05, .8); put(foot(), B(442), .06, .05, .8)
