"""Caption-event builder copied VERBATIM from revwhoprick1-ship-it/me-editing @ claude/charming-gates-tzhexl
(853e836385a646ed5ffcf0ec9263f8cc70b0a32a): tools/xs/build_xsf.py lines 240-296 (words -> caption events: clean, multi-word
COLORS, LINE_CHARS / MAX_WORDS / BREAK_BEFORE line breaking, balanced 2-line split, end trim) and lines 674-690 (CAP_PRESETS
cycled per caption, CAP_OVERRIDES). Only wrapped in build_caps(); the statements are unchanged. Do not re-tune.
Full originals for reference: vendor/me-editing/tools/xs/build_xsf.py and projects/a7.py.

build_caps(P, segs, FPS) -> caps, where P has the a7-style settings (see tools/xs/a7_caption_settings.py) and
segs = [dict(t0=output start s, dur=s, words=[(a, b, text), ...] in output seconds, S={})].
"""
import re


def build_caps(P, segs, FPS):
    fr = lambda s: int(round(s * FPS))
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
    return caps
