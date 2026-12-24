"""One real-looking prop on a clear background, for things that fly or fall: --view kettle|pan|plant|apple|board|gift|clock|fan|bus|scope|egg|eggbox|train|pizza|pizzabox|straw|mug|cube|cube8|ldoor|busf|busn|watch|syringe|bblue|bgreen|cone|scoop|hat|peas|phone|car|bulb|busr|carr --out x.png [--w 800]"""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).parent)); from kit import *
w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; bg = next(n for n in w.node_tree.nodes if n.type == 'BACKGROUND'); bg.inputs[0].default_value = (0.75, 0.82, 1, 1); bg.inputs[1].default_value = 0.35
N = {'kettle': 'vintage_electric_kettle', 'pan': 'brass_pan_01', 'plant': 'potted_plant_04', 'apple': 'food_apple_01', 'clock': 'alarm_clock_01', 'bulb': 'lightbulb_01'}
if VIEW in N: ph(N[VIEW], (0, 0, 0), 0.5)
if VIEW == 'clock':  # its front glass comes out black on a clear background, so make it fully see-through
    for m in bpy.data.materials:
        if 'Glass' in m.name: nt = m.node_tree; tr = nt.nodes.new('ShaderNodeBsdfTransparent'); nt.links.new(tr.outputs[0], next(n for n in nt.nodes if n.type == 'OUTPUT_MATERIAL').inputs[0])
if VIEW == 'board':
    box(pbr('oak_veneer_01', 0.9, (0.95, 0.66, 0.4), rough=0.7), (-0.5, -0.03, 0), (0.5, 0.03, 0.42), 0.012)
    c = bpy.data.curves.new('t', 'FONT'); c.body = 'RULE 1:\nNO MAGIC'; c.size = 0.165; c.align_x = 'CENTER'; c.space_line = 0.95; c.extrude = 0.004; c.font = bpy.data.fonts.load(next(str(f) for f in (PH.parents[1] / 'public/fonts').rglob('LuckiestGuy*.ttf'))); o = bpy.data.objects.new('t', c); C.objects.link(o); o.location = (0, -0.032, 0.235); o.rotation_euler = (math.pi / 2, 0, 0); c.materials.append(flat('ink', (0.06, 0.02, 0.01), 0.7))
elif VIEW == 'scope':  # brass telescope looking at the camera, a little to the left
    br = flat('br', (0.85, 0.55, 0.16), 0.22, 1.0); lea = pbr('brown_leather', 0.4, (0.5, 0.22, 0.12)) if (PH / 'brown_leather').exists() else flat('lea', (0.16, 0.05, 0.03), 0.6, bump=0.4); gl = flat('gl', (0.02, 0.05, 0.12), 0.04, coat=1); H_ = math.pi / 2
    for y0, y1, r, m in ((-1.0, -0.35, 0.36, lea), (-0.35, 0.25, 0.29, lea), (0.25, 0.8, 0.22, lea)): cyl(m, (0, (y0 + y1) / 2, 0), r, y1 - y0, (H_, 0, 0), v=96); [cyl(br, (0, y, 0), r + 0.02, 0.07, (H_, 0, 0), v=96) for y in (y0, y1 - 0.03)]
    bpy.ops.mesh.primitive_torus_add(location=(0, -1.05, 0), rotation=(H_, 0, 0), major_radius=0.35, minor_radius=0.05, major_segments=96); bpy.context.object.data.materials.append(br); ball(gl, (0, -1.0, 0), 0.33, (1, 0.25, 1))
