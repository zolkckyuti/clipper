"""Pull finished ElevenLabs takes out of a saved creative_get_flow_run_status result: python3 stick/el_fetch.py <result.txt> <out folder>
Matches each take to its part of full.txt by its first words; writes pNN.mp3 and pNN.words.json ([[word, start, end]])."""
import json, subprocess, sys
r = json.JSONDecoder().raw_decode(open(sys.argv[1]).read())[0]; out = sys.argv[2]
parts = {' '.join(p.split('\n', 1)[1].split())[:40]: int(p.split('.')[0]) for p in open(out + '/full.txt').read().split('# ')[1:]}
for m in r.get('media', []):
    n = parts[m['prompt'][:40]]; f = f'{out}/p{n:02d}'
    if 'words' not in m: print(n, 'no word times yet'); continue
    subprocess.run(['curl', '-sS', '-f', '-o', f + '.mp3', m['url']], check=True); json.dump([[w['text'], w['start'], w['end']] for w in m['words']], open(f + '.words.json', 'w')); print(n, m['duration_secs'], 's', len(m['words']), 'words')
print({k: v for k, v in r['status_counts'].items() if v}, [g.get('error_message') for g in r['generations'] if g['status'] != 'completed'])
