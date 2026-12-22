# Tanah Aziz V3 — "Interactive Architectural Documentary". Komposit: presenter V3 (1080x1920 asal) + dron V1/V2 + peta vektor
# (dilukis semula daripada geometri disahkan; imej rujukan TIDAK dimasukkan) + tipografi sprite + gerak isyarat dijejak.
# Guna: python3 data/v3_render.py NAMA src0 src1 [src0 src1 ...] [--full]
#   Julat dalam masa SUMBER (diterjemah ke garis masa output). Tanpa --full: pratonton 720x1280 25 fps.
import cv2, numpy as np, json, subprocess, sys, os, hashlib
sys.path.insert(0, 'data')
from v3_edl import keep
V1 = '../tanah-aziz/'; S = V1 + 'assets/src/'
os.makedirs('work/spr', exist_ok=True); os.makedirs('renders', exist_ok=True)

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
def win(t, a, b, fi=0.18, fo=0.18):                           # kelegapan masuk/keluar
    return min(ss((t - a) / fi), ss((b - t) / fo)) if fi > 0 else ss((b - t) / fo)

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
PR = Reader('assets/src/raw-presenter-v3.mov')
MR = [(0.00, 4.40), (34.90, 39.20), (44.50, 48.00), (66.40, 75.80), (61.40, 65.40), (88.00, 94.80)]
MAT = {r: Reader(f'work/matte/m_{r[0]:.2f}_{r[1]:.2f}.mkv') for r in MR}
def matte(isrc):
    for (a, b), R in MAT.items():
        i0 = int(round(a * 25))
        if i0 <= isrc < int(round(b * 25)): return R.get(isrc - i0)[:, :, 0].astype(np.float32) / 255
    return None
CL = {'1A84': (S + 'copy_1A8470FB-2871-4F82-B9B1-7FA7323142DA.MOV', 62.5), '4B3E': (S + 'copy_4B3ECF52-57B4-4209-9601-82608FB106D4.MOV', 50)}
DR = {k: Reader(v[0]) for k, v in CL.items()}
def drone(c, t): return DR[c].get(int(round(t * CL[c][1])))

LUT = (255 * np.clip((np.arange(256) / 255.0 - 0.5) * 1.06 + 0.5, 0, 1)).astype(np.uint8)
def look(f, sat=1.05):
    f = cv2.LUT(f, LUT); h = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32); h[:, :, 1] = np.clip(h[:, :, 1] * sat, 0, 255)
    return cv2.cvtColor(h.astype(np.uint8), cv2.COLOR_HSV2BGR)
def xf(img, s, ax=540, ay=960, dx=0, dy=0, interp=cv2.INTER_CUBIC, size=(1080, 1920)):
    M = np.float32([[s, 0, ax * (1 - s) + dx], [0, s, ay * (1 - s) + dy]])
    return cv2.warpAffine(img, M, size, flags=interp, borderMode=cv2.BORDER_REFLECT)
def presenter(isrc, s=1.0, ax=540, ay=960, dx=0, dy=0):
    """Presenter 1080 asal, punch-in 1.05-1.20 sahaja. Pulangkan (BGR float, matte atau None)."""
    dx = float(np.clip(dx, -(1080 - ax) * (s - 1), ax * (s - 1))); dy = float(np.clip(dy, -(1920 - ay) * (s - 1), ay * (s - 1)))
    f = look(xf(PR.get(isrc), s, ax, ay, dx, dy)).astype(np.float32); a = matte(isrc)
    if a is not None: a = xf(a, s, ax, ay, dx, dy, cv2.INTER_LINEAR)
    return f, a

