"""Props for the Bar-style template (src/bar/BarClip.tsx; user's reference + standing rules, vault "Bar style").

Run after kreek/prep_ae.py (and kreek/pod_cam.py / kreek/tyr_vo.py when used). Reads src/byb/ae/<name>.json (dur, src_wh,
cuts, words, optional cam) and the cfg "bar" block, writes src/bar/<name>.json and regenerates src/bar/registry.ts.
cfg "bar":
  hook: ["line 1", "line 2"]       two hook lines (open a question, don't give away the payoff); emoji: "1f480" (public/emoji-ios)
  cam: [[t, cx, cy, zoom, mode]]   optional; otherwise the prep JSON's cam (pod_cam.py), else centred full-height
  colors: {"WORD": "yellow"}       fixed colours for key words; other words cycle the reference's white/yellow/green/cyan
  flash: [[t, css]], sfx: [[t, path, vol]], music, music_gain, cut_sfx, logo, foot, cap_y
Captions: the copied build_caps (tools/xs/xs_caps.py) with the a7 caption settings and MAX_WORDS = 1 (one word at a time).
Usage: python3 kreek/bar_build.py kreek/clips/<name>.ae.json"""
import glob, json, os, sys, types

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
sys.path.insert(0, os.path.join(ROOT, 'tools', 'xs'))
from xs_caps import build_caps
import a7_caption_settings as A7

CFG = json.load(open(sys.argv[1])); NAME = CFG['name']; B = CFG['bar']
P = json.load(open(f'src/byb/ae/{NAME}.json'))
# user rules 2026-12-06: every clip carries a pack CC (PERFECT / QUALITY / GOLD .ffx model) and keeps the After Effects
# style moves (eased punch-ins with motion blur, zoom-blur cuts, colour flashes) on top of the bar layout
if not CFG.get('ae_cc') or CFG['ae_cc'][0] not in ('PERFECT_CC', 'QUALITY_CC', 'GOLD_CC'):
    sys.exit(f'{NAME}: cfg "ae_cc" must be ["PERFECT_CC" | "QUALITY_CC" | "GOLD_CC", mix] (user rule: CC every clip)')
if not B.get('panel') and (not (B.get('punch') or any(k[4] == 'punch' for k in P.get('cam', []))) or not (B.get('flash') or B.get('cuts') or P['cuts'])):
    sys.exit(f'{NAME}: AE style needs punch-ins plus flashes or zoom-blur cuts (bar "punch", "flash", "cuts")')
FPS = 60
CYCLE = B.get('cap_cycle', ['white', 'yellow', 'green', 'cyan'])   # ["white"] when a brief asks for white captions (Nana Hats)
S = types.SimpleNamespace(**{k: getattr(A7, k) for k in dir(A7) if k.isupper()})
S.MAX_WORDS = 1; S.CAP_PRESETS = None; S.CAP_OVERRIDES = []; S.BREAK_BEFORE = []
S.COLORS = {k.upper(): v for k, v in B.get('colors', {}).items()}
_sp = []   # a merged or fixed token with several words ("To the moon") shows word by word; glued, it would read TOTHEMOON
for w in P['words']:
    tk = w['t'].split(); d_ = (w['b'] - w['a']) / max(1, len(tk))
    _sp += [dict(w, t=t, a=round(w['a'] + i * d_, 3), b=round(w['a'] + (i + 1) * d_, 3)) for i, t in enumerate(tk)]
P['words'] = [w for w in _sp if not any(a <= w['a'] < b for a, b in B.get('cap_off', []))]   # cap_off: [[t0, t1]] no speech captions where a callout already shows the line
words = [(w['a'], w['b'], w['t']) for w in P['words'] if w['t'].strip()]
caps = build_caps(S, [dict(t0=0.0, dur=P['dur'], words=words, S={})], FPS)
for i, c in enumerate(caps):   # fill the cycle where no key colour was set
    for ln in c['lines']:
        for w in ln:
            if w['c'] == 'white' and w['t'].strip(",.?!") not in S.COLORS: w['c'] = CYCLE[i % len(CYCLE)]
    # one word holds until the next starts (no blank flicker between words), capped at 0.9 s after the word ends
for i in range(len(caps) - 1):
    gap = caps[i + 1]['f0'] - caps[i]['f1']
    if 0 < gap <= 18: caps[i]['f1'] = caps[i + 1]['f0']
