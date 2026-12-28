# the height marks in june. on the shifted clock: frame 0 of the shot (98.167 in the film) is at 10 s
PL = [(0., "bench", None)]
B = lambda f: 10. + f / 24.
put(pad(cloth(.16), foot() * .4), B(3.5), .26, .25, .7); put(roku("effort"), B(4.5), .60, .25, .65); put(pad(tick(), wood(.05) * .5), B(8.5), .24, .28, .7)  # up
put(cloth(.28), B(8), .10, (.8, .3), .7); put(pad(tick(), wood(.05) * .6), B(15), .18, .15, .85)  # the hand, the pencil touches the wall
n = S(.74); e = np.sin(pi * np.linspace(0, 1, n) ** .8).astype(F); put((bp(wn(.74), 1500, 5200, 1) * .5 + bp(wn(.74), 380, 900, 1) * .35)[:n] * e * (1 + .35 * np.sin(2 * pi * 31 * tt(.74)[:n])).astype(F) / 2., B(15.3), .19, (.12, .45), .55)  # one long line
put(pad(tick(), wood(.08) * .7), B(34), .24, .45, .85); put(roku("proud"), B(36), .52, .25, .75)
