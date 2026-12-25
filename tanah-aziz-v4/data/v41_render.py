# Tanah Aziz V4.1 (penghalusan audio presenter; visual V4 diluluskan dikekalkan) — "Lifestyle Cinematic Real Estate + Architectural Motion Graphics" (Kuala Semerak, Tok Bali).
# Komposit OpenCV -> paip ffmpeg. Presenter V4 (1080x1920, ~60 fps) + dron/foto produksi V1/V3 (tiada stok, tiada AI,
# tiada rakaman rujukan) + tipografi sprite (Playwright, DPR 2) + sempadan PT 9324 dijejak (data V1).
# Guna: python3 data/v41_render.py NAMA o0 o1 [o0 o1 ...] [--full]     (julat dalam masa OUTPUT)
#   Tanpa --full: pratonton 720x1280 30 fps. Audio: work/mix_v41.wav jika ada (dialog + SFX), jika tidak dialog sahaja.
import cv2, numpy as np, json, subprocess, sys, os, hashlib
sys.path.insert(0, 'data')
from v41_edl import keep
V1 = '../tanah-aziz/'; S1 = V1 + 'assets/src/'; V3 = '../tanah-aziz-v3/assets/src/'
os.makedirs('work/spr', exist_ok=True); os.makedirs('renders', exist_ok=True)
FPS = 30

# ---------------- garis masa ----------------
K = keep(); OS = np.cumsum([0] + [b - a for a, b, _ in K])[:-1]; DUR = float(sum(b - a for a, b, _ in K))
def o2s(t):
    for (a, b, _), o in zip(K, OS):
        if t < o + (b - a): return a + max(0.0, t - o)
    return K[-1][1]
def s2o(ts):
    best = None
    for (a, b, _), o in zip(K, OS):
        if a - 1e-6 <= ts <= b + 1e-6: return o + ts - a
        d = min(abs(ts - a), abs(ts - b)); best = (d, o + (0 if ts < a else b - a)) if best is None or d < best[0] else best
    return best[1]

# ---------------- pelonggaran ----------------
c01 = lambda x: min(1.0, max(0.0, x))
eo = lambda x: 1 - (1 - c01(x)) ** 3
ss = lambda x: (lambda u: u * u * (3 - 2 * u))(c01(x))
eio = lambda x: (lambda u: 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2)(c01(x))
def bo(x, k=1.70158): x = c01(x) - 1; return 1 + (k + 1) * x ** 3 + k * x ** 2
def kf(t, Kf, e=ss):
    if t <= Kf[0][0]: return Kf[0][1]
    for (a, va), (b, vb) in zip(Kf[:-1], Kf[1:]):
        if a <= t < b: return va + (vb - va) * e((t - a) / (b - a))
    return Kf[-1][1]

# ---------------- pembaca ----------------
class Reader:
    def __init__(s, p): s.c = cv2.VideoCapture(p); s.i = -1; s.f = None; s.n = int(s.c.get(7))
    def get(s, i):
        i = max(0, min(int(i), s.n - 1))
        if i < s.i or i > s.i + 40: s.c.set(1, i); s.i = i - 1
        while s.i < i:
            ok, f = s.c.read(); s.i += 1
            if ok: s.f = f
        return s.f
FPS_P = 2111170003 / 35198281                                          # kadar purata presenter V4 (~59.98)
PR = Reader('assets/src/raw-presenter-v4.mov')
MR = [(0.00, 4.75), (18.00, 22.70), (82.30, 90.50), (102.60, 105.90)]
MAT = {r: Reader(f'work/matte/m_{r[0]:.2f}_{r[1]:.2f}.mkv') for r in MR}
def matte(ts):
    for (a, b), R in MAT.items():
        if a <= ts < b - 1 / 30: return R.get(int(round((ts - a) * 30)))[:, :, 0].astype(np.float32) / 255
    return None
CL = {'4B3E': (S1 + 'copy_4B3ECF52-57B4-4209-9601-82608FB106D4.MOV', 50.0), '1836': (S1 + 'copy_183605CB-21B8-462D-AD33-06F146DF4955.MOV', 55.0),
      '144F': (S1 + 'copy_144FC4FD-CCD7-435D-8D95-6DE12BD0F3E5.MOV', 62.5), '4E71': (S1 + 'copy_4E71482E-3622-4163-88B6-096183437ACF.MOV', 50.0),
      'JLN': (S1 + 'jalan-utama-ke-tanah.mov', 50.0), 'PB3': (V3 + 'padang-bola-v3.mov', 89.86791506437051)}
DR = {k: Reader(v[0]) for k, v in CL.items()}
def clip(c, t): return DR[c].get(int(round(t * CL[c][1])))

LUT = (255 * np.clip((np.arange(256) / 255.0 - 0.5) * 1.06 + 0.5, 0, 1)).astype(np.uint8)
def look(f, sat=1.06, warm=0.0):
    f = cv2.LUT(f, LUT); h = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32); h[:, :, 1] = np.clip(h[:, :, 1] * sat, 0, 255)
    o = cv2.cvtColor(h.astype(np.uint8), cv2.COLOR_HSV2BGR).astype(np.float32)
    if warm: o[:, :, 2] *= 1 + warm; o[:, :, 0] *= 1 - warm * 0.8
    return np.clip(o, 0, 255)
def xf(img, s, ax=540, ay=960, dx=0, dy=0, interp=cv2.INTER_CUBIC, size=(1080, 1920)):
    M = np.float32([[s, 0, ax * (1 - s) + dx], [0, s, ay * (1 - s) + dy]])
    return cv2.warpAffine(img, M, size, flags=interp, borderMode=cv2.BORDER_REFLECT)
def presenter(ts, s=1.0, ax=540, ay=1150, dy=0):
    dy = float(np.clip(dy, -(1920 - ay) * (s - 1), ay * (s - 1)))            # tiada tepi kosong
    return look(xf(PR.get(int(round(ts * FPS_P))), s, ax, ay, 0, dy)).astype(np.float32)
def cover(img, w, h, cx=0.5, cy=0.5, zoom=1.0):
    ih, iw = img.shape[:2]; s = max(w / iw, h / ih) * zoom
    hw, hh = w / (2 * s), h / (2 * s); px = float(np.clip(iw * cx, hw, iw - hw)); py = float(np.clip(ih * cy, hh, ih - hh))   # tiada tepi kosong
    M = np.float32([[s, 0, w / 2 - s * px], [0, s, h / 2 - s * py]])
    return cv2.warpAffine(img, M, (int(w), int(h)), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)

