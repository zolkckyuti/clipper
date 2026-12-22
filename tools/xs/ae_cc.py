"""Approximate the 8 After Effects CC presets (.ffx: Magic Bullet Looks + BCC/AE effects) on a still.
Reads footage/packs/aepack/*.ffx, decodes every MB Looks tool + AE/BCC effect value, applies a numpy model of each, in stack order.
Usage: python3 tools/xs/ae_cc.py in.png out_dir"""
import struct, sys, re, os, json
import numpy as np, cv2
sys.path.insert(0, os.path.dirname(__file__))

def chunks(b):
    out = []
    def walk(o, end):
        while o + 8 <= end:
            t = b[o:o+4]; n = struct.unpack('>I', b[o+4:o+8])[0]; s = o + 8
            if t in (b'LIST', b'RIFX'): walk(s + 4, s + n)
            else: out.append((t, b[s:s+n]))
            o = s + n + (n & 1)
    walk(0, len(b)); return out

def mbl_tools(m):
    """Ordered Looks tool chain. Items: [name, params, strength]; LUT tools carry the embedded 32^3 cube (exact data),
    'cust' tools are saved custom presets (name[128] + tool payload). Tstr index = position in the chain (LUTs included)."""
    o = 8; tools = []; ts = {}; strn = 1.0
    while o + 8 <= len(m):
        t = m[o:o+4]; n = struct.unpack('>I', m[o+4:o+8])[0]; d = m[o+8:o+8+n]; o += 8 + n
        if t in (b'tool', b'cust'):
            q = d if t == b'tool' else d[128:]
            k = struct.unpack('>I', q[8:12])[0]; tools.append([q[:4].decode(), list(struct.unpack('>%dd' % k, q[12:12+8*k]))])
        elif t == b'lutr':
            k = d.find(b'lutc'); cube = np.frombuffer(d[k+40:k+40+32**3*12], '<f4').reshape(32, 32, 32, 3).astype(np.float32)
            mix = struct.unpack('>d', d[k+20:k+28])[0] / 100
            tools.append(['lut', [mix], cube, d.split(b'\0')[0].decode()])
        elif t == b'Tstr': i, v = struct.unpack('>Id', d); ts[i] = v / 100
        elif t == b'strn': strn = struct.unpack('>d', d)[0]
    out = []
    for i, tl in enumerate(tools):
        if tl[0] == 'lut': out.append(['lut', tl[1], ts.get(i, 1.0), tl[2], tl[3]])
        else: out.append([tl[0], tl[1], ts.get(i, 1.0)])
    return out, strn

_LUT8 = {}
LUT_CACHE = '/tmp/claude-0/lutcache'
def apply_lut(x, cube):
    """3D LUT: trilinear cube baked once (chunked, cached on disk) into a 256^3 8-bit table, then one gather per pixel."""
    import hashlib
    k = hashlib.md5(cube.tobytes()).hexdigest()
    if k not in _LUT8:
        fn = f'{LUT_CACHE}/{k}.npy'
        if os.path.exists(fn): _LUT8[k] = np.load(fn)
        else:
            v = np.arange(256, dtype=np.float32) / 255; tab = np.empty((256 ** 3, 3), np.uint8)
            G, B = np.meshgrid(v, v, indexing='ij'); gb = np.stack([G, B], -1).reshape(-1, 2)
            for r in range(256):
                grid = np.concatenate([np.full((gb.shape[0], 1), v[r], np.float32), gb], 1).reshape(-1, 1, 3)
                tab[r * 65536:(r + 1) * 65536] = (np.clip(apply_lut_tri(grid, cube), 0, 1).reshape(-1, 3) * 255 + .5).astype(np.uint8)
            os.makedirs(LUT_CACHE, exist_ok=True); np.save(fn + '.tmp.npy', tab); os.replace(fn + '.tmp.npy', fn); _LUT8[k] = tab
    q = (np.clip(x, 0, 1) * 255 + .5).astype(np.int32)
    return _LUT8[k][(q[..., 0] << 16) | (q[..., 1] << 8) | q[..., 2]].astype(np.float32) / 255

