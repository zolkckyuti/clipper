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
BACK = '--back' in sys.argv  # only what is behind our building (it still throws its shadow), so a moving camera sees real city past the edge
H = 92.0; EDGE = 1.75; lit = flat('lit', (1, 0.66, 0.32), emit=1.7)
brick = pbr('brick_wall_006', 2.2, (0.6, 0.54, 0.54), nor=1.6); stone = flat('stone', (0.62, 0.54, 0.43), 0.75, bump=0.5); glass = flat('glass', (0.03, 0.07, 0.11), 0.06, coat=1); frame = flat('frame', (0.75, 0.7, 0.6), 0.5)
# our building: detailed near the camera
box(brick, (-14, 0, 0), (EDGE, 14, H + 12), 0)
for i in range(-60, 18): box(stone, (EDGE - (0.42 if i % 2 else 0.27), -0.035, H + i * 0.62), (EDGE + 0.035, 0.3, H + i * 0.62 + 0.6), 0.012)
_b = box
for fl in range(-24, 3):
    box = _b if fl >= -5 else (lambda m, lo, hi, bev=0, *a: _b(m, lo, hi, 0))
    z = H + fl * 3.5 - 1.2; box(stone, (-14, -0.12, z - 0.62), (EDGE + 0.1, 0.05, z - 0.42), 0.02)
    for c in range(4):
        x = -1.75 - c * 2.3; box(stone, (x - 0.75, -0.16, z - 0.12), (x + 0.75, 0.05, z), 0.015); box(stone, (x - 0.72, -0.05, z + 1.85), (x + 0.72, 0.05, z + 2.08), 0.015); box(glass, (x - 0.6, -0.012, z), (x + 0.6, 0, z + 1.85), 0)
        for lo, hi in (((x - 0.6, z), (x - 0.53, z + 1.85)), ((x + 0.53, z), (x + 0.6, z + 1.85)), ((x - 0.6, z + 0.88), (x + 0.6, z + 0.96)), ((x - 0.6, z + 1.78), (x + 0.6, z + 1.85)), ((x - 0.6, z), (x + 0.6, z + 0.07))): box(frame, (lo[0], -0.05, lo[1]), (hi[0], 0, hi[1]), 0.004)
    for c in range(4):  # avenue side of our building
        y = 2.0 + c * 3.0; E_ = EDGE; box(stone, (E_ - 0.05, y - 0.85, z - 0.12), (E_ + 0.16, y + 0.85, z), 0); box(stone, (E_ - 0.05, y - 0.82, z + 1.85), (E_ + 0.05, y + 0.82, z + 2.08), 0); box(lit if (fl * 7 + c * 3) % 5 == 0 else glass, (E_, y - 0.7, z), (E_ + 0.012, y + 0.7, z + 1.85), 0)
        for a_, b_, c_, d2 in ((y - 0.7, y - 0.62, z, z + 1.85), (y + 0.62, y + 0.7, z, z + 1.85), (y - 0.04, y + 0.04, z, z + 1.85), (y - 0.7, y + 0.7, z + 0.88, z + 0.96)): box(frame, (E_, a_, c_), (E_ + 0.03, b_, d2), 0)
    box(stone, (EDGE - 0.05, -0.1, z - 0.615), (EDGE + 0.12, 14, z - 0.425), 0)
box = _b
for o_, a_, b_ in ((0.5, 10.6, 11.2), (0.85, 11.2, 12.0), (0.3, 7.7, 8.0)): box(stone, (-14 - o_, -o_, H + a_), (EDGE + o_, 14 + o_, H + b_), 0)
for k in range(27): box(stone, (-13.9 + k * 0.6, -0.42, H + 9.9), (-13.65 + k * 0.6, 0, H + 10.6), 0)
for k in range(24): box(stone, (EDGE, 0.1 + k * 0.6, H + 9.9), (EDGE + 0.42, 0.35 + k * 0.6, H + 10.6), 0)
if BACK:
    flush(); pile.clear()
    for o in C.objects: o.visible_camera = False
