# he brings the lantern to the desk, blows it out, pulls the cord. on the shifted clock: bridge frame 0 is at 10 s
PL = [(0., "bench", None)]
B = lambda f: 10. + f / 24.
[put(foot(), B(f), .15 + .003 * (f - 20), -.75 + .025 * (f - 20), .8) for f in (20, 23, 26, 29, 32, 35)]
put(pad(iron(.05, .4), lp(iron(.08, .5), 2500) * .4), B(24), .05, -.7, .7); put(iron(.05, .4), B(31), .05, -.45, .7)
put(pad(iron(.16, .9), wood(.12), tick() * .5), B(40), .30, -.35, .8)  # it stands
put(bp(pink(.30), 500, 4200, 1) * np.sin(pi * np.linspace(0, 1, S(.30)) ** .6) / 3.2, B(42), .22, -.38, .7); put(bp(wn(.22), 1500, 5000, 1) * np.exp(-tt(.22) * 14), B(45), .06, -.35, .8)  # fff
put(roku("effort"), B(47.2), .11, -.35, .6); put(whoosh(.32, 300, 1800), B(48), .16, (-.35, .15), .7)
put(pad(foot(), piece() * .5), B(55), .20, .16, .8)  # on the edge of the laptop
put(whoosh(.2, 400, 1500), B(57), .10, .18, .7); put(pad(cloth(.18), wood(.05) * .3), B(62), .20, .2, .85)  # he has it
[put(bp(pink(.20), 380, 1100, 2) * (np.maximum(0, np.sin(2 * pi * 34 * tt(.20) * (1 + .2 * tt(.20)))) ** 2 * np.sin(pi * np.linspace(0, 1, S(.20)))).astype(F) / 2.5, B(f), g, .2, .5) for f, g in ((64, .075), (70, .06), (76, .045))]  # the cord creaks
[put(cloth(.09), B(f), .09, .22, .8) for f in (66, 70, 73, 76)]; put(roku("effort"), B(66), .055, .25, .5)
put(roku("hm"), B(80.5), .11, .22, .6)
put(cloth(.12), B(86), .12, .2, .85); put(pad(key(.8), late(tick() * .8, .03)), B(91), .85, .1, .75); put(pad(tick(), late(tick() * .6, .04)), B(92.6), .10, .05, .8)  # click. the lamp
put(pad(crack(.03, 1200, 6000), late(cloth(.15) * .5, .01)), B(94), .20, .2, .6); put(whoosh(.55, 350, 2200, .3), B(94.4), .13, (.2, .95), .6); put(roku("ouch"), B(95.5), .10, .55, .5)
put(pad(wood(.25), debris(.5, 6, .04) * .3), B(106), .13, .95, .35)  # somewhere behind the edge
put(page(.45), B(103.5), .24, (.9, .5), .7); put(pad(foot(), wood(.15)), B(116.5), .24, .5, .8)
