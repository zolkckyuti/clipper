"""Bathroom with a full tub (script 003): --view bath | bathc (close, from the foot end)"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
tile = pbr('long_white_tiles', 1.4, (0.72, 0.9, 0.92)); floor = pbr('square_tiles_03', 1.2, (0.9, 0.88, 0.85)); wh = flat('wh', (0.9, 0.9, 0.88), 0.12, coat=1); brass = flat('br', (0.8, 0.55, 0.22), 0.22, 1.0); dark = flat('dk', (0.03, 0.03, 0.035), 0.5); sky = flat('sky', (0.65, 0.8, 1), emit=2.4); mat_ = pbr('terry_cloth', 0.4, (0.95, 0.75, 0.4)); tow = pbr('terry_cloth', 0.4, (0.15, 0.4, 0.55)); wood = pbr('oak_veneer_01', 0.9, (0.75, 0.5, 0.3)); pl = pbr('painted_plaster_wall', 2.2, (0.9, 0.86, 0.78))
box(floor, (-2.6, -4, -0.1), (2.6, 0.9, 0)); box(tile, (-2.6, 0.8, 0), (2.6, 1, 1.75), 0); box(wood, (-2.6, 0.77, 1.74), (2.6, 0.82, 1.79), 0.004); box(pl, (2.5, -4, 0), (2.6, 0.9, 3), 0); box(pl, (-2.6, -4, 0), (-2.5, 0.9, 3), 0); box(pl, (-2.6, -4, 2.9), (2.6, 0.9, 3), 0)
for a, b, z0, z1 in ((-2.6, 0.5, 1.79, 3), (1.7, 2.6, 1.79, 3), (0.5, 1.7, 2.7, 3)): box(pl, (a, 0.8, z0), (b, 1, z1), 0)
box(sky, (0.2, 1.3, 1.5), (2, 1.35, 3), 0); [box(wh, (x - 0.025, 0.79, 1.8), (x + 0.025, 0.9, 2.7), 0.004) for x in (0.52, 1.1, 1.68)]; [box(wh, (0.5, 0.79, z - 0.025), (1.7, 0.9, z + 0.025), 0.004) for z in (1.82, 2.26, 2.68)]
# tub: an oval shell with water
bpy.ops.mesh.primitive_uv_sphere_add(segments=96, ring_count=48, radius=1); o = bpy.context.object; o.scale = (0.98, 0.44, 0.62); o.location = (0, 0.1, 0.66); bpy.ops.object.transform_apply(location=True, scale=True)
import bmesh; bm = bmesh.new(); bm.from_mesh(o.data); bmesh.ops.delete(bm, geom=[v for v in bm.verts if v.co.z > 0.64], context='VERTS')
for v in bm.verts: v.co.z = max(v.co.z, 0.12)
bm.to_mesh(o.data); bm.free(); s = o.modifiers.new('s', 'SOLIDIFY'); s.thickness = 0.03; bpy.ops.object.shade_smooth(); o.data.materials.append(wh)
bpy.ops.mesh.primitive_torus_add(location=(0, 0.1, 0.645), major_radius=1, minor_radius=0.04, major_segments=128); t = bpy.context.object; t.scale = (0.98, 0.45, 0.8); t.data.materials.append(wh); bpy.ops.object.shade_smooth()
wa = flat('wa', (0.35, 0.72, 0.78), 0.04, coat=1); cyl(wa, (0, 0.1, 0.53), 1, 0.01, v=96).scale = (0.93, 0.4, 1); random.seed(3); fo = flat('fo', (0.92, 0.94, 0.95), 0.35, coat=0.4)
for _ in range(170): a, r = random.uniform(0, 6.28), random.uniform(0.55, 0.93) ; x, y = 0.93 * r * math.cos(a), 0.1 + 0.39 * r * math.sin(a); ball(fo, (x, y, 0.535), random.uniform(0.02, 0.06), (1, 1, 0.7)) if x > -0.35 or random.random() < 0.4 else None
[cyl(brass, (x, y, 0.07), 0.03, 0.14, r2=0.045) for x in (-0.6, 0.6) for y in (-0.15, 0.35)]
pipe(brass, [(0.86, 0.55, 0.0), (0.86, 0.55, 0.95), (0.86, 0.5, 1.02), (0.78, 0.3, 1.02), (0.74, 0.22, 0.98), (0.74, 0.22, 0.9)], 0.02); [cyl(brass, (0.86 + s * 0.09, 0.55, 0.9), 0.03, 0.03) for s in (-1, 1)]
box(mat_, (-0.7, -1.15, 0), (0.7, -0.5, 0.02), 0.01); ph('wooden_stool_01', (1.55, -0.1, 0), 0.3); ph('rubber_duck_toy', (0.52, 0.0, 0.54), 0.6, 0.55); ph('potted_plant_04', (2.05, 0.35, 0), 1, 2.0); ph('potted_plant_02', (-2.0, 0.3, 0), 0.5, 1.0)
pipe(brass, [(-1.9, 0.76, 1.35), (-1.1, 0.76, 1.35)], 0.012); box(tow, (-1.8, 0.72, 0.75), (-1.25, 0.755, 1.36), 0.012); cyl(dark, (-0.45, 0.76, 1.42), 0.09, 0.05, (math.pi / 2, 0, 0))
light('AREA', (1.1, 1.1, 2.4), 80, (0.8, 0.9, 1), 1.0, (0, -0.4, 0.4)); light('AREA', (-0.5, -2.6, 2.7), 85, (1, 0.86, 0.68), 1.8, (0, 0, 0.6))
wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; bg = next(n for n in wd.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.8, 0.85, 0.9, 1); bg.inputs[1].default_value = 0.3
V = {'bath': dict(p=(-0.15, -2.6, 1.35), a=(0, 0, 0.72), lens=27), 'bathc': dict(p=(0.75, -1.15, 1.3), a=(-0.5, 0.2, 0.72), lens=27)}[VIEW]; plate(dict(V, f=9, sub=(0, 0, 0.6)), 0.85, OUT)
