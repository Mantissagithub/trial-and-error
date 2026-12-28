"""roku's puppet doing little jobs beside the pages.  blender -b -P roku_acts.py -- act [act ..]   -> s4/acts/<act>_###.png (every 2nd frame)
body, limbs, solver, camera and part map come straight from roku.py, only poses and props live here"""
import os, sys
_argv = sys.argv; ACTS_WANTED = _argv[_argv.index("--") + 1:]; sys.argv = _argv[:1]; HERE_ = os.path.dirname(os.path.abspath(__file__)); __file__ = HERE_ + "/roku.py"
src = open(HERE_ + "/roku.py").read(); cut = lambda a, b: src[src.index(a):src.index(b)]
exec(src[:src.index("# ---------- key poses")]); exec("g = lambda x, y=0, z=0: W2(x, 1080)[0]\n" + cut("def ease(t)", "# ---------- camera")); exec(cut("# ---------- camera", "os.makedirs(OUT"))
import random
CREAM, GREY2, LIM2 = toon("cream", (236, 218, 184)), toon("dull", (86, 82, 92)), toon("limeblock", (176, 236, 20), glow=True); DARKP = toon("metal2", (120, 116, 126))
# the belt he earned
bl = obj("belt", *prism([(x * 1.035, z) for x, z in ((-.49, -.47), (.49, -.47), (.49, -.36), (-.49, -.36))], -D / 2 - .035, D / 2 + .03), [CREAM]); knot = obj("bknot", *prism([(-.06, -.48), (.06, -.48), (.07, -.35), (-.07, -.35)], -D / 2 - .085, -D / 2 - .03), [CREAM]); tails = [obj(f"btail{i}", *prism([(sx * .02, -.47), (sx * .02 + .055, -.47), (sx * .09 + .07, -.70), (sx * .09 - .01, -.68)], -D / 2 - .07, -D / 2 - .045), [CREAM]) for i, sx in enumerate((-1, 1))]
beads = []
for i, c in enumerate(((104, 124, 96), (74, 78, 108), (112, 102, 122), (226, 220, 210), (130, 84, 76), (206, 160, 60))): b = ball(f"bead{i}", .040, toon(f"bead{i}", c)); b.location = ((-.40, -.29, -.18, .18, .29, .40)[i], -D / 2 - .05, -.415); beads.append(b)
for o_ in (bl, knot, *tails, *beads): o_.parent = root
def cube(n, mat, s=.30): return box(n, s, s, -s / 2, s / 2, mat, bevel=.03)
S_ = 1.45; hipz = 1.88
def P_(z=0, x=0, q=1., r=(0, 0, -16), hl=(-.62, -.42, -.30), hr=(.66, -.40, -.30), e=(0, 0), o=1., fl=(-.46, 0), fr=(.46, 0), h=(0, 0), an=0, fp=0, pl=(-1, .2, -.5), pr=(1, .2, -.5), flz=.25, frz=.25, w=()):
    f_ = lambda p, zz: ("w", p[0], p[1], zz); H_ = lambda n, p: ("w", *p) if n in w else ("b", *p)
    return dict(c=(x, hipz + z), s=S_, q=q, r=r, hl=H_("hl", hl), hr=H_("hr", hr), fl=f_(fl, flz), fr=f_(fr, frz), fp=fp, e=e, o=o, h=h, an=an, pl=pl, pr=pr)
def B(p): return root.matrix_world @ Vector(p)
def hand(side, P): return AL.b[2].matrix_world @ Vector((0, 0, AL.L[1] + .10)) if side == "l" else AR.b[2].matrix_world @ Vector((0, 0, AR.L[1] + .10))
props = []
def prop(n, mat, s=.30): o_ = cube(n, mat, s); props.append(o_); return o_
at = lambda o_, v, r=(0, 0, 0), s=1.: setattr(o_, "matrix_world", Matrix.Translation(v) @ Matrix.Rotation(r[2], 4, "Z") @ Matrix.Rotation(r[1], 4, "Y") @ Matrix.Rotation(r[0], 4, "X") @ Matrix.Scale(s, 4))
# ---------- acts: name -> (frames, keys, props(f)) ----------
def read_():
    lo = dict(flz=-1.6, frz=-1.6); K_ = {0: P_(-2.9, flz=-2.6, frz=-2.6), 6: P_(-1.35, q=1.05, **lo, e=(-.03, .02), hl=(-.45, -.55, .10), hr=(.45, -.55, .10)), 14: P_(-1.35, **lo, e=(-.05, .03), hl=(-.45, -.55, .10), hr=(.45, -.55, .10)), 17: P_(-1.55, q=.84, **lo, e=(-.03, .02), o=.5), 20: P_(.35, q=1.18, r=(0, -8, 4), hl=(-.95, -.25, .55), hr=(1.02, -.25, .55), o=1.35, flz=.75, frz=.75, fp=25), 24: P_(-.12, q=.88, r=(0, 4, 4), hl=(-.85, -.3, .30), hr=(.92, -.3, .30), o=1.3), 30: P_(0, r=(0, 0, 2), hl=(-.80, -.35, .35), hr=(.86, -.35, .35), o=1.3)}
    return 30, K_, lambda f: None