def apply_lut_tri(x, cube):
    """Trilinear lookup in a [r][g][b] 32^3 cube (sRGB in / sRGB out)."""
    N = cube.shape[0] - 1; p = np.clip(x, 0, 1) * N; i0 = np.floor(p).astype(np.int32); i0 = np.minimum(i0, N - 1); f = p - i0
    r0, g0, b0 = i0[..., 0], i0[..., 1], i0[..., 2]; fr, fg, fb = f[..., 0:1], f[..., 1:2], f[..., 2:3]
    c = lambda a, b, c_: cube[r0 + a, g0 + b, b0 + c_]
    c00 = c(0,0,0)*(1-fb) + c(0,0,1)*fb; c01 = c(0,1,0)*(1-fb) + c(0,1,1)*fb
    c10 = c(1,0,0)*(1-fb) + c(1,0,1)*fb; c11 = c(1,1,0)*(1-fb) + c(1,1,1)*fb
    return (c00*(1-fg) + c01*fg)*(1-fr) + (c10*(1-fg) + c11*fg)*fr

def parse(path):
    b = open(path, 'rb').read(); stack = []; mn = None; cur = None
    for t, d in chunks(b):
        if t == b'tdmn':
            mn = d.split(b'\0')[0].decode('latin1')
            m = re.match(r'(.+)-(\d+)$', mn)
            if m and (cur is None or cur['fx'] != m.group(1)) and not mn.startswith('ADBE Effect'):
                cur = dict(fx=m.group(1), p={}); stack.append(cur)
        elif t == b'cdat' and mn and cur and mn.startswith(cur['fx'] + '-'):
            k = len(d) // 8; cur['p'][mn.rsplit('-', 1)[1]] = list(struct.unpack('>%dd' % k, d[:k*8]))
        elif t == b'aRbp' and d[:4] == b'MBL2' and cur:
            if 'look' in cur: cur = dict(fx=cur['fx'], p={}); stack.append(cur)   # back-to-back Looks instances
            cur['look'] = mbl_tools(d)
    return [s for s in stack if s['p'] or 'look' in s]

# ---------- image ops (float RGB 0..1, sRGB) ----------
LUM = np.array([0.2126, 0.7152, 0.0722])
def lin(x): return np.clip(x, 0, None) ** 2.2
def srgb(x): return np.clip(x, 0, None) ** (1 / 2.2)
def luma(x): return (x * LUM).sum(-1, keepdims=True)
def sat(x, s): l = luma(x); return l + (x - l) * s
def blur(x, r): return cv2.GaussianBlur(x, (0, 0), max(0.5, r / 2.0))
from functools import lru_cache
@lru_cache(maxsize=8)
def _grid(h, w):
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); return yy, xx
@lru_cache(maxsize=32)
def radial(h, w, cx=0.5, cy=0.5, aspect=True):
    return _radial(h, w, cx, cy, aspect)
def _radial(h, w, cx=0.5, cy=0.5, aspect=True):
    yy, xx = _grid(h, w)
    dx = (xx / w - cx) * (w / h if aspect else 1); dy = yy / h - cy
    return np.sqrt(dx * dx + dy * dy)[..., None]
def sstep(a, b, x): t = np.clip((x - a) / (b - a + 1e-9), 0, 1); return t * t * (3 - 2 * t)
def hue_rot(x, deg):
    if abs(deg) < 1e-3: return x
    hsv = cv2.cvtColor(np.clip(x, 0, 1).astype(np.float32), cv2.COLOR_RGB2HSV)
    hsv[..., 0] = (hsv[..., 0] + deg) % 360; return cv2.cvtColor(hsv, cv2.COLOR_HSV2RGB)
def unsharp(x, radius, amount):
    return x + (x - blur(x, radius)) * amount

