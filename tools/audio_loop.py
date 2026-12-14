#!/usr/bin/env python3
"""Seamless long loop of a music track.

Finds the two points inside the track whose surrounding music matches best (chroma + MFCC + loudness, compared over
2 s before AND after each point), then builds: intro [0, A) + body [A, B) repeated + outro [B, end], joined with short
equal-power crossfades on the beat so there is no click or jump. Total length is close to the target (whole body repeats only).
Usage: python3 tools/audio_loop.py <in audio> <out.wav> <target seconds> [min body seconds | A B]
  A B (seconds) set the loop points by hand, e.g. two strong hits (onset peaks), and the crossfade drops to 20 ms so the hit
  lands on its transient. The automatic search matches timbre and loudness; check the texture with a spectrogram of the join
  (a smooth pad joined to a staccato section can still be audible). Output is at least the target length.
"""
import sys, numpy as np, librosa, soundfile as sf

src, out, target = sys.argv[1], sys.argv[2], float(sys.argv[3])
manual = len(sys.argv) > 5
min_body = float(sys.argv[4]) if len(sys.argv) == 5 else 60.0
y, sr = librosa.load(src, sr=44100, mono=False)
if y.ndim == 1: y = np.stack([y, y])
mono = y.mean(0)
# frame-level search (2 s windows either side): A in the first 45 % of the track, B in the last 45 %, so the loop body keeps
# almost the whole song (climax included); the best-matching pair is where the jump is inaudible
hop = 512; fps = sr / hop; W = int(2 * fps)
yd = librosa.resample(mono, orig_sr=sr, target_sr=22050); fps = 22050 / hop; W = int(2 * fps)
chroma = librosa.feature.chroma_cqt(y=yd, sr=22050, hop_length=hop)
mfcc = librosa.feature.mfcc(y=yd, sr=22050, n_mfcc=13, hop_length=hop)
rms = librosa.feature.rms(y=yd, hop_length=hop)
F = np.vstack([chroma, mfcc / 40.0, 8 * np.log1p(100 * rms)])
F = F / (np.linalg.norm(F, axis=0, keepdims=True) + 1e-9)
n = F.shape[1]; dur = n / fps
best = (0, int(float(sys.argv[4]) * fps), int(float(sys.argv[5]) * fps)) if manual else None
for i in ([] if manual else range(max(W, int(3 * fps)), int(0.45 * n), 4)):
    for j in range(int(0.55 * n), min(n - W, int((dur - 3) * fps)), 4):
        if (j - i) / fps < min_body: continue
        s = np.mean(np.sum(F[:, i - W:i + W] * F[:, j - W:j + W], axis=0))
        if best is None or s > best[0]: best = (s, i, j)
s, i, j = best
A, B = (float(sys.argv[4]), float(sys.argv[5])) if manual else (i / fps, j / fps)
print(f'loop {A:.3f}s -> {B:.3f}s (body {B - A:.2f}s), match {s:.3f}')
a, b = int(round(A * sr)), int(round(B * sr))
xf = int((0.02 if manual else 0.12) * sr)   # equal-power crossfade on each join (20 ms on hand-picked hits)
w = np.sin(np.linspace(0, np.pi / 2, xf)) ** 2
def join(x, seg):
    if len(x) == 0: return seg
    t = x[:, -xf:] * (1 - w) + seg[:, :xf] * w
    return np.concatenate([x[:, :-xf], t, seg[:, xf:]], axis=1)
pre = int(0.012 * sr) if manual else xf // 2   # start the crossfade just before the hit transient
intro, body, outro = y[:, :a - pre + xf], y[:, a - pre:b - pre + xf], y[:, b - pre:]
fixed = intro.shape[1] + outro.shape[1]
reps = max(1, int(np.ceil((target * sr - fixed) / (body.shape[1] - xf))))
res = intro
for _ in range(reps): res = join(res, body)
res = join(res, outro)
sf.write(out, res.T, sr, subtype='PCM_16')
print(f'{reps} repeats, total {res.shape[1] / sr / 60:.2f} min')
