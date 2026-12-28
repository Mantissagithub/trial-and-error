"""roku against the wall, as tall as he can be, for the height marks in june.  -> s14/acts/tall_###.png, s14/hands/tall.json"""
import os
__file__ = os.path.abspath(__file__); _q = open(os.path.dirname(os.path.dirname(__file__)) + "/s10/acts.py").read(); exec(_q[:_q.index("\nUP = (")])
def tall():  # stands. makes himself taller, holds his breath, on his toes. and then he is very proud of it
    n_ = lambda z, q, fp, e=(.03, .085), o=1.35, pit=-3, h=-.60, roll=0, w=.70: P_(z, q=q, r=(roll, pit, 6), o=o, e=e, hl=(-w, -.12, h), hr=(w + .04, -.12, h), fl=(-.26, 0), fr=(.28, 0), flz=.25 + max(0, z), frz=.25 + max(0, z), fp=fp)
    K_ = {0: n_(0, 1., 0, (.05, .03), 1.1), 4: n_(-.09, .93, 0, (.05, .05), 1.0, 4, -.50, w=.78), 8: n_(.21, 1.12, 30, h=-.66, w=.62), 12: n_(.16, 1.07, 26, (.06, .085))}
    for f in range(16, 33, 4): K_[f] = n_(.16, 1.07, 26, (.06 - .05 * (f - 16) / 16., .085), roll=.9 * (-1) ** (f // 4))
    K_[36] = n_(.17, 1.08, 26, (0, .05), .42, -7); K_[50] = n_(.16, 1.07, 26, (0, .05), .40, -8); return 50, K_, rec("tall", lambda f: ss_(f, 31, 35))
ALL = dict(tall=tall)
_v = _u[_u.index('only = os.environ.get("ONLY")'):]; exec(_v)
