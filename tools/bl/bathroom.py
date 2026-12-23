"""Een's bathroom at night: --view mirror (sink and mirror; the mirror is a real opening with a mirrored room behind it, so a drawn reflection can stand in it) | mirc (close)
/root/bl/bin/python tools/bl/bathroom.py --view mirror --plate --out public/stick/plates/mirror"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
tile = pbr('square_tiles_03', 1.1, (0.62, 0.86, 0.82)); wall = pbr('painted_plaster_wall', 1.7, (0.75, 0.42, 0.36)); floor = pbr('floor_tiles_08', 1.4); white = flat('porc', (0.86, 0.86, 0.84), 0.12, coat=1); chrome = flat('chrome', (0.75, 0.76, 0.78), 0.12, 1.0); gold = flat('gold', (0.75, 0.5, 0.2), 0.3, 1.0); wood = pbr('oak_veneer_01', 0.9, (0.6, 0.33, 0.18)); towel = pbr('terry_cloth', 0.35, (0.95, 0.62, 0.12), nor=2); towel2 = pbr('terry_cloth', 0.35, (0.85, 0.2, 0.16), nor=2); dark = flat('drain', (0.03, 0.03, 0.03), 0.5); curt = flat('curt', (0.85, 0.8, 0.68), 0.7, bump=0.2)
X0, X1, Y0 = -1.7, 1.9, -3.4; mx0, mx1, mz0, mz1 = -0.62, 0.62, 1.08, 2.08; T = 0.12
def walls(s):  # s = 1: our room (y < 0); s = -1: the room seen in the mirror (y > T)
    Y = lambda y: y if s > 0 else T - y
    def b(m, lo, hi, bev=0): a, c = Y(lo[1]), Y(hi[1]); box(m, (lo[0], min(a, c), lo[2]), (hi[0], max(a, c), hi[2]), bev)
    b(floor, (X0, Y0, -0.1), (X1, 0, 0)); b(flat('ceil%d' % s, (0.7, 0.66, 0.6), 0.9), (X0, Y0, 2.6), (X1, 0, 2.7))
    for x0, x1 in ((X0 - 0.1, X0), (X1, X1 + 0.1)): b(tile, (x0, Y0, 0), (x1, 0, 1.35)); b(wall, (x0, Y0, 1.35), (x1, 0, 2.7)); b(white, (x0 - 0.0 if x0 > 0 else x1, Y0, 1.33), (x0 if x0 > 0 else x1 + 0.0, 0, 1.39)) if False else None
    b(tile, (X0, Y0 - 0.1, 0), (X1, Y0, 1.35)); b(wall, (X0, Y0 - 0.1, 1.35), (X1, Y0, 2.7))
    b(wood, (-1.35, Y0, 0), (-0.5, Y0 + 0.05, 2.1), 0.01); b(white, (-1.45, Y0, 0), (-1.35, Y0 + 0.07, 2.2), 0.01); b(white, (-0.5, Y0, 0), (-0.4, Y0 + 0.07, 2.2), 0.01); b(white, (-1.45, Y0, 2.1), (-0.4, Y0 + 0.07, 2.2), 0.01); ball(gold, (-0.6, Y(Y0 + 0.1), 1.02), 0.035)
    b(chrome, (0.35, Y0 + 0.05, 1.7), (1.25, Y0 + 0.08, 1.73), 0.005); b(towel, (0.45, Y0 + 0.03, 0.95), (0.85, Y0 + 0.11, 1.76), 0.025); b(towel2, (0.9, Y0 + 0.03, 1.1), (1.2, Y0 + 0.11, 1.76), 0.025)
walls(1); walls(-1)
for m, z0, z1 in ((tile, 0, 1.35), (wall, 1.35, 2.7)):  # the sink wall, with the hole of the mirror
    for lo, hi in (((X0, z0), (mx0, z1)), ((mx1, z0), (X1, z1)), ((mx0, z0), (mx1, min(z1, mz0))), ((mx0, max(z0, mz1)), (mx1, z1))):
        if hi[1] > lo[1]: box(m, (lo[0], 0, lo[1]), (hi[0], T, hi[1]), 0)
f = 0.055
for lo, hi in (((mx0 - f, mz0 - f), (mx0, mz1 + f)), ((mx1, mz0 - f), (mx1 + f, mz1 + f)), ((mx0 - f, mz0 - f), (mx1 + f, mz0)), ((mx0 - f, mz1), (mx1 + f, mz1 + f))): box(gold, (lo[0], -0.035, lo[1]), (hi[0], T, hi[1]), 0.012)
# basin on a wooden cabinet, tap, cup, bottles, duck
box(wood, (-0.75, -0.55, 0.12), (0.75, 0, 0.78), 0.012); [box(wood, (x0, -0.572, 0.17), (x0 + 0.71, -0.55, 0.73), 0.01) for x0 in (-0.73, 0.02)]; [ball(gold, (x, -0.59, 0.5), 0.018) for x in (-0.07, 0.07)]; box(white, (-0.8, -0.6, 0.78), (0.8, 0, 0.84), 0.015)
o = cyl(white, (0, -0.31, 0.885), 0.2, 0.1, r2=0.285); o.scale = (1.1, 0.8, 1); bpy.ops.mesh.primitive_torus_add(location=(0, -0.31, 0.94), major_radius=0.27, minor_radius=0.03, major_segments=96, minor_segments=24); o = bpy.context.object; o.scale = (1.1, 0.8, 1); o.data.materials.append(white); bpy.ops.object.shade_smooth(); o = cyl(flat('water', (0.3, 0.5, 0.52), 0.05, coat=1), (0, -0.31, 0.937), 0.262, 0.006); o.scale = (1.1, 0.8, 1)
pipe(chrome, [(0, -0.06, 0.84), (0, -0.06, 1.06), (0, -0.09, 1.1), (0, -0.17, 1.1), (0, -0.2, 1.05)], 0.014); [cyl(chrome, (x, -0.06, 0.87), 0.022, 0.06) for x in (-0.12, 0.12)]
cyl(flat('cup', (0.1, 0.4, 0.75), 0.2, coat=1), (0.55, -0.16, 0.89), 0.038, 0.1); [cyl(flat('br%d' % i, c, 0.3), (0.55 + dx, -0.16, 0.98), 0.006, 0.17, (0.12, dx * 9, 0)) for i, (dx, c) in enumerate(((-0.015, (0.9, 0.2, 0.15)), (0.018, (0.95, 0.9, 0.85))))]
ph('rubber_duck_toy', (-0.58, -0.2, 0.84), 0.5, 0.5); ph('multi_cleaner_bottle', (0.68, -0.13, 0.84), 0.3)
ph('potted_plant_04', (-1.35, -0.4, 0), 0.4, 1.2); ph('wicker_basket_01', (1.3, -0.42, 0), 0.2)
# lamp over the mirror
box(gold, (-0.3, -0.05, 2.24), (0.3, 0, 2.3), 0.01); [ball(flat('bulb', (1, 0.8, 0.5), emit=9), (x, -0.1, 2.27), 0.05) for x in (-0.22, 0, 0.22)]
light('AREA', (0, -0.3, 2.3), 46, (1, 0.76, 0.48), 0.6, (0, -1.4, 0.9)); light('AREA', (0, T + 0.3, 2.3), 60, (1, 0.76, 0.48), 0.6, (0, T + 1.5, 0.9)); light('AREA', (0.2, -3.0, 2.4), 26, (0.4, 0.55, 1), 1.2, (0, 0, 1)); light('AREA', (0.2, T + 3.0, 2.4), 16, (0.4, 0.55, 1), 1.2, (0, 0, 1))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.2, 0.3, 0.6, 1); bg.inputs[1].default_value = 0.12
V = {'mirror': dict(p=(0.35, -2.55, 1.55), a=(0.02, 0, 1.45), lens=27, f=9, sub=(0, -1, 0)), 'mirc': dict(p=(0.0, -1.0, 1.62), a=(0, 0.6, 1.6), lens=24, f=9, sub=(0, -1, 0))}[VIEW]
plate(V, 0.7, OUT)
