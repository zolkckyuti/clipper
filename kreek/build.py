"""One command per KreekV2 clip: runs the whole chain so a session doesn't type 8 commands + hand-edit KreekV2.tsx.
  1. snap_segs.py   cuts snapped to real speech + per-segment re-transcription -> .work/kreek/<name>.words.json
  2. finish_cuts.py segment ends moved into real pauses (never cut mid-sentence)
  3. beats.py       pop-ups / freeze / chip / drop re-anchored to words (only if kreek/clips/<name>.beats.json exists)
  4. prep_v2.py     cut + join source (swears muted) -> public/kreek/v2/<name>_src.mp4, props -> src/kreek/v2/<name>.json
  5. music_gain.py  music 15 dB under speech (only if the cfg's v2.music_src exists under public/)
  6. register       adds the import + KREEK_V2 entry to src/kreek/KreekV2.tsx if missing
  7. render         kreek/render_1080.sh <comp id>  (only with --render)
  8. check sheet    6-frame contact sheet renders/check_<comp id>.jpg to eyeball the render (only with --render)
Usage: python3 kreek/build.py <name> --src <clip.mp4> [--render] [--no-snap] [--words <words.json>] [--dry-run]
  --no-snap  skip snap_segs (e.g. cold-open hooks whose window overlaps a story segment -> duplicate words); needs --words
  --dry-run  print every step without running anything
Comp id = name with '_' -> '-' (bo11_muscle -> KreekV2-bo11-muscle, render file renders/gta6_bo11-muscle_1080p60.mp4)."""
import argparse, json, os, re, subprocess, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
os.chdir(ROOT)
ap = argparse.ArgumentParser()
ap.add_argument('name'); ap.add_argument('--src', required=True); ap.add_argument('--words')
ap.add_argument('--render', action='store_true'); ap.add_argument('--no-snap', action='store_true'); ap.add_argument('--dry-run', action='store_true')
A = ap.parse_args()
N = A.name; COMP = N.replace('_', '-')
CFG = f'kreek/clips/{N}.cfg.json'; BEATS = f'kreek/clips/{N}.beats.json'
WORDS = A.words or f'.work/kreek/{N}.words.json'
PROPS = f'src/kreek/v2/{N}.json'; PSRC = f'public/kreek/v2/{N}_src.mp4'
TSX = 'src/kreek/KreekV2.tsx'
for f in (CFG, A.src):
    if not os.path.exists(f): sys.exit(f'missing {f}')
if A.no_snap and not os.path.exists(WORDS): sys.exit(f'--no-snap needs an existing words file ({WORDS})')
os.makedirs('.work/kreek', exist_ok=True)

def run(step, cmd):
    print(f'\n== {step}: {" ".join(cmd)}', flush=True)
    if A.dry_run: return
    if subprocess.run(cmd).returncode: sys.exit(f'FAILED at {step}')

def register():
    s = open(TSX).read()
    imp = f"import {N} from './v2/{N}.json';"
    m = re.search(r'(export const KREEK_V2: Record<string, P> = \{)([^}]*)(\})', s)
    if not m: sys.exit('KREEK_V2 record not found in ' + TSX)
    keys = [k.strip() for k in m.group(2).split(',')]
    if imp in s and N in keys: print(f'\n== register: {N} already in {TSX}'); return
    print(f'\n== register: adding {N} to {TSX}')
    if A.dry_run: return
    if imp not in s:
        last = list(re.finditer(r"^import \w+ from '\./v2/[\w-]+\.json';\n", s, re.M))[-1]
        s = s[:last.end()] + imp + '\n' + s[last.end():]
        m = re.search(r'(export const KREEK_V2: Record<string, P> = \{)([^}]*)(\})', s)
    if N not in keys:
        s = s[:m.end(2)] + f', {N}' + s[m.end(2):]
    open(TSX, 'w').write(s)

py = sys.executable
if not A.no_snap: run('snap', [py, 'kreek/snap_segs.py', A.src, CFG, WORDS])
run('finish_cuts', [py, 'kreek/finish_cuts.py', A.src, CFG])
if os.path.exists(BEATS): run('beats', [py, 'kreek/beats.py', CFG, WORDS, BEATS])
else: print(f'\n== beats: no {BEATS}, keeping the cfg v2 times as they are')
run('prep', [py, 'kreek/prep_v2.py', A.src, WORDS, CFG])
music = json.load(open(CFG)).get('v2', {}).get('music_src')
if music and os.path.exists(f'public/{music}'): run('music_gain', [py, 'kreek/music_gain.py', PROPS, PSRC, f'public/{music}'])
else: print(f'\n== music_gain: skipped (music_src {music!r} not found under public/)')
register()
if A.render:
    run('render', ['bash', 'kreek/render_1080.sh', COMP])
    out = f'renders/gta6_{COMP}_1080p60.mp4'
    run('check sheet', ['bash', '-c', f'd=$(ffprobe -v error -show_entries format=duration -of csv=p=0 {out}); '
                       f'ffmpeg -v error -y -i {out} -vf "fps=6/$d,scale=270:-1,tile=6x1" -frames:v 1 renders/check_{COMP}.jpg && echo renders/check_{COMP}.jpg'])
print(f'\nDONE {N}' + ('' if A.render else f'  (render: python3 kreek/build.py {N} --src {A.src} --render, or kreek/render_1080.sh {COMP})'))
