"""Camera keyframes for PodClip from a shot list (multi-cam podcast -> 9:16), run after kreek/prep_ae.py.

cfg "pod" block:
  frames: {shot type: [cx, cy, zoom]}           framing of each camera angle in source px (zoom 1 = full source height)
  shots:  [[abs_t, type], ...]                  camera changes in episode time (from scene detection)
  punch:  [[abs_t, mult], ...]                  eased punch-in on a key word (zoom x mult) until the next cut
Every piece start and every shot change becomes a 'cut' keyframe; a jump cut inside one camera angle alternates the zoom
(x1.12) so the jump reads as a deliberate punch, the way editors hide it. Writes props["cam"].
Usage: python3 kreek/pod_cam.py kreek/clips/<name>.ae.json"""
import json, sys

CFG = json.load(open(sys.argv[1])); NAME = CFG['name']; OFF = CFG.get('offset', 0.0)
props_f = f'src/byb/ae/{NAME}.json'; P = json.load(open(props_f))
POD = CFG['pod']; FR = POD['frames']; SH = sorted(POD['shots'])
def shot_at(t):  # abs time -> (shot type, cx override or None); a shot entry may carry its own cx: [abs_t, type, cx]
    cur = (SH[0][1], SH[0][2] if len(SH[0]) > 2 else None)
    for sh in SH:
        if sh[0] <= t + 1e-3: cur = (sh[1], sh[2] if len(sh) > 2 else None)
    return cur
cam, prev_type, alt = [], None, False
for pc in P['pieces']:
    if pc['kind'] == 'freeze': continue
    a_src, b_src = pc['src'][0] + OFF, pc['src'][1] + OFF
    changes = [a_src] + [sh[0] for sh in SH if a_src < sh[0] < b_src]
    for i, t in enumerate(changes):
        ty, cxo = shot_at(t); cx, cy, z = FR[ty]; cx = cxo if cxo is not None else cx
        if i == 0 and ty == prev_type: alt = not alt
        elif i > 0 or ty != prev_type: alt = False
        out_t = pc['a'] + (t - a_src)
        cam.append([round(out_t, 3), cx, cy, round(z * (1.12 if alt else 1.0), 3), 'cut'])
        prev_type = ty
    for t, mult in POD.get('punch', []):
        if a_src <= t < b_src:
            out_t = pc['a'] + (t - a_src)
            base = [k for k in cam if k[0] <= out_t + 1e-3][-1]
            cam.append([round(out_t, 3), base[1], base[2], round(base[3] * mult, 3), 'punch'])
cam.sort(key=lambda k: k[0])
def to_out(t):  # episode time -> output time (None if not in a clip piece)
    for pc in P['pieces']:
        if pc['kind'] != 'freeze' and pc['src'][0] + OFF <= t < pc['src'][1] + OFF: return round(pc['a'] + t - pc['src'][0] - OFF, 3)
P['notes'] = [[to_out(a), to_out(a) + d, txt] for a, d, txt in POD.get('notes', []) if to_out(a) is not None]   # [abs start, duration, text]
P['flash'] = [[to_out(t), c] for t, c in POD.get('flash', []) if to_out(t) is not None]
P['cam'] = cam
json.dump(P, open(props_f, 'w'), indent=1, ensure_ascii=False)
for k in cam: print(k)
print('notes', P['notes'], 'flash', P['flash'])
