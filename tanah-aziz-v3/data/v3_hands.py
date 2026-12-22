# Jejak tangan separa manual V3: titik hujung siluet matte (RVM) mengikut arah tunjuk yang ditetapkan secara manual
# per julat, kemudian dilicinkan (Savitzky-Golay). Output: work/hands.json {nama: [[t_src, x, y, keyakinan], ...]}
import cv2, numpy as np, json
from scipy.signal import savgol_filter
MR = [(0.00, 4.40), (34.90, 39.20), (44.50, 48.00), (66.40, 75.80)]
def matte_reader(t):
    for a, b in MR:
        if a <= t < b: return a, cv2.VideoCapture(f'work/matte/m_{a:.2f}_{b:.2f}.mkv')
# (nama, t0, t1, arah (dx,dy), had kawasan y_min,y_max)
G = [('padang_kiri', 36.30, 37.80, (-1.0, -0.05)), ('padang_kanan', 37.90, 38.98, (0.75, -0.66)),
     ('jalan', 44.60, 46.00, (-0.25, -0.97)), ('masjid', 66.80, 70.50, (0.62, -0.78)), ('petron', 71.30, 75.60, (0.97, -0.25))]
out = {}
for n, t0, t1, d in G:
    a, cap = matte_reader(t0); i0 = int(round((t0 - a) * 25)); cap.set(1, i0); P = []
    d = np.array(d) / np.hypot(*d)
    for k in range(int(round((t1 - t0) * 25))):
        ok, f = cap.read()
        if not ok: break
        m = f[:, :, 0] > 128; ys, xs = np.nonzero(m[::2, ::2]); ys *= 2; xs *= 2
        if len(xs) < 50: P.append([t0 + k / 25, np.nan, np.nan, 0]); continue
        pr = xs * d[0] + ys * d[1]; j = np.argsort(pr)[-60:]           # 60 piksel paling hujung -> purata (stabil)
        bx, by = xs[j].mean(), ys[j].mean()
        cy = np.median(ys); cx = np.median(xs); reach = (bx - cx) * d[0] + (by - cy) * d[1]
        P.append([t0 + k / 25, float(bx), float(by), float(reach)])
    P = np.array(P); 
    for c in (1, 2): P[:, c] = savgol_filter(P[:, c], 9, 2)
    out[n] = P.round(2).tolist(); print(n, len(P), 'reach med', np.median(P[:, 3]).round(0))
json.dump(out, open('work/hands.json', 'w'))
