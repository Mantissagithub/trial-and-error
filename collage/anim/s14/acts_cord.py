"""roku on the lamp cord, for the bridge into october.  -> s14/acts/cord_###.png, s14/hands/cord.json"""
import os
__file__ = os.path.abspath(__file__); _q = open(os.path.dirname(os.path.dirname(__file__)) + "/s10/acts.py").read(); exec(_q[:_q.index("\nUP = (")])
def cord():  # too light. kicks. looks at us. pulls with everything
    n_ = lambda s=0, o=1.4, e=(0, .06), z=0, q=1., yaw=14, pit=-4, l=.10, r=.10, h=0.: P_(z, q=q, r=(5 * s, pit, yaw), o=o, e=e, hl=(-.10, -.50, 1.10 - h), hr=(.12, -.50, .90 - h), fl=(-.24, -.34 * (s > 0)), fr=(.26, -.34 * (s < 0)), flz=l, frz=r)
    K_ = {0: n_(0, 1.6, q=1.05), 4: n_(1, 1.5, l=.50, r=.06), 8: n_(-1, 1.5, l=.06, r=.50), 12: n_(1, 1.3, l=.50, r=.06), 16: n_(-1, 1.1, l=.06, r=.50), 20: n_(0, .35, (0, 0), yaw=0, pit=0, l=.02, r=.02), 28: n_(0, .35, (0, 0), yaw=0, pit=0, l=.02, r=.02)}
    K_[32] = n_(0, .25, (0, .02), .10, .90, 0, -8, .62, .62, .22); K_[36] = n_(0, .10, (0, 0), -.04, 1.08, 0, 6, 0, 0); K_[40] = n_(0, 1.7, (0, .10), 0, 1.02, 6, -8, .05, .05); return 40, K_, rec("cord")
ALL = dict(cord=cord)
_v = _u[_u.index('only = os.environ.get("ONLY")'):]; exec(_v)
