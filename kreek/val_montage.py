"""Build a 1080x1080 montage source: many short square-cropped shots (trailer / teaser) over ONE continuous official audio range.
Usage: python3 .work/val3/montage.py <name>   (shot lists below). Writes footage/val/src/<name>_mix.mkv and prints the cut times."""
import subprocess, sys
TR, TZ = 'footage/val/src/trailer.mp4', 'footage/val/src/teaser916.mov'
def crop(src, t, cx=960, cy=None):
    if src == TZ: return f'crop=1080:1080:0:{cy if cy is not None else 420}'
    return f'crop=1080:1080:{max(0, min(840, cx - 540))}:0'
S = {
  # Fade close-ups; 3 frames of the teaser portrait (Fade looking into the camera) hidden at ~7.3 s
  'val_pause': dict(audio=(TZ, 0.0, 16.3), shots=[
    (TR, 52.0, .55, 620), (TZ, 2.1, .5, None, 420), (TR, 21.5, .45, 750), (TR, 45.4, .5, 780), (TZ, 3.4, .5, None, 420),
    (TR, 31.6, .45, 960), (TR, 36.05, .3, 750), (TR, 5.6, .5, 960), (TR, 42.1, .45, 960), (TZ, 4.2, .45, None, 420),
    (TR, 32.4, .4, 960), (TR, 44.0, .4, 960), (TR, 45.6, .45, 780), (TZ, 2.6, .45, None, 420), (TR, 33.3, .4, 960),
    (TR, 21.7, .4, 750), (TZ, 7.2, .05, None, 200), (TR, 6.6, .45, 960), (TR, 42.6, .45, 960), (TZ, 5.0, .5, None, 420),
    (TR, 8.2, .45, 960), (TR, 52.3, .5, 620), (TR, 31.9, .45, 960), (TZ, 3.0, .5, None, 420), (TR, 45.8, .45, 780),
    (TR, 43.0, .4, 960), (TR, 1.4, .4, 960), (TZ, 3.8, .5, None, 420), (TR, 32.8, .45, 960), (TR, 22.0, .4, 750),
    (TR, 44.5, .4, 960), (TR, 7.2, .5, 960), (TR, 33.6, .45, 960), (TR, 61.5, 2.6, 1150), (TR, 62.6, 2.05, 1150)]),
  # action run, then the real "She's here." shot synced to the audio
  'val_hype': dict(audio=(TR, 36.0, 53.9), shots=[
    (TR, 20.2, .5, 960), (TR, 21.5, .45, 750), (TR, 22.3, .45, 960), (TR, 22.8, .4, 960), (TR, 23.4, .4, 960),
    (TR, 24.3, .5, 960), (TR, 25.4, .5, 960), (TR, 26.5, .4, 960), (TR, 27.0, .4, 960), (TR, 27.6, .45, 960),
    (TR, 15.4, .5, 960), (TR, 16.0, .45, 960), (TR, 18.2, .5, 960), (TR, 19.0, .5, 960), (TR, 19.8, .45, 1050),
    (TR, 38.4, .55, 960), (TR, 39.4, .55, 960), (TR, 34.3, .45, 960), (TR, 1.4, .4, 960), (TR, 4.2, .45, 960),
    (TR, 11.5, .5, 960), (TR, 31.8, .45, 960), (TR, 33.2, .4, 960), (TR, 5.6, .5, 960), (TR, 8.2, .45, 960),
    (TR, 42.2, .45, 960), (TR, 43.8, .5, 960), (TR, 44.6, .45, 960), (TR, 45.5, .55, 780), (TR, 36.05, .3, 750),
    (TR, 51.6, 2.3, 620)]),
  # Fade's new look, for "rate it 1-10" comments (teaser music)
  'val_rate': dict(audio=(TZ, 0.0, 15.6), shots=[
    (TZ, 2.1, .7, None, 420), (TZ, 2.8, .6, None, 420), (TR, 21.5, .55, 750), (TZ, 3.5, .6, None, 420), (TR, 45.4, .55, 780),
    (TZ, 4.3, .6, None, 420), (TR, 36.05, .3, 750), (TR, 52.0, .55, 620), (TZ, 5.0, .55, None, 420), (TR, 31.7, .5, 960),
    (TR, 42.2, .5, 960), (TZ, 6.0, .7, None, 200), (TR, 45.7, .5, 780), (TR, 33.4, .45, 960), (TZ, 6.8, .8, None, 200),
    (TR, 21.8, .2, 750), (TZ, 7.6, 1.2, None, 200), (TZ, 8.6, 1.2, None, 200), (TR, 61.5, 2.2, 1150)]),
  # "POV: Fade pulls you into her nightmare": the eerie opening of the trailer as the bed, nightmare shots on top
  'val_pov': dict(audio=(TR, 0.0, 16.4), shots=[
    (TR, 0.5, .6, 960), (TR, 1.4, .45, 960), (TR, 2.1, .5, 960), (TR, 3.0, .5, 960), (TR, 4.2, .55, 960),
    (TR, 5.6, .6, 960), (TR, 7.0, .6, 960), (TR, 8.2, .5, 960), (TR, 26.5, .45, 960), (TR, 27.0, .45, 960),
    (TR, 33.2, .45, 960), (TR, 34.2, .45, 960), (TR, 42.1, .5, 960), (TR, 43.8, .45, 960), (TR, 44.6, .45, 960),
    (TR, 31.8, .45, 960), (TR, 23.4, .4, 960), (TR, 45.5, .55, 780), (TR, 7.4, .5, 960), (TR, 52.1, .75, 620), (TR, 45.35, .85, 780)]),
}
name = sys.argv[1]; C = S[name]
shots = C['shots']; asrc, a0, a1 = C['audio']; dur = a1 - a0
tot = sum(s[2] for s in shots)
if name == 'val_hype':   # the last shot is the synced one: stretch the montage part so the last shot starts at audio 51.6
    k = (dur - shots[-1][2]) / (tot - shots[-1][2]); shots = [(s[0], s[1], round(s[2] * k, 3), *s[3:]) for s in shots[:-1]] + [shots[-1]]