# ---------------- sprite ----------------
SP = {}; INK = {}
HTMLH = hashlib.md5(open('design/v4_sprites.html', 'rb').read()).hexdigest()
def _key(q): return 'work/spr/' + hashlib.md5((HTMLH + json.dumps(q, sort_keys=True)).encode()).hexdigest()[:16] + '.png'
def build_sprites(ids, subs):
    jobs = []
    for i in ids:
        p = _key(dict(id=i)); SP[i] = p
        if not os.path.exists(p): jobs.append(dict(out=p, q=dict(id=i)))
    for j, h in enumerate(subs):
        p = _key(dict(sub=h)); SP[('sub', j)] = p
        if not os.path.exists(p): jobs.append(dict(out=p, q=dict(sub=h)))
    print('sprite baharu', len(jobs), '/', len(SP), flush=True)
    if jobs:
        json.dump(jobs, open('work/spr/jobs.json', 'w'))
        subprocess.run(['node', 'design/v4_shoot.js', 'work/spr/jobs.json'], check=True,
                       env=dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g'], text=True).strip()))
    for k, p in list(SP.items()):
        im = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
        ys, xs = np.where(im[:, :, 3] > 0.004); im = im[max(0, ys.min() - 2):ys.max() + 3, max(0, xs.min() - 2):xs.max() + 3]
        im[:, :, :3] *= im[:, :, 3:]
        yy, xx = np.where(im[:, :, 3] > 0.5); INK[k] = (xx.min(), yy.min(), xx.max() + 1, yy.max() + 1); SP[k] = im
def sz(k, s=1.0): x0, y0, x1, y1 = INK[k]; return (x1 - x0) * s / 2, (y1 - y0) * s / 2      # SAIZ PENUH dakwat (piksel skrin)
LOG = []; CUR_T = [0.0]
NOTEXT = [False]
def place(dst, k, x, y, s=1.0, a=1.0, ax=0.5, ay=0.5, blur=0, rev=None):
    if a <= 0.003 or s <= 0.01 or NOTEXT[0]: return dst
    sp = SP[k]
    if rev is not None:
        sp = sp.copy(); w = sp.shape[1]; e = int((w + 18) * c01(rev)); sp *= np.clip((e - np.arange(w)) / 18.0, 0, 1)[None, :, None]
    if blur > 0.3: sp = cv2.GaussianBlur(sp, (0, 0), blur)
    h, w = sp.shape[:2]; sc = s / 2.0; ix0, iy0, ix1, iy1 = INK[k]; oxk, oyk = ix0 + ax * (ix1 - ix0), iy0 + ay * (iy1 - iy0)
    if sc < 0.75:
        sp = cv2.resize(sp, (max(1, int(w * sc / 0.75)), max(1, int(h * sc / 0.75))), interpolation=cv2.INTER_AREA)
        oxk, oyk = oxk * sp.shape[1] / w, oyk * sp.shape[0] / h; h, w = sp.shape[:2]; sc2 = 0.75
    else: sc2 = sc
    M = np.float32([[sc2, 0, x - sc2 * oxk], [0, sc2, y - sc2 * oyk]])
    x0, y0 = int(max(0, np.floor(M[0, 2]) - 2)), int(max(0, np.floor(M[1, 2]) - 2))
    x1, y1 = int(min(1080, np.ceil(M[0, 2] + w * sc2) + 2)), int(min(1920, np.ceil(M[1, 2] + h * sc2) + 2))
    if x1 <= x0 or y1 <= y0: return dst
    M[0, 2] -= x0; M[1, 2] -= y0
    o = cv2.warpAffine(sp, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    al = o[:, :, 3:] * a; dst[y0:y1, x0:x1] = dst[y0:y1, x0:x1] * (1 - al) + o[:, :, :3] * 255 * a
    if a > 0.5:                                                         # audit zon selamat (kotak dakwat, skrin 1080x1920)
        w_, h_ = (ix1 - ix0) * s / 2, (iy1 - iy0) * s / 2
        LOG.append((str(k), x - ax * w_, y - ay * h_, x + (1 - ax) * w_, y + (1 - ay) * h_, round(CUR_T[0], 3)))
    return dst
CX = 540.0
YEL = np.array([61, 200, 255], np.float32); WHT = np.array([255, 255, 255], np.float32); INKC = np.array([24, 19, 15], np.float32)
BLUE = np.array([92, 52, 18], np.float32)                               # tona blueprint (BGR) #12345C

# ---------------- primitif vektor ----------------
def _mask(): return np.zeros((1920, 1080), np.uint8)
def blend(F, m, col, a):
    if a <= 0.003: return F
    m = m.astype(np.float32)[:, :, None] / 255 * a; F *= (1 - m); F += m * col; return F
def trunc(P, prog):
    P = np.asarray(P, np.float32)
    if prog >= 1: return P
    if prog <= 0 or len(P) < 2: return P[:1]
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; tgt = L[-1] * prog; j = np.searchsorted(L, tgt) - 1
    j = max(0, min(j, len(P) - 2)); r = (tgt - L[j]) / max(1e-6, L[j + 1] - L[j]); return np.vstack([P[:j + 1], P[j] + (P[j + 1] - P[j]) * r])
def line(F, P, col, th, a=1.0, prog=1.0, closed=False, glow=0.0):
    P = np.asarray(P, np.float32)
    if closed: P = np.vstack([P, P[:1]])
    P = trunc(P, prog)
    if len(P) < 2 or a <= 0.003: return F
    m = _mask(); cv2.polylines(m, [np.round(P * 8).astype(np.int32)], False, 255, max(1, int(round(th))), cv2.LINE_AA, shift=3)
    if glow > 0:
        g = cv2.GaussianBlur(cv2.dilate(m, np.ones((5, 5), np.uint8)), (0, 0), 14).astype(np.float32); g = np.clip(g * 1.6, 0, 255)
        F = blend(F, g, col, a * glow)
    return blend(F, m, col, a)
def dashed(F, P, col, th, a=1.0, dash=16, gap=12, prog=1.0, closed=False):
    P = np.asarray(P, np.float32)
    if closed: P = np.vstack([P, P[:1]])
    P = trunc(P, prog)
    if len(P) < 2: return F
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; m = _mask(); s = 0.0
    while s < L[-1]:
        a0 = trunc(P, s / L[-1])[-1]; a1 = trunc(P, min(1, (s + dash) / L[-1]))[-1]
        cv2.line(m, tuple(np.round(a0 * 8).astype(int)), tuple(np.round(a1 * 8).astype(int)), 255, max(1, int(th)), cv2.LINE_AA, 3); s += dash + gap
    return blend(F, m, col, a)
def fill(F, P, col, a):
    m = _mask(); cv2.fillPoly(m, [np.round(np.asarray(P, np.float32) * 8).astype(np.int32)], 255, cv2.LINE_AA, shift=3); return blend(F, m, col, a)
def dot(F, p, r, col, a=1.0, ring=None, ring_th=4):
    if r <= 0.3: return F
    m = _mask(); cv2.circle(m, (int(round(p[0] * 8)), int(round(p[1] * 8))), int(round(r * 8)), 255, -1, cv2.LINE_AA, shift=3)
    F = blend(F, m, col, a)
    if ring is not None:
        m = _mask(); cv2.circle(m, (int(round(p[0] * 8)), int(round(p[1] * 8))), int(round(r * 8)), 255, int(ring_th), cv2.LINE_AA, shift=3)
        F = blend(F, m, ring, a)
    return F
def pulse(F, p, t, t0, col=YEL, n=2, R=90):
    for j in range(n):
        u = (t - t0 - j * 0.28) / 0.75
        if 0 <= u <= 1:
            m = _mask(); cv2.circle(m, (int(p[0] * 8), int(p[1] * 8)), int((14 + R * eo(u)) * 8), 255, int(5 * (1 - u) + 1), cv2.LINE_AA, shift=3)
            F = blend(F, m, col, 1 - u)
    return F
def scrim(F, yc, sig, a):
    """Bayang lembut mendatar (Gaussian) supaya tipografi kekal mudah dibaca atas langit/laut cerah."""
    if a <= 0.003: return F
    g = np.exp(-((np.arange(1920, dtype=np.float32) - yc) / sig) ** 2)[:, None, None] * a; return F * (1 - g)
def vignette(F, a=0.25):
    yy, xx = np.mgrid[0:1920:8, 0:1080:8].astype(np.float32); r = np.sqrt(((xx - 540) / 620) ** 2 + ((yy - 960) / 1100) ** 2)
    v = cv2.resize(np.clip(r - 0.55, 0, 1) * a, (1080, 1920))[:, :, None]; return F * (1 - v)
def mblur(F, L, vertical=False):
    L = int(L)
    if L < 3: return F
    return cv2.blur(F, (1, L) if vertical else (L, 1))

# ---------------- teks bertingkat berpusat (hook / impian / CTA) ----------------
def two_line(F, k1, k2, yb, t1, t2, s, a=1.0, gap=24, ex=0.0, k1b=None, jem=None):
    """Dua baris berpusat pada CX (kunci pusat semasa skala, 0 darjah). Baris 2 dasar pada yb. k1b = sprite kedua pada baris 1."""
    sp1 = 0.30 * s                                                     # jarak antara 'HADAP' dan 'JEM?'
    w1 = sz(k1, s)[0] + ((sz(k1b, s)[0] + 20 * s) if k1b else 0); h1 = sz(k1, s)[1]; h2 = sz(k2, s)[1]
    y2 = yb - h2 / 2; y1 = y2 - h2 / 2 - gap - h1 / 2
    u1, u2 = t1 / 0.40, t2 / 0.40
    if u1 > 0:
        sc = 0.62 + 0.38 * bo(u1, 0.9); al = ss(u1 * 1.6) * a * (1 - ex); yy = y1 - 12 * ex + 18 * (1 - eo(u1))
        if k1b:                                                        # susun 2 sprite pada satu baris, pusat kumpulan = CX
            W = w1 * sc; xa = CX - W / 2 + sz(k1, s * sc)[0] / 2; place(F, k1, xa, yy, s * sc, al)
            js = 1.0
            if jem is not None:                                       # penegasan "JEM?": pop sendiri + denyut pada sebutan
                js = (0.4 + 0.6 * bo((t1 - 0.22) / 0.35, 2.2)) if t1 < 0.57 else 1.0
                js *= 1 + 0.16 * np.exp(-((jem) / 0.12) ** 2) if jem > -0.4 else 1.0
            xb = CX + W / 2 - sz(k1b, s * sc)[0] / 2; place(F, k1b, xb, yy, s * sc * js, al * ss((t1 - 0.18) * 6))
        else: place(F, k1, CX, yy, s * sc, al)
    if u2 > 0: place(F, k2, CX, y2 - 12 * ex + 18 * (1 - eo(u2)), s * (0.62 + 0.38 * bo(u2, 0.9)), ss(u2 * 1.6) * a * (1 - ex))
    return F
def stack(F, lines, yb, s, gap=16, ex=0.0, jem=None):
    """Baris-baris berpusat pada CX (kunci pusat semasa skala, 0 darjah); dasar baris terakhir pada yb.
    lines: [(sprite | (spriteA, spriteB), t_rel)] — pasangan disusun sebaris (cth. 'HADAP' + 'JEM?')."""
    hs = [max(sz(k, s)[1] for k in (ln if isinstance(ln, tuple) else (ln,))) for ln, _ in lines]
    y = yb; ys = []
    for h in hs[::-1]: ys.append(y - h / 2); y -= h + gap
    ys = ys[::-1]
    for (ln, tr), yc in zip(lines, ys):
        u = tr / 0.38
        if u <= 0: continue
        sc = 0.62 + 0.38 * bo(u, 0.9); al = ss(u * 1.6) * (1 - ex); yy = yc - 12 * ex + 16 * (1 - eo(u))
        if isinstance(ln, tuple):
            ka, kb = ln; W = (sz(ka, s)[0] + 22 * s + sz(kb, s)[0]) * sc
            place(F, ka, CX - W / 2 + sz(ka, s * sc)[0] / 2, yy, s * sc, al)
            js = 0.4 + 0.6 * bo((tr - 0.20) / 0.35, 2.2) if tr < 0.55 else 1.0
            if jem is not None and jem > -0.4: js *= 1 + 0.16 * np.exp(-(jem / 0.12) ** 2)
            place(F, kb, CX + W / 2 - sz(kb, s * sc)[0], yy, s * sc * js, al * ss((tr - 0.16) * 6), ax=0.0)   # tumbuh ke kanan, tiada pertindihan
        else: place(F, ln, CX, yy, s * sc, al)
    return F
def fit_s(*ks, W=860, extra=0):
    return min(W / (sz(k)[0] + extra) for k in ks)

# ---------------- ADEGAN ----------------
# 1) HOOK (0 - 4.47) — presenter, tolak masuk digital halus 1.04 -> 1.10, hook di atas kepala (kepala min y~615 @1.0)
T_JEM = s2o(4.10)
def sc_hook(t):
    ts = o2s(t); s = kf(t, [(0.0, 1.04), (4.47, 1.10)], eio); F = presenter(ts, s, 540, 1150, dy=110)   # kepala min y~676
    k = fit_s('hkD', 'hkA', 'hkC', W=880 / 1.04); k = min(k, 880 / 1.04 / (sz('hk1a')[0] + sz('hk1b')[0] + 22))
    z = 1.0 + 0.02 * eo(t / 4.0); ex = ss((t - 4.20) / 0.25)
    return stack(F, [('hkA', t - 0.10), (('hk1a', 'hk1b'), t - 0.34), ('hkC', t - 1.45), ('hkD', t - 1.70)], 610, k * z, gap=24, ex=ex, jem=t - T_JEM)
# 2) "Memang duduk hadap jem." — potongan lompat dilindungi oleh punch-in 1.16
def sc_pres2(t):
    return presenter(o2s(t), kf(t, [(4.47, 1.16), (6.6, 1.19)], eio), 540, 1150, dy=60)
def photo_view(P, z, ax, ay):
    S = 1080 / P.shape[1] * z; hh = 960 / S; hw = 540 / S
    ay = float(np.clip(ay, hh, P.shape[0] - hh)); ax = float(np.clip(ax, hw, P.shape[1] - hw))
    M = np.float32([[S, 0, 540 - S * ax], [0, S, 960 - S * ay]])
    return cv2.warpAffine(P, M, (1080, 1920), flags=cv2.INTER_AREA if S < 1 else cv2.INTER_CUBIC)
_ph = cv2.imread(V3 + 'pantai-udara-v3.jpg'); PHOTO = cv2.resize(_ph, (1620, 2880), interpolation=cv2.INTER_AREA).astype(np.float32)
PHOTO_HI = _ph.astype(np.float32); del _ph
# 3) LIFESTYLE / HEALING — dron pantai (144F) rapat pada laut & hutan ru, gerak perlahan 0.8x
T_LF0, T_LF1 = s2o(9.20), s2o(18.05)
T_LFV = s2o(13.385)                                                     # foto (ketenangan) -> video (healing), dalam potongan
def sc_life(t):
    u = t - T_LF0
    if t < T_LFV:                                                      # foto DJI resolusi tinggi: rapat pada laut + hutan ru, hanyut perlahan
        k = u / (T_LFV - T_LF0); P = PHOTO_HI; h = P.shape[0]
        F = look(np.clip(photo_view(P, 1.95 + 0.10 * eio(k), P.shape[1] * (0.42 + 0.10 * eio(k)), h * 0.205), 0, 255).astype(np.uint8), 1.10, 0.03)
    else:                                                              # dron bergerak (144F) gerak perlahan 0.8x
        uv = t - T_LFV; D = clip('144F', 0.6 + 0.80 * uv)
        F = look(xf(D, kf(uv, [(0, 1.62), (T_LF1 - T_LFV, 1.50)], eio), 540, 430), 1.10, 0.03)
    F = scrim(F, 330, 140, 0.30)
    for k_, t0, t1 in (('md1', s2o(9.84) - 0.05, T_LFV + 0.05), ('md2', s2o(14.45), T_LF1 - 0.25)):
        uu = (t - t0) / 0.9; a = ss(uu) * ss((t1 - t) / 0.30)
        if a > 0: place(F, k_, CX, 330, 0.78 * (1.0 + 0.04 * c01((t - t0) / 3.0)), a, blur=6 * (1 - ss(uu)))   # fokus masuk
    return vignette(F, 0.30)
# 4) EMOSI — presenter punch-in + "IMPIAN / JADI REALITI" di atas kepala
T_EM1 = s2o(22.80)
def sc_emo(t):
    s = kf(t, [(T_LF1, 1.22), (T_LF1 + 0.45, 1.10), (T_EM1, 1.14)], eo); F = presenter(o2s(t), s, 540, 1150)
    k = fit_s('im1', 'im2', W=760); ex = ss((t - (T_EM1 - 0.30)) / 0.25)
    return two_line(F, 'im1', 'im2', 520, t - s2o(19.15), t - s2o(20.95), k * 0.95, ex=ex)
# 5) LOKASI — dron establishing 183605CB + KUALA SEMERAK / TOK BALI + ikon pin (tiada pin pada peta)
T_LO1 = s2o(28.94)
def sc_loc(t):
    u = t - T_EM1; D = clip('1836', 0.05 + 0.84 * u)
    F = look(xf(D, kf(u, [(0, 1.16), (T_LO1 - T_EM1, 1.04)], eio), 540, 760), 1.06)
    F = scrim(F, 420, 190, 0.42 * ss((t - s2o(26.00)) / 0.4) * ss((T_LO1 + 0.2 - t) / 0.3))
    tp = s2o(26.05); up = (t - tp) / 0.38
    if up > 0:
        pc = (CX, 300); F = pulse(F, pc, t, tp + 0.10, YEL, 2, 80); place(F, 'pin', pc[0], pc[1] - 14 * np.exp(-((t - tp - 0.35) / 0.15) ** 2), 0.95 * (0.3 + 0.7 * bo(up, 2.4)), ss(up * 2))
    s1 = min(1.0, 860 / sz('lc1')[0]); u1 = (t - s2o(26.27)) / 0.45
    if u1 > 0: place(F, 'lc1', CX, 430 + 20 * (1 - eo(u1)), s1 * (0.85 + 0.15 * eo(u1)), ss(u1 * 1.6), blur=5 * (1 - ss(u1 * 1.4)))
    u2 = (t - s2o(27.62)) / 0.55
    if u2 > 0: place(F, 'lc2', CX, 520, 0.95, ss(u2 * 1.6), rev=eo(u2))
    return vignette(F, 0.22)
# 6) 600 M — foto udara (pembingkaian lebar: kampung -> laut), kaunter 0 -> 600
T_600 = s2o(31.02); T_RD0 = s2o(32.40)
V600 = list(range(0, 601, 50))
def counter(F, pre, vals, t0, dur, x, y, s, a=1.0):
    k = eo((CUR_T[0] - t0) / dur); v = vals[int(round(k * (len(vals) - 1)))]
    land = np.exp(-((CUR_T[0] - t0 - dur - 0.06) / 0.10) ** 2) * 0.07 if CUR_T[0] > t0 + dur - 0.1 else 0.0
    return place(F, f'{pre}{v}', x, y, s * (1 + land), a)
def sc_600(t):
    k = (t - T_LO1) / (T_RD0 - T_LO1); z = 1.0 + 0.14 * eio(k)
    S = 1080 / 1620 * z; hh = 960 / S; ay = float(np.clip(1650 - 520 * eio(k), hh, 2880 - hh))
    M = np.float32([[S, 0, 540 - S * 810], [0, S, 960 - S * ay]])
    F = look(np.clip(cv2.warpAffine(PHOTO, M, (1080, 1920), flags=cv2.INTER_CUBIC), 0, 255).astype(np.uint8), 1.08, 0.02)
    a = ss((t - s2o(29.80)) / 0.4); F = scrim(F, 560, 230, 0.45 * a)
    if a > 0: place(F, 'lb_pb', CX, 420, 0.95, a, rev=eo((t - s2o(29.80)) / 0.5))
    if t > T_600 - 0.95: counter(F, 'n600_', V600, T_600 - 0.95, 1.05, CX, 600, 1.0, ss((t - T_600 + 0.95) / 0.2))
    return vignette(F, 0.22)
# 7) 500 M — rakaman dron jalan berturap sebenar (jalan-utama-ke-tanah 4.2 s+), kaunter 0 -> 500, tiada surihan laluan
T_500 = s2o(42.55); T_LD0 = s2o(45.25)
V500 = list(range(0, 501, 50))
def sc_road(t):
    u = t - T_RD0; D = clip('JLN', 4.10 + 0.95 * u)
    F = look(xf(D, kf(u, [(0, 1.10), (3.2, 1.03)], eio), 540, 900), 1.05)
    a = ss((t - T_RD0 - 0.15) / 0.35); F = scrim(F, 560, 230, 0.48 * a)
    if a > 0: place(F, 'lb_jl', CX, 420, 0.95, a, rev=eo((t - T_RD0 - 0.15) / 0.5))
    if t > T_500 - 0.75: counter(F, 'n500_', V500, T_500 - 0.75, 0.85, CX, 600, 1.0, ss((t - T_500 + 0.75) / 0.2))
    return vignette(F, 0.22)

# 8) TANAH + SENI BINA — dron 4B3E atas-bawah, sempadan PT 9324 dijejak (V1), kemudian grid -> blueprint -> wireframe
G = json.load(open(V1 + 'work/f1a/anchor_gcp_4B3E_0.json')); VF = np.load(V1 + 'work/f1a/VF_copy_4B3E.npy')
pt = lambda P, M: cv2.perspectiveTransform(np.asarray(P, np.float64).reshape(-1, 1, 2), M).reshape(-1, 2)
LOT_D0 = np.array(G['poly'], np.float64)
GT = [cv2.findHomography(VF[0].astype(np.float64), VF[i].astype(np.float64))[0] for i in range(len(VF))]
def Gd(td):
    x = c01(td * 50 / (len(VF) - 1)) * (len(VF) - 1); i = int(x); r = x - i; j = min(i + 1, len(VF) - 1)
    M = GT[i] * (1 - r) + GT[j] * r; return M / M[2, 2]
PXM0 = np.sqrt(cv2.contourArea(LOT_D0.astype(np.float32)) / 565.0)      # px/m pada bingkai-0 dron (565 m2)
_c0 = LOT_D0.mean(0) + np.array([8, 6])
FP0 = [(_c0[0] + sx * 5.0 * PXM0, _c0[1] + sy * 6.5 * PXM0) for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]   # tapak GENERIK 10x13 m
T_AR = s2o(55.45); T_DS = s2o(62.50); T_PR = s2o(66.50)
def td_land(t):                                                        # masa dron: 0.55x semasa sempadan, 0.30x semasa seni bina
    return 0.20 + 0.55 * min(t - T_LD0, T_AR - T_LD0) + 0.30 * max(0.0, t - T_AR)
def house_lines(roof='gable'):
    W, D, Hh, R = 5.0, 6.5, 3.2, 5.6
    b = [(-W, -D), (W, -D), (W, D), (-W, D)]; E = [([(x, y, 0) for x, y in b] + [(b[0][0], b[0][1], 0)], 'base')]
    E += [([(x, y, 0), (x, y, Hh)], 'wall') for x, y in b] + [([(x, y, Hh) for x, y in b] + [(b[0][0], b[0][1], Hh)], 'eave')]
    if roof == 'gable': E += [([(0, -D, R), (0, D, R)], 'ridge'), ([(-W, -D, Hh), (0, -D, R), (W, -D, Hh)], 'roof'), ([(-W, D, Hh), (0, D, R), (W, D, Hh)], 'roof')]
    elif roof == 'hip': k = D - W; E += [([(0, -k, R), (0, k, R)], 'ridge')] + [([(x, y, Hh), (0, np.sign(y) * k, R)], 'roof') for x, y in b]
    else: E += [([(x, y, Hh + 0.9) for x, y in b] + [(b[0][0], b[0][1], Hh + 0.9)], 'roof')] + [([(x, y, Hh), (x, y, Hh + 0.9)], 'roof') for x, y in b]
    return E
V6081 = list(range(0, 6001, 500)) + [6081]
def sc_land(t):
    td = td_land(t); D = look(clip('4B3E', td), 1.04).astype(np.float32); Gm = Gd(td)
    L = pt(LOT_D0, Gm); cl = L.mean(0); kpx = PXM0 * np.sqrt(abs(np.linalg.det(Gm[:2, :2])))
    # mod blueprint: nyahtepu + tona biru (bermula "boleh bina rumah")
    bpk = ss((t - T_AR + 0.10) / 0.70)
    PH = 34; phi = np.radians(PH * eio((t - (T_AR + 1.55)) / 1.10)); zin = 1.0 + 0.16 * (1 - eo((t - T_LD0) / 0.9))
    def proj(X):                                                       # kamera maya: bingkai dron condong ke belakang (phi)
        X = np.atleast_2d(np.asarray(X, float)); x = X[:, 0] - cl[0]; y = X[:, 1] - cl[1]; z = X[:, 2] if X.shape[1] > 2 else 0 * x
        Dd = 2300.0; y2 = y * np.cos(phi) - z * np.sin(phi); z2 = z * np.cos(phi) + y * np.sin(phi); k = Dd / (Dd - z2)
        wv = np.sin(phi) / np.sin(np.radians(PH)); sc = zin * (1 + 0.20 * wv); pc = cl * (1 - wv) + np.array([540, 900]) * wv
        return np.stack([pc[0] + sc * k * x, pc[1] + sc * k * y2], 1)
    if bpk > 0:
        g = cv2.cvtColor(cv2.cvtColor(D.astype(np.uint8), cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR).astype(np.float32)
        D = D * (1 - bpk) + (g * 0.42 + BLUE * 0.75) * bpk
    if phi > 1e-3 or zin > 1.0005:
        cor = np.array([(0, 0, 0), (1080, 0, 0), (1080, 1920, 0), (0, 1920, 0)], float)
        Mw = cv2.getPerspectiveTransform(np.float32(cor[:, :2]), np.float32(proj(cor)))
        F = np.empty((1920, 1080, 3), np.float32); F[:] = BLUE * 0.55
        img = cv2.warpPerspective(D, Mw, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        val = cv2.warpPerspective(np.full((1920, 1080), 255, np.uint8), Mw, (1080, 1920), flags=cv2.INTER_LINEAR).astype(np.float32)[:, :, None] / 255
        F = F * (1 - val) + img * val
    else: F = D.copy()
    Ls = proj(np.c_[L, np.zeros(len(L))]); cs = Ls.mean(0)
    # --- sempadan PT 9324: lukisan poligon kuning + cahaya + isian lutsinar
    t_b = s2o(46.95)
    fill(F, Ls, YEL, 0.18 * ss((t - t_b - 0.5) / 0.4) * (1 - 0.7 * bpk))
    line(F, Ls, YEL, 6, 1.0, prog=eo((t - t_b) / 0.75), closed=True, glow=0.55 * (1 - 0.5 * bpk))
    for j, q in enumerate(Ls): uu = (t - t_b - 0.12 * j) / 0.3; dot(F, q, 8 * bo(uu), WHT, ss(uu * 2) * (1 - bpk), ring=YEL, ring_th=4)
    F = pulse(F, cs, t, t_b + 0.75, YEL, 2, 110)
    # --- PT 9324 + KELUASAN 6,081 KPS (kaunter) + 565 m2 — hilang apabila seni bina bermula
    kx = 1 - ss((t - T_AR + 0.25) / 0.3)
    ul = (t - (t_b + 0.55)) / 0.4
    if ul > 0 and kx > 0:
        place(F, 'lot', CX, 300, 0.95 * (0.5 + 0.5 * bo(ul)), ss(ul * 2) * kx)
        F = scrim(F, 470, 150, 0.35 * ss(ul) * kx)
    t_k = s2o(50.52)
    if t > t_k - 0.1 and kx > 0:
        place(F, 'lb_kl', CX, 395, 0.90, ss((t - t_k + 0.1) / 0.3) * kx, rev=eo((t - t_k + 0.1) / 0.45))
        counter(F, 'n6081_', V6081, t_k, s2o(51.80) - t_k, CX, 500, 1.0, ss((t - t_k) / 0.2) * kx)
        um = (t - s2o(52.10)) / 0.4
        if um > 0: place(F, 'm565', CX, 590, 0.95, ss(um * 1.6) * kx)
    # --- SENI BINA: grid -> garis blueprint (tapak + anjakan) -> wireframe 3D (ilustrasi generik)
    ap = t - T_AR
    if ap > 0:
        FPd = pt(FP0, Gm)
        ga = ss((ap - 0.15) / 0.5); gm = _mask()                       # grid tinjauan dalam lot (2 m)
        mx, Mx = L[:, 0].min(), L[:, 0].max(); my_, My = L[:, 1].min(), L[:, 1].max(); st = kpx * 2.0; gp = eo((ap - 0.15) / 0.9)
        for x in np.arange(mx, Mx, st): q = proj([(x, my_, 0), (x, my_ + (My - my_) * gp, 0)]); cv2.line(gm, tuple((q[0] * 8).astype(int)), tuple((q[1] * 8).astype(int)), 255, 1, cv2.LINE_AA, 3)
        for y in np.arange(my_, My, st): q = proj([(mx, y, 0), (mx + (Mx - mx) * gp, y, 0)]); cv2.line(gm, tuple((q[0] * 8).astype(int)), tuple((q[1] * 8).astype(int)), 255, 1, cv2.LINE_AA, 3)
        lm = _mask(); cv2.fillPoly(lm, [np.round(Ls * 8).astype(np.int32)], 255, cv2.LINE_AA, 3); gm = cv2.min(gm, lm); blend(F, gm, WHT, 0.40 * ga)
        bl = (ap - 0.75) / 0.9                                          # garis blueprint: tapak + garis anjakan putus-putus
        if bl > 0:
            fpc = np.mean(FPd, 0); off = [tuple(fpc + (np.array(q) - fpc) * 1.22) for q in FPd]
            dashed(F, proj([(*q, 0) for q in off]), WHT, 2, 0.65, prog=eo(bl), closed=True)
            line(F, proj([(*q, 0) for q in FPd]), WHT, 3, 0.95, prog=eo(bl * 1.2), closed=True)
            for j in range(4):                                         # tanda sudut teknikal (tiada dimensi)
                q = FPd[j]; v1 = (np.array(FPd[(j + 1) % 4]) - q); v2 = (np.array(FPd[(j + 3) % 4]) - q)
                v1 /= np.linalg.norm(v1); v2 /= np.linalg.norm(v2); c = 0.9 * kpx
                line(F, proj([(*(q - v1 * c), 0), (*(q + v1 * c * 0.0), 0)]), YEL, 3, ss(bl * 2))
                line(F, proj([(*(q - v2 * c), 0), (*q, 0)]), YEL, 3, ss(bl * 2))
        hp = (ap - 1.55) / 1.40                                        # wireframe 3D
        roof = 'gable' if t < s2o(63.55) else ('hip' if t < s2o(63.95) else 'flat')
        if hp > 0:
            E = house_lines(roof); cfp = np.mean(FPd, 0)
            ex_ = (FPd[1] - FPd[0]) / np.linalg.norm(FPd[1] - FPd[0]); ey_ = (FPd[3] - FPd[0]) / np.linalg.norm(FPd[3] - FPd[0])
            hz = eo(hp * 1.2); rz = eo((hp - 0.55) / 0.45)
            def toW(q):
                z = q[2] * kpx * (hz if q[2] <= 3.2 else 1.0); z = z if q[2] <= 3.2 else 3.2 * kpx * hz + (q[2] - 3.2) * kpx * rz
                xy = cfp + ex_ * q[0] * kpx + ey_ * q[1] * kpx; return (xy[0], xy[1], z)
            order = {'base': 0, 'wall': 1, 'eave': 1.4, 'roof': 2, 'ridge': 2}; mw = _mask(); myl = _mask()
            mt = ss((t - s2o(63.55) + 0.06) / 0.06) * (1 - ss((t - s2o(63.55)) / 0.10)) + ss((t - s2o(63.95) + 0.06) / 0.06) * (1 - ss((t - s2o(63.95)) / 0.10))
            for pts3, gname in E:
                uu = c01(hp * 3.2 - order[gname])
                if uu <= 0: continue
                Q = trunc(proj([toW(q) for q in pts3]), eo(uu))
                cv2.polylines(myl if gname in ('roof', 'ridge') else mw, [np.round(Q * 8).astype(np.int32)], False, 255, 4 if gname != 'base' else 3, cv2.LINE_AA, 3)
            fill(F, proj([(*q, 0) for q in FPd]), WHT, 0.10 * c01(hp * 3))
            F = blend(F, cv2.GaussianBlur(cv2.max(mw, myl), (0, 0), 6), WHT, 0.35)          # cahaya garis
            blend(F, mw, WHT, 0.95); blend(F, myl, YEL if mt > 0.5 else WHT, 1.0)
            place(F, 'disc', CX, 1235, 0.92, ss(hp * 3))
        # RUMAH BERMULA / 1,400 KPS / & KE ATAS  -> diganti DESIGN BOLEH / CUSTOM
        rx = 1 - ss((t - (T_DS - 0.30)) / 0.25)
        F = scrim(F, 420, 210, 0.40 * ss((t - s2o(57.8)) / 0.4))
        u1 = (t - s2o(57.85)) / 0.4
        if u1 > 0 and rx > 0: place(F, 'rb1', CX, 300 + 16 * (1 - eo(u1)), 0.95 * (0.7 + 0.3 * bo(u1)), ss(u1 * 1.6) * rx)
        u2 = (t - s2o(59.10)) / 0.42
        if u2 > 0 and rx > 0: place(F, 'rb2', CX, 425, 1.0 * (0.6 + 0.4 * bo(u2, 2.0)), ss(u2 * 1.8) * rx)
        u3 = (t - s2o(61.30)) / 0.4
        if u3 > 0 and rx > 0: place(F, 'rb3', CX, 535, 0.95, ss(u3 * 1.6) * rx, rev=eo(u3))
        d1 = (t - s2o(62.55)) / 0.40
        if d1 > 0: place(F, 'dc1', CX, 300 + 16 * (1 - eo(d1)), 0.95 * (0.7 + 0.3 * bo(d1)), ss(d1 * 1.6))
        d2 = (t - s2o(63.20)) / 0.42
        if d2 > 0: place(F, 'dc2', CX, 440, min(1.0, 820 / sz('dc2')[0]) * (0.5 + 0.5 * bo(d2, 2.2)), ss(d2 * 2))
    return vignette(F, 0.20)
# 9) HARGA — latar: bingkai seni bina terakhir dikaburkan + gelap + grid; susunan teks berpusat + kaunter RM
VRM = sorted(set([int(round(388000 * eo(i / 23) / 1000.0)) * 1000 for i in range(24)] + [388000]))
_PRBG = {}
def pr_bg():
    if 'bg' not in _PRBG:
        CUR = CUR_T[0]; NOTEXT[0] = True; B = sc_land(T_PR - 0.02); NOTEXT[0] = False; CUR_T[0] = CUR   # tanpa tipografi
        B = cv2.GaussianBlur(B, (0, 0), 26) * 0.34 + INKC * 0.45
        m = _mask()
        for x in range(0, 1080, 54): cv2.line(m, (x, 0), (x, 1919), 255, 1)
        for y in range(0, 1920, 54): cv2.line(m, (0, y), (1079, y), 255, 1)
        _PRBG['bg'] = blend(B, m, WHT, 0.05)
    return _PRBG['bg']
T_RM0 = s2o(68.50); T_RM1 = s2o(69.80)
def sc_price(t):
    u = t - T_PR; F = xf(pr_bg(), 1.0 + 0.04 * eo(u / 4.7))
    s = min(1.0, 860 / max(sz('pr1')[0], sz('pr2')[0]))
    u1 = (t - (T_PR + 0.08)) / 0.40; u2 = (t - s2o(67.05)) / 0.40; u3 = (t - s2o(67.55)) / 0.45
    if u1 > 0: place(F, 'pr1', CX, 470 + 16 * (1 - eo(u1)), s * (0.7 + 0.3 * bo(u1)), ss(u1 * 1.6))
    if u2 > 0: place(F, 'pr2', CX, 565 + 16 * (1 - eo(u2)), s * (0.7 + 0.3 * bo(u2)), ss(u2 * 1.6))
    if u3 > 0:
        place(F, 'pr3', CX, 705, 0.95, ss(u3 * 1.6), rev=eo(u3))
        rw = 300 * eo(u3); line(F, [(CX - rw, 760), (CX + rw, 760)], YEL, 3, 0.9 * ss(u3 * 2))
    if t > T_RM0 - 0.15:
        sm = min(1.0, 730 / sz('rm_388000')[0]); land = t - T_RM1
        kick = 1 + 0.06 * np.exp(-((land - 0.05) / 0.09) ** 2) if land > -0.15 else 1.0
        counter(F, 'rm_', VRM, T_RM0, T_RM1 - T_RM0, CX, 890, sm * kick, ss((t - T_RM0 + 0.15) / 0.2))
        if land > 0:                                                   # hentaman terkawal: gelang cahaya mendatar
            g = np.exp(-((np.arange(1080, dtype=np.float32) - CX) / (260 + 900 * eo(land / 0.6))) ** 2)[None, :] * (1 - ss(land / 0.6))
            m = np.zeros((1920, 1080), np.float32); m[980:986] = g; F = blend(F, (m * 255).astype(np.uint8), YEL, 0.9)
    return vignette(F, 0.30)
# 10) KEMUDAHAN — dron 4E71 (padang bola) penuh -> skrin belah: + jalan tar (padang-bola-v3 6.5 s+, aras tanah)
T_FA0 = s2o(77.40); T_SPL = s2o(80.20); T_FA1 = s2o(82.38)
def sc_fac(t):
    u = t - T_FA0; A = look(clip('4E71', 2.6 + 0.85 * u), 1.06)
    k = eio((t - T_SPL) / 0.55); hT = int(round(1920 - 955 * k))
    F = np.empty((1920, 1080, 3), np.float32)
    F[:hT] = cover(A, 1080, hT, 0.5, 0.62, 1.0 + 0.06 * c01(u / 5))
    if 1920 - hT > 18:
        B = look(clip('PB3', 6.55 + max(0.0, t - T_SPL)), 1.06); yb = hT + 10
        F[yb:] = cover(B, 1080, 1920 - yb, 0.5, 0.55, 1.12 - 0.04 * c01((t - T_SPL) / 3))
        F[hT:yb] = YEL
    up = (t - s2o(77.90)) / 0.4
    if up > 0:
        yp = 330 * (1 - k) + 300 * k
        F = scrim(F, yp, 120, 0.35 * ss(up)); place(F, 'f_pb', CX, yp, 0.95 * (0.6 + 0.4 * bo(up)), ss(up * 1.6))
    uj = (t - s2o(80.56)) / 0.4
    if uj > 0: F = scrim(F, 1090, 110, 0.35 * ss(uj)); place(F, 'f_jt', CX, 1090, 0.95 * (0.6 + 0.4 * bo(uj)), ss(uj * 1.6))
    return vignette(F, 0.20)
# 11) GERAK ISYARAT — kad UI terapung: MASJID (kiri, tangan kanan ke atas) / PETRON (kanan, tangan kiri ke kanan)
T_GS1 = s2o(87.68); T_GS2 = s2o(90.40); T_GS3 = s2o(90.88)
def fcard(F, k, c, t0, s):
    u = (CUR_T[0] - t0) / 0.42
    if u <= 0: return F
    fy = 6 * np.sin((CUR_T[0] - t0) * 2.1)                             # terapung halus
    F = pulse(F, (c[0] - sz(k, s)[0] / 2 + 60 * s, c[1]), CUR_T[0], t0 + 0.05, YEL, 1, 70 * s) if CUR_T[0] - t0 < 1.0 else F
    return place(F, k, c[0], c[1] + fy + 26 * (1 - eo(u)), s * (0.75 + 0.25 * bo(u, 2.0)), ss(u * 2), blur=4 * (1 - ss(u * 1.5)))
def sc_gest(t):
    if t < T_GS1: s = kf(t, [(T_FA1, 1.03), (T_GS1, 1.07)], eio); F = presenter(o2s(t), s, 540, 1050)
    elif t < T_GS3: s = kf(t, [(T_GS1, 1.12), (T_GS2, 1.15)], eio); F = presenter(o2s(t), s, 540, 1000)
    else: s = kf(t, [(T_GS3, 1.20), (T_RC0, 1.21)], eio); F = presenter(o2s(t), s, 540, 1000)   # punch-in menutup potongan "Semerak"
    sc = min(1.0, 440 / sz('g_mq')[0], 440 / sz('g_pt')[0])
    F = fcard(F, 'g_mq', (60 + sz('g_mq', sc)[0] / 2 + 8, 430), s2o(86.20), sc)
    F = fcard(F, 'g_pt', (960 - sz('g_pt', sc)[0] / 2 - 8, 430), s2o(88.85), sc)
    return F
# 12) IMBAS SEMULA — foto kejiranan (pembingkaian baharu) -> pantai (foto resolusi tinggi, rapat pada laut)
_kj = cv2.imread(V3 + 'kejiranan-v3.jpg'); KJ = cv2.resize(_kj, (1620, 2880), interpolation=cv2.INTER_AREA).astype(np.float32); del _kj
T_RC0 = s2o(92.60); T_RCB = s2o(94.80); T_CT = s2o(103.655)
def sc_kej(t):
    k = (t - T_RC0) / (T_RCB - T_RC0)
    F = look(np.clip(photo_view(KJ, 1.18 + 0.10 * eio(k), 900 - 80 * eio(k), 1150 + 120 * eio(k)), 0, 255).astype(np.uint8), 1.06)
    a = ss((t - T_RC0 - 0.30) / 0.4); F = scrim(F, 330, 110, 0.35 * a)
    if a > 0: place(F, 'tg_kj', CX, 330, 0.95, a, rev=eo((t - T_RC0 - 0.30) / 0.5))
    return vignette(F, 0.25)
def sc_rbeach(t):
    k = (t - T_RCB) / (T_CT - T_RCB); P = PHOTO_HI; h = P.shape[0]
    F = look(np.clip(photo_view(P, 2.05 + 0.12 * eio(k), P.shape[1] / 2, h * 0.17 + h * 0.02 * eio(k)), 0, 255).astype(np.uint8), 1.10, 0.03)
    a = ss((t - T_RCB - 0.25) / 0.4); F = scrim(F, 330, 110, 0.30 * a)
    if a > 0: place(F, 'tg_pt', CX, 330, 0.95, a, rev=eo((t - T_RCB - 0.25) / 0.5))
    return vignette(F, 0.25)
# 13) CTA — presenter, tolak masuk 1.06 -> 1.12, dua baris di atas kepala (kepala min y~575 @1.0)
def sc_cta(t):
    s = kf(t, [(T_CT, 1.06), (DUR, 1.12)], eio); F = presenter(o2s(t), s, 540, 1150, dy=110)   # kepala min y~575 @1.0 -> ~660
    k = fit_s('caA', 'ct2', W=880 / 1.02)
    return stack(F, [('caA', t - s2o(103.70)), ('caB', t - s2o(103.70) - 0.22), ('ct2', t - s2o(104.30))], 600, k, gap=26)

# ---------------- penghalaan + peralihan ----------------
SC = [(0.0, sc_hook), (T_LF0, sc_life), (T_LF1, sc_emo), (T_EM1, sc_loc), (T_LO1, sc_600), (T_RD0, sc_road),
      (T_LD0, sc_land), (T_PR, sc_price), (T_FA0, sc_fac), (T_FA1, sc_gest), (T_RC0, sc_kej), (T_RCB, sc_rbeach), (T_CT, sc_cta)]
# (sempadan, jenis, tempoh) — setiap peralihan berbeza; potongan lompat ucapan berada di dalam B-roll atau ditutup punch-in
TR = {T_LF0: ('zoomthru', 0.36), T_EM1: ('whipup', 0.30), T_LO1: ('dissolve', 0.40), T_RD0: ('pushleft', 0.34),
      T_LD0: ('dive', 0.42), T_PR: ('blurdark', 0.40), T_FA1: ('pushright', 0.30), T_RC0: ('dissolve', 0.30), T_RCB: ('lumadip', 0.36)}
def scene_at(t):
    f = SC[0][1]
    for t0, fn in SC:
        if t >= t0: f = fn
    return f
def transition(kind, A, B, k):
    if kind == 'zoomthru':
        A2 = cv2.GaussianBlur(xf(A, 1 + 0.30 * eio(k), 540, 700), (0, 0), 0.1 + 10 * ss(k)); B2 = cv2.GaussianBlur(xf(B, 1.18 - 0.18 * eo(k), 540, 700), (0, 0), 0.1 + 10 * (1 - ss(k)))
        a = ss((k - 0.25) / 0.5); return A2 * (1 - a) + B2 * a
    if kind == 'dive':
        A2 = xf(A, 1 + 0.45 * eio(k), 540, 900); B2 = xf(B, 0.80 + 0.20 * eo(k), 540, 960)
        a = ss((k - 0.3) / 0.45); F = A2 * (1 - a) + B2 * a; return cv2.GaussianBlur(F, (0, 0), 0.1 + 7 * np.sin(np.pi * k))
    if kind == 'dissolve': a = ss(k); return A * (1 - a) + B * a
    if kind == 'lumadip':
        a = ss(k); w = np.sin(np.pi * k) * 0.35; return (A * (1 - a) + B * a) * (1 - w) + 255 * w
    if kind == 'blurdark':
        a = ss(k); return cv2.GaussianBlur(A, (0, 0), 0.1 + 18 * a) * (1 - a) + B * a
    if kind in ('pushleft', 'pushright', 'whipup'):
        e = eio(k); F = np.empty_like(A)
        if kind == 'whipup':
            off = int(round(1920 * e)); F[:1920 - off] = A[off:]; F[1920 - off:] = B[:off]; return mblur(F, 90 * np.sin(np.pi * k), True)
        off = int(round(1080 * e))
        if kind == 'pushleft': F[:, :1080 - off] = A[:, off:]; F[:, 1080 - off:] = B[:, :off]
        else: F[:, off:] = A[:, :1080 - off]; F[:, :off] = B[:, 1080 - off:]
        return mblur(F, 80 * np.sin(np.pi * k))
    return B

# ---------------- sari kata (Montserrat Bold 55 px, huruf ayat, maks. 2 baris) ----------------
Y = lambda s: '<span class="y">' + s.replace(' ', '&nbsp;') + '</span>'
CUES = [(0.22, 'Pernah tak tuan puan terfikir'), (1.90, f'nak lari daripada kawasan bandar {Y("yang jem?")}'),
        (9.31, f'Nak cari {Y("ketenangan,")}'),
        (13.39, f'biarlah ada waktu untuk {Y("healing,")}'), (14.92, f'boleh pergi {Y("pantai")} ke apa.'),
        (18.17, f'Jom saya realisasikan {Y("impian")}'), (20.01, f'tuan puan tu menjadi {Y("realiti")} tuan puan.'),
        (23.27, f'Di mana kat sini<br>saya ada satu {Y("lot banglo")}'), (25.04, f'tuan puan di {Y("Semerak,")}'),
        (27.62, f'{Y("Tok Bali,")} di mana tanah ni tuan puan,'), (28.94, f'dekat sangat je dengan {Y("Pantai Bisikan Bayu")} tuan puan,'),
        (31.02, f'{Y("600 meter")} je.'),
        (42.10, f'Hanyalah {Y("500 meter")} sahaja'), (43.23, f'daripada {Y("jalan besar")} tuan puan.'),
        (45.34, 'Jadi tanah yang saya nak tunjuk ni'), (47.01, 'kat sini tuan puan,'),
        (49.15, 'Tanah ni berkeluasan'), (50.52, f'{Y("6,081 kaki persegi.")}'),
        (55.47, 'Tuan puan boleh bina<br>rumah di atas'), (56.96, 'tanah ni dengan keluasan bermula'),
        (59.32, f'{Y("1,400 kaki persegi")}<br>dan ke atas.'), (62.53, f'Design tuan puan boleh {Y("custom")} tuan puan.'),
        (66.92, f'Harga {Y("pakej")} bermula'), (68.54, f'{Y("RM388,000")} dan ke atas tuan puan.'),
        (77.50, f'Sebelah ni dah ada {Y("padang bola")} tuan puan,'), (80.26, f'dan dah ada {Y("akses jalan tar")} tuan puan.'),
        (82.85, f'Keluar je daripada<br>{Y("jalan besar,")}'), (85.44, f'ke kanan ada {Y("Masjid Kuala Semerak,")}'),
        (87.78, f'ke kiri ke Besut ni ada pula {Y("Petron Semerak.")}'),
        (92.61, 'So apa lagi tuan puan tunggu?'), (94.48, 'Dah tu duduk kat bandar,'),
        (95.18, f'meh kita duduk kat kawasan {Y("pantai")} pula.'), (103.66, None)]   # CTA: tipografi CTA meliputi ucapan (tiada sari kata berganda)
_sil = np.load('work/db10.npy') < -45
ONS = [i / 100 for i in range(4, len(_sil)) if not _sil[i] and _sil[i - 4:i].all()]
def snap_cue(w):
    if not _sil[int(round(w * 100))]: return w
    c = [o for o in ONS if w <= o <= w + 0.70]; return c[0] if c else w
CUES = [(snap_cue(w), x.replace('tuan puan', 'tuan&nbsp;puan') if x else x) for w, x in CUES]
CO = [(s2o(ts), j) for j, (ts, _) in enumerate(CUES)]
def subs(F, t):
    cur = None
    for j, (o, jj) in enumerate(CO):
        if o <= t + 1e-6: cur = (j, o)
    if cur is None or CUES[cur[0]][1] is None: return F
    j, o = cur; end = CO[j + 1][0] if j + 1 < len(CO) else DUR
    ts = CUES[j][0]; seg_end = next((s2o(b) for a, b, _ in K if a - 1e-6 <= ts <= b + 1e-6), DUR)
    if j + 1 < len(CO) and end - o > 4.5: end = min(end, seg_end + 0.05)
    if t >= end: return F
    u = (t - o) / 0.14; a = min(ss(u * 1.3), ss((end - t) / 0.08))
    return place(F, ('sub', j), CX, 1445, 0.92 + 0.08 * bo(u, 2.2), a, ay=1.0)

def frame(t):
    CUR_T[0] = t
    for tb, (kind, d) in TR.items():
        if tb - d / 2 <= t < tb + d / 2:
            k = (t - (tb - d / 2)) / d; A = scene_at(tb - 1e-3)(t); B = scene_at(tb + 1e-3)(t); F = transition(kind, A, B, k); break
    else: F = scene_at(t)(t)
    F = subs(F, t)
    return np.clip(F, 0, 255).astype(np.uint8)

# ---------------- audio dialog (asal, potongan bersih, fade 15 ms) ----------------
def build_audio(path='work/dialog_v41.wav'):
    if os.path.exists(path): return path
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'assets/src/raw-presenter-v4.mov', '-ac', '2', '-ar', '48000', '-f', 'f32le', '-'],
                                     capture_output=True).stdout, np.float32).reshape(-1, 2)
    out = []; n = int(0.015 * 48000); ramp = np.linspace(0, 1, n)[:, None]
    for x, y, _ in K:
        seg = a[int(round(x * 48000)):int(round(y * 48000))].copy(); seg[:n] *= ramp; seg[-n:] *= ramp[::-1]; out.append(seg)
    o = np.concatenate(out); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '48000', '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', path],
                                            input=o.tobytes(), check=True)
    return path

