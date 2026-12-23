"""ElevenLabs take -> our voice files: python3 stick/vo_el.py <take.mp3> <word starts.txt or pNN.words.json> <script.txt> <out> [longest pause, s]
Shortens long pauses, follows the word times through the cuts. Script lines: "<pause after, s> | text" (that pause is kept after the line).
Writes public/stick/<out>.wav and src/stick/<out>.json ({dur, lines: [{t, a, b, w: [[word, a, b]]}]})."""
import json, subprocess, sys
import numpy as np
mp3, wt, script, out = sys.argv[1:5]; cap = float(sys.argv[5]) if len(sys.argv) > 5 else 0.16; sr = 48000
x = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', mp3, '-ac', '1', '-ar', str(sr), '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
st = [w[1] for w in json.load(open(wt))] if wt.endswith('.json') else [float(q) for q in open(wt).read().split()]; lines = [l.split('|', 1) for l in open(script) if '|' in l]; words = [(i, w) for i, (_, t) in enumerate(lines) for w in t.split()]; assert len(words) == len(st), (len(words), len(st))
hop = sr // 100; n = len(x) // hop; loud = np.sqrt((x[:n * hop].reshape(n, hop) ** 2).mean(1)) > 0.006; quiet = []; i = 0
while i < n:
    j = i
    while j < n and loud[j] == loud[i]: j += 1
    if not loud[i] and j - i > 8: quiet.append((i / 100, j / 100))
    i = j
last = {i: k for k, (i, _) in enumerate(words)}; segs, t0, moves = [], 0.0, []; edge = 0.05
for a, b in quiet:
    k = max([q for q, s in enumerate(st) if s < (a + b) / 2], default=-1); end = k >= 0 and last[words[k][0]] == k; keep = 0.25 if a == 0 else (float(lines[words[k][0]][0]) + 0.08 if end else cap)
    if b - a < keep + 0.02 and not end: continue
    segs.append(x[int(t0 * sr):int((a + edge) * sr)] if a else x[:0]); segs.append(np.zeros(int(max(0, keep - 2 * edge) * sr), np.float32)); t0 = max(0, b - edge)
    moves.append((a, b, keep))
segs.append(x[int(t0 * sr):]); f = int(0.006 * sr)
for s in segs:
    if len(s) > 2 * f: s = s.copy(); s[:f] *= np.linspace(0, 1, f); s[-f:] *= np.linspace(1, 0, f)
y = np.concatenate(segs)
def new(t):
    d = 0.0
    for a, b, k in moves:
        if t >= b: d += k - (b - a) if a else max(0, k - 2 * edge) + edge * 1 - b + 0.0
        elif t > a: return a + d + min(t - a, k)
    return t + d
gone = lambda s, e: next((a for a, b in quiet if s < a < e), e)  # a word ends where the sound ends
W = []
for k, (i, w) in enumerate(words): e = gone(st[k] + 0.05, st[k + 1] if k + 1 < len(st) else len(x) / sr); s = next((b for a, b in quiet if a <= st[k] < b), st[k]); W.append((i, w, round(new(s), 3), round(new(e), 3)))
L = [dict(t=t.strip(), a=min(q[2] for q in W if q[0] == i), b=max(q[3] for q in W if q[0] == i), w=[q[1:] for q in W if q[0] == i]) for i, (_, t) in enumerate(lines)]
y = y[:int((L[-1]['b'] + 0.75) * sr)].copy(); y[-int(0.6 * sr):] = 0  # nothing after the last word
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(sr), '-ac', '1', '-i', '-', '-af', 'highpass=f=70,loudnorm=I=-16:TP=-1.5:LRA=9', '-ar', '48000', f'public/stick/{out}.wav'], input=y.tobytes(), check=True)
json.dump(dict(dur=round(len(y) / sr, 3), lines=L), open(f'src/stick/{out}.json', 'w'), indent=1)
for l in L: print(l['a'], l['b'], l['t'])
print('dur', round(len(y) / sr, 2), 'was', round(len(x) / sr, 2))
