# leanstral, between the mountain of books and the smoke. second 10 is the first new frame (collage/anim/s12/lean.py): notes 62, desk 34, screen 48, desk 72, flame out
PL = [(0., "bed", None)]; P0, W0, T0, W1, B0 = 0, 62, 96, 144 - 34, 216; B = lambda f: 10. + f / 24.
def typ(a, b, g=.10, gap=(.055, .125), pan=-.3, near=.8): [put(lp(key(U(.85, 1.15)), U(3600, 5600)), t, g * U(.6, 1.1), pan + U(-.06, .06), near) for t in (lambda c: c[c < b])(a + np.cumsum(U(*gap, 400)))]
def no(t, g=.10, pan=-.3): put(lp(norm(np.sign(np.sin(2 * pi * 148 * tt(.15))) * np.minimum(1, (.15 - tt(.15)) * 40) * np.minimum(1, tt(.15) * 200) + .6 * np.sin(2 * pi * 111 * tt(.15))).astype(F), 1100), t, g, pan, .8)
def yes(t, g=.07, pan=-.3): put(norm(np.sin(2 * pi * 587.3 * tt(.5)) * np.exp(-tt(.5) * 9) + late(np.sin(2 * pi * 880 * tt(.4)) * np.exp(-tt(.4) * 10), .09)[:S(.5)] * .8).astype(F) if False else pad((np.sin(2 * pi * 587.3 * tt(.5)) * np.exp(-tt(.5) * 9)).astype(F), late((.8 * np.sin(2 * pi * 880 * tt(.4)) * np.exp(-tt(.4) * 10)).astype(F), .09)), t, g, pan, .7)
put(page(.30), B(P0) + .02, .06, 0, .8); put(whoosh(.45, 240, 900), B(17), .05, 0, .8); put(scratch(.5, 4.), B(33), .05, .1, .85)  # his marker
typ(B(W0) + .05, B(W0 + 25)); no(B(W0 + 26)); put(roku("scared", 340), B(W0 + 27), .07, -.2, .6); put(pad(foot(), wood(.1)), B(W0 + 29), .05, -.2, .8)
for a, b, c, ok in ((0, 5, 8, 0), (15, 22, 25, 0), (31, 38, 41, 1)):  # close to the keys
    typ(B(T0 + a), B(T0 + b), .19, (.03, .065), 0, .92); put(lp(key(1.6), 2600), B(T0 + b + 1), .24, .1, .92); (yes if ok else no)(B(T0 + c), .11 if ok else .15, 0)
typ(B(W1 + 34), B(W1 + 66), .10, (.04, .09)); typ(B(W1 + 66), B(B0) + 1.9, .085, (.08, .19))  # he gets slower, and does not stop, not even in the dark
[(yes if k else no)(B(W1 + 34 + a), .055 if k else .075) for a, k in ((3, 1), (14, 0), (24, 0), (33, 1), (45, 0), (54, 1), (62, 0))]
[put(tick(), B(W1 + 38 + q), .05, .3, .7) for q in range(0, 16, 2)]; [put(tick(), B(W1 + 66 + q), .05, .3, .7) for q in range(0, 22, 3)]  # the chalk numbers
put(roku("hm"), B(W1 + 72), .05, -.2, .6)
