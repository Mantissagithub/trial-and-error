# the credits. frame 0 is at 10 s
PL = [(0., "bench", None)]
B = lambda f: 10. + (f + (60 if f > 510 else 0)) / 24.  # the last words wait 2.5 s
put(pad(key(.8), late(tick() * .8, .03)), B(24), .50, .0, .75); put(pad(tick(), late(tick() * .6, .04)), B(25.6), .06, 0., .8)  # the lamp
put(cloth(.10), B(115), .05, .05, .8); put(roku("hm"), B(116), .05, .05, .6)  # that is his name
[put(foot(), B(f), g, .05, .8) for f, g in ((556, .10), (561, .11), (566, .09))]  # turns round
put(cloth(.12), B(580), .10, .05, .85); put(roku("effort"), B(585), .08, .05, .55); put(whoosh(.2, 400, 1500), B(585), .09, .05, .7); put(pad(cloth(.16), wood(.05) * .3), B(588), .16, .05, .85)
put(bp(pink(.20), 380, 1100, 2) * (np.maximum(0, np.sin(2 * pi * 34 * tt(.20) * (1 + .2 * tt(.20)))) ** 2 * np.sin(pi * np.linspace(0, 1, S(.20)))).astype(F) / 2.5, B(593), .06, .05, .5)
put(pad(key(.8), late(tick() * .8, .03)), B(601), .75, .05, .75); put(pad(foot(), wood(.12) * .7), B(609), .20, .05, .8)  # dark

n = S(2.9); u = np.linspace(0, 1, n); fr = 60 * (1 - u) ** 1.2 + 4; ph = np.cumsum(fr) / SR; fan = lp((bp(pink(2.9), 140, 620, 2) * (.72 + .28 * np.sin(2 * pi * ph)) * (1 - u) ** .8 * np.minimum(1, u * 5)).astype(F), 700); put(norm(fan), B(612), .075, .05, .7)  # the fan runs out, softly
put(lp(pad(key(1.5), late(wood(.10) * .5, .02)), 1400), B(680), .34, .05, .75)  # his own switch. good night
