"""Shared Blender helpers for the realistic stickman sets: materials, shapes, CC0 props, drawn characters as cards, lights, camera, render."""
import bpy, math, sys, random
from pathlib import Path
from mathutils import Vector
arg = lambda n, d: type(d)(sys.argv[sys.argv.index('--' + n) + 1]) if '--' + n in sys.argv else d
VIEW, PIP, OUT, W, SPP = arg('view', ''), Path(arg('pip', '.')), arg('out', '/tmp/k.png'), arg('w', 1920), arg('spp', 96)
SQ = "--square" in sys.argv; PH = Path(__file__).resolve().parents[2] / 'footage/ph'; random.seed(4)
bpy.ops.wm.read_factory_settings(use_empty=True); sc = bpy.context.scene; C = sc.collection
def nodes(name):
    m = bpy.data.materials.new(name); m.use_nodes = True; t = m.node_tree; b = next(n for n in t.nodes if n.type == 'BSDF_PRINCIPLED'); return m, t, b
def flat(name, col, rough=0.45, metal=0.0, coat=0.0, emit=0.0, bump=0.0, trans=0.0):
    m, t, b = nodes(name); b.inputs['Base Color'].default_value = (*col, 1); b.inputs['Roughness'].default_value = rough; b.inputs['Metallic'].default_value = metal; b.inputs['Coat Weight'].default_value = coat; b.inputs['Coat Roughness'].default_value = 0.08; b.inputs['Transmission Weight'].default_value = trans
    if emit: b.inputs['Emission Color'].default_value = (*col, 1); b.inputs['Emission Strength'].default_value = emit
    if bump:
        n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 90; n.inputs['Detail'].default_value = 5; u = t.nodes.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = 0.002; g = t.nodes.new('ShaderNodeNewGeometry'); t.links.new(g.outputs['Position'], n.inputs['Vector']); t.links.new(n.outputs[0], u.inputs['Height']); t.links.new(u.outputs[0], b.inputs['Normal'])
        n2 = t.nodes.new('ShaderNodeTexNoise'); n2.inputs['Scale'].default_value = 7; n2.inputs['Detail'].default_value = 8; r = t.nodes.new('ShaderNodeMapRange'); r.inputs['To Min'].default_value = rough - 0.14; r.inputs['To Max'].default_value = rough + 0.18; t.links.new(g.outputs['Position'], n2.inputs['Vector']); t.links.new(n2.outputs[0], r.inputs[0]); t.links.new(r.outputs[0], b.inputs['Roughness'])
    return m