def swap():
    K_ = {}; bs = [prop(f"cart{i}", LIM2 if i == 0 else GREY2, .30) for i in range(3)]
    for f in range(0, 37, 3): u = f / 6. * math.pi; K_[f] = P_(.05 * abs(math.sin(u)), q=1 + .03 * math.cos(2 * u), r=(3 * math.sin(u / 2), -6, -10), hl=(-.66, -.52, -.12 + .16 * math.sin(u)), hr=(.70, -.52, -.12 - .16 * math.sin(u)), e=(.03 * math.sin(u / 2), .05), o=1.1)
    def go(f):
        for i, b in enumerate(bs): ph = (f / 24. + i / 3.) % 1; u = (ph * 2) % 1; d = 1 if ph < .5 else -1; at(b, B((-.68 * d + 1.36 * d * u, -.62, .02 + 4.4 * (.95 if d > 0 else .72) * u * (1 - u))), (f * .35 + i, f * .22, i))
    return 36, K_, go
def bend():
    n, m = 40, 10; me = bpy.data.meshes.new("arrow"); fs = [(i * m + j, i * m + (j + 1) % m, (i + 1) * m + (j + 1) % m, (i + 1) * m + j) for i in range(n - 1) for j in range(m)] + [tuple(range(m))[::-1], tuple(range((n - 1) * m, n * m))]; me.from_pydata([(0, 0, 0)] * (n * m), [], fs); me.materials.append(DARKP); me.materials.append(LIM2); ar = bpy.data.objects.new("arrow", me); sc.collection.objects.link(ar); props.append(ar); [setattr(p, "use_smooth", True) for p in me.polygons]
    tug = [0, 5, 8, 13, 16, 21, 24]; wid = [.52, .50, .74, .66, .92, .80, 1.10]; K_ = {}
    for f, w_ in zip(tug, wid): hard = f in (8, 16, 24); K_[f] = P_(-.10 if hard else 0, q=.93 if hard else 1.04, r=(0, 6 if hard else -2, -8), hl=(-w_, -.62, .02), hr=(w_ + .05, -.62, .02), o=.35 if hard else .9, an=.8 if hard else .3, fl=(-.62, 0), fr=(.62, 0))
    K_[28] = P_(.10, q=1.06, r=(0, -6, -8), hl=(-1.08, -.60, .30), hr=(1.12, -.60, .30), o=1.25, fl=(-.62, 0), fr=(.62, 0)); K_[36] = P_(0, r=(0, -4, -8), hl=(-1.08, -.60, .26), hr=(1.12, -.60, .26), o=1.15, fl=(-.62, 0), fr=(.62, 0))
    def go(f):
        a, b = hand("l", 0), hand("r", 0); ax = b - a; L_ = ax.length; u = ax / L_; a, b = a - u * .38, b + u * .55; amp = np_interp(f, [0, 5, 8, 13, 16, 21, 24], [.34, .34, .20, .22, .10, .11, 0]); vs = []
        for i in range(n):
            t = i / (n - 1); c = a.lerp(b, t) + Vector((0, -.05, amp * math.sin(t * 5 * math.pi) * math.sin(t * math.pi) ** .5)); r_ = .055 if t < .86 else (.20 if i == int(.86 * (n - 1)) + 1 else .20 * (1 - t) / .14 + .002); vs += [c + Vector((0, r_ * math.cos(q), r_ * math.sin(q))) for q in (2 * math.pi * j / m for j in range(m))]
        [setattr(v, "co", p) for v, p in zip(me.vertices, vs)]; [setattr(p, "material_index", int(f >= 24)) for p in me.polygons]; me.update()
    return 36, K_, go
