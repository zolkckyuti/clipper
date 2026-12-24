"""Finished ElevenLabs takes -> voice files, read from this session's own saved tool results: python3 stick/el_grab.py <transcript.jsonl> <voice folder>
Matches each take to its part of <voice folder>/full.txt by its first words; writes pNN.mp3 and, when the result has word times, pNN.words.json; run check_take.py after it. Skips parts that exist."""
import json, os, subprocess, sys
out = sys.argv[2]; parts = {' '.join(p.split('\n', 1)[1].split()): int(p.split('.')[0]) for p in open(out + '/full.txt').read().split('# ')[1:]}
def strings(o):
    if isinstance(o, str): yield o
    elif isinstance(o, dict): yield from (s for v in o.values() for s in strings(v))
    elif isinstance(o, list): yield from (s for v in o for s in strings(v))
seen = {}
for line in open(sys.argv[1]):
    if '"media' not in line and 'media\\"' not in line: continue
    for s in strings(json.loads(line)):
        if '"media":[{' in s and s.lstrip().startswith('{'):
            try: r = json.JSONDecoder().raw_decode(s.lstrip())[0]
            except ValueError: continue
            for m in r.get('media', []):
                n = parts.get(' '.join(m.get('prompt', '').split()))
                if n and (m.get('words') or n not in seen): seen[n] = m
for n, m in sorted(seen.items()):
    f = f'{out}/p{n:02d}'
    if os.path.exists(f + '.mp3'): continue
    subprocess.run(['curl', '-sS', '-f', '-o', f + '.mp3', m['url']], check=True); W = m.get('words') or []; json.dump([[w['text'], w['start'], w['end']] for w in W], open(f + '.words.json', 'w'))
    t = next(k for k, v in parts.items() if v == n).split(); print(n, m['duration_secs'], 's', len(W), 'words, script', len(t), 'SAME' if t == [w['text'] for w in W] else 'WORDS DIFFER')
