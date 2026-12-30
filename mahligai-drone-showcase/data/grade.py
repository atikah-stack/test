# Gred "Bright Natural Cinematic" per klip — LUT nada + baki putih ringan + tepuan terkawal + penajaman halus.
# Tiada HDR melampau, tiada penapis berat; reka bentuk seni bina tidak diubah.
import cv2, numpy as np
#      gamma (angkat tona tengah), angkat bayang, bahu sorotan, kontras S, tepuan, baki (B,G,R gandaan)
P = {'C6A86F1B': (1.10, 0.10, 0.86, 0.10, 1.06, (1.00, 1.00, 1.00)),
     '84DCBF4A': (1.28, 0.14, 0.86, 0.12, 1.08, (0.99, 1.00, 1.01)),
     '02CAB7C5': (1.16, 0.10, 0.86, 0.10, 1.04, (1.04, 1.00, 0.97)),
     '88972FAB': (1.32, 0.16, 0.86, 0.12, 1.08, (0.99, 1.00, 1.01)),
     'EB095D05': (1.22, 0.14, 0.86, 0.10, 1.06, (1.00, 1.00, 1.00)),
     'C8669698': (1.30, 0.16, 0.86, 0.12, 1.08, (0.99, 1.00, 1.01))}
_L = {}
def lut(k):
    if k in _L: return _L[k]
    g, sh, knee, con, _, _ = P[k]; x = np.linspace(0, 1, 256)
    y = x ** (1 / g)                                             # tona tengah lebih cerah
    y = y + sh * 4 * y * (1 - y) ** 3                            # pulihkan bayang porch
    y = y + con * (y - 0.5) * 4 * y * (1 - y) * 0.5              # kontras sederhana (S)
    hi = y > knee; y[hi] = knee + (1 - knee) * np.tanh((y[hi] - knee) / (1 - knee))   # sorotan langit lembut (tekstur awan)
    _L[k] = np.clip(y * 255, 0, 255).astype(np.uint8); return _L[k]
def grade(F, k):
    g, sh, knee, con, sat, wb = P[k]
    F = np.clip(F.astype(np.float32) * np.float32(wb), 0, 255).astype(np.uint8)
    Y = cv2.cvtColor(F, cv2.COLOR_BGR2YCrCb); Y[..., 0] = cv2.LUT(Y[..., 0], lut(k))
    Y[..., 1:] = np.clip((Y[..., 1:].astype(np.float32) - 128) * sat + 128, 0, 255).astype(np.uint8)
    F = cv2.cvtColor(Y, cv2.COLOR_YCrCb2BGR).astype(np.float32)
    b = cv2.GaussianBlur(F, (0, 0), 1.2); return np.clip(F + 0.35 * (F - b), 0, 255)   # penajaman halus
