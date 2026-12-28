"""roku runs. blender -b --python-exit-code 1 -P s7/acts.py -- act ..  -> s7/acts/<act>_###.png every 2nd frame"""
import os, sys
S7 = os.path.dirname(os.path.abspath(__file__)); TOP = os.path.dirname(S7); __file__ = TOP + "/s6/acts.py"
_w = open(__file__).read(); _w = _w[:_w.index("\nALL = dict(")]; exec(_w); S5 = S7; os.makedirs(S7 + "/acts", exist_ok=True)
nob = lambda f: blush(0)
def me():  # told to run. the whistle. who, me?
    f_ = dict(fl=(-.38, .05), fr=(.38, -.05)); b_ = lambda yaw, o, z=0, pit=0, e=(0, 0), hl=(-.60, -.38, -.42), hr=(.64, -.38, -.42), q=1., **k: P_(z, q=q, r=(0, pit, yaw), o=o, e=e, hl=hl, hr=hr, **{**f_, **k}); U = (-.05, .07); pt = dict(hr=(.14, -.90, -.44), pr=(1, -.1, -.8))
    K_ = {0: b_(-34, 1.1, e=U), 12: b_(-34, 1.0, .02, e=U), 26: b_(-34, 1.1, e=U), 30: b_(-28, 1.6, .34, -8, U, (-.86, -.3, .5), (.92, -.3, .5), 1.12, flz=.62, frz=.62, fp=20), 34: b_(-24, 1.5, -.16, 4, U, (-.75, -.4, -.1), (.8, -.4, -.1), .88), 39: b_(-20, 1.4, e=U), 45: b_(2, 1.35), 50: b_(2, 1.3, **pt), 53: b_(2, 1.3, .03, **pt), 56: b_(2, 1.2, **pt), 66: b_(2, 1.1, **pt), 71: b_(4, .40, -.10, 10, (0, -.03), (-.50, -.42, -.62), (.52, -.42, -.62), .94), 84: b_(4, .36, -.10, 11, (0, -.03), (-.50, -.42, -.62), (.52, -.42, -.62), .94)}
    return 84, K_, nob
def run(): return 12, walk(12, 15, 58, .66, .50, .20, lambda a: ((-.56, -.62 * a - .1, -.28 + .16 * abs(a)), (.62, .62 * a - .1, -.28 + .16 * abs(a))), o=.95, e=(.03, .01), an=.35), nob
def tuned(): return 12, walk(12, 24, 62, .78, .56, .22, lambda a: ((-.54, -.74 * a - .1, .02 + .18 * abs(a)), (.60, .74 * a - .1, .02 + .18 * abs(a))), o=.62, e=(.04, .0), an=.75), nob
def plod():  # factory settings. upright, stiff, heavy
    return 12, walk(12, 3, 54, .48, .24, .07, lambda a: ((-.66, -.30 * a - .25, -.34), (.72, .30 * a - .25, -.34)), o=.80, e=(.02, -.02)), nob
def stroll(): return 24, walk(24, -7, 50, .34, .16, .04, lambda a: ((-.44, .46, -.40), (.46, .46, -.40)), per=24., o=.40, e=(.02, .05)), nob
def hot():  # far too much
    return 12, walk(12, 9, 50, .70, .62, .26, lambda a: ((-.86, -.30, .50 + .30 * a), (.92, -.30, .50 - .30 * a)), o=1.6, e=(.02, .02)), lambda f: blush(1.3)
def mini():  # the small fast guesser, arms up, scene.py puts the next word on them
    K_ = walk(8, 20, 60, .60, .62, .20, lambda a: ((-.46, -.16, .82), (.52, -.16, .82)), per=8., o=1.3, e=(.04, .02))
    def go(f): blush(0)
    return 8, K_, go
def minifree(): return 8, walk(8, 12, 60, .60, .62, .20, lambda a: ((-.80, -.2, .20 + .4 * a), (.86, -.2, .20 - .4 * a)), per=8., o=1.3, e=(.04, .02)), nob
def kick():  # wrong word
    s_ = lambda z, roll, o, fr, frz, fp=0, hl=(-.70, -.3, .1), hr=(.76, .1, -.1), q=1.: P_(z, q=q, r=(roll, 0, 60), o=o, e=(.04, 0), an=.8, hl=hl, hr=hr, fl=(-.10, .20), fr=fr, frz=frz, fp=fp)
    return 24, {0: s_(.10, 14, .8, (.40, -.2), .45), 5: s_(-.06, 4, .6, (-.80, -.2), .60, 30, q=.95), 9: s_(.06, -14, .55, (1.05, -.2), .95, -20, (-.95, -.2, .4), (.85, -.2, .5), 1.05), 13: s_(.02, -10, .55, (.90, -.2), .85, -15, (-.95, -.2, .3), (.85, -.2, .4)), 18: s_(-.05, 6, .8, (.30, -.2), .25), 24: s_(.10, 14, .9, (-.40, -.2), .45)}, nob
