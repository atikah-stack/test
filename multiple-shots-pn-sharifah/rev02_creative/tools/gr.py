"""Bright Natural Premium grade (Revision 01 'A' look, global part) + per-clip exposure normalisation."""
import numpy as np
LW = np.array([0.2126, 0.7152, 0.0722], np.float32)
def ss(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def grade(im, gain, toe=0.40, vib=0.12):
    x = im.astype(np.float32) / 255; lin = x ** 2.2; Y = lin @ LW
    g = 1 + (gain - 1) * (1 - ss(0.30, 0.85, Y)) if gain >= 1 else np.full_like(Y, gain)
    Y2 = Y * g; k = 0.72; Y3 = np.where(Y2 > k, k + (1 - k) * np.tanh((Y2 - k) / (1 - k)), Y2)
    lin = lin * (Y3 / np.maximum(Y, 1e-5))[..., None]; d = np.clip(lin, 0, 1) ** (1 / 2.2)
    L = d @ LW; L2 = L + toe * L * (1 - L) ** 2; d = d * (L2 / np.maximum(L, 1e-5))[..., None]
    s = d.max(-1) - d.min(-1); mu = d.mean(-1, keepdims=True); d = mu + (d - mu) * (1 + vib * (1 - np.clip(s, 0, 1)))[..., None]
    return np.clip(d, 0, 1)
