"""roku writes proofs on a laptop, two books are his desk.  blender -b -P s12/acts_lean.py -- typea typeo typet   every frame twice: as he is (s12/acts/<act>_###.png), and only what the screen lights (<act>_lit_###.png)"""
import os
__file__ = os.path.abspath(__file__); _q = open(os.path.dirname(__file__) + "/acts.py").read(); exec(_q[:_q.index("UPH = ")])
YAW = -58; c_, s_ = math.cos(math.radians(YAW)), math.sin(math.radians(YAW)); FR, SD = Vector((s_, -c_, 0)), Vector((c_, s_, 0))  # where he looks, and his left to right
DESK, FAR = .92, 1.42; LEA1, LEA2, PAGES_ = toon("lea1", (92, 60, 46)), toon("lea2", (70, 64, 78)), toon("pages", (214, 196, 160)); SHELL, KEYS = toon("shell", (128, 124, 134)), toon("keys", (52, 48, 56)); SCR = toon("scr", (60, 66, 70), glow=True)
def turned(o_, v, yaw, tilt=0.): o_.matrix_world = Matrix.Translation(v) @ Matrix.Rotation(math.radians(YAW + yaw), 4, "Z") @ Matrix.Rotation(math.radians(tilt), 4, "X"); return o_
def desk_():  # book, book, laptop. in his own directions: x to his right, -y is where he looks
    L = []
    for n, (z, h, w, d, y, m) in enumerate(((0, .47, 1.62, 1.10, 7, LEA1), (.47, .42, 1.50, 1.04, -6, LEA2))):
        p = FR * FAR + Vector((0, 0, z)); L += [turned(box(f"pg{n}", w - .10, d - .06, .06, h - .06, PAGES_), p, y), turned(box(f"lo{n}", w, d, 0, .07, m, bevel=.02), p, y), turned(box(f"up{n}", w, d, h - .07, h, m, bevel=.02), p, y), turned(box(f"sp{n}", .08, d, 0, h, m, bevel=.03), p + Matrix.Rotation(math.radians(YAW + y), 3, "Z") @ Vector((w / 2 - .04, 0, 0)), y)]
    p = FR * (FAR - .02) + Vector((0, 0, DESK - .03)); L += [turned(box("base", 1.06, .74, 0, .06, SHELL, bevel=.02), p, 0), turned(box("keyb", .92, .44, .06, .068, KEYS), p - FR * .10, 0)]
    q = p + FR * .37 + Vector((0, 0, .05)); L += [turned(box("lid", 1.06, .05, 0, .76, SHELL, bevel=.02), q, 0, 16), turned(box("scre", .96, .012, .05, .71, SCR), q - FR * .034, 0, 16)]
    return L
props.extend(desk_())
ld = bpy.data.lights.new("scrl", "AREA"); ld.energy, ld.size = 0, .8; ld.use_shadow = True; lo_ob = bpy.data.objects.new("scrl", ld); sc.collection.objects.link(lo_ob); v_ = FR * (FAR + .25) + Vector((0, 0, DESK + .40)); lo_ob.location = v_; lo_ob.rotation_euler = (-FR + Vector((0, 0, .30))).to_track_quat("-Z", "Y").to_euler()
LM = bpy.data.materials.new("litmask"); LM.use_nodes = True; n_, l_ = LM.node_tree.nodes, LM.node_tree.links; n_.clear(); a_, b__, c__, d_ = [n_.new("ShaderNode" + t) for t in ("OutputMaterial", "Emission", "ShaderToRGB", "BsdfDiffuse")]; d_.inputs[0].default_value = (1, 1, 1, 1); l_.new(d_.outputs[0], c__.inputs[0]); l_.new(c__.outputs[0], b__.inputs[0]); l_.new(b__.outputs[0], a_.inputs[0])
KB = lambda x, y=-.92, z=0.: (x, y, z)
def ty(j, o=1.1, e=(.0, -.05), pit=7, z=0., q=1., a=.08, h=-.52): return P_(z, q=q, r=(0, pit, YAW), o=o, e=e, hl=(-.24 - .05 * (j % 3 == 0), -.88, h + a * (j % 2)), hr=(.28 + .05 * (j % 4 == 1), -.88, h + a * ((j + 1) % 2)), **{k: tuple(v) for k, v in dict(fl=(-.24 * c_, -.24 * s_), fr=(.26 * c_, .26 * s_)).items()})
def typea(): return 24, {f: ty(f // 3, z=-.02 * (f // 3 % 2)) for f in range(0, 25, 3)}, rec("typea")
def typeo():  # red. what? ... ok
    n_ = lambda pit, o, e, z=0, q=1., h=.0: P_(z, q=q, r=(0, pit, YAW), o=o, e=e, hl=(-.56, -.60, h), hr=(.60, -.60, h), fl=(-.24 * c_, -.24 * s_), fr=(.26 * c_, .26 * s_)); return 16, {0: ty(0), 3: n_(-13, 1.8, (.0, .03), .08, 1.05, .16), 8: n_(-10, 1.7, (.0, .03), .02, 1., .10), 12: ty(1, .7, z=-.04), 16: ty(0)}, rec("typeo")
def typet(): return 24, {f: ty(f // 4, o=.42, e=(0, -.07), pit=13, z=-.10 - .02 * (f // 4 % 2), q=.95, a=.06, h=-.46) for f in range(0, 25, 4)}, rec("typet")
ALL = dict(typea=typea, typeo=typeo, typet=typet)
for name in sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else ACTS_WANTED:
    n0, K_, go = ALL[name](); K = {f + 20: v for f, v in K_.items()}; ONE = os.environ.get("ONLY")
    for i, ob in enumerate(x for x in bpy.data.objects if x.type == "MESH"): ob.pass_index = i % 62 + 1
    r.resolution_x, r.resolution_y = 2048, 1152
    for f in ([int(ONE)] if ONE else range(0, n0, 2)):
        solve(f + 20); bpy.context.view_layer.update(); go(f); vl = sc.view_layers[0]; b_p = f"{S9}/acts/{name}"; r.filepath = f"{b_p}_{f:03d}.png"; bpy.ops.render.render(write_still=True)
        sc.view_settings.view_transform = "Raw"; vl.material_override = LM; sun.energy, ld.energy = 0, 38; r.filepath = f"{b_p}_lit_{f:03d}.png"; bpy.ops.render.render(write_still=True); sun.energy, ld.energy = 3.2, 0
        vl.material_override = pm; keep = sc.eevee.taa_render_samples, r.filter_size; sc.eevee.taa_render_samples, r.filter_size = 1, 0; r.filepath = f"{b_p}_{f:03d}_id.png"; bpy.ops.render.render(write_still=True); vl.material_override = None; sc.view_settings.view_transform = "Standard"; sc.eevee.taa_render_samples, r.filter_size = keep