# Manhattan: avenues every 100 m (18 m wide), cross streets every 78 m (16 m wide), our building on the corner at (EDGE, 0)
import numpy as np
from mathutils import noise
asph = pbr('asphalt_02', 6, (0.62, 0.62, 0.68)); walk = pbr('concrete_pavement', 4, (0.95, 0.9, 0.84)); paint = flat('paint', (0.75, 0.75, 0.7), 0.7); yel = flat('yel', (0.8, 0.5, 0.05), 0.6)
AX = lambda i: 7 + 100 * i          # west kerb of avenue i (road AX..AX+18)
BY = lambda j: -4 + 78 * j          # south kerb of block j (block BY..BY+62)
box(asph, (-900, -400, -1), (1100, 1900, 0), 0)
masonry = [pbr('brick_wall_006', 3.2, c) for c in ((0.62, 0.46, 0.42), (0.5, 0.42, 0.4), (0.95, 0.82, 0.68), (0.8, 0.76, 0.72), (0.4, 0.27, 0.23))] + [flat('m%d' % i, c, 0.85, bump=0.3) for i, c in enumerate(((0.55, 0.47, 0.36), (0.38, 0.39, 0.42), (0.68, 0.62, 0.52), (0.45, 0.35, 0.27), (0.75, 0.72, 0.68)))]
curtain = [flat('g%d' % i, c, 0.08, metal=0.35, coat=1) for i, c in enumerate(((0.05, 0.16, 0.26), (0.03, 0.08, 0.12), (0.08, 0.2, 0.2), (0.16, 0.2, 0.25)))]; fin = flat('fin', (0.6, 0.62, 0.64), 0.35, metal=0.6); fdark = flat('fdark', (0.07, 0.07, 0.08), 0.4)
roofs = [flat('r%d' % i, c, 0.95, bump=0.4) for i, c in enumerate(((0.13, 0.13, 0.14), (0.3, 0.29, 0.28), (0.22, 0.17, 0.15), (0.45, 0.44, 0.42)))]; grass = flat('grass', (0.07, 0.17, 0.035), 0.95, bump=0.8); wood = flat('tank', (0.26, 0.15, 0.08), 0.9); vent = flat('vent', (0.5, 0.51, 0.52), 0.45, metal=0.7); green = flat('copper', (0.16, 0.4, 0.33), 0.6)
awn = [flat('a%d' % i, c, 0.7) for i, c in enumerate(((0.6, 0.03, 0.03), (0.02, 0.22, 0.1), (0.03, 0.1, 0.4), (0.8, 0.42, 0.03), (0.75, 0.7, 0.62), (0.35, 0.03, 0.2)))]; signs = [flat('sg%d' % i, c, emit=2.6) for i, c in enumerate(((1, 0.25, 0.08), (0.1, 0.6, 1), (1, 0.8, 0.2), (1, 0.1, 0.4), (0.3, 1, 0.5)))]
shop = flat('shop', (1, 0.72, 0.42), emit=2.4); blind = flat('blind', (0.5, 0.48, 0.44), 0.7)
W = {0: [], 1: [], 2: []}; rng = np.random.default_rng(5)
def windows(axis, at, a0, a1, z0, z1, w, wh, px, pz):
    """a grid of windows on one face; axis 0: face looks along y (varies in x), 1: looks along x"""
    n, m = int((a1 - a0 - 0.8) / px), int((z1 - z0) / pz)
    if n < 1 or m < 1: return
    off = a0 + (a1 - a0 - n * px + px - w) / 2; A, Z = np.meshgrid(off + np.arange(n) * px, z0 + np.arange(m) * pz); A, Z = A.ravel(), Z.ravel(); O = np.full_like(A, at)
    q = [np.stack((u, O, v) if axis == 0 else (O, u, v), 1) for u, v in ((A, Z), (A + w, Z), (A + w, Z + wh), (A, Z + wh))]; q = np.stack(q, 1); r_ = rng.random(len(A))
    for k, sel in ((0, r_ >= 0.2), (1, r_ < 0.06), (2, (r_ >= 0.06) & (r_ < 0.2))): W[k].append(q[sel])
def tank(x, y, z):
    for dx in (-1, 1):
        for dy in (-1, 1): box(fdark, (x + dx - 0.1, y + dy - 0.1, z), (x + dx + 0.1, y + dy + 0.1, z + 2.6), 0)
    stamp['tank'].append((x, y, z + 2.6))
def rooftop(x0, x1, y0, y1, h, near):
    h += 0.5
    r = random.choice(roofs); box(r, (x0 + 0.4, y0 + 0.4, h - 0.5), (x1 - 0.4, y1 - 0.4, h - 0.45), 0)
    if x1 - x0 < 9 or y1 - y0 < 9: return
    P = lambda m: (random.uniform(x0 + m, x1 - m), random.uniform(y0 + m, y1 - m)); x, y = P(4); box(random.choice(masonry), (x - 2.2, y - 2.6, h - 0.5), (x + 2.2, y + 2.6, h + 3), 0)
    if random.random() < 0.55: tank(*P(3), h - 0.5)
    if not near: return
    for _ in range(random.randint(3, 8)): x, y = P(2); w_, d_, k = random.uniform(0.6, 1.6), random.uniform(0.6, 2.2), random.uniform(0.7, 1.7); box(vent, (x - w_, y - d_, h - 0.45), (x + w_, y + d_, h - 0.45 + k), 0); box(fdark, (x - w_ * 0.7, y - d_ * 0.7, h - 0.45 + k), (x + w_ * 0.7, y + d_ * 0.7, h - 0.41 + k), 0)
    if random.random() < 0.35:
        x, y = P(4); box(grass, (x - 3, y - 3, h - 0.45), (x + 3, y + 3, h - 0.2), 0)
        for _ in range(4): stamp['tree'].append((x + random.uniform(-2.5, 2.5), y + random.uniform(-2.5, 2.5), h - 0.9, 0.45))
