"""Props for the Split template (src/split/SplitClip.tsx; friend's Ohnepixel reference, vault "Reference 3 - Ohnepixel split").

Run after kreek/prep_ae.py. Reads src/byb/ae/<name>.json (dur, src_wh, cuts, words) and the cfg "split" block, writes
src/split/data/<name>.json, freeze stills for the black-and-white beats into public/split/, and regenerates src/split/registry.ts.
cfg "split":
  face: [x, y, w, h]                 facecam box in the prepped source
  cam: [[t, cx, cy, zoom, mode]]     gameplay camera (zoom 1 = source height fills the panel); punch: [[t, mult]]
  full: [[t0, t1]]                   facecam fills the frame;  bw: [[t0, t1]] black-and-white freeze of the gameplay at t0
  hearts: [[t0, t1, n]]              heart row draining red -> black
  styles: {"PHRASE": "cyan_italic"}  style per caption phrase (else the four deagzzz caption styles cycle)
  censor: {"FUCK": "F*CK"}           callouts: [[t0, t1, "*TEXT*", style, y?]]   emoji: [[t0, t1, code]] (above the seam)
  end: {"t": .., "text": "*..*", "style": "aura_crimson_bevel", "emoji": "1f923"}   held to the end, then a 0.5 s fade to black
  flash, sfx, music, music_gain, silence_ok, retention_ok
Captions are deagzzz phrases on the seam: a phrase ends at . ? ! , or a pause over 0.3 s, 1-4 words (3 unless the 4th closes the sentence), as in the reference.
Usage: python3 kreek/split_build.py kreek/clips/<name>.ae.json"""
import glob, json, os, subprocess, sys

CFG = json.load(open(sys.argv[1])); NAME = CFG['name']; B = CFG['split']
P = json.load(open(f'src/byb/ae/{NAME}.json'))
if not CFG.get('ae_cc') or CFG['ae_cc'][0] not in ('PERFECT_CC', 'QUALITY_CC', 'GOLD_CC'):
    sys.exit(f'{NAME}: cfg "ae_cc" must be PERFECT_CC / QUALITY_CC / GOLD_CC (user rule: CC every clip)')
DUR = P['dur']
# layouts (src/split/SplitClip.tsx LAYOUTS): "stack" = KreekCraft layout (user 2026-12-08, default), "split34" = the reference as is,
# "stackfull" = the stack layout in full 9:16 with the hook on the facecam (user 2026-12-12, Jynxzi)
LAY = B.get('layout', 'stack')
BAR, TOPH, DIV, FH = {'stack': (200, 700, 6, 1920), 'split34': (0, 715, 10, 1440), 'stackfull': (0, 860, 6, 1920), 'stackbar': (270, 700, 6, 1920)}[LAY]
HOOKED = BAR or LAY == 'stackfull'   # layouts that carry the two-line question hook
SEAM = BAR + TOPH + DIV // 2
FULL_Y = BAR + round((FH - BAR) * 0.74)   # narrator / caption line under the face in a full-frame facecam beat
if HOOKED and not B.get('hook'): sys.exit(f'{NAME}: the stack layout needs a two-line question "hook" (user rule: hooks open a question)')
CYCLE = ['yellow_shine', 'pink_italic', 'cyan_italic', 'white_yellow_accent']
CEN = {k.upper(): v for k, v in B.get('censor', {}).items()}
words = [w for w in P['words'] if w['t'].strip()]
# phrases
ph, cur = [], []
for i, w in enumerate(words):
    cur.append(w)
    nxt = words[i + 1] if i + 1 < len(words) else None
    punct = lambda x: x['t'].rstrip('"\'').endswith(('.', '?', '!', ','))
    # 1-4 words: end on punctuation or a pause; at 3 words keep going only when the 4th word closes the sentence
    end = punct(w) or not nxt or nxt['a'] - w['b'] > 0.3 or len(cur) == 4 or (len(cur) == 3 and not punct(nxt))
    end = end or (nxt is not None and any(w['a'] < c <= nxt['a'] + 0.02 for c in P['cuts']))   # never across a cut
    norm = lambda x: x['t'].lower().strip(',.?!')
    nn = words[i + 2] if i + 2 < len(words) else None
    end = end or (len(cur) >= 2 and nn is not None and norm(nxt) == norm(cur[0]) and norm(nn) == norm(cur[1]))   # a repeated line ("don't move don't move") splits per repeat
    if end: ph.append(cur); cur = []
