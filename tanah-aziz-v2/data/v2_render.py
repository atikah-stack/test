# Tanah Aziz V2 — "DARI JALAN KE TANAH". Komposit penuh: presenter 4K (mezzanine SDR) + drone V1 + sprite tipografi + jejak tanah.
# Guna: python3 data/v2_render.py [mula_out tamat_out] [nama] [--preview]
#   --preview : 720x1280, x264 fast (pratonton). Tanpa bendera: 1080x1920, slow CRF 14 (hanya selepas kelulusan).
import cv2, numpy as np, json, subprocess, sys, os, hashlib
sys.path.insert(0, 'data')
from v2_edl import timeline, s2o, o2s
from v2_cues import cues
V1 = '../tanah-aziz/'; S = V1 + 'assets/src/'
T, N = timeline()
os.makedirs('work/spr', exist_ok=True); os.makedirs('renders', exist_ok=True)

# ---------- pelonggaran ----------
c01 = lambda x: min(1.0, max(0.0, x))
eo = lambda x: 1 - (1 - c01(x)) ** 3                       # cubic out
ei = lambda x: c01(x) ** 3                                 # cubic in
ss = lambda x: (lambda u: u * u * (3 - 2 * u))(c01(x))     # smoothstep
def bo(x, k=1.70158):                                      # back out (overshoot lembut)
    x = c01(x) - 1; return 1 + (k + 1) * x ** 3 + k * x ** 2
def kf(t, K, e=ss):
    if t <= K[0][0]: return K[0][1]
    for (a, va), (b, vb) in zip(K[:-1], K[1:]):
        if a <= t < b: return va + (vb - va) * e((t - a) / (b - a))
    return K[-1][1]

# ---------- pembaca video ----------
class Reader:
    def __init__(s, p): s.c = cv2.VideoCapture(p); s.i = -1; s.f = None; s.n = int(s.c.get(7))
    def get(s, i):
        i = max(0, min(i, s.n - 1))
        if i < s.i or i > s.i + 40: s.c.set(1, i); s.i = i - 1
        while s.i < i:
            ok, f = s.c.read(); s.i += 1
            if ok: s.f = f
        return s.f
MEZ = Reader('work/mezz_4k_sdr.mp4')
MR = [(6.60, 10.80), (25.40, 32.10), (50.60, 65.80), (68.30, 72.20)]
MAT = {r: Reader(f'work/matte/m_{r[0]:.2f}_{r[1]:.2f}.mkv') for r in MR}
def matte(isrc):
    for (a, b), R in MAT.items():
        i0 = int(round(a * 25))
        if i0 <= isrc < int(round(b * 25)): return R.get(isrc - i0)[:, :, 0]
    return None
CL = {'1A84': (S + 'copy_1A8470FB-2871-4F82-B9B1-7FA7323142DA.MOV', 62.5), '1836': (S + 'copy_183605CB-21B8-462D-AD33-06F146DF4955.MOV', 1000000 / 18181),
      '4B3E': (S + 'copy_4B3ECF52-57B4-4209-9601-82608FB106D4.MOV', 50), '144': (S + 'copy_144FC4FD-CCD7-435D-8D95-6DE12BD0F3E5.MOV', 62.5),
      'JU': (S + 'jalan-utama-ke-tanah.mov', 50), 'DJI': (S + 'dji_fly_20261210_124150_0335_1796890071545_video_d_logm.mov', 25)}
R = {k: Reader(v[0]) for k, v in CL.items()}
VF = np.load(V1 + 'work/f1a/VF_copy_4B3E.npy')                       # sempadan PT 9324 disahkan (V1), 50 fps
TRK = json.load(open('work/track_road.json')); TH = {int(k): np.array(v) for k, v in TRK['H'].items()}

def lab_stats(f): L = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).reshape(-1, 3).astype(np.float32); return L.mean(0), L.std(0)
mD, sD = lab_stats(Reader(CL['DJI'][0]).get(200)); mB, sB = lab_stats(Reader(CL['4B3E'][0]).get(150))
def grade_dji(f):
    L = cv2.cvtColor(f, cv2.COLOR_BGR2LAB).astype(np.float32); L = (L - mD) / sD * sB + mB
    return cv2.cvtColor(np.clip(L, 0, 255).astype(np.uint8), cv2.COLOR_LAB2BGR)
LUT = np.clip((np.arange(256) / 255.0 - 0.5) * 1.07 + 0.5, 0, 1)        # identiti V2: kontras lembut + sedikit tepu
LUT = (255 * (LUT + 0.035 * np.sin(np.pi * np.arange(256) / 255.0) * 0)).astype(np.uint8)
def look(f, sat=1.06):
    f = cv2.LUT(f, LUT); h = cv2.cvtColor(f, cv2.COLOR_BGR2HSV).astype(np.float32); h[:, :, 1] = np.clip(h[:, :, 1] * sat, 0, 255)
    return cv2.cvtColor(h.astype(np.uint8), cv2.COLOR_HSV2BGR)

def drone(c, t_src):
    path, fps = CL[c]; f = R[c].get(int(round(t_src * fps))); h, w = f.shape[:2]
    if (w, h) != (1080, 1920):
        s = 1080 / w; g = cv2.resize(f, (1080, int(round(h * s))), interpolation=cv2.INTER_AREA); y = (g.shape[0] - 1920) // 2; f = g[y:y + 1920]
    if c == 'DJI': f = grade_dji(f)
    return f
def xf(img, s, ax=540, ay=960, dx=0, dy=0, interp=cv2.INTER_LINEAR):
    if abs(s - 1) < 1e-5 and abs(dx) < 1e-3 and abs(dy) < 1e-3: return img
    M = np.float32([[s, 0, ax * (1 - s) + dx], [0, s, ay * (1 - s) + dy]])
    return cv2.warpAffine(img, M, (1080, 1920), flags=interp, borderMode=cv2.BORDER_REFLECT)
