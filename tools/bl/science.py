"""Science places for the stickman stories: --view dna (inside the body, giant DNA) | lab (cellar with glowing drums) | arm (his forearm as a landscape; the hairs are drawn live) | leaf (forest floor, very close).
/root/bl/bin/python tools/bl/science.py --view dna --plate --out public/stick/plates/dna"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND')
if VIEW == 'dna':
    bg.inputs[0].default_value = (0.004, 0.012, 0.04, 1); bg.inputs[1].default_value = 1.0
    def helix(o, ax, r, pitch, n0, n1, k, dim):
        """double helix along ax; dim < 1 makes far ones sink into the dark"""
        c = lambda *q: tuple(v * dim for v in q); z = Vector(ax).normalized(); x = z.cross(Vector((0, 0.3, 1))).normalized(); y = z.cross(x)
        at = lambda i, s: Vector(o) + z * (i * pitch / 10.5) + (x * math.cos(i * 2 * math.pi / 10.5 + s) + y * math.sin(i * 2 * math.pi / 10.5 + s)) * r
        A = flat('bbA', c(0.05, 0.32, 0.9), 0.28, coat=0.7, bump=0.25); B = flat('bbB', c(0.85, 0.12, 0.32), 0.28, coat=0.7, bump=0.25); base = [flat(f'n{i}', c(*q), 0.35, coat=0.5, emit=0.10 * dim) for i, q in enumerate(((1, 0.55, 0.04), (0.1, 0.75, 0.35), (0.95, 0.9, 0.75), (0.45, 0.2, 0.9)))]
        for s, m in ((0, A), (2.4, B)):
            pipe(m, [at(i / 2, s) for i in range(n0 * 2, n1 * 2 + 1)], r * 0.13)
            for i in range(n0, n1): ball(m, at(i, s), r * 0.21)
        for i in range(n0, n1):
            a, b = at(i, 0), at(i, 2.4); mid = (a + b) / 2; j = random.randrange(4)
            for p, q, m in ((a, mid, base[j]), (b, mid, base[j ^ 1])): d = q - p; cyl(m, (p + q) / 2, r * 0.105, d.length * 0.97, d.to_track_quat('Z', 'Y').to_euler(), v=20)
    helix((-6, 2.2, 0.55), (1, 0.06, 0.13), 1.0, 4.2, -4, 38, 1, 1.0)
    for o, ax, r, d in (((-14, 12, -3.5), (1, 0.1, 0.35), 1.2, 0.45), ((-6, 17, 7), (1, 0.2, -0.32), 1.3, 0.3), ((4, 24, -9), (0.5, 0.1, 1), 1.5, 0.18)): helix(o, ax, r, r * 4.2, 0, 56, 1, d)
    cell = flat('cell', (0.55, 0.02, 0.03), 0.4, coat=0.5, bump=0.3)
    for i in range(26): y = random.uniform(5, 26); ball(cell, (random.uniform(-0.9, 0.9) * y, y, random.uniform(-0.5, 0.55) * y), random.uniform(0.25, 0.6), (1, 1, 0.42)).rotation_euler = [random.uniform(0, 6) for _ in range(3)]
    light('AREA', (-4, -4, 6), 900, (0.75, 0.88, 1), 3, (0, 2, 0.6)); light('AREA', (6, 1, -4), 500, (1, 0.35, 0.3), 3, (0, 3, 0.5)); light('AREA', (3, 7, 5), 700, (0.3, 0.6, 1), 3, (0, 2.5, 1)); light('SUN', (0, -10, 14), 0.8, (0.5, 0.7, 1), 0.2, (0, 10, 0))
    V = dict(p=(0, -4.2, 1.0), a=(0, 2, 0.95), lens=26, f=9, sub=(0, 0, 0)); EV = 0.6
elif VIEW == 'arm':
    from mathutils import noise
    bg.inputs[0].default_value = (0.02, 0.09, 0.11, 1); bg.inputs[1].default_value = 1.0
    im = bpy.data.images.load(str(PH.parents[1] / 'public/stick/plates/wide.jpg')); im.scale(36, 20); m, t, b = nodes('room'); n = t.nodes.new('ShaderNodeTexImage'); n.image = im; n.interpolation = 'Cubic'; t.links.new(n.outputs[0], b.inputs['Emission Color']); b.inputs['Emission Strength'].default_value = 0.8; b.inputs['Base Color'].default_value = (0, 0, 0, 1)  # the kitchen, far out of focus
    me = bpy.data.meshes.new('room'); me.from_pydata([(-100, 75, -52), (100, 75, -52), (100, 75, 60), (-100, 75, 60)], [], [(0, 1, 2, 3)]); u = me.uv_layers.new(); [setattr(u.data[i], 'uv', q) for i, q in enumerate(((0, 0), (1, 0), (1, 1), (0, 1)))]; me.materials.append(m); C.objects.link(bpy.data.objects.new('room', me))
    m, t, b = nodes('skin'); g = t.nodes.new('ShaderNodeNewGeometry'); v = t.nodes.new('ShaderNodeTexVoronoi'); v.feature = 'DISTANCE_TO_EDGE'; v.inputs['Scale'].default_value = 2.6; n = t.nodes.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = 1.3; n.inputs['Detail'].default_value = 8; r = t.nodes.new('ShaderNodeValToRGB'); r.color_ramp.elements[0].color = (0.8, 0.42, 0.28, 1); r.color_ramp.elements[1].color = (0.98, 0.68, 0.5, 1); r.color_ramp.elements[0].position = 0.35; r.color_ramp.elements[1].position = 0.65
    mr = t.nodes.new('ShaderNodeMapRange'); mr.inputs['From Max'].default_value = 0.12; bu = t.nodes.new('ShaderNodeBump'); bu.inputs['Strength'].default_value = 0.1; bu.inputs['Distance'].default_value = 0.05
    for a, c in ((g.outputs['Position'], v.inputs['Vector']), (g.outputs['Position'], n.inputs['Vector']), (n.outputs[0], r.inputs[0]), (r.outputs[0], b.inputs['Base Color']), (v.outputs[0], mr.inputs[0]), (mr.outputs[0], bu.inputs['Height']), (bu.outputs[0], b.inputs['Normal'])): t.links.new(a, c)
    b.inputs['Roughness'].default_value = 0.42; b.inputs['Subsurface Weight'].default_value = 0.25; b.inputs['Subsurface Radius'].default_value = (0.3, 0.1, 0.05)
    nx, ny = 260, 260; R_ = 9.0; vs = []  # a long rounded hill along y
    for j in range(ny + 1):
        for i in range(nx + 1): a = (i / nx - 0.5) * 2.4; y = -7 + 60 * (j / ny) ** 1.7; vs.append((math.sin(a) * R_, y, (math.cos(a) - 1) * R_ + 0.35 * noise.noise(Vector((a * 3, y * 0.16, 2))) + 0.05 * noise.noise(Vector((a * 20, y * 1.4, 5)))))
    me = bpy.data.meshes.new('arm'); me.from_pydata(vs, [], [(j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i) for j in range(ny) for i in range(nx)]); me.materials.append(m); C.objects.link(bpy.data.objects.new('arm', me)); [setattr(p, 'use_smooth', True) for p in me.polygons]
    sleeve = pbr('cotton_jersey', 2.5, (1, 0.97, 0.92), nor=2); bpy.ops.mesh.primitive_torus_add(location=(0, 40, -9), rotation=(math.pi / 2, 0, 0), major_radius=10.6, minor_radius=2.2, major_segments=96, minor_segments=32); bpy.context.object.data.materials.append(sleeve); bpy.ops.object.shade_smooth()
    light('SUN', (-9, -3, 7), 4.2, (1, 0.84, 0.62), 0.05, (0, 6, 0)); light('AREA', (9, 14, 9), 900, (0.45, 0.75, 1), 6, (0, 9, 0))
    V = dict(p=(0, -5.0, 1.25), a=(0, 6, 1.35), lens=22, f=9, sub=(0, 0, 0)); EV = 0.2
elif VIEW == 'leaf':
    e = w.node_tree.nodes.new('ShaderNodeTexEnvironment'); e.image = bpy.data.images.load(str(PH / 'mossy_forest/mossy_forest.hdr')); w.node_tree.links.new(e.outputs[0], bg.inputs[0]); bg.inputs[1].default_value = 0.55
    ground = pbr('bark_brown_02', 1.2, (0.42, 0.36, 0.26), nor=2); bpy.ops.mesh.primitive_grid_add(x_subdivisions=80, y_subdivisions=80, size=12, location=(0, 3, 0)); o = bpy.context.object; o.data.materials.append(ground)
    from mathutils import noise
    for q in o.data.vertices: q.co.z = 0.12 * noise.noise(q.co * 1.4) - 0.05
    bpy.ops.object.shade_smooth(); ph('dead_tree_trunk', (0.2, 0.9, 0.0), 1.2, 1.0); random.seed(8)
    for n_, k, s0, s1 in (('fern_02', 9, 1.2, 2.2), ('nettle_plant', 7, 1.0, 1.7), ('periwinkle_plant', 9, 1.3, 2.4), ('rock_moss_set_01', 3, 0.12, 0.2)):
        for _ in range(k): x = random.uniform(-3.4, 3.4); y = random.uniform(1.3, 5) if abs(x) < 1.2 else random.uniform(-0.2, 5); ph(n_, (x, y, -0.02), random.uniform(0, 6.3), random.uniform(s0, s1))
    light('SUN', (-3, 5, 6), 7, (1, 0.86, 0.58), 0.02, (0, 0.5, 0)); light('AREA', (0.6, -2.4, 2.4), 60, (0.9, 1, 0.8), 1.5, (0.1, 0.8, 0.3))
    V = dict(p=(0, -1.35, 0.5), a=(0.05, 1.0, 0.52), lens=26, f=9, sub=(0, 0, 0)); EV = 0.5
else:
    bg.inputs[0].default_value = (0.01, 0.02, 0.018, 1); bg.inputs[1].default_value = 0.6
    fl = pbr('concrete_pavement', 2.2, (0.5, 0.52, 0.5), rough=0.45); wl = pbr('brick_wall_006', 1.8, (0.42, 0.46, 0.46), nor=1.2); con = pbr('concrete_pavement', 3.0, (0.75, 0.78, 0.74)); yel = flat('yel', (0.82, 0.42, 0.01), 0.42, coat=0.3, bump=0.5); blk = flat('blk', (0.012, 0.012, 0.014), 0.5, bump=0.2); goo = flat('goo', (0.06, 0.8, 0.04), 0.15, coat=1, emit=0.8); stl = flat('stl', (0.4, 0.42, 0.44), 0.35, 1.0, bump=0.3)
    box(fl, (-5, -5, -0.1), (5, 1.6, 0), 0); box(wl, (-5, 1.5, 0), (5, 1.7, 3.2), 0); box(wl, (-4.2, -5, 0), (-4, 1.6, 3.2), 0); box(wl, (4, -5, 0), (4.2, 1.6, 3.2), 0); box(con, (-5, -5, 3.1), (5, 1.6, 3.3), 0)
    for x in (-2.6, 0.2, 3.0): box(con, (x - 0.17, 1.25, 0), (x + 0.17, 1.5, 3.1), 0.015)
    for i in range(34): box(yel if i % 2 else blk, (-4 + i * 0.24, 1.485, 0.98), (-3.76 + i * 0.24, 1.5, 1.12), 0)
    for z, r in ((2.75, 0.09), (2.5, 0.055), (2.36, 0.035)): cyl(stl, (0, 1.12, z), r, 8, (0, math.pi / 2, 0)); [cyl(stl, (x, 1.12, z), r * 1.35, 0.06, (0, math.pi / 2, 0)) for x in (-3, -1.2, 1.1, 2.4)]
    def trefoil(p, R, tilt=0.0, rad=None):
        """the plain warning sign for radiation; rad: bent round a drum of that radius"""
        def q(u, v): return (p[0] + (rad * math.sin(u / rad) if rad else u), p[1] - (rad * math.cos(u / rad) if rad else 0), p[2] + v)
        vs, fs = [q(0, 0)], []
        for k in range(3):
            for j in range(9): t = tilt + math.radians(90 + 120 * k + 60 + -30 + j * 7.5); [vs.append(q(math.cos(t) * a * R, math.sin(t) * a * R)) for a in (0.3, 1.0)]
            b = 1 + k * 18; fs += [(b + 2 * j, b + 2 * j + 1, b + 2 * j + 3, b + 2 * j + 2) for j in range(8)]
        b = len(vs); vs += [q(math.cos(t * math.pi / 12) * R * 0.19, math.sin(t * math.pi / 12) * R * 0.19) for t in range(24)]; fs += [(0, b + t, b + (t + 1) % 24) for t in range(24)]
        me = bpy.data.meshes.new('tre'); me.from_pydata(vs, [], fs); me.materials.append(blk); C.objects.link(bpy.data.objects.new('tre', me))
    def drum(x, y, open_=False, z=0.0):
        r, h = 0.31, 0.92; cyl(yel, (x, y, z + h / 2), r, h, v=64)
        for q in (0.02, 0.32, 0.62, h - 0.02): bpy.ops.mesh.primitive_torus_add(location=(x, y, z + q), major_radius=r, minor_radius=0.014, major_segments=64); o = bpy.context.object; o.data.materials.append(yel); bpy.ops.object.shade_smooth()
        trefoil((x, y, z + 0.47), 0.13, 0, r + 0.004)
        if open_: cyl(goo, (x, y, z + h + 0.002), r * 0.93, 0.012, v=64); light('POINT', (x, y, z + h + 0.35), 26, (0.25, 1, 0.2), 0.15); [ball(goo, (x + a * 0.2, y + b * 0.2, z + h + 0.01), c, (1, 1, 0.6)) for a, b, c in ((0.5, 0.3, 0.035), (-0.6, 0.1, 0.05), (0.1, -0.7, 0.03))]
        else: cyl(yel, (x, y, z + h - 0.01), r * 0.95, 0.02, v=64); cyl(stl, (x + 0.15, y, z + h + 0.008), 0.03, 0.02)
        for g in ((0.6, 0.05), (0.7, 0.12)) if open_ else (): pipe(goo, [(x + math.sin(g[0] + g[1] * 8 - 1) * (r + 0.012), y - math.cos(g[0] + g[1] * 8 - 1) * (r + 0.012), z + q) for q in (h, h - 0.12, h - 0.2 - g[1])], 0.018)
    drum(0.85, 0.05, True); drum(1.75, 0.5); drum(2.4, 0.1); drum(2.08, 0.3, z=0.93); drum(-1.7, 0.75); drum(-2.4, 0.5); drum(-3.1, 0.8)
    o = ball(goo, (1.15, -0.45, 0.0), 0.42, (1.25, 0.6, 0.02)); ball(goo, (0.7, -0.62, 0.0), 0.2, (1.2, 0.7, 0.03)); box(yel, (-1.62, 1.225, 1.35), (-0.72, 1.245, 2.1), 0.01); box(con, (-1.66, 1.24, 1.31), (-0.68, 1.5, 2.14), 0.01); trefoil((-1.17, 1.222, 1.72), 0.3)
    light('AREA', (-1.2, -1.6, 3.0), 95, (0.85, 1, 0.92), 0.8, (-0.6, -0.2, 0.6)); light('AREA', (3.2, -2.6, 2.6), 60, (1, 0.72, 0.42), 1.0, (0.8, 0.6, 0.8)); light('AREA', (0.9, -0.9, 0.25), 10, (0.25, 1, 0.2), 0.8, (0.6, 1.4, 1.2)); light('POINT', (-3.2, 0.9, 2.2), 30, (1, 0.15, 0.08), 0.1)
    V = dict(p=(0.1, -3.7, 1.15), a=(0.2, 0.4, 1.12), lens=26, f=9, sub=(0, -0.7, 0)); EV = 0.9
plate(V, EV, OUT) if '--plate' in sys.argv else (shoot(V), render(EV))
