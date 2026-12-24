"""Does a voice take say the script? python3 stick/check_take.py <part number> <take.mp3> ... (text: full.txt next to the first take)
Prints length and every difference; writes <take>.words.json with [word, start, end] for the script words (local speech recognition)."""
import difflib, json, re, subprocess, sys
import numpy as np
from faster_whisper import WhisperModel
M = WhisperModel('small.en', compute_type='int8', cpu_threads=2, local_files_only=True); norm = lambda w: re.sub(r"[^a-z0-9']", '', w.lower().replace('’', "'"))
parts = {p.split('.')[0]: p.split('\n', 1)[1].split() for p in open(sys.argv[2].rsplit('/', 1)[0] + '/full.txt').read().split('# ')[1:]}
for n, f in zip(sys.argv[1::2], sys.argv[2::2]):
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', f, '-ac', '1', '-ar', '16000', '-f', 'f32le', '-'], capture_output=True, check=True).stdout, np.float32)
    seg, _ = M.transcribe(a, word_timestamps=True, condition_on_previous_text=False); h = [(w.word.strip(), float(w.start), float(w.end)) for s in seg for w in s.words]
    t = [w for w in parts[n] if norm(w)]; A, B = [norm(w) for w in t], [norm(w[0]) for w in h]; out = [None] * len(t); print(f'part {n}: {len(a) / 16000:.1f} s, {len(t)} words')
    for op, i0, i1, j0, j1 in difflib.SequenceMatcher(None, A, B, autojunk=False).get_opcodes():
        if op == 'equal':
            for k in range(i1 - i0): out[i0 + k] = [t[i0 + k], round(h[j0 + k][1], 2), round(h[j0 + k][2], 2)]
        else: print('   script:', ' '.join(t[i0:i1]) or '-', '| heard:', ' '.join(w[0] for w in h[j0:j1]) or '-', '| at', round(h[min(j0, len(h) - 1)][1], 1))
        if op == 'replace' or op == 'delete':  # share the heard stretch between the words
            s = h[j0][1] if j1 > j0 else (h[j0 - 1][2] if j0 else 0); e = h[j1 - 1][2] if j1 > j0 else s + 0.1 * (i1 - i0)
            for k in range(i0, i1): out[k] = [t[k], round(s + (e - s) * (k - i0) / (i1 - i0), 2), round(s + (e - s) * (k + 1 - i0) / (i1 - i0), 2)]
    json.dump(out, open(f.rsplit('.', 1)[0] + '.words.json', 'w'))
