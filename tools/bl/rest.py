"""The restaurant (script 003): --view rest (table for two, from the side) | restc (her place) | resth (his place) | restd (the door) | restw (wide, high) | restt (table from above) | restx (the street front)
/root/bl/bin/python tools/bl/rest.py --view rest --plate --out public/stick/plates/rest"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
wood = pbr('wood_floor', 1.8, (0.8, 0.6, 0.45)); wall = pbr('painted_plaster_wall', 2.2, (0.16, 0.34, 0.3)); pan = pbr('oak_veneer_01', 0.9, (0.5, 0.28, 0.16)); cream = flat('cream', (0.8, 0.74, 0.62), 0.8); cloth = pbr('cotton_jersey', 0.35, (0.95, 0.92, 0.86)); red = flat('redc', (0.5, 0.03, 0.04), 0.9, bump=0.3); brass = flat('brass', (0.8, 0.52, 0.2), 0.25, 1.0); dark = flat('dk', (0.03, 0.03, 0.035), 0.5); lamp = flat('lamp', (1, 0.68, 0.36), emit=9); wax = flat('wax', (0.9, 0.85, 0.72), 0.5); glass = flat('gls', (0.9, 0.95, 1), 0.03, trans=0.95); wine = flat('wine', (0.3, 0.01, 0.03), 0.1, coat=1); green = flat('gr', (0.03, 0.1, 0.05), 0.12, coat=1); plate_ = flat('pl', (0.88, 0.87, 0.84), 0.15, coat=1)
def bokeh(n, x0, x1, y, z0, z1):
    cs = [flat('bk%d' % i, c, emit=e) for i, (c, e) in enumerate((((1, 0.6, 0.25), 5), ((1, 0.2, 0.1), 4), ((0.4, 0.65, 1), 3), ((1, 0.85, 0.55), 5)))]
    for _ in range(n): cyl(random.choice(cs), (random.uniform(x0, x1), y + random.uniform(0, 1), random.uniform(z0, z1)), random.uniform(0.05, 0.13), 0.01, (math.pi / 2, 0, 0))
def table(x, y, laid=True, cw=red):
    cyl(cloth, (x, y, 0.745), 0.46, 0.03, v=96); cyl(cloth, (x, y, 0.5), 0.52, 0.48, r2=0.462, v=22); cyl(dark, (x, y, 0.15), 0.04, 0.3); cyl(dark, (x, y, 0.02), 0.28, 0.04)
    if not laid: return
    for s in (-1, 1):
        cyl(plate_, (x + s * 0.27, y - 0.03, 0.767), 0.09, 0.014, r2=0.135, v=64); box(cw, (x + s * 0.27 - 0.04, y - 0.08, 0.775), (x + s * 0.27 + 0.04, y + 0.03, 0.79), 0.004)
        cyl(glass, (x + s * 0.2, y + 0.19, 0.768), 0.033, 0.006); cyl(glass, (x + s * 0.2, y + 0.19, 0.81), 0.005, 0.08); cyl(glass, (x + s * 0.2, y + 0.19, 0.89), 0.022, 0.09, r2=0.036); cyl(wine, (x + s * 0.2, y + 0.19, 0.872), 0.02, 0.045, r2=0.029)
    cyl(brass, (x, y + 0.02, 0.768), 0.05, 0.016); cyl(brass, (x, y + 0.02, 0.8), 0.016, 0.06); cyl(wax, (x, y + 0.02, 0.89), 0.012, 0.13)
def chair(x, y, rz): ph('dining_chair_02', (x, y, 0), rz)
def lampy(x, y, z=2.05, e=26): cyl(dark, (x, y, (z + 3.1) / 2), 0.006, 3.1 - z); cyl(brass, (x, y, z + 0.09), 0.17, 0.2, r2=0.05); ball(lamp, (x, y, z), 0.06); light('POINT', (x, y, z - 0.1), e, (1, 0.72, 0.42), 0.07)
if VIEW != 'restx':
    X, Y0, Y1, H = 3.6, -4.2, 3.4, 3.1
    box(wood, (-X, Y0, -0.1), (X, Y1, 0)); box(cream, (-X, Y0, H), (X, Y1, H + 0.1)); [box(pan, (-X, y, H - 0.16), (X, y + 0.14, H), 0.01) for y in (-3, -1.4, 0.2, 1.8)]
    WX, WY, WZ = (-3.0, -0.4), 3.4, (0.95, 2.6); DX = (1.55, 2.55)  # window and door in the back wall
    for a, b, z0, z1 in ((-X, WX[0], 0, H), (WX[0], WX[1], 0, WZ[0]), (WX[0], WX[1], WZ[1], H), (WX[1], DX[0], 0, H), (DX[0], DX[1], 2.25, H), (DX[1], X, 0, H)): box(wall, (a, Y1, z0), (b, Y1 + 0.18, z1), 0)
    for a, b in ((-X, WX[0]), (WX[0], WX[1]), (WX[1], DX[0] - 0.08), (DX[1] + 0.08, X)):
        box(pan, (a, Y1 - 0.04, 0), (b, Y1, 0.92), 0.004); box(brass, (a, Y1 - 0.055, 0.9), (b, Y1, 0.93), 0.004); n = max(1, round((b - a) / 0.55)); [box(pan, (a + 0.05 + i * (b - a) / n, Y1 - 0.06, 0.14), (a + (i + 1) * (b - a) / n - 0.05, Y1, 0.8), 0.012) for i in range(n)]
    for s in (-1, 1): box(wall, (min(s * X, s * X + s * 0.1), Y0, 0), (max(s * X, s * X + s * 0.1), Y1, H), 0); box(pan, (min(s * X, s * X - s * 0.04), Y0, 0), (max(s * X, s * X - s * 0.04), Y1, 0.92), 0.004); box(brass, (min(s * X, s * X - s * 0.055), Y0, 0.9), (max(s * X, s * X - s * 0.055), Y1, 0.93), 0.004)
    box(wall, (-X, Y0 - 0.1, 0), (X, Y0, H), 0)
    for x in (WX[0], (WX[0] + WX[1]) / 2 - 0.03, WX[1] - 0.06): box(pan, (x, Y1 - 0.03, WZ[0]), (x + 0.06, Y1 + 0.1, WZ[1]), 0.005)
    for z in (WZ[0], 1.95, WZ[1] - 0.06): box(pan, (WX[0], Y1 - 0.03, z), (WX[1], Y1 + 0.1, z + 0.06), 0.005)
    for x in (DX[0] - 0.08, DX[1]): box(pan, (x, Y1 - 0.05, 0), (x + 0.08, Y1 + 0.2, 2.33), 0.008)
    box(pan, (DX[0] - 0.08, Y1 - 0.05, 2.25), (DX[1] + 0.08, Y1 + 0.2, 2.35), 0.008)
    # the door leaf, open into the street side: two boards and glass
    dg = flat('dusk', (0.09, 0.16, 0.36), emit=1.1); box(dg, (-8, 8.5, -1), (8, 8.6, 6), 0); box(flat('pv', (0.12, 0.12, 0.14), 0.6), (-8, Y1 + 0.18, -0.12), (8, 8.5, -0.02), 0); bokeh(150, -6, 6, 7, 0.2, 3.4)
    for a, b in ((DX[0], DX[0] + 0.14), (DX[1] - 0.14, DX[1])): box(pan, (a, Y1 + 0.05, 0.02), (b, Y1 + 0.1, 2.24), 0.006)
    for a, b in ((0.02, 0.7), (1.2, 1.28), (2.1, 2.24)): box(pan, (DX[0] + 0.14, Y1 + 0.05, a), (DX[1] - 0.14, Y1 + 0.1, b), 0.006)
    pipe(brass, [(DX[0] + 0.07, Y1 + 0.04, 0.85), (DX[0] + 0.07, Y1 - 0.02, 0.9), (DX[0] + 0.07, Y1 - 0.02, 1.2), (DX[0] + 0.07, Y1 + 0.04, 1.25)], 0.012)
    table(0, 0); chair(-0.86, 0.12, math.pi / 2 if False else 1.35); chair(0.86, 0.12, -1.35)
    for x, y in ((-2.3, 1.7), (0.35, 2.2), (-2.5, -1.6), (2.6, -0.4), (2.5, -2.6)): table(x, y); chair(x - 0.8, y + 0.1, 1.5); chair(x + 0.8, y + 0.1, -1.5); lampy(x, y, e=16)
    lampy(0, 0.05, 2.12, 34); ph('hanging_picture_frame_01', (3.52, 0.9, 1.75), -math.pi / 2); ph('hanging_picture_frame_01', (-3.52, 0.2, 1.75), math.pi / 2); ph('ornate_mirror_01', (0.6, 3.36, 1.45), 0)
    ph('potted_plant_04', (3.15, 2.95, 0), 0.4, 2.3); ph('potted_plant_02', (-3.1, 2.85, 0), 0.4, 1.0); ph('wine_bottles_01', (-2.3, 1.75, 0.76), 0.3)
    light('AREA', (0, -3.6, 2.7), 110, (1, 0.8, 0.6), 2.2, (0, 0, 0.9)); light('AREA', (-1.7, 3.1, 1.8), 25, (0.45, 0.6, 1), 1.6, (-0.5, 0, 0.9))
    wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; bg = next(n for n in wd.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.6, 0.5, 0.42, 1); bg.inputs[1].default_value = 0.24
    V = {'rest': dict(p=(0, -2.75, 1.28), a=(0, 0, 0.98), lens=30), 'restc': dict(p=(-1.25, -0.75, 1.32), a=(0.95, 0.15, 1.08), lens=30), 'resth': dict(p=(1.25, -0.75, 1.32), a=(-0.95, 0.15, 1.08), lens=30),
         'restd': dict(p=(-0.7, -1.3, 1.35), a=(1.75, 3.4, 1.15), lens=26), 'restw': dict(p=(-3.2, -3.9, 2.55), a=(0.3, 0.4, 0.8), lens=21), 'restt': dict(p=(0, -0.55, 2.0), a=(0, 0.02, 0.76), lens=30)}[VIEW]; ev = 0.75
else:
    brick = pbr('brick_wall_006', 2.4, (0.75, 0.5, 0.42)); pav = pbr('concrete_pavement', 3, (0.9, 0.85, 0.8)); asph = pbr('asphalt_02', 5, (0.6, 0.6, 0.66)); fr = flat('fr', (0.03, 0.15, 0.11), 0.35, coat=0.6); warm = flat('warm', (1, 0.55, 0.22), emit=0.7); aw = [flat('aw0', (0.62, 0.03, 0.04), 0.85), flat('aw1', (0.85, 0.8, 0.7), 0.85)]
    box(pav, (-30, -3.2, -0.15), (30, 0, 0), 0); box(pav, (-30, -3.35, -0.16), (30, -3.2, 0.0), 0.02); box(asph, (-30, -16, -0.3), (30, -3.35, -0.14), 0)
    box(brick, (-30, 0.12, 3.2), (30, 1, 12), 0); [box(brick, (a, 0.05, 0), (b, 1, 3.2), 0) for a, b in ((-30, -3.4), (3.4, 30))]; box(cream, (-30, -0.12, 3.3), (30, 0.12, 3.55), 0.02)
    box(fr, (-3.4, -0.02, 0), (3.4, 0.4, 0.62), 0.01); box(fr, (-3.4, -0.06, 2.62), (3.4, 0.4, 3.22), 0.01); [box(fr, (x - 0.07, -0.05, 0), (x + 0.07, 0.4, 2.7), 0.01) for x in (-3.33, -1.75, -0.6, 0.6, 1.75, 3.33)]
    box(flat('pane', (0.9, 0.95, 1), 0.02, trans=1.0), (-3.4, 0.06, 0.62), (3.4, 0.07, 2.62), 0); box(fr, (-0.55, 0.02, 0.02), (0.55, 0.06, 0.6), 0.01); pipe(brass, [(0.42, -0.02, 0.95), (0.42, -0.05, 1.0), (0.42, -0.05, 1.3), (0.42, -0.02, 1.35)], 0.014)
    box(wood, (-3.4, 0.4, 0), (3.4, 5, 0.02), 0); box(wall, (-3.4, 5, 0), (3.4, 5.1, 3.2), 0); [box(wall, (s * 3.4 - 0.05, 0.4, 0), (s * 3.4 + 0.05, 5, 3.2), 0) for s in (-1, 1)]; box(cream, (-3.4, 0.4, 3.1), (3.4, 5, 3.2), 0)
    for x, y in ((-2.4, 1.5), (2.4, 1.4), (0.2, 3.4), (-1.6, 3.6)): table(x, y); chair(x - 0.8, y + 0.1, 1.5); chair(x + 0.8, y + 0.1, -1.5); lampy(x, y, 1.95, 40)
    for i in range(20):  # striped awning
        x = -3.5 + i * 0.35; o = box(aw[i % 2], (x, -1.35, 2.62), (x + 0.35, 0, 2.65), 0); o.rotation_euler.x = 0.42; o.location.z += 0.22; box(aw[i % 2], (x, -1.32, 2.32), (x + 0.35, -1.29, 2.6), 0)
    for s in (-1, 1): ball(lamp, (s * 0.85, -0.2, 2.2), 0.09); light('POINT', (s * 0.85, -0.4, 2.1), 18, (1, 0.7, 0.4), 0.1); ph('potted_plant_02', (s * 1.15, -0.5, 0), s, 1.0)
    for x in (-4.6, 4.9): ph('street_lamp_01', (x, -2.8, 0), 0, 1.0)
    for x in (-7, -5.4, 5.6, 7.2, 9): box(warm if x < 6 else dark, (x - 0.5, 0.03, 1.0), (x + 0.5, 0.06, 2.5), 0)
    for x in range(-12, 13, 2): box(warm if x % 3 else dark, (x - 0.5, 0.08, 4.4), (x + 0.5, 0.13, 6.0), 0); box(cream, (x - 0.62, 0.0, 4.26), (x + 0.62, 0.12, 4.4), 0.01)
    light('SUN', (-6, -14, 5), 2.6, (1, 0.62, 0.38), 0.03, (0, 0, 1)); wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; bg = next(n for n in wd.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.4, 0.5, 0.85, 1); bg.inputs[1].default_value = 0.55
    V = dict(p=(0, -7.2, 1.45), a=(0, 0, 1.75), lens=26); ev = 0.45
V.setdefault('f', 9); V.setdefault('sub', (0, 0, 1)); plate(V, ev, OUT)