def front(): return 12, {f: P_(-.06 + .16 * abs(sin(f / 6 * pi)), q=.98 + .04 * abs(sin(f / 6 * pi)), r=(4 * sin(f / 6 * pi), 14, 0), o=1.0, an=.3, hl=(-.62, -.45 - .35 * sin(f / 6 * pi), -.05), hr=(.68, -.45 + .35 * sin(f / 6 * pi), -.05), fl=(-.24, -.35 * sin(f / 6 * pi)), fr=(.24, .35 * sin(f / 6 * pi)), flz=.25 + .5 * max(0, cos(f / 6 * pi)), frz=.25 + .5 * max(0, -cos(f / 6 * pi))) for f in range(0, 13, 2)}, nob
def over_():  # clears it, one leg out, arms up
    a_ = lambda z, pit, o, q=1., h=.55, l=(.55, 1.0), fl=(-.55, -.55), fr=(.30, .45): P_(z, q=q, r=(0, pit, 6), o=o, e=(0, .02), hl=(-.92, -.25, h), hr=(.98, -.25, h), fl=fl, fr=fr, flz=l[0] + .2, frz=l[1] - .2, fp=20)
    return 24, {0: a_(-.10, 14, .9, .92, .0, (.25, .45), (-.3, 0), (.3, 0)), 4: a_(.55, 4, 1.4, 1.12), 10: a_(.60, 0, 1.45, 1.05, .70), 15: a_(.50, 8, 1.2, 1.02, .50), 18: a_(-.28, 14, .8, .82, .1, (.05, .45), (-.40, 0), (.40, 0)), 24: a_(-.05, 10, 1.0, 1., -.1, (.05, .45), (-.3, 0), (.3, 0))}, nob
def tripf():  # the toe stays behind. face first, towards us
    a_ = lambda z, pit, o, hz, q=1., roll=0, fz=.7, fy=.5: P_(z, q=q, r=(roll, pit, 4), o=o, e=(0, -.02), hl=(-.95, -.35, hz), hr=(1.0, -.35, hz - .15), fl=(-.32, fy), fr=(.36, fy + .15), flz=fz, frz=fz + .15, fp=30)
    return 60, {0: a_(.45, 2, 1.3, .6), 4: a_(.55, 10, 1.6, .9, 1.06), 8: a_(.35, 38, 1.7, .95, 1.05, 5, .95, .9), 12: a_(-.75, 74, 1.4, .8, .95, 6, .75, 1.3), 14: a_(-1.08, 84, .1, .55, .90, 4, .40, 1.5), 17: a_(-1.0, 82, .1, .55, 1.0, 4, .45, 1.5), 28: a_(-1.0, 82, .1, .55, 1., 4, .45, 1.5), 33: a_(-.96, 62, .38, .50, 1., 2, .42, 1.5), 60: a_(-.96, 62, .38, .50, 1., 2, .42, 1.5)}, nob
def cheer(): return 12, walk(12, -2, 44, .55, .50, .24, lambda a: ((-.80, -.2, .72 + .1 * a), (.86, -.2, .72 - .1 * a)), o=.35, e=(0, .04)), lambda f: blush(1.)
def beaten():  # hands on the knees
    b_ = lambda z: P_(-.22 + z, r=(20, 8, 46), o=.30, e=(0, -.05), hl=(-.44, -.55, -.66), hr=(.50, -.55, -.66), fl=(-.34, .1), fr=(.34, -.1), pl=(-1, 0, .3), pr=(1, 0, .3)); return 24, {0: b_(0), 6: b_(.05), 12: b_(0), 18: b_(.05), 24: b_(0)}, nob
def flat():  # empty. the scene lays him on his back. one hand up for the towel, then: what was that
    b_ = lambda o, hr=(.80, -.15, -.30), q=1., e=(0, 0), hl=(-.72, -.10, -.40), roll=0: P_(0, q=q, r=(roll, 0, 12), o=o, e=e, hl=hl, hr=hr, fl=(-.42, 0), fr=(.46, 0), flz=.32, frz=.20); up = (1.25, -.40, .20)
    K_ = {f: b_(.10, q=1. + .035 * (f // 5 % 2)) for f in range(0, 31, 5)}; K_.update({36: b_(.45, up), 40: b_(.45, (1.35, -.4, .24)), 46: b_(.40, up), 52: b_(.30, (1.0, -.3, 0)), 60: b_(.25), 64: b_(1.55, e=(-.02, .06), q=1.05), 84: b_(1.4, e=(-.02, .06))}); return 84, K_, nob
def doze():  # page 12 of 47
    b_ = lambda o, pit=0, roll=0, z=0, q=1., e=(-.03, -.02): P_(z, q=q, r=(roll, pit, -22), o=o, e=e, hl=(-.56, -.30, -.56), hr=(.60, -.30, -.56), fl=(-.36, .05), fr=(.36, -.05)); return 42, {0: b_(.95), 6: b_(.70, 4), 12: b_(.40, 12, -3, -.04, .98), 17: b_(.12, 20, -6, -.10, .95), 20: b_(1.1, -4, 3, .03, 1.03), 25: b_(.60, 6, 2), 31: b_(.12, 20, 6, -.10, .95), 36: b_(.10, 24, 9, -.14, .93), 42: b_(.10, 23, 8, -.12, .945)}, nob
def smack():  # good morning
    b_ = lambda o, q, z=0, roll=0, h=-.40, pit=0, yaw=-14: P_(z, q=q, r=(roll, pit, yaw), o=o, hl=(-.80, -.30, h), hr=(.86, -.30, h), fl=(-.46, .05), fr=(.46, -.05)); return 26, {0: b_(1.9, .70, -.46, 0, .20), 2: b_(1.9, .66, -.50, 0, .30), 5: b_(1.8, 1.20, .10, 0, .75), 8: b_(1.7, .94, -.05, 12, .2), 11: b_(1.7, 1.02, 0, -10, .1), 14: b_(1.6, 1., 0, 7, -.1), 18: b_(1.5, 1., 0, -3, -.3), 26: b_(1.2, 1., 0, 0)}, nob
ALL = dict(doze=doze, smack=smack, me=me, run=run, tuned=tuned, plod=plod, stroll=stroll, hot=hot, mini=mini, minifree=minifree, kick=kick, front=front, over=over_, tripf=tripf, cheer=cheer, beaten=beaten, flat=flat)
_v = _u[_u.index('only = os.environ.get("ONLY")'):]; exec(_v)
