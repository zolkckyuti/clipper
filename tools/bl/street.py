"""Skyscraper wall high over a city avenue, late sun, with the drawn stickman stuck to the bricks (Blender Cycles, CC0 assets).
/root/bl/bin/python tools/bl/street.py --view cling|down|up|far|face [--plate = no character] --pip DIR_OF_PNGS --out x.png [--w 1920 --spp 96 --ev 0]"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
_box, pile = box, {}
def box(m, lo, hi, bev=0.004, *a):
    """plain boxes (bev 0) are collected and built as one mesh per material: thousands of single objects are too slow"""
    if bev: return _box(m, lo, hi, bev, *a)
    pile.setdefault(m.name, (m, [], []))[1].extend([(x, y, z) for z in (lo[2], hi[2]) for y in (lo[1], hi[1]) for x in (lo[0], hi[0])])
def flush():
    for m, vs, _ in pile.values():
        fs = [tuple(i + k for k in f) for i in range(0, len(vs), 8) for f in ((0, 2, 3, 1), (4, 5, 7, 6), (0, 1, 5, 4), (2, 6, 7, 3), (0, 4, 6, 2), (1, 3, 7, 5))]
        me = bpy.data.meshes.new(m.name); me.from_pydata(vs, [], fs); me.materials.append(m); C.objects.link(bpy.data.objects.new(m.name, me))
H = 92.0; EDGE = 1.75
brick = pbr('brick_wall_006', 2.2, (0.6, 0.54, 0.54), nor=1.6); stone = flat('stone', (0.62, 0.54, 0.43), 0.75, bump=0.5); glass = flat('glass', (0.03, 0.07, 0.11), 0.06, coat=1); frame = flat('frame', (0.75, 0.7, 0.6), 0.5)
# our building: detailed near the camera
box(brick, (-14, 0, 0), (EDGE, 14, H + 12), 0)
for i in range(-60, 18): box(stone, (EDGE - (0.42 if i % 2 else 0.27), -0.035, H + i * 0.62), (EDGE + 0.035, 0.3, H + i * 0.62 + 0.6), 0.012)
for fl in range(-5, 3):
    z = H + fl * 3.5 - 1.2; box(stone, (-14, -0.12, z - 0.62), (EDGE + 0.1, 0.05, z - 0.42), 0.02)
    for c in range(4):
        x = -1.75 - c * 2.3; box(stone, (x - 0.75, -0.16, z - 0.12), (x + 0.75, 0.05, z), 0.015); box(stone, (x - 0.72, -0.05, z + 1.85), (x + 0.72, 0.05, z + 2.08), 0.015); box(glass, (x - 0.6, -0.012, z), (x + 0.6, 0, z + 1.85), 0)
        for lo, hi in (((x - 0.6, z), (x - 0.53, z + 1.85)), ((x + 0.53, z), (x + 0.6, z + 1.85)), ((x - 0.6, z + 0.88), (x + 0.6, z + 0.96)), ((x - 0.6, z + 1.78), (x + 0.6, z + 1.85)), ((x - 0.6, z), (x + 0.6, z + 0.07))): box(frame, (lo[0], -0.05, lo[1]), (hi[0], 0, hi[1]), 0.004)
# avenue
box(pbr('asphalt_02', 6, (0.75, 0.75, 0.8)), (-200, -60, -1), (260, 700, 0), 0); walk = pbr('concrete_pavement', 4, (1.0, 0.95, 0.88)); paint = flat('paint', (0.75, 0.75, 0.7), 0.7); yel = flat('yel', (0.8, 0.5, 0.05), 0.6)
A, B = 7.0, 25.0; blocks = [(18 + i * 78, 18 + i * 78 + 62) for i in range(8)]
for y0, y1 in blocks: box(walk, (-70, y0 - 4, 0), (A, y1 + 4, 0.18), 0); box(walk, (B, y0 - 4, 0), (100, y1 + 4, 0.18), 0)
box(walk, (-70, -30, 0), (A, 16, 0.18), 0)
for y0, y1 in blocks:
    for k in range(9): box(paint, (A + 1 + k * 1.9, y0 - 9, 0), (A + 2 + k * 1.9, y0 - 5.5, 0.015), 0)
for i in range(150):
    for x in (A + 4.5, B - 4.5): box(paint, (x - 0.09, i * 4.2, 0), (x + 0.09, i * 4.2 + 2, 0.015), 0) if i < 90 else None
for d in (-0.2, 0.2): box(yel, ((A + B) / 2 + d - 0.07, 0, 0), ((A + B) / 2 + d + 0.07, 500, 0.015), 0)
# city blocks: brick or stone boxes with a window grid (one mesh per building)
skins = [pbr('brick_wall_006', 3.5, c) for c in ((0.6, 0.46, 0.42), (0.62, 0.62, 0.62), (1.0, 0.86, 0.72))] + [flat('s%d' % i, c, 0.85, bump=0.3) for i, c in enumerate(((0.5, 0.42, 0.33), (0.34, 0.36, 0.4), (0.62, 0.55, 0.45)))]
lit = flat('lit', (1, 0.62, 0.28), emit=2.2); roof = flat('roof', (0.16, 0.15, 0.15), 0.9)
tanks = flat('tank', (0.28, 0.16, 0.09), 0.9)
def tower(x0, x1, y0, y1, h):
    box(random.choice(skins), (x0, y0, 0), (x1, y1, h), 0); box(roof, (x0 + 0.5, y0 + 0.5, h), (x1 - 0.5, y1 - 0.5, h + 0.03), 0); box(stone, (x0 - 0.3, y0 - 0.3, h - 1.2), (x1 + 0.3, y1 + 0.3, h - 0.5), 0); box(stone, (x0 - 0.2, y0 - 0.2, 4.2), (x1 + 0.2, y1 + 0.2, 4.9), 0)
    tank = tanks; tx, ty = random.uniform(x0 + 3, x1 - 3), random.uniform(y0 + 3, y1 - 3); box(roof, (tx - 2, ty - 2, h), (tx + 2, ty + 2, h + 2.6), 0)
    if random.random() < 0.6: cyl(tank, (tx + 3, ty + 1, h + 4), 1.5, 3.2); cyl(roof, (tx + 3, ty + 1, h + 6.2), 1.7, 1.2, r2=0.05)
    vs, fs, mi = [], [], []; w, wh, px, pz = 1.3, 1.9, 2.7, 3.5
    def q(P): n = len(vs); vs.extend(P); fs.append((n, n + 1, n + 2, n + 3)); mi.append(1 if random.random() < 0.06 else 0)
    for r_ in range(int((h - 8) / pz)):
        z = 6 + r_ * pz
        for c in range(int((x1 - x0 - 1) / px)): a = x0 + 1 + c * px; q([(a, y0 - 0.04, z), (a + w, y0 - 0.04, z), (a + w, y0 - 0.04, z + wh), (a, y0 - 0.04, z + wh)])
        for c in range(int((y1 - y0 - 1) / px)):
            a = y0 + 1 + c * px
            for x in (x0 - 0.04, x1 + 0.04): q([(x, a, z), (x, a + w, z), (x, a + w, z + wh), (x, a, z + wh)])
    me = bpy.data.meshes.new('w'); me.from_pydata(vs, [], fs); me.materials.append(glass); me.materials.append(lit); me.polygons.foreach_set('material_index', mi); C.objects.link(bpy.data.objects.new('w', me))
for y0, y1 in blocks:
    for x0, x1, near in ((-22, A - 4, 1), (-48, -24, 0), (B + 4, B + 30, 1), (B + 32, B + 58, 0), (B + 60, B + 90, 0)):
        y = y0
        while y < y1 - 12: d = random.uniform(16, 26); d = min(d, y1 - y); tower(x0, x1, y, y + d - 0.4, random.uniform(24, 62) if near else random.uniform(40, 84)); y += d
for y in range(-6, 330, 24): tower(-80, -54, y + 30, y + 52, random.uniform(30, 75))
for x in range(-150, -40, 28): tower(x, x + 26, -10, 16, random.uniform(30, 66))
for y in range(-28, 14, 21): tower(B + 4, B + 30, y, y + 20, random.uniform(35, 60))
# cars, taxis
paints = [flat('car', c, 0.25, coat=1) for c in ((0.85, 0.5, 0.02), (0.85, 0.5, 0.02), (0.6, 0.6, 0.62), (0.05, 0.05, 0.06), (0.5, 0.03, 0.03), (0.05, 0.13, 0.35), (0.8, 0.8, 0.78))]; tails = [flat('tail', c, emit=5) for c in ((1, 0.9, 0.7), (1, 0.05, 0.02))]
def car(x, y, up):
    m = random.choice(paints); box(m, (x - 0.92, y - 2.3, 0.35), (x + 0.92, y + 2.3, 0.95), 0); box(glass, (x - 0.8, y - 1.25, 0.95), (x + 0.8, y + 1.0, 1.4), 0); box(m, (x - 0.68, y - 0.85, 1.38), (x + 0.68, y + 0.65, 1.46), 0)
    for s in (-0.6, 0.6): box(tails[up], (x + s - 0.2, y - 2.33, 0.6), (x + s + 0.2, y - 2.28, 0.78), 0)
for lane, x in enumerate((A + 2.3, A + 6.7, B - 6.7, B - 2.3)):
    y = 4 + lane * 3
    while y < 330: car(x + random.uniform(-0.2, 0.2), y, lane > 1); y += random.uniform(8, 24)
light('SUN', (-60, -45, 48), 5.2, (1, 0.76, 0.5), 0.009, (0, 0, 0))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; t = w.node_tree; bg = next(n for n in t.nodes if n.type == 'BACKGROUND'); g = t.nodes.new('ShaderNodeTexCoord'); sp = t.nodes.new('ShaderNodeSeparateXYZ'); rp = t.nodes.new('ShaderNodeValToRGB'); t.links.new(g.outputs['Generated'], sp.inputs[0]); t.links.new(sp.outputs[2], rp.inputs[0]); t.links.new(rp.outputs[0], bg.inputs[0]); rp.color_ramp.elements[0].color = (0.72, 0.84, 1.0, 1); rp.color_ramp.elements[0].position = 0.0; rp.color_ramp.elements[1].position = 0.5; rp.color_ramp.elements[1].color = (0.1, 0.3, 0.75, 1); q_ = rp.color_ramp.elements.new(0.13); q_.color = (0.42, 0.62, 0.92, 1); bg.inputs[1].default_value = 1.15
# view: camera, aim, lens; Een's feet are at (0.35, 0, H - 1)
V = {'cling': dict(p=(-0.75, -3.0, H + 1.75), a=(1.35, 0.6, H - 0.15), lens=20, f=8, sub=(0.35, -0.09, H - 1.0)),
     'down': dict(p=(0.9, -1.5, H + 3.0), a=(2.2, 1.6, H - 9), lens=16, f=11, sub=(0.35, -0.09, H - 1.0)),
     'up': dict(p=(0.9, -1.7, H - 3.2), a=(0.2, 0.3, H + 1.6), lens=18, f=11, sub=(0.35, -0.09, H - 1.0)),
     'face': dict(p=(0.02, -1.25, H + 0.62), a=(0.62, 0.3, H + 0.3), lens=24, f=6, sub=(0.35, -0.09, H - 1.0)),
     'far': dict(p=(13, -17, H + 5), a=(0.5, 2, H - 2.5), lens=30, f=16, sub=(0.35, -0.09, H - 1.0))}[VIEW or 'cling']
flush()
if '--plate' not in sys.argv: card('cling', PB, V['sub'], 1.72, None, emit=0.1)
if '--plate' in sys.argv: plate(V, 0.25, OUT)
else: shoot(V); render(0.25)