def np_interp(x, xs, ys):
    for i in range(len(xs) - 1):
        if x <= xs[i + 1]: t = max(0, (x - xs[i]) / (xs[i + 1] - xs[i])); return ys[i] + (ys[i + 1] - ys[i]) * t
    return ys[-1]
def sleep():
    sit = lambda roll, pit, o, z=0, e=(0, 0), q=1.: P_(-.98 + z, q=q, r=(roll, pit, -14), hl=(-.78, -.15, -.52), hr=(.84, -.15, -.52), o=o, e=e, fl=(-.45, -1.05), fr=(.55, -1.05), flz=.27, frz=.27, fp=-28, pl=(-1, .3, .2), pr=(1, .3, .2))
    return 48, {0: sit(-2, 2, .7), 8: sit(-6, 10, .35, -.02), 17: sit(-15, 20, .13, -.05, q=.97), 23: sit(-17, 22, .13, -.05, q=.96), 25: sit(4, -8, 1.35, .10, q=1.08), 28: sit(0, 0, 1.2, 0), 32: sit(-2, 3, .8, 0), 40: sit(-14, 18, .13, -.05, q=.97), 47: sit(-18, 23, .13, -.06, q=.955)}, lambda f: None
def push():  # walks on the spot leaning into something heavy, the page moves with him
    K_ = {}
    for f in range(0, 40, 3): u = f / 6. * math.pi; a = math.sin(u); K_[f] = P_(-.10 + .05 * abs(a), x=.0, q=.97 + .03 * abs(a), r=(17, 0, 58), hl=(-.30, -.98, .06), hr=(.36, -.98, .06), o=.45, an=.5, fl=(-.35 + .42 * a, .25), fr=(-.35 - .42 * a, -.25), flz=.25 + .22 * max(0, math.cos(u)), frz=.25 + .22 * max(0, -math.cos(u)), pl=(-.4, .2, -1), pr=(.4, .2, -1))
    return 36, K_, lambda f: None
def nod():
    hips_ = dict(hl=(-.56, -.20, -.62), hr=(.62, -.20, -.62), pl=(-1, 0, .3), pr=(1, 0, .3)); K_ = {0: P_(0, e=(-.05, .03), **hips_), 8: P_(0, e=(-.05, .03), **hips_), 11: P_(-.03, r=(0, 13, -16), o=.7, e=(-.04, 0), **hips_), 14: P_(0, r=(0, -3, -16), e=(-.05, .03), **hips_), 17: P_(-.03, r=(0, 13, -16), o=.7, e=(-.04, 0), **hips_), 20: P_(0, r=(0, -3, -16), e=(-.05, .03), **hips_), 27: P_(-.16, q=.88, r=(0, 6, 0), hl=(-.62, -.45, -.30), hr=(.66, -.5, -.45), o=.8), 31: P_(.30, q=1.13, r=(-4, -9, 6), hl=(-.70, -.4, -.10), hr=(.86, -.40, .78), o=1.25, flz=.55, frz=.55, fp=20, pr=(1, .3, -.3)), 35: P_(-.06, q=.93, r=(-3, 0, 6), hl=(-.66, -.4, -.25), hr=(.84, -.42, .62), o=1.1), 40: P_(0, r=(-3, -4, 6), hl=(-.66, -.4, -.25), hr=(.86, -.42, .68), o=1.1), 48: P_(0, r=(-3, -4, 6), hl=(-.66, -.4, -.25), hr=(.86, -.42, .66), o=1.1)}
    return 48, K_, lambda f: None