def mb_tool(x, name, v, H, W):
    if name == 'expo': return srgb(lin(x) * 2 ** v[0])
    if name == 'cont':                                   # contrast amount, pivot
        a, p = v[0], v[1] if v[1] > 0 else 0.5
        return p + (x - p) * (1 + a)
    if name == 'husa': return sat(hue_rot(x, -v[0]), v[1] / 100)   # MB hue sign is opposite to HSV
    if name == '2stp':                                   # two-strip process (red / cyan records)
        a = v[0] / 100; gb = (x[..., 1:2] + x[..., 2:3]) / 2
        t = np.concatenate([x[..., :1], gb, gb], -1); return x + (t - x) * a
    if name == 'fltr':                                   # photo filter: colour multiply, exposure kept
        c = 1 - (1 - np.array(v[:3])) * 0.6; y = x * c; return y * np.clip(luma(x) / np.maximum(luma(y), 1e-3), 0.8, 1.25)
    if name == 'haze':                                   # haze: lifted, softened blacks
        a = min(1.0, v[0] / 100) * 0.10; return x + (1 - x) * a * (1 - luma(x))
    if name == 'vign':                                   # vignette: size, amount, softness
        size, amt, soft = v[2], v[4], v[5] / 100
        r = radial(H, W) / (0.5 * size + 1e-6); m = sstep(1 - soft, 1 + soft * 0.3, r)
        return x * (1 - amt * m)
    if name == 'spex':                                   # spot exposure (centre lift)
        ex = v[0]; r = radial(H, W, 0.5, 0.45); m = 1 - sstep(0.15, 0.75 * max(0.4, v[3]), r)
        return srgb(lin(x) * 2 ** (ex * m))
    if name == 'grex':                                   # gradient exposure (top/bottom ramp)
        ex = v[1]; ang = np.deg2rad(v[4]); yy, xx = _grid(H, W)
        d = ((xx / W - .5) * np.sin(ang) + (yy / H - .5) * np.cos(ang))[..., None]
        m = sstep(-0.1, 0.6, -d) * min(1, v[2] / 100); return srgb(lin(x) * 2 ** (ex * m))
    if name == 'grad':                                   # gradient tint toward colour v[6:9] (black here)
        a = v[1] / 100 * 0.35; yy = _grid(H, W)[0][..., None] / H
        m = sstep(0.55, 0.0, yy) * a; return x * (1 - m)
    if name == 'edgs':                                   # edge softness
        r = radial(H, W); m = sstep(0.35, 0.75, r) * min(1, v[0] / 3); return x + (blur(x, 9) - x) * m
    if name == 'chab':                                   # chromatic aberration (px at 1080p)
        s = int(round(v[0] * 2)); y = x.copy()
        if s: y[..., 0] = np.roll(x[..., 0], -s, 1); y[..., 2] = np.roll(x[..., 2], s, 1)
        return y
    if name in ('diff', 'odif'):                         # diffusion: screen-blended highlight bloom
        a = min(1.0, v[0] / 100) * 0.45; g = blur(np.clip(x - 0.55, 0, 1) * 2, 25)
        return 1 - (1 - x) * (1 - g * a)
    if name == 'csta':                                   # Colorista: saturation + 3-way
        return sat(x, v[12] / 100 if v[12] else 1.0)
    if name == 'cmix':                                   # channel mixer to mono at 50%
        w = np.array(v[7:10]); w = w / w.sum(); m = (x * w).sum(-1, keepdims=True); return x + (m - x) * (v[3] / 100) * 0.4
    if name == 'shad':                                   # shadows
        if v[1] <= 0: return x                          # 0 = tool left at neutral (Premium Glow)
        g = 1 / max(0.3, v[1]); return x ** np.where(x < 0.5, g, 1.0)
    if name == 'mjo2':                                   # Mojo: teal shadows / warm skin
        a = v[10] / 100 * 0.25; l = luma(x)
        teal = np.array([-0.05, 0.02, 0.06]); warm = np.array([0.06, 0.02, -0.04])
        return x + a * (teal * (1 - l) + warm * l)
    if name == 'crv2': return x * v[0] + (1 - v[0]) * 0.05
    return x                                             # flex, lgg2 (neutral values)

