# REV02B — Bright Natural dipertingkat: gred per klip REV02A (grade.py) + pendedahan, bayang, sorotan, vibrance, hangat perayaan.
# Operasi pada luma (nisbah RGB dikekalkan) supaya warna dinding putih/coklat kekal semula jadi.
import cv2, numpy as np
from grade import grade
#            EV     bayang  sorotan  vibrance
P = {'C6A86F1B': (0.15, 0.15, -0.10, 0.08), '84DCBF4A': (0.20, 0.15, -0.10, 0.08), '02CAB7C5': (0.18, 0.12, -0.10, 0.08),
     '88972FAB': (0.22, 0.15, -0.10, 0.08), 'EB095D05': (0.22, 0.20, -0.10, 0.08),   # porch & pintu masuk: bayang +20%
     'C8669698': (0.25, 0.15, -0.12, 0.08)}
_LUT = {}
def ylut(k):
    if k in _LUT: return _LUT[k]
    ev, sh, hl, _ = P[k]; y = np.linspace(0, 1, 256)
    lin = y ** 2.2 * 2 ** ev; z = lin ** (1 / 2.2)                       # pendedahan dalam cahaya linear
    z = z + sh * 1.6 * z * (1 - z) ** 4                                   # bayang +
    knee = 0.62; c = 1 + hl * 0.3; m = z > knee; z[m] = knee + (c - knee) * np.tanh((z[m] - knee) / (c - knee))   # sorotan −: bahu lembut, siling 0.97 (tekstur awan/dinding putih)
    _LUT[k] = np.clip(z, 0, 1).astype(np.float32); return _LUT[k]
WB = np.float32([0.965, 1.0, 1.03])                                       # hangat perayaan (B,G,R)
def grade02b(F, k):
    G = np.clip(grade(F, k), 0, 255).astype(np.float32) / 255
    Y = 0.114 * G[..., 0] + 0.587 * G[..., 1] + 0.299 * G[..., 2]
    Yn = np.interp(Y, np.linspace(0, 1, 256), ylut(k)); G = G * (Yn / np.maximum(Y, 1e-4))[..., None]
    G = G * WB
    Y2 = (0.114 * G[..., 0] + 0.587 * G[..., 1] + 0.299 * G[..., 2])[..., None]; C = G - Y2
    sat = np.abs(C).max(2, keepdims=True); G = Y2 + C * (1 + P[k][3] * np.clip(1 - sat * 3, 0, 1))   # vibrance: warna pudar lebih, warna tepu kurang
    return np.clip(G * 255, 0, 255).astype(np.uint8)
