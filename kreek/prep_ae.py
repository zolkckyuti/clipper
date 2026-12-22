"""Prep for the AE-style full 9:16 template (src/byb/AEClip.tsx, user 2026-12-04: "new editing style… full 9:16… Adobe After
Effects… highest quality, non slop").

All time remapping is baked into one linear source so the template only animates the camera and graphics:
  pieces: ["clip", src_a, src_b]                 normal speed, hosts' real audio
          ["slow", src_a, src_b, rate]           speed ramp (rate < 1), audio muted (sfx carry it)
          ["freeze", src_t, hold_s]              freeze frame held hold_s seconds, silent
Words (source time, [[a, b, text], ...]) are mapped to output time; words outside clip pieces are dropped.
Writes public/byb3/<name>_src.mp4 (60 fps CFR, warm grade) and src/byb/ae/<name>.json (props), and prints the
output-time table so camera / spotlight / price keyframes can be authored in output time in the cfg "ae" block.
Usage: python3 kreek/prep_ae.py kreek/clips/<name>.ae.json"""
import json, os, subprocess, sys

CFG = json.load(open(sys.argv[1])); NAME = CFG['name']; SRC = CFG['src']
OFF = CFG.get('offset', 0.0)   # source file starts at this absolute time (e.g. an HLS window of a long episode): pieces/words stay in episode time
W = []
for f in CFG.get('words', []): W += json.load(open(f))
FIX = CFG.get('fix', {})
WARM = 'colorbalance=rs=0.06:gs=0.01:bs=-0.06:rm=0.04:bm=-0.04:rh=0.03:bh=-0.03,eq=saturation=1.05:contrast=1.03'
# cfg "grade": a pack CC from tools/xs/grades.py (poori_cc1 / poori_cc2 / vipfx_cc1 / vipfx_cc2 / se_cc1-3 / deagzzz, copied unchanged
# from the me-editing repo) or a raw ffmpeg chain; the warm trim stays on top so re-posts never match the source exactly
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools', 'xs'))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from grades import GRADES
# The .ffx packs are paid and gitignored (footage/packs/aepack, from the user's presets_used.zip). When they are missing in a
# fresh container, cfg "cc_fallback" names an in-repo grades.py chain to use instead of ae_cc (re-render once the zip is back).
_FFX = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'footage', 'packs', 'aepack')
if CFG.get('ae_cc') and not os.path.exists(os.path.join(_FFX, CFG['ae_cc'][0] + '.ffx')):
    if not CFG.get('cc_fallback'): sys.exit(f"{CFG['ae_cc'][0]}.ffx missing (footage/packs/aepack): upload presets_used.zip or set cfg cc_fallback")
    print(f"WARN {CFG['ae_cc'][0]}.ffx missing: grading with grades.py {CFG['cc_fallback']} instead"); CFG['grade'] = CFG['cc_fallback']; CFG['ae_cc'] = None
if CFG.get('grade'): WARM = GRADES.get(CFG['grade'], CFG['grade']) + ',' + WARM
# user rule 2026-12-06 "let speaker finish speaking before cutting": snap piece ends/starts off words, stop on mid-sentence cuts
import cut_lint
_W = [[a - OFF, b - OFF, t] for a, b, t in cut_lint.load_words(CFG)]
_P = [[p[0], p[1] - OFF, p[2] - OFF] + list(p[3:]) if p[0] != 'freeze' else p for p in CFG['pieces']]
_S = cut_lint.snap(_P, _W); _errs, _warns = cut_lint.lint(_S, _W, [x - OFF for x in CFG.get('cut_ok', [])])
for w in _warns: print('cut WARN ', w)
if _errs: sys.exit('cut rule (let the speaker finish): ' + '; '.join(_errs) + ' | end on the sentence end or list the boundary in cfg "cut_ok"')
CFG['pieces'] = [[p[0], p[1] + OFF, p[2] + OFF] + list(p[3:]) if p[0] != 'freeze' else p for p in _S]
FPS = int(CFG.get('fps', 60))   # "fps": 30 for 30 fps podcast sources: half the frames to grade, the template still renders at 60
crop = CFG.get('crop')  # optional fixed source crop [w, h, x, y] (e.g. one camera of a multi-cam layout)
vf_crop = f'crop={crop[0]}:{crop[1]}:{crop[2]}:{crop[3]},' if crop else ''
if CFG.get('scale'): vf_crop += f"scale={CFG['scale'][0]}:{CFG['scale'][1]}:flags=lanczos,"
if CFG.get('sharpen'): vf_crop += 'unsharp=5:5:0.7:5:5:0.0,'   # 1080p sources upscaled for 9:16 crops: a little luma sharpening   # e.g. 4K podcast -> 2880x1620 (sharp 9:16 crops, lighter to decode)
# Colour matrix (2026-12-22): ffmpeg's automatic RGB conversions use bt601, Chrome reads HD video as bt709. Bt709 footage used to come
# out shifted (red +12/+17, green -15/-22). Every piece is converted to bt601 for the filters, and the finished file back to tagged bt709.
def csp(src):
    w, h, m = (subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=width,height,color_space', '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip().split(',') + [''])[:3]
    m = {'bt709': 'bt709', 'bt470bg': 'bt601', 'smpte170m': 'bt601', 'bt2020nc': 'bt2020'}.get(m, 'bt709' if min(int(w), int(h)) >= 700 else 'bt601')
    return f'scale=in_color_matrix={m}:out_color_matrix=bt601,'