def topk():
    src_ = [Vector((x, -1.15, .16)) for x in (.75, 1.12)]; heap = [(1.75, .35, .16, .2), (2.10, .45, .16, .7), (1.92, .55, .46, .4)]; hp = [prop(f"heap{i}", GREY2) for i in range(3)]; [at(o_, Vector(h_[:3]), (0, 0, h_[3])) for o_, h_ in zip(hp, heap)]; g1, g2 = prop("dull1", GREY2), prop("dull2", GREY2); lm = prop("bright", LIM2, .32); L0 = Vector((-1.25, -1.05, .17))
    base = dict(hl=(-.60, -.35, -.45)); look_ = lambda o, e, an=0: P_(0, r=(0, 2, 4), hr=(.42, -.92, .10), o=o, e=e, an=an, **base); toss = lambda: P_(.04, q=1.05, r=(0, -7, 14), hr=(1.02, .15, .62), o=.9, e=(-.03, .02), pr=(1, .2, -.2), **base); pick = lambda p: P_(-.42, q=.93, r=(5, 20, 8), hr=tuple(p + Vector((0, 0, .25))), o=.9, e=(.05, -.05), w=("hr",), **base)
    K_ = {0: pick(src_[0]), 3: pick(src_[0]), 9: look_(.8, (.03, -.02)), 14: look_(.32, (.03, -.02), .6), 18: toss(), 22: toss(), 26: pick(src_[1]), 28: pick(src_[1]), 33: look_(.30, (.03, -.02), .6), 36: look_(.30, (.03, -.02), .6), 39: toss(), 42: toss(), 47: P_(-.44, q=.92, r=(-6, 20, -14), hl=tuple(L0 + Vector((0, 0, .26))), hr=(.80, .05, -.20), w=("hl",), o=1.2, e=(-.05, -.05)), 49: P_(-.44, q=.92, r=(-6, 20, -14), hl=tuple(L0 + Vector((0, 0, .26))), hr=(.80, .05, -.20), w=("hl",), o=1.3, e=(-.05, -.05)), 55: P_(.26, q=1.12, r=(3, -11, -8), hl=(-.74, -.30, .98), hr=(.86, -.30, .10), o=1.35, e=(-.04, .06), flz=.52, frz=.52, fp=20, pl=(-1, .2, -.2)), 59: P_(-.05, q=.93, r=(2, -6, -8), hl=(-.74, -.30, .90), hr=(.80, -.30, -.10), o=1.25, e=(-.04, .05), pl=(-1, .2, -.2)), 64: P_(0, r=(2, -8, -8), hl=(-.74, -.30, .95), hr=(.78, -.30, -.15), o=1.2, e=(-.04, .06), pl=(-1, .2, -.2)), 72: P_(0, r=(2, -8, -8), hl=(-.74, -.30, .93), hr=(.78, -.30, -.15), o=1.2, e=(-.04, .06), pl=(-1, .2, -.2))}
    st_ = {}
    def go(f):
        for b, p0, f0, f1, end in ((g1, src_[0], 3, 18, Vector((1.55, .1, .46))), (g2, src_[1], 28, 39, Vector((2.28, .25, .46)))):
            hd = hand("r", 0) + Vector((0, -.05, .20))
            if f <= f0: at(b, p0)
            elif f <= f1: at(b, hd, (0, .15, .1)); st_[b.name] = hd.copy()
            else: t = min(1, (f - f1) / 8.); q = st_.get(b.name, hd).lerp(end, t); q.z += 2.2 * t * (1 - t); at(b, q, (t * 5, t * 3, .3))
        at(lm, L0 if f <= 49 else hand("l", 0) + Vector((0, -.05, .22)), (0, 0, .2 + (0 if f <= 49 else .02 * f)))
    return 72, K_, go
ALL = dict(read=read_, swap=swap, bend=bend, sleep=sleep, push=push, nod=nod, topk=topk); os.makedirs(HERE_ + "/s4/acts", exist_ok=True); r.resolution_x, r.resolution_y = 2048, 1152
for name in ACTS_WANTED:
    n_, K_, go = ALL[name](); K = {f + 20: v for f, v in K_.items()}
    for i, ob in enumerate(x for x in bpy.data.objects if x.type == "MESH"): ob.pass_index = i % 62 + 1
    for f in range(0, n_, 2):
        solve(f + 20); bpy.context.view_layer.update(); go(f); bpy.context.view_layer.update(); vl = sc.view_layers[0]; r.filepath = f"{HERE_}/s4/acts/{name}_{f:03d}.png"; bpy.ops.render.render(write_still=True)
        vl.material_override = pm; sc.view_settings.view_transform = "Raw"; keep = sc.eevee.taa_render_samples, r.filter_size; sc.eevee.taa_render_samples, r.filter_size = 1, 0; r.filepath = f"{HERE_}/s4/acts/{name}_{f:03d}_id.png"; bpy.ops.render.render(write_still=True); vl.material_override = None; sc.view_settings.view_transform = "Standard"; sc.eevee.taa_render_samples, r.filter_size = keep
    for o_ in props: bpy.data.objects.remove(o_, do_unlink=True)
    props.clear()
