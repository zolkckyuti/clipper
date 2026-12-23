"""One real-looking prop on a clear background, for things that fly or fall: --view kettle|pan|plant|apple|board|gift --out x.png [--w 800]"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.75, 0.82, 1, 1); bg.inputs[1].default_value = 0.35
N = {'kettle': 'vintage_electric_kettle', 'pan': 'brass_pan_01', 'plant': 'potted_plant_04', 'apple': 'food_apple_01'}
if VIEW in N: ph(N[VIEW], (0, 0, 0), 0.5)
elif VIEW == 'board':
    box(pbr('oak_veneer_01', 0.9, (0.95, 0.66, 0.4), rough=0.7), (-0.5, -0.03, 0), (0.5, 0.03, 0.42), 0.012)
    c = bpy.data.curves.new('t', 'FONT'); c.body = 'RULE 1:\nNO MAGIC'; c.size = 0.165; c.align_x = 'CENTER'; c.space_line = 0.95; c.extrude = 0.004; c.font = bpy.data.fonts.load(next(str(f) for f in (PH.parents[1] / 'public/fonts').rglob('LuckiestGuy*.ttf'))); o = bpy.data.objects.new('t', c); C.objects.link(o); o.location = (0, -0.032, 0.235); o.rotation_euler = (math.pi / 2, 0, 0); c.materials.append(flat('ink', (0.06, 0.02, 0.01), 0.7))
elif VIEW == 'gift':
    r = flat('r', (0.6, 0.015, 0.03), 0.4, coat=0.3, bump=0.1); g = flat('g', (0.9, 0.6, 0.12), 0.25, 0.8); box(r, (-0.2, -0.2, 0), (0.2, 0.2, 0.3), 0.008); box(r, (-0.215, -0.215, 0.3), (0.215, 0.215, 0.37), 0.008); box(g, (-0.035, -0.22, 0), (0.035, 0.22, 0.375), 0.002); box(g, (-0.22, -0.035, 0), (0.22, 0.035, 0.375), 0.002)
    for s in (-1, 1): bpy.ops.mesh.primitive_torus_add(location=(s * 0.075, 0, 0.42), major_radius=0.065, minor_radius=0.02, rotation=(math.pi / 2, s * 0.5, 0)); bpy.context.object.data.materials.append(g); bpy.ops.object.shade_smooth()
bpy.context.view_layer.update(); P = [o.matrix_world @ Vector(c) for o in sc.objects if o.type in ('MESH', 'FONT') for c in o.bound_box]; lo, hi = [Vector([f(p[i] for p in P) for i in range(3)]) for f in (min, max)]; c = (lo + hi) / 2; R = (hi - lo).length / 2; print('SIZE', VIEW, [round(v, 3) for v in hi - lo], 'frame', round(2 * R, 3))
d = Vector((0, -1, 0.02 if VIEW == 'board' else 0.45)).normalized(); cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); C.objects.link(co); sc.camera = co; co.location = c + d * R * 8; co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); cam.type = 'ORTHO'; cam.ortho_scale = 2 * R; cam.clip_start = 0.001
light('AREA', c + Vector((-3, -4, 5)) * R, 420 * R * R, (1, 0.9, 0.78), 2 * R, c); light('AREA', c + Vector((4, -1, 2)) * R, 160 * R * R, (0.7, 0.85, 1), 2 * R, c); light('AREA', c + Vector((1, 4, 3)) * R, 260 * R * R, (1, 0.95, 0.9), 2 * R, c)
sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'; r = sc.render; render(0.6)