def apply(x, stack, H, W):
    for s in stack:
        x = np.clip(x, 0, 1)
        fx, p = s['fx'], s['p']
        if 'look' in s:
            tools, strn = s['look']; y = x.copy()
            for tl in tools:
                name, v, ts = tl[:3]
                z = y + (apply_lut(y, tl[3]) - y) * v[0] if name == 'lut' else mb_tool(y, name, v, H, W)
                y = np.clip(y + (z - y) * ts, 0, 1)
            x = x + (y - x) * strn
        elif fx == 'S_Sharpen': x = unsharp(x, p.get('0051', [26.88])[0] / 4, p.get('0050', [0.5])[0] * 1.6)   # Sapphire Sharpen: width ~27 px = clarity-scale
        elif fx == 'BCC3Unsharp Mask': x = unsharp(x, p['0002'][0] / 2.5, p['0003'][0] / 14)   # BCC Unsharp: radius 15-44 px, amount 5-22
        elif fx == 'ADBE Exposure2': x = srgb(lin(x) * 2 ** (p['0003'][0] * 0.35)) ** (1 / p['0005'][0])   # 0.35: AE exposure on 32bpc vs 8bpc preset ranges
        elif fx == 'ADBE Brightness & Contrast 2': x = (x + p['0001'][0] / 400 - 0.5) * (1 + p['0002'][0] / 200) + 0.5
        elif fx == 'BCC3Brightness-Contrast': x = x + p['0002'][0] / 400
        elif fx == 'ADBE HUE SATURATION': x = sat(hue_rot(x, p['0004'][0]), 1 + p['0005'][0] / 100) + p['0006'][0] / 100
        elif fx == 'ADBE 4ColorGradient':
            cols = [np.array(p[k][1:4]) / 255 for k in ('0002', '0004', '0006', '0008')]
            yy, xx = _grid(H, W); u = (xx / W)[..., None]; v = (yy / H)[..., None]
            g = cols[0] * (1-u)*(1-v) + cols[1] * u*(1-v) + cols[2] * (1-u)*v + cols[3] * u*v
            a = p['0013'][0] / 100; sl = np.where(g < .5, 2*x*g + x*x*(1-2*g), 2*x*(1-g) + np.sqrt(np.clip(x,0,1))*(2*g-1))
            x = x + (sl - x) * a
        elif fx == 'ADBE Solid Composite':
            c = np.array(p['0002'][1:4]) / 255; a = p['0003'][0] * 0.30; x = 1 - (1 - x) * (1 - c * a)
        elif fx == 'ADBE Lumetri':   # Basic Correction tone + saturation (curves/wheels/creative left at defaults in the packs)
            g = lambda k, d=0.0: (p.get(k) or [d])[0]
            ex, ct, hi, sh, wh, bl, sa = g('0011'), g('0012'), g('0013'), g('0014'), g('0015'), g('0016'), g('0020', 100.0)
            x = x * 2 ** (ex * 0.5)
            l = luma(x); l2 = np.clip(l, 0, 1)
            sc = l2 + (l2 * l2 * (3 - 2 * l2) - l2) * (ct / 100) * 0.9                        # contrast S around 0.5
            sc = sc + (sh / 100) * 0.22 * sstep(0.0, 0.25, l2) * (1 - sstep(0.15, 0.6, l2))   # shadows lift
            sc = sc + (hi / 100) * 0.18 * sstep(0.4, 0.75, l2) * (1 - sstep(0.85, 1.0, l2))    # highlights
            sc = sc + (wh / 100) * 0.15 * sstep(0.5, 1.0, l2)                                   # whites
            sc = sc + (bl / 100) * 0.10 * (1 - sstep(0.0, 0.3, l2))                              # blacks
            x = x * (np.clip(sc, 0, 1.2) / np.maximum(l2, 1e-4))
            x = sat(np.clip(x, 0, 1), sa / 100)
        elif fx == 'BCC Fast Film Glow':
            thr = p.get('7995588', [50])[0] / 100; inten = p.get('7995647', [5])[0] / 100; rad = p.get('7995540', [25])[0]
            g = blur(sat(np.clip(x - thr, 0, 1) / (1 - thr), 0), rad * 1.4); x = 1 - (1 - x) * (1 - g * inten * 7)
        x = np.clip(x, 0, 1)
    return x

