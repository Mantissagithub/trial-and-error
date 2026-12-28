"""roku on the desk while the credits roll: watches, nods at his name, turns, jumps to the cord, pulls, looks at us, switches off.  -> s14/acts/cred_###.png, s14/hands/cred.json"""
import os
__file__ = os.path.abspath(__file__); _q = open(os.path.dirname(os.path.dirname(__file__)) + "/s10/acts.py").read(); exec(_q[:_q.index("\nUP = (")])
def cred():
    def n_(yaw=214, pit=-8, z=0, q=1., o=1.2, e=(0, .04), hl=(-.60, -.12, -.46), hr=(.64, -.12, -.46), roll=0, up=0.): c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); return P_(z, q=q, r=(roll, pit, yaw), o=o, e=e, hl=hl, hr=hr, fl=(-.26 * c, -.26 * s), fr=(.28 * c, .28 * s), flz=up, frz=up)
    U = dict(hl=(-.10, -.50, .96), hr=(.12, -.50, .82)); K_ = {0: n_(), 12: n_(z=.025, q=1.01), 24: n_(), 28: n_(pit=12, z=-.04), 34: n_(pit=-10, z=.01), 38: n_(pit=6, z=-.02), 44: n_(), 48: n_()}  # 0 to 24 goes round. 24 to 48: that is my name. good
    K_.update({54: n_(262, 0), 60: n_(318, -4), 66: n_(346, -22, o=1.5, e=(0, .09)), 76: n_(346, -24, z=.02, o=1.5, e=(0, .09)), 80: n_(352, 6, z=-.26, q=.88, o=1.2, hl=(-.7, .2, -.6), hr=(.74, .2, -.6)), 84: n_(360, -10, z=.10, q=1.10, o=1.5, up=.10, **U), 90: n_(360, -4, o=1.4, up=.12, **U), 96: n_(360, 2, z=-.05, q=.95, o=.3, up=.40, **U), 100: n_(360, 0, z=0, q=1.06, o=.2, up=.08, **U)})  # up there. jump. hangs. pulls
    K_.update({106: n_(360, 6, z=-.18, q=.90, o=1.3), 112: n_(360, -4, z=.02, q=1.02, o=1.4), 118: n_(360, -4, o=1.3), 124: n_(360, -4, o=1.3), 126: n_(360, -4, o=.08), 128: n_(360, -4, o=.08), 130: n_(360, -4, o=1.3), 140: n_(360, -4, o=1.2), 148: n_(360, 5, z=-.04, o=.30)}); return 150, K_, rec("cred")
ALL = dict(cred=cred)
_v = _u[_u.index('only = os.environ.get("ONLY")'):]; exec(_v)
