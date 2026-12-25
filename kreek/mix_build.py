"""Build a square (1080x1080) composite from shot lists + separate audio ranges (L-cuts / montages over one audio bed).
Spec JSON: {"out": path, "shots": [[src, t, dur, crop|null], ...], "audio": [[src, a, b], ...], "words": [src_words_json | null, ...]}
crop = "w:h:x:y" in source pixels (default: centred square of the source height). Shot durations are scaled to fill the audio.
Writes <out> and <out minus .mkv>.words.json (words of the audio ranges on the new timeline); prints the cut times.
Optional: "bed": 0.3 mixes the shots' own game sound under the audio ranges at that volume; "eq": "gamma=1.3" lifts dark footage.
Usage: python3 kreek/mix_build.py spec.json"""
import json, subprocess, sys
S = json.load(open(sys.argv[1]))
adur = sum(b - a for _, a, b in S['audio'])
vs = sum(s[2] for s in S['shots']); k = adur / vs
SW, SH = S.get('size', [1080, 1080])   # "size": [1920, 1080] keeps the full 16:9 frame (crops then come from the clip's cam)
def wh(src):
    o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.split(',')
    return int(o[0]), int(o[1])
inp, fc = [], ''; EQ = f"eq={S['eq']}," if S.get('eq') else ''
for i, (src, t, d, *cr) in enumerate(S['shots']):
    d = d if abs(k - 1) < 1e-3 else round(d * k, 3) if d > 0.06 else d; S['shots'][i][2] = d   # shots that already add up keep their exact frame lengths
    w, h = wh(src); c = cr[0] if cr and cr[0] else f'{min(w, h)}:{min(w, h)}:{(w - min(w, h)) // 2}:{(h - min(w, h)) // 2}'
    inp += ['-ss', f'{t:.4f}', '-t', f'{d + 0.1:.3f}', '-i', src]
    fc += f'[{i}:v]crop={c},scale={SW}:{SH}:flags=lanczos,fps=30,setsar=1,{EQ}format=yuv420p,trim=end_frame={max(1, round(d * 30))},setpts=PTS-STARTPTS[v{i}];'
n = len(S['shots'])
for j, (src, a, b) in enumerate(S['audio']):
    inp += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', src]
    fc += f'[{n + j}:a]aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a{j}];'
fc += ''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[v];'
fc += ''.join(f'[a{j}]' for j in range(len(S['audio']))) + f'concat=n={len(S["audio"])}:v=0:a=1[a]'
if S.get('bed'):   # game sound of the pictures under the voice; "bed_until": seconds after which the audio ranges are game sound already
    for i, s in enumerate(S['shots']):
        fc += f";[{i}:a]aresample=48000,aformat=channel_layouts=stereo,atrim=duration={s[2]:.3f},apad=whole_dur={s[2]:.3f},asetpts=PTS-STARTPTS,afade=t=in:d=0.02,afade=t=out:st={max(0, s[2] - 0.04):.3f}:d=0.04[b{i}]"
    fc += ';' + ''.join(f'[b{i}]' for i in range(n)) + f"concat=n={n}:v=0:a=1,volume={S['bed']}:enable='lt(t,{S.get('bed_until', 999)})',volume=0:enable='gte(t,{S.get('bed_until', 999)})'[bed];[a][bed]amix=inputs=2:duration=first:normalize=0,alimiter=limit=0.95:level=disabled[mx]"
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fc, '-map', '[v]', '-map', '[mx]' if S.get('bed') else '[a]', '-t', f'{adur:.3f}',
                '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-c:a', 'pcm_s16le', S['out']], check=True)
ow, o = [], 0
for (src, a, b), wf in zip(S['audio'], S.get('words', [None] * len(S['audio']))):
    if wf:
        W = json.load(open(wf)); W = [(w if isinstance(w, list) else [w['a'], w['b'], w['t']]) for w in W]
        ow += [[round(o + wa - a, 2), round(o + min(wb, b) - a, 2), t] for wa, wb, t in W if a - 0.02 <= wa < b - 0.05]
    o += b - a
json.dump(ow, open(S['out'].rsplit('.', 1)[0] + '.words.json', 'w'))
cuts, o = [], 0
for s in S['shots'][:-1]: o += s[2]; cuts.append(round(o, 3))
print(S['out'], round(adur, 2), 'cuts', cuts)
