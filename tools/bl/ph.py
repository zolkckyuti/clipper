"""Fetch CC0 assets from Poly Haven into footage/ph (not in git).  python3 tools/bl/ph.py m:electric_stove t:floor_tiles_06 h:qwantani_night_puresky [--res 2k]"""
import json, sys, urllib.request, concurrent.futures as cf
from pathlib import Path
R = Path(__file__).resolve().parents[2] / 'footage/ph'
res = sys.argv[sys.argv.index('--res') + 1] if '--res' in sys.argv else '2k'
def get(u): return urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'generic-client'}), timeout=60).read()
def save(u, p):
    if not p.exists(): p.parent.mkdir(parents=True, exist_ok=True); p.write_bytes(get(u))
def one(a):
    k, n = a.split(':'); f = json.loads(get(f'https://api.polyhaven.com/files/{n}')); d = R / n; jobs = []
    if k == 'm': g = f['gltf'].get(res) or f['gltf']['1k']; g = g['gltf']; jobs = [(g['url'], d / f'{n}.gltf')] + [(v['url'], d / p) for p, v in g.get('include', {}).items()]
    elif k == 't': jobs = [(f[m][res]['jpg']['url'], d / f'{o}.jpg') for m, o in (('Diffuse', 'col'), ('Rough', 'rough'), ('nor_gl', 'nor'), ('AO', 'ao')) if m in f]
    else: jobs = [(f['hdri'][res]['hdr']['url'], d / f'{n}.hdr')]
    for j in jobs: save(*j)
    return f'{a} {len(jobs)} files'
def safe(a):
    try: return one(a)
    except Exception as e: return f'{a} FAILED {e!r}'
if __name__ == '__main__':
    with cf.ThreadPoolExecutor(8) as ex: print('\n'.join(ex.map(safe, [a for a in sys.argv[1:] if ':' in a])))