IDS = (['hkA', 'hk1a', 'hk1b', 'hkC', 'hkD', 'caA', 'caB', 'hk2', 'md1', 'md2', 'im1', 'im2', 'pin', 'lc1', 'lc2', 'lb_pb', 'lb_jl', 'lot', 'lb_kl', 'm565', 'rb1', 'rb2', 'rb3',
        'disc', 'dc1', 'dc2', 'pr1', 'pr2', 'pr3', 'f_pb', 'f_jt', 'g_mq', 'g_pt', 'tg_kj', 'tg_pt', 'ct1', 'ct2']
       + [f'n600_{v}' for v in V600] + [f'n500_{v}' for v in V500] + [f'n6081_{v}' for v in V6081] + [f'rm_{v}' for v in VRM])
if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; full = '--full' in sys.argv
    name = args[0]; R_ = [(float(args[i]), float(args[i + 1])) for i in range(1, len(args), 2)]
    build_sprites(IDS, [c or '.' for _, c in CUES]); dia = build_audio()
    aud = 'work/mix_v41.wav' if os.path.exists('work/mix_v41.wav') else dia
    W_, H_ = (1080, 1920) if full else (720, 1280)
    parts = []
    for j, (o0, o1) in enumerate(R_):
        n0, n1 = int(round(o0 * FPS)), int(round(min(o1, DUR) * FPS)); vp = f'work/{name}_{j}_v.mp4'
        enc = ['-c:v', 'libx264', '-preset', 'slow', '-crf', '14'] if full else ['-c:v', 'libx264', '-preset', 'medium', '-crf', '18']
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W_}x{H_}', '-r', str(FPS), '-i', '-',
                               '-ss', f'{n0 / FPS:.4f}', '-t', f'{(n1 - n0) / FPS:.4f}', '-i', aud, '-map', '0:v', '-map', '1:a',
                               *enc, '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                               '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-shortest', '-movflags', '+faststart', vp], stdin=subprocess.PIPE)
        for n in range(n0, n1):
            F = frame(n / FPS)
            if not full: F = cv2.resize(F, (W_, H_), interpolation=cv2.INTER_AREA)
            ff.stdin.write(F.tobytes())
            if (n - n0) % 60 == 0: print(name, j, n - n0, '/', n1 - n0, flush=True)
        ff.stdin.close(); ff.wait(); parts.append(vp)
    out = f'renders/{name}-{W_}x{H_}-{FPS}fps.mp4'
    if len(parts) == 1: os.replace(parts[0], out)
    else:
        open('work/concat.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/concat.txt', '-c', 'copy', out], check=True)
    bad = [l for l in LOG if l[1] < 60 - 2 or l[3] > 1020 + 2 or (l[3] > 960 + 2 and l[4] > 700) or l[2] < 220 - 2 or l[4] > 1470 + 2]
    json.dump(LOG, open(f'work/{name}_log.json', 'w'))
    print('SIAP', out, '| luar zon selamat:', len(bad), sorted(set(b[0] for b in bad)))
