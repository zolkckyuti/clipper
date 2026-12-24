"""The Doctor's vet clinic (script 003): --view clinic (his desk) | clinicw (from the side, wide) | shelf (the shelf behind him, close) | wait (waiting room)"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
tile = pbr('long_white_tiles', 1.3, (0.95, 1.0, 0.97)); mint = pbr('painted_plaster_wall', 2.2, (0.5, 0.78, 0.66)); floor = pbr('terrazzo_tiles', 1.6, (0.95, 0.92, 0.86)); wood = pbr('oak_veneer_01', 0.9, (0.75, 0.5, 0.3)); white = flat('wh', (0.86, 0.86, 0.83), 0.5); dark = flat('dk', (0.03, 0.03, 0.035), 0.5); steel = flat('st', (0.62, 0.62, 0.64), 0.28, 1.0, bump=0.05); teal = flat('teal', (0.02, 0.2, 0.2), 0.7); sky = flat('sky', (0.6, 0.78, 1), emit=2.2); lamp = flat('lamp', (1, 0.86, 0.66), emit=7); cork = flat('cork', (0.5, 0.3, 0.14), 0.9, bump=0.5); lab = flat('lab', (0.88, 0.83, 0.7), 0.8)
clear = flat('clear', (0.93, 0.98, 1), 0.03, trans=0.96); blue = flat('blue', (0.25, 0.55, 1), 0.04, trans=0.92); amber = flat('amber', (0.75, 0.3, 0.05), 0.05, trans=0.85); mil = flat('mil', (0.9, 0.9, 0.85), 0.3)
def bottle(m, x, y, z, h=0.17, r=0.04, liquid=None):
    cyl(m, (x, y, z + h * 0.35), r, h * 0.7); cyl(m, (x, y, z + h * 0.76), r, h * 0.12, r2=r * 0.42); cyl(m, (x, y, z + h * 0.88), r * 0.4, h * 0.14); cyl(cork, (x, y, z + h * 0.99), r * 0.36, h * 0.1); box(lab, (x - r * 0.62, y - r - 0.001, z + h * 0.16), (x + r * 0.62, y - r * 0.8, z + h * 0.5), 0.001)
    if liquid: cyl(liquid, (x, y, z + h * 0.25), r * 0.9, h * 0.45)
X, H = 3.4, 3.0
if VIEW == 'wait':
    box(floor, (-X, -5, -0.1), (X, 0.2, 0)); box(mint, (-X, 0, 1.2), (X, 0.2, H), 0); box(tile, (-X, -0.02, 0), (X, 0.2, 1.2), 0); box(wood, (-X, -0.05, 1.18), (X, 0, 1.24), 0.004); box(white, (-X, -5, H), (X, 0.2, H + 0.1)); [box(mint, (min(s * X, s * X + s * .1), -5, 0), (max(s * X, s * X + s * .1), 0.2, H), 0) for s in (-1, 1)]
    for i in range(4):  # a row of seats
        x = -1.75 + i * 0.9; box(teal, (x - 0.36, -0.72, 0.4), (x + 0.36, -0.12, 0.48), 0.03, 5); box(teal, (x - 0.36, -0.16, 0.5), (x + 0.36, -0.09, 0.98), 0.03, 5)
    pipe(steel, [(-2.1, -0.4, 0.36), (1.35, -0.4, 0.36)], 0.025); [pipe(steel, [(x, -0.65, 0.02), (x, -0.4, 0.36), (x, -0.12, 0.02)], 0.02) for x in (-1.8, 0, 1.2)]
    ph('potted_plant_04', (2.3, -0.5, 0), 0.4, 2.4); ph('potted_plant_02', (-2.75, -0.5, 0), 0.4, 1.1); ph('wall_clock', (-0.4, -0.03, 2.15), 0, 1.0)
    fc = [flat('p%d' % i, c, 0.8) for i, c in enumerate(((0.9, 0.55, 0.12), (0.1, 0.35, 0.6), (0.75, 0.15, 0.12)))]
    for x, m in ((-2.0, fc[0]), (1.4, fc[1])):  # posters: a paw, a fish bone
        box(white, (x - 0.33, -0.03, 1.5), (x + 0.33, 0, 2.4), 0.004); box(m, (x - 0.29, -0.034, 1.54), (x + 0.29, -0.02, 2.36), 0.002); cyl(white, (x, -0.036, 1.84), 0.1, 0.006, (math.pi / 2, 0, 0)); [cyl(white, (x + 0.15 * math.cos(a), -0.036, 1.86 + 0.15 * math.sin(a)), 0.038, 0.006, (math.pi / 2, 0, 0)) for a in (0.5, 1.15, 2.0, 2.64)]
    light('AREA', (0, -2.4, 2.9), 120, (1, 0.93, 0.82), 2.4, (0, -1, 0)); light('AREA', (3.0, -3.8, 2.0), 60, (0.7, 0.85, 1), 1.6, (0, -0.5, 0.8))
    V = dict(p=(0.1, -3.7, 1.2), a=(0, 0, 1.08), lens=27)
else:
    box(floor, (-X, -5, -0.1), (X, 1.7, 0)); box(tile, (-X, 1.48, 0), (X, 1.7, 1.25), 0); box(mint, (-X, 1.5, 1.25), (X, 1.7, H), 0); box(wood, (-X, 1.45, 1.23), (X, 1.5, 1.29), 0.004); box(white, (-X, -5, H), (X, 1.7, H + 0.1)); box(mint, (X, -5, 0), (X + 0.1, 1.7, H), 0)
    box(mint, (-X - 0.1, -5, 0), (-X, -0.9, H), 0); box(mint, (-X - 0.1, 0.9, 0), (-X, 1.7, H), 0); box(mint, (-X - 0.1, -0.9, 0), (-X, 0.9, 0.95), 0); box(mint, (-X - 0.1, -0.9, 2.4), (-X, 0.9, H), 0); box(sky, (-X - 0.5, -1.4, 0.6), (-X - 0.45, 1.4, 2.8), 0); [box(white, (-X - 0.06, y - 0.03, 0.95), (-X + 0.02, y + 0.03, 2.4), 0.004) for y in (-0.87, 0, 0.87)]; [box(white, (-X - 0.06, -0.9, z - 0.03), (-X + 0.02, 0.9, z + 0.03), 0.004) for z in (0.98, 1.7, 2.37)]
    # shelves behind the desk
    for z in (1.5, 1.98, 2.46): box(wood, (-1.5, 1.18, z - 0.03), (1.5, 1.5, z), 0.006); [box(dark, (x - 0.012, 1.22, z - 0.2), (x + 0.012, 1.5, z - 0.03), 0.003) for x in (-1.3, 0, 1.3)]
    random.seed(11)
    for i in range(8): bottle(blue, -1.35 + i * 0.125, 1.33 + 0.03 * (i % 2), 1.5, 0.17 + 0.012 * (i % 3))  # the empty blue ones
    jx, jy, jz = 0.02, 1.32, 1.5  # the jar with the very small spider
    cyl(clear, (jx, jy, jz + 0.1), 0.075, 0.2); cyl(steel, (jx, jy, jz + 0.215), 0.078, 0.03); sp = flat('sp', (0.02, 0.02, 0.025), 0.4); re_ = flat('re', (0.7, 0.03, 0.03), 0.4); ball(sp, (jx, jy, jz + 0.05), 0.014); ball(re_, (jx + 0.004, jy - 0.013, jz + 0.055), 0.005); ball(sp, (jx - 0.018, jy, jz + 0.047), 0.009)
    for s in (-1, 1):
        for k in range(4): a = -0.7 + k * 0.45; pipe(sp, [(jx - 0.012, jy, jz + 0.05), (jx - 0.012 + 0.03 * math.sin(a), jy + s * 0.025, jz + 0.068), (jx - 0.012 + 0.045 * math.sin(a), jy + s * 0.042, jz + 0.006)], 0.0016)
    for i, (x, m) in enumerate(((0.62, amber), (0.74, clear), (0.87, amber), (1.0, amber), (1.14, clear), (1.27, amber))): bottle(m, x, 1.33, 1.5, 0.15 + 0.02 * (i % 3), 0.042, mil if i % 2 else None)
    ph('chemistry_set', (-0.75, 1.3, 1.98), 0.2, 0.8); ph('medical_box', (0.95, 1.33, 1.98), 0.0, 0.8); [bottle(random.choice((amber, clear, amber)), x, 1.33, 1.98, random.uniform(0.15, 0.24), 0.045) for x in (0.05, 0.18, 0.31, 0.44)]
    books = [flat('b%d' % i, c, 0.7) for i, c in enumerate(((0.5, 0.06, 0.05), (0.05, 0.18, 0.35), (0.6, 0.4, 0.08), (0.06, 0.28, 0.16), (0.55, 0.5, 0.42)))]; x = -1.4
    while x < 1.3: w_ = random.uniform(0.03, 0.065); h_ = random.uniform(0.24, 0.36); box(random.choice(books), (x, 1.24, 2.46), (x + w_, 1.45, 2.46 + h_), 0.004); x += w_ + (0.004 if random.random() < 0.9 else 0.2)
    # desk
    box(wood, (-1.15, -0.35, 0.72), (1.15, 0.4, 0.77), 0.01); box(white, (-1.08, -0.28, 0), (1.08, -0.24, 0.72), 0.004); [box(white, (s * 1.08 - 0.03, -0.28, 0), (s * 1.08 + 0.03, 0.36, 0.72), 0.004) for s in (-1, 1)]; [box(wood, (-0.98 + i * 0.67, -0.3, 0.1), (-0.36 + i * 0.67, -0.27, 0.64), 0.012) for i in range(3)]
    ph('vintage_microscope', (0.82, 0.12, 0.77), 2.6, 0.9); ph('desk_lamp_arm_01', (-0.95, 0.2, 0.77), 0.6, 0.9); ph('clipboard', (-0.45, -0.05, 0.775), 0.3); ph('potted_plant_04', (2.75, 1.0, 0), 0.4, 2.5)
    ph('metal_office_desk', (2.6, -1.4, 0), -math.pi / 2, 0.9) if VIEW == 'clinicw' else None; box(steel, (-3.1, 0.95, 0), (-2.3, 1.45, 1.05), 0.02); [box(white, (-3.04, 0.93, 0.08 + i * 0.32), (-2.36, 0.96, 0.36 + i * 0.32), 0.01) for i in range(3)]
    fc = flat('p0', (0.9, 0.5, 0.1), 0.8); box(white, (1.85, 1.46, 1.5), (2.5, 1.5, 2.4), 0.004); box(fc, (1.89, 1.455, 1.54), (2.46, 1.48, 2.36), 0.002); cyl(white, (2.17, 1.453, 1.84), 0.1, 0.006, (math.pi / 2, 0, 0)); [cyl(white, (2.17 + 0.15 * math.cos(a), 1.453, 1.86 + 0.15 * math.sin(a)), 0.038, 0.006, (math.pi / 2, 0, 0)) for a in (0.5, 1.15, 2.0, 2.64)]
    light('AREA', (-3.2, 0, 1.75), 90, (0.75, 0.88, 1), 1.5, (0, 0.2, 0.9)); light('AREA', (0.4, -2.0, 2.9), 85, (1, 0.9, 0.76), 2.0, (0, 0.2, 0.9)); light('AREA', (0, 0.6, 2.9), 30, (1, 0.85, 0.65), 1.4, (0, 1.4, 1.6))
    V = {'clinic': dict(p=(0, -2.9, 1.42), a=(0, 0.4, 1.2), lens=29), 'clinicw': dict(p=(-2.4, -3.0, 1.75), a=(0.5, 0.4, 1.05), lens=22), 'shelf': dict(p=(-0.02, 0.5, 1.68), a=(0.06, 1.33, 1.62), lens=28)}[VIEW]
wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; bg = next(n for n in wd.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.75, 0.82, 0.9, 1); bg.inputs[1].default_value = 0.3
V.setdefault('f', 9); V.setdefault('sub', (0, 0, 1)); plate(V, 0.85, OUT)
