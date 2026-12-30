# REV02C — SFX SAHAJA (tiada muzik) + teks pembukaan Poppins Regular. Selain itu sama seperti REV02B. Komposit OpenCV -> x264, 30.00 s @ 25 fps (750 bingkai), 9:16.
# Guna: python3 data/render_02c.py NAMA [--full]. Fail versi asal (render.py/timeline.py/audio.py) tidak diubah.
import cv2, numpy as np, subprocess, sys, os, json
sys.path.insert(0, 'data'); import timeline_02b as T; from grade_02b import grade02b
FPS = T.FPS; NF_OUT = int(round(T.DUR * FPS)); W, H = 1080, 1920
full = '--full' in sys.argv; name = [a for a in sys.argv[1:] if not a.startswith('--')][0]
c01 = lambda x: float(min(1.0, max(0.0, x))); ss = lambda x: (lambda u: u * u * (3 - 2 * u))(c01(x))
eo = lambda x: 1 - (1 - c01(x)) ** 3; eio = lambda x: (lambda u: 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2)(c01(x))
def bo(x, k=1.9): x = c01(x) - 1; return 1 + (k + 1) * x ** 3 + k * x ** 2
# ---------- gred: Bright Natural (per klip, grade.py) + tona perayaan hangat ----------
_x = np.arange(256, dtype=np.float32) / 255
WARM = [np.clip(255 * (_x * (1 - a * _x ** 0.8)), 0, 255).astype(np.uint8) for a in (0.045,)] [0]      # B: kurang sedikit di sorotan
WARM_R = np.clip(255 * (_x + 0.035 * _x * (1 - _x) * 4 * 0.6 + 0.012 * _x), 0, 255).astype(np.uint8)    # R: naik sedikit di tona tengah
def gradeW(F, k):
    G = np.clip(grade(F, k), 0, 255).astype(np.uint8); b, g, r = cv2.split(G)
    return cv2.merge([cv2.LUT(b, WARM), g, cv2.LUT(r, WARM_R)])
CACHE = {}
def gf(clip, i):
    if clip not in CACHE:
        CACHE.clear()                                                   # satu klip sahaja dalam memori
        cap = cv2.VideoCapture('assets/src/' + T.SRC[clip]); L = []
        while True:
            ok, F = cap.read()
            if not ok: break
            L.append(F)
        CACHE[clip] = (L, {})
    L, G = CACHE[clip]; i = int(min(max(i, 0), len(L) - 1))
    if i not in G: G[i] = grade02b(L[i], clip)
    return G[i].astype(np.float32)
USED = []
def shot(seg, t):
    s = T.src_time(seg, t); v = T.speed(seg, t); fi = s * FPS; i0 = int(round(fi + 1e-6)); USED.append((seg[0], round(t, 3), i0, round(v, 3)))
    span = 0.5 * (v - 1.0)
    if span < 0.6: return gf(seg[1], i0)
    n = min(7, int(np.ceil(span)) * 2 + 1); d = -1 if seg[6] else 1
    return np.mean([gf(seg[1], int(round(fi + d * o))) for o in np.linspace(-span, span, n)], axis=0)
def xf(img, s, ax=540, ay=960):
    if abs(s - 1) < 1e-4: return img
    M = np.float32([[s, 0, ax - s * ax], [0, s, ay - s * ay]]); return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def zoomblur(img, k, ax=540, ay=900):
    if k < 0.004: return img
    return sum(xf(img, 1 + k * j / 5, ax, ay) for j in range(6)) / 6
