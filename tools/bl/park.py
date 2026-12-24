"""City park in late sun (script 003): --view bench | benchw (wide) | path | fount (round fountain) | pitch (from the air: two football pitches and a wide bend)"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
import numpy as np
grass = pbr('leafy_grass', 2.6, (0.85, 1.0, 0.6)); gravel = pbr('gravel_floor', 2.2, (1.0, 0.88, 0.72)); stone = flat('stone', (0.62, 0.56, 0.47), 0.75, bump=0.5); wood = pbr('oak_veneer_01', 0.9, (0.6, 0.36, 0.2)); iron = flat('iron', (0.03, 0.04, 0.04), 0.4); bark = flat('bark', (0.12, 0.075, 0.045), 0.95, bump=1.5); lamp = flat('lamp', (1, 0.8, 0.5), emit=5); white = flat('wht', (0.85, 0.85, 0.82), 0.7)
leaf = [flat('lf%d' % i, c, 0.75, bump=1.0) for i, c in enumerate(((0.09, 0.2, 0.03), (0.17, 0.28, 0.04), (0.42, 0.3, 0.05), (0.5, 0.2, 0.04)))]
def mesh(vs, fs, m): me = bpy.data.meshes.new('q'); me.from_pydata(vs, [], fs); me.materials.append(m); o = bpy.data.objects.new('q', me); C.objects.link(o); return o
rng = np.random.default_rng(3)
def tree(x, y, s=1.0, k=None, n=2600):
    cyl(bark, (x, y, 1.5 * s), 0.2 * s, 3.0 * s, r2=0.13 * s, v=14)
    for a in range(5): b = a * 1.26 + x; pipe(bark, [(x, y, 2.6 * s), (x + 0.5 * s * math.cos(b), y + 0.5 * s * math.sin(b), 3.4 * s), (x + 1.4 * s * math.cos(b), y + 1.4 * s * math.sin(b), 4.6 * s)], 0.055 * s)
    # leaves: many small quads in a few round clumps
    cl_ = rng.normal(0, 1, (13, 3)) * (1.25, 1.25, 0.8) * s + (x, y, 4.7 * s); c = cl_[rng.integers(0, 13, n)]; d = rng.normal(0, 1, (n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; p = c + d * (rng.random((n, 1)) ** 0.4) * 1.0 * s
    u = rng.normal(0, 1, (n, 3)); u /= np.linalg.norm(u, axis=1)[:, None]; v = np.cross(u, d); v /= np.linalg.norm(v, axis=1)[:, None] + 1e-6; r = 0.12 * s; q = np.stack((p - u * r, p + v * r * 0.6, p + u * r, p - v * r * 0.6), 1).reshape(-1, 3)
    mesh(q.tolist(), np.arange(n * 4).reshape(-1, 4).tolist(), leaf[k if k is not None else int(rng.integers(0, 3))])
def blades(x0, x1, y0, y1, n, skip=lambda x, y: False):
    xy = rng.random((n, 2)) * (x1 - x0, y1 - y0) + (x0, y0); xy = xy[[not skip(a, b) for a, b in xy]]; n = len(xy); a = rng.random(n) * 6.28; w = 0.008; h = rng.uniform(0.04, 0.12, n); L = rng.normal(0, 0.03, (n, 2)); o = np.zeros(n)
    A = np.stack((xy[:, 0] - w * np.cos(a), xy[:, 1] - w * np.sin(a), o), 1); B = np.stack((xy[:, 0] + w * np.cos(a), xy[:, 1] + w * np.sin(a), o), 1); T = np.stack((xy[:, 0] + L[:, 0], xy[:, 1] + L[:, 1], h), 1); mesh(np.stack((A, B, T), 1).reshape(-1, 3).tolist(), np.arange(n * 3).reshape(-1, 3).tolist(), leaf[1])
def lamppost(x, y): cyl(iron, (x, y, 1.5), 0.045, 3.0); cyl(iron, (x, y, 0.15), 0.1, 0.3, r2=0.05); ball(lamp, (x, y, 3.12), 0.15); cyl(iron, (x, y, 3.3), 0.17, 0.09, r2=0.03)
def bench(x, y, w=2.6):
    for i in range(4): box(wood, (x - w / 2, y - 0.2 + i * 0.115, 0.43), (x + w / 2, y - 0.105 + i * 0.115, 0.465), 0.008)
    for i in range(3): box(wood, (x - w / 2, y + 0.27 + i * 0.03, 0.58 + i * 0.13), (x + w / 2, y + 0.3 + i * 0.03, 0.68 + i * 0.13), 0.008)
    for s in (-1, 0, 1): X = x + s * (w / 2 - 0.15); pipe(iron, [(X, y - 0.18, 0), (X, y - 0.16, 0.42), (X, y + 0.24, 0.42), (X, y + 0.36, 1.0)], 0.022); pipe(iron, [(X, y + 0.24, 0.42), (X, y + 0.3, 0)], 0.022)
def skyline(y, n, x0, x1):
    ms = [flat('b%d' % i, c, 0.8) for i, c in enumerate(((0.5, 0.42, 0.36), (0.36, 0.38, 0.44), (0.62, 0.52, 0.42), (0.28, 0.32, 0.4)))]; wi = flat('wi', (1, 0.75, 0.42), emit=1.2); gl = flat('gl', (0.12, 0.17, 0.26), 0.1, coat=1)
    for i in range(n):
        x = x0 + (x1 - x0) * i / n; w = random.uniform(9, 17); h = random.uniform(16, 60); Y = y + random.uniform(0, 45); box(random.choice(ms), (x, Y, 0), (x + w, Y + 12, h), 0); box(random.choice(ms), (x + 2, Y + 2, h), (x + w - 2, Y + 10, h + random.uniform(2, 12)), 0)
        vs = {0: [], 1: []}
        for zz in np.arange(3, h - 2, 3.4):
            for xx in np.arange(x + 1, x + w - 1.8, 2.5): vs[int(random.random() < 0.13)] += [(xx, Y - 0.05, zz), (xx + 1.4, Y - 0.05, zz), (xx + 1.4, Y - 0.05, zz + 1.9), (xx, Y - 0.05, zz + 1.9)]
    for k, m in ((0, gl), (1, wi)): mesh(vs[k], [(j, j + 1, j + 2, j + 3) for j in range(0, len(vs[k]), 4)], m) if vs[k] else None
if VIEW == 'pitch':
    box(pbr('leafy_grass', 14, (0.62, 0.95, 0.38)), (-900, -900, -1), (900, 900, 0), 0); asph = pbr('asphalt_02', 6, (0.55, 0.55, 0.6)); g2 = pbr('leafy_grass', 9, (0.45, 0.85, 0.35)); g3 = pbr('leafy_grass', 9, (0.6, 1.05, 0.45))
    for k in (0, 1):  # two pitches end to end, 105 x 68
        x0 = -107 + k * 109; [box(g2 if i % 2 else g3, (x0 + i * 10.5, -34, 0), (x0 + (i + 1) * 10.5, 34, 0.1), 0) for i in range(10)]; W_ = 0.55
        for lo, hi in (((x0, -34), (x0 + 105, -34 + W_)), ((x0, 34 - W_), (x0 + 105, 34)), ((x0, -34), (x0 + W_, 34)), ((x0 + 105 - W_, -34), (x0 + 105, 34)), ((x0 + 52.2, -34), (x0 + 52.8, 34)), ((x0, -20), (x0 + 16.5, -20 + W_)), ((x0, 20 - W_), (x0 + 16.5, 20)), ((x0 + 16, -20), (x0 + 16.5, 20)), ((x0 + 88.5, -20), (x0 + 105, -20 + W_)), ((x0 + 88.5, 20 - W_), (x0 + 105, 20)), ((x0 + 88.5, -20), (x0 + 89, 20))): box(white, (*lo, 0.1), (*hi, 0.16), 0)
        bpy.ops.mesh.primitive_torus_add(location=(x0 + 52.5, 0, 0.1), major_radius=9.15, minor_radius=0.28, major_segments=96); bpy.context.object.data.materials.append(white); [(box(white, (x0 + s, -3.7, 0), (x0 + s + 0.3, -3.4, 2.4), 0), box(white, (x0 + s, 3.4, 0), (x0 + s + 0.3, 3.7, 2.4), 0), box(white, (x0 + s, -3.7, 2.2), (x0 + s + 0.3, 3.7, 2.5), 0)) for s in (0, 105)]
    R0 = 235; vs = []  # the bend: radius 235 m, round the pitches
    for i in range(181): a = math.pi * i / 180; vs += [((R0 - 5) * math.cos(a), -60 + (R0 - 5) * math.sin(a), 0.06), ((R0 + 5) * math.cos(a), -60 + (R0 + 5) * math.sin(a), 0.06)]
    mesh(vs, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(180)], asph); [box(asph, (s * R0 - 5, -900, 0), (s * R0 + 5, -60, 0.06), 0) for s in (-1, 1)]
    # trees seen from the air: solid lumpy crowns, a few meshes used many times
    import bmesh; random.seed(4); gr = [flat('ag%d' % i, c, 0.9, bump=2) for i, c in enumerate(((0.05, 0.17, 0.03), (0.09, 0.24, 0.035), (0.14, 0.29, 0.04), (0.42, 0.27, 0.04), (0.45, 0.16, 0.03)))]; crowns = []
    for j in range(15):
        bm = bmesh.new()
        for i in range(12):
            c = rng.normal(0, 1, 3) * (1.9, 1.9, 1.0) + (0, 0, 6.2); r = rng.uniform(1.5, 2.6)
            for v in bmesh.ops.create_icosphere(bm, subdivisions=3, radius=1)['verts']: v.co = Vector(c) + v.co * r * (0.82 + 0.34 * rng.random())
        for v in bmesh.ops.create_cone(bm, segments=8, radius1=0.45, radius2=0.3, depth=5, cap_ends=False)['verts']: v.co.z += 2.5
        me = bpy.data.meshes.new('crown'); bm.to_mesh(me); bm.free(); me.materials.append(gr[(0, 1, 2, 1, 0, 3, 1, 2, 0, 1, 4, 2, 1, 0, 3)[j]]); crowns.append(me)
    def air(x, y, k): o = bpy.data.objects.new('t', random.choice(crowns)); o.location = (x, y, -0.4); o.rotation_euler = (0, 0, random.uniform(0, 6.28)); o.scale = (k, k, k * random.uniform(0.9, 1.25)); C.objects.link(o)
    lake = lambda x, y: ((x + 170) / 62) ** 2 + ((y - 290) / 34) ** 2; paths = (lambda x: 95 + 26 * math.sin(x / 60), lambda x: -92 + 18 * math.sin(x / 45 + 1)); n = 0
    vs = [(-170 + 60 * math.cos(i / 48 * math.tau) * (1 + 0.1 * math.sin(3 * i / 48 * math.tau)), 290 + 32 * math.sin(i / 48 * math.tau), 0.12) for i in range(48)]; mesh(vs, [tuple(range(48))], flat('lake', (0.05, 0.22, 0.32), 0.04, coat=1))
    for f in paths:
        vs = []; [vs.extend(((x, f(x) - 2, 0.05), (x, f(x) + 2, 0.05))) for x in range(-225, 226, 5)]; mesh(vs, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(90)], flat('sand', (0.62, 0.5, 0.34), 0.95))
    groves = [(random.uniform(-430, 430), random.uniform(-250, 440), random.uniform(18, 55)) for _ in range(75)]
    while n < 2600:
        g = random.choice(groves); x, y = random.gauss(g[0], g[2]), random.gauss(g[1], g[2] * 0.7); r = math.hypot(x, y + 60)
        if abs(x) > 460 or y > 455 or (abs(r - R0) < 14 and y > -60) or (abs(x) < 122 and abs(y) < 46) or (y < -55 and abs(abs(x) - R0) < 14) or lake(x, y) < 1.35 or any(abs(y - f(x)) < 6 for f in paths) and abs(x) < R0: continue
        air(x, y, random.uniform(0.9, 1.7)); n += 1
    dash = flat('dash', (0.9, 0.88, 0.75), 0.7)
    for i in range(0, 180, 4): t0, t1 = math.pi * i / 180, math.pi * (i + 1.6) / 180; mesh([((R0 + d) * math.cos(t), -60 + (R0 + d) * math.sin(t), 0.12) for t in (t0, t1) for d in (-0.3, 0.3)], [(0, 1, 3, 2)], dash)
    cars = [flat('c%d' % i, c, 0.3, coat=1) for i, c in enumerate(((0.9, 0.5, 0.02), (0.75, 0.75, 0.75), (0.6, 0.03, 0.03), (0.03, 0.12, 0.45)))]
    for i in range(26): t = random.uniform(0.05, 3.1); d = random.choice((-2.6, 2.6)); o = box(random.choice(cars), (-0.95, -2.3, 0.2), (0.95, 2.3, 1.5), 0.3); o.rotation_euler = (0, 0, t); o.location = ((R0 + d) * math.cos(t), -60 + (R0 + d) * math.sin(t), 0)
    # the city round the park
    ms = [flat('tb%d' % i, c, 0.8) for i, c in enumerate(((0.5, 0.4, 0.33), (0.34, 0.37, 0.44), (0.6, 0.5, 0.4), (0.26, 0.3, 0.38), (0.45, 0.24, 0.18)))]; gl = flat('tgl', (0.1, 0.15, 0.24), 0.15, coat=1); wi = flat('twi', (1, 0.75, 0.42), emit=1.0); vs = {0: [], 1: []}
    box(flat('ground', (0.2, 0.2, 0.21), 0.9), (-2200, 470, 0.02), (2200, 3000, 0.05), 0); [box(ms[3], (s * 1300 - 820, -900, 0.02), (s * 1300 + 820, 3000, 0.06), 0) for s in (-1, 1)]
    bs = [([], []) for _ in range(5)]
    def solid(m, a, b): V_, F_ = bs[m]; n0 = len(V_); V_.extend([(X, Y, Z) for Z in (a[2], b[2]) for X, Y in ((a[0], a[1]), (b[0], a[1]), (b[0], b[1]), (a[0], b[1]))]); F_.extend([tuple(n0 + i for i in q) for q in ((4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))])
    def tower(x, y, w, d, h, side):
        solid(random.randrange(5), (x, y, 0), (x + w, y + d, h)); solid(random.randrange(5), (x + w * 0.2, y + d * 0.2, h), (x + w * 0.7, y + d * 0.7, h + random.uniform(4, 16)))
        for z in np.arange(6, h - 4, 6.5):
            for u in np.arange(2.5, w - 4, 6): vs[int(random.random() < 0.12)] += [(x + u, y - 0.2, z), (x + u + 3.6, y - 0.2, z), (x + u + 3.6, y - 0.2, z + 3.8), (x + u, y - 0.2, z + 3.8)]
            if side:
                X = x - 0.2 if side > 0 else x + w + 0.2
                for u in np.arange(2.5, d - 4, 6): vs[int(random.random() < 0.12)] += [(X, y + u, z), (X, y + u + 3.6, z), (X, y + u + 3.6, z + 3.8), (X, y + u, z + 3.8)]
    for row in range(9):
        x = -1100 - row * 60
        while x < 1100 + row * 60: w = random.uniform(28, 52); tower(x, 500 + row * 75 + random.uniform(0, 14), w, random.uniform(32, 48), random.uniform(35, 110) + row * 9 + (90 if random.random() < 0.12 else 0), 0 if abs(x) < 60 else (1 if x > 0 else -1)); x += w + random.uniform(3, 16)
    for s in (-1, 1):
        for col in range(4):
            y = -260
            while y < 480: d = random.uniform(30, 50); w = random.uniform(32, 46); X = s * (500 + col * 75); tower(X if s > 0 else X - w, y, w, d, random.uniform(30, 90) + col * 12, s); y += d + random.uniform(4, 16)
    [mesh(V_, F_, ms[i]) for i, (V_, F_) in enumerate(bs)]
    for k, m in ((0, gl), (1, wi)): mesh(vs[k], [(j, j + 1, j + 2, j + 3) for j in range(0, len(vs[k]), 4)], m)
    light('SUN', (-60, -40, 50), 5.0, (1, 0.84, 0.62), 0.01, (0, 0, 0)); V = dict(p=(0, -330, 300), a=(0, 35, 0), lens=26)
else:
    path = lambda x, y: abs(y + 0.75) < 1.25 if VIEW != 'path' else abs(x - 0.6 * math.sin(y * 0.13)) < 1.5
    if VIEW == 'path':
        box(grass, (-80, -30, -0.2), (80, 90, 0), 0); vs = []
        for i in range(121): y = -30 + i; c = 0.6 * math.sin(y * 0.13); vs += [(c - 1.5, y, 0.012), (c + 1.5, y, 0.012)]
        mesh(vs, [(2 * i, 2 * i + 1, 2 * i + 3, 2 * i + 2) for i in range(120)], gravel); blades(-7, 7, -5, 9, 90000, path); random.seed(2)
        for y in range(-2, 60, 7): tree(-4.6 + random.uniform(-0.8, 0.6), y, random.uniform(0.95, 1.25), (y // 7) % 3); tree(4.8 + random.uniform(-0.6, 0.8), y + 3, random.uniform(0.95, 1.25), (y // 7 + 1) % 4)
        for y in (3, 17, 31): lamppost(-2.1, y); lamppost(2.2, y + 7)
        bench(2.9, 6.2, 1.8) if False else None; skyline(95, 26, -150, 150); light('SUN', (-14, 40, 16), 5.5, (1, 0.7, 0.4), 0.02, (0, 0, 0)); V = dict(p=(0.15, -4.6, 1.4), a=(0, 8, 1.55), lens=26); EV = 0.6
    elif VIEW == 'fount':
        cob = pbr('cobblestone_floor_04', 2.4, (0.95, 0.88, 0.8)); box(grass, (-80, -30, -0.2), (80, 90, -0.01), 0); cyl(cob, (0, 0, -0.05), 7.5, 0.1, v=96); wa = flat('wa', (0.12, 0.42, 0.5), 0.05, coat=1); foam = flat('foam', (0.9, 0.95, 1), 0.25, coat=0.5)
        for r, z, rr in ((2.3, 0.5, 0.13), (2.45, 0.06, 0.12)): bpy.ops.mesh.primitive_torus_add(location=(0, 0, z), major_radius=r, minor_radius=rr, major_segments=128); bpy.context.object.data.materials.append(stone); bpy.ops.object.shade_smooth()
        import bmesh
        o = cyl(stone, (0, 0, 0.25), 2.36, 0.5, v=128); cyl(wa, (0, 0, 0.42), 2.2, 0.2, v=96); o.data; cyl(stone, (0, 0.5, 0.8), 0.2, 1.4, r2=0.14); cyl(stone, (0, 0.5, 1.5), 0.25, 0.22, r2=0.95, v=64); cyl(wa, (0, 0.5, 1.61), 0.86, 0.02, v=64); cyl(stone, (0, 0.5, 1.8), 0.1, 0.5); ball(stone, (0, 0.5, 2.1), 0.14)
        for i in range(26): a = i * math.tau / 26; pipe(foam, [(0.9 * math.cos(a), 0.5 + 0.9 * math.sin(a), 1.6), (1.02 * math.cos(a), 0.5 + 1.02 * math.sin(a), 1.4), (1.1 * math.cos(a), 0.5 + 1.1 * math.sin(a), 0.52)], 0.012)
        blades(-12, 12, -6, 14, 60000, lambda x, y: math.hypot(x, y) < 7.4); random.seed(5)
        for i in range(13): a = 0.15 + i * 0.235; tree(11 * math.cos(a), 11 * math.sin(a) + random.uniform(-1, 1), random.uniform(1.0, 1.35))
        lamppost(-4.6, 2.5); lamppost(4.6, 2.5); [bench(x, 6.3) for x in (-3.4, 3.4)]; skyline(80, 26, -130, 130); light('SUN', (-16, -9, 9), 5.0, (1, 0.72, 0.44), 0.02, (0, 0, 0)); V = dict(p=(0.4, -6.2, 1.5), a=(0, 0, 1.15), lens=27); EV = 0.45
    else:
        box(grass, (-80, -30, -0.2), (80, 90, 0), 0); box(gravel, (-60, -2.0, -0.1), (60, 0.5, 0.012), 0); [box(stone, (-60, y, -0.1), (60, y + 0.08, 0.04), 0.01) for y in (-2.08, 0.5)]
        blades(-8, 8, 0.6, 9, 110000); bench(0, 0.0); random.seed(8); tree(-3.4, 2.6, 1.25, 1, 5200); tree(3.9, 4.6, 1.15, 2, 4200)
        for x, y, k in ((-9, 7, 0), (0.5, 12, 1), (9, 9, 3), (-5, 17, 2), (6, 19, 0), (13, 15, 1), (-14, 13, 3), (-1, 25, 0), (18, 22, 2), (-20, 24, 1)): tree(x, y, 1.3, k)
        lamppost(1.95, 0.75); ph('shrub_02', (-2.2, 1.4, 0), 0, 0.6); skyline(80, 26, -130, 130); light('SUN', (-15, -10, 7.5), 5.2, (1, 0.7, 0.42), 0.02, (0, 0, 0)); V = dict(bench=dict(p=(0, -3.5, 1.2), a=(0, 0, 0.98), lens=28), benchw=dict(p=(1.6, -7.2, 1.7), a=(0, 0.6, 1.5), lens=26))[VIEW]; EV = 0.5
if VIEW == 'pitch': sc.render.use_simplify = True; sc.cycles.texture_limit_render = '1024'; sc.cycles.use_auto_tile = True; sc.cycles.tile_size = 512; sc.cycles.denoising_prefilter = 'NONE'; sc.cycles.denoising_input_passes = 'RGB'
wd = bpy.data.worlds.new('w'); sc.world = wd; wd.use_nodes = True; t = wd.node_tree; bg = next(n for n in t.nodes if n.type == 'BACKGROUND'); g = t.nodes.new('ShaderNodeTexCoord'); sp = t.nodes.new('ShaderNodeSeparateXYZ'); rp = t.nodes.new('ShaderNodeValToRGB'); t.links.new(g.outputs['Generated'], sp.inputs[0]); t.links.new(sp.outputs[2], rp.inputs[0]); t.links.new(rp.outputs[0], bg.inputs[0])
e = rp.color_ramp.elements; e[0].color = (1, 0.72, 0.45, 1); e[0].position = 0.0; e[1].position = 0.6; e[1].color = (0.13, 0.28, 0.68, 1); q_ = e.new(0.16); q_.color = (0.72, 0.72, 0.85, 1); bg.inputs[1].default_value = 0.95
plate(dict(V, f=9, sub=(0, 0, 1)), 0.75 if VIEW == 'pitch' else EV, OUT)