# ---------------- sprite ----------------
SP = {}; INK = {}
HTMLH = hashlib.md5(open('design/v3_sprites.html', 'rb').read()).hexdigest()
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
        subprocess.run(['node', 'design/v3_shoot.js', 'work/spr/jobs.json'], check=True,
                       env=dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g'], text=True).strip()))
    for k, p in list(SP.items()):
        im = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
        ys, xs = np.where(im[:, :, 3] > 0.004); im = im[max(0, ys.min() - 2):ys.max() + 3, max(0, xs.min() - 2):xs.max() + 3]
        im[:, :, :3] *= im[:, :, 3:]
        yy, xx = np.where(im[:, :, 3] > 0.5); INK[k] = (xx.min(), yy.min(), xx.max() + 1, yy.max() + 1); SP[k] = im
def clampc(k, p, s):
    hw, hh = sz(k, s); return float(np.clip(p[0], 60 + hw, 960 - hw)), float(np.clip(p[1], 222 + hh, 1468 - hh))
def sz(k, s=1.0): x0, y0, x1, y1 = INK[k]; return (x1 - x0) * s / 2, (y1 - y0) * s / 2
LOG = []
def place(dst, k, x, y, s=1.0, a=1.0, ax=0.5, ay=0.5, rot=0.0, blur=0, rev=None):
    if a <= 0.003 or s <= 0.01: return dst
    sp = SP[k]
    if rev is not None:
        sp = sp.copy(); w = sp.shape[1]; e = int((w + 18) * c01(rev)); sp *= np.clip((e - np.arange(w)) / 18.0, 0, 1)[None, :, None]
    if blur > 0: sp = cv2.GaussianBlur(sp, (0, 0), blur)
    h, w = sp.shape[:2]; sc = s / 2.0; ix0, iy0, ix1, iy1 = INK[k]; oxk, oyk = ix0 + ax * (ix1 - ix0), iy0 + ay * (iy1 - iy0)
    if sc < 0.75:
        sp = cv2.resize(sp, (max(1, int(w * sc / 0.75)), max(1, int(h * sc / 0.75))), interpolation=cv2.INTER_AREA)
        oxk, oyk = oxk * sp.shape[1] / w, oyk * sp.shape[0] / h; h, w = sp.shape[:2]; sc2 = 0.75
    else: sc2 = sc
    th = np.deg2rad(rot); c, s_ = np.cos(th) * sc2, np.sin(th) * sc2
    M = np.float32([[c, -s_, x - (c * oxk - s_ * oyk)], [s_, c, y - (s_ * oxk + c * oyk)]])
    cor = np.array([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1]], np.float32) @ M.T
    x0, y0 = int(max(0, np.floor(cor[:, 0].min()) - 2)), int(max(0, np.floor(cor[:, 1].min()) - 2))
    x1, y1 = int(min(1080, np.ceil(cor[:, 0].max()) + 2)), int(min(1920, np.ceil(cor[:, 1].max()) + 2))
    if x1 <= x0 or y1 <= y0: return dst
    M[0, 2] -= x0; M[1, 2] -= y0
    o = cv2.warpAffine(sp, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    al = o[:, :, 3:] * a; dst[y0:y1, x0:x1] = dst[y0:y1, x0:x1] * (1 - al) + o[:, :, :3] * 255 * a
    if a > 0.5 and not (isinstance(k, str) and k.startswith('m_')):            # audit zon selamat (dakwat)
        w_, h_ = (ix1 - ix0) * s / 2, (iy1 - iy0) * s / 2
        LOG.append((str(k), x - ax * w_, y - ay * h_, x + (1 - ax) * w_, y + (1 - ay) * h_))
    return dst
CX = float(os.environ.get('V3_CX', 540))                      # pusat mendatar komposisi sebenar (1080 -> 540; 720 -> 360)
YEL = np.array([61, 200, 255], np.float32); WHT = np.array([255, 255, 255], np.float32)
INKC = np.array([24, 19, 15], np.float32)                     # kertas peta #0F1318

# ---------------- primitif lukisan vektor ----------------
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
def line(F, P, col, th, a=1.0, prog=1.0, closed=False):
    P = np.asarray(P, np.float32)
    if closed: P = np.vstack([P, P[:1]])
    P = trunc(P, prog)
    if len(P) < 2 or a <= 0.003: return F
    m = _mask(); cv2.polylines(m, [np.round(P * 8).astype(np.int32)], False, 255, max(1, int(round(th))), cv2.LINE_AA, shift=3)
    return blend(F, m, col, a)
def dashed(F, P, col, th, a=1.0, dash=18, gap=12, prog=1.0):
    P = trunc(np.asarray(P, np.float32), prog)
    if len(P) < 2: return F
    L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; m = _mask(); s = 0.0
    while s < L[-1]:
        seg = trunc(P, min(1, (s + dash) / L[-1])); seg = seg[np.r_[np.searchsorted(L, s, 'right') - 1:len(seg)]]
        q = trunc(P, s / L[-1])[-1]; seg = np.vstack([q, seg[1:]]) if len(seg) > 1 else np.vstack([q, seg])
        cv2.polylines(m, [np.round(seg * 8).astype(np.int32)], False, 255, max(1, int(th)), cv2.LINE_AA, shift=3); s += dash + gap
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
def shadow_rect(F, x0, y0, x1, y1, r=28, a=0.45, blur=22):
    m = np.zeros((1920, 1080), np.float32); cv2.rectangle(m, (int(x0), int(y0 + 10)), (int(x1), int(y1 + 16)), 1.0, -1)
    m = cv2.GaussianBlur(m, (0, 0), blur)[:, :, None] * a; F *= (1 - m); return F
def rr_mask(w, h, r):
    m = np.zeros((h, w), np.uint8); r = int(r)
    cv2.rectangle(m, (r, 0), (w - r, h), 255, -1); cv2.rectangle(m, (0, r), (w, h - r), 255, -1)
    for cx, cy in [(r, r), (w - r - 1, r), (r, h - r - 1), (w - r - 1, h - r - 1)]: cv2.circle(m, (cx, cy), r, 255, -1, cv2.LINE_AA)
    return m.astype(np.float32)[:, :, None] / 255
def panel(F, img, rect, a=1.0, r=28, border=0.0):
    """Tampal img (sudah bersaiz rect) dalam bingkai bucu bulat + bayang + garis tepi nipis."""
    x0, y0, x1, y1 = [int(round(v)) for v in rect]; w, h = x1 - x0, y1 - y0
    if w < 8 or h < 8 or a <= 0.003: return F
    if img.shape[:2] != (h, w): img = cv2.resize(img, (w, h), interpolation=cv2.INTER_LINEAR).astype(np.float32)
    F = shadow_rect(F, x0, y0, x1, y1, a=0.4 * a)
    m = rr_mask(w, h, min(r, w // 2, h // 2)) * a
    X0, Y0, X1, Y1 = max(0, x0), max(0, y0), min(1080, x1), min(1920, y1)
    if X1 <= X0 or Y1 <= Y0: return F
    mm = m[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]; ii = img[Y0 - y0:Y1 - y0, X0 - x0:X1 - x0]
    F[Y0:Y1, X0:X1] = F[Y0:Y1, X0:X1] * (1 - mm) + ii * mm
    if border > 0:
        bm = np.zeros((1920, 1080), np.uint8); rr = int(max(1, min(r, w // 2, h // 2)))
        P = np.vstack([np.array([x1 - rr, y1 - rr]) + cv2.ellipse2Poly((0, 0), (rr, rr), 0, 0, 90, 10), np.array([x0 + rr, y1 - rr]) + cv2.ellipse2Poly((0, 0), (rr, rr), 0, 90, 180, 10),
                       np.array([x0 + rr, y0 + rr]) + cv2.ellipse2Poly((0, 0), (rr, rr), 0, 180, 270, 10), np.array([x1 - rr, y0 + rr]) + cv2.ellipse2Poly((0, 0), (rr, rr), 0, 270, 360, 10)])
        cv2.polylines(bm, [P.astype(np.int32)], True, 255, 2, cv2.LINE_AA); F = blend(F, bm, WHT, 0.35 * a * border)
    return F
def cover(img, w, h, cx=0.5, cy=0.5, zoom=1.0):
    ih, iw = img.shape[:2]; s = max(w / iw, h / ih) * zoom
    M = np.float32([[s, 0, w / 2 - s * iw * cx], [0, s, h / 2 - s * ih * cy]])
    return cv2.warpAffine(img, M, (int(w), int(h)), flags=cv2.INTER_AREA if s < 1 else cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
def grid_bg(F, step=60, a=0.06, off=(0, 0)):
    m = _mask()
    for x in np.arange(off[0] % step, 1080, step): cv2.line(m, (int(x), 0), (int(x), 1919), 255, 1)
    for y in np.arange(off[1] % step, 1920, step): cv2.line(m, (0, int(y)), (1079, int(y)), 255, 1)
    return blend(F, m, WHT, a)
def paper(): F = np.empty((1920, 1080, 3), np.float32); F[:] = INKC; return F

# ---------------- data geometri (disahkan V1) ----------------
G = json.load(open(V1 + 'work/f1a/anchor_gcp_4B3E_0.json')); H = np.array(G['H'], np.float64); H /= H[2, 2]; HI = np.linalg.inv(H)
VF = np.load(V1 + 'work/f1a/VF_copy_4B3E.npy')                       # sempadan PT 9324 dijejak, 50 fps
pt = lambda P, M: cv2.perspectiveTransform(np.asarray(P, np.float64).reshape(-1, 1, 2), M).reshape(-1, 2)
LOT_D0 = np.array(G['poly'], np.float64); LOT_R = pt(LOT_D0, HI)       # sempadan dalam koordinat rujukan (dari poligon GCP)
GT = [cv2.findHomography(VF[0].astype(np.float64), VF[i].astype(np.float64))[0] for i in range(len(VF))]
def Gd(t):                                                             # bingkai-0 dron -> bingkai t (interpolasi linear antara indeks)
    x = c01(t * 50 / (len(VF) - 1)) * (len(VF) - 1); i = int(x); r = x - i; j = min(i + 1, len(VF) - 1)
    M = GT[i] * (1 - r) + GT[j] * r; return M / M[2, 2]
# Geometri peta dalam koordinat rujukan (941x1672), dijejak daripada imej rujukan sebagai DATA sahaja
ROADS = [(np.array([(0, 1166), (941, 1174)], float), 30), (np.array([(317, 1166), (316, 800), (320, 748), (337, 716), (366, 699), (410, 694), (690, 692)], float), 24)]
LOTS = {'73': [(327, 751), (504, 751), (504, 923), (331, 923)], '72': [(504, 751), (689, 751), (689, 923), (515, 923)],
        '70': [(515, 923), (689, 923), (696, 1104), (515, 1104)]}
PADANG = np.array([(261, 547), (261, 1060), (237, 1096), (7, 1096)], float)
LABELS = [('m_sj', (540, 676), 0), ('m_sj', (300, 960), -90), ('m_sj', (560, 1193), 0), ('m_pb', (140, 860), -58),
          ('m_73', (418, 838), -58), ('m_72', (598, 838), -58), ('m_70', (606, 1016), -58)]
LOT_C = LOT_R.mean(0)
def offset(P, d):
    P = np.asarray(P, float); n = np.zeros_like(P)
    for i in range(len(P)):
        a, b = P[max(0, i - 1)], P[min(len(P) - 1, i + 1)]; v = (b - a) / (np.linalg.norm(b - a) + 1e-9); n[i] = (-v[1], v[0])
    return P + n * d
A_H, _ = cv2.estimateAffinePartial2D(LOT_R.astype(np.float32), LOT_D0.astype(np.float32))
TH_H = np.degrees(np.arctan2(A_H[1, 0], A_H[0, 0])); S_H = float(np.hypot(A_H[0, 0], A_H[1, 0])); C_H = pt([LOT_C], H)[0]
def sim(theta, s, c):
    th = np.radians(theta); R = np.array([[np.cos(th), -np.sin(th)], [np.sin(th), np.cos(th)]]) * s
    M = np.eye(3); M[:2, :2] = R; M[:2, 2] = np.asarray(c) - R @ LOT_C; return M

# ---------------- sari kata ----------------
CUES = [(0.38, 'Kalau takut dilambung ombak,'), (2.12, 'jangan berumah di pantai,'), (3.56, 'tapi kalau takut hadap jem,'),
        (6.12, 'baiklah bina rumah di pantai pula tuan puan.'), (8.34, 'Haa, hari ni Abe ada di tanah'),
        (10.45, 'dekat dengan <span class="y">Pantai Bisikan Bayu</span> tuan puan,'),
        (14.30, 'di mana kita ada di <span class="y">Semerak, Tok Bali</span> sekarang ni,'),
        (16.69, 'Abe ada satu <span class="y">lot banglo</span>'), (18.01, 'untuk dibina rumah bersama'),
        (19.66, '<span class="y">pakej bina rumah</span>'), (20.60, 'bersama <span class="y">Mahligai Idaman.</span>'),
        (22.69, 'Tanahnya kat sini,'), (24.78, 'berkeluasan <span class="y">6,081 kaki persegi</span> tuan puan,'),
        (27.62, 'di mana tuan puan boleh bina rumah'), (29.66, 'berkeluasan bermula <span class="y">1,400</span>'),
        (31.89, '<span class="y">kaki persegi</span> dan ke atas.'), (33.88, 'Design boleh custom.'),
        (35.07, 'Yang best ni tuan puan,'), (36.47, 'tanah ni bersebelahan dengan <span class="y">padang bola.</span>'),
        (39.86, 'Haa, ni anak-anak boleh <span class="y">main bola</span>'), (41.40, 'tuan puan lepas ni.'),
        (44.97, 'Dah akses <span class="y">jalan tar,</span>'), (46.79, 'tuan puan boleh tengok.'),
        (48.35, 'Haa, dan kalau tuan puan nak pergi ke'), (50.00, '<span class="y">Pantai Bisikan Bayu</span> tu, dekat sangat tuan puan.'),
        (52.82, '<span class="y">600 meter</span> je tuan puan.'), (59.97, 'Nanti kita tunjuk kat drone nanti.'),
        (61.47, 'Dan kalau ke <span class="y">jalan besar</span> tuan puan,'), (63.10, 'hanya <span class="y">500 meter</span> sahaja tuan puan.'),
        (66.68, 'Dan kalau tuan puan ke kanan,'), (68.28, 'akan jumpa <span class="y">Masjid Kuala Semerak</span> tuan puan.'),
        (71.43, 'Kalau ke kiri pulak,'), (72.30, 'menghala ke Besut tu,'), (73.37, 'akan jumpalah <span class="y">PETRON Semerak</span> tuan puan.'),
        (76.22, 'Tanah ni memang comel tuan puan.'), (78.76, 'Dah dikelilingi kejiranan.'), (85.67, 'Depan ni pun dah ada rumah-rumah.'),
        (88.08, 'Banyak kemudahan yang ada kat sini tuan puan.'), (90.13, 'So, tuan puan'), (91.00, None)]   # CTA: tiada sari kata berganda
_sil = np.load('work/db10.npy') < -45
ONS = [i / 100 for i in range(4, len(_sil)) if not _sil[i] and _sil[i - 4:i].all()]      # onset ucapan selepas >=40 ms senyap
def snap_cue(w):
    """Masa Whisper dalam ucapan -> kekal; jatuh dalam senyap (hanyut awal) -> onset ucapan seterusnya (<=0.7 s)."""
    if not _sil[int(round(w * 100))]: return w
    c = [o for o in ONS if w <= o <= w + 0.70]; return c[0] if c else w
CUES = [(snap_cue(w), x) for w, x in CUES]
CO = [(s2o(ts), j) for j, (ts, _) in enumerate(CUES)]
def subs(F, t):
    cur = None
    for j, (o, jj) in enumerate(CO):
        if o <= t + 1e-6: cur = (j, o)
    if cur is None: return F
    j, o = cur; end = CO[j + 1][0] if j + 1 < len(CO) else DUR
    if CUES[j][1] is None: return F
    ts = CUES[j][0]; seg_end = next((s2o(b) for a, b, _ in K if a <= ts <= b), DUR)
    if j + 1 < len(CO) and CUES[j + 1][0] - ts > 4.5: end = min(end, seg_end + 0.02)
    if t >= end: return F
    u = (t - o) / 0.16; a = min(ss(u), ss((end - t) / 0.08))
    return place(F, ('sub', j), CX, 1392, 0.96 + 0.04 * eo(u), a)

# ---------------- adegan ----------------
HAND = {k: np.array(v) for k, v in json.load(open('work/hands.json')).items()}
def hand(n, ts, lag=0.0):
    P = HAND[n]; t = ts - lag; return np.array([np.interp(t, P[:, 0], P[:, 1]), np.interp(t, P[:, 0], P[:, 2])])
def comp_matte(F, P, a, k=1.0):
    if a is None: return F
    a = a[:, :, None] * k; return F * (1 - a) + P * a

def sc_hook(ts, t):
    s = kf(ts, [(0.34, 1.12), (4.30, 1.06)], eo); P, a = presenter(int(round(ts * 25)), s, 540, 1150)
    F = P.copy()
    # V3.1: hook DI ATAS kepala (kepala tertinggi y~672 sepanjang 4 s -> dasar kumpulan y<=630), tiada pertindihan dengan presenter.
    # Lebar dakwat maksimum 860 px (pusat komposisi CX=540, jidar kiri/kanan sama) termasuk overshoot pop (<=1.5%) dan zum keyframe (<=2%).
    z = 1.0 + 0.02 * eo(t / 4.0); W0 = 860 / (1.015 * 1.02)
    s1 = W0 / sz('hk1')[0] * z; s2 = W0 / sz('hk2')[0] * z
    u1 = t / 0.40; u2 = (t - s2o(2.05)) / 0.40; ex = ss((t - 3.70) / 0.30)
    h1, h2 = sz('hk1', s1)[1], sz('hk2', s2)[1]; yb = 628; y2 = yb - h2 / 2; y1 = y2 - h2 / 2 - 24 - h1 / 2
    place(F, 'hk1', CX, y1 - 14 * ex + 18 * (1 - eo(u1)), s1 * (0.62 + 0.38 * bo(u1, 0.9)), ss(u1 * 1.6) * (1 - ex))
    place(F, 'hk2', CX, y2 - 14 * ex + 18 * (1 - eo(u2)), s2 * (0.62 + 0.38 * bo(u2, 0.9)), ss(u2 * 1.6) * (1 - ex))
    return F

def map_frame(tau):
    """Peta vektor -> realiti (tau = masa sejak mula peralihan, 0..~3.5 s)."""
    u = eio((tau - 1.50) / 1.40)
    s0 = 1.55 * (1 + 0.30 * (1 - eo((tau - 0.10) / 0.85)))
    th = TH_H * u; sc = s0 + (S_H - s0) * u; c = np.array([560, 1000]) * (1 - u) + C_H * u
    M = sim(th, sc, c); w = ss((u - 0.55) / 0.45); M = (1 - w) * M + w * H; M /= M[2, 2]
    F = paper()
    # dron 4B3E dikunci pada peta (W = M . H^-1)
    da = ss((tau - 1.90) / 0.75)
    if da > 0:
        td = max(0.0, (tau - 2.90) * 0.5); Dm = Gd(td); D = drone('4B3E', td)
        if td > 0: M = Dm @ H                                           # selepas jajaran: ikut jejak V1
        W = M @ HI @ np.linalg.inv(Dm)
        img = cv2.warpPerspective(look(D), W, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT).astype(np.float32)
        val = cv2.warpPerspective(np.full(D.shape[:2], 255, np.uint8), W, (1080, 1920), flags=cv2.INTER_LINEAR)
        val = cv2.GaussianBlur(val, (0, 0), 6).astype(np.float32)[:, :, None] / 255 * da
        F = F * (1 - val) + img * val
    pa = 1 - ss((tau - 2.05) / 0.80)                                    # kertas memudar -> realiti
    if pa > 0: F = grid_overlay(F, M, 0.07 * pa)
    la = 1 - ss((tau - 2.35) / 0.55)                                    # garis konteks pudar selepas jajaran
    for P, wd in ROADS:
        for sgn in (-1, 1): line(F, pt(offset(P, sgn * wd / 2), M), WHT, 3, 0.85 * la, prog=eo((tau - 0.20) / 0.85))
    for j, (k, P) in enumerate(LOTS.items()): line(F, pt(P, M), WHT, 2.5, 0.7 * la, prog=eo((tau - 0.35 - 0.08 * j) / 0.7), closed=True)
    dashed(F, pt(PADANG, M), WHT, 3, 0.8 * la, prog=eo((tau - 0.30) / 0.8))
    lb = 1 - ss((tau - 1.45) / 0.35)
    for j, (k, p, ang) in enumerate(LABELS):
        q = pt([p], M)[0]; uu = (tau - 0.65 - 0.07 * j) / 0.35
        place(F, k, q[0], q[1], 0.9 * (0.6 + 0.4 * bo(uu)) * sc / 1.55, ss(uu * 1.5) * lb, rot=ang + th)
    # PT 9324
    L = pt(LOT_R, M); pr = (tau - 0.70) / 0.70
    fill(F, L, YEL, 0.20 * ss((tau - 1.15) / 0.4))
    line(F, L, YEL, 7, 1.0, prog=eo(pr), closed=True)
    for j, q in enumerate(L):
        uu = (tau - 0.70 - 0.12 * j) / 0.3; dot(F, q, 9 * bo(uu), WHT, ss(uu * 2), ring=YEL, ring_th=4)
    cl = pt([LOT_C], M)[0]; uu = (tau - 1.25) / 0.35
    place(F, 'm_lot', cl[0], cl[1], 0.9 * (0.6 + 0.4 * bo(uu)), ss(uu * 1.6))
    return F
def grid_overlay(F, M, a, step=40):
    if a <= 0.003: return F
    m = _mask(); xs = np.arange(-400, 1400, step); ys = np.arange(-200, 1900, step)
    for x in xs: P = pt([(x, -200), (x, 1900)], M); cv2.line(m, tuple(np.round(P[0] * 8).astype(int)), tuple(np.round(P[1] * 8).astype(int)), 255, 1, cv2.LINE_AA, 3)
    for y in ys: P = pt([(-400, y), (1400, y)], M); cv2.line(m, tuple(np.round(P[0] * 8).astype(int)), tuple(np.round(P[1] * 8).astype(int)), 255, 1, cv2.LINE_AA, 3)
    return blend(F, m, WHT, a)

def sc_map(ts, t):
    tau = ts - 4.30
    if tau < 0.50:                                                     # zum menembusi presenter -> peta
        s = 1.06 + 0.30 * ei2(tau / 0.50); P, _ = presenter(int(round(ts * 25)), min(s, 1.20), 540, 1000)
        if s > 1.20: P = xf(P, s / 1.20, 540, 1000)
        P = cv2.GaussianBlur(P, (0, 0), 0.1 + 14 * ss(tau / 0.5))
        Mf = map_frame(tau); k = ss((tau - 0.15) / 0.35); F = P * (1 - k) + Mf * k
    else: F = map_frame(tau)
    if tau > 3.63:                                                     # keluar: zum ke lot -> potong ke presenter (seg tamat 8.18)
        z = 1 + 0.18 * ei2((tau - 3.63) / 0.25); cl = pt([LOT_C], Gd(max(0, (tau - 2.9) * .5)) @ H)[0]; F = xf(F, z, cl[0], cl[1])
    return F
ei2 = lambda x: c01(x) ** 2

def loc_tag(F, ts):
    if 14.40 <= ts <= 16.2: u = (ts - 14.45) / 0.4; place(F, 'loc', CX, 300, 0.95, ss(u) * ss((16.1 - ts) / 0.2), rev=eo(u))
    return F
def sc_pres(ts, t):
    o = s2o(8.32); s = kf(t, [(o, 1.20), (o + 0.40, 1.08), (s2o(13.5), 1.12)], eo)
    F, _ = presenter(int(round(ts * 25)), s, 540, 1050)
    return loc_tag(F, ts)

# --- PANTAI (aset produksi baharu, dron DJI 2026-12-10): video udara bergerak ke arah laut + foto udara (600 M) ---
BV = Reader('assets/src/pantai-video-v3.mov'); BV_FPS = 62.5
_ph = cv2.imread('assets/src/pantai-udara-v3.jpg')                     # 2427x4314 (9:16) -> skala seragam, tiada regangan
PHOTO = cv2.resize(_ph, (1620, 2880), interpolation=cv2.INTER_AREA).astype(np.float32); del _ph
B_IN = 11.12; B_OUT = 16.60; XD = 0.32                                 # potong dalam jeda "dekat | dengan Pantai..." (10.91-11.32)
P_IN = 49.95; P_OUT = 54.14; CARD600 = 52.82                           # jeda sebelum "...Pantai Bisikan Bayu tu" -> hujung segmen
def cross_zoom(A, B, k):
    """Peralihan zum-tembus ringkas: presenter tolak masuk + dron mendap dari 1.10, larut silang."""
    A2 = xf(A, 1 + 0.18 * eio(k), 540, 820); B2 = xf(B, 1.10 - 0.10 * eo(k), 540, 820); a = ss(k)
    return A2 * (1 - a) + B2 * a
def sc_beach(ts, t):
    t0 = s2o(B_IN); fb = 0.35 + (t - t0)                               # masa nyata (tanpa gerak perlahan), 0.35-5.83 s
    D = look(BV.get(int(round(fb * BV_FPS)))).astype(np.float32)
    D = xf(D, kf(t - t0, [(0, 1.0), (s2o(B_OUT) - t0, 1.06)], eio), 540, 700)   # tolak perlahan ke arah pantai
    if t < t0 + XD: P = sc_pres(o2s(t), t); D = cross_zoom(P, D, (t - t0) / XD)
    if 14.40 <= ts <= 16.2:                                            # bayang lembut atas langit/laut cerah -> tag lokasi kekal mudah dibaca
        a = ss((ts - 14.40) / 0.4) * ss((16.1 - ts) / 0.2) * 0.38; y = np.arange(1920, dtype=np.float32)
        g = np.exp(-((y - 300) / 120) ** 2)[:, None, None] * a; D = D * (1 - g)
    return loc_tag(D, ts)
def sc_600(ts, t):
    t0 = s2o(P_IN); t1 = s2o(P_OUT); k = (t - t0) / (t1 - t0)
    z = 1.25 + 0.20 * eio(k)
    # pembingkaian berbeza daripada video awal: rapat pada laut + hutan ru (bahagian atas foto), tolak perlahan ke garisan pantai
    S = 1080 / 1620 * z; ay = 1300 - 320 * eio(k); hh = 960 / S; ay = float(np.clip(ay, hh, 2880 - hh))   # tiada tepi kosong
    M = np.float32([[S, 0, 540 - S * 810], [0, S, 960 - S * ay]])
    D = cv2.warpAffine(PHOTO, M, (1080, 1920), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    D = look(np.clip(D, 0, 255).astype(np.uint8)).astype(np.float32)
    if t < t0 + XD: P = sc_pres(o2s(t), t); a = ss((t - t0) / XD); D = P * (1 - a) + D * a
    u = (ts - CARD600) / 0.45
    if u > 0: place(D, 'p600', CX, 360, 0.95 * (0.6 + 0.4 * bo(u)), ss(u * 1.6))
    return D

# --- PAKEJ BINA RUMAH BERSERTA TANAH: multi-panel (presenter | tanah sebenar | rumah konsep) ---
RP = (44, 236, 524, 958); RL = (556, 236, 1036, 588); RH = (556, 606, 1036, 958)
def house_lines(yaw, roof='gable', grow=1.0):
    """Model rumah GENERIK (ilustrasi konsep): tapak 10x13 m, dinding 3.2 m, bumbung 5.6 m. Pulangkan senarai (titik3D, kumpulan)."""
    W, D, Hh, R = 5.0 * grow, 6.5 * grow, 3.2, 5.6
    b = [(-W, -D), (W, -D), (W, D), (-W, D)]; E = []
    E += [([(x, y, 0) for x, y in b] + [(b[0][0], b[0][1], 0)], 'base')]
    E += [([(x, y, 0), (x, y, Hh)], 'wall') for x, y in b]
    E += [([(x, y, Hh) for x, y in b] + [(b[0][0], b[0][1], Hh)], 'eave')]
    if roof == 'gable':
        E += [([(0, -D, R), (0, D, R)], 'ridge'), ([(-W, -D, Hh), (0, -D, R), (W, -D, Hh)], 'roof'), ([(-W, D, Hh), (0, D, R), (W, D, Hh)], 'roof')]
    elif roof == 'hip':
        k = D - W
        E += [([(0, -k, R), (0, k, R)], 'ridge')] + [([(x, y, Hh), (0, np.sign(y) * k, R)], 'roof') for x, y in b]
    else:
        E += [([(x, y, Hh + 0.9) for x, y in b] + [(b[0][0], b[0][1], Hh + 0.9)], 'roof')] + [([(x, y, Hh), (x, y, Hh + 0.9)], 'roof') for x, y in b]
    return E
def draw_house_panel(t, prog, yaw):
    x0, y0, x1, y1 = RH; w, h = x1 - x0, y1 - y0; F = np.empty((h, w, 3), np.float32); F[:] = (34, 24, 16)
    F = grid_local(F, 24, 0.07)
    f = 560.0; cam = np.array([0, -26.0, 13.0]); cy0, cx0 = h * 0.36, w * 0.5
    th = np.radians(yaw); Rz = np.array([[np.cos(th), -np.sin(th), 0], [np.sin(th), np.cos(th), 0], [0, 0, 1]])
    fw = cam / -np.linalg.norm(cam); rt = np.cross(fw, [0, 0, 1]); rt /= np.linalg.norm(rt); up = np.cross(rt, fw)
    def P(q):
        q = Rz @ np.asarray(q, float) - cam; return np.array([cx0 + f * (q @ rt) / (q @ fw), cy0 - f * (q @ up) / (q @ fw) + 60])
    m = np.zeros((h, w), np.uint8); my = np.zeros((h, w), np.uint8)
    for gx in np.arange(-9, 9.1, 1.5):                                 # grid tanah
        for a_, b_ in [((gx, -11, 0), (gx, 11, 0)), ((-9, gx * 1.2, 0), (9, gx * 1.2, 0))]:
            cv2.line(m, tuple(np.round(P(a_) * 8).astype(int)), tuple(np.round(P(b_) * 8).astype(int)), 70, 1, cv2.LINE_AA, 3)
    E = house_lines(0); order = {'base': 0, 'wall': 1, 'eave': 2, 'roof': 3, 'ridge': 3}
    for pts3, g in E:
        u = c01((prog * 4.2) - order[g]);
        if u <= 0: continue
        Q = np.array([P(q) for q in pts3]); Q = trunc(Q, eo(u))
        cv2.polylines(my if g in ('ridge', 'roof') else m, [np.round(Q * 8).astype(np.int32)], False, 255, 3 if g != 'base' else 2, cv2.LINE_AA, shift=3)
    F *= 1 - (m[:, :, None] / 255.0) * 0.95; F += (m[:, :, None] / 255.0) * 0.95 * WHT
    F *= 1 - (my[:, :, None] / 255.0); F += (my[:, :, None] / 255.0) * WHT
    return F
def grid_local(F, step, a):
    h, w = F.shape[:2]; m = np.zeros((h, w), np.uint8)
    for x in range(0, w, step): cv2.line(m, (x, 0), (x, h - 1), 255, 1)
    for y in range(0, h, step): cv2.line(m, (0, y), (w - 1, y), 255, 1)
    F *= 1 - m[:, :, None] / 255.0 * a; F += m[:, :, None] / 255.0 * a * WHT; return F
def lerp_rect(a, b, u): return tuple(np.array(a, float) * (1 - u) + np.array(b, float) * u)
def sc_pakej(ts, t):
    isrc = int(round(ts * 25)); s = kf(ts, [(16.64, 1.06), (18.0, 1.10)], eo); P, _ = presenter(isrc, s, 540, 1000)
    u = eio((ts - 17.95) / 0.60)
    if u <= 0: return P
    # latar: presenter kabur & gelap + grid blueprint
    bg = cv2.GaussianBlur(P, (0, 0), 28) * 0.30 + INKC * 0.55; bg = grid_bg(bg, 60, 0.05)
    F = P * (1 - u) + bg * u if u < 1 else bg
    # panel presenter: daripada skrin penuh -> panel kiri (crop mengikut muka)
    r = lerp_rect((0, 0, 1080, 1920), RP, u); w, h = r[2] - r[0], r[3] - r[1]
    pimg = cover(P, w, h, 0.5, kf(u, [(0, 0.5), (1, 0.50)]), 1.0 + 0.62 * u)
    F = panel(F, pimg, r, 1.0, 28 * u, border=u)
    # panel tanah (dron 1A84 2.6 s+, belum digunakan V1/V2)
    ul = eo((ts - 18.25) / 0.50)
    if ul > 0:
        r = lerp_rect((RL[0] + 300, RL[1], RL[2] + 300, RL[3]), RL, ul)
        D = look(drone('1A84', 2.6 + (ts - 18.25) * 0.85)); img = cover(D, r[2] - r[0], r[3] - r[1], 0.5, 0.55, 1.12 - 0.06 * c01((ts - 18.25) / 4))
        F = panel(F, img, r, ul, 24, 1); place(F, 'pn_t', r[0] + 22, r[1] + 22, 0.80, ul, ax=0, ay=0)
    # panel rumah konsep (wireframe generik) + penafian
    uh = eo((ts - 18.70) / 0.50)
    if uh > 0:
        r = lerp_rect((RH[0] + 300, RH[1], RH[2] + 300, RH[3]), RH, uh)
        img = draw_house_panel(ts, c01((ts - 19.90) / 1.15), 24 + 10 * c01((ts - 18.7) / 3.7))
        img = cv2.warpAffine(img, np.float32([[1, 0, 0], [0, 1, 0]]), (int(r[2] - r[0]), int(r[3] - r[1])), borderMode=cv2.BORDER_REPLICATE)
        F = panel(F, img, r, uh, 24, 1); place(F, 'pn_r', r[0] + 22, r[1] + 22, 0.80, uh, ax=0, ay=0)
        place(F, 'disc_s', (r[0] + r[2]) / 2, r[3] - 16, 0.92, uh * ss((ts - 19.95) / 0.3), ay=1.0)
    # tipografi kinetik berurutan
    def kin(k, t0, y, smax, dy=34):
        uu = (ts - t0) / 0.42; s_ = min(smax, 800 / sz(k)[0]) * (0.7 + 0.3 * bo(uu)); place(F, k, CX, y + dy * (1 - eo(uu)), s_, ss(uu * 1.8))
    kin('pk_a', 19.74, 1012, 1.0, 20); kin('pk_b', 20.02, 1098, 1.0); kin('pk_c', 20.56, 1210, 1.0); kin('pk_d', 21.45, 1300, 1.0, 16)
    return F

# --- PETA INTERAKTIF + BLUEPRINT pada 4B3E (sempadan dijejak V1) ---
PXM0 = np.sqrt(cv2.contourArea(LOT_D0.astype(np.float32)) / 565.0)    # px/m pada bingkai-0 dron
FP0 = (lambda c: [(c[0] - 5.0 * PXM0, c[1] - 6.5 * PXM0), (c[0] + 5.0 * PXM0, c[1] - 6.5 * PXM0), (c[0] + 5.0 * PXM0, c[1] + 6.5 * PXM0), (c[0] - 5.0 * PXM0, c[1] + 6.5 * PXM0)])(LOT_D0.mean(0) + np.array([8, 6]))
def sc_land(ts, t):
    td = 1.0 + (t - s2o(22.62)) * 0.60; D = look(drone('4B3E', td)).astype(np.float32); Gm = Gd(td)
    L = pt(LOT_D0, Gm); cl = L.mean(0); kpx = PXM0 * np.sqrt(abs(np.linalg.det(Gm[:2, :2])))
    PH = 48; phi = np.radians(PH * eio((ts - 28.35) / 0.95)); zin = 1.0 + 0.22 * (1 - eo((ts - 22.62) / 0.6))
    Fd = D; F0 = None
    def proj(X):                                                       # kamera maya: kad dron condong ke belakang (phi)
        X = np.atleast_2d(np.asarray(X, float)); x = X[:, 0] - cl[0]; y = X[:, 1] - cl[1]; z = X[:, 2] if X.shape[1] > 2 else 0 * x
        Dd = 2300.0; y2 = y * np.cos(phi) - z * np.sin(phi); z2 = z * np.cos(phi) + y * np.sin(phi); k = Dd / (Dd - z2)
        wv = np.sin(phi) / np.sin(np.radians(PH)); sc = zin * (1 + 0.22 * wv); pc = cl * (1 - wv) + np.array([540, 880]) * wv
        return np.stack([pc[0] + sc * k * x, pc[1] + sc * k * y2], 1)
    if phi > 1e-3 or zin > 1.0005:
        cor = np.array([(0, 0, 0), (1080, 0, 0), (1080, 1920, 0), (0, 1920, 0)], float)
        Mw = cv2.getPerspectiveTransform(np.float32(cor[:, :2]), np.float32(proj(cor)))
        F = paper(); F = grid_bg(F, 60, 0.06)
        img = cv2.warpPerspective(D, Mw, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
        val = cv2.warpPerspective(np.full((1920, 1080), 255, np.uint8), Mw, (1080, 1920), flags=cv2.INTER_LINEAR).astype(np.float32)[:, :, None] / 255
        if phi > 1e-3:
            qc = proj(cor); F = shadow_rect(F, qc[:, 0].min(), qc[:, 1].min(), qc[:, 0].max(), qc[:, 1].max(), a=0.5 * np.sin(phi) / 0.67, blur=30)
        F = F * (1 - val) + img * val
    else: F = D.copy()
    Ls = proj(np.c_[L, np.zeros(len(L))]); cs = Ls.mean(0)
    # sempadan + hotspot
    fill(F, Ls, YEL, 0.16 * ss((ts - 23.0) / 0.4) * (1 - 0.6 * ss((ts - 28.4) / 0.5)))
    line(F, Ls, YEL, 6, 1.0, prog=eo((ts - 22.65) / 0.65), closed=True)
    for j, q in enumerate(Ls): uu = (ts - 22.65 - 0.1 * j) / 0.3; dot(F, q, 8 * bo(uu), WHT, ss(uu * 2), ring=YEL, ring_th=4)
    F = pulse(F, cs, ts, 23.41, YEL, 2, 110)
    # kad keluasan (dari hotspot)
    ua = (ts - 24.80) / 0.45; ka = ss(ua * 1.6) * (1 - ss((ts - 27.75) / 0.3))
    if ka > 0:
        cy = 360; line(F, [cs, (cs[0] * 0.3 + CX * 0.7, cy + 120)], WHT, 3, 0.8 * ka, prog=eo(ua)); dot(F, cs, 9, WHT, ka, ring=YEL)
        place(F, 'kc', CX, cy, 0.95 * (0.6 + 0.4 * bo(ua)), ka)
    # BLUEPRINT KONSEP: grid tinjauan -> tapak -> dinding -> bumbung
    bp = ts - 27.62
    if bp > 0:
        grow = 1 + 0.12 * eio((ts - 32.95) / 0.6); fpc = np.mean(FP0, 0); FP = [tuple(fpc + (np.array(q) - fpc) * grow) for q in FP0]
        FPd = pt(FP, Gm)
        # grid tinjauan dalam lot
        ga = ss((bp - 0.1) / 0.5) * (1 - 0.5 * ss((bp - 2.0) / 0.6)); gm = _mask()
        if ga > 0:
            mx, Mx = L[:, 0].min(), L[:, 0].max(); my_, My = L[:, 1].min(), L[:, 1].max(); st = kpx * 2.0
            for x in np.arange(mx, Mx, st): q = proj([(x, my_, 0), (x, My, 0)]); cv2.line(gm, tuple((q[0] * 8).astype(int)), tuple((q[1] * 8).astype(int)), 255, 1, cv2.LINE_AA, 3)
            for y in np.arange(my_, My, st): q = proj([(mx, y, 0), (Mx, y, 0)]); cv2.line(gm, tuple((q[0] * 8).astype(int)), tuple((q[1] * 8).astype(int)), 255, 1, cv2.LINE_AA, 3)
            lm = _mask(); cv2.fillPoly(lm, [np.round(Ls * 8).astype(np.int32)], 255, cv2.LINE_AA, 3); gm = cv2.min(gm, lm); blend(F, gm, WHT, 0.35 * ga)
        hp = (ts - 28.95) / 1.3                                         # kemajuan rumah
        roof = 'gable' if ts < 34.05 else ('hip' if ts < 34.30 else 'flat')
        if hp > 0:
            E = house_lines(0, roof, 1.0); W5, D5 = 5.0, 6.5
            cfp = np.mean(FPd, 0); ex = (FPd[1] - FPd[0]) / np.linalg.norm(FPd[1] - FPd[0]); ey = (FPd[3] - FPd[0]) / np.linalg.norm(FPd[3] - FPd[0])
            kk = kpx * grow; hz = kk * eo((ts - 29.25) / 0.7)
            def toW(q): return cfp + ex * q[0] * kk + ey * q[1] * kk, q[2] / 3.2 * hz if q[2] <= 3.2 else (3.2 * kk * eo((ts - 29.25) / 0.7) + (q[2] - 3.2) * kk * eo((ts - 29.75) / 0.5))
            order = {'base': 0, 'wall': 1, 'eave': 1.4, 'roof': 2, 'ridge': 2}; mw = _mask(); myl = _mask()
            for pts3, g in E:
                uu = c01(hp * 3.4 - order[g])
                if uu <= 0: continue
                Q = []
                for q in pts3: xy, z = toW(q); Q.append((xy[0], xy[1], z))
                Q = trunc(proj(Q), eo(uu)); cv2.polylines(myl if g in ('roof', 'ridge') else mw, [np.round(Q * 8).astype(np.int32)], False, 255, 4 if g != 'base' else 3, cv2.LINE_AA, 3)
            fill(F, proj([(*q, 0) for q in FPd]), WHT, 0.10 * c01(hp * 3))
            blend(F, mw, WHT, 0.95); blend(F, myl, WHT, 1.0)
            place(F, 'disc', CX, 1262, 0.92, ss(hp * 3))
        # kad 1,400 KPS & KE ATAS
        ur = (ts - 30.92) / 0.45; ra = ss(ur * 1.6) * (1 - ss((ts - 33.74) / 0.12))
        if ra > 0: place(F, 'rc', CX, 360, 0.95 * (0.6 + 0.4 * bo(ur)), ra)
        ws_ = [sz(k, 0.8)[0] for k in ('d1', 'd2', 'd3')]; x = CX - (sum(ws_) + 48) / 2
        for (k, t0), wk in zip([('d1', 33.88), ('d2', 34.12), ('d3', 34.26)], ws_):
            uu = (ts - t0) / 0.3; place(F, k, x + wk / 2, 360 + 30 * (1 - eo(uu)), 0.8 * (0.7 + 0.3 * bo(uu)), ss(uu * 1.8)); x += wk + 24
    return F

# --- GERAK ISYARAT ---
def follow(n, ts, t_on, rest, t_rel, lag=0.10, off=(0, 0)):
    """Kedudukan grafik: lekat pada tangan (dengan lag) dari t_on, kemudian dilepaskan ke `rest` pada t_rel (ease)."""
    hp = hand(n, min(ts, t_rel), lag) + np.array(off); hp = np.clip(hp, [40, 240], [1040, 1460])
    r = eio((ts - t_rel) / 0.50); return hp * (1 - r) + np.array(rest) * r, r
def outline_freeze(P, a, k):
    """Bingkai beku editorial: latar nyahtepu 70% + presenter dengan garis tepi putih."""
    g = cv2.cvtColor(cv2.cvtColor(P.astype(np.uint8), cv2.COLOR_BGR2GRAY), cv2.COLOR_GRAY2BGR).astype(np.float32)
    bg = (P * 0.3 + g * 0.7) * (1 - 0.25 * k) + INKC * 0.25 * k; bg = P * (1 - k) + bg * k
    m = (a > 0.5).astype(np.uint8); ring = cv2.dilate(m, np.ones((13, 13), np.uint8)) - m
    ring = cv2.GaussianBlur(ring.astype(np.float32), (0, 0), 1.2)[:, :, None] * k
    F = bg * (1 - ring) + WHT * ring; aa = a[:, :, None]; return F * (1 - aa) + P * aa
def sc_padang(ts, t):
    FR = 38.84; frz = ts >= FR; tsv = FR if frz else ts
    s = kf(ts, [(35.08, 1.06), (36.4, 1.10)], eo); P, a = presenter(int(round(tsv * 25)), s, 540, 1100)
    F = P.copy(); k = ss((ts - FR) / 0.12) if frz else 0
    if frz:
        F = outline_freeze(P, a, k); F = xf(F, 1 + 0.03 * eo((ts - FR) / 0.6), 330, 700)
    hk = lambda q: np.array([540 + (q[0] - 540) * s, 1100 + (q[1] - 1100) * s])
    # "SEBELAH" lekat pada tangan kiri yang menyapu, kemudian kad PADANG BOLA lahir dari tangan
    p, r = follow('padang_kiri', ts, 36.9, (300, 450), 37.86, 0.08, (150, -70)); p = hk(p) if r < 1 else p
    u = (ts - 36.95) / 0.35; sk = 0.85 * (0.6 + 0.4 * bo(u)); p = clampc('g_seb', p, 0.85); place(F, 'g_seb', p[0], p[1], sk, ss(u * 1.8))
    q, r2 = follow('padang_kiri', ts, 37.8, (300, 600), 38.05, 0.05, (140, 20)); q = hk(q) if r2 < 1 else q
    u2 = (ts - 37.80) / 0.35; q = clampc('g_pb', q, 1.1)
    if not frz: place(F, 'g_pb', q[0], q[1], 1.1 * (0.35 + 0.65 * bo(u2)), ss(u2 * 2))
    return F
def gtag(F, k, c, s, ts, t0, a=1.0):
    """Tag gerak isyarat tanpa kotak: ikon Lucide (pop + denyut cincin) -> nama & jarak (sapuan dari kiri). c = pusat kumpulan."""
    wi, hi = sz('ic_' + k, s); wt, ht = sz('tx_' + k, s); g = 22 * s; W = wi + g + wt; H = max(hi, ht)
    cx = float(np.clip(c[0], 60 + W / 2, 960 - W / 2)); cy = float(np.clip(c[1], 222 + H / 2, 1468 - H / 2))
    xi = cx - W / 2 + wi / 2; xt = xi + wi / 2 + g; u = (ts - t0) / 0.38; v = (ts - t0 - 0.14) / 0.45
    if u > 0: F = pulse(F, (xi, cy), ts, t0 + 0.05, YEL, 1, 70 * s) if ts - t0 < 1.0 else F; place(F, 'ic_' + k, xi, cy, s * (0.2 + 0.8 * bo(u)), ss(u * 2) * a)
    if v > 0: place(F, 'tx_' + k, xt, cy, s, ss(v * 2) * a, ax=0.0, rev=eo(v))
    return F
# --- V3.1D: bahagian akhir ---
def hook_scales():
    W0 = 860 / (1.015 * 1.02); return W0 / sz('hk1')[0], W0 / sz('hk2')[0], W0
def stack2(F, k1, k2, yb, t1, t2, s1, s2, a=1.0, gap=22, ex=0.0):
    """Dua baris berpusat (CX) bersusun dengan dasar baris 2 pada yb; pop skala + naik halus, seperti hook."""
    h1, h2 = sz(k1, s1)[1] / 2, sz(k2, s2)[1] / 2; y2 = yb - h2; y1 = y2 - h2 - gap - h1          # sz() = saiz penuh -> separuh
    u1, u2 = (t1) / 0.40, (t2) / 0.40
    if u1 > 0: place(F, k1, CX, y1 - 12 * ex + 18 * (1 - eo(u1)), s1 * (0.62 + 0.38 * bo(u1, 0.9)), ss(u1 * 1.6) * a * (1 - ex))
    if u2 > 0: place(F, k2, CX, y2 - 12 * ex + 18 * (1 - eo(u2)), s2 * (0.62 + 0.38 * bo(u2, 0.9)), ss(u2 * 1.6) * a * (1 - ex))
    return F
R_T1, R_T2 = 61.84, 63.47                                              # "jalan besar" / "500 meter" (pulau ucapan)
def sc_road(ts, t):
    s = 1.12 + 0.08 * eo((ts - 63.40) / 0.6); F, _ = presenter(int(round(ts * 25)), s, 540, 1050)   # tolak digital halus pada "500"
    W0 = 860 / 1.03; s1 = min(1.0, W0 / sz('jl1')[0]); s2 = min(1.0, W0 / sz('jl2')[0])
    ex = ss((ts - 65.18) / 0.20)
    return stack2(F, 'jl1', 'jl2', 590, ts - R_T1, ts - R_T2, s1, s2, ex=ex)
# kejiranan: foto udara DJI (2026-12-10, ~292 m) skrin penuh, tolak 100 -> 112 % ke arah rumah-rumah sedia ada
_kj = cv2.imread('assets/src/kejiranan-v3.jpg'); KJ = cv2.resize(_kj, (1620, 2880), interpolation=cv2.INTER_AREA).astype(np.float32); del _kj
K_IN, K_OUT = 78.74, 87.40
def sc_kej(ts, t):
    t0, t1 = s2o(K_IN), s2o(K_OUT); k = (t - t0) / (t1 - t0); z = 1.00 + 0.12 * eio(k)
    S = 1080 / 1620 * z; hh = 960 / S; hw = 540 / S
    ay = float(np.clip(1440 + 400 * eio(k), hh, 2880 - hh)); axx = float(np.clip(810 + 60 * eio(k), hw, 1620 - hw))   # hanyut ke kelompok rumah (bawah)
    M = np.float32([[S, 0, 540 - S * axx], [0, S, 960 - S * ay]])
    D = look(np.clip(cv2.warpAffine(KJ, M, (1080, 1920), flags=cv2.INTER_CUBIC), 0, 255).astype(np.uint8)).astype(np.float32)
    if t < t0 + 0.28: P = sc_pres(o2s(t), t); a = ss((t - t0) / 0.28); D = P * (1 - a) + D * a
    g = np.exp(-((np.arange(1920, dtype=np.float32) - 420) / 210) ** 2)[:, None, None] * 0.30 * ss((ts - 79.40) / 0.4); D = D * (1 - g)
    s1, s2 = 1.0, 1.0                                                  # 96/112 px -> baris 2 dominan
    return stack2(D, 'kj1', 'kj2', 560, t - s2o(79.50), t - s2o(79.50) - 0.28, s1, s2)
C_T1, C_T2 = 91.00, 93.30                                              # "tunggu apa lagi?" / "PM Abe sekarang!"
def sc_cta(ts, t):
    s = 1.12 + 0.112 * eo((ts - 90.98) / 3.4)                          # tolak digital 100 % -> 110 %
    F, _ = presenter(int(round(ts * 25)), s, 540, 1050)
    s1, s2, W0 = hook_scales(); s2 = min(s2, W0 / sz('ct2')[0])
    return stack2(F, 'ct1', 'ct2', 482, t - s2o(C_T1), t - s2o(C_T2), s1, s2, gap=24)

def sc_masjid(ts, t):
    s = kf(ts, [(66.6, 1.05), (68.0, 1.10)], eo); P, a = presenter(int(round(ts * 25)), s, 540, 1000)
    F = P.copy(); hk = lambda q: np.array([540 + (q[0] - 540) * s, 1000 + (q[1] - 1000) * s])
    rest = (560, 330)
    if ts < 69.85: p = hk(hand('masjid', ts, 0.08)) + np.array([-230, -170]); p = np.clip(p, [60, 240], [1000, 1460])
    else: p = None
    hp = hk(hand('masjid', min(ts, 69.85), 0.08)) + np.array([-230, -170]); hp = np.clip(hp, [60, 240], [1000, 1460])
    r = eio((ts - 69.85) / 0.55); pos = hp * (1 - r) + np.array(rest) * r
    F = gtag(F, 'mq', pos, 1.0, ts, 69.05)
    return F
def sc_petron(ts, t):
    s = kf(ts, [(71.36, 1.08), (72.6, 1.12)], eo); P, a = presenter(int(round(ts * 25)), s, 540, 1000)
    F = P.copy(); hk = lambda q: np.array([540 + (q[0] - 540) * s, 1000 + (q[1] - 1000) * s])
    # kad masjid berkumpul ke atas (kecil) sebagai panel rujukan
    um = eio((ts - 71.40) / 0.6); F = gtag(F, 'mq', (560 - 200 * um, 330 - 40 * um), 1.0 - 0.32 * um, ts, 0.0, 1.0 - 0.12 * um)
    hp = hk(hand('petron', min(ts, 74.70), 0.08)) + np.array([-200, -170]); hp = np.clip(hp, [60, 240], [1000, 1460])
    r = eio((ts - 74.70) / 0.55); pos = hp * (1 - r) + np.array((640, 470)) * r
    F = gtag(F, 'pt', pos, 1.0, ts, 74.20)
    return F

# --- B-ROLL PADANG BOLA (rakaman produksi baharu, pan ke kanan, 89.87 fps) + peralihan tolak sepadan gerak isyarat ---
PB = Reader('assets/src/padang-bola-v3.mov'); PB_FPS = 89.86791506437051; PB_X = np.load('work/padang_pan.npy')
GOAL0 = (955.0, 960.0, 27)                                            # palang atas tiang gol pada bingkai 27 (diukur)
TB = s2o(39.84); PW = 0.20                                            # sempadan presenter -> B-roll, separuh tetingkap tolak
def broll_t(t): return 0.30 + max(0.0, t - TB) * 0.85                 # gerak perlahan 0.85x (sumber 90 fps)
def broll_z(t): return kf(t - TB, [(0, 1.10), (2.78, 1.02)], eo)
def goal_pt(t):
    fb = broll_t(t); i = int(round(fb * PB_FPS)); x = GOAL0[0] + PB_X[min(i, len(PB_X) - 1)] - PB_X[GOAL0[2]]; z = broll_z(t)
    return np.array([540 + (x - 540) * z, 1100 + (GOAL0[1] - 1100) * z])
def sc_broll(ts, t):
    f = PB.get(int(round(broll_t(t) * PB_FPS))); return look(xf(f, broll_z(t), 540, 1100)).astype(np.float32)
def card_bridge(F, t):
    """Kad PADANG BOLA: dari kedudukan rehat semasa beku -> terbang & mendarat sebagai label dijejak pada tiang gol sebenar."""
    t0 = s2o(38.84); t1 = TB + 2.78
    if not (t0 <= t < t1): return F
    rest = np.array(clampc('g_pb', (300, 600), 1.1)); g = goal_pt(t); land = np.array(clampc('g_pb', (g[0], g[1] - 190), 1.0))
    k = eio((t - (TB - PW)) / (2 * PW + 0.25)); p = rest * (1 - k) + land * k; sc = 1.1 - 0.1 * k
    a = 1 - ss((t - (t1 - 0.30)) / 0.30)
    if k > 0.6:                                                       # garis penunjuk ke palang tiang gol
        la = a * ss((k - 0.6) / 0.4); line(F, [(p[0], p[1] + sz('g_pb', sc)[1]), (g[0], g[1] - 6)], WHT, 3, 0.9 * la); dot(F, g, 8, WHT, la, ring=YEL)
    return place(F, 'g_pb', p[0], p[1], sc, a)
def push(A, B, k):
    """Tolak mendatar ke kiri (ikut tangan kanan yang menunjuk ke kanan) dengan kabur gerakan."""
    off = int(round(1080 * k)); F = np.empty_like(A); F[:, :1080 - off] = A[:, off:]; F[:, 1080 - off:] = B[:, :off]
    L = int(70 * np.sin(np.pi * k)); return cv2.blur(F, (L, 1)) if L >= 3 else F

def frame(t):
    ts = o2s(t)
    if TB - PW <= t < TB + PW:
        k = eio((t - (TB - PW)) / (2 * PW)); A = sc_padang(o2s(min(t, TB - 0.04)), t); B = sc_broll(39.84, t)
        F = card_bridge(push(A, B, k), t); return np.clip(subs(F, t), 0, 255).astype(np.uint8)
    if ts < 4.30: F = sc_hook(ts, t)
    elif ts < 8.25: F = sc_map(ts, t)
    elif B_IN <= ts < B_OUT: F = sc_beach(ts, t)
    elif 61.40 <= ts < 65.40: F = sc_road(ts, t)
    elif K_IN <= ts < K_OUT + 0.05: F = sc_kej(ts, t)
    elif 90.90 <= ts: F = sc_cta(ts, t)
    elif P_IN <= ts < P_OUT + 0.05: F = sc_600(ts, t)
    elif 16.60 <= ts < 22.40: F = sc_pakej(ts, t)
    elif 22.60 <= ts < 34.95: F = sc_land(ts, t)
    elif 35.00 <= ts < 39.50: F = card_bridge(sc_padang(ts, t), t)
    elif 39.80 <= ts < 42.70: F = card_bridge(sc_broll(ts, t), t)
    elif 66.50 <= ts < 70.95: F = sc_masjid(ts, t)
    elif 71.30 <= ts < 75.90: F = sc_petron(ts, t)
    else: F = sc_pres(ts, t)
    F = subs(F, t)
    return np.clip(F, 0, 255).astype(np.uint8)

# ---------------- audio (asal, potongan bersih, fade 12 ms) ----------------
GAIN = {78.74: 10 ** (2.5 / 20)}                                        # 'Dah dikelilingi kejiranan' +2.5 dB (tiada pemprosesan lain)
def build_audio(path='work/audio_v3.wav'):
    if os.path.exists(path): return path
    a = np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', 'assets/src/raw-presenter-v3.mov', '-ac', '2', '-ar', '48000', '-f', 'f32le', '-'],
                                     capture_output=True).stdout, np.float32).reshape(-1, 2)
    out = []; n = int(0.012 * 48000); ramp = np.linspace(0, 1, n)[:, None]
    for x, y, _ in K:
        seg = a[int(round(x * 48000)):int(round(y * 48000))].copy(); seg[:n] *= ramp; seg[-n:] *= ramp[::-1]
        seg *= GAIN.get(x, 1.0); out.append(seg)
    o = np.concatenate(out); subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', '48000', '-ac', '2', '-i', '-', '-c:a', 'pcm_s16le', path],
                                            input=o.tobytes(), check=True)
    return path

if __name__ == '__main__':
    args = [a for a in sys.argv[1:] if not a.startswith('--')]; full = '--full' in sys.argv
    name = args[0]; R_ = [(float(args[i]), float(args[i + 1])) for i in range(1, len(args), 2)]
    ids = ['hk1', 'hk2', 'loc', 'm_sj', 'm_pb', 'm_73', 'm_72', 'm_70', 'm_lot', 'pk_a', 'pk_b', 'pk_c', 'pk_d', 'pn_t', 'pn_r', 'disc', 'disc_s',
           'kc', 'rc', 'p600', 'jl1', 'jl2', 'kj1', 'kj2', 'ct1', 'ct2', 'ic_mq', 'ic_pt', 'tx_mq', 'tx_pt', 'd1', 'd2', 'd3', 'g_seb', 'g_pb', 'g_mq', 'g_pt']
    build_sprites(ids, [c or '.' for _, c in CUES]); aud = build_audio()
    W_, H_ = (1080, 1920) if full else (720, 1280)
    parts = []
    for j, (a, b) in enumerate(R_):
        o0, o1 = s2o(a), s2o(b); n0, n1 = int(round(o0 * 25)), int(round(o1 * 25)); vp = f'work/{name}_{j}_v.mp4'
        enc = ['-c:v', 'libx264', '-preset', 'slow', '-crf', '14'] if full else ['-c:v', 'libx264', '-preset', 'fast', '-crf', '18']
        ff = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{W_}x{H_}', '-r', '25', '-i', '-',
                               '-ss', f'{n0 / 25:.3f}', '-t', f'{(n1 - n0) / 25:.3f}', '-i', aud, '-map', '0:v', '-map', '1:a',
                               *enc, '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                               '-c:a', 'aac', '-b:a', '256k', '-shortest', vp], stdin=subprocess.PIPE)
        for n in range(n0, n1):
            F = frame(n / 25)
            if not full: F = cv2.resize(F, (W_, H_), interpolation=cv2.INTER_AREA)
            ff.stdin.write(F.tobytes())
            if (n - n0) % 50 == 0: print(name, j, n - n0, '/', n1 - n0, flush=True)
        ff.stdin.close(); ff.wait(); parts.append(vp)
    out = f'renders/{name}-{W_}x{H_}-25fps.mp4'
    if len(parts) == 1: os.replace(parts[0], out)
    else:
        open('work/concat.txt', 'w').write(''.join(f"file '{os.path.abspath(p)}'\n" for p in parts))
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', 'work/concat.txt', '-c', 'copy', out], check=True)
    bad = [l for l in LOG if l[1] < 60 - 2 or l[3] > 1020 + 2 or (l[3] > 960 + 2 and l[4] > 700) or l[2] < 220 - 2 or l[4] > 1470 + 2]   # rel ikon UI kanan hanya y>700
    json.dump(LOG[-2000:], open(f'work/{name}_log.json', 'w'))
    print('SIAP', out, '| luar zon selamat:', len(bad), sorted(set(b[0] for b in bad)))