def shops(axis, at, a0, a1, s_):
    """lit shop windows, awnings and signs along the pavement; s_ = direction the shop looks (+1, -1)"""
    a = a0 + 0.6
    while a < a1 - 4:
        w_ = random.uniform(3.4, 6.5); e = min(a + w_, a1 - 0.6); R = lambda m, u0, u1, d0, d1, z0, z1: box(m, *(((u0, min(at + s_ * d0, at + s_ * d1), z0), (u1, max(at + s_ * d0, at + s_ * d1), z1)) if axis == 0 else ((min(at + s_ * d0, at + s_ * d1), u0, z0), (max(at + s_ * d0, at + s_ * d1), u1, z1))), 0)
        R(shop if random.random() < 0.7 else glass, a, e, 0, 0.12, 0.7, 3.2)
        if random.random() < 0.7: R(random.choice(awn), a - 0.1, e + 0.1, 0, 1.6, 3.2, 3.5)
        if random.random() < 0.35: R(random.choice(signs), a + 0.4, e - 0.4, 0, 0.35, 3.8, 4.6)
        a = e + 0.5
def tower(x0, x1, y0, y1, h, near, kind):
    faces = lambda X0, X1, Y0, Y1, z0, z1, *g: [windows(0, Y0 - 0.06, X0, X1, z0, z1, *g), windows(1, X0 - 0.06, Y0, Y1, z0, z1, *g), windows(1, X1 + 0.06, Y0, Y1, z0, z1, *g)] + ([windows(0, Y1 + 0.06, X0, X1, z0, z1, *g)] if near else [])
    if kind == 'glass':
        m = random.choice(curtain); f = random.choice((fin, fin, fdark)); box(m, (x0, y0, 0), (x1, y1, h), 0); st = 3.0 if near else 5.0
        for x in np.arange(x0, x1 + 0.1, st): box(f, (x - 0.12, y0 - 0.25, 5), (x + 0.12, y0, h + 1), 0)
        for y in np.arange(y0, y1 + 0.1, st):
            for x in (x0, x1): box(f, (x - 0.25, y - 0.12, 5), (x + 0.25, y + 0.12, h + 1), 0)
        for z in np.arange(8, h, 3.9 if near else 7.8): box(f, (x0 - 0.1, y0 - 0.1, z), (x1 + 0.1, y1 + 0.1, z + (0.35 if near else 0.7)), 0)
        rooftop(x0, x1, y0, y1, h, near); return
    m = random.choice(masonry); w_, wh, px, pz = random.choice(((1.2, 1.9, 2.5, 3.4), (1.7, 1.8, 2.9, 3.4), (1.0, 2.0, 2.0, 3.5), (2.4, 1.7, 3.3, 3.3)))
    if not near: w_, px = w_ * 1.4, px * 1.4
    steps = [(0, 0, 1.0)] if kind == 'plain' else [(0, 0, 0.55), (2.5, 0.55, 0.78), (5, 0.78, 0.92), (7.5, 0.92, 1.0)]
    for ins, a, b in steps:
        X0, X1, Y0, Y1 = x0 + ins, x1 - ins, y0 + ins, y1 - ins
        if X1 - X0 < 4 or Y1 - Y0 < 4: break
        z0, z1 = a * h, b * h; box(m, (X0, Y0, max(0, z0 - 1)), (X1, Y1, z1), 0); faces(X0, X1, Y0, Y1, z0 + (6 if a == 0 else 1.5), z1 - 1.5, w_, wh, px, pz); t_ = stone if random.random() < 0.7 else random.choice(masonry)
        box(t_, (X0 - 0.45, Y0 - 0.45, z1 - 1.1), (X1 + 0.45, Y1 + 0.45, z1 - 0.3), 0); rooftop(X0, X1, Y0, Y1, z1, near)
    box(stone, (x0 - 0.2, y0 - 0.2, 4.7), (x1 + 0.2, y1 + 0.2, 5.4), 0)
    if near and kind == 'plain' and random.random() < 0.5:  # fire escape
        a = random.uniform(y0 + 1, max(y0 + 1.1, y1 - 7))
        for x, s_ in ((x0, -1), (x1, 1)):
            for z in np.arange(8.6, h - 5, 3.4): box(fdark, (min(x, x + s_ * 1.2), a, z), (max(x, x + s_ * 1.2), a + 5, z + 0.12), 0); box(fdark, (x + s_ * 1.2 - 0.03, a, z + 0.9), (x + s_ * 1.2 + 0.03, a + 5, z + 0.98), 0)
stamp = {'tree': [], 'tank': []}
def deco(x, y, h):
    """tall Art Deco landmark with a spire"""
    for r_, a, b in ((26, 0, 0.2), (20, 0.2, 0.42), (15, 0.42, 0.78), (11, 0.78, 0.86), (7, 0.86, 0.92)):
        box(masonry[7], (x - r_, y - r_ * 0.8, a * h), (x + r_, y + r_ * 0.8, b * h), 0)
        for s_ in (-1, 1): windows(0, y + s_ * (r_ * 0.8 + 0.08), x - r_, x + r_, a * h + 5, b * h - 3, 1.6, 60 if False else 2.6, 3.0, 3.7); windows(1, x + s_ * (r_ + 0.08), y - r_ * 0.8, y + r_ * 0.8, a * h + 5, b * h - 3, 1.6, 2.6, 3.0, 3.7)
    cyl(vent, (x, y, h * 0.95), 4.5, h * 0.06, r2=1.6); cyl(vent, (x, y, h * 1.04), 0.9, h * 0.13, r2=0.1)
