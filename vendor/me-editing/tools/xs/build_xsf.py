"""xstariix-style builder, FULL vertical frame (no split screen): the vlog cropped 9:16 around the speaker's face,
with the refs' captions / action text / colour flashes / red circles / emoji / B&W time skip / fire-burst loop.
usage: python3 tools/xs/build_xsf.py tools/xs/projects/<name>.py

SEGS: each segment = aud (source ranges we hear, from the demucs vocal stems) + v (clips filling the segment):
  v clip = (src_start, cx, cy, zoom[, length]); cx='face' tracks the biggest face, cx=[[t,x],...] follows keyframes.
fx times are seconds from the segment start. Writes public/xs/<name>.wav and src/xs/<name>.json."""
import importlib.util, json, os, re, subprocess, sys
import cv2, numpy as np

spec = importlib.util.spec_from_file_location('p', sys.argv[1]); P = importlib.util.module_from_spec(spec); spec.loader.exec_module(P)
FPS = getattr(P, 'FPS', 24000 / 1001)
W, H = 1080, 1920
CROP_PAD = getattr(P, 'CROP_PAD', 0)   # rows hidden top+bottom by a final 3:4 crop (deagzzz refs are 1440x1920 = 3:4)
VH = getattr(P, 'VH', 975)          # never show source rows below this (the Marlon vlog burns subtitles there)
ENTER = getattr(P, 'ENTER', ['bw', 'white', 'bw', 'yellow'])
# Pass 3 replica-calibrated against 7 @deagzzzshorts histograms + a1_d1 side-by-side audit:
# preserves studio shadow texture (no black_p05=2 crush), lifts upper mids/highlights, prevents sat_p90=1.0 clipping, sharper large-radius clarity
DEAGZZZ_GRADE = "hqdn3d=1.6:1.6:3.5:3.5,curves=m='0/0 0.06/0.045 0.48/0.52 0.80/0.89 1/1',eq=contrast=1.10:saturation=1.04:gamma=1.05,gblur=sigma=0.35,unsharp=13:13:0.65:5:5:0.0,cas=strength=0.58"
# Poori CC1 (preset_poori.xml L3-L9): highlightshadow(highlights=1.10, shadows=0.88) + satvib(sat=+0.155) + soft-light contrast + clean clarity
POORI_CC1_GRADE = "hqdn3d=1.5:1.5:3.0:3.0,curves=m='0/0 0.12/0.095 0.50/0.525 0.82/0.915 1/1',eq=contrast=1.12:saturation=1.155:gamma=1.04,unsharp=13:13:0.55:5:5:0.0,cas=strength=0.52"
# Poori CC2 (preset_poori.xml L31-L38): CC1 + cool cyan-teal multiply (-177.5°) & soft-light (-123.2°) balance + satvib(+0.155)
POORI_CC2_GRADE = "hqdn3d=1.5:1.5:3.0:3.0,curves=m='0/0 0.12/0.09 0.50/0.515 0.82/0.91 1/1':r='0/0 0.5/0.47 1/0.97':g='0/0 0.5/0.51 1/1':b='0/0 0.5/0.54 1/1',eq=contrast=1.13:saturation=1.155:gamma=1.03,unsharp=13:13:0.55:5:5:0.0,cas=strength=0.54"
# vipfx CC #1 (CC + SHAKE #1 L3-L13): rich shadow depth (-0.70 subtract @ 0.44) + soft-light satvib(+0.285, vib=1.37) + highlightshadow(1.06, 1.14) + cool cyan-blue balance
VIPFX_CC1_GRADE = "hqdn3d=1.4:1.4:3.0:3.0,curves=m='0/0 0.10/0.075 0.48/0.51 0.84/0.91 1/1':r='0/0 0.5/0.485 1/0.98':g='0/0 0.5/0.505 1/1':b='0/0 0.5/0.535 1/1',eq=contrast=1.14:saturation=1.22:gamma=1.05,unsharp=13:13:0.55:5:5:0.0,cas=strength=0.52"
# vipfx CC #2 (CC + SHAKE #2 L3-L9): warm colortemperature(6.30) + crisp sharpen(1.0, r=1.5) + highlights lift + cool shadow contrast
VIPFX_CC2_GRADE = "hqdn3d=1.4:1.4:3.0:3.0,curves=m='0/0 0.10/0.08 0.50/0.53 0.80/0.92 1/1':r='0/0 0.5/0.52 1/1':g='0/0 0.5/0.505 1/1':b='0/0 0.5/0.48 1/0.97',eq=contrast=1.13:saturation=1.12:gamma=1.04,unsharp=9:9:0.75:5:5:0.0,cas=strength=0.60"
# Speed Edits CC 1 (footage/packs/speededits/cc.xml + limes.mp4 proof in out/neon9/cc/):
# L1 highlightshadow(1.19, 0.88) + L2 grayscale soft-light S-curve + neutral daylight trim + crisp clarity + 1px RGB fringe + vignette
SE_CC1_GRADE = "hqdn3d=1.4:1.4:3.0:3.0,curves=m='0/0.018 0.08/0.052 0.25/0.225 0.50/0.525 0.78/0.835 0.92/0.945 1/1':r='0/0 0.50/0.490 1/0.992':b='0/0 0.50/0.510 1/1.000',eq=contrast=1.08:saturation=0.92:gamma=1.02,unsharp=9:9:0.85:5:5:0.0,cas=strength=0.65,rgbashift=rh=-1:bh=1,vignette=angle=0.38:mode=forward"
# Speed Edits CC 2: cool cyan-blue L1 (#00b9ff) + cool teal L2 colorize(-123.2 deg) soft-light + satvib(+0.155) + crisp clarity
SE_CC2_GRADE = "hqdn3d=1.4:1.4:3.0:3.0,curves=m='0/0.018 0.08/0.055 0.25/0.230 0.50/0.515 0.78/0.820 0.92/0.935 1/1':r='0/0 0.50/0.468 1/0.965':g='0/0 0.50/0.506 1/1.000':b='0/0 0.50/0.548 1/1.000',eq=contrast=1.09:saturation=1.10:gamma=1.02,unsharp=9:9:0.82:5:5:0.0,cas=strength=0.62,rgbashift=rh=-1:bh=1,vignette=angle=0.38:mode=forward"
# Speed Edits CC 3: grayscale soft-light + L6 satvib(-0.33) moody desaturated storytelling grade
SE_CC3_GRADE = "hqdn3d=1.4:1.4:3.0:3.0,curves=m='0/0.018 0.08/0.052 0.25/0.225 0.50/0.515 0.78/0.815 0.92/0.935 1/1',eq=contrast=1.08:saturation=0.63:gamma=1.01,unsharp=9:9:0.78:5:5:0.0,cas=strength=0.60,vignette=angle=0.42:mode=forward"
TMP = f'footage/xs_{P.NAME}'; os.makedirs(TMP, exist_ok=True)
fr = lambda s: int(round(s * FPS))
def auto_expose(c, d):
    """Per-shot exposure match to the @deagzzzshorts reference grade (Team task 8 QA, measured on the 9:16 crop):
    pre-grade levels so each shot's crop lands near luma_mean ~98 / white_p95 ~232 / black_p05 ~12 after DEAGZZZ_GRADE."""
    import numpy as np, cv2
    cap = cv2.VideoCapture(c.get('srcfile', P.SRC)); fps_s = cap.get(5) or 30.0
    cw = 1080.0 / c['s'] if c.get('s') else cap.get(4) * 9 / 16
    cx = float(np.median(c['cx'])) if c.get('cx') else cap.get(3) / 2
    ys = []
    for k in range(5):
        cap.set(0, (c['src'] + d * (k + 0.5) / 5) * 1000.0); ok, f = cap.read()
        if not ok: continue
        x0 = int(max(0, min(f.shape[1] - cw, cx - cw / 2)))
        y = cv2.cvtColor(f[:, x0:x0 + int(cw)], cv2.COLOR_BGR2GRAY)
        ys.append(cv2.resize(y, (y.shape[1] // 4, y.shape[0] // 4)).ravel())
    if not ys: return 'null'
    y = np.concatenate(ys).astype(float) / 255.0
    lo, hi = np.percentile(y, 2), np.percentile(y, 97)
    hi_t = min(1.0, max(hi, lo + 0.3)) if hi > 0.95 else min(1.0, hi / 0.95)  # white point gain, capped
    hi_t = max(hi_t, 0.70)                                                      # never more than ~1.43x gain
    lo_t = max(0.0, min(lo, 0.05)) * 0.5
    def m(v, g): return np.clip((v - lo_t) / (hi_t - lo_t), 0, 1) ** (1 / g)
    g = 1.0
    for _ in range(40):  # solve gamma so the mean lands cleanly on ~0.36 without cheek blowout
        mu = m(y, g).mean(); g *= 1 + 1.2 * (0.36 - mu)
        g = float(np.clip(g, 0.8, 1.65))
    pts = [0.0, 0.1, 0.25, 0.5, 0.75, 1.0]
    lift = 0.025
    cur = ' '.join(f'{x:.3f}/{lift + (1 - lift) * float(m(np.array(x), g)):.3f}' for x in pts)
    return f"curves=m='{cur}'"

def run(c): subprocess.run(c, check=True)

def stem_for(t):
    for path, off, dur in P.STEMS:
        if off <= t < off + dur: return path, off
    raise SystemExit(f'no stem covers {t}')

def words_for(a, b):
    out = []
    for path, off in P.WORDS:
        for s in json.load(open(path)):
            for w in s['w']:
                t0, t1 = w[0] + off, w[1] + off
                d = max(t1 - t0, 0.06)
                if a - 0.15 <= t0 and min(t0 + d, b) - max(t0, a) > 0.5 * d and not (t1 - t0 < 0.01 and any(x0 <= t0 <= x1 for x0, x1 in getattr(P, 'DROP_RANGES', []))):
                    out.append([t0, min(t1, b), w[2].strip()])
    out.sort(key=lambda w: w[0]); m = []
    for w in out:
        if m and (w[2].startswith("'") or w[2].startswith('-')): m[-1][2] += w[2]; m[-1][1] = w[1]; continue
        if m and w[2] == m[-1][2] and abs(w[0] - m[-1][0]) < 0.05: continue
        m.append(w)
    return [tuple(w) for w in m]


ALLW = []
for _p, _o in P.WORDS:
    for _s in json.load(open(_p)):
        for _w in _s['w']:
            if _w[1] - _w[0] >= 0.02: ALLW.append((_w[0] + _o, _w[1] + _o))
ALLW.sort()
def env(t0, t1):
    path, off = stem_for(t0)
    x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-ss', f'{max(0, t0 - off):.3f}', '-t', f'{t1 - t0:.3f}', '-i', path, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'],
                                     capture_output=True).stdout, np.int16).astype(float) / 32768
    h = 160; n = max(1, (len(x) - 320) // h)
    return np.array([20 * np.log10(np.sqrt((x[i * h:i * h + 320] ** 2).mean()) + 1e-7) for i in range(n)])  # 20 ms windows, 10 ms hop
def quiet_thr(t):
    e = env(max(0.0, t - 1.5), t + 1.5)
    return max(-38.0, float(np.percentile(e, 15)) + 6.0)   # relative to the local floor (helicopter noise leaks into the vocal stem)
def snap_out(b):
    inw = [w for w in ALLW if w[0] < b < w[1] + 0.02]
    b0 = max([b] + [w[1] for w in inw]); nxt = min([w[0] for w in ALLW if w[0] > b0 + 0.01] + [b0 + 0.9])
    hi = max(b0 + 0.04, min(b0 + 0.9, nxt + 0.04)); e = env(b0, hi); q = np.where(e < quiet_thr(b0))[0]
    return round(b0 + 0.01 * (q[0] if len(q) else int(np.argmin(e))) + 0.03, 3)
def snap_in(a):
    inw = [w for w in ALLW if w[0] - 0.02 < a < w[1]]
    a0 = min([a] + [w[0] for w in inw]); prv = max([w[1] for w in ALLW if w[1] < a0 - 0.01] + [a0 - 0.6])
    lo = min(a0 - 0.04, max(a0 - 0.6, prv - 0.04)); e = env(lo, a0); q = np.where(e < quiet_thr(a0))[0]
    return round(lo + 0.01 * (q[-1] if len(q) else int(np.argmin(e))) - 0.01, 3)

DET = cv2.FaceDetectorYN.create('models/yunet.onnx', '', (960, 540), 0.6, 0.3, 5000)
def gs(a, sigma):
    a = np.asarray(a, float)
    if len(a) < 3: return a
    r = int(3 * sigma); k = np.exp(-0.5 * (np.arange(-r, r + 1) / sigma) ** 2); k /= k.sum()
    return np.convolve(np.pad(a, r, mode='edge'), k, 'valid')
SW, SH = getattr(P, 'SRC_W', 1920), getattr(P, 'SRC_H', 1080)
LAST_Y = None
def face_track(src, n, fallback, path=None):
    """source-x centre per output frame for n frames from src (biggest face, smoothed, speed-limited)"""
    global LAST_Y
    cap = cv2.VideoCapture(path or P.SRC); cap.set(cv2.CAP_PROP_POS_MSEC, src * 1000); xs = []; YS = []; LAST_Y = None
    step = 24000 / 1001 / FPS   # source frames per output frame
    k = SW / 960; DET.setInputSize((960, int(round(SH / k))))
    last_si, f, ok = -1, None, True
    for i in range(n):
        si = int(i * step)
        while last_si < si and ok:
            ok, f = cap.read(); last_si += 1
        if not ok: xs.append(None); YS.append(None); continue
        _, d = DET.detect(cv2.resize(f, (960, int(round(SH / k)))))
        if d is None: xs.append(None); YS.append(None); continue
        b = max(d, key=lambda r: r[2] * r[3]); xs.append(float((b[0] + b[2] / 2) * k)); YS.append(float((b[1] + b[3] / 2) * k))
        continue
    have = [x for x in xs if x is not None]
    if len(have) < max(2, 0.25 * n): return [float(fallback)] * n
    idx = np.arange(n); ok = np.array([x is not None for x in xs])
    x = np.interp(idx, idx[ok], np.array([v for v in xs if v is not None]))
    HF = getattr(P, 'HEAD_FOLLOW', False)
    sg = 3.0 * FPS / 23.976 if HF else 6
    x = gs(x, sg)
    y = x.copy()
    lim = 6 * 23.976 / FPS * (2.0 if HF else 1.0)
    for i in range(1, n): y[i] = y[i - 1] + np.clip(x[i] - y[i - 1], -lim, lim)
    if not HF and np.ptp(y) < 40: y[:] = np.median(y)
    oky = np.array([v is not None for v in YS])
    if HF and oky.sum() >= 2:
        yy = np.interp(idx, idx[oky], np.array([v for v in YS if v is not None])); LAST_Y = [round(float(v), 1) for v in gs(yy, sg)]
    return [round(float(v), 1) for v in y]

def place(cx, cy, z):
    s = H / VH * z; vw = W / s
    cx = min(SW - vw / 2, max(vw / 2, cx))
    top = min(CROP_PAD, max(H - VH * s - CROP_PAD, H / 2 - cy * s))
    return s, cx, top

def main():
    segs, clips, t_out, pieces = [], [], 0.0, []
    for si, S in enumerate(P.SEGS):
        if 'raw' in S:  # prebuilt piece (speed-ramped rewind): its own file + audio
            dur = S['raw']['dur']; aud_file = S['raw']['audio']
            pieces.append(aud_file)
        else:
            if not S.get('nosnap'):
                S['aud'] = [((r[0] if 'pin_in' in r[2:] else snap_in(r[0])), (r[1] if 'pin_out' in r[2:] else snap_out(r[1]))) for r in S['aud']]
            aud = S['aud']; dur = sum(b - a for a, b in aud) + S.get('tail', 0.0)
            for a, b in aud:
                path, off = stem_for(a); p = f'{TMP}/a{len(pieces):02d}.wav'; d = b - a
                run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{a - off:.4f}', '-t', f'{d:.4f}', '-i', path, '-ac', '2', '-ar', '48000',
                     '-af', f'afade=t=in:d=0.008,afade=t=out:st={max(0, d - 0.008):.4f}:d=0.008', p])
                pieces.append(p)
            if S.get('tail'):
                p = f'{TMP}/a{len(pieces):02d}.wav'
                run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-t', f"{S['tail']:.4f}", p]); pieces.append(p)
        used = 0.0; vs = S['v']
        # 'sync' clips follow the (snapped) audio: one sub-clip per audio range, so lips always match the voice
        def sync_parts(t0s, ln):
            out, tc = [], 0.0
            for a, b in S.get('aud', []):
                d = b - a; lo, hi = max(t0s, tc), min(t0s + ln, tc + d)
                if hi > lo + 1e-6: out.append((a + (lo - tc), hi - lo))
                tc += d
            if t0s + ln > tc + 1e-6:  # tail (silence after the last range): keep rolling the last range
                last = S['aud'][-1]; out.append((last[1] + max(0.0, t0s - tc), t0s + ln - max(tc, t0s), 'tail'))
            return out
        for k, c in enumerate(vs):
            src, cx, cy, z = c[:4]; z = z * getattr(P, 'ZOOM_MUL', 1.0); ln = c[4] if len(c) > 4 and c[4] is not None and k < len(vs) - 1 else dur - used
            parts = sync_parts(used, ln) if src == 'sync' else [(src, ln)]
            for j, part in enumerate(parts):
                psrc, pln = part[0], part[1]; is_tail = len(part) > 2
                a0, a1 = fr(t_out + used), fr(t_out + used + pln); n = a1 - a0
                if n <= 0: used += pln; continue
                LAST_Y = None
                if cx == 'face': xs = face_track(psrc, n, c[5] if len(c) > 5 and c[5] is not None else SW / 2, S.get('src'))
                elif isinstance(cx, list): xs = [float(np.interp(i / FPS, [q[0] for q in cx], [q[1] for q in cx])) for i in range(n)]
                else: xs = [float(cx)] * n
                ly = globals().get('LAST_Y')
                if cx == 'face' and getattr(P, 'HEAD_FOLLOW', False) and ly:
                    # camera follows the head vertically too: face held at HEAD_Y (output px); cy = fallback face row
                    hy = getattr(P, 'HEAD_Y', 720); s0 = H / VH * z
                    cys = [v + (H / 2 - hy) / s0 for v in ly]
                else:
                    cys = [cy] * n
                pl = [place(x, cyv, z) for x, cyv in zip(xs, cys)]
                early_block = (a0 < fr(1.0)) and not getattr(P, 'ALLOW_EARLY_FX', False)
                seg_ent = S.get('enter')
                if a0 == 0 or early_block or is_tail:
                    ent = None
                elif seg_ent is not None:
                    ent = seg_ent[k % len(seg_ent)] if isinstance(seg_ent, list) else (seg_ent if k == 0 else None)
                elif S.get('noenter'):
                    ent = None
                else:
                    ent = ENTER[len(clips) % len(ENTER)]
                clip_d = dict(f0=a0, n=n, src=round(psrc, 3), enter=ent, srcfile=S.get('src', P.SRC), sw=SW, sh=SH,
                              file=S['raw']['video'] if 'raw' in S else None,
                              s=round(pl[0][0], 5), top=round(pl[0][2], 1), cx=[round(p[1], 1) for p in pl], bw=bool(S.get('bw')))
                if len(set(round(p[2], 1) for p in pl)) > 1: clip_d['tops'] = [round(p[2], 1) for p in pl]
                if S.get('float'): clip_d['float'] = True
                if S.get('zoom') is not None: clip_d['zoom'] = float(S['zoom'])
                if S.get('freeze'): clip_d['_freeze'] = S['freeze']
                if S.get('slowmo'): clip_d['_slowmo'] = float(S['slowmo'])
                if S.get('grade'): clip_d['_grade'] = S['grade']
                clips.append(clip_d)
                used += pln
        ws, tc = [], t_out
        for a, b in S.get('aud', []):
            for (w0, w1, t) in words_for(a, b): ws.append((tc + (w0 - a), tc + (w1 - a), t))
            tc += b - a
        segs.append(dict(i=si, f0=fr(t_out), n=fr(t_out + dur) - fr(t_out), words=ws, S=S, t0=t_out, dur=dur))
        t_out += dur
    total = fr(t_out)

    # ---- captions (word by word, max 2 balanced lines, clear at phrase ends, multi-word + single-word COLORS)
    def clean(t):
        t = t.upper()
        for k, v in getattr(P, 'CENSOR', {}).items(): t = re.sub(rf'\b{k}\b', v, t)
        return re.sub(r"[^A-Z0-9'?!*,.\-$]", '', t)
    caps = []; brk = [x.split() for x in getattr(P, 'BREAK_BEFORE', [])]; col = getattr(P, 'COLORS', {})
    # Split COLORS into multi-word phrases (longest-match-first) and single-word fallbacks
    phrase_cols = sorted(
        [([p.strip(',.?!') for p in k.upper().split()], v) for k, v in col.items() if ' ' in k.strip()],
        key=lambda x: -len(x[0])
    )
    single_cols = {k.upper(): v for k, v in col.items() if ' ' not in k.strip()}
    def color_words(word_list):
        """Return list of color tokens for word_list [(a,b,text), ...], matching multi-word phrases first."""
        toks_raw = [w[2].strip(',') for w in word_list]
        toks_norm = [t.strip(',.?!') for t in toks_raw]
        res = [None] * len(word_list)
        i = 0
        while i < len(word_list):
            matched = False
            for ptoks, pcol in phrase_cols:
                L = len(ptoks)
                if i + L <= len(word_list) and toks_norm[i:i + L] == ptoks:
                    for j in range(L): res[i + j] = pcol
                    i += L; matched = True; break
            if not matched:
                res[i] = single_cols.get(toks_raw[i], single_cols.get(toks_norm[i], 'white'))
                i += 1
        return res
    for sg in segs:
        if sg['S'].get('nocaps'): continue
        ws = [(a, b, clean(t)) for a, b, t in sg['words']]
        for k, v in getattr(P, 'FIX', {}).items():
            ks, vv = k.split(), v.split(); toks = [w[2].strip(',.?!') for w in ws]
            for i in range(len(toks) - len(ks) + 1):
                if toks[i:i + len(ks)] == [x.strip(',.?!') for x in ks]:
                    a0, b0 = ws[i][0], ws[i + len(ks) - 1][1]; st = (b0 - a0) / len(vv)
                    ws = ws[:i] + [(a0 + j * st, a0 + (j + 1) * st, x) for j, x in enumerate(vv)] + ws[i + len(ks):]; break
        cur = []
        LC = getattr(P, 'LINE_CHARS', 18)
        MW = getattr(P, 'MAX_WORDS', 6)
        def flush(end):
            if not cur: return
            toks = [w[2].strip(',') for w in cur]
            wcols = color_words(cur)
            tagged = [(w[0], w[1], w[2].strip(','), c) for w, c in zip(cur, wcols)]
            if len(' '.join(toks)) <= LC or len(cur) < 3: lines = [tagged]
            else:
                b = min(range(1, len(cur)), key=lambda k: max(len(' '.join(toks[:k])), len(' '.join(toks[k:])))); lines = [tagged[:b], tagged[b:]]
            caps.append(dict(f0=fr(cur[0][0]), f1=fr(end), lines=[[dict(t=w[2], f=fr(w[0]), c=w[3]) for w in l] for l in lines]))
        for i, w in enumerate(ws):
            nxt = ws[i + 1][0] if i + 1 < len(ws) else sg['t0'] + sg['dur']; up = [x[2].strip(',.?!') for x in ws[i + 1:i + 4]]
            cur.append(w)
            if re.search(r'[.?!]$', w[2]) or len(cur) >= MW or len(' '.join(x[2] for x in cur)) >= 2 * LC - 4 or nxt - w[1] > 0.3 or i + 1 == len(ws) or any(up[:len(k)] == k for k in brk):
                flush(min(nxt, sg['t0'] + sg['dur'])); cur = []
    for i in range(len(caps) - 1): caps[i]['f1'] = min(caps[i]['f1'], caps[i + 1]['f0'])
    caps = [c for c in caps if c['f1'] > c['f0']]

    # ---- effects
    vipfx_trans_cat = {}
    if os.path.isfile('analysis/deagzzz/vipfx/TRANSITIONS_CATALOG.json'):
        vipfx_trans_cat = json.load(open('analysis/deagzzz/vipfx/TRANSITIONS_CATALOG.json'))
    min_fx_f = 0 if getattr(P, 'ALLOW_EARLY_FX', False) else fr(1.0)
    ev = []
    for sg in segs:
        for e in sg['S'].get('fx', []):
            e = dict(e); a = e.pop('at', 0.0); d = e.pop('dur', None)
            if e.get('kind') == 'vipfx_trans':
                pack = e.get('pack', 'purplegold')
                n_id = int(e.get('n', 1))
                meta = vipfx_trans_cat.get(pack, {}).get(str(n_id)) or vipfx_trans_cat.get(pack, {}).get(n_id)
                if meta:
                    e.setdefault('src', meta['file'])
                    tdur = float(d) if d is not None else float(meta['dur'])
                    pk_s = float(meta['peak_s'])
                    cut_t = sg['t0'] + a
                    t_start = cut_t - pk_s
                    if t_start < (0.0 if getattr(P, 'ALLOW_EARLY_FX', False) else 1.0):
                        # Trim start of transition video so it never starts before 1.0 s while keeping peak aligned on cut_t
                        trim_in = (1.0 - t_start)
                        e['from_'] = round(e.get('from_', 0.0) + trim_in, 3)
                        t_start = 1.0
                        tdur = max(0.20, tdur - trim_in)
                    f0 = max(min_fx_f, fr(t_start))
                    f1 = min(total, fr(t_start + tdur))
                else:
                    e.setdefault('src', f'xs/vipfx/trans/{pack}/{n_id:02d}.mp4')
                    tdur = float(d) if d is not None else 0.70
                    f0 = max(min_fx_f, fr(sg['t0'] + a - tdur * 0.5))
                    f1 = min(total, fr(sg['t0'] + a + tdur * 0.5))
            else:
                f0 = fr(sg['t0'] + a); f1 = sg['f0'] + sg['n'] if d is None else fr(sg['t0'] + a + d)
            if 'keys' in e:  # source keyframes -> output px per frame through the clip's (moving) crop (circle/spotlight/arrow/label/action)
                pts = []
                for f in range(f0, max(f0 + 1, f1)):
                    c = [x for x in clips if x['f0'] <= f < x['f0'] + x['n']][0]; t = (f - f0) / FPS
                    kx = float(np.interp(t, [k[0] for k in e['keys']], [k[1] for k in e['keys']]))
                    ky = float(np.interp(t, [k[0] for k in e['keys']], [k[2] for k in e['keys']]))
                    cxf = c['cx'][f - c['f0']]; pts.append([round(W / 2 + (kx - cxf) * c['s'], 1), round(c['top'] + ky * c['s'], 1)])
                e['pts'] = pts; c0 = [x for x in clips if x['f0'] <= f0 < x['f0'] + x['n']][0]
                if 'rx' in e: e['rx'] = round(e['rx'] * c0['s'], 1)
                if 'ry' in e: e['ry'] = round(e['ry'] * c0['s'], 1)
                del e['keys']
            elif e.get('track') == 'face':  # auto face-track (x, y) in output space (e.g. deagzzz label/spotlight/action)
                c0 = [x for x in clips if x['f0'] <= f0 < x['f0'] + x['n']][0]
                n_ev = max(1, f1 - f0)
                ox, oy = e.pop('offset', [0, 0])
                cap_v = cv2.VideoCapture(c0.get('srcfile', P.SRC))
                cap_v.set(cv2.CAP_PROP_POS_MSEC, (c0['src'] + (f0 - c0['f0']) / FPS) * 1000)
                fxs, fys = [], []
                k_sc = SW / 960; DET.setInputSize((960, int(round(SH / k_sc))))
                for _ in range(n_ev):
                    ok, fr_img = cap_v.read()
                    if not ok: fxs.append(None); fys.append(None); continue
                    _, dets = DET.detect(cv2.resize(fr_img, (960, int(round(SH / k_sc)))))
                    if dets is None: fxs.append(None); fys.append(None); continue
                    b = max(dets, key=lambda r: r[2] * r[3])
                    fxs.append(float((b[0] + b[2] / 2) * k_sc)); fys.append(float((b[1] + b[3] / 2) * k_sc))
                cap_v.release()
                idx = np.arange(n_ev); ok_m = np.array([v is not None for v in fxs])
                if ok_m.sum() >= 2:
                    tx = gs(np.interp(idx, idx[ok_m], np.array([v for v in fxs if v is not None])), 5)
                    ty = gs(np.interp(idx, idx[ok_m], np.array([v for v in fys if v is not None])), 5)
                else:
                    tx = np.full(n_ev, SW / 2); ty = np.full(n_ev, SH * 0.4)
                pts = []
                for j_i, f in enumerate(range(f0, f0 + n_ev)):
                    c = [x for x in clips if x['f0'] <= f < x['f0'] + x['n']][0]
                    cxf = c['cx'][f - c['f0']]
                    pts.append([round(W / 2 + (float(tx[j_i]) - cxf) * c['s'] + ox, 1), round(c['top'] + float(ty[j_i]) * c['s'] + oy, 1)])
                e['pts'] = pts; del e['track']
            ev.append(dict(e, f0=f0, f1=max(f0 + 1, f1)))
    for e in getattr(P, 'GLOBAL_FX', []):
        e = dict(e)
        if e.get('fromEnd') is not None: e['f0'] = total - e['fromEnd']; e['f1'] = total
        e.setdefault('f1', total)
        ev.append(e)

    # ---- AUTO_FX ('deagzzz' density mode, modeled on ref_fx.mp4: punchline words, cuts, number reveals, laughs; strictly t >= 1.0 s)
    auto_fx = getattr(P, 'AUTO_FX', False)
    if auto_fx:
        min_t = 0.0 if getattr(P, 'ALLOW_EARLY_FX', False) else 1.0
        def has_ev_near(t_s, kinds, win=0.45):
            return any(e['kind'] in kinds and abs(e['f0'] / FPS - t_s) < win for e in ev)
        add_fx = []
        # 1. Cut transitions (brightcut / dipblur alternating on cuts >= 1.0 s that don't already have a transition)
        cut_kinds = ('flash', 'whiteflash', 'filmburn', 'lightleak', 'whipblur', 'dipblur', 'brightcut', 'blockglitch', 'glitch',
                     'poori_slide_blur', 'poori_wipe', 'poori_shake', 'poori_displace', 'poori_zoom',
                     'vipfx_trans', 'vipfx_shake1', 'vipfx_shake2', 'se_shake')
        cut_idx = 0
        for ci, c in enumerate(clips):
            ct = c['f0'] / FPS
            if ci == 0 or ct < min_t: continue
            if not has_ev_near(ct, cut_kinds, 0.42):
                kind = 'brightcut' if (cut_idx % 2 == 0) else 'dipblur'
                df = max(4, fr(0.20))
                add_fx.append(dict(kind=kind, f0=max(fr(min_t), c['f0'] - df // 3), f1=min(total, c['f0'] + (2 * df) // 3), intensity=0.85))
                cut_idx += 1
        # 2. Punchline words, number reveals & exclamation/laugh beats in captions (spaced >= 1.6 s)
        last_word_fx = -9.0
        laugh_words = {'HAHA', 'HAHAHA', 'NO', 'NAH', 'YEAH', 'WAIT', 'WHAT', 'WHOA', 'CRAZY', 'INSANE', 'CEO', 'MILLION', 'BILLION'}
        for cap in caps:
            for line in cap['lines']:
                for w in line:
                    wt = w['f'] / FPS
                    if wt < min_t or wt - last_word_fx < 1.65: continue
                    raw_t = w['t'].strip(',.?!')
                    is_num = bool(re.search(r'\d', raw_t)) or raw_t in ('MILLION', 'BILLION', 'THOUSAND')
                    is_emph = w['c'] != 'white'
                    is_ex = w['t'].endswith('!') or raw_t in laugh_words
                    if not (is_emph or is_num or is_ex): continue
                    if has_ev_near(wt, ('flash', 'whiteflash', 'filmburn', 'blockglitch', 'punch'), 0.65): continue
                    # Map emphasis color to matching subtle flash or punch accent
                    wc = w['c']
                    if 'red' in wc or 'outline' in wc:
                        add_fx.append(dict(kind='flash', f0=w['f'], f1=min(total, w['f'] + fr(0.36)), color='#ff1f14', intensity=0.72))
                    elif 'green' in wc:
                        add_fx.append(dict(kind='flash', f0=w['f'], f1=min(total, w['f'] + fr(0.36)), color='#16f014', intensity=0.68))
                    elif 'yellow' in wc or is_num:
                        add_fx.append(dict(kind='flash', f0=w['f'], f1=min(total, w['f'] + fr(0.34)), color='#f6e00e', intensity=0.62))
                    elif 'cyan' in wc or 'pink' in wc:
                        add_fx.append(dict(kind='flash', f0=w['f'], f1=min(total, w['f'] + fr(0.34)), color='#24eeff' if 'cyan' in wc else '#ff48ec', intensity=0.62))
                    else:
                        add_fx.append(dict(kind='punch', f0=w['f'], f1=min(total, w['f'] + fr(0.18)), intensity=0.65))
                    last_word_fx = wt
        ev.extend(add_fx)
        print('auto fx', len(add_fx))

    # ---- auto SFX (True = legacy dense; 'deagzzz' = ref_fx-calibrated density with -60ms lead-in & 2-tier voice-safe loudness)
    # Allowed SFX sources: public/xs/sfx/vipfx/ (preferred house pack) and public/xs/sfx/mi/ (myinstants.com fallback); never generated.
    auto_sfx = getattr(P, 'AUTO_SFX', False)
    if auto_sfx:
        VP = 'public/xs/sfx/vipfx/'; MI = 'public/xs/sfx/mi/'; add = []
        min_t = 0.0 if getattr(P, 'ALLOW_EARLY_FX', False) else 1.0
        manual_ts = []
        for ms in getattr(P, 'SFX', []):
            mt = segs[ms['seg']]['t0'] + ms.get('off', 0.0) if 'seg' in ms else (total / FPS - ms['fromEnd'] if 'fromEnd' in ms else ms['at'])
            manual_ts.append(mt)
        def has_sfx_near(t_s, win=0.26):
            return any(abs(t_s - x) < win for x in manual_ts) or any(abs(t_s - x['at']) < win for x in add)
        if auto_sfx == 'speededits':
            # Native Speed Edits SFX library (public/xs/sfx/se/) calibrated to limes.mp4
            SE = 'public/xs/sfx/se/'
            lead = 0.06
            for ci, c in enumerate(clips):
                ct = c['f0'] / FPS
                if ci == 0 or ct < min_t or has_sfx_near(ct - lead, 0.22): continue
                if c['enter'] == 'bw':
                    add.append(dict(src=SE + 'camera_shutter.mp3', at=max(min_t, ct - lead), len=0.46, vol=0.40, norm=True))
                elif c['enter'] == 'punch':
                    add.append(dict(src=SE + 'camera_flash.mp3', at=max(min_t, ct - lead), len=0.31, vol=0.34, norm=True))
            for e in sorted(ev, key=lambda e: e['f0']):
                t = e['f0'] / FPS
                if t < min_t: continue
                knd = e['kind']
                if knd == 'whipblur' and not has_sfx_near(t - lead, 0.20):
                    add.append(dict(src=SE + 'whoosh.mp3', at=max(min_t, t - lead), len=0.17, vol=0.38, norm=True))
                elif knd == 'wash' and not has_sfx_near(t - lead, 0.22):
                    col = (e.get('color') or '').lower()
                    if col.startswith('#16f') or col == 'green':
                        add.append(dict(src=SE + 'pop.mp3', at=max(min_t, t - 0.03), len=0.21, vol=0.36, norm=True))
                    else:
                        add.append(dict(src=SE + 'boom.mp3', at=max(min_t, t - 0.04), len=1.20, vol=0.38, norm=True))
                elif knd == 'se_shake' and not has_sfx_near(t - lead, 0.22):
                    add.append(dict(src=SE + ('boom.mp3' if e.get('n', 1) == 1 else 'punch.mp3'), at=max(min_t, t - 0.04), len=0.45, vol=0.35, norm=True))
                elif knd == 'outro' and not has_sfx_near(t, 0.25):
                    add.append(dict(src=SE + 'boom.mp3', at=t + 0.08, len=1.40, vol=0.38, norm=True))
                elif knd == 'emoji' and not has_sfx_near(t - 0.03, 0.22):
                    add.append(dict(src=SE + 'pop.mp3', at=max(min_t, t - 0.03), len=0.21, vol=0.32, norm=True))
                elif knd == 'action' and (e.get('preset') == 'se_text5' or e.get('anim') == 'type') and not has_sfx_near(t, 0.20):
                    add.append(dict(src=SE + 'typing.mp3', at=t, len=min(0.65, (e['f1'] - e['f0']) / FPS), vol=0.24, norm=True))
            # Subtle mouse_click ticks as caption groups appear (matches Limes)
            for cap in caps:
                ct = cap['f0'] / FPS
                if ct >= min_t and not has_sfx_near(ct, float(getattr(P, 'SFX_T2_GAP', 0.75))):
                    add.append(dict(src=SE + 'mouse_click.mp3', at=ct, len=0.21, vol=0.26, norm=True))
        elif auto_sfx == 'deagzzz':
            # Calibrated to ref_fx.mp4: median -60ms lead-in, Tier 1 (0.36-0.44) on cuts/hits, Tier 2 (0.20-0.26) on mid-speech pops/dings/ticks
            # Prefers vipfx pack SFX first (with measured acoustic-onset ss trims), falling back to myinstants where needed.
            lead = 0.06
            for ci, c in enumerate(clips):
                ct = c['f0'] / FPS
                if ci == 0 or ct < min_t or has_sfx_near(ct - lead, 0.24): continue
                if c['enter'] in ('bw', 'white'):
                    add.append(dict(src=VP + 'whoosh_wind.mp3', at=max(min_t, ct - lead), ss=0.05, len=0.55, vol=0.38, norm=True))
                elif c['enter'] == 'punch':
                    add.append(dict(src=VP + 'swoosh.mp3', at=max(min_t, ct - lead), ss=0.14, len=0.50, vol=0.30, norm=True))
            for e in sorted(ev, key=lambda e: e['f0']):
                t = e['f0'] / FPS
                if t < min_t: continue
                knd = e['kind']
                if knd == 'flash' and not has_sfx_near(t - lead, 0.22):
                    col = e.get('color', '').lower()
                    if col.startswith('#16f') or col.startswith('#1cf') or col.startswith('#22f') or col == 'green':
                        add.append(dict(src=VP + 'correct_ding.mp3', at=max(min_t, t - lead), ss=1.88, len=0.65, vol=0.34, norm=True))
                    elif col.startswith('#ff1') or col.startswith('#ff2') or col == 'red':
                        add.append(dict(src=VP + 'punch.mp3', at=max(min_t, t - lead), ss=2.02, len=0.70, vol=0.42, norm=True))
                    elif col.startswith('#f6e') or col.startswith('#fdf') or col.startswith('#ffe') or col == 'yellow':
                        add.append(dict(src=VP + 'taco_bell_bong_sfx.mp3', at=max(min_t, t - lead), ss=0.04, len=0.60, vol=0.32, norm=True))
                    else:
                        add.append(dict(src=VP + 'camera_flash.mp3', at=max(min_t, t - lead), ss=0.06, len=0.55, vol=0.32, norm=True))
                elif knd == 'vipfx_trans' and not has_sfx_near(t + 0.08, 0.28):
                    add.append(dict(src=VP + 'swoosh_2.mp3', at=max(min_t, t + 0.06), ss=0.12, len=0.55, vol=0.38, norm=True))
                elif knd in ('vipfx_shake1', 'vipfx_shake2') and not has_sfx_near(t - lead, 0.24):
                    add.append(dict(src=VP + ('punch.mp3' if knd == 'vipfx_shake1' else 'explosion.mp3'), at=max(min_t, t - lead), ss=(2.02 if knd == 'vipfx_shake1' else 0.26), len=0.65, vol=0.40, norm=True))
                elif knd == 'filmburn' and not has_sfx_near(t - lead, 0.24):
                    add.append(dict(src=MI + 'film_burn.mp3', at=max(min_t, t - 0.10), len=0.80, vol=0.42, norm=True))
                elif knd in ('whiteflash', 'lightleak') and not has_sfx_near(t - lead, 0.24):
                    add.append(dict(src=VP + 'camera_flash.mp3', at=max(min_t, t - lead), ss=0.06, len=0.55, vol=0.40, norm=True))
                elif knd in ('dipblur', 'brightcut') and not has_sfx_near(t - lead, 0.24):
                    if knd == 'dipblur':
                        add.append(dict(src=MI + 'sub_drop.mp3', at=max(min_t, t - lead), len=0.60, vol=0.36, norm=True))
                    else:
                        add.append(dict(src=VP + 'swoosh.mp3', at=max(min_t, t - lead), ss=0.14, len=0.48, vol=0.34, norm=True))
                elif knd in ('whipblur', 'poori_slide_blur') and not has_sfx_near(t - lead, 0.24):
                    add.append(dict(src=VP + 'whoosh_wind.mp3', at=max(min_t, t - lead), ss=0.05, len=0.52, vol=0.38, norm=True))
                elif knd == 'poori_shake' and not has_sfx_near(t - lead, 0.24):
                    add.append(dict(src=MI + 'sub_drop.mp3', at=max(min_t, t - lead), len=0.75, vol=0.42, norm=True))
                elif knd in ('poori_wipe', 'poori_zoom') and not has_sfx_near(t - lead, 0.24):
                    add.append(dict(src=VP + 'swoosh.mp3', at=max(min_t, t - lead), ss=0.14, len=0.48, vol=0.34, norm=True))
                elif knd in ('poori_displace', 'glitch', 'blockglitch') and not has_sfx_near(t, 0.24):
                    add.append(dict(src=MI + 'glitch_static.mp3', at=t, len=0.36, vol=0.34, norm=True))
                elif knd == 'poori_wave' and not has_sfx_near(t - lead, 0.24):
                    add.append(dict(src=MI + 'chime_sparkle.mp3', at=max(min_t, t - lead), len=0.60, vol=0.30, norm=True))
                elif knd == 'alert' and not has_sfx_near(t - 0.04, 0.22):
                    if '?' in (e.get('text') or ''):
                        add.append(dict(src=MI + 'boing.mp3', at=max(min_t, t - 0.04), len=0.45, vol=0.30, norm=True))
                    else:
                        add.append(dict(src=VP + 'twitch_alert.mp3', at=max(min_t, t - 0.04), ss=1.08, len=0.55, vol=0.30, norm=True))
                elif knd in ('emoji', 'circle', 'vipfx_circle', 'arrow') and not has_sfx_near(t - 0.04, 0.22):
                    add.append(dict(src=VP + 'pop.mp3', at=max(min_t, t - 0.04), ss=2.92, len=0.45, vol=0.30, norm=True))
                elif knd == 'action' and e.get('anim', 'type') == 'type':
                    n_ticks = min(4, max(2, len(e.get('text', '')) // 4))
                    for ti in range(n_ticks):
                        tt = t + ti * 0.11
                        if tt >= min_t and not has_sfx_near(tt, 0.08):
                            add.append(dict(src=VP + 'minecraft_click_cropped.mp3', at=tt, ss=0.0, len=0.18, vol=0.22, norm=True))
            # Tier 2 subtle ear-candy pops on emphasized caption words not already near any SFX
            for cap in caps:
                for line in cap['lines']:
                    for w in line:
                        wt = w['f'] / FPS
                        if wt >= min_t and w['c'] != 'white' and not has_sfx_near(wt - 0.05, float(getattr(P, 'SFX_T2_GAP', 0.70))):
                            if 'green' in w['c'] or 'yellow' in w['c']:
                                add.append(dict(src=VP + 'correct_ding.mp3', at=max(min_t, wt - 0.05), ss=1.88, len=0.42, vol=0.20, norm=True))
                            else:
                                add.append(dict(src=VP + 'minecraft_click_cropped.mp3', at=max(min_t, wt - 0.05), ss=0.0, len=0.22, vol=0.24, norm=True))
        else:
            for c in clips:
                if c['enter']: add.append(dict(src=MI + ('swoosh.mp3' if len(add) % 2 else 'whoosh_fast.mp3'), at=c['f0'] / FPS - (0.05 if len(add) % 2 else 0.35), len=0.8, vol=0.4))
            last_riser = -9
            for e in sorted(ev, key=lambda e: e['f0']):
                t = e['f0'] / FPS
                if e['kind'] in ('flash', 'punch') or (e['kind'] == 'action' and e.get('y') is None):
                    if t - last_riser > 1.2 and t > 1.0:
                        add.append(dict(src=MI + 'riser.mp3', at=t - 1.7 + 0.45, ss=0.45, len=1.3, vol=0.55)); last_riser = t
                if e['kind'] == 'flash':
                    col = e.get('color', '').lower()
                    if col.startswith('#22ff') or col.startswith('#2') or col == 'green': add.append(dict(src=MI + 'ding.mp3', at=t, len=0.55, vol=0.45))
                    if col.startswith('#ff2') or col == 'red': add += [dict(src=MI + 'vine_boom.mp3', at=t, len=1.1, vol=0.50), dict(src=MI + 'impact_thud.mp3', at=t, len=0.6, vol=0.45)]
                    if col.startswith('#ffe') or col == 'yellow': add.append(dict(src=MI + 'shock.mp3', at=t - 0.1, len=1.0, vol=0.45))
                    if col.startswith('#ff3') or col == 'pink': add.append(dict(src=MI + 'chime_sparkle.mp3', at=t, len=0.9, vol=0.42))
                    add.append(dict(src=MI + 'camera_flash.mp3', at=max(0.0, t - 0.12), len=0.6, vol=0.35))
                if e['kind'] in ('whiteflash', 'lightleak'): add.append(dict(src=MI + 'camera_flash.mp3', at=max(0.0, t - 0.08), len=0.6, vol=0.45))
                if e['kind'] == 'glitch': add.append(dict(src=MI + 'glitch_static.mp3', at=t, len=0.35, vol=0.45))
                if e['kind'] in ('circle', 'arrow', 'alert'): add.append(dict(src=MI + 'pop_bubble.mp3', at=max(0.0, t - 0.04), len=0.4, vol=0.38))
                if e['kind'] == 'whipblur': add.append(dict(src=MI + 'whoosh_fast.mp3', at=max(0.0, t - 0.08), len=0.55, vol=0.45))
                if e['kind'] == 'emoji': add += [dict(src=MI + 'vine_boom.mp3', at=t, len=1.1, vol=0.42), dict(src=MI + 'ding.mp3', at=t, len=0.55, vol=0.42)]
        P.SFX = list(getattr(P, 'SFX', [])) + add
        print('auto sfx', len(add))

    # ---- audio: voice + music + sfx (+ low helicopter bed)
    open(f'{TMP}/list.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in pieces))
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{TMP}/list.txt', '-c', 'pcm_s16le', '-ar', '48000', '-ac', '2', f'{TMP}/voice.wav'])
    dur = total / FPS
    if getattr(P, 'MUSIC', None) is None:  # no added song (e.g. campaigns that forbid uncleared music): silent bed
        run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'lavfi', '-i', 'anullsrc=r=44100:cl=stereo', '-t', f'{dur + 1:.3f}', f'{TMP}/silence.wav'])
        M = dict(src=f'{TMP}/silence.wav', start=0.0, vol=0.0)
    else: M = dict(P.MUSIC)
    if 'rel_db' in M:  # auto level: music sits rel_db below the voice (integrated loudness), whatever the song's mastering
        def lufs(args):
            out = subprocess.run(['ffmpeg', '-nostdin'] + args + ['-af', 'ebur128', '-f', 'null', '-'], capture_output=True, text=True).stderr
            m = re.findall(r'I:\s+(-?[\d.]+) LUFS', out); return float(m[-1]) if m else -20.0
        lv = lufs(['-i', f'{TMP}/voice.wav']); lm = lufs(['-ss', f"{M['start']:.3f}", '-t', f'{dur:.3f}', '-i', M['src']])
        M['vol'] = round(10 ** ((lv + M['rel_db'] - lm) / 20), 4); print(f'music auto level: voice {lv} LUFS, song {lm} LUFS -> gain {M["vol"]}')
    inputs = ['-i', f'{TMP}/voice.wav', '-ss', f"{M['start']:.3f}", '-i', M['src']]
    fade_out = float(M.get('fade_out', 0.04))
    fl = [f"[0]aresample=48000,apad,atrim=0:{dur:.3f}[v]",
          f"[1]asetrate={int(44100 * M.get('rate', 1.0))},aresample=48000,atrim=0:{dur:.3f},afade=t=in:d=0.02,afade=t=out:st={max(0, dur - fade_out):.3f}:d={fade_out:.3f},volume={M['vol']}[m0]"]
    # music muffle (refs: low-passed under long dialogue, opens on the punchline)
    mf = [(segs[a]['t0'] + oa, segs[b]['t0'] + ob) for (a, oa), (b, ob) in getattr(P, 'MUFFLE', [])]
    if mf:
        cond = '+'.join(f'between(t,{a:.3f},{b:.3f})' for a, b in mf)
        fl.append(f"[m0]asplit=2[mA][mB];[mA]volume='1-({cond})':eval=frame[mOpen];[mB]lowpass=f=420,lowpass=f=420,volume='1.25*({cond})':eval=frame[mLow];[mOpen][mLow]amix=inputs=2:normalize=0[m1]")
    else: fl.append('[m0]anull[m1]')
    # music boost (deagzzz endings: source muted, song jumps up on its beat drop)
    if M.get('boost'):
        bz = M['boost']; tb = segs[bz['seg']]['t0'] + bz.get('off', 0.0); gb = 10 ** (bz.get('db', 5.0) / 20)
        fl[-1] = fl[-1][:-len('[m1]')] + '[m1pre]'
        fl.append(f"[m1pre]volume='if(gte(t,{tb:.3f}),{gb:.4f},1)':eval=frame[m1]")
    # Optional gentle voice-reactive music ducking so music breathes in gaps while staying strictly under speech
    if getattr(P, 'DUCK', False):
        fl.append("[v]asplit=2[vMix][vSc];[m1][vSc]sidechaincompress=threshold=0.03:ratio=3.2:attack=25:release=220:makeup=1[m]")
        mix = ['[vMix]', '[m]']
    else:
        fl.append('[m1]anull[m]')
        mix = ['[v]', '[m]']
    nin = 2
    def tseg(x): return segs[x['seg']]['t0'] + x.get('off', 0.0) if 'seg' in x else (dur - x['fromEnd'] if 'fromEnd' in x else x['at'])
    def sfx_norm_gain(src_path, ss, ln):
        raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{ss:.3f}', '-t', f'{ln:.3f}', '-i', src_path,
                              '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
        arr = np.frombuffer(raw, np.int16).astype(float) / 32768.0
        pk = float(np.max(np.abs(arr))) if len(arr) else 1.0
        return min(3.5, 0.79 / max(0.05, pk))  # normalize peak to -2 dBFS before applying vol
    sfx_norm_default = bool(getattr(P, 'SFX_NORM', False))
    mi_dir = os.path.realpath('public/xs/sfx/mi')
    vipfx_dir = os.path.realpath('public/xs/sfx/vipfx')
    for k, s in enumerate(getattr(P, 'SFX', [])):
        src_path = s['src']
        norm_p = os.path.normpath(src_path).replace('\\', '/')
        real_p = os.path.realpath(src_path)
        ok_vipfx = norm_p.startswith('public/xs/sfx/vipfx/') and os.path.commonpath([vipfx_dir, real_p]) == vipfx_dir
        ok_mi = norm_p.startswith('public/xs/sfx/mi/') and os.path.commonpath([mi_dir, real_p]) == mi_dir
        sfx_root = os.path.realpath('public/xs/sfx')
        ok_pack = norm_p.startswith('public/xs/sfx/') and os.path.commonpath([sfx_root, real_p]) == sfx_root  # any library pack (se/, vipfx/, mi/ ...)
        if not (ok_vipfx or ok_mi or ok_pack):
            raise ValueError(f"SFX path must be inside public/xs/sfx/vipfx/ or public/xs/sfx/mi/ (never generated): {src_path}")
        if not os.path.isfile(real_p):
            raise FileNotFoundError(f"Missing SFX file: {src_path}")
        t = max(0.0, tseg(s)); ss = s.get('ss', 0); ln = s.get('len', 1.5)
        inputs += ['-ss', f"{ss:.3f}", '-t', f"{ln:.3f}", '-i', src_path]
        g = s.get('vol', 0.5) * (sfx_norm_gain(src_path, ss, ln) if s.get('norm', sfx_norm_default) else 1.0)
        fl.append(f"[{nin}]aresample=48000,highpass=f=35,afade=t=out:st={max(0, ln - 0.12):.3f}:d=0.12,volume={g:.4f},adelay={int(t * 1000)}:all=1[s{k}]")
        mix.append(f'[s{k}]'); nin += 1
    for k, a in enumerate(getattr(P, 'AMBI', [])):
        sg = segs[a['seg']]; inputs += ['-ss', f"{a['src'] - a['off']:.3f}", '-t', f"{sg['dur']:.3f}", '-i', a['stem']]
        fl.append(f"[{nin}]aresample=48000,lowpass=f={a.get('lp', 160)},volume={a.get('vol', 0.5)},afade=t=in:d=0.1,afade=t=out:st={sg['dur'] - 0.1:.3f}:d=0.1,adelay={int(sg['t0'] * 1000)}:all=1[b{k}]")
        mix.append(f'[b{k}]'); nin += 1
    tgt_lufs = float(getattr(P, 'TARGET_LUFS', -14.0))
    fl.append(f"{''.join(mix)}amix=inputs={len(mix)}:normalize=0:duration=first,atrim=0:{dur:.3f},loudnorm=I={tgt_lufs:.1f}:TP=-1.5:LRA=11[o]")
    run(['ffmpeg', '-nostdin', '-v', 'error', '-y'] + inputs + ['-filter_complex', ';'.join(fl), '-map', '[o]', '-ar', '48000', f'public/xs/{P.NAME}.wav'])

    # ---- deagzzz head-tracked captions ("Limes Are Yellow"): each caption sits just under the speaker's face and follows it
    if getattr(P, 'CAP_TRACK', False):
        gap = float(getattr(P, 'CAP_TRACK_GAP', 34)); cap_h = float(getattr(P, 'CAP_TRACK_H', 190))
        ymin, ymax = getattr(P, 'CAP_TRACK_RANGE', (300, 1480))
        def face_out(f):
            c = next((c for c in clips if c['f0'] <= f < c['f0'] + c['n']), None)
            if c is None or c.get('file'): return None
            t = c['src'] + (f - c['f0']) / FPS
            cap_v = cv2.VideoCapture(c.get('srcfile', P.SRC)); cap_v.set(cv2.CAP_PROP_POS_MSEC, t * 1000); ok, img = cap_v.read(); cap_v.release()
            if not ok: return None
            k = img.shape[1] / 960; DET.setInputSize((960, int(round(img.shape[0] / k))))
            _, dd = DET.detect(cv2.resize(img, (960, int(round(img.shape[0] / k)))))
            if dd is None: return None
            cx = c['cx'][min(len(c['cx']) - 1, f - c['f0'])]; s = c['s']
            boxes = []
            for b in dd:
                x0, y0, bw, bh = [v * k for v in b[:4]]
                ox = W / 2 + (x0 + bw / 2 - cx) * s
                if 80 < ox < W - 80: boxes.append((bw * bh, c['top'] + y0 * s, c['top'] + (y0 + bh) * s))
            if not boxes: return None
            _, ft, fb = max(boxes)
            y = fb + gap
            if y + cap_h > ymax: y = ft - cap_h - gap          # face low in frame: text goes above the head
            return float(min(ymax - cap_h, max(ymin, y)))
        for cap in caps:
            n = cap['f1'] - cap['f0']
            fs = sorted({cap['f0'], cap['f0'] + n // 2, cap['f1'] - 1}) if n > 12 else [cap['f0']]
            yk = [[f, y] for f in fs for y in [face_out(f)] if y is not None]
            if yk:
                cap['yk'] = [[f, round(y, 1)] for f, y in yk]
        print('tracked caps', sum(1 for c in caps if 'yk' in c), '/', len(caps))
    cp = getattr(P, 'CAP_PRESETS', None)   # a different text preset per caption (list, cycled by caption index)
    if cp:
        for i, cap in enumerate(caps): cap['preset'] = cp[i % len(cp)]
    for o in getattr(P, 'CAP_OVERRIDES', []):   # per-speaker look: font / whole-line colour / quotes / preset, by timeline seconds
        for cap in caps:
            if o['t0'] - 0.05 <= cap['f0'] / FPS < o['t1']:
                if o.get('font'): cap['font'] = o['font']
                if o.get('preset'): cap['preset'] = o['preset']
                if o.get('color'):
                    for l in cap['lines']:
                        for w in l: w['c'] = o['color']
                if o.get('quote') and cap['lines'] and cap['lines'][0] and cap['lines'][-1]:
                    if not cap['lines'][0][0]['t'].startswith('"'):
                        cap['lines'][0][0]['t'] = '"' + cap['lines'][0][0]['t']
                    if not cap['lines'][-1][-1]['t'].endswith('"'):
                        cap['lines'][-1][-1]['t'] = cap['lines'][-1][-1]['t'] + '"'
                if o.get('y') is not None: cap.pop('yk', None); cap['yk'] = [[cap['f0'], float(o['y'])]]

    # ---- AE-style quality-fix grade (plus optional freeze / slowmo clip rendering), only on the pieces the edit uses
    GRADES = dict(deagzzz=DEAGZZZ_GRADE, poori_cc1=POORI_CC1_GRADE, poori_cc2=POORI_CC2_GRADE, vipfx_cc1=VIPFX_CC1_GRADE,
                  vipfx_cc2=VIPFX_CC2_GRADE, se_cc1=SE_CC1_GRADE, se_cc2=SE_CC2_GRADE, se_cc3=SE_CC3_GRADE)
    def resolve_grade(g):
        g = GRADES.get(g, g)
        if g and getattr(P, 'GRADE_EXTRA', None): g = g + ',' + P.GRADE_EXTRA  # per-project colour trim
        return g
    G0 = resolve_grade(getattr(P, 'GRADE', None))
    G = G0
    need_pre = bool(G) or any(c.get('_freeze') or c.get('_slowmo') for c in clips)
    if need_pre:
        gd = f'public/xs/{P.NAME}_g'; os.makedirs(gd, exist_ok=True)
        def _grade(k, c):  # one shot; all shots run in parallel on every CPU core (faster builds)
            frz = c.pop('_freeze', None); slw = c.pop('_slowmo', None)
            sg = c.pop('_grade', None); G = resolve_grade(sg) if sg else G0   # per-segment CC (SEGS[i]['grade'])
            if c['file'] and not c['file'].startswith('xs/' + P.NAME + '_g'): return
            if not (frz or slw or G): return
            out = f'{gd}/{k:02d}.mp4'; d = c['n'] / FPS + 0.25
            vf = [G] if G else []
            if G and getattr(P, 'GRADE_AUTO', False):
                vf = [auto_expose(c, d)] + vf
                G_clip = ','.join(vf)
            else:
                G_clip = G
            if frz:
                ss_frz = c['src'] + (max(0.0, c['n'] / FPS - 0.05) if frz == 'last' else 0.0)
                vf_str = ','.join(['trim=end_frame=1', 'setpts=PTS-STARTPTS'] + vf + [f'tpad=stop_mode=clone:stop_duration={d:.3f}'])
                run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f'{ss_frz:.3f}', '-i', c.get('srcfile', P.SRC),
                     '-an', '-vf', vf_str, '-r', f'{FPS:.4f}', '-t', f'{d:.3f}',
                     '-c:v', 'libx264', '-g', '30', '-bf', '0', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out])
            elif slw and slw > 1.0:
                src_d = d / slw + 0.15
                vf_str = ','.join(vf + [f'setpts={slw:.4f}*PTS', f'fps={FPS:.4f}', 'tblend=all_mode=average'])
                run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f"{c['src']:.3f}", '-i', c.get('srcfile', P.SRC), '-t', f'{src_d:.3f}',
                     '-an', '-vf', vf_str, '-t', f'{d:.3f}',
                     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out])
            elif G.startswith('py:whdr'):   # WHITE HDR CC 1 (Alight Motion preset model, tools/xs/whdr_cc.py)
                if os.environ.get('REUSE_GRADE') and os.path.exists(out): c['file'] = out[len('public/'):]; c['src'] = 0.0; return
                pre = ','.join(vf[:-1]) or None
                run([sys.executable, 'tools/xs/whdr_cc.py', c.get('srcfile', P.SRC), f"{c['src']:.3f}", f'{d:.3f}', out, '--mix', str(getattr(P, 'CC_MIX', 1.0))] + ([pre] if pre else []))
            elif G.startswith('ae:'):   # After Effects CC preset model (tools/xs/ae_cc.py, footage/packs/aepack/<NAME>.ffx)
                pre = ','.join(vf[:-1]) or None
                run([sys.executable, 'tools/xs/ae_cc.py', 'clip', '--mix', str(getattr(P, 'CC_MIX', 1.0)), c.get('srcfile', P.SRC), f"{c['src']:.3f}", f'{d:.3f}', out, G[3:]] + ([pre] if pre else []))
            else:
                run(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-ss', f"{c['src']:.3f}", '-i', c.get('srcfile', P.SRC), '-t', f'{d:.3f}', '-an', '-vf', G_clip,
                     '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out])
            c['file'] = out[len('public/'):]; c['src'] = 0.0
        from concurrent.futures import ThreadPoolExecutor
        with ThreadPoolExecutor(max_workers=os.cpu_count() or 4) as ex:
            list(ex.map(lambda kc: _grade(*kc), list(enumerate(clips))))
        print('graded', sum(1 for c in clips if c['file'] and c['file'].startswith(f'xs/{P.NAME}_g')), 'clips')
    data = dict(name=P.NAME, fps=FPS, frames=total, src=P.SRC_STATIC, audio=f'xs/{P.NAME}.wav', clips=clips, caps=caps, ev=ev,
                capY=getattr(P, 'CAP_Y', 1180))
    if getattr(P, 'CAP_STYLE', None): data['capStyle'] = P.CAP_STYLE
    os.makedirs('src/xs', exist_ok=True); json.dump(data, open(f'src/xs/{P.NAME}.json', 'w'))
    print(P.NAME, 'frames', total, f'({dur:.2f}s)', 'caps', len(caps), 'events', len(ev), 'clips', len(clips))
    for s in segs: print(f"  seg {s['i']}: {s['t0']:6.2f}s +{s['dur']:.2f} {s['S'].get('aud')}  " + ' '.join(w[2] for w in s['words']))

if __name__ == '__main__': main()
