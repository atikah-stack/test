# REVISI 04 — CIKGU SHARIFAH (susunan baharu, SFX sahaja). Komposit OpenCV -> x264, 30.00 s @ 25 fps (750 bingkai), 9:16.
# Guna: python3 data/render_04.py NAMA [--full]. Fail versi asal (render.py/timeline.py/audio.py) tidak diubah.
import cv2, numpy as np, subprocess, sys, os, json
sys.path.insert(0, 'data'); import timeline_04 as T; from grade_02b import grade02b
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
# ---------- sprite ----------
LAY = json.load(open('work/spr04/layout.json')); SPR = {}; INK = {}
for k, v in LAY.items():
    a = cv2.imread(f'work/spr04/{k}.png', cv2.IMREAD_UNCHANGED).astype(np.float32); a = cv2.resize(a, (a.shape[1] // 2, a.shape[0] // 2), interpolation=cv2.INTER_AREA)
    al = a[..., 3:4] / 255; SPR[k] = np.concatenate([a[..., :3] * al, al], 2)
    ys, xs = (a[..., 3] > 40).nonzero(); INK[k] = (xs.min(), ys.min(), xs.max(), ys.max())
LOG = []
def place(F, k, cy, gs, s=1.0, a=1.0, blur=0.0, dy=0.0, t=0.0, wipe=None):
    """sprite k dipusatkan BEBAS pada X = 540 (setiap baris), pusat dakwat menegak pada cy. wipe = pecahan pendedahan kiri->kanan (lembut)."""
    if a <= 0.003 or s <= 0.01: return F
    x0, y0, x1, y1 = INK[k]; lcx, lcy = (x0 + x1) / 2, (y0 + y1) / 2; sc = gs * s; icx, icy = 540.0, cy + dy
    M = np.float32([[sc, 0, icx - sc * lcx], [0, sc, icy - sc * lcy]]); w = cv2.warpAffine(SPR[k], M, (W, H), flags=cv2.INTER_LINEAR)
    if blur > 0.3: w = cv2.GaussianBlur(w, (0, 0), blur)
    if wipe is not None:
        hw = sc * (x1 - x0) / 2; edge = icx - hw - 60 + (2 * hw + 120) * wipe; xx = np.arange(W, dtype=np.float32)
        w = w * np.clip((edge - xx) / 60, 0, 1)[None, :, None]
    F[:] = F * (1 - w[..., 3:4] * a) + w[..., :3] * a
    hw, hh = sc * (x1 - x0) / 2, sc * (y1 - y0) / 2; LOG.append((k, round(icx - hw, 1), round(icy - hh, 1), round(icx + hw, 1), round(icy + hh, 1), round(t, 3)))
    return F
iw = lambda k: INK[k][2] - INK[k][0]
GS = {'s1': min(1.0, 850 / (1.01 * max(iw('o1'), iw('o2')))), 's2': min(1.0, 850 / (1.08 * iw('eh'))), 's3': min(1.0, 850 / iw('ni')),
      's4': min(1.0, 850 / (1.03 * max(iw('r1'), iw('r2'), iw('r3')))), 's6': min(1.0, 850 / max(iw('h'), iw('p1'), iw('p2'), iw('p3')))}
def popin(t, t0, dur=0.26, k=2.2, s0=0.72): u = (t - t0) / dur; return (s0 + (1 - s0) * bo(u, k)), ss(u * 2.2)
SEGD = {s[0]: s for s in T.SEG}
# ---------- babak 06: foto penyerahan kunci (dimuat hanya apabila foto asal dibekalkan) ----------
PHOTO = None
def photo_frame(t):
    raise RuntimeError('Foto penyerahan kunci belum dibekalkan — babak 06 tidak dirender (tiada pemegang tempat).')
def frame(t):
    seg = T.seg_at(t)
    if seg is None: return photo_frame(t)
    n = seg[0]; u = t - seg[2]
    F = shot(seg, t)
    if n == 'A':   F = xf(F, 1.0 + 0.035 * eio(t / 5.0), 540, 1000)                                          # tolak masuk perlahan
    elif n == 'B': F = xf(F, 1.0 + 0.12 * bo(u / 0.20, 2.0) - 0.02 * eio(u / 2.0), 540, 900)                 # punch-in komedi pantas
    elif n == 'C':
        if u < 0.18: F = dirblur(F, 60 * (1 - u / 0.18) ** 2, 0)
    elif n == 'D':
        if u < 0.14: F = dirblur(F, 45 * (1 - u / 0.14) ** 2, 90)
        if t > 12.72: k = (t - 12.72) / 0.28; F = zoomblur(xf(F, 1 + 0.24 * k ** 2, 540, 900), 0.11 * k ** 1.5)   # pecutan ke pendedahan
    elif n == 'E':                                                                                          # PENDEDAHAN atas-bawah (hentaman 13.00)
        k = c01(u / 0.38); F = zoomblur(xf(F, 1.0 + 0.24 * (1 - eo(k)), 540, 960), 0.11 * (1 - k) ** 2, 540, 960)
        F = F * (1 + 0.08 * np.exp(-(u / 0.07) ** 2))
        if t > 16.84: F = dirblur(F, 70 * ((t - 16.84) / 0.16) ** 2, 0)
    elif n == 'F':
        if u < 0.16: F = dirblur(F, 70 * (1 - u / 0.16) ** 2, 0)
        if t > 20.04: F = dirblur(F, 60 * ((t - 20.04) / 0.16) ** 2, -20)
    elif n == 'G':
        if u < 0.16: F = dirblur(F, 60 * (1 - u / 0.16) ** 2, -20)
        if t > 22.44: F = dirblur(F, 50 * ((t - 22.44) / 0.16) ** 2, 0)
    elif n == 'H':
        if u < 0.16: F = dirblur(F, 50 * (1 - u / 0.16) ** 2, 0)
    F = np.clip(F, 0, 255)
    # ---------- tipografi (HANYA teks diluluskan; setiap baris berpusat bebas) ----------
    if t < 5.0:                                                                                             # 01 SINDIRAN
        out = ss((t - 4.80) / 0.18)
        for k, t0, cy in (('o1', 0.15, 600), ('o2', 1.40, 670)):
            if t < t0: continue
            uu = (t - t0) / 0.45; place(F, k, cy, GS['s1'], 0.97 + 0.03 * eo(uu), ss(uu * 1.6) * (1 - out), dy=12 * (1 - eo(uu)), t=t)
    if 5.0 <= t < 7.0:                                                                                      # 02 COUNTER
        s, a = popin(t, 5.00, 0.18, 2.6, 0.55); out = ss((t - 6.84) / 0.14)
        place(F, 'eh', 540, GS['s2'], s, a * (1 - out), t=t)
    if 7.0 <= t < 10.0:                                                                                     # 03 PENGENALAN
        uu = (t - 7.15) / 0.70; out = ss((t - 9.80) / 0.18)
        if uu > 0: place(F, 'ni', 300, GS['s3'], 1.0, ss(uu * 3) * (1 - out), dy=10 * (1 - eo(uu)), t=t, wipe=eio(uu))
    if 10.0 <= t < 17.0:                                                                                    # 04 KISAH (baris demi baris)
        out = ss((t - 16.72) / 0.26)
        for k, t0, cy in (('r1', 10.15, 420), ('r2', 13.00, 492), ('r3', 13.70, 560)):
            if t < t0: continue
            s, a = popin(t, t0, 0.24, 1.8, 0.82); place(F, k, cy - 30 * out, GS['s4'], s * (1 - 0.06 * out), a * (1 - out), blur=7 * out, dy=14 * (1 - eo((t - t0) / 0.3)), t=t)
    return np.clip(F, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    NF_REN = int(round((T.DUR if PHOTO is not None or '--with-photo' in sys.argv else T.PHOTO_T0) * FPS))   # tanpa foto: hanya 0-25 s
    os.makedirs('renders', exist_ok=True); Wo, Ho = (1080, 1920) if full else (720, 1280)
    out = f'renders/{name}-{Wo}x{Ho}-{FPS}fps.mp4'
    enc = ['-c:v', 'libx264', '-preset', 'slow', '-crf', '14'] if full else ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18']
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{Wo}x{Ho}', '-r', str(FPS), '-i', '-',
                           '-i', 'work/mix04.wav', '-map', '0:v', '-map', '1:a', *enc, '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
                           '-color_trc', 'bt709', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-t', f'{NF_REN / FPS:.2f}', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for n in range(NF_REN):
        F = frame(n / FPS)
        if not full: F = cv2.resize(F, (Wo, Ho), interpolation=cv2.INTER_AREA)
        ff.stdin.write(F.tobytes())
        if n % 50 == 0: print(name, n, '/', NF_OUT, flush=True)
    ff.stdin.close(); ff.wait()
    json.dump({'log': LOG, 'used': USED}, open(f'work/{name}_qc.json', 'w'))
    bad = [l for l in LOG if l[1] < 106 or l[3] > 974 or l[2] < 220 or l[4] > 1500]
    print('SIAP', out, '| teks luar zon selamat:', len(bad), sorted(set(b[0] for b in bad)))