TO709 = ['-vf', 'scale=in_color_matrix=bt601:out_color_matrix=bt709:out_range=tv,format=yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', '-color_range', 'tv']
os.makedirs('public/byb3', exist_ok=True); os.makedirs('src/byb/ae', exist_ok=True); os.makedirs('.work/byb3/parts', exist_ok=True)
parts, words, table, cuts, o = [], [], [], [], 0.0
prev_end = None
for i, p in enumerate(CFG['pieces']):
    kind = p[0]; f = f'.work/byb3/parts/{NAME}_{i}.mkv'
    if kind == 'freeze':
        t, hold = p[1] - OFF, p[2]
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{t:.3f}', '-i', SRC, '-frames:v', '1', '-vf', f'{csp(SRC)}{vf_crop}scale=trunc(iw/2)*2:trunc(ih/2)*2', '.work/byb3/parts/fz.png'], check=True)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-loop', '1', '-t', f'{hold:.3f}', '-i', '.work/byb3/parts/fz.png', '-f', 'lavfi', '-t', f'{hold:.3f}', '-i', 'anullsrc=r=48000:cl=stereo',
                        '-vf', f'fps={FPS},{WARM}', '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', '-shortest', f], check=True)
        table.append({'kind': 'freeze', 'a': round(o, 3), 'b': round(o + hold, 3), 'src': t}); o += hold; prev_end = t
        parts.append(f"file '{os.path.abspath(f)}'"); continue
    psrc = p[-1].get('src', SRC) if isinstance(p[-1], dict) else SRC   # a piece may name its own source: ["clip", a, b, {"src": path}]
    a, b = p[1] - OFF, p[2] - OFF; rate = p[3] if kind == 'slow' else 1.0
    if prev_end is not None and (abs(a - prev_end) > 0.05 or psrc != SRC): cuts.append(round(o, 3))
    d = (b - a) / rate
    vf = f'{csp(psrc)}{vf_crop}setpts=PTS/{rate},fps={FPS},scale=trunc(iw/2)*2:trunc(ih/2)*2,{WARM}'
    if kind == 'slow':
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', psrc, '-f', 'lavfi', '-i', 'anullsrc=r=48000:cl=stereo', '-vf', vf, '-map', '0:v', '-map', '1:a',
                        '-t', f'{d:.3f}', '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', f], check=True)
    else:
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.3f}', '-to', f'{b:.3f}', '-i', psrc, '-vf', vf + ',scale=1920:1080:force_original_aspect_ratio=decrease,pad=1920:1080:(ow-iw)/2:(oh-ih)/2' if psrc != SRC else vf, '-af', 'aresample=48000', '-ac', '2',
                        '-c:v', 'libx264', '-preset', 'fast', '-crf', '14', '-pix_fmt', 'yuv420p', '-c:a', 'pcm_s16le', f], check=True)
        for wa, wb, t in [(x - OFF, y - OFF, z) for x, y, z in W]:
            if a - 0.05 <= wa < b - 0.05:
                words.append({'t': FIX.get(t.lower().strip(',.!?'), t), 'a': round(o + max(0, wa - a), 3), 'b': round(o + min(b, wb) - a, 3)})
    table.append({'kind': kind, 'a': round(o, 3), 'b': round(o + d, 3), 'src': [a, b]}); o += d; prev_end = b
    parts.append(f"file '{os.path.abspath(f)}'")