STILL_DUR = 60.0
STILL_FPS = '60'   # must equal the clip's frame rate: at the 25 fps default the masks held graded frames back by 1-3 frames (2026-12-22)

def grade_clip(src, ss, dur, out, stack_name, pre_vf=None, mix=1.0):
    """Grade a clip piece with the compiled ffmpeg graph (fast path; used by build_xsf GRADE='ae:NAME')."""
    import subprocess, json as _j
    pr = _j.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'json', src]))['streams'][0]
    global STILL_DUR, STILL_FPS; STILL_DUR = dur + 0.5; STILL_FPS = pr['r_frame_rate']
    ins, fc = compile_ffmpeg(stack_name, pr['width'], pr['height'], '/tmp/claude-0/aeff')
    # count frames instead of trusting seek timestamps: a start time just under a frame made the masks repeat the first 3 frames
    fc = fc.replace('[0:v]format=gbrp16le', f"[0:v]settb={'/'.join(pr['r_frame_rate'].split('/')[::-1])},setpts=N,format=gbrp16le", 1)
    if pre_vf: fc = fc.replace('[0:v]settb', f'[0:v]{pre_vf},settb', 1)
    if mix < 0.999:   # lessen the CC: crossfade graded over the (pre-processed) source
        fc = fc.replace('format=gbrp16le[t0]', 'format=gbrp16le,split[t0][mix0]', 1)
        last = fc.rsplit(';', 1)[1]; head = fc.rsplit(';', 1)[0]
        lab = last.split(']')[0] + ']'
        fc = head + f";{lab}format=gbrpf32le[mixa];[mix0]format=gbrpf32le[mixb];[mixa][mixb]blend=all_mode=normal:all_opacity={mix:.3f},format=yuv420p[out]"
    subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{max(0, ss - 0.002):.4f}', '-t', f'{dur:.3f}', '-i', src] + ins +
                   ['-filter_complex', fc, '-map', '[out]', '-t', f'{dur:.3f}', '-an', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', out], check=True)

def grade_clip_numpy(src, ss, dur, out, stack_name, pre_vf=None):
    """Reference path: decode, run the numpy AE CC model per frame, encode (slow)."""
    import subprocess, json as _j
    cv2.setNumThreads(2)
    pr = _j.loads(subprocess.check_output(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,r_frame_rate', '-of', 'json', src]))['streams'][0]
    W, H = pr['width'], pr['height']; fps = pr['r_frame_rate']
    st = parse(os.path.join(os.path.dirname(__file__), '..', '..', 'footage', 'packs', 'aepack', stack_name + '.ffx'))
    dec = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{ss:.3f}', '-i', src, '-t', f'{dur:.3f}', '-an'] + (['-vf', pre_vf] if pre_vf else []) +
                           ['-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}', '-r', fps, '-i', '-',
                            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out], stdin=subprocess.PIPE)
    n = W * H * 3
    while True:
        buf = dec.stdout.read(n)
        if len(buf) < n: break
        x = np.frombuffer(buf, np.uint8).reshape(H, W, 3).astype(np.float32) / 255
        enc.stdin.write((apply(x, st, H, W) * 255 + .5).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait(); dec.wait()

# ---------------- fast path: compile a CC stack into one ffmpeg filter graph ----------------
POINT_TOOLS = {'expo', 'cont', 'husa', '2stp', 'fltr', 'haze', 'csta', 'cmix', 'shad', 'mjo2', 'crv2', 'lut', 'flex', 'lgg2'}
POINT_FX = {'ADBE Exposure2', 'ADBE Brightness & Contrast 2', 'ADBE HUE SATURATION', 'BCC3Brightness-Contrast', 'ADBE Solid Composite', 'ADBE Lumetri'}

def flatten(stack):
    """Stack -> flat op list. Looks are unrolled; the Look's overall strength is folded into each tool's strength."""
    ops = []
    for s in stack:
        if 'look' in s:
            tools, strn = s['look']
            for tl in tools:
                if tl[0] == 'lnsd': continue
                ops.append(dict(kind='tool', name=tl[0], v=tl[1], ts=tl[2] * strn, cube=tl[3] if tl[0] == 'lut' else None))
        else:
            ops.append(dict(kind='fx', name=s['fx'], p=s['p'], file=s.get('file')))
    return ops

def is_point(op): return (op['kind'] == 'tool' and op['name'] in POINT_TOOLS) or (op['kind'] == 'fx' and op['name'] in POINT_FX)

def run_point(x, ops):
    for op in ops:
        if op['kind'] == 'tool':
            z = x + (apply_lut_tri(x, op['cube']) - x) * op['v'][0] if op['name'] == 'lut' else mb_tool(x, op['name'], op['v'], 1, 1)
            x = np.clip(x + (z - x) * op['ts'], 0, 1)
        else:
            x = apply(x, [dict(fx=op['name'], p=op['p'])], 1, 1)
    return x

def bake_cube(ops, fn, N=65):
    v = np.linspace(0, 1, N, dtype=np.float32); R, G, B = np.meshgrid(v, v, v, indexing='ij')
    out = run_point(np.stack([R, G, B], -1).reshape(-1, 1, 3), ops).reshape(N, N, N, 3)
    with open(fn, 'w') as o:
        o.write(f'LUT_3D_SIZE {N}\n')
        for b in range(N):
            for g in range(N):
                for r in range(N): o.write('%.5f %.5f %.5f\n' % tuple(out[r, g, b]))

def save_mask(a, fn, scale=32768.0):
    """Float mask/gain (H,W[,3]) -> 16-bit PNG (value*scale)."""
    a = np.clip(a * scale, 0, 65535).astype(np.uint16)
    if a.ndim == 2 or a.shape[-1] == 1: a = np.repeat(a.reshape(a.shape[0], a.shape[1], 1), 3, -1)
    cv2.imwrite(fn, a[..., ::-1])

def compile_ffmpeg(stack_name, W, H, wd):
    """Returns (extra_inputs, filter_complex) mapping [0:v] -> [out]. Masks/LUTs are cached in wd."""
    os.makedirs(wd, exist_ok=True)
    st = parse(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'footage', 'packs', 'aepack', stack_name + '.ffx'))
    fit_cube = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'footage', 'packs', 'aepack', stack_name + '.fit.cube')
    if os.path.exists(fit_cube):   # colour fitted from the pack's own demo before/after pairs (tools/xs/fit_cc.py); keep only the sharpening from the .ffx
        keep = []
        for s in st:
            if s['fx'] in ('S_Sharpen', 'BCC3Unsharp Mask', 'ADBE Sharpen', 'S_Vignette'): keep.append(s)
            elif 'look' in s:   # spatial Look tools only (fringing, edge blur, lens vignette); colour is in the fit
                tl = [t for t in s['look'][0] if t[0] in ('chab', 'lenv')]
                if tl: keep.append(dict(fx=s['fx'], p={}, look=(tl, s['look'][1])))
        st = keep + [dict(fx='__fitlut', p={}, file=os.path.abspath(fit_cube))]
    ops = flatten(st); inputs = []; fl = []; cur = '[0:v]'; k = [0]
    def lab():
        k[0] += 1; return f'[t{k[0]}]'
    def still(arr, name, scale=32768.0):
        fn = f'{wd}/{stack_name}_{W}x{H}_{name}.png'
        if not os.path.exists(fn): save_mask(arr, fn, scale)
        inputs.extend(['-loop', '1', '-framerate', STILL_FPS, '-t', f'{STILL_DUR:.3f}', '-i', fn]); return f'[{len(inputs) // 8}:v]'
    fl.append(f'{cur}format=gbrp16le[t0]'); cur = '[t0]'
    i = 0; run = []
    def flush_point():
        nonlocal cur
        if not run: return
        fn = f'{wd}/{stack_name}_pt{len(fl)}.cube'
        if not os.path.exists(fn): bake_cube(list(run), fn)
        run.clear()
        o = lab(); fl.append(f"{cur}lut3d=file='{fn}':interp=tetrahedral{o}"); cur = o
    def gain(g, name):   # multiply by a static gain map (g up to 2.0)
        nonlocal cur
        m = still(g.astype(np.float32), name); o = lab(); mf = lab(); a = lab()
        # gain = A * mask * 2 (mask stored at 0.5 scale). blend after unsharp mis-negotiates formats; multiply is safe
        fl.append(f"{m}format=gbrp16le{mf}"); fl.append(f"{cur}format=gbrp16le{a}"); fl.append(f"{a}{mf}multiply=scale=2:offset=0{o}"); cur = o
    def sharpen(sig, amt):
        nonlocal cur
        a, b, bb, o = lab(), lab(), lab(), lab()
        # A + amt*(A-gauss(A)) exactly as the numpy model, in float (16-bit blends wrap/clip)
        d = lab()
        fl.append(f"{cur}format=gbrpf32le,split{a}{b};{b}gblur=sigma={sig:.2f}{bb};{a}{bb}blend=all_mode=grainextract{d}")
        a2 = lab(); fl[-1] = fl[-1].replace(f"split{a}{b}", f"split=3{a}{b}{a2}")
        x = a2
        while amt > 1e-4:
            st = min(1.0, amt); amt -= st; o = lab()
            if amt > 1e-4:
                d1, d2 = lab(), lab(); fl.append(f"{d}split{d1}{d2}"); dd, d = d1, d2
            else: dd = d
            fl.append(f"{x}{dd}blend=all_mode=grainmerge:all_opacity={st:.4f}{o}"); x = o
        o = lab(); fl.append(f"{x}format=gbrp16le{o}"); cur = o
    def screen_glow(thr, sig, amt, desat=False, sc=None):
        nonlocal cur
        a, b, c, o = lab(), lab(), lab(), lab()
        pre = 'colorchannelmixer=.2126:.7152:.0722:0:.2126:.7152:.0722:0:.2126:.7152:.0722,' if desat else ''
        t = int(thr * 65535); sc = (sc or 1.0 / max(1e-3, 1 - thr)) * min(1.0, amt); an = lab()
        # screen at opacity amt == 1-(1-A)(1-amt*B); 16-bit blend=screen overflows, multiply is exact
        fl.append(f"{cur}split{a}{b};{b}{pre}lutrgb=r='clip((val-{t})*{sc:.4f},0,65535)':g='clip((val-{t})*{sc:.4f},0,65535)':b='clip((val-{t})*{sc:.4f},0,65535)',gblur=sigma={sig:.1f},negate{c};"
                  f"{a}negate{an};{an}{c}blend=all_mode=multiply,negate{o}"); cur = o
    for op in ops:
        if is_point(op): run.append(op); continue
        flush_point()
        n = op['name']; v = op.get('v'); ts = op.get('ts', 1.0)
        if op['kind'] == 'fx':
            p = op['p']
            if n == 'S_Sharpen': sharpen(p.get('0051', [26.88])[0] / 4 / 2, p.get('0050', [0.5])[0] * 1.6)
            elif n == 'BCC3Unsharp Mask': sharpen(p['0002'][0] / 2.5 / 2, p['0003'][0] / 14)
            elif n == 'S_Vignette':   # Sapphire vignette: darken corners (amount ~0.4)
                r = radial(H, W); gain(1 - p.get('0057', [0.4])[0] * 0.9 * sstep(0.3, 1.0, r)[..., 0][..., None].repeat(3, -1), f'svig{len(fl)}')
            elif n == 'ADBE Sharpen': sharpen(0.8, p.get('0001', [10])[0] / 40)   # AE Sharpen: 3x3 kernel, amount 0-100
            elif n == '__fitlut':
                o = lab(); fl.append(f"{cur}lut3d=file='{op['file']}':interp=tetrahedral{o}"); cur = o
            elif n == 'BCC Fast Film Glow':
                thr = p.get('7995588', [50])[0] / 100; inten = p.get('7995647', [5])[0] / 100; rad = p.get('7995540', [25])[0]
                screen_glow(thr, rad * 1.4 / 2, inten * 7, desat=True)
            elif n == 'ADBE 4ColorGradient':
                cols = [np.array(p[q][1:4]) / 255 for q in ('0002', '0004', '0006', '0008')]
                yy, xx = _grid(H, W); u = (xx / W)[..., None]; vv = (yy / H)[..., None]
                g = cols[0]*(1-u)*(1-vv) + cols[1]*u*(1-vv) + cols[2]*(1-u)*vv + cols[3]*u*vv
                m = still(g.astype(np.float32), 'grad4', 65535); o = lab()
                fl.append(f"{cur}format=gbrp16le[sl0];{m}format=gbrp16le[sl1];[sl0][sl1]blend=all_mode=softlight:all_opacity={p['0013'][0] / 100:.3f}:shortest=1{o}"); cur = o
            continue
        # spatial Looks tools (masks from the same model code, at this resolution)
        one = np.ones((H, W, 1), np.float32) * 0.5
        if n in ('vign', 'grad'):
            g = mb_tool(np.ones((H, W, 3), np.float32), n, v, H, W)[..., :1]; gain(1 + (g - 1) * ts, n + str(k[0]))
        elif n in ('spex', 'grex'):
            g = (mb_tool(one.repeat(3, -1), n, v, H, W) / 0.5)[..., :1]; gain(1 + (g - 1) * ts, n + str(k[0]))
        elif n == 'edgs':
            r = radial(H, W); m = (sstep(0.35, 0.75, r) * min(1, v[0] / 3) * ts)[..., 0]
            mk = still(m, 'edgs' + str(k[0]), 65535); a, b, c, o = lab(), lab(), lab(), lab()
            fl.append(f"{cur}split{a}{b};{b}gblur=sigma=4.5{c};{a}{c}{mk}maskedmerge{o}"); cur = o
        elif n == 'lenv':   # MB lens vignette: amount %, size
            r = radial(H, W); gain(1 - (v[0] / 100) * ts * 0.85 * sstep(0.35, 1.05, r)[..., 0][..., None].repeat(3, -1), f'lenv{len(fl)}')
        elif n == 'chab':
            s = max(1, int(round(v[0] * ts * 0.6 * H / 1080))) if v[0] * ts > 0.3 else 0   # MB chroma aberration: ~1-2 px at 1080p
            if s: o = lab(); fl.append(f"{cur}rgbashift=rh={-s}:bh={s}:edge=smear{o}"); cur = o
        elif n in ('diff', 'odif'):
            screen_glow(0.55, 12.5, min(1.0, v[0] / 100) * 0.45 * ts, sc=2.0)
    flush_point()
    o = lab(); fl.append(f'{cur}format=yuv420p[out]')
    return inputs, ';'.join(fl)


if __name__ == '__main__' and len(sys.argv) > 1 and sys.argv[1] == 'clip':
    mix = 1.0
    if sys.argv[2] == '--mix': mix = float(sys.argv[3]); del sys.argv[2:4]
    grade_clip(sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5], sys.argv[6], sys.argv[7] if len(sys.argv) > 7 else None, mix)
elif __name__ == '__main__':
    src, od = sys.argv[1], sys.argv[2]; os.makedirs(od, exist_ok=True)
    im = cv2.cvtColor(cv2.imread(src), cv2.COLOR_BGR2RGB).astype(np.float32) / 255; H, W = im.shape[:2]
    rep = {}
    for f in sorted(os.listdir('footage/packs/aepack')):
        if not f.endswith('.ffx'): continue
        st = parse('footage/packs/aepack/' + f); name = f[:-4]
        out = apply(im.copy(), st, H, W)
        cv2.imwrite(f'{od}/{name}.png', cv2.cvtColor((out * 255 + .5).astype(np.uint8), cv2.COLOR_RGB2BGR))
        rep[name] = [dict(fx=s['fx'], look=[(tl[0] if tl[0] != 'lut' else 'LUT ' + tl[4], [round(a, 4) for a in tl[1][:14]], round(tl[2], 2)) for tl in s['look'][0]] if 'look' in s else None,
                          look_strength=round(s['look'][1], 2) if 'look' in s else None) for s in st]
        print(name, '>'.join(s['fx'] for s in st))
    json.dump(rep, open(f'{od}/stacks.json', 'w'), indent=1)
