"""Concatenate source ranges (any sources, same size) into one file with their audio, plus a remapped words file.
Spec JSON: {"out": path.mkv, "ranges": [[src, a, b, words_json|null], ...], "fix": {"old": "new"}}
Writes <out> and <out minus .mkv>.words.json on the new timeline; prints each range's output start.
Usage: python3 kreek/cat_build.py spec.json"""
import json, subprocess, sys
S = json.load(open(sys.argv[1])); fix = S.get('fix', {})
inp, fc, W, t = [], '', [], 0.0
for i, (src, a, b, wj) in enumerate(S['ranges']):
    inp += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', src]
    fc += (f'[{i}:v]fps=30,setsar=1,format=yuv420p,trim=duration={b - a:.3f},setpts=PTS-STARTPTS[v{i}];'
           f'[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={b - a:.3f},asetpts=PTS-STARTPTS[a{i}];')
    if wj:
        for w0, w1, tx in json.load(open(wj)):
            if w0 >= a - 0.02 and w1 <= b + 0.15:
                tx = fix.get(tx, tx)
                if tx: W.append([round(w0 - a + t, 2), round(min(w1, b) - a + t, 2), tx])
    print(f'range {i}: out {t:.2f}-{t + b - a:.2f}  src {src} [{a}, {b}]'); t += b - a
n = len(S['ranges'])
fc += ''.join(f'[v{i}][a{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=1[v][a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fc, '-map', '[v]', '-map', '[a]',
                '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-c:a', 'pcm_s16le', S['out']], check=True)
json.dump(W, open(S['out'].rsplit('.', 1)[0] + '.words.json', 'w'))
print(S['out'], round(t, 2)); print(' '.join(f'{x[2]}@{x[0]}' for x in W))
