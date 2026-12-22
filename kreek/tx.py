"""Word transcript for a clip source: python3 kreek/tx.py file.mp4 [start dur] -> file.words.json ([[a, b, word], ...], source seconds).
faster-whisper small.en; kreek/txw.py does the same with large-v3 (slower, for hard audio)."""
import json, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
f = sys.argv[1]; ss, d = (float(sys.argv[2]), sys.argv[3]) if len(sys.argv) > 3 else (0.0, '99999')
pcm = subprocess.run(['ffmpeg', '-v', 'error', '-ss', str(ss), '-t', d, '-i', f, '-ac', '1', '-ar', '16000', '-f', 's16le', '-'], capture_output=True).stdout
segs, _ = WhisperModel('small.en', device='cpu', compute_type='int8', cpu_threads=4).transcribe(np.frombuffer(pcm, np.int16).astype(np.float32) / 32768, word_timestamps=True)
W = []
for s in segs:
    W += [[round(ss + w.start, 2), round(ss + w.end, 2), w.word.strip()] for w in s.words]; print(f'[{ss + s.start:.1f}]{s.text}')
json.dump(W, open(f.rsplit('.', 1)[0] + '.words.json', 'w'))