elif VIEW == 'egg': ball(flat('egg', (0.82, 0.5, 0.3), 0.45, bump=0.15), (0, 0, 0), 0.5, (0.76, 0.76, 1.0))
elif VIEW == 'eggbox':
    ca = flat('ca', (0.42, 0.4, 0.38), 0.95, bump=1.0); egg = [flat('e%d' % i, c, 0.45, bump=0.15) for i, c in enumerate(((0.82, 0.5, 0.3), (0.86, 0.6, 0.42), (0.9, 0.82, 0.72)))]
    box(ca, (-1.55, -0.55, 0), (1.55, 0.55, 0.28), 0.06, 4); [(cyl(ca, (-1.25 + i * 0.5, -0.26 + j * 0.52, 0.32), 0.24, 0.18, r2=0.27), ball(egg[(i * 2 + j) % 3], (-1.25 + i * 0.5, -0.26 + j * 0.52, 0.5), 0.27, (0.8, 0.8, 1.05))) for i in range(6) for j in range(2)]
    o = box(ca, (-1.55, 0, 0), (1.55, 0.1, 0.95), 0.05, 4); o.location.y += 0.62; o.rotation_euler.x = -0.35
elif VIEW == 'train':
    st = flat('st', (0.62, 0.64, 0.67), 0.25, 1.0); red = flat('red', (0.6, 0.03, 0.03), 0.3, coat=1); gl = flat('gl', (0.02, 0.03, 0.05), 0.08, coat=1); bk = flat('bk', (0.02, 0.02, 0.022), 0.6); hl = flat('hl', (1, 0.93, 0.7), emit=8)
    for k in range(3):
        y = k * 9.4; box(st, (-1.5, y, 0.75), (1.5, y + 9, 3.6), 0.22, 6); box(red, (-1.52, y + 0.05, 1.5), (1.52, y + 8.95, 1.72), 0.02); box(bk, (-1.3, y + 0.3, 0.2), (1.3, y + 8.7, 0.8), 0.03)
        for i in range(5): box(gl, (1.47, y + 0.7 + i * 1.62, 2.0), (1.53, y + 1.95 + i * 1.62, 3.0), 0.03)
    box(red, (-1.46, -0.04, 0.9), (1.46, 0.1, 1.8), 0.05); box(gl, (-1.2, -0.05, 2.0), (-0.42, 0.1, 3.05), 0.04); box(gl, (0.42, -0.05, 2.0), (1.2, 0.1, 3.05), 0.04); box(st, (-0.36, -0.06, 0.95), (0.36, 0.1, 3.15), 0.03); box(gl, (-0.26, -0.08, 2.1), (0.26, 0.1, 2.95), 0.03); [cyl(hl, (x, -0.06, 1.35), 0.17, 0.08, (math.pi / 2, 0, 0)) for x in (-1.0, 1.0)]; box(bk, (-0.9, -0.35, 0.35), (0.9, 0.1, 0.75), 0.05)
elif VIEW in ('pizza', 'pizzabox'):
    crust = flat('crust', (0.62, 0.3, 0.09), 0.7, bump=0.8); cheese = flat('cheese', (0.95, 0.62, 0.14), 0.35, coat=0.4, bump=0.7); sau = flat('sau', (0.6, 0.07, 0.02), 0.5); pep = flat('pep', (0.55, 0.05, 0.03), 0.35, coat=0.5, bump=0.4); bas = flat('bas', (0.05, 0.25, 0.03), 0.5); card_ = flat('card', (0.5, 0.33, 0.18), 0.9, bump=0.3)
    z = 0.09 if VIEW == 'pizzabox' else 0
    if z: box(card_, (-1.2, -1.2, 0), (1.2, 1.2, 0.05), 0.01); [box(card_, lo, hi, 0.01) for lo, hi in (((-1.2, -1.2, 0), (1.2, -1.16, 0.26)), ((-1.2, 1.16, 0), (1.2, 1.2, 0.26)), ((-1.2, -1.2, 0), (-1.16, 1.2, 0.26)), ((1.16, -1.2, 0), (1.2, 1.2, 0.26)))]; o = box(card_, (-1.2, 1.2, 0.24), (1.2, 1.25, 2.5), 0.01); o.rotation_euler.x = -0.22; o.location.y += 0.2
    cyl(crust, (0, 0, z + 0.05), 1.0, 0.1, v=96); bpy.ops.mesh.primitive_torus_add(location=(0, 0, z + 0.1), major_radius=0.98, minor_radius=0.085, major_segments=96); bpy.context.object.data.materials.append(crust); bpy.ops.object.shade_smooth(); cyl(sau, (0, 0, z + 0.105), 0.92, 0.02, v=96); cyl(cheese, (0, 0, z + 0.12), 0.88, 0.04, v=96)
    for i in range(13): a = i * 2.4; r = 0.2 * math.sqrt(i * 1.5); cyl(pep, (r * math.cos(a), r * math.sin(a), z + 0.15), 0.13, 0.03); (i % 3 == 0) and ball(bas, (r * math.cos(a + 0.6) * 0.8, r * math.sin(a + 0.6) * 0.8, z + 0.15), 0.09, (1, 0.5, 0.15))
