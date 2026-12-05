"""Shot list + square-crop camera for a prepped Bar-style source (public/byb3/<name>_src.mp4).

Finds the cuts (ffmpeg scene score) and, per shot, whether it is a pillarboxed vertical insert (a phone clip placed in the
middle of a 16:9 frame over blurred or flat side columns). Inserts get the zoom that fills the 1080x1080 panel with the
insert only, so the blurred columns never show. Prints a cam list for the cfg "bar.cam" (output time) and the shot table.
Usage: python3 kreek/bar_shots.py <name> [scene_threshold=0.3]"""
import json, subprocess, sys
import numpy as np, cv2

name = sys.argv[1]; thr = float(sys.argv[2]) if len(sys.argv) > 2 else 0.3
src = f'public/byb3/{name}_src.mp4'
P = json.load(open(f'src/byb/ae/{name}.json')); SW, SH = P['src_wh']; dur = P['dur']
r = subprocess.run(['ffmpeg', '-v', 'info', '-i', src, '-vf', f"select='gt(scene,{thr})',showinfo", '-an', '-f', 'null', '-'],
                   capture_output=True, text=True).stderr
cuts = [0.0] + [float(l.split('pts_time:')[1].split()[0]) for l in r.splitlines() if 'pts_time:' in l]
cuts = [c for i, c in enumerate(cuts) if i == 0 or c - cuts[i - 1] > 0.25]
cap = cv2.VideoCapture(src); fps = cap.get(cv2.CAP_PROP_FPS)
cam = []
for i, a in enumerate(cuts):
    b = cuts[i + 1] if i + 1 < len(cuts) else dur
    cap.set(cv2.CAP_PROP_POS_FRAMES, int((a + b) / 2 * fps)); ok, fr = cap.read()
    if not ok: continue
    g = cv2.cvtColor(fr, cv2.COLOR_BGR2GRAY).astype(np.float32)
    lap = np.abs(cv2.Laplacian(g, cv2.CV_32F))
    col = lap.mean(0)                                   # sharpness per column: inserts are sharp in the middle only
    k = np.convolve(col, np.ones(15) / 15, 'same'); mid = k[SW // 2 - 100:SW // 2 + 100].mean()
    sharp = np.where(k > 0.35 * mid)[0]
    x0, x1 = (sharp.min(), sharp.max()) if len(sharp) else (0, SW)
    side = (k[:SW // 6].mean() + k[-SW // 6:].mean()) / 2
    insert = side < 0.25 * mid and (x1 - x0) < 0.7 * SW
    if insert:
        w = x1 - x0; z = round(max(1.0, min(2.0, SH / w * 1.03)), 3); cx = round((x0 + x1) / 2)
    else:
        z = 1.0; cx = SW // 2
    cam.append([round(a, 3), cx, SH // 2, z, 'cut'])
    print(f'{a:6.2f}-{b:6.2f}  {"INSERT" if insert else "full  "} x {x0}-{x1}  cx {cx} z {z}')
print(json.dumps(cam))
