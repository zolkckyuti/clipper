"""Een's bedroom: --view bed (morning) | bedn (night) | fan (looking up at the ceiling, the fan itself is a prop) | floorn (night, from the floor)
/root/bl/bin/python tools/bl/bedroom.py --view bed --plate --out public/stick/plates/bed   (render street:far first, the window shows it)"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
from mathutils import noise
NIGHT = VIEW in ('bedn', 'floorn', 'under'); wall = pbr('painted_plaster_wall', 1.7, (0.62, 0.36, 0.2), nor=1.0); floor = pbr('rectangular_parquet', 1.6, (0.9, 0.62, 0.42), rough=0.6); trim = flat('trim', (0.72, 0.62, 0.47), 0.4, bump=0.25); oak = pbr('oak_veneer_01', 0.9, (0.55, 0.3, 0.17), rough=0.7); linen = pbr('rough_linen', 0.5, (1.0, 0.95, 0.86)); wool = pbr('poly_wool_herringbone', 0.6, (0.05, 0.3, 0.36), nor=1.5, hue=(0.05, 0.6)); rug = pbr('poly_wool_herringbone', 0.9, (0.6, 0.08, 0.06), nor=2, hue=(0.05, 0.6))
X0, X1, Y0 = -2.6, 2.7, -5.2; wx0, wx1, wz0, wz1 = 1.12, 2.12, 0.95, 2.15
for lo, hi in (((X0, 0, 0), (wx0, 0.16, 2.8)), ((wx1, 0, 0), (X1, 0.16, 2.8)), ((wx0, 0, 0), (wx1, 0.16, wz0)), ((wx0, 0, wz1), (wx1, 0.16, 2.8)), ((X0 - 0.1, Y0, 0), (X0, 0.1, 2.8)), ((X1, Y0, 0), (X1 + 0.1, 0.1, 2.8))): box(wall, lo, hi, 0)
box(floor, (X0, Y0, -0.1), (X1, 0.1, 0), 0); box(flat('ceil', (0.6, 0.55, 0.48), 0.9), (X0, Y0, 2.7), (X1, 0.1, 2.85), 0); box(trim, (X0, -0.02, 0), (X1, 0, 0.13)); box(trim, (X0, -0.03, 2.61), (X1, 0, 2.7), 0.012)
for lo, hi in (((wx0 - 0.07, -0.03, wz0 - 0.05), (wx0, 0.1, wz1 + 0.07)), ((wx1, -0.03, wz0 - 0.05), (wx1 + 0.07, 0.1, wz1 + 0.07)), ((wx0 - 0.07, -0.034, wz1), (wx1 + 0.07, 0.104, wz1 + 0.07)), ((wx0 - 0.1, -0.12, wz0 - 0.04), (wx1 + 0.1, 0.1, wz0)), (((wx0 + wx1) / 2 - 0.018, 0.03, wz0), ((wx0 + wx1) / 2 + 0.018, 0.07, wz1)), ((wx0, 0.026, 1.53), (wx1, 0.074, 1.565))): box(trim, lo, hi, 0.005)
me = bpy.data.meshes.new('city'); me.from_pydata([(-3, 9, -1.6), (9, 9, -1.6), (9, 9, 8), (-3, 9, 8)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(); m, t, b = nodes('city')
for i, q in enumerate(((0.5, 0.1), (1, 0.1), (1, 0.97), (0.5, 0.97))): u.data[i].uv = q
im = t.nodes.new('ShaderNodeTexImage'); im.image = bpy.data.images.load(str(PH.parents[1] / 'public/stick/plates/far.jpg')); mx = t.nodes.new('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.blend_type = 'MULTIPLY'; mx.inputs[0].default_value = 1; mx.inputs[7].default_value = (0.03, 0.055, 0.14, 1) if NIGHT else (1, 1, 1, 1); t.links.new(im.outputs[0], mx.inputs[6]); t.links.new(mx.outputs[2], b.inputs['Emission Color']); b.inputs['Base Color'].default_value = (0, 0, 0, 1); b.inputs['Emission Strength'].default_value = 1.1
me.materials.append(m); o = bpy.data.objects.new('city', me); o.visible_shadow = False; C.objects.link(o)
def cloth(m, x0, x1, y0, y1, z, f, nx=90, ny=90, thick=0.02):
    """a soft sheet; f(u, v) = height added, u and v 0..1"""
    vs = [(x0 + (x1 - x0) * i / nx, y0 + (y1 - y0) * j / ny, z + f(i / nx, j / ny)) for j in range(ny + 1) for i in range(nx + 1)]; fs = [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]
    me = bpy.data.meshes.new('cloth'); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new('cloth', me); C.objects.link(o); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = thick; [setattr(p, 'use_smooth', True) for p in me.polygons]; return o
# bed, head against the back wall
N0 = set(C.objects)
bw = 0.8; box(oak, (-bw - 0.07, -0.09, 0), (bw + 0.07, -0.02, 1.12), 0.02); box(oak, (-bw - 0.05, -2.2, 0.16), (bw + 0.05, -0.05, 0.36), 0.015); box(oak, (-bw - 0.07, -2.26, 0), (bw + 0.07, -2.19, 0.62), 0.02); box(linen, (-bw, -2.18, 0.34), (bw, -0.1, 0.54), 0.05, 6)
def fold(u, v):
    x = abs(u - 0.5) * 2; drop = -0.34 * max(0, (x - 0.82) / 0.18) ** 1.6; body = 0.17 * math.exp(-((u - 0.5) / 0.2) ** 2) * (0.35 + 0.65 * v); n = 0.05 * noise.noise(Vector((u * 5, v * 6, 1))) + 0.022 * noise.noise(Vector((u * 13 + 3 * v, v * 9, 4))); return drop + body + n
cloth(wool, -bw - 0.12, bw + 0.12, -2.22, -0.78, 0.585, fold); cloth(linen, -bw - 0.1, bw + 0.1, -0.84, -0.62, 0.625, lambda u, v: fold(u, 1) + 0.03 * math.sin(v * 3.14) + 0.01)
for s in (-1, 1): o = ball(linen, (s * 0.38, -0.27, 0.66), 0.32, (1.0, 0.55, 0.34)); o.rotation_euler = (0.5, 0, 0)
if VIEW == 'under':  # the bed stands higher here, so that he fits under it
    bpy.context.view_layer.update()
    for o in [o for o in C.objects if o not in N0]: o.location.z += 0.34
    [box(oak, (-bw - 0.07, y0, 0), (bw + 0.07, y1, 0.36), 0.01) for y0, y1 in ((-0.09, -0.02), (-2.26, -2.19))]
box(rug, (-1.9, -3.6, 0), (1.9, -1.4, 0.018), 0.006)
ph('painted_wooden_nightstand', (-1.28, -0.32, 0), 0); ph('wooden_bookshelf_worn', (-2.18, -0.28, 0), 0); ph('potted_plant_02', (2.3, -0.5, 0), 0.6, 1.0)
bpy.context.view_layer.update()
def top(x, y): h = sc.ray_cast(bpy.context.evaluated_depsgraph_get(), (x, y, 1.4), (0, 0, -1)); return h[1].z if h[0] else 0.5
zt = top(-1.28, -0.32); ph('alarm_clock_01', (-1.16, -0.42, zt), 0.2, 1.3); ph('desk_lamp_arm_01', (-1.42, -0.26, zt), 0.5, 0.8)
if NIGHT: light('SUN', (4.6, 6, 5.2), 9, (0.35, 0.52, 1.0), 0.02, (0.2, -1.6, 0)); light('AREA', (0.4, -4.6, 2.4), 42, (0.3, 0.42, 1.0), 2.0, (0, -0.6, 0.7)); light('AREA', (1.62, -0.1, 1.55), 22, (0.35, 0.5, 1), 0.9, (0.2, -1.5, 0.5)); light('POINT', (-1.3, -0.5, zt + 0.35), 1.2, (1, 0.35, 0.15), 0.05)
else: light('SUN', (5.0, 5.4, 4.6), 14, (1, 0.8, 0.55), 0.01, (0.1, -1.9, 0)); light('AREA', (-0.6, -4.8, 2.5), 120, (1, 0.86, 0.7), 1.6, (0, -0.4, 0.8)); light('AREA', (1.62, -0.12, 1.55), 45, (0.8, 0.9, 1), 0.9, (-0.4, -1.8, 0.4))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.1, 0.16, 0.4, 1) if NIGHT else (0.8, 0.85, 1, 1); bg.inputs[1].default_value = 0.25 if NIGHT else 0.5
V = {'bed': dict(p=(0.25, -3.75, 1.3), a=(0.1, -0.5, 1.0), lens=28, f=9, sub=(0, -0.5, 0.6)), 'floorn': dict(p=(0.9, -3.4, 0.16), a=(-0.1, -1.4, 0.62), lens=22, f=9, sub=(0, -1.5, 0.4)), 'under': dict(p=(2.4, -1.55, 0.42), a=(0.0, -1.2, 0.42), lens=22, f=9, sub=(0.6, -1.3, 0.1)), 'fan': dict(p=(0.3, -3.2, 0.75), a=(0.1, -1.75, 2.45), lens=22, f=9, sub=(0.1, -1.8, 2.3))}['bed' if VIEW == 'bedn' else VIEW]
plate(V, 0.9 if NIGHT else 0.6, OUT)