elif VIEW == 'mug':
    m = flat('m', (0.05, 0.42, 0.45), 0.18, coat=1); wh = flat('wh', (0.9, 0.88, 0.84), 0.2, coat=1); cyl(m, (0, 0, 0.5), 0.4, 1.0, v=96); cyl(wh, (0, 0, 1.0), 0.36, 0.02, v=96); cyl(flat('cof', (0.12, 0.05, 0.02), 0.1, coat=1), (0, 0, 1.012), 0.33, 0.01, v=96); bpy.ops.mesh.primitive_torus_add(location=(0, 0, 1.0), major_radius=0.38, minor_radius=0.03, major_segments=96); bpy.context.object.data.materials.append(m); bpy.ops.object.shade_smooth()
    bpy.ops.mesh.primitive_torus_add(location=(-0.42, 0, 0.52), major_radius=0.25, minor_radius=0.06, rotation=(math.pi / 2, 0, 0), major_segments=64); bpy.context.object.data.materials.append(m); bpy.ops.object.shade_smooth(); box(wh, (-0.41, -0.405, 0.42), (0.41, -0.02, 0.5), 0.0) if False else None
elif VIEW in ('cube', 'cube8'):
    c = [flat('c%d' % i, q, 0.35, coat=0.5, bump=0.05) for i, q in enumerate(((0.9, 0.35, 0.04), (0.95, 0.5, 0.08)))]; n = 1 if VIEW == 'cube' else 2
    for i in range(n):
        for j in range(n):
            for k in range(n): box(c[(i + j + k) % 2], (i * 1.04, j * 1.04, k * 1.04), (i * 1.04 + 1, j * 1.04 + 1, k * 1.04 + 1), 0.06, 5)
elif VIEW == 'ldoor':
    st = flat('st', (0.6, 0.6, 0.62), 0.3, 1.0, bump=0.05); ed = flat('ed', (0.75, 0.5, 0.2), 0.25, 1.0); box(st, (0, 0, 0), (0.72, 0.04, 2.2), 0.006); [box(ed, (0.06, -0.012, z0), (0.66, 0, z0 + 0.02), 0.003) for z0 in (0.2, 0.75, 1.3, 1.85)]; box(ed, (0.05, -0.012, 0.2), (0.07, 0, 1.87), 0.003); box(ed, (0.65, -0.012, 0.2), (0.67, 0, 1.87), 0.003)