if B.get('cap_end'): caps = [dict(c, f1=min(c['f1'], round(B['cap_end'] * FPS))) for c in caps if c['f0'] < B['cap_end'] * FPS]   # no caption past this second (a closing logo)
for c in caps: c['f1'] = min(c['f1'], c['f0'] + 54)   # a word never lingers through a pause (max 0.9 s on screen)
for t0, t1, y in B.get('cap_y_at', []):   # move words off full-width title cards: [[t0, t1, top px], ...] in output seconds
    for c in caps:
        if t0 - 0.02 <= c['f0'] / FPS < t1: c['yk'] = [[c['f0'], y]]
if CFG.get('shot_cam') and not B.get('cam'):   # portrait reels: every scene cut becomes a cam cut (centred square, zoom 1)
    import subprocess as _sp
    _r = _sp.run(['ffmpeg', '-v', 'info', '-i', f'public/byb3/{NAME}_src.mp4', '-vf', "select='gt(scene,0.3)',showinfo", '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
    _c = [0.0] + [float(l.split('pts_time:')[1].split()[0]) for l in _r.splitlines() if 'pts_time:' in l]
    P['cam'] = [[round(t, 3), P['src_wh'][0] / 2, P['src_wh'][1] / 2, 1.0, 'cut'] for i, t in enumerate(_c) if i == 0 or t - _c[i - 1] > 0.25]
cam = B.get('cam') or P.get('cam') or [[0, P['src_wh'][0] / 2, P['src_wh'][1] / 2, 1.0, 'cut']]
cam = [[k[0], k[1], k[2], round(k[3] * B.get('cam_zoom', 1.0), 3), k[4]] for k in cam]   # e.g. pod_cam framings (made for 9:16) tightened for the square
# snap crop switches to the real picture cuts of the prepped file (2026-12-22): prep can move a cut by 1-2 frames, and a crop that
# switches early shows one frame of the old shot in the new framing
import re as _re, subprocess as _sq
_e = _sq.run(['ffmpeg', '-i', f'public/byb3/{NAME}_src.mp4', '-vf', "scale=320:-1,select='gt(scene,0.2)',showinfo", '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
_pc = [float(x) for x in _re.findall(r'pts_time:([\d.]+)', _e)]; _moved = 0
for k in cam:
    near = min(_pc, key=lambda x: abs(x - k[0]), default=None)
    if k[4] == 'cut' and k[0] > 0 and near is not None and abs(near - k[0]) <= 0.12: _moved += abs(near - k[0]) > 0.005; k[0] = round(near - 0.001, 4)   # just before the cut, so the first new frame has the new crop
if _moved: print(f'{NAME}: {_moved} crop switches snapped to picture cuts')
for t, m in B.get('punch', []):   # eased punch-in on a key moment: the current shot's framing x m, held until the next cut
    base = [k for k in cam if k[0] <= t + 1e-6 and k[4] == 'cut'][-1]
    cam.append([t, base[1], base[2], round(base[3] * m, 3), 'punch'])
cam.sort(key=lambda k: k[0])
P['cuts'] = B.get('cuts', P['cuts'])   # zoom-blur + swoosh transitions: the piece joins, or a hand-picked list of source cuts
# retention lint (vault "Retention playbook", 2026-12-06): stakes in the first second, a new picture every <= 2.5 s,
# no dead air, payoff not given away early. Errors stop the build; "retention_ok": true in the bar block overrides.
_R = []
_ws = [w for w in P['words'] if w['t'].strip()]
if _ws and _ws[0]['a'] > 0.4: _R.append(f"first word at {_ws[0]['a']:.2f}s (open on speech/stakes at once)")
_vis = sorted({k[0] for k in cam} | set(P['cuts']) | {0.0, P['dur']})
_hold = max(b - a for a, b in zip(_vis, _vis[1:]))
if _hold > 2.5: _R.append(f'one picture held {_hold:.1f}s (max 2.5 s: add a reaction shot, punch-in or cutaway)')
for a, b in zip(_ws, _ws[1:]):
    if b['a'] - a['b'] > 0.6 and not any(t0 - 0.1 <= a['b'] and b['a'] <= t1 + 0.1 for t0, t1 in B.get('silence_ok', [])): _R.append(f"dead air {b['a'] - a['b']:.1f}s at {a['b']:.1f}s"); break
if P['dur'] > B.get('max_len', 20.0): _R.append(f"{P['dur']:.1f}s long (max {B.get('max_len', 20.0):g} s; set bar \"max_len\" only when the brief asks for longer)")
if not any(ch.isdigit() for ch in ' '.join(B['hook'])) and not B.get('hook_stake'):
    _R.append('hook has no number; name the concrete stake in "hook_stake" if it is not a number')
for r in _R: print('RETENTION', r)
if _R and not B.get('retention_ok'): sys.exit(f'{NAME}: retention rules failed (see vault "Retention playbook")')
out = dict(name=NAME, dur=P['dur'], src_wh=P['src_wh'], cuts=P['cuts'], cam=cam, hook=B['hook'], emoji=B.get('emoji'),
           flash=B.get('flash', []), sfx=B.get('sfx', []), music=B.get('music'), music_gain=B.get('music_gain'),
           cut_sfx=B.get('cut_sfx'), logo=B.get('logo'), logo_pos=B.get('logo_pos'), foot=B.get('foot'), foot_t=B.get('foot_t'), foot_y=B.get('foot_y'), full=B.get('full'), hook_y=B.get('hook_y'), text_off=B.get('text_off'), bw=B.get('bw'),
           hook_sub=B.get('hook_sub'), hook2=B.get('hook2'), glitch=B.get('glitch'), wflash=B.get('wflash'), white=B.get('white'), panel=B.get('panel'),   # TJR reference style (2026-12-12)
           cap=dict(caps=caps, capY=B.get('cap_y', 912), capStyle=dict(A7.CAP_STYLE)))
# image pop-ups: explicit [[t0, t1, path, x, y, w]] and/or "pop_words": {"YOUTUBE": "pops/youtube.png"} placed on the
# first time each word is said (1.3 s on screen, centred in the upper half of the video panel, 520 px wide)
pops = list(B.get('pops', []))
for wkey, img in B.get('pop_words', {}).items():
    hit = next((w for w in P['words'] if w['t'].upper().strip(',.?!') == wkey.upper().strip(',.?!')), None)
    if hit: pops.append([round(max(0, hit['a'] - 0.1), 3), round(min(P['dur'], hit['a'] + 1.3), 3), img, 540, 520, 520])
    else: print('POP word not spoken:', wkey)
# reference 2 (Aspire "$20 AdSense paycheck", user 2026-12-06): big Apple emoji pops on reaction words, red arrow/circle
# pointers on the face, and an end card that holds the punchline words (copied caption system) over the snow overlay
for wkey, code in B.get('emoji_words', {}).items():   # {"WHOA": "1f602"}: emoji 300 px above the caption, 1.1 s
    hit = next((w for w in P['words'] if w['t'].upper().strip(',.?!') == wkey.upper().strip(',.?!')), None)
    if hit: pops.append([round(max(0, hit['a'] - 0.05), 3), round(min(P['dur'], hit['a'] + 1.1), 3), f'emoji-ios/{code}.png', 860, 470, 250])   # upper-right of the panel, clear of faces
for t0, t1, kind, x, y, w, *rot in B.get('pointers', []):   # [[t0, t1, "arrow"|"circle", x, y, w, rot]] on the subject
    pops.append([t0, t1, f'res/{kind}_t.png', x, y, w] + (rot or [0]))
if B.get('endcard'):   # {"t": 17.5, "words": [["$20", "green"], ["PAYCHECK", "green"]]}: held to the end
    ec = B['endcard']; f0 = int(round(ec['t'] * FPS))
    for c in caps: c['f1'] = min(c['f1'], f0)
    caps = [c for c in caps if c['f1'] > c['f0']]
    caps.append(dict(f0=f0, f1=int(round(P['dur'] * FPS)), lines=[[dict(t=t, f=f0, c=c) for t, c in ec['words']]]))
    for t0, t1, y in B.get('cap_y_at', []):   # the end card follows the same off-card placement as the captions
        if t0 - 0.02 <= ec['t'] < t1: caps[-1]['yk'] = [[f0, y]]
    out['cap']['caps'] = caps; out['snow'] = ec.get('snow', ec['t']) if os.path.exists('public/xs/vipfx/snow.mp4') else None
# deagzzz text styles (user training 2026-12-07, src/dz/DzText.tsx): "text": "dz" swaps the copied XS captions for the
# 11 measured deagzzz styles. Words stay one at a time (standing rule); the colour changes between captions by cycling the
# four caption styles, "dz_words" pins a style to a key word (e.g. a name in split_green_red), "callouts" adds the
# *ASTERISK* action lines (money_lime pop / checking_orange_type typed in, with keyboard SFX) a bit above centre, and the
# end card becomes an ending style (ending_gold_sweep or aura_crimson_bevel) slammed in over the snow.
if B.get('text') == 'dz':
    DZ_CYCLE = B.get('dz_cycle') or ['yellow_shine', 'pink_italic', 'cyan_italic', 'white_yellow_accent']   # drop pink on dark footage
    pin = {k.upper().strip(',.?!'): v for k, v in B.get('dz_words', {}).items()}
    cy = B.get('dz_y', 1130)
    dz = []
    for i, c in enumerate(out['cap']['caps']):
        txt = ' '.join(w['t'] for ln in c['lines'] for w in ln)
        key = txt.upper().strip(',.?!')
        if c is caps[-1] and B.get('endcard'):
            dz.append([round(c['f0'] / FPS, 3), round(c['f1'] / FPS, 3), B['endcard'].get('text', txt), B['endcard'].get('style', 'ending_gold_sweep'), None, B['endcard'].get('y', 845)])
            continue
        st = pin.get(key, DZ_CYCLE[i % len(DZ_CYCLE)])
        dz.append([round(c['f0'] / FPS, 3), round(c['f1'] / FPS, 3), txt.rstrip(','), st, [] if st == 'white_yellow_accent' else None, cy])
    # "build_up" (user reference 2026-12-18, Read The Room x Clix): phrases of up to 3 words that build up word by word, one style
    # per phrase, like the split pipeline's reference-4 captions; a phrase ends on punctuation, a 0.3 s gap or the end card
    if B.get('build_up'):
        cps = [c for c in caps if not (c is caps[-1] and B.get('endcard'))]
        ph, cur = [], []
        for c in cps:
            cur.append(c); w = ' '.join(x['t'] for ln in c['lines'] for x in ln)
            nxt = cps[cps.index(c) + 1] if c is not cps[-1] else None
            if len(cur) == 3 or w[-1:] in '.,?!' or nxt is None or nxt['f0'] - c['f1'] > 0.3 * FPS: ph.append(cur); cur = []
        ec = [d for d in dz if B.get('endcard') and d[0] >= round(caps[-1]['f0'] / FPS, 3) - 1e-3]
        dz = []
        for i, grp in enumerate(ph):
            toks = [' '.join(x['t'] for ln in c['lines'] for x in ln).rstrip(',') for c in grp]
            p0, p1 = round(grp[0]['f0'] / FPS, 3), round(grp[-1]['f1'] / FPS, 3)
            st = next((pin[t.upper().strip(',.?!')] for t in toks if t.upper().strip(',.?!') in pin), DZ_CYCLE[i % len(DZ_CYCLE)])
            for j, c in enumerate(grp):
                a = p0 if j == 0 else round(c['f0'] / FPS, 3); b = round(grp[j + 1]['f0'] / FPS, 3) if j + 1 < len(grp) else p1
                # deagzzz: a key word inside a phrase is coloured (cfg "accent": words) via the white_yellow_accent style
                ak = [k for k, t in enumerate(toks[:j + 1]) if t.upper().strip(',.?!') in {x.upper() for x in B.get('accent', [])}]
                if ak: dz.append([a, b, ' '.join(toks[:j + 1]), 'white_yellow_accent', ak, cy, p0, p1]); continue
                dz.append([a, b, ' '.join(toks[:j + 1]), st, [] if st == 'white_yellow_accent' else None, cy, p0, p1])
        dz += ec
    if B.get('no_caps'): dz = []   # page layout: labels only, no speech captions
    for t0, t1, txt, st, *y in B.get('callouts', []):
        dz.append([t0, t1, txt, st, None, y[0] if y else 845])
        if st == 'checking_orange_type': out['sfx'] = out.get('sfx', []) + [[t0, 'sfx/keyboard-typing.mp3', 0.35, 0.06 * len(txt) + 0.1]]
    out['dz'] = sorted(dz)
if pops: out['pops'] = sorted(pops)
out = {k: v for k, v in out.items() if v is not None}
os.makedirs('src/bar/data', exist_ok=True)
json.dump(out, open(f'src/bar/data/{NAME}.json', 'w'), indent=1, ensure_ascii=False)
names = sorted(os.path.basename(p)[:-5] for p in glob.glob('src/bar/data/*.json'))
reg = ['// generated by kreek/bar_build.py', "import type {Bar} from './BarClip';"]
reg += [f"import {n} from './data/{n}.json';" for n in names]
reg += [f"export const BARS: Record<string, Bar> = {{{', '.join(names)}}} as unknown as Record<string, Bar>;", '']
open('src/bar/registry.ts', 'w').write('\n'.join(reg))
print(f'{NAME}: {len(caps)} words, dur {P["dur"]:.2f}s ->', ' '.join(f"{c['lines'][0][0]['t']}" for c in caps[:40]))