MINE = (-14.2, EDGE + 1.3, -0.1, 14.2)
for i in range(-6, 8):
    for j in range(-3, 21):
        bx0, bx1, by0, by1 = AX(i - 1) + 18, AX(i), BY(j), BY(j) + 62; box(walk, (bx0, by0, 0), (bx1, by1, 0.16), 0); d_ = math.hypot((bx0 + bx1) / 2, by0); near = d_ < 330 and -2 < i < 4
        y_ = [by0 + 4, by0 + 31 + random.uniform(-4, 4), by1 - 4]; first = (i, j) == (0, 0)
        if first: y_ = [0, 14.2, by1 - 4]
        for r_ in range(2):
            x = bx1 - 4 if not first or r_ else -14.2
            while x > bx0 + 9:
                w_ = random.uniform(13, 27); x0 = max(bx0 + 4, x - w_); x0 = bx0 + 4 if x0 - bx0 - 4 < 9 else x0; close = abs(i) < 2 and j < 3
                if j < 0 or (i < 1 and j < 3 and not close): h = random.uniform(22, 62)
                elif close: h = random.uniform(26, 74)
                else: h = random.uniform(30, 95) if random.random() < 0.62 else random.uniform(95, 150 + min(130, d_ * 0.22))
                kind = 'glass' if random.random() < (0.12 if h < 60 else 0.42) else 'deco' if h > 60 and random.random() < 0.6 else 'plain'
                tower(x0 + 0.15, x, y_[r_] + (0 if r_ == 0 else 0.15), y_[r_ + 1], h, near, kind); x = x0
        if near:
            for s_, x in ((1, bx1 - 4), (-1, bx0 + 4)): shops(1, x, by0 + (18 if first else 4), by1 - 4, s_)
            shops(0, by0 + 4, bx0 + 4, bx1 - (22 if first else 4), -1); shops(0, by1 - 4, bx0 + 4, bx1 - 4, 1)
        if d_ < 620:
            for x in (bx0 + 1.3, bx1 - 1.3):
                for y in np.arange(by0 + 5, by1 - 3, 8.5): stamp['tree'].append((x, y + random.uniform(-1, 1), 0.16, random.uniform(0.8, 1.25))) if random.random() < 0.8 else None
            for y in (by0 + 1.2, by1 - 1.2):
                for x in np.arange(bx0 + 7, bx1 - 5, 10): stamp['tree'].append((x + random.uniform(-1, 1), y, 0.16, random.uniform(0.7, 1.1))) if random.random() < 0.7 else None
deco(74, 505, 330); deco(-60, 860, 280); tower(28, 62, 330, 366, 215, False, 'glass'); tower(-52, -18, 262, 292, 190, False, 'glass'); tower(120, 160, 200, 240, 170, False, 'deco')
V_ = {'kerbx': (17.5, -29.5), 'walk': (26.9, -60)}
clothes = [flat('c%d' % i, c, 0.8) for i, c in enumerate(((0.6, 0.05, 0.05), (0.05, 0.1, 0.4), (0.7, 0.7, 0.68), (0.04, 0.04, 0.05), (0.75, 0.45, 0.05), (0.1, 0.35, 0.2)))]; skin = flat('skin', (0.55, 0.33, 0.22), 0.7)
# street-level views: no simple figures or trees near the camera, outer lane left free (script 003)
CLEAR = {'curb': (22, -14, 22), 'lane': (24, -24, 26), 'kerbx': (24, -24, 24), 'walk': (27, -52, 26), 'ave': (16, -44, 30)}.get(VIEW, (0, 0, -1)); LOW = VIEW in ('curb', 'lane', 'kerbx', 'ave')
def person(x, y):
    if math.hypot(x - CLEAR[0], y - CLEAR[1]) < CLEAR[2]: return  # too near for simple figures
    m = random.choice(clothes); box(m, (x - 0.24, y - 0.16, 0.16), (x + 0.24, y + 0.16, 1.5), 0); box(skin, (x - 0.13, y - 0.13, 1.5), (x + 0.13, y + 0.13, 1.8), 0)