elif VIEW == 'straw': cyl(flat('sw', (0.9, 0.9, 0.88), 0.3), (0, 0, 0), 0.05, 2.0); [cyl(flat('sr', (0.8, 0.04, 0.04), 0.3), (0, 0, -0.9 + i * 0.3), 0.052, 0.12) for i in range(7)]
elif VIEW == 'fan': ph('ceiling_fan', (0, 0, 0), 0.2)
elif VIEW.startswith('bus'):  # bus: side and front, busf: front and a little side, busn: straight on
    white = flat('wh', (0.82, 0.84, 0.86), 0.28, coat=1); blue = flat('bl', (0.02, 0.13, 0.5), 0.3, coat=1); gl = flat('gl', (0.02, 0.035, 0.05), 0.08, coat=1); bk = flat('bk', (0.015, 0.015, 0.018), 0.6); ch = flat('ch', (0.6, 0.6, 0.62), 0.2, 1.0); hl = flat('hl', (1, 0.92, 0.7), emit=6); am = flat('am', (1, 0.42, 0.03), emit=2.5)
    box(white, (-5.9, -1.27, 0.42), (5.9, 1.27, 3.05), 0.16, 6); box(blue, (-5.86, -1.285, 0.95), (5.86, 1.285, 1.28), 0.02); box(bk, (-5.7, -1.24, 0.28), (5.7, 1.24, 0.5), 0.02); box(white, (-4.6, -0.9, 3.0), (1.5, 0.9, 3.28), 0.08); box(gl, (-5.93, -1.12, 1.5), (-5.8, 1.12, 2.72), 0.03); box(bk, (-5.94, -0.95, 2.76), (-5.8, 0.95, 2.98), 0.02)
    for i in range(7): x = -4.35 + i * 1.42; box(gl, (x, -1.295, 1.5), (x + 1.3, 1.295, 2.55), 0.04)
    for x in (-5.62, 0.9): box(gl, (x, -1.3, 0.62), (x + 1.08, -1.24, 2.62), 0.03); box(ch, (x + 0.52, -1.31, 0.62), (x + 0.56, -1.29, 2.62), 0)
    for x in (-3.7, 3.4):
        for y in (-1.16, 1.16): cyl(bk, (x, y, 0.48), 0.48, 0.3, (math.pi / 2, 0, 0)); cyl(ch, (x, y - 0.01 if y < 0 else y + 0.01, 0.48), 0.25, 0.31, (math.pi / 2, 0, 0))
    for y in (-0.92, 0.92): cyl(hl, (-5.93, y, 0.85), 0.14, 0.06, (0, math.pi / 2, 0)); box(am, (-5.95, y - 0.1, 1.08), (-5.85, y + 0.1, 1.16), 0.01)
    box(bk, (-6.0, -1.2, 0.36), (-5.8, 1.2, 0.62), 0.04); box(am, (-5.955, -0.7, 2.81), (-5.93, 0.7, 2.92), 0)
elif VIEW == 'watch':  # wrist watch from the front; the hands are drawn in the film
    st = flat('st', (0.7, 0.7, 0.72), 0.2, 1.0); lea = pbr('brown_leather', 0.5, (0.75, 0.42, 0.25)); fa = flat('fa', (0.92, 0.88, 0.78), 0.5); dk = flat('dk', (0.03, 0.03, 0.05), 0.4); H_ = math.pi / 2
    for s in (-1, 1): o = box(lea, (-0.36, -0.03, 0.75 if s > 0 else -1.9), (0.36, 0.05, 1.9 if s > 0 else -0.75), 0.03, 4); [box(fa, (x - 0.008, -0.036, (0.9 if s > 0 else -1.0) + s * i * 0.12), (x + 0.008, -0.03, (0.96 if s > 0 else -0.94) + s * i * 0.12), 0) for x in (-0.31, 0.31) for i in range(8)]
    cyl(st, (0, 0, 0), 0.92, 0.2, (H_, 0, 0), v=128); bpy.ops.mesh.primitive_torus_add(location=(0, -0.1, 0), rotation=(H_, 0, 0), major_radius=0.86, minor_radius=0.07, major_segments=128); bpy.context.object.data.materials.append(st); bpy.ops.object.shade_smooth(); cyl(fa, (0, -0.105, 0), 0.8, 0.01, (H_, 0, 0), v=128); cyl(st, (0.99, 0, 0), 0.09, 0.14, (0, H_, 0))
    for i in range(60): a = i * math.tau / 60; L = 0.14 if i % 5 == 0 else 0.05; w_ = 0.022 if i % 5 == 0 else 0.007; o = box(dk, (-w_, -0.12, 0.74 - L), (w_, -0.11, 0.74), 0); o.location = (0.0 + math.sin(a) * (0.74 - L / 2), -0.115, math.cos(a) * (0.74 - L / 2)); o.rotation_euler.y = a