def dirblur(img, L, ang=0.0):
    L = int(L)
    if L < 3: return img
    k = np.zeros((L, L), np.float32); k[L // 2, :] = 1; R = cv2.getRotationMatrix2D((L / 2 - .5, L / 2 - .5), ang, 1); k = cv2.warpAffine(k, R, (L, L)); k /= k.sum()
    return cv2.filter2D(img, -1, k)
# ---------- sprite (kedudukan susun atur dari layout.json) ----------
LAY = json.load(open('work/spr02c/layout.json')); SPR = {}; INK = {}; GRP = {}
for k, v in LAY.items():
    a = cv2.imread(f'work/spr02c/{k}.png', cv2.IMREAD_UNCHANGED).astype(np.float32); a = cv2.resize(a, (a.shape[1] // 2, a.shape[0] // 2), interpolation=cv2.INTER_AREA)
    al = a[..., 3:4] / 255; SPR[k] = np.concatenate([a[..., :3] * al, al], 2)
    ys, xs = (a[..., 3] > 40).nonzero(); INK[k] = (v['x'] + xs.min(), v['y'] + ys.min(), v['x'] + xs.max(), v['y'] + ys.max())
for k, v in LAY.items():
    g = v['g']; x0, y0, x1, y1 = INK[k]; a = GRP.get(g, (1e9, 1e9, -1e9, -1e9)); GRP[g] = (min(a[0], x0), min(a[1], y0), max(a[2], x1), max(a[3], y1))
LOG = []
def place(F, k, gcx, gcy, gs, s=1.0, a=1.0, blur=0.0, dy=0.0, t=0.0, solo=False, piv=None):
    """solo=True: sprite dipusatkan sendiri pada (gcx,gcy) (baris berpusat bebas, tiada anjakan mendatar).
       piv=(px,py,e): skala tambahan e di sekitar titik pangsi kumpulan (penekanan sepasang perkataan)."""
    if a <= 0.003 or s <= 0.01: return F
    g = LAY[k]['g']; G = GRP[g]; x0, y0, x1, y1 = INK[k]
    if solo: icx, icy = gcx, gcy + dy
    else: icx = gcx + gs * ((x0 + x1) / 2 - (G[0] + G[2]) / 2); icy = gcy + gs * ((y0 + y1) / 2 - (G[1] + G[3]) / 2) + dy
    sc = gs * s
    if piv is not None:
        px, py, e = piv; icx = px + (icx - px) * e; icy = py + (icy - py) * e; sc *= e
    ox, oy = LAY[k]['x'], LAY[k]['y']; lcx, lcy = (x0 + x1) / 2 - ox, (y0 + y1) / 2 - oy
    M = np.float32([[sc, 0, icx - sc * lcx], [0, sc, icy - sc * lcy]]); w = cv2.warpAffine(SPR[k], M, (W, H), flags=cv2.INTER_LINEAR)
    if blur > 0.3: w = cv2.GaussianBlur(w, (0, 0), blur)
    F[:] = F * (1 - w[..., 3:4] * a) + w[..., :3] * a
    hw, hh = sc * (x1 - x0) / 2, sc * (y1 - y0) / 2; LOG.append((k, round(icx - hw, 1), round(icy - hh, 1), round(icx + hw, 1), round(icy + hh, 1), round(t, 3)))
    return F
gw = lambda g: GRP[g][2] - GRP[g][0]; iw = lambda k: INK[k][2] - INK[k][0]
POP_OS = 1.02                                                               # lajakan maksimum pop pembukaan
_gc = (GRP['pl'][0] + GRP['pl'][2]) / 2; _r = (INK['w5'][0] - _gc) + 1.10 * (INK['w6'][2] - INK['w5'][0])   # tepi kanan baris 2 pada 110%
GS = {'op': min(1.0, 860 / (POP_OS * max(iw('o1'), iw('o2')))), 'pl': min(1.0, 770 / gw('pl'), 428 / (1.04 * _r)), 'ada': 1.0, 'en': min(1.0, 840 / gw('en')), 'br': 0.95 * 1.15}
def popin(t, t0, dur=0.26, k=2.2, s0=0.72): u = (t - t0) / dur; return (s0 + (1 - s0) * bo(u, k)), ss(u * 2.2)
# kilauan emas halus (bintang 4 bucu, dilukis prosedural — tiada aset luar)
def _star(r):
    n = int(r * 4) | 1; c = n // 2; y, x = np.mgrid[:n, :n] - c; ax, ay = np.abs(x) / r, np.abs(y) / r
    v = np.exp(-ax * 2.4) * np.exp(-(ay * r / 1.6) ** 2) + np.exp(-ay * 2.4) * np.exp(-(ax * r / 1.6) ** 2) + 0.9 * np.exp(-(ax ** 2 + ay ** 2) * 18)
    return np.clip(v, 0, 1).astype(np.float32)
STAR = {r: _star(r) for r in (16, 18, 22, 26)}
GOLD = np.float32([61, 200, 255])
SPARK = [(175, 405, 22, 27.75), (905, 410, 26, 28.05), (200, 560, 18, 28.35), (880, 560, 22, 28.65), (640, 352, 18, 28.95), (420, 356, 16, 29.20)]   # di ruang kosong sekitar teks
def sparkle(F, t):
    for x, y, r, t0 in SPARK:
        u = (t - t0) / 0.7
        if not 0 < u < 1: continue
        a = np.sin(np.pi * u) ** 2 * 0.85; S = STAR[r] * a; n = S.shape[0]; c = n // 2
        R = cv2.getRotationMatrix2D((c, c), 40 * u, 0.8 + 0.4 * np.sin(np.pi * u)); S = cv2.warpAffine(S, R, (n, n))[..., None]
        sl = F[y - c:y - c + n, x - c:x - c + n]; sl[:] = sl * (1 - S) + (GOLD * 0.75 + 255 * 0.25) * S
SEG = {s[0]: s for s in T.SEG}
def frame(t):
    seg = T.seg_at(t); n = seg[0]; u = t - seg[2]
    if n == 'A':
        F = xf(shot(seg, t), 1.0 + 0.03 * eio(t / 6.17), 540, 900)
    elif n == 'B':                                                         # "Ada je…" — punch-in digital 1.10x dengan lantunan
        F = xf(shot(seg, t), 1.0 + 0.10 * bo(u / 0.24, 1.8), 540, 900)
    elif n == 'C':
        F = xf(shot(seg, t), 1.0 + 0.05 * eio(u / 4.38), 540, 900)
        if t > 12.60: k = (t - 12.60) / 0.28; F = zoomblur(xf(F, 1 + 0.22 * k ** 2, 540, 900), 0.10 * k ** 1.5)
    elif n == 'D':                                                         # peringkat 1: pendedahan atas-bawah
        k = c01(u / 0.36); F = shot(seg, t)
        F = zoomblur(xf(F, 1.0 + 0.22 * (1 - eo(k)), 540, 960), 0.10 * (1 - k) ** 2, 540, 960)
        F = F * (1 + 0.10 * np.exp(-(u / 0.07) ** 2))
    elif n == 'E':                                                         # peringkat 2: POTONGAN KERAS pada 15.00 -> syot wira
        F = xf(shot(seg, t), 1.0 + 0.045 * np.exp(-u / 0.16), 540, 960)      # hentaman: tolak masuk singkat, mendap
        if t > 19.32: F = dirblur(F, 60 * ((t - 19.32) / 0.16) ** 2, 0)
    elif n == 'F':
        F = shot(seg, t)
        if u < 0.16: F = dirblur(F, 60 * (1 - u / 0.16) ** 2, 0)
        if t > 22.88: F = dirblur(F, 50 * ((t - 22.88) / 0.16) ** 2, 0)
    elif n == 'G':
        F = shot(seg, t)
        if u < 0.16: F = dirblur(F, 50 * (1 - u / 0.16) ** 2, 0)
    else:
        F = shot(seg, t)
    F = np.clip(F, 0, 255)
    # ---------- tipografi ----------
    if t < 6.17:                                                           # dialog: dua baris berpusat bebas pada X = 540
        out = ss((t - 6.03) / 0.14); gs = GS['op']
        for k, t0, cy in (('o1', -0.06, 410), ('o2', 2.30, 488)):
            if t < t0: continue
            s, a = popin(t, t0, 0.26, 1.4, 0.88)                          # pop ringkas & halus
            if t0 < 0 and t < 0.04: a = max(a, 0.4)
            place(F, k, 540, cy, gs, s, a * (1 - out), dy=10 * (1 - eo((t - t0) / 0.30)), t=t, solo=True)
    if 6.17 <= t < 8.50:                                                   # "Ada je…" lantunan main-main
        s, a = popin(t, 6.17, 0.22, 3.0, 0.6); out = ss((t - 8.36) / 0.13)
        if t > 6.39: s *= 1 + 0.05 * np.sin(2 * np.pi * (t - 6.39) / 0.22) * np.exp(-(t - 6.39) / 0.14)
        place(F, 'ada', 540, 520, GS['ada'], s, a * (1 - out), t=t, solo=True)
    if 8.50 <= t < 12.86:                                                  # CUMA PERSIAPAN RAYA / KALI NI BESAR SIKIT.
        gs = GS['pl']; out = ss((t - 12.58) / 0.26); push = 1 + 0.04 * eio((t - 8.5) / 4.1); gsc = gs * push * (1 - 0.10 * out); cy = 470 - 50 * out
        G = GRP['pl']; i5, i6 = INK['w5'], INK['w6']                            # pangsi = tepi kiri BESAR, tengah menegak pasangan
        px = 540 + gsc * (i5[0] - (G[0] + G[2]) / 2); py = cy + gsc * ((i5[1] + i6[3]) / 2 - (G[1] + G[3]) / 2)
        e = 1 + 0.10 * np.sin(np.pi * c01((t - 11.90) / 0.44)) if 11.90 <= t <= 12.34 else 1.0   # 100% -> 110% -> 100%
        for k, t0 in [('w1', 8.50), ('w2', 8.84), ('w3', 9.35), ('w4', 10.25), ('w5', 11.14), ('w6', 11.60)]:
            if t < t0: continue
            s, a = popin(t, t0, 0.24, 2.2)
            place(F, k, 540, cy, gsc, s, a * (1 - out), blur=9 * out, t=t, piv=(px, py, e) if k in ('w5', 'w6') else None)
    if t >= 26.31:                                                         # RAYA PERTAMA / DI RUMAH SENDIRI.
        gs = GS['en']; u1 = (t - 26.40) / 0.5; u2 = (t - 26.88) / 0.5; u3 = (t - 27.59) / 0.6
        place(F, 'e1', 540, 450, gs, 0.94 + 0.06 * eo(u1), ss(u1 * 1.4), blur=5 * (1 - ss(u1 * 1.2)), dy=16 * (1 - eo(u1)), t=t)
        place(F, 'e2', 540, 450, gs, 0.90 + 0.10 * bo(u2, 1.6), ss(u2 * 1.6), dy=16 * (1 - eo(u2)), t=t)
        place(F, 'br', 540, 606, GS['br'], 0.94 + 0.06 * eo(u3), 0.94 * ss(u3 * 1.3), t=t, solo=True)
        sparkle(F, t)
    return np.clip(F, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    os.makedirs('renders', exist_ok=True); Wo, Ho = (1080, 1920) if full else (720, 1280)
    out = f'renders/{name}-{Wo}x{Ho}-{FPS}fps.mp4'
    enc = ['-c:v', 'libx264', '-preset', 'slow', '-crf', '14'] if full else ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18']
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{Wo}x{Ho}', '-r', str(FPS), '-i', '-',
                           '-i', 'work/mix02c.wav', '-map', '0:v', '-map', '1:a', *enc, '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
                           '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-t', '30.00', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for n in range(NF_OUT):
        F = frame(n / FPS)
        if not full: F = cv2.resize(F, (Wo, Ho), interpolation=cv2.INTER_AREA)
        ff.stdin.write(F.tobytes())
        if n % 50 == 0: print(name, n, '/', NF_OUT, flush=True)
    ff.stdin.close(); ff.wait()
    json.dump({'log': LOG, 'used': USED}, open(f'work/{name}_qc.json', 'w'))
    bad = [l for l in LOG if l[1] < 106 or l[3] > 974 or l[2] < 220 or l[4] > 1500]
    print('SIAP', out, '| teks luar zon selamat:', len(bad), sorted(set(b[0] for b in bad)))
