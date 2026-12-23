"""One real-looking prop on a clear background, for things that fly or fall: --view kettle|pan|plant|apple|board|gift|clock|fan|bus|scope --out x.png [--w 800]"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.75, 0.82, 1, 1); bg.inputs[1].default_value = 0.35
N = {'kettle': 'vintage_electric_kettle', 'pan': 'brass_pan_01', 'plant': 'potted_plant_04', 'apple': 'food_apple_01', 'clock': 'alarm_clock_01'}
if VIEW in N: ph(N[VIEW], (0, 0, 0), 0.5)
elif VIEW == 'board':
    box(pbr('oak_veneer_01', 0.9, (0.95, 0.66, 0.4), rough=0.7), (-0.5, -0.03, 0), (0.5, 0.03, 0.42), 0.012)
    c = bpy.data.curves.new('t', 'FONT'); c.body = 'RULE 1:\nNO MAGIC'; c.size = 0.165; c.align_x = 'CENTER'; c.space_line = 0.95; c.extrude = 0.004; c.font = bpy.data.fonts.load(next(str(f) for f in (PH.parents[1] / 'public/fonts').rglob('LuckiestGuy*.ttf'))); o = bpy.data.objects.new('t', c); C.objects.link(o); o.location = (0, -0.032, 0.235); o.rotation_euler = (math.pi / 2, 0, 0); c.materials.append(flat('ink', (0.06, 0.02, 0.01), 0.7))
elif VIEW == 'scope':  # brass telescope looking at the camera, a little to the left
    br = flat('br', (0.85, 0.55, 0.16), 0.22, 1.0); lea = pbr('brown_leather', 0.4, (0.5, 0.22, 0.12)) if (PH / 'brown_leather').exists() else flat('lea', (0.16, 0.05, 0.03), 0.6, bump=0.4); gl = flat('gl', (0.02, 0.05, 0.12), 0.04, coat=1); H_ = math.pi / 2
    for y0, y1, r, m in ((-1.0, -0.35, 0.36, lea), (-0.35, 0.25, 0.29, lea), (0.25, 0.8, 0.22, lea)): cyl(m, (0, (y0 + y1) / 2, 0), r, y1 - y0, (H_, 0, 0), v=96); [cyl(br, (0, y, 0), r + 0.02, 0.07, (H_, 0, 0), v=96) for y in (y0, y1 - 0.03)]
    bpy.ops.mesh.primitive_torus_add(location=(0, -1.05, 0), rotation=(H_, 0, 0), major_radius=0.35, minor_radius=0.05, major_segments=96); bpy.context.object.data.materials.append(br); ball(gl, (0, -1.0, 0), 0.33, (1, 0.25, 1))
elif VIEW == 'fan': ph('ceiling_fan', (0, 0, 0), 0.2)
elif VIEW == 'bus':
    white = flat('wh', (0.82, 0.84, 0.86), 0.28, coat=1); blue = flat('bl', (0.02, 0.13, 0.5), 0.3, coat=1); gl = flat('gl', (0.02, 0.035, 0.05), 0.08, coat=1); bk = flat('bk', (0.015, 0.015, 0.018), 0.6); ch = flat('ch', (0.6, 0.6, 0.62), 0.2, 1.0); hl = flat('hl', (1, 0.92, 0.7), emit=6); am = flat('am', (1, 0.42, 0.03), emit=2.5)
    box(white, (-5.9, -1.27, 0.42), (5.9, 1.27, 3.05), 0.16, 6); box(blue, (-5.86, -1.285, 0.95), (5.86, 1.285, 1.28), 0.02); box(bk, (-5.7, -1.24, 0.28), (5.7, 1.24, 0.5), 0.02); box(white, (-4.6, -0.9, 3.0), (1.5, 0.9, 3.28), 0.08); box(gl, (-5.93, -1.12, 1.5), (-5.8, 1.12, 2.72), 0.03); box(bk, (-5.94, -0.95, 2.76), (-5.8, 0.95, 2.98), 0.02)
    for i in range(7): x = -4.35 + i * 1.42; box(gl, (x, -1.295, 1.5), (x + 1.3, 1.295, 2.55), 0.04)
    for x in (-5.62, 0.9): box(gl, (x, -1.3, 0.62), (x + 1.08, -1.24, 2.62), 0.03); box(ch, (x + 0.52, -1.31, 0.62), (x + 0.56, -1.29, 2.62), 0)
    for x in (-3.7, 3.4):
        for y in (-1.16, 1.16): cyl(bk, (x, y, 0.48), 0.48, 0.3, (math.pi / 2, 0, 0)); cyl(ch, (x, y - 0.01 if y < 0 else y + 0.01, 0.48), 0.25, 0.31, (math.pi / 2, 0, 0))
    for y in (-0.92, 0.92): cyl(hl, (-5.93, y, 0.85), 0.14, 0.06, (0, math.pi / 2, 0)); box(am, (-5.95, y - 0.1, 1.08), (-5.85, y + 0.1, 1.16), 0.01)
    box(bk, (-6.0, -1.2, 0.36), (-5.8, 1.2, 0.62), 0.04); box(am, (-5.955, -0.7, 2.81), (-5.93, 0.7, 2.92), 0)
elif VIEW == 'gift':
    r = flat('r', (0.6, 0.015, 0.03), 0.4, coat=0.3, bump=0.1); g = flat('g', (0.9, 0.6, 0.12), 0.25, 0.8); box(r, (-0.2, -0.2, 0), (0.2, 0.2, 0.3), 0.008); box(r, (-0.215, -0.215, 0.3), (0.215, 0.215, 0.37), 0.008); box(g, (-0.035, -0.22, 0), (0.035, 0.22, 0.375), 0.002); box(g, (-0.22, -0.035, 0), (0.22, 0.035, 0.375), 0.002)
    for s in (-1, 1): bpy.ops.mesh.primitive_torus_add(location=(s * 0.075, 0, 0.42), major_radius=0.065, minor_radius=0.02, rotation=(math.pi / 2, s * 0.5, 0)); bpy.context.object.data.materials.append(g); bpy.ops.object.shade_smooth()
bpy.context.view_layer.update(); P = [o.matrix_world @ Vector(c) for o in sc.objects if o.type in ('MESH', 'FONT') for c in o.bound_box]; lo, hi = [Vector([f(p[i] for p in P) for i in range(3)]) for f in (min, max)]; c = (lo + hi) / 2; R = (hi - lo).length / 2; print('SIZE', VIEW, [round(v, 3) for v in hi - lo], 'frame', round(2 * R, 3))
d = Vector({'board': (0, -1, 0.02), 'fan': (0.02, -0.02, -1), 'scope': (0.55, -1, 0.28), 'bus': (-0.62, -1, 0.1)}.get(VIEW, (0, -1, 0.45))).normalized(); cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); C.objects.link(co); sc.camera = co; co.location = c + d * R * 8; co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); cam.type = 'ORTHO'; cam.ortho_scale = 2 * R; cam.clip_start = 0.001
light('AREA', c + Vector((-3, -4, 5)) * R, 420 * R * R, (1, 0.9, 0.78), 2 * R, c); light('AREA', c + Vector((4, -1, 2)) * R, 160 * R * R, (0.7, 0.85, 1), 2 * R, c); light('AREA', c + Vector((1, 4, 3)) * R, 260 * R * R, (1, 0.95, 0.9), 2 * R, c)
sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'; r = sc.render; render(0.6)