elif VIEW in ('syringe', 'bblue', 'bgreen'):
    cl_ = flat('cl', (0.95, 0.98, 1), 0.03, trans=0.9); st = flat('st', (0.7, 0.7, 0.72), 0.2, 1.0); cork = flat('cork', (0.55, 0.33, 0.15), 0.9, bump=0.5); lab = flat('lab', (0.9, 0.85, 0.72), 0.8); H_ = math.pi / 2
    if VIEW == 'syringe':
        ye = flat('ye', (1, 0.72, 0.03), 0.2, emit=1.6); dk = flat('dk', (0.03, 0.03, 0.04), 0.5); cyl(ye, (0.1, 0, 0), 0.3, 1.5, (0, H_, 0), v=64); cyl(st, (-0.72, 0, 0), 0.36, 0.14, (0, H_, 0)); cyl(st, (0.92, 0, 0), 0.36, 0.14, (0, H_, 0)); cyl(st, (1.12, 0, 0), 0.24, 0.3, (0, H_, 0), r2=0.05); cyl(st, (1.75, 0, 0), 0.028, 1.1, (0, H_, 0)); cyl(st, (-1.15, 0, 0), 0.07, 0.8, (0, H_, 0)); cyl(st, (-1.55, 0, 0), 0.34, 0.09, (0, H_, 0)); box(st, (-0.78, -0.72, -0.05), (-0.68, 0.72, 0.05), 0.03); [cyl(dk, (-0.45 + i * 0.22, 0, 0), 0.305, 0.022, (0, H_, 0), v=64) for i in range(6)]
    else:
        gl = flat('gl', (0.02, 0.16, 0.9) if VIEW == 'bblue' else (0.02, 0.55, 0.08), 0.12, coat=1, emit=0.12); cyl(gl, (0, 0, 0.5), 0.4, 1.0, v=64); cyl(gl, (0, 0, 1.12), 0.4, 0.24, r2=0.16, v=64); cyl(gl, (0, 0, 1.33), 0.16, 0.2); cyl(cork, (0, 0, 1.48), 0.14, 0.2); [ (bpy.ops.mesh.primitive_torus_add(location=(0, 0, z), major_radius=r, minor_radius=0.03, major_segments=64), bpy.context.object.data.materials.append(gl)) for z, r in ((1.42, 0.16), (0.02, 0.38))]; cyl(lab, (0, 0, 0.5), 0.405, 0.55, v=64)
elif VIEW in ('cone', 'scoop'):
    wa = flat('wa', (0.8, 0.5, 0.2), 0.7, bump=0.8); wd_ = flat('wd', (0.6, 0.33, 0.11), 0.8); pk = flat('pk', (0.95, 0.5, 0.58), 0.45, coat=0.3, bump=1.4)
    if VIEW == 'cone':
        cyl(wa, (0, 0, 0), 0.03, 1.2, r2=0.42, v=64); cyl(wa, (0, 0, 0.64), 0.42, 0.12, r2=0.45, v=64)
        for k in range(12): a = k * math.tau / 12; [pipe(wd_, [((0.03 + 0.4 * j / 8) * math.cos(a + s * j * 0.16), (0.03 + 0.4 * j / 8) * math.sin(a + s * j * 0.16), -0.6 + 1.2 * j / 8) for j in range(9)], 0.012) for s in (-1, 1)]
    else:
        ball(pk, (0, 0, 0.1), 0.45, (1, 1, 0.92)); [ball(pk, (0.38 * math.cos(a), 0.38 * math.sin(a), -0.15 + 0.03 * math.sin(a * 5)), 0.13, (1, 1, 0.8)) for a in [i * math.tau / 12 for i in range(12)]]; [ball(flat('sp%d' % i, c, 0.3), (0.42 * math.cos(i * 1.9), -0.3 + 0.1 * math.sin(i), 0.25 + 0.05 * (i % 4)), 0.025) for i, c in enumerate([(1, 0.9, 0.2), (0.2, 0.6, 1), (0.3, 0.9, 0.3), (1, 0.3, 0.2)] * 3)]
elif VIEW == 'hat':
    fe = flat('fe', (0.32, 0.2, 0.12), 0.95, bump=0.8); rb = flat('rb', (0.05, 0.04, 0.05), 0.6); cyl(fe, (0, 0, 0), 1.0, 0.05, r2=0.97, v=96); cyl(fe, (0, 0, 0.32), 0.6, 0.6, r2=0.5, v=96); ball(fe, (0, 0, 0.6), 0.505, (1, 1, 0.28)); cyl(rb, (0, 0, 0.12), 0.61, 0.17, r2=0.585, v=96)
