# Mahligai Idaman — Cinematic Drone Showcase. Komposit OpenCV -> ffmpeg x264. 30.00 s @ 25 fps (750 bingkai), 9:16.
# Pemetaan masa: lengkung kelajuan berterusan (timeline.py) -> indeks bingkai sumber; kabur gerakan = purata bingkai sumber
# sebenar yang dilangkau (pengatup 180°, tiada optical flow / tiada bingkai rekaan). Guna: python3 data/render.py NAMA [--full]
import cv2, numpy as np, subprocess, sys, os, json
sys.path.insert(0, 'data'); import timeline as T; from grade import grade
FPS = T.FPS; NF_OUT = int(round(T.DUR * FPS)); W, H = 1080, 1920
full = '--full' in sys.argv; name = [a for a in sys.argv[1:] if not a.startswith('--')][0]
c01 = lambda x: float(min(1.0, max(0.0, x))); ss = lambda x: (lambda u: u * u * (3 - 2 * u))(c01(x))
eo = lambda x: 1 - (1 - c01(x)) ** 3; eio = lambda x: (lambda u: 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2)(c01(x))
def bo(x, k=1.9): x = c01(x) - 1; return 1 + (k + 1) * x ** 3 + k * x ** 2      # lajakan skala (overshoot)
# ---------- bingkai sumber (dimuat per klip, digred sekali) ----------
CACHE = {}
def frames(clip):
    if clip not in CACHE:
        CACHE.clear(); cap = cv2.VideoCapture('assets/src/' + T.SRC[clip]); L = []
        while True:
            ok, F = cap.read()
            if not ok: break
            L.append(F)
        CACHE[clip] = (L, {})
    return CACHE[clip]
def gf(clip, i):
    L, G = frames(clip); i = int(min(max(i, 0), len(L) - 1))
    if i not in G: G[i] = grade(L[i], clip)
    return G[i]
USED = []
def shot(seg, t):
    """bingkai bagi segmen pada masa output t: indeks sumber + kabur gerakan sebenar ikut kelajuan"""
    s = T.src_time(seg, t); v = T.speed(seg, t); fi = s * FPS; i0 = int(round(fi + 1e-6))
    USED.append((seg[0], round(t, 3), i0, round(v, 3)))
    span = 0.5 * (v - 1.0)                                              # pengatup 180°: separuh bingkai yang dilangkau
    if span < 0.6: return gf(seg[1], i0).copy()
    n = min(7, int(np.ceil(span)) * 2 + 1); d = -1 if seg[6] else 1
    idx = [int(round(fi + d * o)) for o in np.linspace(-span, span, n)]
    return np.mean([gf(seg[1], j) for j in idx], axis=0)
