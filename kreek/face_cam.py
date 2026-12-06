"""Square-panel camera from faces, for multi-cam podcast footage (run after kreek/prep_ae.py, before kreek/bar_build.py).

Scene-detects the prepped source (public/byb3/<name>_src.mp4), finds the largest face in each shot (OpenCV Haar
cascade on 3 frames) and frames it for the 1080x1080 panel: face centred horizontally, eyes in the upper third,
zoom so the face is about 30 % of the panel height (clamped 1.0-1.8). Shots longer than 2.2 s get an eased punch-in
(x1.12) half-way so no framing holds more than ~2.5 s (retention playbook). Writes props["cam"] in src/byb/ae/<name>.json;
the cfg "bar.cam" still overrides it.
Usage: python3 kreek/face_cam.py kreek/clips/<name>.ae.json [face_frac=0.30]"""
import json, subprocess, sys
import cv2, numpy as np

CFG = json.load(open(sys.argv[1])); NAME = CFG['name']; FRAC = float(sys.argv[2]) if len(sys.argv) > 2 else 0.30
props_f = f'src/byb/ae/{NAME}.json'; P = json.load(open(props_f)); SW, SH = P['src_wh']; dur = P['dur']
src = f'public/byb3/{NAME}_src.mp4'
r = subprocess.run(['ffmpeg', '-v', 'info', '-i', src, '-vf', "select='gt(scene,0.3)',showinfo", '-an', '-f', 'null', '-'], capture_output=True, text=True).stderr
cuts = [0.0] + [float(l.split('pts_time:')[1].split()[0]) for l in r.splitlines() if 'pts_time:' in l]
cuts = sorted(set([c for i, c in enumerate(cuts) if i == 0 or c - cuts[i - 1] > 0.3] + [p['a'] for p in P['pieces']]))
det = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS); cam = []; prev = None
for i, a in enumerate(cuts):
    b = cuts[i + 1] if i + 1 < len(cuts) else dur
    if b - a < 0.05: continue
    faces = []
    for k in (0.25, 0.5, 0.75):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int((a + (b - a) * k) * fps)); ok, fr = cap.read()
        if not ok: continue
        sc = 960 / fr.shape[1]; g = cv2.cvtColor(cv2.resize(fr, None, fx=sc, fy=sc), cv2.COLOR_BGR2GRAY)
        f = det.detectMultiScale(g, 1.1, 6, minSize=(40, 40))
        if len(f): x, y, w, h = max(f, key=lambda q: q[2] * q[3]); faces.append((x / sc, y / sc, w / sc, h / sc))
    if faces:
        x, y, w, h = np.median(np.array(faces), axis=0)
        side = min(SH, max(h / FRAC, SH / 1.8)); z = round(SH / side, 3)       # square side in source px; zoom 1 = full height
        cx = round(x + w / 2); cy = round(y + h / 2 + side * 0.17)              # face centre sits ~17 % above the panel centre
    else:
        (cx, cy, z) = prev if prev else (SW // 2, SH // 2, 1.0)
    prev = (cx, cy, z); cam.append([round(a, 3), cx, cy, z, 'cut'])
    if b - a > 2.2: cam.append([round(a + (b - a) / 2, 3), cx, cy, round(z * 1.12, 3), 'punch'])
    print(f'{a:6.2f}-{b:6.2f} face {"yes" if faces else "no "} cx {cx} cy {cy} z {z}')
P['cam'] = cam; json.dump(P, open(props_f, 'w'), indent=1, ensure_ascii=False)
