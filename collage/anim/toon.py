"""shared look for him and the props: same toon shader, light and part map as roku.py.
units are metres, z up, characters face -y. render(path) writes path.png and path_id.png, ./ink turns the pair into the drawn frame.
part map: red = pass_index (1..250, same number = no ink line between them), green/blue = facing"""
import bpy, math
from mathutils import Vector

def _math(n, l, op, a, b=None, c=None):
    m = n.new("ShaderNodeMath"); m.operation = op
    for i, v in enumerate((a, b, c)):
        if v is None: continue
        if isinstance(v, (int, float)): m.inputs[i].default_value = v
        else: l.new(v, m.inputs[i])
    return m.outputs[0]

def toon(name, color=None, tex=None, glow=False, lo=.42, hi=.78, dots=.035):
    """color = sRGB 0..255, tex = image path (uses the active uv map), glow = unlit. lo / hi = where shadow ends and highlight starts"""
    m = bpy.data.materials.new(name); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    out, em = n.new("ShaderNodeOutputMaterial"), n.new("ShaderNodeEmission"); l.new(em.outputs[0], out.inputs[0])
    if tex: t = n.new("ShaderNodeTexImage"); t.image = bpy.data.images.load(tex, check_existing=True); t.extension = "EXTEND"; base = t.outputs[0]
    else: c = n.new("ShaderNodeRGB"); c.outputs[0].default_value = (*[(v / 255) ** 2.2 for v in color], 1); base = c.outputs[0]
    if glow: l.new(base, em.inputs[0]); return m
    d, s, bw = n.new("ShaderNodeBsdfDiffuse"), n.new("ShaderNodeShaderToRGB"), n.new("ShaderNodeRGBToBW"); l.new(d.outputs[0], s.inputs[0]); l.new(s.outputs[0], bw.inputs[0])
    co, sep = n.new("ShaderNodeTexCoord"), n.new("ShaderNodeSeparateXYZ"); l.new(co.outputs["Window"], sep.inputs[0])
    w = [_math(n, l, "SINE", _math(n, l, "MULTIPLY", sep.outputs[i], math.pi * k / 4)) for i, k in enumerate((2048, 1152))]
    v = _math(n, l, "MULTIPLY_ADD", _math(n, l, "MULTIPLY", *w), dots, bw.outputs[0])
    r = n.new("ShaderNodeValToRGB"); r.color_ramp.interpolation = "CONSTANT"; e = r.color_ramp.elements
    e[0].position, e[0].color = 0, (.30, .27, .38, 1); e[1].position, e[1].color = lo, (.86, .84, .88, 1); h = e.new(hi); h.color = (1.18, 1.12, 1.08, 1); l.new(v, r.inputs[0])
    mx = n.new("ShaderNodeMix"); mx.data_type = "RGBA"; mx.blend_type = "MULTIPLY"; mx.inputs[0].default_value = 1
    l.new(base, mx.inputs[6]); l.new(r.outputs[0], mx.inputs[7]); l.new(mx.outputs[2], em.inputs[0]); return m

def _partmap():
    m = bpy.data.materials.new("partmap"); m.use_nodes = True; n, l = m.node_tree.nodes, m.node_tree.links; n.clear()
    o, e, oi, ge, sx, cb, vt = [n.new("ShaderNode" + t) for t in ("OutputMaterial", "Emission", "ObjectInfo", "NewGeometry", "SeparateXYZ", "CombineColor", "VectorTransform")]
    vt.vector_type, vt.convert_from, vt.convert_to = "NORMAL", "WORLD", "CAMERA"; l.new(ge.outputs["Normal"], vt.inputs[0]); l.new(vt.outputs[0], sx.inputs[0])
    l.new(_math(n, l, "DIVIDE", oi.outputs["Object Index"], 255), cb.inputs[0])
    for i in (0, 1): l.new(_math(n, l, "MULTIPLY_ADD", sx.outputs[i], .5, .5), cb.inputs[i + 1])
    l.new(cb.outputs[0], e.inputs[0]); l.new(e.outputs[0], o.inputs[0]); return m

def stage(w=2048, h=1152):
    """call once after emptying the file: key light + camera + render settings"""
    sc = bpy.context.scene; r = sc.render; r.engine = "BLENDER_EEVEE"; r.resolution_x, r.resolution_y, r.film_transparent = w, h, True
    r.image_settings.file_format, r.image_settings.color_mode, r.dither_intensity = "PNG", "RGBA", 0; sc.view_settings.view_transform = "Standard"
    sun = bpy.data.lights.new("key", "SUN"); sun.energy, sun.use_shadow = 3.2, False; so = bpy.data.objects.new("key", sun); sc.collection.objects.link(so); so.rotation_euler = (math.radians(48), 0, math.radians(-32))
    cam = bpy.data.cameras.new("cam"); co = bpy.data.objects.new("cam", cam); sc.collection.objects.link(co); sc.camera = co

def look(eye, at, lens=50, ortho=None):
    """ortho = frame width in metres, for checking against the drawn sheets"""
    c = bpy.context.scene.camera; c.location = eye; c.rotation_euler = (Vector(at) - Vector(eye)).to_track_quat("-Z", "Y").to_euler()
    c.data.type = "ORTHO" if ortho else "PERSP"; c.data.lens = lens
    if ortho: c.data.ortho_scale = ortho

def render(path):
    sc = bpy.context.scene; r, vl = sc.render, sc.view_layers[0]; sc.eevee.taa_render_samples, r.filter_size = 24, 1.5
    r.filepath = path + ".png"; bpy.ops.render.render(write_still=True)
    vl.material_override = bpy.data.materials.get("partmap") or _partmap(); sc.view_settings.view_transform = "Raw"; sc.eevee.taa_render_samples, r.filter_size = 1, 0
    r.filepath = path + "_id.png"; bpy.ops.render.render(write_still=True); vl.material_override = None; sc.view_settings.view_transform = "Standard"