# ---------- utiliti imej ----------
def xf(img, s, ax=540, ay=960):
    if abs(s - 1) < 1e-4: return img
    M = np.float32([[s, 0, ax - s * ax], [0, s, ay - s * ay]]); return cv2.warpAffine(img, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
def zoomblur(img, k, ax=540, ay=900):                                      # kabur zum jejari (peralihan)
    if k < 0.004: return img
    acc = np.zeros_like(img); n = 6
    for j in range(n): acc += xf(img, 1 + k * j / (n - 1), ax, ay)
    return acc / n
def dirblur(img, L, ang=0.0):                                               # kabur arah (momentum)
    L = int(L)
    if L < 3: return img
    k = np.zeros((L, L), np.float32); k[L // 2, :] = 1; R = cv2.getRotationMatrix2D((L / 2 - .5, L / 2 - .5), ang, 1); k = cv2.warpAffine(k, R, (L, L)); k /= k.sum()
    return cv2.filter2D(img, -1, k)
# ---------- sprite ----------
SPR = {}; INK = {}
for k in ('cm', 'kj', 'd1', 'd2', 'e1a', 'e1b', 'e2'):
    a = cv2.imread(f'work/spr/{k}.png', cv2.IMREAD_UNCHANGED).astype(np.float32)
    a = cv2.resize(a, (a.shape[1] // 2, a.shape[0] // 2), interpolation=cv2.INTER_AREA)    # DPR2 -> 1x
    al = a[..., 3:4] / 255; SPR[k] = np.concatenate([a[..., :3] * al, al], 2)                # pradarab alfa
    ys, xs = (a[..., 3] > 40).nonzero(); INK[k] = (xs.min(), ys.min(), xs.max(), ys.max())
LOG = []
def place(F, k, cx, cy, s=1.0, a=1.0, blur=0.0, t=0.0):
    if a <= 0.003 or s <= 0.01: return F
    S = SPR[k]; x0, y0, x1, y1 = INK[k]; icx, icy = (x0 + x1) / 2, (y0 + y1) / 2
    M = np.float32([[s, 0, cx - s * icx], [0, s, cy - s * icy]]); w = cv2.warpAffine(S, M, (W, H), flags=cv2.INTER_LINEAR)
    if blur > 0.3: w = cv2.GaussianBlur(w, (0, 0), blur)
    F[:] = F * (1 - w[..., 3:4] * a) + w[..., :3] * a
    LOG.append((k, round(cx - s * (icx - x0), 1), round(cy - s * (icy - y0), 1), round(cx + s * (x1 - icx), 1), round(cy + s * (y1 - icy), 1), round(t, 3)))
    return F
def fit(*ks, Wmax=860): return min(Wmax / (INK[k][2] - INK[k][0]) for k in ks)
# ---------- adegan ----------
SEG = {s[0]: s for s in T.SEG}
def frame(t):
    seg = T.seg_at(t); n = seg[0]; u = t - seg[2]
    if n == 'A':                                                            # SINDIRAN: hampiran depan, tolak masuk halus
        F = xf(shot(seg, t), 1.0 + 0.03 * eio(t / 5.0), 540, 900)
    elif n == 'B':                                                          # KEJAP (punch-in) -> PECUTAN
        s = 1.0 + 0.08 * bo((t - 5.0) / 0.22) if t < 7.0 else 1.08 + 0.06 * eio((t - 7.0) / 2.0)
        F = xf(shot(seg, t), s, 540, 900)
        if t > 8.72: k = (t - 8.72) / 0.28; F = zoomblur(xf(F, 1 + 0.22 * k ** 2, 540, 900), 0.10 * k ** 1.5)
    elif n == 'C':                                                          # PENDEDAHAN atas-bawah
        k = c01(u / 0.36); F = shot(seg, t); F = zoomblur(xf(F, 1.0 + 0.22 * (1 - eo(k)), 540, 960), 0.10 * (1 - k) ** 2, 540, 960)
        F = F * (1 + 0.10 * np.exp(-(u / 0.07) ** 2))                    # denyut dedahan halus pada hentaman (bukan kilat)
        if t > 12.84: F = dirblur(F, 70 * ((t - 12.84) / 0.16) ** 2, 0)
    elif n == 'D':                                                          # WIRA pepenjuru
        F = shot(seg, t)
        if u < 0.16: F = dirblur(F, 70 * (1 - u / 0.16) ** 2, 0)
        if t > 19.34: F = dirblur(F, 60 * ((t - 19.34) / 0.16) ** 2, 0)
    elif n == 'E':                                                          # FLY-BY seni bina
        F = shot(seg, t)
        if u < 0.16: F = dirblur(F, 60 * (1 - u / 0.16) ** 2, 0)
    else:                                                                   # PENUTUP: tarik-keluar terbalik (potongan padanan keras pada ketukan 26.0: porch dekat -> fasad dekat)
        F = shot(seg, t)
    F = np.clip(F, 0, 255)
    # ---------- tipografi ----------
    if t < 4.95:                                                            # kad komen sindiran
        uu = (t - 0.30) / 0.30; a = ss(uu * 1.5) * ss((4.90 - t) / 0.18); s = fit('cm', Wmax=820) * (0.86 + 0.14 * bo(uu))
        place(F, 'cm', 540, 430 + 18 * (1 - eo(uu)), s, a, t=t)
    if 5.0 <= t < 6.98:                                                     # "Kejap."
        uu = (t - 5.06) / 0.20; a = ss(uu * 2) * ss((6.95 - t) / 0.12); place(F, 'kj', 540, 520, (0.70 + 0.30 * bo(uu, 2.4)), a, t=t)
    if 6.98 <= t < 8.95:                                                    # DRONE BELUM / NAIK LAGI.
        sc = fit('d1', 'd2', Wmax=790); out = ss((t - 8.62) / 0.24); push = 1 + 0.05 * eio((t - 7.0) / 1.6)
        u1 = (t - 7.00) / 0.26; u2 = (t - 7.50) / 0.26
        place(F, 'd1', 540, 470 - 60 * out, sc * push * (0.6 + 0.4 * bo(u1, 2.2)) * (1 - 0.10 * out), ss(u1 * 2) * (1 - out), blur=10 * out, t=t)
        place(F, 'd2', 540, 470 + 128 - 60 * out, sc * push * (0.6 + 0.4 * bo(u2, 2.6)) * (1 - 0.10 * out), ss(u2 * 2) * (1 - out), blur=10 * out, t=t)
    if t >= 26.9:                                                           # penutup
        u1 = (t - 26.9) / 0.5; u2 = (t - 27.6) / 0.6; sc = fit('e1a', Wmax=860) if INK['e1a'][2] - INK['e1a'][0] > 860 else 1.0
        place(F, 'e1a', 540, 400 + 16 * (1 - eo(u1)), sc, ss(u1 * 1.4), blur=5 * (1 - ss(u1 * 1.2)), t=t)
        place(F, 'e1b', 540, 490 + 16 * (1 - eo(u1 - 0.25)), sc, ss((u1 - 0.25) * 1.4), blur=5 * (1 - ss((u1 - 0.25) * 1.2)), t=t)
        place(F, 'e2', 540, 610, 0.92 * (0.94 + 0.06 * eo(u2)), ss(u2 * 1.3), t=t)
    return np.clip(F, 0, 255).astype(np.uint8)
if __name__ == '__main__':
    os.makedirs('renders', exist_ok=True); Wo, Ho = (1080, 1920) if full else (720, 1280)
    out = f'renders/{name}-{Wo}x{Ho}-{FPS}fps.mp4'
    enc = ['-c:v', 'libx264', '-preset', 'slow', '-crf', '14'] if full else ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18']
    ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{Wo}x{Ho}', '-r', str(FPS), '-i', '-',
                           '-i', 'work/mix.wav', '-map', '0:v', '-map', '1:a', *enc, '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709',
                           '-color_trc', 'bt709', '-af', 'volume=-0.3dB', '-c:a', 'aac', '-b:a', '320k', '-ar', '48000', '-t', f'{T.DUR:.2f}', '-movflags', '+faststart', out], stdin=subprocess.PIPE)
    for n in range(NF_OUT):
        F = frame(n / FPS)
        if not full: F = cv2.resize(F, (Wo, Ho), interpolation=cv2.INTER_AREA)
        ff.stdin.write(F.tobytes())
        if n % 50 == 0: print(name, n, '/', NF_OUT, flush=True)
    ff.stdin.close(); ff.wait()
    json.dump({'log': LOG, 'used': USED}, open(f'work/{name}_qc.json', 'w'))
    bad = [l for l in LOG if l[1] < 106 or l[3] > 974 or l[2] < 220 or l[4] > 1500]
    print('SIAP', out, '| teks luar zon selamat:', len(bad), sorted(set(b[0] for b in bad)))