elif VIEW == 'peas':
    bag = flat('bag', (0.05, 0.42, 0.12), 0.25, coat=0.6, bump=0.6); wh = flat('wh', (0.9, 0.93, 0.95), 0.4); pea = flat('pea', (0.25, 0.65, 0.08), 0.35, coat=0.3); o = box(bag, (-0.8, -0.16, 0), (0.8, 0.16, 1.05), 0.14, 6); box(wh, (-0.6, -0.17, 0.3), (0.6, -0.1, 0.76), 0.05, 4); [ball(pea, (-0.42 + i * 0.17, -0.19, 0.53 + 0.09 * math.sin(i * 2.3)), 0.085) for i in range(6)]; [box(wh, (x, -0.14, 1.02), (x + 0.1, 0.14, 1.12), 0.01) for x in (-0.78, -0.6, -0.42, -0.24, -0.06, 0.12, 0.3, 0.48, 0.66)]
elif VIEW == 'phone':
    dk = flat('dk', (0.02, 0.02, 0.025), 0.2, 0.5, coat=1); sc_ = flat('sc', (0.12, 0.3, 0.42), 0.1, emit=0.8); box(dk, (-0.5, -0.05, -1.0), (0.5, 0.05, 1.0), 0.09, 6); box(sc_, (-0.45, -0.056, -0.94), (0.45, -0.04, 0.94), 0.0); box(dk, (-0.12, -0.06, 0.84), (0.12, -0.05, 0.89), 0.0)
elif VIEW in ('car', 'carr'):  # a nice red one, seen from its left side
    re_ = flat('re', (0.75, 0.02, 0.02), 0.16, 0.2, coat=1); gl = flat('gl', (0.02, 0.035, 0.05), 0.05, coat=1); bk = flat('bk', (0.02, 0.02, 0.022), 0.6); ch = flat('ch', (0.6, 0.6, 0.62), 0.2, 1.0); hl = flat('hl', (1, 0.95, 0.8), emit=5); tl = flat('tl', (1, 0.05, 0.02), emit=3); H_ = math.pi / 2; import bmesh
    def loft(m, prof, w, tw=None):
        n = len(prof); vs = [(x, s * (w if z < 0.86 else tw or w), z) for s in (-1, 1) for x, z in prof]; me = bpy.data.meshes.new('l'); me.from_pydata(vs, [], [tuple(range(n)), tuple(range(2 * n - 1, n - 1, -1))] + [(i, i + n, (i + 1) % n + n, (i + 1) % n) for i in range(n)]); o = bpy.data.objects.new('l', me); C.objects.link(o); me.materials.append(m); bv = o.modifiers.new('b', 'BEVEL'); bv.width = 0.07; bv.segments = 5; bv.limit_method = 'ANGLE'; [setattr(p, 'use_smooth', True) for p in me.polygons]; return o
    loft(re_, [(-2.25, 0.3), (-2.3, 0.55), (-2.1, 0.68), (-1.0, 0.82), (1.3, 0.85), (2.0, 0.83), (2.15, 0.7), (2.1, 0.3)], 0.95); loft(gl, [(-0.95, 0.8), (-0.1, 1.17), (0.65, 1.2), (1.75, 0.84)], 0.84, 0.66); loft(re_, [(-0.12, 1.16), (0.62, 1.19), (0.62, 1.225), (-0.12, 1.195)], 0.64, 0.6)
    for x in (-1.45, 1.35):
        for s in (-1, 1): cyl(bk, (x, s * 0.86, 0.34), 0.35, 0.24, (H_, 0, 0), v=64); cyl(ch, (x, s * 0.88, 0.34), 0.24, 0.23, (H_, 0, 0), v=64); [box(bk, (x - 0.02, s * 1.0 - 0.006, 0.16), (x + 0.02, s * 1.0 + 0.006, 0.52), 0, 3, (0, a, 0)) for a in (0, 0.63, 1.26, 1.88, 2.51)]
    box(hl, (-2.2, -0.9, 0.56), (-1.98, -0.55, 0.64), 0.02); box(tl, (2.08, -0.88, 0.62), (2.16, -0.4, 0.7), 0.01); box(bk, (-0.9, -0.955, 0.26), (0.9, -0.9, 0.36), 0.02); box(re_, (1.7, -0.9, 1.0), (2.15, 0.9, 1.04), 0.015); [box(re_, (1.85, s * 0.7 - 0.02, 0.8), (1.95, s * 0.7 + 0.02, 1.02), 0.005) for s in (-1, 1)]
