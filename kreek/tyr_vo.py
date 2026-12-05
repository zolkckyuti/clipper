"""Add a narrator voiceover to a prepped TrevClip (first used for the Tyr campaign, 2026-12-03).

Takes one ElevenLabs take (mp3) plus its word timings, splits it into lines at the [audio tags], places each line at a chosen
output time, ducks the game audio under the voice and writes the result back into public/kreek/v2/<name>_src.mp4. The first
run keeps the untouched game audio in .work/tyr/vo/<name>_game.wav so re-runs never stack voiceovers. Captions in the props
become the narration words (one word at a time), with spelling fixes applied (e.g. the script spells "Tier" so the voice says
the game name right, the captions show "Tyr").
Usage: python3 kreek/tyr_vo.py <name> <vo.mp3> <words.json [[text,a,b],...]> <t1,t2,...> [hl words] [punch words]
After it: python3 kreek/music_gain.py src/kreek/v2/<name>.json public/kreek/v2/<name>_src.mp4 public/tl/music/<track>.wav 15"""
import json, os, re, subprocess, sys

name, mp3, words_f, targets = sys.argv[1:5]
HL = sys.argv[5].split(',') if len(sys.argv) > 5 and sys.argv[5] else []
PUNCH = sys.argv[6].split(',') if len(sys.argv) > 6 and sys.argv[6] else []
FIX = {'tier': 'Tyr', 'tier.': 'Tyr.', 'tier,': 'Tyr,', 'tier?': 'Tyr?', 'ninety-three': '93'}
T = [float(x) for x in targets.split(',')]
W = json.load(open(words_f))
lines, cur = [], []
for t, a, b in W:
    if t.startswith('['):
        if cur: lines.append(cur); cur = []
        continue
    cur.append((t, a, b))
if cur: lines.append(cur)
assert len(lines) == len(T), f'{len(lines)} lines but {len(T)} target times'
props_f, src = (f'src/byb/ae/{name}.json', f'public/byb3/{name}_src.mp4') if os.path.exists(f'public/byb3/{name}_src.mp4') else (f'src/kreek/v2/{name}.json', f'public/kreek/v2/{name}_src.mp4')
P = json.load(open(props_f)); dur = P['dur']
game = f'.work/tyr/vo/{name}_game.wav'
if not os.path.exists(game):
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', src, '-vn', '-ac', '2', '-ar', '48000', game], check=True)
# place lines
words, parts, labels = [], [], []
for i, (ln, t) in enumerate(zip(lines, T)):
    a, b = ln[0][1] - 0.04, ln[-1][2] + 0.1
    end = t + (b - a)
    if i + 1 < len(T): assert end <= T[i + 1] + 0.01, f'line {i} ends {end:.2f} after next start {T[i + 1]}'
    assert end <= dur + 0.05, f'line {i} ends {end:.2f} after clip end {dur}'
    parts.append(f'[0:a]atrim={a:.3f}:{b:.3f},asetpts=PTS-STARTPTS,adelay={int(t * 1000)}|{int(t * 1000)}[l{i}]'); labels.append(f'[l{i}]')
    for w, wa, wb in ln:
        words.append({'t': FIX.get(w.lower(), w), 'a': round(t + wa - a, 3), 'b': round(t + wb - a, 3), 'seg': 'vo'})
vo = f'.work/tyr/vo/{name}_vo.wav'
fc = ';'.join(parts) + f";{''.join(labels)}amix=inputs={len(labels)}:normalize=0,apad=whole_dur={dur},atrim=0:{dur},loudnorm=I=-16:TP=-2:LRA=7,aresample=48000"
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', mp3, '-filter_complex', fc, '-ac', '2', vo], check=True)
# duck game under voice, mix, write back into the source
fc2 = '[1:a]asplit[v1][v2];[0:a][v1]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350[g];[g][v2]amix=inputs=2:normalize=0[m]'
tmp = src.replace('.mp4', '_vo.mp4')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', game, '-i', vo, '-i', src, '-filter_complex', fc2, '-map', '2:v', '-map', '[m]',
                '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-shortest', '-movflags', '+faststart', tmp], check=True)
os.replace(tmp, src)
norm = lambda s: re.sub(r"[^A-Za-z0-9*'$]", '', s).upper()
P['words'] = words; P['cap_word'] = True
if HL: P['hl'] = HL
if PUNCH: P.setdefault('vv', {})['punch'] = PUNCH
json.dump(P, open(props_f, 'w'), indent=1, ensure_ascii=False)
print(name, 'VO lines at', T, '| words', len(words), '|', ' '.join(w['t'] for w in words))
