"""Download one time window of a Frame.io HLS asset (fMP4 segments) without ffmpeg's HLS seeking.

ffmpeg -ss on these HLS streams gives broken NAL units, so this fetches the variant's init.mp4 plus only the N.m4s segments
that cover [t0, t1], for video and audio, concatenates them, and muxes with -copyts. The output keeps episode timestamps:
pass its start_time as the prep cfg "offset".
Usage: python3 tools/hls_window.py <main.m3u8 url> <t0> <t1> <out.mp4> [video variant substring, default 2160]"""
import os, re, subprocess, sys, tempfile, urllib.parse, urllib.request

master, t0, t1, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
want = sys.argv[5] if len(sys.argv) > 5 else '2160'
get = lambda u: urllib.request.urlopen(urllib.request.Request(u, headers={'User-Agent': 'curl/8.5.0'}), timeout=120).read()   # frame.io 403s Python's default agent
base = master.rsplit('/', 1)[0] + '/'
M = get(master).decode()
uris = re.findall(r'^(?!#)(\S+\.m3u8)', M, re.M) + re.findall(r'URI="([^"]+\.m3u8)"', M)
vid = next(u for u in uris if want in u); aud = next(u for u in uris if 'aud' in u or 'aac' in u)


def grab(rel, tag, wd):
    pu = urllib.parse.urljoin(base, rel); pl = get(pu).decode(); pb = pu.rsplit('/', 1)[0] + '/'
    init = re.search(r'#EXT-X-MAP:URI="([^"]+)"', pl).group(1)
    segs, t, start = [], 0.0, None
    for d, u in re.findall(r'#EXTINF:([\d.]+),\s*\n(\S+)', pl):
        d = float(d)
        if t + d > t0 and t < t1:
            segs.append(u); start = t if start is None else start
        t += d
    f = os.path.join(wd, tag + '.mp4')
    with open(f, 'wb') as o:
        o.write(get(urllib.parse.urljoin(pb, init)))
        for u in segs: o.write(get(urllib.parse.urljoin(pb, u)))
    print(tag, len(segs), 'segments from', round(start, 3))
    return f


with tempfile.TemporaryDirectory() as wd:
    v = grab(vid, 'v', wd); a = grab(aud, 'a', wd)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-copyts', '-i', v, '-copyts', '-i', a, '-map', '0:v', '-map', '1:a', '-c', 'copy', out], check=True)
r = subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=start_time,duration', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout
print(out, 'start_time,duration =', r.strip())