elif VIEW == 'gift':
    r = flat('r', (0.6, 0.015, 0.03), 0.4, coat=0.3, bump=0.1); g = flat('g', (0.9, 0.6, 0.12), 0.25, 0.8); box(r, (-0.2, -0.2, 0), (0.2, 0.2, 0.3), 0.008); box(r, (-0.215, -0.215, 0.3), (0.215, 0.215, 0.37), 0.008); box(g, (-0.035, -0.22, 0), (0.035, 0.22, 0.375), 0.002); box(g, (-0.22, -0.035, 0), (0.22, 0.035, 0.375), 0.002)
    for s in (-1, 1): bpy.ops.mesh.primitive_torus_add(location=(s * 0.075, 0, 0.42), major_radius=0.065, minor_radius=0.02, rotation=(math.pi / 2, s * 0.5, 0)); bpy.context.object.data.materials.append(g); bpy.ops.object.shade_smooth()
bpy.context.view_layer.update(); P = [o.matrix_world @ Vector(c) for o in sc.objects if o.type in ('MESH', 'FONT') for c in o.bound_box]; lo, hi = [Vector([f(p[i] for p in P) for i in range(3)]) for f in (min, max)]; c = (lo + hi) / 2; R = (hi - lo).length / 2; print('SIZE', VIEW, [round(v, 3) for v in hi - lo], 'frame', round(2 * R, 3))
d = Vector({'board': (0, -1, 0.02), 'fan': (0.02, -0.02, -1), 'scope': (0.55, -1, 0.28), 'train': (0.42, -1, 0.16), 'egg': (0, -1, 0.2), 'straw': (0, -1, 0), 'mug': (0, -1, 0.35), 'cube': (0.45, -1, 0.5), 'cube8': (0.45, -1, 0.5), 'ldoor': (0, -1, 0), 'pizza': (0, -1, 0.7), 'pizzabox': (0.12, -1, 0.7), 'bus': (-0.62, -1, 0.1), 'busf': (-1, -0.42, 0.03), 'busn': (-1, -0.1, 0.02), 'busr': (-0.62, 1, 0.1), 'watch': (0, -1, 0), 'syringe': (0.1, -1, 0.25), 'bblue': (0, -1, 0.12), 'bgreen': (0, -1, 0.12), 'cone': (0, -1, 0.1), 'scoop': (0, -1, 0.15), 'hat': (0, -1, 0.22), 'peas': (0.1, -1, 0.1), 'phone': (0, -1, 0), 'car': (-0.25, -1, 0.12), 'bulb': (0, -1, 0.1), 'carr': (-0.25, 1, 0.12)}.get(VIEW, (0, -1, 0.45))).normalized(); cam = bpy.data.cameras.new('c'); co = bpy.data.objects.new('c', cam); C.objects.link(co); sc.camera = co; co.location = c + d * R * 8; co.rotation_euler = (-d).to_track_quat('-Z', 'Y').to_euler(); cam.type = 'ORTHO'; cam.ortho_scale = 2 * R; cam.clip_start = 0.001
light('AREA', c + Vector((-3, -4, 5)) * R, 420 * R * R, (1, 0.9, 0.78), 2 * R, c); light('AREA', c + Vector((4, -1, 2)) * R, 160 * R * R, (0.7, 0.85, 1), 2 * R, c); light('AREA', c + Vector((1, 4, 3)) * R, 260 * R * R, (1, 0.95, 0.9), 2 * R, c)
sc.render.film_transparent = True; sc.render.image_settings.color_mode = 'RGBA'; r = sc.render; render(0.6)
