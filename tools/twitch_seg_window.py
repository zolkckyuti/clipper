#!/usr/bin/env python3
"""Download a time window of a Twitch VOD from its HLS playlist, for TS or fMP4 playlists alike.

Uses the real #EXTINF durations (the first segment is often longer than the rest, so i * target-duration drifts),
fetches only the segments covering [start, end], concatenates them and trims with -c copy.
Usage: python3 tools/twitch_seg_window.py <vod_id> <format: Audio_Only|1080p60|720p60|...> <start_s> <end_s> <out.mp4>
"""
import os, re, subprocess, sys, tempfile
from concurrent.futures import ThreadPoolExecutor
import urllib.request

vod, fmt, a, b, out = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4]), sys.argv[5]
url = subprocess.run(['yt-dlp', '-g', '-f', fmt, f'https://www.twitch.tv/videos/{vod}'], capture_output=True, text=True, check=True).stdout.strip()
base = url.rsplit('/', 1)[0]
pl = urllib.request.urlopen(url).read().decode()
init = re.search(r'#EXT-X-MAP:URI="([^"]+)"', pl)
segs, t, dur = [], 0.0, None
for line in pl.splitlines():
    if line.startswith('#EXTINF:'): dur = float(line[8:].split(',')[0])
    elif line and not line.startswith('#') and dur is not None:
        segs.append((t, t + dur, line)); t += dur; dur = None
pick = [s for s in segs if s[1] > a and s[0] < b]
if not pick: sys.exit(f'no segments cover {a}-{b} (VOD has {t:.0f} s)')

def get(name, path):
    for _ in range(5):
        try:
            urllib.request.urlretrieve(f'{base}/{name}', path)
            if os.path.getsize(path) > 0: return
        except Exception: pass
    raise RuntimeError(f'failed to fetch {name}')

with tempfile.TemporaryDirectory() as tmp:
    names = ([init.group(1)] if init else []) + [p[2] for p in pick]
    paths = [os.path.join(tmp, f'{i:05d}') for i in range(len(names))]
    with ThreadPoolExecutor(8) as ex: list(ex.map(get, names, paths))
    ext = 'mp4' if init else 'ts'
    cat = os.path.join(tmp, f'cat.{ext}')
    with open(cat, 'wb') as f:
        for p in paths: f.write(open(p, 'rb').read())
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a - pick[0][0]:.3f}', '-i', cat, '-t', f'{b - a:.3f}', '-c', 'copy',
                    '-avoid_negative_ts', 'make_zero', out], check=True)
print(out, subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip())
