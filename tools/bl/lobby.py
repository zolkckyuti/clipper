"""Lobby of the tall building (script 002, part 12): --view lobby. The lift is open; its two doors are props ('ldoor') that slide in the opening.
/root/bl/bin/python tools/bl/lobby.py --view lobby --plate --out public/stick/plates/lobby"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
floor = pbr('floor_tiles_08', 1.6, (0.85, 0.8, 0.72)); plaster = pbr('painted_plaster_wall', 2.0, (0.62, 0.42, 0.3)); wood = pbr('oak_veneer_01', 0.9, (0.45, 0.25, 0.14)); steel = flat('steel', (0.62, 0.62, 0.64), 0.28, 1.0, bump=0.05); brass = flat('brass', (0.75, 0.5, 0.2), 0.25, 1.0); dark = flat('dk', (0.03, 0.03, 0.035), 0.5); cream = flat('cream', (0.8, 0.75, 0.66), 0.7); red = pbr('terry_cloth', 0.5, (0.6, 0.05, 0.05)); lamp = flat('lamp', (1, 0.78, 0.5), emit=7); num = flat('num', (1, 0.35, 0.05), emit=6)
X, H, w, h = 2.8, 3.0, 0.72, 2.2
box(floor, (-X, -6, -0.1), (X, 0.25, 0)); box(cream, (-X, -6, H), (X, 0.25, H + 0.1)); [box(plaster, (s * X - 0.05, -6, 0), (s * X + 0.05, 0.2, H)) for s in (-1, 1)]
for lo, hi in (((-X, 0), (-w, H)), ((w, 0), (X, H)), ((-w, h), (w, H))): box(plaster, (lo[0], 0, lo[1]), (hi[0], 0.25, hi[1]), 0)
for a, b in ((-X, -w - 0.16), (w + 0.16, X)): box(wood, (a, -0.04, 0), (b, 0, 1.15), 0.004); box(brass, (a, -0.055, 1.13), (b, 0, 1.17), 0.004); [box(wood, (a + 0.08 + i * (b - a) / 3, -0.06, 0.16), (a + (i + 1) * (b - a) / 3 - 0.08, 0, 1.02), 0.012) for i in range(3)]
for lo, hi in (((-w - 0.16, 0), (-w, h + 0.16)), ((w, 0), (w + 0.16, h + 0.16)), ((-w - 0.16, h), (w + 0.16, h + 0.16))): box(brass, (lo[0], -0.07, lo[1]), (hi[0], 0.24, hi[1]), 0.012)
# the cab
box(floor, (-0.95, 0.25, -0.1), (0.95, 1.75, 0)); box(cream, (-0.95, 0.25, 2.35), (0.95, 1.75, 2.45)); box(wood, (-0.95, 1.7, 0), (0.95, 1.8, 2.4)); [box(wood, (s * 0.95 - 0.05, 0.25, 0), (s * 0.95 + 0.05, 1.75, 2.4)) for s in (-1, 1)]; pipe(brass, [(-0.85, 1.6, 0.95), (0.85, 1.6, 0.95)], 0.022); box(red, (-0.8, 0.35, 0), (0.8, 1.62, 0.015), 0.004); box(lamp, (-0.4, 0.7, 2.33), (0.4, 1.3, 2.352))
# call buttons, the floor number above the door, wall lamps, plants, a bench
box(steel, (w + 0.32, -0.075, 1.2), (w + 0.46, -0.03, 1.5), 0.01); cyl(num, (w + 0.39, -0.08, 1.4), 0.028, 0.02, (math.pi / 2, 0, 0)); cyl(steel, (w + 0.39, -0.08, 1.29), 0.028, 0.02, (math.pi / 2, 0, 0)); box(dark, (-0.3, -0.06, 2.48), (0.3, 0, 2.76), 0.015)
[ball(lamp, (s * 1.8, -0.14, 2.15), 0.1) for s in (-1, 1)]; [cyl(brass, (s * 1.8, -0.08, 2.0), 0.03, 0.2) for s in (-1, 1)]
ph('potted_plant_04', (-2.2, -0.55, 0), 0.4, 2.2); ph('potted_plant_04', (2.25, -0.55, 0), 1.7, 2.2); box(red, (-1.3, -5.9, 0), (1.3, -0.12, 0.012), 0.003)
light('AREA', (0, 0.9, 2.28), 46, (1, 0.8, 0.55), 0.7, (0, 0.6, 0)); light('AREA', (0, -2.6, 2.9), 90, (1, 0.8, 0.58), 1.6, (0, -1.6, 0)); light('AREA', (-2.2, -5.4, 2.0), 70, (0.55, 0.7, 1), 1.8, (0, -0.5, 1))
wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; bg = next(n for n in wd.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.5, 0.55, 0.7, 1); bg.inputs[1].default_value = 0.15
plate(dict(p=(0.25, -3.9, 0.95), a=(0, 0, 1.12), lens=26, f=9, sub=(0, -0.5, 0)), 0.7, OUT)
