"""Stickman narration, one line at a time so pauses are ours: python3 stick/tts_lines.py <script.txt> <out> [voice blend] [speed]
Script lines: "<pause after, s> | text". Writes public/stick/<out>.wav and src/stick/<out>.json ({dur, lines: [{t, a, b}]}, seconds)."""
import json, os, subprocess, sys
import numpy as np, soundfile as sf
from kokoro_onnx import Kokoro
src, out = sys.argv[1:3]; voice = sys.argv[3] if len(sys.argv) > 3 else 'am_michael:0.6+am_fenrir:0.4'; speed = float(sys.argv[4]) if len(sys.argv) > 4 else 0.92
m = os.path.expanduser('~/kokoro/'); k = Kokoro(m + 'kokoro-v1.0.int8.onnx', m + 'voices-v1.0.bin')
v = sum(float(w) * k.get_voice_style(n) for n, w in (x.split(':') for x in voice.split('+')))
buf, L, t, sr = [], [], 0.0, 24000
def add(a):
    global t
    buf.append(a.astype(np.float32)); t += len(a) / sr
add(np.zeros(int(.25 * sr)))
for ln in open(src):
    if '|' not in ln: continue
    gap, text = ln.split('|', 1); a, sr = k.create(text.strip(), voice=v, speed=speed, lang='en-us')
    on = np.where(np.abs(a) > .012)[0]; a = a[max(0, on[0] - 600): on[-1] + 1800]
    L.append(dict(t=text.strip(), a=round(t, 3), b=round(t + len(a) / sr, 3))); add(a); add(np.zeros(int(float(gap) * sr)))
os.makedirs('public/stick', exist_ok=True); raw = f'public/stick/{out}_raw.wav'; sf.write(raw, np.concatenate(buf), sr)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', raw, '-af', 'highpass=f=75,equalizer=f=250:t=q:w=1.2:g=-2.5,equalizer=f=3200:t=q:w=1.4:g=3,acompressor=threshold=-20dB:ratio=3:attack=5:release=90:makeup=3,loudnorm=I=-16:TP=-1.5:LRA=7', '-ar', '48000', '-ac', '1', f'public/stick/{out}.wav'], check=True); os.remove(raw)
json.dump(dict(dur=round(t, 3), lines=L), open(f'src/stick/{out}.json', 'w'), indent=1)
for l in L: print(l['a'], l['b'], l['t'])
print('dur', round(t, 2))
