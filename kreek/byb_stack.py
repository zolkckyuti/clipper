"""Square composite for Backyard Breaks phone clips (hosts on top, card camera below, 1080x1920 source): host strip over card
strip ("S"), card close-up ("C") or host close-up ("H"), one layout per shot, with the hosts' own sound.
Spec: {"src", "out", "words", "shots": [[a, b, "S", host_crop, card_crop] | [a, b, "C"|"H", crop], ...]}, crops "w:h:x:y".
Writes <out> and its .words.json on the new timeline. Usage: python3 kreek/byb_stack.py spec.json"""
import json, subprocess, sys
S = json.load(open(sys.argv[1])); fc, inp, W, o = '', [], [], 0.0
src_words = json.load(open(S['words']))
for i, (a, b, k, *c) in enumerate(S['shots']):
    n = round((b - a) * 30); d = n / 30; inp += ['-ss', f'{a:.3f}', '-t', f'{d + 0.1:.3f}', '-i', S['src']]
    sc = 'flags=lanczos,unsharp=5:5:0.5'
    if k == 'S': fc += f'[{i}:v]fps=30,split[p{i}][q{i}];[p{i}]crop={c[0]},scale=1080:540:{sc}[r{i}];[q{i}]crop={c[1]},scale=1080:540:{sc}[s{i}];[r{i}][s{i}]vstack'
    else: fc += f'[{i}:v]fps=30,crop={c[0]},scale=1080:1080:{sc}'
    fc += f',setsar=1,format=yuv420p,trim=end_frame={n},setpts=PTS-STARTPTS[v{i}];[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=0:{d:.4f},afade=t=in:d=0.01,afade=t=out:st={d - 0.015:.4f}:d=0.015,asetpts=PTS-STARTPTS[a{i}];'
    W += [[round(max(x, a) - a + o, 3), round(min(y, b) - a + o, 3), w] for x, y, w in src_words if a - 0.05 <= x and y <= b + 0.1]; print(f'{o:.3f} {k} src {a}'); o += d
N = len(S['shots']); fc += ''.join(f'[v{i}][a{i}]' for i in range(N)) + f'concat=n={N}:v=1:a=1[v][a]'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-c:v', 'libx264', '-crf', '13', '-preset', 'fast', '-c:a', 'pcm_s16le', S['out']], check=True)
json.dump(W, open(S['out'].rsplit('.', 1)[0] + '.words.json', 'w')); print('dur', round(o, 3), W)
