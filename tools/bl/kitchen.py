"""Realistic 3D kitchen with the 2D stickman standing in it (Blender Cycles, CC0 Poly Haven assets).
/root/bl/bin/python tools/bl/kitchen.py --view wide|floor --pip DIR --out x.png [--w 1920 --spp 96]   (needs: pip install bpy; tools/bl/ph.py assets)"""
import bpy, math, sys, random
from pathlib import Path
from mathutils import Vector
arg = lambda n, d: type(d)(sys.argv[sys.argv.index('--' + n) + 1]) if '--' + n in sys.argv else d
VIEW, PIP, OUT, W, SPP = arg('view', 'wide'), Path(arg('pip', '.')), arg('out', '/tmp/k.png'), arg('w', 1920), arg('spp', 96)
PH = Path(__file__).resolve().parents[2] / 'footage/ph'; random.seed(4)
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
# materials
TEAL = (0.012, 0.17, 0.165); teal = pbr('kitchen_wood', 0.9, TEAL, rough=0.62, nor=0.5, hue=(0.05, 0.3)); wall = pbr('painted_plaster_wall', 1.7, (0.15, 0.36, 0.46), nor=1.2); floor = pbr('floor_tiles_06', 1.5, (1.9, 1.62, 1.4), rough=0.42); oak = pbr('oak_veneer_01', 0.8, (0.9, 0.62, 0.38), rough=0.75)
splash = pbr('long_white_tiles', 0.95, (1.05, 1.08, 1.02), rough=0.5, rot=0); trim = flat('trim', (0.72, 0.62, 0.47), 0.4, bump=0.25); brass = flat('brass', (0.78, 0.5, 0.18), 0.24, 1.0, bump=0.1); chrome = flat('chrome', (0.8, 0.82, 0.84), 0.12, 1.0); red = flat('red', (0.5, 0.012, 0.012), 0.27, coat=0.8, bump=0.06); dark = flat('dark', (0.012, 0.012, 0.016), 0.4); steel = flat('steel', (0.55, 0.57, 0.6), 0.28, 1.0, bump=0.12)
# room
box(floor, (-3, -5.5, -0.1), (4, 0.1, 0), 0); wx0, wx1, wz0, wz1 = -0.98, 0.02, 1.2, 2.18
for lo, hi in (((-3, 0, 0), (wx0, 0.16, 2.9)), ((wx1, 0, 0), (4, 0.16, 2.9)), ((wx0, 0, 0), (wx1, 0.16, wz0)), ((wx0, 0, wz1), (wx1, 0.16, 2.9)), ((-3.1, -5.5, 0), (-2.75, 0.1, 2.9)), ((3.6, -5.5, 0), (3.8, 0.1, 2.9))): box(wall, lo, hi, 0)
box(flat('ceil', (0.5, 0.47, 0.42), 0.9), (-3, -5.5, 2.75), (4, 0.1, 2.9), 0); box(trim, (-2.75, -0.018, 0), (3.6, 0, 0.13)); box(trim, (-2.75, -0.03, 2.66), (3.6, 0, 2.75), 0.012); box(splash, (-1.5, -0.012, 0.9), (1.62, 0, 1.2), 0); box(splash, (wx1 + 0.05, -0.012, 1.2), (1.62, 0, 1.5), 0)
# window with a night street behind it
for lo, hi in (((wx0 - 0.07, -0.03, wz0 - 0.05), (wx0, 0.1, wz1 + 0.07)), ((wx1, -0.03, wz0 - 0.05), (wx1 + 0.07, 0.1, wz1 + 0.07)), ((wx0 - 0.07, -0.03, wz1), (wx1 + 0.07, 0.1, wz1 + 0.07)), ((wx0 - 0.1, -0.12, wz0 - 0.04), (wx1 + 0.1, 0.1, wz0)), (((wx0 + wx1) / 2 - 0.018, 0.03, wz0), ((wx0 + wx1) / 2 + 0.018, 0.07, wz1)), ((wx0, 0.03, 1.68), (wx1, 0.07, 1.715))): box(trim, lo, hi, 0.005)
bld = flat('bld', (0.03, 0.03, 0.075), 0.9); win = flat('win', (1, 0.58, 0.2), emit=4)
for i in range(11):
    x = -7 + i * 1.25; h = random.uniform(1.6, 4.4); y = 9 + (i % 3); box(bld, (x, y, -2), (x + 1.1, y + 1, h), 0)
    for j in range(9):
        if random.random() < 0.5: box(win, (x + 0.16 + (j % 3) * 0.3, y - 0.02, h - 0.4 - (j // 3) * 0.45), (x + 0.3 + (j % 3) * 0.3, y, h - 0.18 - (j // 3) * 0.45), 0)
# base cabinets, upper cabinets
def door(x0, x1, z0, z1, y, left):
    f = 0.055; box(teal, (x0, y - 0.012, z0), (x1, y, z1), 0.002)
    for lo, hi in (((x0, z0), (x0 + f, z1)), ((x1 - f, z0), (x1, z1)), ((x0 + f, z0), (x1 - f, z0 + f)), ((x0 + f, z1 - f), (x1 - f, z1))): box(teal, (lo[0], y - 0.026, lo[1]), (hi[0], y - 0.01, hi[1]), 0.003)
    hx = x0 + 0.028 if left else x1 - 0.028; hz = z1 - 0.16 if y < -0.5 else z0 + 0.16; pipe(brass, [(hx, y - 0.024, hz - 0.055), (hx, y - 0.06, hz - 0.05), (hx, y - 0.06, hz + 0.05), (hx, y - 0.024, hz + 0.055)], 0.0065)
def base(x0, x1, n):
    box(teal, (x0, -0.58, 0.09), (x1, -0.01, 0.87), 0.003); box(dark, (x0, -0.52, 0), (x1, -0.01, 0.09), 0); box(oak, (x0 - 0.012, -0.64, 0.87), (x1 + 0.012, 0, 0.912), 0.008); w = (x1 - x0) / n
    for i in range(n):
        a, b = x0 + i * w + 0.006, x0 + (i + 1) * w - 0.006; door(a, b, 0.105, 0.68, -0.58, i % 2 == 1); box(teal, (a, -0.604, 0.695), (b, -0.58, 0.858), 0.004); c = (a + b) / 2; pipe(brass, [(c - 0.05, -0.602, 0.777), (c - 0.048, -0.635, 0.777), (c + 0.048, -0.635, 0.777), (c + 0.05, -0.602, 0.777)], 0.0065)
base(-1.5, 0.3, 4); base(0.93, 1.62, 2); box(teal, (0.1, -0.34, 1.52), (1.62, -0.01, 2.25), 0.003); box(trim, (0.07, -0.38, 2.25), (1.65, 0, 2.3), 0.01)
for i in range(4): door(0.106 + i * 0.379, 0.106 + (i + 1) * 0.379 - 0.008, 1.53, 2.24, -0.34, i % 2 == 1)
# retro fridge
fx = -2.13; box(red, (fx - 0.4, -0.66, 0.08), (fx + 0.4, -0.04, 1.8), 0.09, 10)
for z0, z1, hz in ((0.1, 1.24, (0.8, 1.13)), (1.265, 1.79, (1.33, 1.55))): box(red, (fx - 0.395, -0.75, z0), (fx + 0.395, -0.665, z1), 0.04, 8); pipe(chrome, [(fx + 0.31, -0.745, hz[0]), (fx + 0.31, -0.81, hz[0] + 0.02), (fx + 0.31, -0.81, hz[1] - 0.02), (fx + 0.31, -0.745, hz[1])], 0.014)
box(dark, (fx - 0.36, -0.62, 0), (fx + 0.36, -0.06, 0.09), 0); box(chrome, (fx - 0.12, -0.757, 1.64), (fx + 0.12, -0.748, 1.68), 0.004)
def text(s, p, size, m, font, rz=0.0):
    c = bpy.data.curves.new('t', 'FONT'); c.body = s; c.size = size; c.align_x = 'CENTER'; c.font = bpy.data.fonts.load(font); o = bpy.data.objects.new('t', c); C.objects.link(o); o.location = p; o.rotation_euler = (math.pi / 2, rz, 0); c.materials.append(m); return o
box(flat('note', (0.95, 0.72, 0.1), 0.85), (fx - 0.24, -0.757, 0.84), (fx + 0.02, -0.7545, 1.1), 0, rot=(0, 0.05, 0)); ball(flat('mag', (0.03, 0.2, 0.75), 0.2), (fx - 0.115, -0.762, 1.085), 0.014)
for i, s in enumerate(('TODAY IS THE', 'CLOSEST IT', 'WILL EVER BE')): 
    try: text(s, (fx - 0.11, -0.7595, 1.01 - i * 0.05), 0.034, flat('ink', (0.03, 0.02, 0.09), 0.8), next(str(f) for f in (PH.parents[1] / 'public/fonts').rglob('LuckiestGuy*.ttf')), 0.05)
    except Exception as e: print('text', e)
# props
ph('electric_stove', (0.615, -0.31, 0), 0, 1.07); ph('pot_enamel_01', (0.52, -0.2, 0.93), 0.5); ph('brass_pan_01', (0.73, -0.42, 0.925), 2.4); ph('vintage_electric_kettle', (1.16, -0.3, 0.912), 0.6, 0.85); ph('wooden_cutting_board', (-1.17, -0.33, 0.912), 0.25); ph('lemon', (-1.24, -0.33, 0.985), 0.3, 1.1); ph('food_apple_01', (-1.08, -0.3, 0.955), 0); ph('potted_plant_04', (-0.86, -0.16, 0.912), 1.0, 1.0); ph('potted_plant_04', (0.02, -0.17, 0.912), 2.4, 0.75); ph('wine_bottles_01', (1.36, -0.12, 0.912), 0, 0.9, lambda o: o.matrix_world.translation.x < 0.3); ph('jug_01', (-1.38, -0.2, 0.912), 0.7); ph('multi_cleaner_bottle', (-0.2, -0.12, 0.912), 0.4)
box(steel, (-0.72, -0.53, 0.905), (-0.24, -0.13, 0.916), 0.01); box(flat('basin', (0.2, 0.21, 0.22), 0.25, 1.0), (-0.69, -0.5, 0.9), (-0.27, -0.17, 0.9175), 0.004); pipe(chrome, [(-0.48, -0.1, 0.91), (-0.48, -0.1, 1.2), (-0.48, -0.13, 1.27), (-0.48, -0.27, 1.27), (-0.48, -0.29, 1.17)], 0.012)
ph('wall_clock', (1.98, -0.01, 1.98), 0, 1.15); ph('hanging_picture_frame_01', (2.72, -0.005, 1.62), 0, 0.9); ph('potted_plant_02', (3.1, -0.45, 0), 0.6, 1.35); ph('metal_trash_can', (-1.62, -0.36, 0), 0, 0.01)
tx, ty = 2.0, -1.55; ph('dining_table', (tx, ty, 0), 0, 0.88); T = 0.765; ph('painted_wooden_chair_01', (tx - 0.35, ty + 0.75, 0), 0.15); ph('painted_wooden_chair_01', (tx + 0.5, ty + 0.72, 0), -0.2); ph('hanging_industrial_lamp', (tx - 0.1, ty, 2.74), 0, 0.85)
glass = flat('glass', (1, 1, 1), 0.0, trans=1.0); glass.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.12
cx, cy = tx - 0.25, ty - 0.1; cyl(oak, (cx, cy, T + 0.012), 0.12, 0.024); bpy.ops.mesh.primitive_uv_sphere_add(radius=0.095, location=(cx, cy, T + 0.12), segments=48, ring_count=32); d = bpy.context.object; d.data.materials.append(glass); bpy.ops.object.shade_smooth()
for v in d.data.vertices:
    if v.co.z < 0: v.co.z = -0.095; k = Vector((v.co.x, v.co.y)); k = k.normalized() * 0.095 if k.length > 1e-5 else k; v.co.x, v.co.y = k
ball(brass, (cx, cy, T + 0.225), 0.012)
for s, col in ((-1, (0.02, 0.6, 0.42)), (1, (0.92, 0.86, 0.75))): m = flat('cap', col, 0.12, coat=1, emit=0.25); a = Vector((s * 0.016, 0, s * 0.006)); p = Vector((cx, cy - 0.01, T + 0.085)); o = cyl(m, p + a, 0.017, 0.034, (0, math.pi / 2 - 0.36, 0)); ball(m, p + a * 2, 0.017)
# characters: camera-facing cards with the drawing, lit by the room
def card(img, box_, p, h, cam):
    m, t, b = nodes(img); n = t.nodes.new('ShaderNodeTexImage'); n.image = bpy.data.images.load(str(PIP / (img + '.png'))); n.extension = 'CLIP'; bx, by, bw, bh = box_; u = h / 410; me = bpy.data.meshes.new(img); x0, x1, z0, z1 = bx * u, (bx + bw) * u, -(by + bh) * u, -by * u; me.from_pydata([(x0, 0, z0), (x1, 0, z0), (x1, 0, z1), (x0, 0, z1)], [], [(0, 1, 2, 3)]); uv = me.uv_layers.new()
    for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1))): uv.data[i].uv = q
    t.links.new(n.outputs[0], b.inputs['Base Color']); t.links.new(n.outputs[1], b.inputs['Alpha']); t.links.new(n.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 0.16; b.inputs['Roughness'].default_value = 0.85; b.inputs['Specular IOR Level'].default_value = 0.1
    o = bpy.data.objects.new(img, me); me.materials.append(m); C.objects.link(o); o.location = p; d = Vector(cam) - Vector(p); o.rotation_euler = (0, 0, math.atan2(d.y, d.x) + math.pi / 2); return o
# light: warm pendant, cool moon through the window, soft fill
def light(kind, p, e, col, size=0.1, aim=None, **k):
    l = bpy.data.lights.new(kind, kind); l.energy = e; l.color = col; o = bpy.data.objects.new(kind, l); C.objects.link(o); o.location = p
    if kind == 'AREA': l.size = size
    elif kind == 'SUN': l.angle = size
    else: l.shadow_soft_size = size
    for a, b in k.items(): setattr(l, a, b)
    if aim: o.rotation_euler = (Vector(aim) - Vector(p)).to_track_quat('-Z', 'Y').to_euler()
    return o
light('SPOT', (tx - 0.1, ty, 1.62), 230, (1, 0.62, 0.3), 0.06, (tx - 0.1, ty, 0), spot_size=2.5, spot_blend=0.6); light('SUN', (-1.3, 6, 6.2), 17, (0.4, 0.58, 1.0), 0.01, (-0.1, -2.2, 0)); light('AREA', (0.6, -0.2, 1.5), 13, (1, 0.72, 0.42), 0.5, (0.6, -0.3, 0.9)); light('AREA', (-1.0, -4.6, 2.5), 125, (1, 0.8, 0.6), 1.3, (-0.4, -0.6, 0.7)); light('AREA', (-2.5, -3.4, 2.3), 30, (0.45, 0.55, 1.0), 1.0, (-0.8, -0.8, 0.8))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; t = w.node_tree; e = t.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(str(PH / 'qwantani_moonrise_puresky/qwantani_moonrise_puresky.hdr')); bg = next(n for n in t.nodes if n.type == 'BACKGROUND'); t.links.new(e.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 0.6
V = {'wide': dict(p=(0.35, -4.35, 1.42), a=(0.12, -0.4, 1.02), lens=26, f=2.8, sub=(-0.62, -0.95, 0)), 'floor': dict(p=(-0.04, -2.09, 0.042), a=(-0.07, -1.0, 0.19), lens=22, f=9.0, sub=(-0.17, -1.78, 0))}[VIEW]
cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); C.objects.link(co); sc.camera = co; co.location = V['p']; co.rotation_euler = (Vector(V['a']) - Vector(V['p'])).to_track_quat('-Z', 'Y').to_euler(); cam.lens = V['lens']; cam.clip_start = 0.005; cam.dof.use_dof = True; cam.dof.aperture_fstop = V['f']; cam.dof.focus_distance = (Vector(V['sub']) - Vector(V['p'])).length
PB = (-190, -490, 380, 510)
if VIEW == 'wide': card('stand', PB, V['sub'], 1.72, V['p'])
else: card('scared', PB, V['sub'], 0.115, V['p']); card('ant', (-590, -700, 1160, 730), (0.06, -1.73, 0), 0.115, V['p'])
r = sc.render; r.engine = 'CYCLES'; cy_ = sc.cycles; cy_.device = 'CPU'; cy_.samples = SPP; cy_.use_adaptive_sampling = True; cy_.adaptive_threshold = 0.03; cy_.use_denoising = True; cy_.denoiser = 'OPENIMAGEDENOISE'; cy_.max_bounces = 7; cy_.diffuse_bounces = 4; cy_.glossy_bounces = 3; cy_.transparent_max_bounces = 12; cy_.caustics_reflective = cy_.caustics_refractive = False; cy_.sample_clamp_indirect = 6
r.resolution_x = W; r.resolution_y = W * 9 // 16; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Punchy'; sc.view_settings.exposure = arg('ev', 0.4); r.filepath = OUT; bpy.ops.render.render(write_still=True)
