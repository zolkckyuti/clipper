"""Atomic Heart: The CUBE composites (bar layout square, 1080x1080) from the 4K announcement trailer.
Video shots and audio ranges are listed separately, so voice lines can play over better pictures (L-cuts) and montages keep one
continuous stretch of the trailer's own audio (campaign rule: clip sound only, no added music).
Usage: python3 kreek/cube_build.py <name>"""
import subprocess, sys, json
SRC = 'footage/cube/The CUBE - Announcement Trailer.mp4'
C = {
  'cube_reveal': dict(
    audio=[(6.45, 9.95), (13.3, 15.5), (37.1, 39.7), (41.55, 51.6)],
    shots=[(11.0, 5.7), (25.0, 2.6), (28.0, 2.0), (32.5, 1.5), (40.3, 1.7), (42.5, 1.0), (56.3, 2.0), (81.0, 1.85)]),
  'cube_monsters': dict(
    audio=[(52.0, 70.5)],
    shots=[(57.0, 1.0), (53.0, .6), (48.5, .8), (50.5, .7), (42.0, .8), (42.9, .7), (39.8, .8), (54.2, .6), (55.2, .7), (56.2, .7),
           (59.3, .7), (60.5, .7), (61.6, .7), (65.2, .7), (66.3, .7), (67.2, .7), (68.3, .7), (70.2, .8), (71.2, .8), (72.2, .8),
           (14.2, .8), (16.5, .8), (81.0, 1.8)]),
}
name = sys.argv[1]; c = C[name]
adur = sum(b - a for a, b in c['audio'])
shots = c['shots']; vs = sum(d for _, d in shots); k = adur / vs
shots = [(t, round(d * k, 3)) for t, d in shots]
inp, fc = [], ''
for i, (t, d) in enumerate(shots):
    inp += ['-ss', f'{t:.3f}', '-t', f'{d:.3f}', '-i', SRC]
    fc += f'[{i}:v]crop=2160:2160:840:0,scale=1080:1080:flags=lanczos,fps=30,setsar=1,format=yuv420p,trim=duration={d:.3f},setpts=PTS-STARTPTS[v{i}];'
n = len(shots)
for j, (a, b) in enumerate(c['audio']):
    inp += ['-ss', f'{a:.3f}', '-t', f'{b - a:.3f}', '-i', SRC]
    fc += f'[{n + j}:a]aresample=48000,aformat=channel_layouts=stereo,asetpts=PTS-STARTPTS[a{j}];'
fc += ''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[v];'
fc += ''.join(f'[a{j}]' for j in range(len(c['audio']))) + f'concat=n={len(c["audio"])}:v=0:a=1[a]'
out = f'footage/cube/{name}_mix.mkv'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-t', f'{adur:.3f}',
                '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-c:a', 'pcm_s16le', out], check=True)
# words on the composite timeline (from the audio ranges)
W = json.load(open('footage/cube/trailer_h.words.json')); o = 0; out_w = []
for a, b in c['audio']:
    out_w += [[round(o + wa - a, 2), round(o + min(wb, b) - a, 2), t] for wa, wb, t in W if a - 0.02 <= wa < b - 0.05]
    o += b - a
json.dump(out_w, open(f'footage/cube/{name}_mix.words.json', 'w'))
cuts, o = [], 0
for t, d in shots[:-1]: o += d; cuts.append(round(o, 3))
ac, o = [], 0
for a, b in c['audio'][:-1]: o += b - a; ac.append(round(o, 3))
print(name, round(adur, 2), 'video cuts', cuts, 'audio joins', ac)