def presenter(isrc, s=1.0, ax=540, ay=960, dx=0, dy=0):
    """Presenter daripada mezzanine 4K: dikecilkan terus ke skala sasaran (tajam pada punch-in sehingga 2x)."""
    dx = float(np.clip(dx, -(1080 - ax) * (s - 1), ax * (s - 1))); dy = float(np.clip(dy, -(1920 - ay) * (s - 1), ay * (s - 1)))
    f4 = MEZ.get(isrc); r = s / 2.0; W, H = int(round(2160 * r)), int(round(3840 * r))
    g = cv2.resize(f4, (W, H), interpolation=cv2.INTER_AREA if r < 1 else cv2.INTER_CUBIC)
    ox, oy = ax * (1 - s) + dx, ay * (1 - s) + dy
    M = np.float32([[W / (2160 * r) * 1, 0, ox], [0, H / (3840 * r), oy]])
    f = cv2.warpAffine(g, M, (1080, 1920), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)
    a = matte(isrc)
    if a is not None: a = xf(a, s, ax, ay, dx, dy)
    return look(f), a
def mblur(img, L, horiz=True):
    L = int(L)
    if L < 3: return img
    return cv2.blur(img, (L, 1) if horiz else (1, L), borderType=cv2.BORDER_REFLECT)

# ---------- sprite ----------
SP = {}; INK = {}
def _key(q): return 'work/spr/' + hashlib.md5((HTMLH + json.dumps(q, sort_keys=True)).encode()).hexdigest()[:16] + '.png'
HTMLH = hashlib.md5(open('design/v2_sprites.html', 'rb').read()).hexdigest()
def build_sprites(ids, subs):
    jobs = []
    for i in ids:
        q = dict(id=i); p = _key(q); SP[i] = p
        if not os.path.exists(p): jobs.append(dict(out=p, q=q))
    for j, h in enumerate(subs):
        q = dict(sub=h); p = _key(q); SP[('sub', j)] = p
        if not os.path.exists(p): jobs.append(dict(out=p, q=q))
    print('sprite baharu', len(jobs), '/ jumlah', len(SP), flush=True)
    if jobs:
        json.dump(jobs, open('work/spr/jobs.json', 'w'))
        subprocess.run(['node', 'design/v2_shoot.js', 'work/spr/jobs.json'], check=True,
                       env=dict(os.environ, NODE_PATH=subprocess.check_output(['npm', 'root', '-g'], text=True).strip()))
    for k, p in list(SP.items()):
        im = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
        ys, xs = np.where(im[:, :, 3] > 0.004); im = im[max(0, ys.min() - 2):ys.max() + 3, max(0, xs.min() - 2):xs.max() + 3]
        im[:, :, :3] *= im[:, :, 3:]                         # premultiplied
        yy, xx = np.where(im[:, :, 3] > 0.5); INK[k] = (xx.min(), yy.min(), xx.max() + 1, yy.max() + 1)
        SP[k] = im
