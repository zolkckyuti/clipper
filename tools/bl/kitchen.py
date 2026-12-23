"""Realistic kitchen with the drawn stickman in it (Blender Cycles, CC0 Poly Haven assets from tools/bl/ph.py).
/root/bl/bin/python tools/bl/kitchen.py --view wide|floor|ceiling|bite|eggs|counter|high|fridge|shade|hero|win|winop --pip DIR_OF_PNGS --out x.png [--w 1920 --spp 96 --ev 0.4] [--plate: background, camera and depth for src/stick4, OUT without extension]   (needs: pip install bpy)"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
# materials
TEAL = (0.012, 0.17, 0.165); teal = pbr('kitchen_wood', 0.9, TEAL, rough=0.62, nor=0.5, hue=(0.05, 0.3)); wall = pbr('painted_plaster_wall', 1.7, (0.15, 0.36, 0.46), nor=1.2); floor = pbr('floor_tiles_06', 1.5, (1.9, 1.62, 1.4), rough=0.42); oak = pbr('oak_veneer_01', 0.8, (0.9, 0.62, 0.38), rough=0.75)
splash = pbr('long_white_tiles', 0.95, (1.05, 1.08, 1.02), rough=0.5, rot=0); trim = flat('trim', (0.72, 0.62, 0.47), 0.4, bump=0.25); brass = flat('brass', (0.78, 0.5, 0.18), 0.24, 1.0, bump=0.1); chrome = flat('chrome', (0.8, 0.82, 0.84), 0.12, 1.0); red = flat('red', (0.5, 0.012, 0.012), 0.27, coat=0.8, bump=0.06); dark = flat('dark', (0.012, 0.012, 0.016), 0.4); steel = flat('steel', (0.55, 0.57, 0.6), 0.28, 1.0, bump=0.12)
# room
box(floor, (-3, -5.5, -0.1), (4, 0.1, 0), 0); wx0, wx1, wz0, wz1 = -0.98, 0.02, 1.2, 2.18
for lo, hi in (((-3, 0, 0), (wx0, 0.16, 2.9)), ((wx1, 0, 0), (4, 0.16, 2.9)), ((wx0, 0, 0), (wx1, 0.16, wz0)), ((wx0, 0, wz1), (wx1, 0.16, 2.9)), ((-3.1, -5.5, 0), (-2.75, 0.1, 2.9)), ((3.6, -5.5, 0), (3.8, 0.1, 2.9))): box(wall, lo, hi, 0)
box(flat('ceil', (0.5, 0.47, 0.42), 0.9), (-3, -5.5, 2.75), (4, 0.1, 2.9), 0); box(trim, (-2.75, -0.018, 0), (3.6, 0, 0.13)); box(trim, (-2.75, -0.03, 2.66), (3.6, 0, 2.75), 0.012); box(splash, (-1.5, -0.012, 0.9), (1.62, 0, 1.2), 0); box(splash, (wx1 + 0.05, -0.012, 1.2), (1.62, 0, 1.5), 0)
# window with a night street behind it
for lo, hi in (((wx0 - 0.07, -0.03, wz0 - 0.05), (wx0, 0.1, wz1 + 0.07)), ((wx1, -0.03, wz0 - 0.05), (wx1 + 0.07, 0.1, wz1 + 0.07)), ((wx0 - 0.07, -0.034, wz1), (wx1 + 0.07, 0.104, wz1 + 0.07)), ((wx0 - 0.1, -0.12, wz0 - 0.04), (wx1 + 0.1, 0.1, wz0)), (((wx0 + wx1) / 2 - 0.018, 0.03, 1.7 if VIEW == 'winop' else wz0), ((wx0 + wx1) / 2 + 0.018, 0.07, wz1)), ((wx0, 0.026, 1.68), (wx1, 0.074, 1.715)), ((wx0, 0.0, 1.66 if VIEW == 'winop' else wz0), (wx1, 0.03, 1.7 if VIEW == 'winop' else wz0 + 0.045))): box(trim, lo, hi, 0.005)
me = bpy.data.meshes.new('city'); me.from_pydata([(-5.5, 9, -1.6), (5.5, 9, -1.6), (5.5, 9, 7.4), (-5.5, 9, 7.4)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(); m, t, b = nodes('city')
for i, q in enumerate(((0.55, 0.15), (1, 0.15), (1, 0.97), (0.55, 0.97))): u.data[i].uv = q
im = t.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(str(PH.parents[1] / 'public/stick/plates/far.jpg')); mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; mx.inputs[7].default_value = (0.05, 0.08, 0.2, 1) if VIEW in ('widen', 'fridgen', 'ultra') else (1, 1, 1, 1); t.links.new(im.outputs[0], mx.inputs[6]); t.links.new(mx.outputs[2], b.inputs['Emission Color']); b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Emission Strength'].default_value = 0.8  # the Manhattan of the street plates (render street:far first)
me.materials.append(m); o = bpy.data.objects.new('city', me); o.visible_shadow = False; C.objects.link(o)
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
ph('electric_stove', (0.615, -0.31, 0), 0, 1.07); ph('pot_enamel_01', (0.52, -0.2, 0.93), 0.5); ph('brass_pan_01', (0.73, -0.42, 0.925), 2.4); ph('wooden_cutting_board', (-1.17, -0.33, 0.912), 0.25); ph('lemon', (-1.24, -0.33, 0.985), 0.3, 1.1); ph('food_apple_01', (-1.08, -0.3, 0.955), 0); ph('potted_plant_04', (-0.86, -0.16, 0.912), 1.0, 1.0); ph('potted_plant_04', (0.02, -0.17, 0.912), 2.4, 0.75); ph('jug_01', (-1.38, -0.2, 0.912), 0.7); ph('multi_cleaner_bottle', (-0.2, -0.12, 0.912), 0.4)
if VIEW != 'counter': ph('vintage_electric_kettle', (1.16, -0.3, 0.912), 0.6, 0.85); ph('wine_bottles_01', (1.36, -0.12, 0.912), 0, 0.9, lambda o: o.matrix_world.translation.x < 0.3)
box(steel, (-0.72, -0.53, 0.905), (-0.24, -0.13, 0.916), 0.01); box(flat('basin', (0.2, 0.21, 0.22), 0.25, 1.0), (-0.69, -0.5, 0.9), (-0.27, -0.17, 0.9175), 0.004); pipe(chrome, [(-0.48, -0.1, 0.91), (-0.48, -0.1, 1.2), (-0.48, -0.13, 1.27), (-0.48, -0.27, 1.27), (-0.48, -0.29, 1.17)], 0.012)
STORY = VIEW in ('bite', 'eggs', 'high', 'shade')
ph('wall_clock', (1.98, -0.01, 1.98), 0, 1.15); ph('potted_plant_02', (3.1, -0.45, 0), 0.6, 1.35); ph('metal_trash_can', (-1.62, -0.36, 0), 0, 0.01)
tx, ty = 2.0, -1.55; ph('dining_table', (tx, ty, 0), 0, 0.88); T = 0.765; 
if not STORY: ph('painted_wooden_chair_01', (tx - 0.35, ty + 0.75, 0), 0.15); ph('painted_wooden_chair_01', (tx + 0.5, ty + 0.72, 0), -0.2)
if VIEW != 'shade': ph('hanging_industrial_lamp', (tx - 0.1, ty, 2.74), 0, 0.85)
cx, cy = tx - 0.25, ty - 0.1
def dome():
    glass = flat('glass', (1, 1, 1), 0.0, trans=1.0); glass.node_tree.nodes['Principled BSDF'].inputs['IOR'].default_value = 1.12
    cyl(oak, (cx, cy, T + 0.012), 0.12, 0.024); bpy.ops.mesh.primitive_uv_sphere_add(radius=0.095, location=(cx, cy, T + 0.12), segments=48, ring_count=32); d = bpy.context.object; d.data.materials.append(glass); bpy.ops.object.shade_smooth()
    for v in d.data.vertices:
        if v.co.z < 0: v.co.z = -0.095; k = Vector((v.co.x, v.co.y)); k = k.normalized() * 0.095 if k.length > 1e-5 else k; v.co.x, v.co.y = k
    ball(brass, (cx, cy, T + 0.225), 0.012)
if not STORY and VIEW != 'hero': dome()
for s, col in () if STORY or VIEW == 'hero' else ((-1, (0.02, 0.6, 0.42)), (1, (0.92, 0.86, 0.75))): m = flat('cap', col, 0.12, coat=1, emit=0.25); a = Vector((s * 0.016, 0, s * 0.006)); p = Vector((cx, cy - 0.01, T + 0.085)); o = cyl(m, p + a, 0.017, 0.034, (0, math.pi / 2 - 0.36, 0)); ball(m, p + a * 2, 0.017)
# light: warm pendant, cool moon through the window, soft fill
NIGHT = VIEW in ('widen', 'fridgen', 'ultra')
if NIGHT: light('SPOT', (tx - 0.1, ty, 1.62), 60, (1, 0.6, 0.28), 0.06, (tx - 0.1, ty, 0), spot_size=2.5, spot_blend=0.6); light('SUN', (-1.3, 6, 6.2), 5, (0.35, 0.52, 1.0), 0.012, (-0.1, -2.2, 0)); light('AREA', (0.6, -0.2, 1.5), 13, (1, 0.68, 0.36), 0.5, (0.6, -0.3, 0.9)); light('AREA', (-1.0, -4.6, 2.5), 48, (0.32, 0.46, 1.0), 1.6, (-0.4, -0.6, 0.7))
else: light('SPOT', (tx - 0.1, ty, 1.62), 230, (1, 0.62, 0.3), 0.06, (tx - 0.1, ty, 0), spot_size=2.5, spot_blend=0.6); light('SUN', (-1.3, 6, 6.2), 17, (0.4, 0.58, 1.0), 0.01, (-0.1, -2.2, 0)); light('AREA', (0.6, -0.2, 1.5), 13, (1, 0.72, 0.42), 0.5, (0.6, -0.3, 0.9)); light('AREA', (-1.0, -4.6, 2.5), 125, (1, 0.8, 0.6), 1.3, (-0.4, -0.6, 0.7)); light('AREA', (-2.5, -3.4, 2.3), 30, (0.45, 0.55, 1.0), 1.0, (-0.8, -0.8, 0.8))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; t = w.node_tree; e = t.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(str(PH / 'qwantani_moonrise_puresky/qwantani_moonrise_puresky.hdr')); bg = next(n for n in t.nodes if n.type == 'BACKGROUND'); t.links.new(e.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 0.6
V = {'counter': dict(p=(1.74, -0.86, 1.2), a=(0.05, -0.42, 1.1), lens=24, f=9, sub=(0.98, -0.42, 0.912)), 'win': dict(p=(-0.62, -2.0, 1.52), a=(-0.5, 0, 1.55), lens=26, f=9, sub=(-0.5, -0.4, 0.912)), 'widen': dict(p=(0.35, -4.35, 1.42), a=(0.12, -0.4, 1.02), lens=26, f=9, sub=(0, -1, 0)), 'fridgen': dict(p=(-0.75, -2.9, 1.25), a=(-1.75, -0.6, 1.08), lens=30, f=9, sub=(-1.4, -1.4, 0)), 'ultra': dict(p=(0.1, -3.6, 1.35), a=(0.1, 0, 1.33), lens=9.5, f=11, sub=(0, -1, 0)), 'hero': dict(p=(0.75, -3.7, 0.22), a=(0.35, -0.6, 1.3), lens=24, f=9, sub=(0.4, -1.6, 0)), 'high': dict(p=(0.35, -3.3, 2.6), a=(0.95, -1.5, 0.1), lens=22, f=9, sub=(0.9, -1.6, 0)), 'fridge': dict(p=(-0.75, -2.9, 1.25), a=(-1.75, -0.6, 1.08), lens=30, f=9, sub=(-1.4, -1.4, 0)),
     'shade': dict(p=(2.55, -3.3, 1.3), a=(2.4, 0, 1.45), lens=28, f=9, sub=(2.6, -0.9, 0)), 'wide': dict(p=(0.35, -4.35, 1.42), a=(0.12, -0.4, 1.02), lens=26, f=2.8, sub=(-0.62, -0.95, 0)), 'floor': dict(p=(-0.04, -2.09, 0.042), a=(-0.07, -1.0, 0.19), lens=22, f=9.0, sub=(-0.17, -1.78, 0)),
     'ceiling': dict(p=(0.45, -4.4, 0.95), a=(0.45, -0.4, 1.6), lens=24, f=4, sub=(0.35, -1.25, 2.75)), 'bite': dict(p=(1.98, -2.16, 0.815), a=(1.98, -0.9, 0.99), lens=22, f=13, sub=(1.83, -1.76, T)), 'eggs': dict(p=(2.0, -2.95, 1.42), a=(2.0, -1.0, 0.98), lens=30, f=8, sub=(2.0, -1.55, T))}['win' if VIEW == 'winop' else VIEW or 'wide']
def top(x, y):
    """height of the table cloth at this spot"""
    bpy.context.view_layer.update(); h = sc.ray_cast(bpy.context.evaluated_depsgraph_get(), (x, y, 1.0), (0, 0, -1)); return h[1].z if h[0] else T
PLATE = '--plate' in sys.argv
if PLATE: print('TABLE', top(1.83, -1.76))
elif VIEW == 'floor': card('scared', PB, V['sub'], 0.115, V['p']); card('ant', (-590, -700, 1160, 730), (0.06, -1.73, 0), 0.115, V['p'])
elif VIEW == 'ceiling': card('ceiling', PB, V['sub'], 1.62, V['p'], math.pi)
elif VIEW == 'bite': card('bite', PB, (2.1, -0.8, 0), 1.36, V['p']); card('spider', (-200, -230, 400, 240), (*V['sub'][:2], top(*V['sub'][:2]) + 0.001), 0.145, V['p'])
elif VIEW == 'eggs':
    card('eggs', PB, (2.0, -0.84, 0), 1.42, V['p'])
    for i in range(8): ex, ey = 1.7 + i * 0.1, -1.36 + 0.012 * math.sin(i * 2.4); o = ball(flat('egg', random.choice(((0.78, 0.5, 0.33), (0.86, 0.66, 0.5), (0.82, 0.57, 0.4))), 0.5, bump=0.05), (ex, ey, top(ex, ey) + 0.026), 0.027, (1, 1, 1.27)); o.rotation_euler = (math.pi / 2, 0, 0.5 * math.sin(i * 2.1))
    ph('brass_pan_01', (2.74, -1.42, top(2.74, -1.42)), 2.2); ph('jug_01', (1.36, -1.42, top(1.36, -1.42)), 0.4)
else: card('stand', PB, V['sub'], 1.72, V['p'])
if PLATE: plate(V, 1.1, OUT)
else: shoot(V); render(0.4)