# lanes, crossings, traffic, people
paints = [flat('car%d' % i, c, 0.25, coat=1) for i, c in enumerate(((0.9, 0.52, 0.01), (0.9, 0.52, 0.01), (0.9, 0.52, 0.01), (0.6, 0.6, 0.62), (0.05, 0.05, 0.06), (0.5, 0.03, 0.03), (0.05, 0.13, 0.35), (0.8, 0.8, 0.78)))]; tails = [flat('tail%d' % i, c, emit=5) for i, c in enumerate(((1, 0.9, 0.7), (1, 0.05, 0.02)))]; bus = flat('bus', (0.75, 0.78, 0.82), 0.3, coat=1); busb = flat('busb', (0.03, 0.15, 0.5), 0.3, coat=1)
def car(x, y, ax, back, draw=True):
    """ax 0: drives along y, 1: along x"""
    B_ = lambda m, a0, a1, l0, l1, z0, z1: box(m, *(((x + a0, y + l0, z0), (x + a1, y + l1, z1)) if ax == 0 else ((x + l0, y + a0, z0), (x + l1, y + a1, z1))), 0) if draw else None
    if random.random() < 0.05: B_(bus, -1.25, 1.25, -5.8, 5.8, 0.4, 3.1); B_(glass, -1.28, 1.28, -5.5, 5.5, 1.5, 2.4); B_(busb, -1.29, 1.29, -5.82, 5.82, 0.8, 1.3); return 9
    m = random.choice(paints); B_(m, -0.92, 0.92, -2.3, 2.3, 0.35, 0.95); B_(glass, -0.8, 0.8, -1.25, 1.0, 0.95, 1.4); B_(m, -0.7, 0.7, -0.9, 0.7, 1.38, 1.48)
    for s_ in (-0.6, 0.6): B_(tails[back], s_ - 0.2, s_ + 0.2, -2.34, -2.28, 0.6, 0.78); B_(tails[1 - back], s_ - 0.2, s_ + 0.2, 2.28, 2.34, 0.6, 0.78)
    return 0
for i in range(-2, 4):
    x = AX(i); top_ = 900 if i in (0, 1) else 420
    for y in np.arange(-240, top_, 4.4):
        for k in (4.5, 13.5): box(paint, (x + k - 0.08, y, 0), (x + k + 0.08, y + 2, 0.015), 0)
    for k in (8.8, 9.2): box(yel, (x + k - 0.07, -240, 0), (x + k + 0.07, top_, 0.015), 0)
    for lane, k in enumerate((2.3, 6.7, 11.3, 15.7)):
        y = -230 + lane * 3
        while y < top_: y += car(x + k + random.uniform(-0.2, 0.2), y, 0, int(lane > 1), not ('--plate' in sys.argv and (lane in (1, 2) or LOW and lane == 3 and i == 0 and y < 60 or VIEW == 'ave' and i == 0 and y < 40))) + random.uniform(5.6, 6.6 + 14 * random.random())
for j in range(-3, 9):
    y = BY(j) - 16
    for i in range(-2, 4):
        for k in range(9):
            for yy in (y - 3.6, y + 16.4 - 0.2): box(paint, (AX(i) + 0.9 + k * 1.9, yy, 0), (AX(i) + 1.9 + k * 1.9, yy + 3.2, 0.018), 0)
        for k in range(8):
            for xx in (AX(i) - 3.6, AX(i) + 18.4): box(paint, (xx, y + 0.6 + k * 1.95, 0), (xx + 3.2, y + 1.6 + k * 1.95, 0.018), 0)
    for lane, k in enumerate((1.4, 5.6, 10.4, 14.6)):
        x = -220 + lane * 5
        while x < 330: x += (car(x, y + k, 1, int(lane > 1)) if not any(AX(i) - 6 < x < AX(i) + 24 for i in range(-3, 5)) else 0) + random.uniform(5.6, 7 + (6 if lane in (0, 3) else 22) * random.random())
for _ in range(2600):
    i, j = random.choice((-1, 0, 0, 0, 1, 1, 1, 2)), random.choice((-1, 0, 0, 0, 0, 1, 1, 2, 3, 4)); bx0, bx1, by0, by1 = AX(i - 1) + 18, AX(i), BY(j), BY(j) + 62
    if random.random() < 0.5: person(random.choice((bx0 + random.uniform(0.6, 3.6), bx1 - random.uniform(0.6, 3.6))), random.uniform(by0, by1))
    else: person(random.uniform(bx0, bx1), random.choice((by0 + random.uniform(0.6, 3.6), by1 - random.uniform(0.6, 3.6))))
def mesh(name, vs, fs, m): me = bpy.data.meshes.new(name); me.from_pydata(vs, [], fs); me.materials.append(m); C.objects.link(bpy.data.objects.new(name, me)); return me
for k, m in ((0, glass), (1, lit), (2, blind)): q = np.concatenate(W[k]); mesh('win%d' % k, q.reshape(-1, 3).tolist(), np.arange(len(q) * 4).reshape(-1, 4).tolist(), m)
def multiply(o, items, m):
    v = np.array([p.co[:] for p in o.data.vertices]); f = [tuple(p.vertices) for p in o.data.polygons]; vs = np.concatenate([v * k + np.array(p) for p, k in items]); bpy.data.objects.remove(o); me = mesh('many', vs.tolist(), [tuple(n * len(v) + a for a in g) for n in range(len(items)) for g in f], m)