# phrase merges (e.g. Whisper's "man is the station" -> "manifestation"): [[phrase, replacement], ...]
for phrase, rep in CFG.get('merge', []):
    n = len(phrase.split()); key = [x.lower() for x in phrase.split()]
    i = 0
    while i + n <= len(words):
        if [w['t'].lower().strip(',.!?') for w in words[i:i + n]] == key:
            words[i:i + n] = [{'t': rep, 'a': words[i]['a'], 'b': words[i + n - 1]['b']}]
        i += 1
open('.work/byb3/parts/list.txt', 'w').write('\n'.join(parts) + '\n')
out = f'public/byb3/{NAME}_src.mp4'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', '.work/byb3/parts/list.txt', *([] if CFG.get('ae_cc') else TO709), '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p',
                '-r', str(FPS), '-g', '30', '-c:a', 'aac', '-b:a', '256k', '-movflags', '+faststart', out], check=True)
if CFG.get('ae_cc'):   # cfg "ae_cc": [GOLD_CC|PERFECT_CC|QUALITY_CC, mix]: the .ffx pack CC model (tools/xs/ae_cc.py) over the whole baked source
    import shutil
    tmp = out.replace('.mp4', '_ungraded.mp4'); shutil.move(out, tmp); gv = tmp.replace('.mp4', '_v.mp4')
    dd = float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', tmp], capture_output=True, text=True).stdout)
    # the CC graph keeps only ~2 cores busy, so grade two halves at once (cut on a frame boundary) and join them
    cc = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'tools', 'xs', 'ae_cc.py'); half = round(dd / 2 * FPS) / FPS
    first = [sys.executable, cc, 'clip', '--mix', str(CFG['ae_cc'][1]), tmp]
    subprocess.run(first + ['0', f'{1 / FPS:.4f}', gv, CFG['ae_cc'][0]], check=True)   # warm the shared mask/LUT cache before running in parallel
    halves = [(0.0, half, gv.replace('.mp4', '_a.mp4')), (half, dd - half, gv.replace('.mp4', '_b.mp4'))]
    cmds = [first + [f'{a:.4f}', f'{d:.4f}', o_, CFG['ae_cc'][0]] for a, d, o_ in halves]
    # each half needs about 3 GB: run them together only with 8 GB free (never next to a Remotion render), else one by one
    free = int(next(l for l in open('/proc/meminfo') if l.startswith('MemAvailable')).split()[1]) / 1e6
    if free >= 8: rc = [q.wait() for q in [subprocess.Popen(c) for c in cmds]]
    else: rc = [subprocess.run(c).returncode for c in cmds]
    if any(rc): sys.exit('ae_cc grade failed')
    open(gv + '.txt', 'w').write(''.join(f"file '{os.path.abspath(o_)}'\n" for _, _, o_ in halves))
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', gv + '.txt', '-c', 'copy', gv], check=True)
    for _, _, o_ in halves: os.remove(o_)
    os.remove(gv + '.txt')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', gv, '-i', tmp, '-map', '0:v', '-map', '1:a', *TO709, '-c:v', 'libx264', '-preset', 'medium', '-crf', '15', '-pix_fmt', 'yuv420p',
                    '-r', str(FPS), '-g', '30', '-c:a', 'copy', '-movflags', '+faststart', out], check=True)
    os.remove(tmp); os.remove(gv)
wh = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'stream=width,height', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip().split(',')
props = {'name': NAME, 'dur': round(o, 3), 'src_wh': [int(wh[0]), int(wh[1])], 'cuts': cuts, 'pieces': table, 'words': words, 'hl': CFG.get('hl', []), **CFG.get('ae', {})}
json.dump(props, open(f'src/byb/ae/{NAME}.json', 'w'), indent=1, ensure_ascii=False)
for r in table: print(f"{r['kind']:6} out {r['a']:6.2f}-{r['b']:6.2f}  src {r['src']}")
print('cuts', cuts, '| dur', round(o, 2), '| words:', ' '.join(f"{w['t']}@{w['a']:.2f}" for w in words))