def pbr(tex, size, tint=None, amt=1.0, rot=0.0, rough=None, nor=1.0, hue=None):
    """world-space box mapping, size = metres per tile; tint multiplies (or replaces hue when hue is given)"""
    m, t, b = nodes(tex); g = t.nodes.new('ShaderNodeNewGeometry'); mp = t.nodes.new('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (1 / size,) * 3; mp.inputs['Rotation'].default_value = (0, 0, rot); t.links.new(g.outputs['Position'], mp.inputs[0])
    def im(k, nc):
        n = t.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(str(PH / tex / (k + '.jpg'))); n.projection = 'BOX'; n.projection_blend = 0.1; n.image.colorspace_settings.name = 'Non-Color' if nc else 'sRGB'; t.links.new(mp.outputs[0], n.inputs[0]); return n
    c = im('col', False); o = c.outputs[0]
    if hue: bw = t.nodes.new('ShaderNodeRGBToBW'); t.links.new(o, bw.inputs[0]); r = t.nodes.new('ShaderNodeMapRange'); r.inputs['From Min'].default_value, r.inputs['From Max'].default_value = hue; r.inputs['To Min'].default_value = 0.55; r.inputs['To Max'].default_value = 1.2; t.links.new(bw.outputs[0], r.inputs[0]); o = r.outputs[0]
    if tint: x = t.nodes.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = amt; t.links.new(o, x.inputs[6]); x.inputs[7].default_value = (*tint, 1); o = x.outputs[2]
    t.links.new(o, b.inputs['Base Color']); q = im('rough', True)
    if rough is None: t.links.new(q.outputs[0], b.inputs['Roughness'])
    else: r = t.nodes.new('ShaderNodeMath'); r.operation = 'MULTIPLY'; r.inputs[1].default_value = rough; t.links.new(q.outputs[0], r.inputs[0]); t.links.new(r.outputs[0], b.inputs['Roughness'])
    nm = t.nodes.new('ShaderNodeBump'); nm.inputs['Strength'].default_value = 0.35 * nor; nm.inputs['Distance'].default_value = 0.004; t.links.new(c.outputs[0], nm.inputs['Height']); t.links.new(nm.outputs[0], b.inputs['Normal']); return m
def box(m, lo, hi, bev=0.004, seg=3, rot=None):
    c = [(a + b) / 2 for a, b in zip(lo, hi)]; bpy.ops.mesh.primitive_cube_add(size=1, location=c); o = bpy.context.object; o.scale = [b - a for a, b in zip(lo, hi)]; bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if rot: o.rotation_euler = rot
    if bev: k = o.modifiers.new('b', 'BEVEL'); k.width = bev; k.segments = seg
    for p in o.data.polygons: p.use_smooth = bev > 0.01
    o.data.materials.append(m); return o
def cyl(m, p, r, h, rot=(0, 0, 0), r2=None, v=48):
    bpy.ops.mesh.primitive_cone_add(radius1=r, radius2=r if r2 is None else r2, depth=h, location=p, rotation=rot, vertices=v); o = bpy.context.object; o.data.materials.append(m); bpy.ops.object.shade_auto_smooth(); return o
def ball(m, p, r, sc=(1, 1, 1)): bpy.ops.mesh.primitive_uv_sphere_add(radius=r, location=p, segments=48, ring_count=32); o = bpy.context.object; o.scale = sc; bpy.ops.object.shade_smooth(); o.data.materials.append(m); return o
def pipe(m, pts, r):
    c = bpy.data.curves.new('p', 'CURVE'); c.dimensions = '3D'; c.bevel_depth = r; c.bevel_resolution = 6; s = c.splines.new('NURBS'); s.points.add(len(pts) - 1); s.use_endpoint_u = True; s.order_u = 3
    for q, p in zip(s.points, pts): q.co = (*p, 1)
    o = bpy.data.objects.new('p', c); C.objects.link(o); c.materials.append(m); return o
def ph(n, p, rz=0.0, s=1.0, keep=None):
    a = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=str(PH / n / (n + '.gltf'))); new = [o for o in bpy.data.objects if o not in a]; e = bpy.data.objects.new(n, None); C.objects.link(e)
    for o in new:
        if keep and o.type == 'MESH' and not keep(o): bpy.data.objects.remove(o); continue
        if o.parent is None: o.parent = e
    e.location = p; e.rotation_euler = (0, 0, rz); e.scale = (s,) * 3; return e