dz = []
for k, grp in enumerate(ph):
    t0 = grp[0]['a']; t1 = min(ph[k + 1][0]['a'] if k + 1 < len(ph) else DUR, grp[-1]['b'] + 0.6)
    txt = ' '.join(CEN.get(w['t'].upper().strip(',.?!'), w['t'].upper().strip(',.?!')) + (w['t'][-1] if w['t'][-1] in '?!' else '') for w in grp)
    st = B.get('styles', {}).get(txt.strip('?!'), CYCLE[k % len(CYCLE)])
    dz.append([round(t0, 3), round(t1, 3), txt, st, [] if st == 'white_yellow_accent' else None, SEAM])
# as in the reference: no speech captions under a narrator callout; inside a "full" facecam beat the text drops under the face
CO = [(c[0], c[1]) for c in B.get('callouts', [])]
if not B.get('build_up'):   # reference 4 keeps the speech captions on the seam while a callout runs under it
    dz = [d for d in dz if not any(d[0] < b and a < d[1] and (d[0] >= a - 0.05) for a, b in CO)]
    dz = [[a, min(b, min([c0 for c0, _ in CO if c0 > a] or [b])), *r] for a, b, *r in dz]
for d in dz:
    if any(a <= d[0] < b for a, b in B.get('full', [])): d[5] = FULL_Y
emo = []
# reference 4 (2026-12-13): captions build up one word at a time inside a phrase, one style per phrase; callouts sit just under
# the seam and build up too ("*SEES THE*" -> "*SEES THE STATUE*")
if B.get('build_up'):
    wt = {round(w['a'], 3): w for w in words}
    out = []
    for d in dz:
        t0, t1, txt, st, acc, y = d[:6]
        grp = [w for w in words if t0 - 1e-3 <= w['a'] < t1 - 1e-3]
        toks = txt.split(' ')
        if len(grp) < 2 or len(toks) != len(grp): out.append(d); continue
        for j, w in enumerate(grp):
            a = t0 if j == 0 else round(w['a'], 3); b = round(grp[j + 1]['a'], 3) if j + 1 < len(grp) else t1
            out.append([a, b, ' '.join(toks[:j + 1]), st, acc, y, t0, t1])
    dz = out
CO_Y = SEAM + 120 if B.get('build_up') else None
for t0, t1, txt, st, *y in B.get('callouts', []):
    yy = y[0] if y else (FULL_Y if any(a - 0.05 <= t0 < b for a, b in B.get('full', [])) else (CO_Y or SEAM))
    toks = txt.strip('*').split(' ')
    if B.get('build_up') and len(toks) > 1:
        step = min(0.14, (t1 - t0) / (len(toks) + 1))
        for j in range(len(toks)):
            a = round(t0 + j * step, 3); b = round(t0 + (j + 1) * step, 3) if j + 1 < len(toks) else t1
            dz.append([a, b, '*' + ' '.join(toks[:j + 1]) + '*', st, None, yy, t0, t1])
    else:
        dz.append([t0, t1, txt, st, None, yy])
for t0, t1, code, *pos in B.get('emoji', []):
    if pos and pos[0] == 'game': emo.append([t0, t1, code, 540, SEAM + 330, 230])      # big, over the gameplay
    else: emo.append([t0, t1, code, 540, SEAM - 210, 140])
sfx = list(B.get('sfx', []))
for d in dz:
    if d[3] == 'checking_orange_type' and d[2].startswith('*'): sfx.append([d[0], 'sfx/keyboard-typing.mp3', 0.3, 0.06 * len(d[2]) + 0.1])
if B.get('end'):
    E = B['end']; dz = [[a, min(b, E['t']), *r] for a, b, *r in dz if a < E['t']]
    dz.append([E['t'], DUR, E['text'], E.get('style', 'aura_crimson_bevel'), None, E.get('y', SEAM)])
    if E.get('emoji'):
        ems = E['emoji'] if isinstance(E['emoji'], list) else [E['emoji']]
        for k, code in enumerate(ems): emo.append([E['t'], DUR, code, 540 + (k - (len(ems) - 1) / 2) * 130, E.get('y', SEAM) - 200, 120])
cam = [list(k) for k in B['cam']]
for t, m in B.get('punch', []):
    base = [k for k in cam if k[0] <= t + 1e-6 and k[4] == 'cut'][-1]; cam.append([t, base[1], base[2], round(base[3] * m, 3), 'punch'])
