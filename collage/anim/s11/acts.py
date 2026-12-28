"""scene 11, the titan.  -> s11/acts/<act>_###.png every 2nd frame, s11/hands/<act>.json (left hand, right hand, comb left, comb right)"""
import os
__file__ = os.path.abspath(__file__); _q = open(os.path.dirname(os.path.dirname(__file__)) + "/s10/acts.py").read(); exec(_q[:_q.index("\nUP = (")])
def toss():  # up over the head, and in with it
    h_ = lambda h, y, z=0, pit=0, o=1.2, q=1.: b_(o, (.44, y, h), (-.38, y, h), z, pit, yaw=52, q=q, e=(.04, .05)); return 24, {0: h_(.86, -.36), 6: h_(.80, -.10, -.10, -12, q=.95), 10: h_(.55, -.98, .14, 14, 1.6, 1.05), 15: h_(.10, -1.0, 0, 12, 1.5), 24: h_(-.30, -.70, 0, -4, 1.3)}, rec("toss")
def shove():  # he is very small and very serious about this
    s_ = lambda j: P_(-.10 + .03 * j, r=(26, 0, 60), q=.97 + .03 * j, o=.35, e=(.03, .0), hl=(-.30, -1.04, .12), hr=(.34, -1.04, .12), fl=(-.34 + .06 * j, .52), fr=(.20, -.30), an=.4); return 12, {0: s_(0), 3: s_(1), 6: s_(0), 9: s_(1), 12: s_(0)}, rec("shove")
def clap():
    c_ = lambda w, z: P_(z, q=1.02 if z > 0 else .97, r=(0, -7, 26), o=.45, e=(0, .02), hl=(-.06 - w, -.88, -.46), hr=(.10 + w, -.88, -.46), an=.1, **FT); return 12, {0: c_(0, 0), 3: c_(.34, .05), 6: c_(0, 0), 9: c_(.34, .05), 12: c_(0, 0)}, rec("clap", lambda f: 1.)
def reads():  # line by line
    n_ = lambda x, y: P_(0, r=(0, 5, 42), o=1.0, e=(x, y), hl=(-.56, -.42, -.40), hr=(.60, -.42, -.40), **FT); return 24, {0: n_(-.01, .03), 10: n_(.07, .03), 12: n_(-.01, -.01), 22: n_(.07, -.01), 24: n_(.07, -.01)}, rec("reads")
def shout():  # free!
    return 20, {0: b_(1., (.60, -.46, -.36), (-.56, -.42, -.40), yaw=34), 4: b_(.4, (.60, -.46, -.36), (-.56, -.42, -.40), -.10, 6, yaw=30, q=.94), 8: b_(1.5, (.52, -.66, .94), (-.56, -.42, -.40), .12, -8, yaw=22, q=1.05), 20: b_(1.3, (.52, -.66, .90), (-.56, -.42, -.40), 0, -5, yaw=22)}, rec("shout")
def huh():  # that is not a sentence
    n_ = lambda o, e, roll, yaw=30, pit=0, z=0: P_(z, r=(roll, pit, yaw), o=o, e=e, hl=(-.58, -.36, -.40), hr=(.62, -.36, -.40), **FT); return 36, {0: n_(1.2, (.06, .0), 0), 8: n_(.7, (.06, -.01), 0, pit=8), 14: n_(1.6, (.06, .0), 9, pit=2), 22: n_(1.6, (.06, .0), 9), 27: n_(1.4, (0, .02), -4, 2), 36: n_(1.4, (0, .02), -5, 0)}, rec("huh")
def kick():  # looks at it. looks at us. well then
    n_ = lambda yaw, e, z=0, pit=0, o=1.1, **k: P_(z, r=(0, pit, yaw), o=o, e=e, hl=(-.58, -.30, -.36), hr=(.62, -.30, -.36), **{**FT, **k}); return 40, {0: n_(52, (.05, .02)), 7: n_(52, (.05, .02)), 10: n_(6, (0, .01), o=.9), 15: n_(4, (0, .01), o=.55), 18: n_(56, (.05, .0), -.08, -10, .6, fr=(.26, .62), frz=.45), 21: P_(.12, r=(0, -20, 60), o=1.6, e=(.05, .04), q=1.05, hl=(-.90, .20, .30), hr=(.94, -.10, .40), fl=(-.20, .16), fr=(.20, -1.10), frz=.92), 26: P_(.02, r=(0, -12, 56), o=1.4, e=(.05, .04), hl=(-.80, .0, .0), hr=(.84, -.2, .05), fl=(-.20, .10), fr=(.24, -.60), frz=.50), 31: n_(48, (.05, .03), o=1.3), 40: n_(20, (0, .02), o=.45)}, rec("kick", lambda f: ss_(f, 32, 38))
def skid():  # that one was mine
    n_ = lambda yaw, e, z=0, pit=0, o=1.6, roll=0: P_(z, r=(roll, pit, yaw), o=o, e=e, hl=(-.62, -.36, -.30), hr=(.66, -.36, -.30), **FT); return 34, {0: P_(-.10, r=(0, -24, 60), o=1.8, e=(.05, .05), hl=(-.80, -.60, .40), hr=(.86, -.60, .40), fl=(-.24, -.55), fr=(.24, -.75)), 6: P_(-.05, r=(0, -16, 58), o=1.8, e=(.05, .06), hl=(-.76, -.56, .2), hr=(.82, -.56, .2), fl=(-.24, -.35), fr=(.24, -.50)), 11: n_(56, (.05, .07), .04, -8, 1.8), 20: n_(56, (.05, .08), 0, -8, 1.6), 24: n_(10, (0, .0), o=.6), 34: n_(8, (0, .0), 0, 2, .5)}, rec("skid")
def peer():  # does not blink
    n_ = lambda s, o=1.35: P_(-.02 + .015 * s, r=(0, 10, 46), o=o, e=(.05, .0), hl=(-.30, -.74, -.52), hr=(.34, -.74, -.52), **FT); return 48, {**{f: n_((-1) ** (f // 8)) for f in range(0, 41, 8)}, 48: n_(1)}, rec("peer")
def fist():  # oh. ok. nice
    n_ = lambda y, h, o, z=0, pit=0, e=(.05, .02): P_(z, r=(0, pit, 58), o=o, e=e, hl=(-.56, -.34, -.42), hr=(.30, -y, h), **FT); return 36, {0: n_(.40, -.40, 1.3), 8: n_(.40, -.40, 1.5), 14: n_(1.04, -.46, 1.3, .02, -3), 18: n_(.98, -.46, .9, -.02), 22: n_(1.04, -.45, .5, .02, -4), 36: n_(1.04, -.46, .45, 0, -4)}, rec("fist", lambda f: ss_(f, 18, 24))
ALL = dict(kick=kick, skid=skid, peer=peer, fist=fist, toss=toss, shove=shove, clap=clap, reads=reads, shout=shout, huh=huh)
_v = _u[_u.index('only = os.environ.get("ONLY")'):]; exec(_v)
