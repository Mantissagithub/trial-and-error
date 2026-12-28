"""roku next to the games: tapk presses the key, droid sees a robot like himself.  blender -b -P s14/acts_games.py -- tapk droid"""
import os
__file__ = os.path.abspath(__file__); _q = open(os.path.dirname(__file__) + "/acts_credits.py").read(); exec(_q[:_q.index("def cred():")])
def bk(yaw=214, pit=-8, z=0, q=1., o=1.2, e=(0, .04), hl=(-.60, -.12, -.46), hr=(.64, -.12, -.46), roll=0): c, s = math.cos(math.radians(yaw)), math.sin(math.radians(yaw)); return P_(z, q=q, r=(roll, pit, yaw), o=o, e=e, hl=hl, hr=hr, fl=(-.26 * c, -.26 * s), fr=(.28 * c, .28 * s))
def tapk(): return 20, {0: bk(), 5: bk(224, -2, z=.03, hr=(.62, -.55, .30)), 9: bk(230, 9, z=-.05, q=.97, hr=(.58, -.92, -.05)), 11: bk(230, 11, z=-.06, q=.96, hr=(.58, -.95, -.22)), 14: bk(224, 0, z=.02, q=1.02, hr=(.62, -.55, .15)), 19: bk()}, rec("tapk")
def droid():  # looks. looks closer. that is a robot. looks at us. looks again
    K_ = {0: bk(), 6: bk(222, 8, z=-.05, q=.97), 12: bk(236, 13, z=-.02, q=1.04, hl=(-.5, -.45, .1), hr=(.5, -.45, .1)), 17: bk(236, 14, z=-.02, q=1.05, hl=(-.5, -.45, .1), hr=(.5, -.45, .1)), 21: bk(330, -6, z=.05, q=1.05, o=1.6, e=(0, .02)), 24: bk(336, -4, o=1.65, e=(0, 0)), 27: bk(336, -4, o=.08, e=(0, 0)), 29: bk(336, -4, o=1.65, e=(0, 0)), 34: bk(336, -4, o=1.6, e=(0, 0)), 39: bk(230, 8, z=-.03, q=1.02), 43: bk(222, -10, z=.03, q=1.01), 47: bk()}; return 48, K_, rec("droid")
ALL = dict(tapk=tapk, droid=droid)
exec(_q[_q.index('_v = _u['):])