cam.sort(key=lambda k: k[0])
# full facecam beats are centred on the face (OpenCV Haar inside the facecam box, median of 3 frames)
full = []
if B.get('full'):
    import cv2, numpy as np
    det = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    cap = cv2.VideoCapture(f'public/byb3/{NAME}_src.mp4'); fps = cap.get(cv2.CAP_PROP_FPS); bx, by, bw_, bh = B['face']
    for a, b in B['full']:
        hits = []
        for k in (0.2, 0.5, 0.8):
            cap.set(cv2.CAP_PROP_POS_FRAMES, int((a + (b - a) * k) * fps)); ok, fr = cap.read()
            if not ok: continue
            g = cv2.cvtColor(fr[by:by + bh, bx:bx + bw_], cv2.COLOR_BGR2GRAY)
            f = det.detectMultiScale(g, 1.1, 5, minSize=(40, 40))
            if len(f): x, y, w, h = max(f, key=lambda q: q[2] * q[3]); hits.append((bx + x + w / 2, by + y + h * 0.62))
        full.append([a, b] + ([round(float(v)) for v in np.median(np.array(hits), axis=0)] if hits else []))
        print('FULL beat', a, b, 'face', full[-1][2:] or 'not found (box centre)')
# black-and-white freeze stills (the gameplay frame at the beat's start)
os.makedirs('public/split', exist_ok=True); bw = []
for i, (t0, t1) in enumerate(B.get('bw', [])):
    out = f'split/{NAME}_bw{i}.png'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t0:.3f}', '-i', f'public/byb3/{NAME}_src.mp4', '-frames:v', '1', f'public/{out}'], check=True)
    bw.append([t0, t1, out])
# retention lint (vault "Retention playbook"): open on speech, a new picture every <= 2.5 s, no dead air, <= 20 s
R = []
if words and words[0]['a'] > 0.4: R.append(f"first word at {words[0]['a']:.2f}s")
vis = sorted({k[0] for k in cam} | set(P['cuts']) | {0.0, DUR} | {x for a, b in B.get('full', []) for x in (a, b)} | {x for a, b in B.get('bw', []) for x in (a, b)})
hold = max(b - a for a, b in zip(vis, vis[1:]))
if hold > 2.5: R.append(f'one picture held {hold:.1f}s (max 2.5 s)')
for a, b in zip(words, words[1:]):
    if b['a'] - a['b'] > 0.6 and not any(t0 - 0.1 <= a['b'] and b['a'] <= t1 + 0.1 for t0, t1 in B.get('silence_ok', [])):
        R.append(f"dead air {b['a'] - a['b']:.1f}s at {a['b']:.1f}s"); break
if DUR > 20.0: R.append(f'{DUR:.1f}s long (max 20 s)')
if HOOKED and not any(ch.isdigit() for ch in ' '.join(B['hook'])) and not B.get('hook_stake'):
    R.append('hook has no number; name the concrete stake in "hook_stake" if it is not a number')
for r in R: print('RETENTION', r)
if R and not B.get('retention_ok'): sys.exit(f'{NAME}: retention rules failed (see vault "Retention playbook")')
out = dict(name=NAME, dur=DUR, src_wh=P['src_wh'], cuts=B.get('cuts', P['cuts']), face=B['face'], cam=cam, full=full, bw=bw,
           hearts=B.get('hearts', []), dz=sorted(dz), emo=emo, flash=B.get('flash', []), sfx=sfx, music=B.get('music'),
           music_gain=B.get('music_gain'), cut_sfx=B.get('cut_sfx'), fade=B.get('fade', 0.5), layout=LAY, hook=B.get('hook'), emoji=B.get('hook_emoji'),
           hook_style=B.get('hook_style'))
out = {k: v for k, v in out.items() if v is not None}
os.makedirs('src/split/data', exist_ok=True)
json.dump(out, open(f'src/split/data/{NAME}.json', 'w'), indent=1, ensure_ascii=False)
names = sorted(os.path.basename(p)[:-5] for p in glob.glob('src/split/data/*.json'))
reg = ['// generated by kreek/split_build.py', "import type {Split} from './SplitClip';"]
reg += [f"import {n} from './data/{n}.json';" for n in names]
reg += [f"export const SPLITS: Record<string, Split> = {{{', '.join(names)}}} as unknown as Record<string, Split>;", '']
open('src/split/registry.ts', 'w').write('\n'.join(reg))
print(f'{NAME}: {len(dz)} captions, dur {DUR:.2f}s ->', ' | '.join(d[2] for d in sorted(dz)))
