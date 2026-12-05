"""Fit a CC's colour transform from demo before/after pairs (same frame, side by side) and bake a .cube.
Spatial ops (sharpen/unsharp) still come from the .ffx via ae_cc; colour comes from the fit.
usage: fit_cc.py NAME pairs_dir out.cube"""
import sys, glob, numpy as np, cv2
from itertools import combinations_with_replacement as cwr

def feats(x):
    r, g, b = x[:, 0], x[:, 1], x[:, 2]; cols = [np.ones_like(r)]
    for d in (1, 2, 3):
        for c in cwr((r, g, b), d): cols.append(np.prod(c, axis=0))
    return np.stack(cols, 1)

def fit(name, d):
    A, B = [], []
    for fa in sorted(glob.glob(f'{d}/{name}_*_a.png')):
        a = cv2.imread(fa)[..., ::-1].astype(np.float32) / 255; b = cv2.imread(fa[:-6] + '_b.png')[..., ::-1].astype(np.float32) / 255
        # align (sharpen/zoom-free CC: small shift only) then compare blurred to ignore sharpening/grain
        a = cv2.GaussianBlur(a, (0, 0), 3); b = cv2.GaussianBlur(b, (0, 0), 3)
        m = 40; A.append(a[m:-m:3, m:-m:3].reshape(-1, 3)); B.append(b[m:-m:3, m:-m:3].reshape(-1, 3))
    A, B = np.concatenate(A), np.concatenate(B)
    X = feats(A); lam = 1e-3 * len(X)
    W = np.linalg.solve(X.T @ X + lam * np.eye(X.shape[1]), X.T @ B)
    err = np.abs(np.clip(X @ W, 0, 1) - B).mean() * 255
    return W, err

def bake(W, fn, N=33):
    v = np.linspace(0, 1, N); R, G, Bc = np.meshgrid(v, v, v, indexing='ij')
    o = np.clip(feats(np.stack([R, G, Bc], -1).reshape(-1, 3)) @ W, 0, 1).reshape(N, N, N, 3)
    with open(fn, 'w') as f:
        f.write(f'LUT_3D_SIZE {N}\n')
        for b in range(N):
            for g in range(N):
                for r in range(N): f.write('%.5f %.5f %.5f\n' % tuple(o[r, g, b]))

if __name__ == '__main__':
    W, err = fit(sys.argv[1], sys.argv[2]); bake(W, sys.argv[3]); print(sys.argv[1], 'fit err (0-255):', round(err, 2))