if VIEW == 'lane': stamp['tree'] = [q for q in stamp['tree'] if math.hypot(q[0] - 23, q[1] + 32) > 9]
if VIEW in ('kerbx', 'walk'): stamp['tree'] = [q for q in stamp['tree'] if math.hypot(q[0] - V_[VIEW][0], q[1] - V_[VIEW][1]) > 7]
if VIEW == 'curb': stamp['tree'] = [q for q in stamp['tree'] if math.hypot(q[0] - 26, q[1] + 33) > 26]
for k_ in range(3):  # three leaf greens
    o = ball(green, (0, 0, 0), 1.0); bpy.data.objects.remove(o); bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=3, radius=1.0); o = bpy.context.object
    for p in o.data.vertices: p.co *= 1 + 0.32 * noise.noise(p.co * 2.3 + Vector((k_ * 9, 0, 0)))
    multiply(o, [((x, y, z + 4.2 * q), 2.1 * q) for x, y, z, q in stamp['tree'][k_::3]], flat('leaf%d' % k_, ((0.05, 0.13, 0.02), (0.09, 0.18, 0.03), (0.16, 0.16, 0.03))[k_], 0.8, bump=1.0))
for x, y, z, q in stamp['tree']: box(wood, (x - 0.12, y - 0.12, z), (x + 0.12, y + 0.12, z + 3 * q), 0)
o = cyl(wood, (0, 0, 0), 1.7, 3.4, v=16); bpy.ops.object.transform_apply(location=True); multiply(o, [((x, y, z + 1.7), 1) for x, y, z in stamp['tank']], wood); o = cyl(wood, (0, 0, 0), 1.95, 1.3, r2=0.05, v=16); multiply(o, [((x, y, z + 4.05), 1) for x, y, z in stamp['tank']], fdark)
print('CITY', len(stamp['tree']), 'trees', sum(len(q) for k in W for q in W[k]), 'windows', sum(len(v[1]) // 8 for v in pile.values()), 'boxes')
# life on our own wall: a lit window, an air conditioner, flower boxes
z = -500 if BACK else H - 1.2; box(vent, (-2.1, -0.55, z - 3.5 + 0.02), (-1.4, -0.02, z - 3.5 + 0.5), 0.02); box(fdark, (-2.05, -0.56, z - 3.5 + 0.08), (-1.45, -0.55, z - 3.5 + 0.44), 0)
for c, z_ in ((-1.75, z), (-4.05, z - 3.5), (-6.35, z + 3.5), (-1.75, z - 7)):
    box(wood, (c - 0.6, -0.34, z_), (c + 0.6, -0.14, z_ + 0.2), 0.01)
    for n in range(16): ball(random.choice((clothes[0], clothes[4], grass, grass, signs[3] if False else clothes[2])), (c - 0.55 + n * 0.073, -0.24 + random.uniform(-0.06, 0.06), z_ + 0.23 + random.uniform(0, 0.09)), random.uniform(0.04, 0.065))
if VIEW in ('roof', 'roofl', 'ledge', 'banner'):  # the roof of our building, dressed
    R = H + 12; tar = pbr('asphalt_02', 3, (0.85, 0.8, 0.78)); box(tar, (-14, 0, R), (EDGE, 14, R + 0.03), 0)
    for lo, hi in (((-14.3, 13.7, R), (EDGE + 0.3, 14.1, R + 0.75)), ((EDGE - 0.1, -0.2, R), (EDGE + 0.3, 14.1, R + 0.75)), ((-14.3, -0.2, R), (-13.9, 14.1, R + 0.75))): box(brick, lo, hi, 0.01); box(stone, (lo[0] - 0.08, lo[1] - 0.08, R + 0.75), (hi[0] + 0.08, hi[1] + 0.08, R + 0.87), 0.02)
    box(brick, (-13.5, 7.5, R), (-9.5, 13, R + 2.9), 0.02); box(stone, (-13.7, 7.3, R + 2.9), (-9.3, 13.2, R + 3.1), 0.02); box(green, (-12.2, 7.44, R + 0.03), (-11.1, 7.52, R + 2.15), 0.01); ball(lit, (-11.65, 7.38, R + 2.45), 0.09)
    for x, y, k in ((-7.6, 11.6, 1.0), (-5.6, 11.9, 0.8)):
        box(vent, (x - 0.75 * k, y - 0.6 * k, R + 0.2), (x + 0.75 * k, y + 0.6 * k, R + 0.2 + 1.1 * k), 0.03); [box(fdark, (x - 0.66 * k, y - 0.62 * k, R + 0.32 + q * 0.13 * k), (x + 0.66 * k, y - 0.6 * k, R + 0.38 + q * 0.13 * k), 0) for q in range(7)]; box(fdark, (x - 0.8 * k, y - 0.5 * k, R), (x + 0.8 * k, y + 0.5 * k, R + 0.2), 0)
    pipe(vent, [(-9.4, 9, R + 0.25), (-8.6, 9, R + 0.25), (-8.6, 11.4, R + 0.25)], 0.09); [(cyl(vent, (x, y, R + 0.45), 0.13, 0.9), cyl(vent, (x, y, R + 0.98), 0.22, 0.2, r2=0.05)) for x, y in ((-3.2, 12.7), (0.4, 9.8), (-12.8, 4.6))]
    for i in range(9): box(wood, (-0.2 + 0.0 * i, 11.2 + i * 0.16, R + 0.42), (1.2, 11.33 + i * 0.16, R + 0.46), 0.004) if i < 4 else None
    [box(wood, (x, y, R), (x + 0.08, y + 0.08, R + 0.42), 0) for x in (-0.15, 1.05) for y in (11.25, 11.72)]
    for x, y in ((-0.6, 13.1), (0.6, 13.15), (1.2, 7.0)): box(wood, (x - 0.35, y - 0.25, R), (x + 0.35, y + 0.25, R + 0.4), 0.02); [ball(random.choice((grass, clothes[0], clothes[4], grass)), (x + random.uniform(-0.3, 0.3), y + random.uniform(-0.2, 0.2), R + 0.42 + random.uniform(0, 0.16)), random.uniform(0.07, 0.13)) for _ in range(22)]
if VIEW == 'banner':  # the same roof with a picnic, a tea table, string lights and a water tank: the parts of the channel banner only a TV shows
    def put(n, x, y, z=0.03, rz=0.0, size=None):  # size: height in metres, standing on z
        a = set(bpy.data.objects); e = ph(n, (0, 0, 0), rz); bpy.context.view_layer.update(); vs = [o.matrix_world @ Vector(q) for o in bpy.data.objects if o not in a and o.type == 'MESH' for q in o.bound_box]
        lo = [min(v[k] for v in vs) for k in range(3)]; hi = [max(v[k] for v in vs) for k in range(3)]; k = size / (hi[2] - lo[2]) if size else 1; e.scale = (k,) * 3; e.location = (x - k * (lo[0] + hi[0]) / 2, y - k * (lo[1] + hi[1]) / 2, R + z - k * lo[2]); print('PUT', n, [round(k * (hi[q] - lo[q]), 2) for q in range(3)]); return R + z + k * (hi[2] - lo[2])
    red, cream = flat('blred', (0.55, 0.05, 0.05), 0.9), flat('blcream', (0.85, 0.78, 0.66), 0.9)
    for i in range(10):  # picnic blanket
        for j in range(7): box(red if (i + j) % 2 else cream, (-7.9 + i * 0.2, 4.55 + j * 0.2, R + 0.03), (-7.9 + i * 0.2 + 0.2, 4.55 + j * 0.2 + 0.2, R + 0.045), 0)
    put('wicker_basket_01', -7.4, 5.55, 0.045, 0.4, 0.3); put('throw_pillows_01', -6.35, 5.5, 0.045, 0.5); b = put('wooden_bowl_01', -6.75, 5.0, 0.045, 0, 0.11)
    for x, y in ((-6.82, 5.0), (-6.7, 5.06), (-6.71, 4.93)): put('lemon', x, y, 0.1, x * 9)
    put('food_apple_01', -7.05, 4.8, 0.045)
    t = put('dining_table', -2.3, 4.75, 0.03, 0.15, 0.75) - R; put('tea_set_01', -2.4, 4.75, t); put('potted_plant_04', -1.85, 4.95, t)
    put('painted_wooden_chair_01', -2.2, 5.9, 0.03, 3.3); put('painted_wooden_chair_01', -1.15, 6.0, 0.03, 2.9); put('wooden_stool_01', -4.0, 3.75)
    put('potted_plant_02', -8.6, 5.3, size=1.0); put('fern_02', -9.0, 6.3, size=0.7); put('potted_plant_02', 0.6, 8.3, size=1.1); put('fern_02', 0.9, 9.6, size=0.7); put('periwinkle_plant', -8.2, 4.4, size=0.35)
    put('cardboard_box_01', -1.5, 12.6, size=0.4)
    cx, cy = -10.5, 11.3; [box(fdark, (cx + a * 0.55 - 0.05, cy + b * 0.55 - 0.05, R + 3.1), (cx + a * 0.55 + 0.05, cy + b * 0.55 + 0.05, R + 3.6), 0) for a in (-1, 1) for b in (-1, 1)]
    cyl(wood, (cx, cy, R + 4.15), 0.8, 1.1); cyl(fdark, (cx, cy, R + 5.0), 0.9, 0.6, r2=0.05); [cyl(fdark, (cx, cy, R + 3.75 + q * 0.38), 0.815, 0.03) for q in range(3)]
    bulbs = [flat('bulb%d' % i, c, 0.3, emit=2.2) for i, c in enumerate(((1, 0.72, 0.25), (1, 0.25, 0.2), (0.25, 0.8, 0.6), (1, 0.5, 0.1), (0.4, 0.65, 1)))]
    for x, y in ((1.5, 6.6), (1.5, 12.2)): cyl(fdark, (x, y, R + 2.0), 0.035, 3.7)
    for n, (a, b, sag) in enumerate((((-9.5, 7.6, 3.3), (1.5, 6.6, 3.8), 0.75), ((-9.5, 9.5, 3.3), (1.5, 12.2, 3.8), 0.7))):
        pts = [(a[0] + (b[0] - a[0]) * k / 30, a[1] + (b[1] - a[1]) * k / 30, R + a[2] + (b[2] - a[2]) * k / 30 - sag * 4 * (k / 30) * (1 - k / 30)) for k in range(31)]; pipe(fdark, pts, 0.012)
        for k in range(1, 30): q = pts[k]; cyl(fdark, (q[0], q[1], q[2] - 0.05), 0.022, 0.07); ball(bulbs[(k + n * 2) % 5], (q[0], q[1], q[2] - 0.13), 0.06)
light('SUN', (-46, -66, 60), 6.2, (1, 0.8, 0.58), 0.009, (0, 0, 0))
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; t = w.node_tree; bg = next(n for n in t.nodes if n.type == 'BACKGROUND'); N_ = t.nodes.new; g = N_('ShaderNodeTexCoord'); sp = N_('ShaderNodeSeparateXYZ'); rp = N_('ShaderNodeValToRGB'); t.links.new(g.outputs['Generated'], sp.inputs[0]); t.links.new(sp.outputs[2], rp.inputs[0])
e = rp.color_ramp.elements; e[0].color = (0.95, 0.86, 0.76, 1); e[0].position = 0.0; e[1].position = 0.55; e[1].color = (0.07, 0.24, 0.7, 1); q_ = e.new(0.1); q_.color = (0.5, 0.68, 0.95, 1)
mp = N_('ShaderNodeMapping'); mp.inputs['Scale'].default_value = (2.2, 2.2, 7); nz = N_('ShaderNodeTexNoise'); nz.inputs['Scale'].default_value = 1.5; nz.inputs['Detail'].default_value = 9; nz.inputs['Roughness'].default_value = 0.58; cr = N_('ShaderNodeValToRGB'); cr.color_ramp.elements[0].position = 0.5; cr.color_ramp.elements[1].position = 0.68; mx = N_('ShaderNodeMix'); mx.data_type = 'RGBA'; mx.inputs[7].default_value = (1.25, 1.18, 1.12, 1)
for a_, b_ in ((g.outputs['Generated'], mp.inputs[0]), (mp.outputs[0], nz.inputs[0]), (nz.outputs[0], cr.inputs[0]), (cr.outputs[0], mx.inputs[0]), (rp.outputs[0], mx.inputs[6]), (mx.outputs[2], bg.inputs[0])): t.links.new(a_, b_)
bg.inputs[1].default_value = 1.35
# view: camera, aim, lens; Een's feet are at (0.35, 0, H - 1)
V = {'cling': dict(p=(-0.75, -3.0, H + 1.75), a=(1.35, 0.6, H - 0.15), lens=20, f=8, sub=(0.35, -0.09, H - 1.0)),
     'down': dict(p=(0.9, -1.5, H + 3.0), a=(2.2, 1.6, H - 9), lens=16, f=11, sub=(0.35, -0.09, H - 1.0)),
     'up': dict(p=(0.9, -1.7, H - 3.2), a=(0.2, 0.3, H + 1.6), lens=18, f=11, sub=(0.35, -0.09, H - 1.0)),
     'face': dict(p=(0.02, -1.25, H + 0.62), a=(0.62, 0.3, H + 0.3), lens=24, f=6, sub=(0.35, -0.09, H - 1.0)),
     'brickm': dict(p=(0.62, -0.62, H - 0.02), a=(0.4, 0.0, H + 0.02), lens=24, f=11, sub=(0.4, -0.02, H)),
     'curb': dict(p=(26.0, -33.0, 1.5), a=(15.5, 6, 4.6), lens=22, f=16, sub=(26, -24, 0.16)),
     'lane': dict(p=(24.2, -31.5, 1.3), a=(22.5, 0, 2.2), lens=26, f=16, sub=(24, -26, 0.16)),
     'kerbx': dict(p=(17.5, -29.5, 1.5), a=(28, -24.5, 1.5), lens=24, f=16, sub=(24, -26, 0.16)),
     'walk': dict(p=(26.9, -60, 1.5), a=(27.2, -20, 2.2), lens=24, f=16, sub=(27, -55, 0.16)),
     'ave': dict(p=(16, -60, 1.25), a=(16, 40, 6), lens=20, f=16, sub=(16, -50, 0)),
     'roof': dict(p=(-6.2, 1.4, H + 13.75), a=(-2.2, 22, H + 12.3), lens=24, f=16, sub=(0, 6, H + 12)),
     'banner': dict(p=(-6.2, 1.4, H + 13.75), a=(-2.2, 22, H + 12.3), lens=24 * 0.72, f=60, sub=(0, 6, H + 12)),
     'roofl': dict(p=(-4.6, 2.6, H + 12.3), a=(-2.6, 13, H + 13.2), lens=22, f=16, sub=(0, 6, H + 12)),
     'swing': dict(p=(16, -46, 60), a=(16, 60, 54), lens=22, f=16, sub=(16, -30, 60)),
     'canyon': dict(p=(20.5, -10, 1.3), a=(14, 16, 26), lens=17, f=16, sub=(16, -5, 0)),
     'far': dict(p=(14.5, -19, H + 4), a=(4.6, 3, H + 1.2), lens=26, f=16, sub=(0.35, -0.09, H - 1.0))}[VIEW or 'cling']
flush()
if '--plate' not in sys.argv and VIEW != 'banner': card('cling', PB, V['sub'], 1.72, None, emit=0.1)
if '--plate' in sys.argv: plate(V, 0.5, OUT, 0.72)
else: shoot(V); render(0.5)