def sz(k, s=1.0): x0, y0, x1, y1 = INK[k]; return (x1 - x0) * s / 2, (y1 - y0) * s / 2     # saiz dakwat dalam px output (sprite DPR 2)
def place(dst, k, x, y, s=1.0, a=1.0, ax=0.5, ay=0.5, rot=0.0, rev=None, revdir='x', blur=0):
    """Letak sprite k: titik sauh (ax,ay) sprite di (x,y) output; s = skala; rot darjah; rev = pecahan dedah (sapuan)."""
    if a <= 0.003 or s <= 0.01: return dst
    sp = SP[k]
    if rev is not None:
        sp = sp.copy(); h, w = sp.shape[:2]
        if revdir == 'x':
            e = int((w + 18) * c01(rev)); m = np.clip((e - np.arange(w)) / 18.0, 0, 1)[None, :, None]; sp *= m
        else:
            e = int((h + 18) * (1 - c01(rev))) - 18; m = np.clip((np.arange(h) - e) / 18.0, 0, 1)[:, None, None]; sp *= m
    if blur > 0: sp = cv2.GaussianBlur(sp, (0, 0), blur)
    h, w = sp.shape[:2]; sc = s / 2.0; ix0, iy0, ix1, iy1 = INK[k]; oxk, oyk = ix0 + ax * (ix1 - ix0), iy0 + ay * (iy1 - iy0)
    if sc < 0.75:                                           # pra-kecil untuk elak alias
        sp = cv2.resize(sp, (max(1, int(w * sc / 0.75)), max(1, int(h * sc / 0.75))), interpolation=cv2.INTER_AREA); sc2 = 0.75
        oxk, oyk = oxk * sp.shape[1] / w, oyk * sp.shape[0] / h; h, w = sp.shape[:2]
    else: sc2 = sc
    th = np.deg2rad(rot); c, s_ = np.cos(th) * sc2, np.sin(th) * sc2
    ox, oy = oxk, oyk
    M = np.float32([[c, -s_, x - (c * ox - s_ * oy)], [s_, c, y - (s_ * ox + c * oy)]])
    cor = np.array([[0, 0, 1], [w, 0, 1], [0, h, 1], [w, h, 1]], np.float32) @ M.T
    x0, y0 = int(max(0, np.floor(cor[:, 0].min()) - 2)), int(max(0, np.floor(cor[:, 1].min()) - 2))
    x1, y1 = int(min(1080, np.ceil(cor[:, 0].max()) + 2)), int(min(1920, np.ceil(cor[:, 1].max()) + 2))
    if x1 <= x0 or y1 <= y0: return dst
    M[0, 2] -= x0; M[1, 2] -= y0
    o = cv2.warpAffine(sp, M, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    al = o[:, :, 3:] * a; roi = dst[y0:y1, x0:x1]
    dst[y0:y1, x0:x1] = roi * (1 - al) + o[:, :, :3] * 255 * a
    return dst
def placeH(dst, k, Hm, a=1.0, rev=None):
    """Sprite k dipeta oleh homografi Hm (px sprite DPR2 -> px output). Untuk tipografi ruang 2.5D."""
    if a <= 0.003: return dst
    sp = SP[k]
    if rev is not None:
        sp = sp.copy(); h, w = sp.shape[:2]; e = int((h + 18) * (1 - c01(rev))) - 18; sp *= np.clip((np.arange(h) - e) / 18.0, 0, 1)[:, None, None]
    h, w = sp.shape[:2]
    cor = cv2.perspectiveTransform(np.float32([[[0, 0]], [[w, 0]], [[0, h]], [[w, h]]]), Hm)[:, 0]
    x0, y0 = int(max(0, cor[:, 0].min() - 2)), int(max(0, cor[:, 1].min() - 2)); x1, y1 = int(min(1080, cor[:, 0].max() + 2)), int(min(1920, cor[:, 1].max() + 2))
    if x1 <= x0 or y1 <= y0: return dst
    Tm = np.array([[1, 0, -x0], [0, 1, -y0], [0, 0, 1]], np.float64) @ Hm
    o = cv2.warpPerspective(sp, Tm, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderValue=(0, 0, 0, 0))
    al = o[:, :, 3:] * a; dst[y0:y1, x0:x1] = dst[y0:y1, x0:x1] * (1 - al) + o[:, :, :3] * 255 * a
    return dst
def scrim_top(F, a, h=820):
    if a <= 0: return F
    g = (1 - np.clip(np.arange(1920) / h, 0, 1)) ** 1.6 * 0.30 * a; return F * (1 - g[:, None, None])
YEL = np.array([61, 200, 255], np.float32); WHT = np.array([255, 255, 255], np.float32)

# ---------- syot (sauh dalam masa SUMBER; sempadan output = s2o) ----------
SH = [('hook', 6.68), ('d1A84', 10.68), ('split1', 13.44), ('whipA', 15.60), ('lot', 17.30), ('kps', 20.60), ('price', 25.55),
      ('comel', 32.76), ('padang', 35.04), ('anak', 38.40), ('best', 43.00), ('pantai', 45.60), ('road', 50.74), ('masjid', 57.28),
      ('dji', 65.84), ('cta', 68.40)]
SB = [(n, s2o(t)) for n, t in SH] + [('end', N / 25)]
SHOT = [(SB[i][0], SB[i][1], SB[i + 1][1]) for i in range(len(SH))]
TO = lambda ts: s2o(ts)                                   # masa sumber -> output (untuk penyegerakan teks dengan ucapan)

# ---------- 2.5D: model kamera aras untuk syot jalan (rujukan sumber 58.5 s) ----------
FPX, CX, YH = 1276.0, 540.0, float(TRK['yh'])           # f anggaran iPhone 1x potret 1080; ufuk dari garis pokok
PSI = np.arctan2(1130 - CX, FPX)                         # arah jalan (titik lenyap x~1130)
def proj(X, Z, Y=0.0): return np.array([CX + FPX * X / Z, YH + FPX * (1.0 - Y) / Z])   # unit = tinggi kamera
def ground_quad(cx_img, cy_img, wid, k, yaw=PSI, lift=0.0):
    """Segi empat atas tanah berpusat pada titik imej (cx,cy), lebar wid (unit tinggi kamera), nisbah sprite k; dijajar arah jalan."""
    Z = FPX / (cy_img - YH); X = (cx_img - CX) * Z / FPX
    w, d = wid, wid * SP[k].shape[0] / SP[k].shape[1]
    ux, uz = np.cos(yaw), -np.sin(yaw)                    # arah merentas jalan
    vx, vz = np.sin(yaw), np.cos(yaw)                     # arah sepanjang jalan (menjauh)
    P = lambda a, b: proj(X + a * ux + b * vx, Z + a * uz + b * vz)
    return np.float32([P(-w / 2, d / 2), P(w / 2, d / 2), P(-w / 2, -d / 2), P(w / 2, -d / 2)])   # TL TR BL BR (atas = jauh)
def billboard(cx_img, cy_img, wid, k, yaw, rise=1.0, lift=0.0):
    """Papan tanda menegak bertiang: kaki tiang pada titik tanah imej (cx,cy); papan dari ketinggian lift ke lift+h; berputar yaw."""
    Z = FPX / (cy_img - YH); X = (cx_img - CX) * Z / FPX; h = wid * SP[k].shape[0] / SP[k].shape[1] * rise
    ux, uz = np.cos(yaw), -np.sin(yaw)
    P = lambda a, y: proj(X + a * ux, Z + a * uz, y)
    return np.float32([P(-wid / 2, lift + h), P(wid / 2, lift + h), P(-wid / 2, lift), P(wid / 2, lift)]), np.float32([P(0, 0), P(0, lift)])
def H_of(k, quad):
    h, w = SP[k].shape[:2]; return cv2.getPerspectiveTransform(np.float32([[0, 0], [w, 0], [0, h], [w, h]]), np.float32(quad))
def track(isrc, quad):
    G = TH.get(isrc)
    if G is None: G = TH[min(TH, key=lambda q: abs(q - isrc))]
    return cv2.perspectiveTransform(quad[:, None, :], G)[:, 0].astype(np.float32)

def standee(dst, k, cx_img, cy_img, wid, r, a, gtrack, tilt=8.0, lift=0.03):
    """Tipografi 2.5D tegak menghadap kamera berdiri pada titik tanah imej (cx,cy) (rujukan jejak). r: 0 = rebah ke belakang atas tanah,
    1 = tegak (condong ke belakang `tilt` darjah). Ekstrusi halus (lapisan gelap ke belakang) + bayang sentuhan kabur di tanah."""
    gw = gtrack(np.float32([[cx_img, cy_img]]))[0]          # jejak HANYA titik sentuhan tanah; geometri tegak dibina semula dalam bingkai
    Z0 = FPX / max(gw[1] - YH, 40.0); X0 = (gw[0] - CX) * Z0 / FPX; gtrack = lambda q: q
    x0, y0, x1, y1 = INK[k]; hs, ws = SP[k].shape[:2]
    wsp = wid * ws / (x1 - x0); h = wsp * hs / ws           # lebar dunia ikut dakwat
    vr = np.array([X0, Z0]) / np.hypot(X0, Z0); u = np.array([vr[1], -vr[0]])   # merentas (tegak lurus sinar pandangan) -> tiada herotan sisi
    ph = np.deg2rad((1 - r) * 90 + tilt)                  # sudut dari menegak
    xo = (ws / 2 - (x0 + x1) / 2) / ws * wsp               # pusat dakwat pada titik tanah
    def quad(off):
        X, Z = X0 + vr[0] * off, Z0 + vr[1] * off
        def P(sx, v):                                      # sx: -0.5..0.5 lebar sprite; v: baris sprite (px)
            d = (y1 - v) / hs * h                          # jarak sepanjang satah dari garis dasar dakwat (ke atas +)
            return proj(X + u[0] * (sx * wsp + xo), Z + u[1] * (sx * wsp + xo) + d * np.sin(ph), lift + d * np.cos(ph))
        return np.float32([P(-0.5, 0), P(0.5, 0), P(-0.5, hs), P(0.5, hs)])
    # bayang sentuhan
    m = np.zeros(dst.shape[:2], np.float32); th = np.linspace(0, 2 * np.pi, 48)
    pts = np.float32([proj(X0 + u[0] * 0.56 * wid * np.cos(q) + vr[0] * (0.10 * wid + 0.08 * wid * np.sin(q)),
                           Z0 + u[1] * 0.56 * wid * np.cos(q) + vr[1] * (0.10 * wid + 0.08 * wid * np.sin(q))) for q in th])
    cv2.fillPoly(m, [np.round(gtrack(pts) * 8).astype(np.int32)], 1.0, cv2.LINE_AA, shift=3)
    m = cv2.GaussianBlur(m, (0, 0), 7)[:, :, None] * 0.55 * a * (0.4 + 0.6 * r); dst *= (1 - m)
    kd = k + '_x'
    if kd not in SP: SP[kd] = SP[k] * np.float32([0.16, 0.42, 0.62, 1.0]); INK[kd] = INK[k]   # kuning gelap (BGR premul)
    n = 7
    for j in range(n, 0, -1):                              # ekstrusi: ~0.10 lebar ke belakang
        placeH(dst, kd, H_of(kd, gtrack(quad(0.012 * wid * j))), a * (0.9 if j > 1 else 1.0))
    placeH(dst, k, H_of(k, gtrack(quad(0.0))), a)
    return dst

# ---------- dinding cahaya sempadan (4B3E) ----------
def light_wall(F, q, grow, draw, nadir=(540, 960)):
    """Sempadan sebagai dinding cahaya: dasar = sempadan dijejak V1; puncak = unjuran jejari dari titik nadir (menegak dalam pandangan atas)."""
    q = q.astype(np.float32); n = np.float32(nadir); top = n + (q - n) * (1 + 0.14 * grow)
    pts = np.vstack([q, q[:1]]); ptt = np.vstack([top, top[:1]]); seg = np.linalg.norm(np.diff(pts, axis=0), axis=1)
    glow = np.zeros_like(F)
    if grow > 0:
        m = np.zeros(F.shape[:2], np.float32)
        for i in range(len(q)):
            cv2.fillConvexPoly(m, np.round(np.array([pts[i], pts[i + 1], ptt[i + 1], ptt[i]]) * 8).astype(np.int32), 1.0, cv2.LINE_AA, shift=3)
        glow += m[:, :, None] * YEL * 0.30 * grow
        for i in range(len(q)):
            cv2.line(glow, tuple(np.round(pts[i]).astype(int)), tuple(np.round(ptt[i]).astype(int)), (WHT * 0.85 * grow).tolist(), 3, cv2.LINE_AA)
        cv2.polylines(glow, [np.round(ptt * 16).astype(np.int32)], False, (YEL * 0.9 * grow).tolist(), 3, cv2.LINE_AA, shift=4)
    if draw > 0:
        path = [pts[0]]; Lr = seg.sum() * draw
        for a, b, s_ in zip(pts[:-1], pts[1:], seg):
            if Lr <= 0: break
            path.append(a + (b - a) * min(1, Lr / s_)); Lr -= s_
        pl = np.round(np.array(path) * 16).astype(np.int32)
        g = np.zeros_like(F); cv2.polylines(g, [pl], False, YEL.tolist(), 26, cv2.LINE_AA, shift=4); glow += cv2.GaussianBlur(g, (0, 0), 14) * 0.9
        F = F + glow; cv2.polylines(F, [pl], False, (235, 250, 255), 5, cv2.LINE_AA, shift=4)
    else: F = F + glow
    return F

# ---------- penyusun syot ----------
_NOWHIP = [False]
def push(F, dx, kother):
    """Whip-pan dua bingkai sebenar: kawasan yang dikosongkan oleh anjakan diisi syot bersebelahan (bukan pantulan cermin)."""
    F = F.astype(np.float32)
    if _NOWHIP[0]: return xf(F, 1.0, dx=dx)
    _NOWHIP[0] = True
    try: G, _ = compose(kother)
    finally: _NOWHIP[0] = False
    G = G.astype(np.float32); out = xf(F, 1.0, dx=dx); oth = xf(G, 1.0, dx=dx - np.sign(dx) * 1080)
    n = int(np.ceil(abs(dx)))
    if dx > 0: out[:, :n] = oth[:, :n]
    else: out[:, 1080 - n:] = oth[:, 1080 - n:]
    return out
def compose(k):
    t = k / 25; name, a, b = next(s for s in SHOT if s[1] - 1e-6 <= t < s[2] - 1e-6) if t < N / 25 else SHOT[-1]
    lt, dur = t - a, b - a; isrc = o2s(k); BG = None; A = None; FR = None; FRONT = []   # BG: latar (teks belakang); FR: hasil
    if name == 'hook':
        s = kf(lt, [(0, 1.30), (0.9, 1.12), (4.0, 1.16)], eo); F, A = presenter(isrc, s, 540, 780)
        F = scrim_top(F.astype(np.float32), 1.0); BG = F.copy()
        L1 = ['h_tanah', 'h_sebelah', 'h_padang', 'h_bola']; L2 = ['h_pantai', 'h_pun', 'h_dekat']
        def row(ids, gap): ws = [sz(i)[0] for i in ids]; tot = sum(ws) + gap * (len(ids) - 1); return ws, tot
        w1, t1 = row(L1, 22); w2, t2 = row(L2, 28); f1 = 800 / t1; f2 = min(1.0, 800 / t2)
        grow = 1 + 0.045 * ss(lt / 3.6); ex = ei((lt - 3.55) / 0.45)
        x = 510 - t1 * f1 / 2
        for i, (idn, w) in enumerate(zip(L1, w1)):
            p = (lt - 0.05 - 0.11 * i) / 0.34
            place(BG, idn, 510 + (x + w * f1 / 2 - 510) * grow, 382 - 34 * ex + 26 * (1 - eo(p)), f1 * grow * (1.45 - 0.45 * bo(p)), c01(p * 2) * (1 - ex))
            x += (w + 22) * f1
        x = 510 - t2 * f2 / 2
        for i, (idn, w) in enumerate(zip(L2, w2)):
            p = (lt - 0.62 - 0.13 * i) / 0.36
            place(BG, idn, 510 + (x + w * f2 / 2 - 510) * grow, 486 - 34 * ex + 30 * (1 - eo(p)), f2 * grow * (1.7 - 0.7 * bo(p)), c01(p * 2) * (1 - ex), rot=-3 * (1 - eo(p)))
            x += (w + 28) * f2
    elif name == 'd1A84':
        s = kf(lt, [(0, 1.12), (0.5, 1.03), (dur, 1.10)], eo); F = look(xf(drone('1A84', lt), s), 1.04).astype(np.float32); F = scrim_top(F, 1.0, 900)
        ex = ei((lt - (dur - 0.35)) / 0.35)
        place(F, 'lot1', 96 - 60 * (1 - eo((lt - 0.12) / 0.4)), 340, 1.0, c01((lt - 0.12) / 0.2) * (1 - ex), ax=0, ay=0, rev=eo((lt - 0.12) / 0.45))
        place(F, 'lot2', 96 - 60 * (1 - eo((lt - 0.30) / 0.4)), 478, 1.0, c01((lt - 0.30) / 0.2) * (1 - ex), ax=0, ay=0, rev=eo((lt - 0.30) / 0.45))
        place(F, 'loc', 96, 668, 1.0, c01((lt - 0.7) / 0.3) * (1 - ex), ax=0, ay=0, rev=eo((lt - 0.7) / 0.5))
        FR = F
    elif name == 'split1':
        P, _ = presenter(isrc, 1.20, 540, 800, 0, -250); D = look(drone('1836', 1.68 + lt), 1.04)
        sy = kf(lt, [(0, 1920), (0.5, 1010), (dur - 0.32, 1010), (dur, 1920)], lambda u: eo(u) if lt < 1 else ei(u))
        sy = int(round(sy)); F = P.astype(np.float32)
        if sy < 1920:
            Dsh = xf(D, 1.0, 540, 960, 0, 555 + (sy - 1010))
            F[sy:] = Dsh[sy:]
            g = np.zeros((1920, 1080, 3), np.float32); cv2.line(g, (0, sy), (1080, sy), YEL.tolist(), 10); F += cv2.GaussianBlur(g, (0, 0), 9) * 0.8
            cv2.line(F, (0, sy), (1080, sy), YEL.tolist(), 5, cv2.LINE_AA)
        o = c01((lt - 0.35) / 0.25) * (1 - ei((lt - (dur - 0.4)) / 0.3))
        place(F, 'pk1', 96, sy - 168, 1.0, o, ax=0, ay=0, rev=eo((lt - 0.35) / 0.4))
        place(F, 'pk2', 96, sy - 128, 1.0, o, ax=0, ay=0, rev=eo((lt - 0.45) / 0.45))
        place(F, 'pk3', 96, sy + 34, 1.0, o, ax=0, ay=0, rev=eo((lt - 0.75) / 0.45))
        FR = F
    elif name == 'whipA':
        s = kf(lt, [(0, 1.04), (dur, 1.12)]); F, _ = presenter(isrc, s, 540, 820)
        w = ei((lt - (dur - 0.28)) / 0.28)
        if w > 0 and not _NOWHIP[0]: F = mblur(push(F, w * 760, int(round(b * 25))), 4 + w * 150)
        FR = F.astype(np.float32)
    elif name == 'lot':
        j = min(int(round(lt * 50)), 388); f = look(drone('4B3E', lt), 1.03); q = VF[j]
        cen = q.mean(0); vg = np.zeros((1920, 1080), np.float32); cv2.fillConvexPoly(vg, np.round(cv2.convexHull(q.astype(np.float32))[:, 0] * 8).astype(np.int32), 1.0, cv2.LINE_AA, shift=3)
        vg = cv2.GaussianBlur(vg, (0, 0), 60); dim = 0.38 * eo((lt - 0.9) / 0.6)
        F = f.astype(np.float32) * (1 - dim * (1 - np.clip(vg * 1.6, 0, 1)))[:, :, None]
        F = light_wall(F, q, eo((lt - 0.45) / 0.9), eo((lt - 0.25) / 0.9))
        Hm = cv2.findHomography(VF[0].astype(np.float32), q.astype(np.float32))[0]
        # dekal "6,081 KPS" terbaring atas lot (koordinat bingkai-0 -> homografi lot)
        c0 = VF[0].mean(0); kw, kh = sz('kps_big'); s0 = 300 / kw
        def decal(idn, cx, cy, s_, o, rv):
            h, w = SP[idn].shape[:2]; sc = s_ / 2
            A0 = np.array([[sc, 0, cx - w * sc / 2], [0, sc, cy - h * sc / 2], [0, 0, 1]]); placeH(F, idn, Hm @ A0, o, rev=rv)
        pa = eo((lt - 0.75) / 0.5)
        decal('kps_big', c0[0], c0[1] - 34, s0 * (0.86 + 0.14 * pa), pa * 0.97, pa)
        decal('kps_unit', c0[0], c0[1] + 62, s0 * 1.05 * (0.86 + 0.14 * pa), pa * 0.97, pa)
        tp = c01((lt - 1.4) / 0.3); tl = cv2.perspectiveTransform(np.float32([[VF[0][2]]]), Hm)[0, 0]
        place(F, 'pt', tl[0] - 6, tl[1] - 150, 1.0, tp, ax=0, ay=0, rev=eo((lt - 1.4) / 0.4))
        place(F, 'm2', tl[0] - 6, tl[1] - 100, 1.0, tp, ax=0, ay=0, rev=eo((lt - 1.55) / 0.4))
        w = 1 - eo(lt / 0.28)
        if w > 0 and not _NOWHIP[0]: F = mblur(push(F, -w * 760, int(round(a * 25)) - 1), 4 + w * 150)
        FR = F
    elif name == 'kps':
        t14 = TO(22.15) - a
        s = kf(lt, [(0, 1.0), (max(0.01, t14 - 0.05), 1.03), (t14 + 0.30, 1.16), (dur, 1.20)], eo)
        dx = 70 * ss(lt / 0.6); F, _ = presenter(isrc, s, 540, 900, dx); F = scrim_top(F.astype(np.float32), 0.8)
        ex = ei((lt - (dur - 0.3)) / 0.3); o = 1 - ex; X = 96 - 120 * ex
        place(F, 'r1', X, 300, 1.0, c01((lt - 0.25) / 0.2) * o, ax=0, ay=0, rev=eo((lt - 0.25) / 0.5))
        p = (lt - t14) / 0.38; w2, h2 = sz('r2'); w3, h3 = sz('r3'); f2 = min(1.0, (840 - w3 - 26) / w2); Y2 = 362
        place(F, 'r2', X + w2 * f2 / 2, Y2 + h2 * f2 / 2, f2 * (1.5 - 0.5 * bo(p)), c01(p * 2.5) * o)
        place(F, 'r3', X + w2 * f2 + 26, Y2 + h2 * f2, 1.0, c01((lt - t14 - 0.22) / 0.2) * o, ax=0, ay=1, rev=eo((lt - t14 - 0.22) / 0.4))
        place(F, 'r4', X, Y2 + h2 * f2 + 26, 1.0, c01((lt - t14 - 0.4) / 0.2) * o, ax=0, ay=0, rev=eo((lt - t14 - 0.4) / 0.4))
        FR = F
    elif name == 'price':
        t388 = TO(28.40) - a
        s = kf(lt, [(0, 1.0), (t388 - 0.08, 1.02), (t388 + 0.30, 1.20), (dur - 0.5, 1.23), (dur, 1.12)], eo)
        F, A = presenter(isrc, s, 540, 1150); F = scrim_top(F.astype(np.float32), 0.9); BG = F.copy()
        tD = TO(25.62) - a; ex = ei((lt - (TO(26.95) - a)) / 0.3)
        for i, idn in enumerate(['d1', 'd2', 'd3']):
            p = (lt - tD - 0.02 - 0.27 * i) / 0.32
            place(BG, idn, 540, 330 + 92 * i, (1.5 - 0.5 * bo(p)) * (1 + 0.25 * ex), c01(p * 2.5) * (1 - ex), rot=(-4 if i == 2 else 0) * (1 - eo(p)))
        tP = TO(27.35) - a; oP = c01((lt - tP) / 0.25)
        place(BG, 'p1', 540, 485, 1.0, oP, rev=eo((lt - tP) / 0.5))
        p = (lt - t388) / 0.40; w3, h3 = sz('p3'); w2_, h2_ = sz('p2'); f3 = min(1.0, (830 - w2_ - 14) / w3)
        x0 = 510 - (w2_ + 14 + w3 * f3) / 2; Y3 = 540
        place(BG, 'p2', x0, Y3, 1.0, c01((lt - t388 + 0.05) / 0.2), ax=0, ay=0, rev=eo((lt - t388 + 0.05) / 0.3))
        place(BG, 'p3', x0 + w2_ + 14 + w3 * f3 / 2, Y3 + h3 * f3 / 2, f3 * (1.35 - 0.35 * bo(p)), c01(p * 2.5))
    elif name == 'comel':
        s = kf(lt, [(0, 1.14), (dur, 1.18)]); F, _ = presenter(isrc, s, 540, 900, -30); FR = F.astype(np.float32)
    elif name == 'padang':
        s = kf(lt, [(0, 1.0), (dur, 1.05)]); F, _ = presenter(isrc, s, 540, 960, 40 * ss(lt / 1.0)); F = scrim_top(F.astype(np.float32), 0.7)
        tp = TO(36.95) - a; ex = ei((lt - (dur - 0.3)) / 0.3)
        place(F, 'c1', 96 - 90 * (1 - eo((lt - tp + 0.45) / 0.4)), 330, 1.0, c01((lt - tp + 0.45) / 0.2) * (1 - ex), ax=0, ay=0)
        p = (lt - tp) / 0.36; w, h = sz('c2'); f2 = min(1.0, 840 / w)
        place(F, 'c2', 96 + w * f2 / 2, 450 + h * f2 / 2, f2 * (1.4 - 0.4 * bo(p)), c01(p * 2.5) * (1 - ex), rot=-2 * (1 - eo(p)))
        FR = F
    elif name == 'anak':
        tJ = TO(40.40) - a
        F, _ = presenter(isrc, kf(lt, [(0, 1.06), (tJ, 1.1), (dur, 1.16)]), 540, 900); F = scrim_top(F.astype(np.float32), 0.7)
        ex = ei((lt - tJ + 0.1) / 0.3)
        for i, idn in enumerate(['a1', 'a2']):
            p = (lt - 0.05 - 0.45 * i) / 0.34; w, h = sz(idn); f_ = min(1.0, 840 / w)
            place(F, idn, 540, 360 + 112 * i, f_ * (1.5 - 0.5 * bo(p)) * (1 + 0.2 * ex), c01(p * 2.5) * (1 - ex))
        d = eo((lt - tJ) / 0.5)
        if d > 0:                                           # skrin pisah pepenjuru: 4B3E 4.0–6.3 s (jalan tar bersempadan lot, kelajuan asal)
            J = look(drone('4B3E', 4.0 + max(0, lt - tJ)), 1.04).astype(np.float32)
            yl, yr = 1920 + (1240 - 1920) * d, 1920 + (960 - 1920) * d
            yy = yl + (yr - yl) * (np.arange(1080) / 1079.0)
            m = (np.arange(1920)[:, None] >= yy[None, :]).astype(np.float32); m = cv2.GaussianBlur(m, (0, 0), 1.2)[:, :, None]
            J = xf(J, 1.06, 640, 1500, 0, 140 * (1 - d))
            F = F * (1 - m) + J * m
            g = np.zeros_like(F); pts = np.int32([[0, round(yl)], [1080, round(yr)]]); cv2.line(g, tuple(pts[0]), tuple(pts[1]), YEL.tolist(), 10); F += cv2.GaussianBlur(g, (0, 0), 9) * 0.8
            cv2.line(F, tuple(pts[0]), tuple(pts[1]), YEL.tolist(), 5, cv2.LINE_AA)
            ang = np.degrees(np.arctan2(yr - yl, 1080)); o = c01((lt - tJ - 0.25) / 0.25)
            cx, cy = 96, yl + (yr - yl) * (96 / 1080)
            place(F, 'j1', cx + 10, cy - 128 + 0, 1.0, o, ax=0, ay=0, rot=ang, rev=eo((lt - tJ - 0.25) / 0.4))
            place(F, 'j2', cx + 6, cy - 86, 1.0, o, ax=0, ay=0, rot=ang, rev=eo((lt - tJ - 0.35) / 0.45))
        FR = F
    elif name == 'best':
        s = kf(lt, [(0, 1.0), (dur, 1.30)], lambda u: u * u * (3 - 2 * u)); F, _ = presenter(isrc, s, 540, 820)
        F = scrim_top(F.astype(np.float32), 0.7); tb = TO(43.96) - a; p = (lt - tb) / 0.34; w, h = sz('best')
        place(F, 'best', 540, 380, min(1, 840 / w) * (1.5 - 0.5 * bo(p)), c01(p * 2.5) * (1 - ei((lt - (dur - 0.35)) / 0.25)))
        wv = ei((lt - (dur - 0.30)) / 0.30)
        if wv > 0 and not _NOWHIP[0]: F = mblur(push(F, wv * 620, int(round(b * 25))), 6 + wv * 140)
        FR = F
    elif name == 'pantai':
        F = look(xf(drone('144', 2.60 + lt * 0.56), kf(lt, [(0, 1.0), (dur, 1.08)])), 1.04).astype(np.float32); F = scrim_top(F, 1.0, 900)
        wv = 1 - eo(lt / 0.32)
        if wv > 0 and not _NOWHIP[0]: F = mblur(push(F, -wv * 620, int(round(a * 25)) - 1), 6 + wv * 140)
        # "Pantai Bisikan Bayu dalam 600 meter je." — tajuk pada "Pantai", 600 pada "enam ratus", M pada "meter"
        tp = max(0.45, TO(46.45) - a); t6 = TO(48.38) - a; tm_ = TO(49.44) - a; ex = ei((lt - (dur - 0.25)) / 0.25)
        G = kf(lt, [(tp, 1.0), (dur, 1.045)], ss)               # skala kumpulan perlahan (sauh kiri-atas 96,318)
        gp = lambda x, y: (96 + (x - 96) * G, 318 + (y - 318) * G)
        place(F, 'pb1', *gp(96, 318), G * (1.06 - 0.06 * eo((lt - tp) / 0.5)), c01((lt - tp) / 0.15) * (1 - ex), ax=0, ay=0, rev=eo((lt - tp) / 0.45))
        p = (lt - t6) / 0.42; w, h = sz('pb2')
        place(F, 'pb2', *gp(96 + w / 2, 400 + h / 2), G * (1.45 - 0.45 * bo(p)), c01(p * 2.5) * (1 - ex))
        q = (lt - tm_) / 0.32
        place(F, 'pb3', *gp(96 + w + 18, 400 + h - 6), G * (1.3 - 0.3 * eo(q)), c01(q * 2.5) * (1 - ex), ax=0, ay=1)
        FR = F
    elif name in ('road', 'masjid'):
        segs = [(TO(50.74), TO(53.32) if TO(53.32) else TO(53.68)), (TO(53.68), b)] if name == 'road' else [(TO(57.28), TO(58.08)), (TO(58.08), TO(61.08)), (TO(61.08), b)]
        si = [i for i, (u, v) in enumerate(segs) if u - 1e-6 <= t < v] or [len(segs) - 1]; si = si[0]
        if name == 'road': s, ax_, ay_ = ([1.24, 1.0][si], 600, 1200)
        else: s, ax_, ay_ = ([1.14, 1.0, kf(t - segs[2][0], [(0, 1.0), (segs[2][1] - segs[2][0], 1.06)])][si], 800, 1300)
        F, A = presenter(isrc, s, ax_, ay_); F = F.astype(np.float32); BG = F.copy()
        def gtrack(quad): q = track(isrc, quad); return (q - [ax_, ay_]) * s + [ax_, ay_]
        if name == 'road':
            ex = ei((lt - (dur - 0.3)) / 0.3)
            if si == 1:                                     # 500 M: satah tegak menghadap kamera, berdiri atas jalan (dijejak), bangkit dari tanah
                t5 = TO(53.68) + 0.05; r = c01(bo(c01((t - t5) / 0.75))); o = c01((t - t5) / 0.2) * (1 - ei((t - TO(55.75)) / 0.3))   # keluar sebelum presenter melangkah ke kiri
                if o > 0: standee(BG, 'g500', 340, 1220, 0.90, r, o, gtrack)
            o = c01((lt - 0.35) / 0.25) * (1 - ex); rv = eo((lt - 0.35) / 0.5)   # tajuk 2D kekal merentas dua segmen (lapisan hadapan)
            FRONT.append(lambda X: place(X, 'gju', 96, 330, 0.62, o, ax=0, ay=0, rev=rv))
        else:
            tm = TO(59.25); tpn = TO(63.20)
            d0 = track(isrc, np.float32([[540, 1000]]))[0] - [540, 1000]      # ikut gerak kamera (paralaks langit 0.5)
            wm_w, wm_h = sz('wm'); wp_w, wp_h = sz('wp')
            def way(idn, cx, cy, tin, tout, ph, ymin):
                o = c01((t - tin) / 0.35) * (1 - ei((t - (tout - 0.25)) / 0.25))
                if o <= 0: return
                e = eo((t - tin) / 0.55); bob = 3.0 * np.sin((t - tin) * 2.2 + ph)
                x = cx + 0.5 * d0[0]; y = cy + 0.5 * d0[1] + 46 * (1 - e) + bob
                x, y = (x - ax_) * s + ax_, (y - ay_) * s + ay_
                hw = sz(idn)[0] * s / 2; x = min(max(x, 64 + hw), 956 - hw); y = max(y, ymin)   # kekal dalam zon selamat
                place(BG, idn, x, y, 0.92 * (0.90 + 0.10 * e) * s, o, blur=5 * (1 - e))
            wm_w, wm_h, wp_w, wp_h = 0.92 * wm_w, 0.92 * wm_h, 0.92 * wp_w, 0.92 * wp_h
            way('wm', 96 + wm_w / 2, 236 + wm_h / 2, tm, b, 0.0, 232 + wm_h / 2)
            way('wp', 950 - wp_w / 2, 236 + wm_h + 20 + wp_h / 2, tpn, b, 1.7, 232 + wm_h + 20 + wp_h / 2)
    elif name == 'dji':
        F = look(xf(drone('DJI', 7.56 + lt * 0.9), kf(lt, [(0, 1.0), (dur, 1.08)])), 1.05).astype(np.float32); F = scrim_top(F, 1.0, 900)
        tc = TO(66.30) - a; ex = 0
        place(F, 'com1', 96 - 80 * (1 - eo((lt - tc + 0.3) / 0.4)), 330, 1.0, c01((lt - tc + 0.3) / 0.2), ax=0, ay=0)
        p = (lt - tc - 0.15) / 0.4; w, h = sz('com2')
        place(F, 'com2', 96 + w / 2, 470 + h / 2, 1.5 - 0.5 * bo(p), c01(p * 2.5), rot=-4 * (1 - eo(p)) - 2)
        FR = F
    elif name == 'cta':
        tq, tj = TO(68.96), TO(70.04)
        s = 1.30 if t < tq else (1.46 if t < tj else kf(t - tj, [(0, 1.26), (b - tj, 1.33)]))
        F, A = presenter(isrc, s, 540, 1260); F = scrim_top(F.astype(np.float32), 0.8); BG = F.copy()
        up = eo((t - tj) / 0.45)
        for i, idn in enumerate(['q1', 'q2']):
            p = (t - tq - 0.12 * i) / 0.34; w, h = sz(idn); f_ = min(1, 820 / w)
            place(BG, idn, 510, 340 + 130 * i - up * (60 + 40 * i), f_ * (1.5 - 0.5 * bo(p)) * (1 - 0.32 * up), c01(p * 2.5))
        p = (t - tj - 0.15) / 0.45
        pul = 1 + 0.025 * np.sin(max(0, t - tj - 0.6) * 2 * np.pi / 0.9) * c01((t - tj - 0.6) / 0.3)
        FRONT.append(lambda X: place(X, 'cta', 510, 560, 0.84 * (0.6 + 0.4 * bo(p)) * pul, c01(p * 3)))
    # --- komposit: teks belakang (BG) di bawah matte presenter, kemudian lapisan hadapan ---
    if FR is None:
        if BG is not None and A is not None:
            al = A.astype(np.float32)[:, :, None] / 255; FR = F.astype(np.float32) * al + BG * (1 - al)
        else: FR = (BG if BG is not None else F).astype(np.float32)
    for fn in FRONT: fn(FR)
    return FR, name

def subtitles(F, t, CU):
    for j, c in enumerate(CU):
        if c['t0'] <= t < c['t1']:
            p = eo((t - c['t0']) / 0.14); place(F, ('sub', j), 510, 1392 + 10 * (1 - p), 1.0, p)   # zon selamat: x 60–960, y 220–1470
    return F

IDS = ['h_tanah', 'h_sebelah', 'h_padang', 'h_bola', 'h_pantai', 'h_pun', 'h_dekat', 'loc', 'lot1', 'lot2', 'pk1', 'pk2', 'pk3', 'kps_big', 'kps_unit', 'm2', 'pt',
           'r1', 'r2', 'r3', 'r4', 'd1', 'd2', 'd3', 'p1', 'p2', 'p3', 'c1', 'c2', 'a1', 'a2', 'j1', 'j2', 'best', 'pb1', 'pb2', 'pb3', 'g500', 'gju', 'wm', 'wp',
           'com1', 'com2', 'q1', 'q2', 'cta']

if __name__ == '__main__':
    PREV = '--preview' in sys.argv; args = [x for x in sys.argv[1:] if not x.startswith('--')]
    a_ = float(args[0]) if len(args) > 1 else 0; b_ = float(args[1]) if len(args) > 1 else N / 25
    name = args[2] if len(args) > 2 else 'TA-V2-PRATONTON'
    k0, k1 = int(round(a_ * 25)), min(N, int(round(b_ * 25)))
    CU = cues()
    build_sprites(IDS, [c['html'] for c in CU])
    OW, OH = (720, 1280) if PREV else (1080, 1920)
    vid = f'work/{name}_v.mp4'
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{OW}x{OH}', '-r', '25', '-i', '-', '-c:v', 'libx264',
                           '-preset', 'fast' if PREV else 'slow', '-crf', '18' if PREV else '14', '-profile:v', 'high', '-pix_fmt', 'yuv420p', vid], stdin=subprocess.PIPE)
    log = []
    for k in range(k0, k1):
        F, nm = compose(k); F = subtitles(F, k / 25, CU)
        o8 = np.clip(F, 0, 255).astype(np.uint8)
        if PREV: o8 = cv2.resize(o8, (OW, OH), interpolation=cv2.INTER_AREA)
        ff.stdin.write(o8.tobytes()); log.append((k, nm, o2s(k)))
        if k % 100 == 0: print(f'komposit {k - k0}/{k1 - k0}', flush=True)
    ff.stdin.close(); ff.wait(); json.dump(log, open(f'work/{name}_log.json', 'w'))
    os.makedirs('renders', exist_ok=True); fin = f'renders/{name}-{OW}x{OH}-25fps.mp4'
    subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', vid, '-ss', f'{k0 / 25}', '-t', f'{(k1 - k0) / 25}', '-i', 'work/audio_v2_sfx.wav' if '--sfx' in sys.argv else 'work/audio_v2.wav', '-map', '0:v', '-map', '1:a',
                    '-c:v', 'copy', '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', '-shortest', fin], check=True)
    print(fin, k1 - k0, 'bingkai')