# characters: camera-facing cards with the drawing, lit by the room
def card(img, box_, p, h, cam=None, roll=0.0, emit=0.16):
    """cam = camera position to face (None: stay flat against a wall that faces -y); roll turns it in its own plane (pi = upside down)"""
    m, t, b = nodes(img); n = t.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(str(PIP / (img + '.png'))); n.extension = 'CLIP'; bx, by, bw, bh = box_; u = h / 410; me = bpy.data.meshes.new(img); x0, x1, z0, z1 = bx * u, (bx + bw) * u, -(by + bh) * u, -by * u; me.from_pydata([(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
    for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = q
    t.links.new(n.outputs[0], b.inputs['Base Color']); t.links.new(n.outputs[1], b.inputs['Alpha']); t.links.new(n.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = emit; b.inputs['Roughness'].default_value = 0.85; b.inputs['Specular IOR Level'].default_value = 0.1
    o = bpy.data.objects.new(img, me); me.materials.append(m); C.objects.link(o); o.location = p; d = Vector(cam) - Vector(p) if cam else Vector((0, -1, 0)); o.rotation_euler = (0, roll, math.atan2(d.y, d.x) + math.pi / 2); return o
def light(kind, p, e, col, size=0.1, aim=None, **k):
    l = bpy.data.lights.new(kind, kind); l.energy = e; l.color = col; o = bpy.data.objects.new(kind, l); C.objects.link(o); o.location = p
    if kind == 'AREA': l.size = size
    elif kind == 'SUN': l.angle = size
    else: l.shadow_soft_size = size
    for a, b in k.items(): setattr(l, a, b)
    if aim: o.rotation_euler = (Vector(aim) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    return o
PB = (-190, -490, 380, 510)  # svg box of an Een/Pip drawing
def shoot(V):
    cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); C.objects.link(co); sc.camera = co; co.location = V['p']; co.rotation_euler = (Vector(V['a']) - Vector(V['p'])).to_track_quat('-Z', 'Y').to_euler(); cam.lens = V['lens']; cam.clip_start = 0.005; cam.dof.use_dof = True; cam.dof.aperture_fstop = V['f']; cam.dof.focus_distance = (Vector(V['sub']) - Vector(V['p'])).length
def render(ev):
    r = sc.render; r.engine = 'CYCLES'; cy_ = sc.cycles; cy_.device = 'CPU'; cy_.samples = SPP; cy_.use_adaptive_sampling = True; cy_.adaptive_threshold = 0.03; cy_.use_denoising = True; cy_.denoiser = 'OPENIMAGEDENOISE'; cy_.max_bounces = 7; cy_.diffuse_bounces = 4; cy_.glossy_bounces = 3; cy_.transparent_max_bounces = 12; cy_.caustics_reflective = cy_.caustics_refractive = False; cy_.sample_clamp_indirect = 6
    r.resolution_x = W; r.resolution_y = W if SQ else W * 9 // 16; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'; sc.view_settings.exposure = arg('ev', ev); r.filepath = OUT; bpy.ops.render.render(write_still=True)

def plate(V, ev, out, spare=0.84):
    """background without characters, a little wider than the shot, plus camera and depth, for src/stick4 (the camera then moves in three.js)
    writes out.jpg, out.json {m: camera matrix (row major), tx, ty: tangent of half the view, w, h: depth grid} and out.bin (float32 depth)"""
    import json, time, numpy as np; t0 = time.time()
    shoot(dict(V, lens=V['lens'] * spare)); cam = sc.camera; cam.data.dof.use_dof = False; bpy.context.view_layer.update()
    tx = 18 / (V['lens'] * spare); ty = tx * 9 / 16; w, h = 1600, 900; m = cam.matrix_world; o = m.translation; R = m.to_3x3(); dg = bpy.context.evaluated_depsgraph_get(); d = np.full((h, w), 900.0, np.float32)
    from mathutils.bvhtree import BVHTree
    vs, fs = [], []  # one search tree for the whole scene
    for i in dg.object_instances:
        if i.object.type not in ('MESH', 'CURVE', 'FONT') or not i.object.visible_camera: continue
        me = i.object.to_mesh(); n = len(vs); mw = i.matrix_world.copy(); vs.extend(mw @ q.co for q in me.vertices); fs.extend(tuple(n + k for k in f.vertices) for f in me.polygons); i.object.to_mesh_clear()
    tree = BVHTree.FromPolygons(vs, fs)
    for j in range(h):
        v = (1 - 2 * j / (h - 1)) * ty
        for i in range(w):
            r_ = R @ Vector(((2 * i / (w - 1) - 1) * tx, v, -1)); L = r_.length; hit = tree.ray_cast(o, r_ / L)[3]
            if hit is not None: d[j, i] = min(880.0, hit / L)
    print('DEPTH', round(time.time() - t0, 1), 's'); d.tofile(out + '.bin'); json.dump(dict(m=[list(q) for q in m], tx=tx, ty=ty, spare=spare, w=w, h=h), open(out + '.json', 'w')); sys.stdout.flush()
    if '--depth' in sys.argv: return  # picture is there already
    global OUT; OUT = out + '.png'; render(ev); im = bpy.data.images.load(out + '.png'); im.file_format = 'JPEG'; sc.render.image_settings.file_format = 'JPEG'; sc.render.image_settings.quality = 94; sc.view_settings.view_transform = 'Standard'; sc.view_settings.look = 'None'; sc.view_settings.exposure = 0; im.save_render(out + '.jpg', scene=sc)
