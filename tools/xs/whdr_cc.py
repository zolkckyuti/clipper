#!/usr/bin/env python3
"""WHITE HDR CC (Alight Motion preset, CC 1 group) as a per-frame numpy grade.

Layer stack (bottom -> top), modelled from the preset XML:
  HDR      lift + innerblur(0.13) + exposure -1, blend subtract   -> x - 0.5*blur(x)
  LIGHT    plain white shape, blend overlay                       -> doubles it back (= local-contrast HDR)
  SHARPAN  sharpen(strength 0.2, radius 1.5)
  GLOW 1-3 threshold(0.7, feather 0.4) -> luma -> gaussian blur(0.5/1/2), blend screen @ 74.6%
  AGASTMANT exposure +0.05, highlights 0.95 / shadows 0.99, saturation +0.205

Usage: whdr_cc.py src ss dur out [pre_vf] [--mix X]
"""
import sys, subprocess, numpy as np, cv2


def gb(x, s): return cv2.GaussianBlur(x, (0, 0), s)
def luma(x): return x[..., 0] * 0.2126 + x[..., 1] * 0.7152 + x[..., 2] * 0.0722
def sstep(a, b, v):
    t = np.clip((v - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)


def cc1(x, k):
    H, W = x.shape[:2]
    x = np.clip(x - 0.5 * gb(x, 0.13 * 80 * k), 0, 1); x = np.where(x < 0.5, 2 * x, 1.0)
    x = np.clip(x + 0.5 * (x - gb(x, 1.5 * k)), 0, 1)
    for s in (0.5, 1.0, 2.0):
        sm = cv2.resize(x, (W // 4, H // 4), interpolation=cv2.INTER_AREA); L = luma(sm)
        g = np.repeat((L * sstep(0.5, 0.9, L))[..., None], 3, -1)
        g = cv2.resize(np.clip(gb(g, s * 12 * k / 4), 0, 1), (W, H))
        x = x + (1 - (1 - x) * (1 - g) - x) * 0.746094
    x = x * 2 ** 0.05
    L = np.clip(luma(x)[..., None], 1e-4, None); wh = sstep(0.5, 1.3, L); ws = 1 - sstep(0, 0.55, L)
    x = x * ((L * (1 - 0.05 * wh * 0.6) * (1 - 0.01 * ws)) / L)
    L = luma(x)[..., None]; x = L + (x - L) * 1.205
    return np.clip(x, 0, 1)


def main():
    a = sys.argv[1:]; mix = 1.0
    if '--mix' in a: i = a.index('--mix'); mix = float(a[i + 1]); del a[i:i + 2]
    src, ss, dur, out = a[:4]; pre = a[4] if len(a) > 4 else None
    W, H = 1920, 1080
    vf = (pre + ',' if pre else '') + f'scale={W}:{H}'
    dec = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-ss', ss, '-i', src, '-t', dur, '-an', '-vf', vf,
                            '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], stdout=subprocess.PIPE)
    fps = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v:0', '-show_entries', 'stream=r_frame_rate',
                          '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.strip()
    enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                            '-r', fps, '-i', '-', '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '14', '-pix_fmt', 'yuv420p', out],
                           stdin=subprocess.PIPE)
    n = W * H * 3; k = H / 1080
    while True:
        b = dec.stdout.read(n)
        if len(b) < n: break
        x = np.frombuffer(b, np.uint8).reshape(H, W, 3).astype(np.float32) / 255
        y = cc1(x, k)
        if mix < 1: y = x + (y - x) * mix
        enc.stdin.write((y * 255 + 0.5).astype(np.uint8).tobytes())
    enc.stdin.close(); enc.wait(); dec.wait()


if __name__ == '__main__': main()