else:
    k = dur / tot; shots = [(s[0], s[1], round(s[2] * k, 3) if s[2] > .06 else s[2], *s[3:]) for s in shots]
inp, fc = [], ''
for i, s in enumerate(shots):
    src, t, d = s[0], s[1], s[2]
    inp += ['-ss', f'{t:.3f}', '-t', f'{d:.3f}', '-i', src]
    cf = crop(src, t, *(s[3:4] or [960])) if src == TR else crop(src, t, None, s[4] if len(s) > 4 else 420)
    fc += f'[{i}:v]{cf},scale=1080:1080,fps=30,setsar=1,format=yuv420p,trim=duration={d:.3f},setpts=PTS-STARTPTS[v{i}];'
n = len(shots)
inp += ['-ss', f'{a0:.3f}', '-t', f'{dur:.3f}', '-i', asrc]
fc += ''.join(f'[v{i}]' for i in range(n)) + f'concat=n={n}:v=1:a=0[v];[{n}:a]aresample=48000,aformat=channel_layouts=stereo[a]'
out = f'footage/val/src/{name}_mix.mkv'
subprocess.run(['ffmpeg', '-v', 'error', '-y', *inp, '-filter_complex', fc, '-map', '[v]', '-map', '[a]', '-t', f'{dur:.3f}',
                '-c:v', 'libx264', '-crf', '14', '-preset', 'fast', '-c:a', 'pcm_s16le', out], check=True)
o, cuts = 0, []
for s in shots[:-1]: o += s[2]; cuts.append(round(o, 3))
print(name, round(dur, 2), 'cuts', cuts)
