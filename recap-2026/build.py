#!/usr/bin/env python3
"""Recap Mahligai Idaman 2026 - 'Setiap Rumah Ada Cerita'.
Film-strip mini documentary renderer (9:16, 30fps). Pipes raw frames to ffmpeg."""
import sys, os, math, subprocess, json
import numpy as np, cv2
from PIL import Image, ImageDraw, ImageFont, ImageOps
import pillow_heif
pillow_heif.register_heif_opener()

S = '/tmp/claude-0/s/406360602281/scratchpad/recap'
DL, HI, AS = f'{S}/dl', f'{S}/hi', f'{S}/assets'
FD = '/tmp/claude-0/s/406360602281/scratchpad/fonts'
MONT = FD + '/package/files/montserrat-latin-{}-normal.woff2'
PF = FD + '/pf/package/files/playfair-display-latin-{}-{}.woff2'
W, H, FPS = 1080, 1920, 30
TOTAL = 71.0
OUT = sys.argv[1] if len(sys.argv) > 1 else f'{S}/video.mp4'
PREVIEW = os.environ.get('PREVIEW')  # comma list of times -> png stills

# palette
IVORY = np.array([244, 236, 224], np.float32)
NUDE = np.array([221, 196, 172], np.float32)
MAROON = (110, 28, 40)
GOLD = (201, 164, 92)
STRIP = np.array([104, 30, 40], np.float32)
CG = FD + '/cormorant-garamond/package/files/cormorant-garamond-latin-{}-{}.woff2'
CZ = FD + '/cinzel/package/files/cinzel-latin-{}-normal.woff2'
GV = FD + '/great-vibes/package/files/great-vibes-latin-400-normal.woff2'

STRIP_HW = 470          # strip half width (world px)
WIN_W = 780             # window width
GAP = 64

def ease(x):
    x = min(max(x, 0.0), 1.0)
    return x * x * (3 - 2 * x)

def ease_io(x):
    x = min(max(x, 0.0), 1.0)
    return 0.5 - 0.5 * math.cos(math.pi * x)

# ---------------------------------------------------------------- shots
# kind: v (video) / p (photo); mode: strip / full; src in-point (video)
# focus: (fx, fy) crop centre fraction; aspect override for windows
SH = []
def shot(name, kind, src, start, end, mode='strip', vin=0.0, label=None,
         focus=(0.5, 0.5), aspect=None, zoom_at=None, ang=0.0, s=None, amb=0.22, kb=(1.0, 1.08)):
    SH.append(dict(name=name, kind=kind, src=src, start=start, end=end, mode=mode,
                   vin=vin, label=label, focus=focus, aspect=aspect, zoom_at=zoom_at,
                   ang=ang, s=s, amb=amb, kb=kb))

shot('A0', 'p', 'Photo 03-01-2026, 11 37 12 AM.jpg', 1.0, 3.6, label='JAN 2026  ·  PENYERAHAN KUNCI PERTAMA', ang=-1.2,
     focus=(0.62, 0.55))
shot('A1', 'p', 'Penyerahan Kunci Terakhir 2026.jpg', 3.6, 6.2, label='PENYERAHAN KUNCI TERAKHIR 2026', ang=0.0,
     focus=(0.5, 0.52))
shot('B1', 'p', 'Live Cabutan Bertuah.JPG', 9.0, 11.6, label='JAN 2026  ·  LIVE CABUTAN BERTUAH', ang=-1.6)
shot('B2', 'v', 'Iftar_Perdana.mov', 11.6, 14.2, mode='full', vin=1.6, zoom_at=12.5,
     label='MAC 2026  ·  IFTAR PERDANA')
shot('B3', 'p', 'Iftar Perdana.HEIC', 14.2, 15.8, label='MAC 2026  ·  IFTAR PERDANA', focus=(0.5, 0.55), ang=1.4)
shot('B5', 'v', 'IMG_8458.mov', 15.8, 17.4, vin=0.4, label='SAMBUTAN AIDILFITRI', ang=-1.3)
shot('B6', 'p', 'IMG_7194.HEIC', 17.4, 19.4, label='SAMBUTAN AIDILFITRI', ang=1.2, kb=(1.0, 1.06))
shot('B4', 'v', 'Eskpo_Bina_Rumah_Mydin_Tunjong.mov', 19.4, 22.4, vin=2.6,
     label='MEI 2026  ·  EKSPO BINA RUMAH · MYDIN TUNJONG', ang=-1.2)
shot('C1', 'v', 'Mesyuarat.mov', 22.4, 25.4, mode='full', vin=5.6, zoom_at=23.0,
     label='OGOS 2026  ·  MESYUARAT')
shot('C2', 'v', 'IMG_1734.mov', 25.4, 27.6, vin=0.4, label='OGOS 2026', ang=1.5)
shot('C3', 'v', 'Sesi_Konsultasi.mov', 27.6, 30.2, vin=3.6, label='NOV 2026  ·  SESI KONSULTASI', ang=-1.3)
shot('D1', 'p', 'Tapak Pembinaan.jpg', 30.2, 32.0, label='TAPAK PEMBINAAN', ang=1.2)
shot('D1b', 'p', 'IMG_7193.JPG', 32.0, 33.6, ang=-1.1, kb=(1.0, 1.1))
shot('D2', 'v', 'Tukang.mov', 33.6, 36.4, mode='full', vin=0.3, zoom_at=34.2, label='OKT 2026  ·  TUKANG')
shot('D3', 'p', 'Tukang.jpg', 36.4, 38.0, ang=-1.4, focus=(0.55, 0.5))
shot('D4', 'p', 'Tapak Pembinaan.JPG', 38.0, 40.6, label='NOV 2026  ·  TAPAK PEMBINAAN', ang=1.0, kb=(1.0, 1.12))
shot('E1', 'v', 'Team_Building.mov', 40.6, 44.2, vin=0.0, label='JUL 2026  ·  TEAM BUILDING', ang=-1.0, amb=0.9)
shot('E2', 'p', 'Team Building.JPG', 44.2, 45.6, label='JUL 2026  ·  TEAM BUILDING', ang=1.3)
shot('E3', 'p', 'Kerjasama Bersama Ren.JPG', 45.6, 47.0, label='KERJASAMA', ang=-1.3)
shot('E4', 'p', '0fba6ec7-90f8-4f73-8bb5-c21925f2b5f1.jpg', 47.0, 48.4, ang=1.2)
shot('E5', 'p', 'IMG_1762.HEIC', 48.4, 49.8, label='OGOS 2026', ang=-1.2, focus=(0.5, 0.55))
shot('E6', 'v', 'IMG_3412.mov', 49.8, 51.6, vin=3.2, label='OKT 2026', ang=1.2)
shot('F1', 'v', 'Open_Day.mov', 51.6, 54.4, mode='full', vin=0.2, zoom_at=52.15,
     label='SEP 2026  ·  OPEN DAY')
shot('F2', 'p', 'Program Open Day.JPG', 54.4, 56.0, label='SEP 2026  ·  OPEN DAY', ang=-1.3)
shot('F3', 'p', 'Projek Siap.jpg', 56.0, 57.4, label='PROJEK SIAP', ang=1.3)
shot('F3b', 'p', 'IMG_2729.HEIC', 57.4, 58.8, label='SEP 2026', ang=-1.2, focus=(0.5, 0.6))
shot('F4', 'v', 'Sesi_Penyerahan_Kunci.mov', 58.8, 60.8, vin=1.7, label='OGOS 2026  ·  PENYERAHAN KUNCI', ang=1.2)
shot('F6', 'v', 'IMG_6495.mov', 60.8, 62.2, vin=6.2, label='DIS 2026', ang=-1.0)
# fast montage (recap of meaningful moments)
MONT_SRC = [('IMG_7194.HEIC', 'p'), ('Photo 03-01-2026, 11 37 12 AM.jpg', 'p'), ('Iftar Perdana.HEIC', 'p'),
            ('Team Building.JPG', 'p'), ('Program Open Day.JPG', 'p'), ('Penyerahan Kunci Terakhir 2026.jpg', 'p')]
mt = [62.2, 62.58, 62.9, 63.16, 63.36, 63.52]
for i, (src, k) in enumerate(MONT_SRC):
    shot(f'M{i}', k, src, mt[i], mt[i + 1] if i + 1 < len(mt) else 63.65, ang=(1 if i % 2 else -1) * 1.5)
shot('G2', 'v', 'IMG_6810.mov', 63.65, 66.6, vin=0.0, label='DIS 2026', ang=0.0, s=1.18)
END_T = 66.2

SECTIONS = [(9.2, 13.8, 'PERMULAAN'), (22.6, 26.8, 'PERANCANGAN'), (30.4, 34.2, 'PROSES'),
            (40.8, 45.0, 'MANUSIA DI SEBALIK PROJEK'), (51.8, 56.0, 'HASIL & KENANGAN')]
SUBS = []

# ---------------------------------------------------------------- media
class VidReader:
    def __init__(self, path):
        self.cap = cv2.VideoCapture(path)
        self.idx = -1
        self.frame = None
        self.n = int(self.cap.get(cv2.CAP_PROP_FRAME_COUNT))
    def get(self, t):
        fi = max(0, min(self.n - 1, int(round(t * FPS))))
        if self.frame is None or fi < self.idx or fi > self.idx + 60:
            self.cap.set(cv2.CAP_PROP_POS_FRAMES, fi)
            self.idx = fi - 1
        while self.idx < fi:
            ok, fr = self.cap.read()
            if not ok:
                break
            self.frame = cv2.cvtColor(fr, cv2.COLOR_BGR2RGB)
            self.idx += 1
        return self.frame

photo_cache = {}
def load_photo(fn):
    if fn not in photo_cache:
        im = ImageOps.exif_transpose(Image.open(f'{DL}/{fn}')).convert('RGB')
        im.thumbnail((2200, 2200), Image.LANCZOS)
        photo_cache[fn] = np.asarray(im)
    return photo_cache[fn]

readers = {}
frozen = {}
for sh in SH:
    if sh['kind'] == 'v':
        key = sh['name']
        readers[key] = VidReader(f"{HI}/{sh['src']}")
        r = VidReader(f"{HI}/{sh['src']}")
        frozen[key] = r.get(sh['vin'] + 0.3).copy()
        r.cap.release()
        src_h, src_w = frozen[key].shape[:2]
    else:
        im = load_photo(sh['src'])
        src_h, src_w = im.shape[:2]
    asp = sh['aspect'] or (src_w / src_h)
    asp = max(asp, 9 / 16)
    sh['asp'] = asp
    sh['ww'] = WIN_W
    sh['wh'] = int(round(WIN_W / asp))

# world layout: windows stacked vertically
y = 0.0
for sh in SH:
    sh['y0'] = y
    sh['yc'] = y + sh['wh'] / 2
    y += sh['wh'] + GAP
STRIP_TOP = -260.0
STRIP_BOT = y + 400
for sh in SH:
    if sh['s'] is None:
        sh['s'] = 0.80 if sh['asp'] < 1.0 else 1.14
    sh['s_full'] = W / sh['ww']

def warm(img):
    f = img.astype(np.float32)
    f[..., 0] = f[..., 0] * 1.035 + 3
    f[..., 2] = f[..., 2] * 0.955
    f = (f - 128) * 1.03 + 128
    return np.clip(f, 0, 255).astype(np.uint8)

def crop_rect(srcw, srch, asp, focus, zoom):
    if srcw / srch > asp:
        ch = srch; cw = srch * asp
    else:
        cw = srcw; ch = srcw / asp
    cw /= zoom; ch /= zoom
    cx = focus[0] * srcw; cy = focus[1] * srch
    x0 = min(max(cx - cw / 2, 0), srcw - cw)
    y0 = min(max(cy - ch / 2, 0), srch - ch)
    return x0, y0, cw, ch

def content(sh, t, outw, outh, active=True):
    """content image of shot at time t, resized to outw x outh."""
    dur = sh['end'] - sh['start'] + 0.7
    prog = min(max((t - (sh['start'] - 0.35)) / dur, 0), 1)
    if sh['kind'] == 'v':
        lt = sh['vin'] + max(0.0, t - (sh['start'] - 0.35))
        img = readers[sh['name']].get(lt) if active else frozen[sh['name']]
        zoom = 1.0 + 0.03 * prog
    else:
        img = load_photo(sh['src'])
        zoom = sh['kb'][0] + (sh['kb'][1] - sh['kb'][0]) * (prog if active else 0)
    h, w = img.shape[:2]
    x0, y0, cw, ch = crop_rect(w, h, outw / outh, sh['focus'], zoom)
    M = np.array([[outw / cw, 0, -x0 * outw / cw], [0, outh / ch, -y0 * outh / ch]], np.float32)
    interp = cv2.INTER_AREA if cw > outw * 1.3 else cv2.INTER_LINEAR
    if interp == cv2.INTER_AREA:
        sub = img[int(y0):int(y0 + ch), int(x0):int(x0 + cw)]
        return cv2.resize(sub, (outw, outh), interpolation=cv2.INTER_AREA)
    return cv2.warpAffine(img, M, (outw, outh), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_REFLECT)

# ---------------------------------------------------------------- camera
def hold_cam(sh, t):
    # slight drift during hold
    prog = (t - sh['start']) / max(0.1, sh['end'] - sh['start'])
    return (sh['yc'], sh['s'] * (1.0 + 0.025 * prog), sh['ang'])

KEYS = []  # (t, yc, s, ang, full_alpha_target_shot or None)
def build_keys():
    ks = []
    first = SH[0]
    ks.append((0.0, STRIP_TOP - 1500, 0.70, -3.0))
    ks.append((0.55, STRIP_TOP - 1500, 0.70, -3.0))
    for i, sh in enumerate(SH):
        a = sh['start'] + (0.35 if i > 0 else 0.0)
        if sh['name'].startswith('M'):
            ks.append((sh['start'] + 0.08, sh['yc'], sh['s'], sh['ang']))
            continue
        if sh['name'] == 'G2':
            ks.append((sh['start'] + 0.45, sh['yc'], sh['s'], 0.0))
            ks.append((END_T + 0.2, sh['yc'], sh['s'] * 1.06, 0.0))
            continue
        ks.append((a, sh['yc'], sh['s'], sh['ang']))
        if sh['mode'] == 'full':
            za = sh['zoom_at']
            ks.append((za, sh['yc'], sh['s'] * 1.01, sh['ang']))
            ks.append((za + 0.5, sh['yc'], sh['s_full'], 0.0))
            ks.append((sh['end'] - 0.35, sh['yc'], sh['s_full'], 0.0))
        else:
            nxt_start = SH[i + 1]['start'] if i + 1 < len(SH) else sh['end']
            ks.append((nxt_start - 0.35, sh['yc'], sh['s'] * 1.025, sh['ang']))
    # title card pull back 4.6-7.4 after A1
    A1 = SH[1]
    ks = [k for k in ks if not (6.2 <= k[0] < 8.65)]
    ks.append((6.55, A1['yc'], 0.52, 0.0))
    ks.append((8.5, A1['yc'], 0.50, 0.0))
    ks.sort(key=lambda k: k[0])
    return ks
KEYS = build_keys()

def camera(t):
    if t <= KEYS[0][0]:
        return KEYS[0][1:]
    for a, b in zip(KEYS, KEYS[1:]):
        if a[0] <= t <= b[0]:
            u = (t - a[0]) / max(1e-6, b[0] - a[0])
            # montage: linear-ish (speed), else smooth
            if b[0] - a[0] < 0.45:
                e = u
            else:
                e = ease_io(u)
            return tuple(a[i] + (b[i] - a[i]) * e for i in (1, 2, 3))
    return KEYS[-1][1:]

def full_alpha(sh, t):
    if sh['mode'] != 'full':
        return 0.0
    za = sh['zoom_at']
    if t < za + 0.3 or t > sh['end'] - 0.2:
        return 0.0
    up = ease((t - (za + 0.3)) / 0.2)
    dn = 1 - ease((t - (sh['end'] - 0.35)) / 0.15)
    return min(up, dn)

# ---------------------------------------------------------------- textures
rng = np.random.default_rng(7)
def make_bg():
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    # warm cream base with golden glow (top-right) and soft floor light
    base = np.array([246, 234, 216], np.float32)
    peach = np.array([238, 208, 172], np.float32)
    g = (yy / H)[..., None]
    bg = base * (1 - 0.35 * g) + peach * 0.35 * g
    glow = np.exp(-(((xx - 0.78 * W) / (0.55 * W)) ** 2 + ((yy - 0.16 * H) / (0.28 * H)) ** 2))[..., None]
    bg = bg + glow * np.array([14, 10, 2], np.float32)
    glow2 = np.exp(-(((xx - 0.3 * W) / (0.6 * W)) ** 2 + ((yy - 0.82 * H) / (0.12 * H)) ** 2))[..., None]
    bg = bg + glow2 * np.array([10, 8, 4], np.float32)
    n = cv2.GaussianBlur(rng.normal(0, 1, (H, W)).astype(np.float32), (0, 0), 1.6) * 2.5
    bg += n[..., None]
    img = Image.fromarray(np.clip(bg, 0, 255).astype(np.uint8)).convert('RGBA')
    # maroon swooshes (top-right, bottom-left) + thin gold arcs
    sc = 3
    lay = Image.new('RGBA', (W * sc, H * sc), (0, 0, 0, 0))
    d = ImageDraw.Draw(lay)
    d.ellipse((int(0.52 * W * sc), int(-0.19 * H * sc), int(1.75 * W * sc), int(0.085 * H * sc)), fill=(122, 34, 44, 255))
    d.ellipse((int(0.66 * W * sc), int(-0.17 * H * sc), int(1.9 * W * sc), int(0.06 * H * sc)), fill=(96, 24, 34, 255))
    d.ellipse((int(-0.85 * W * sc), int(0.915 * H * sc), int(0.55 * W * sc), int(1.25 * H * sc)), fill=(122, 34, 44, 255))
    d.ellipse((int(-0.9 * W * sc), int(0.94 * H * sc), int(0.38 * W * sc), int(1.3 * H * sc)), fill=(92, 22, 32, 255))
    gold = (196, 150, 86, 200)
    d.arc((int(-0.6 * W * sc), int(-0.05 * H * sc), int(1.2 * W * sc), int(0.14 * H * sc)), 185, 330, fill=gold, width=2 * sc)
    d.arc((int(0.2 * W * sc), int(0.075 * H * sc), int(1.6 * W * sc), int(0.2 * H * sc)), 190, 260, fill=gold, width=2 * sc)
    d.arc((int(-0.4 * W * sc), int(0.86 * H * sc), int(1.3 * W * sc), int(0.98 * H * sc)), 300, 355, fill=gold, width=2 * sc)
    d.arc((int(0.1 * W * sc), int(0.89 * H * sc), int(1.5 * W * sc), int(1.02 * H * sc)), 195, 275, fill=gold, width=2 * sc)
    lay = lay.resize((W, H), Image.LANCZOS)
    img.alpha_composite(lay)
    # sheen on swooshes
    return np.asarray(img.convert('RGB')).astype(np.float32)

def make_bgstrip():
    """blurred large film strip silhouette for depth (bottom-left)."""
    Wd, Hd = 2400, 520
    im = Image.new('RGBA', (Wd, Hd), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rectangle((0, 60, Wd, Hd - 60), fill=(110, 36, 44, 255))
    for x in range(20, Wd, 110):
        d.rounded_rectangle((x, 85, x + 60, 145), radius=10, fill=(0, 0, 0, 0))
        d.rounded_rectangle((x, Hd - 145, x + 60, Hd - 85), radius=10, fill=(0, 0, 0, 0))
    for x in range(40, Wd, 560):
        d.rounded_rectangle((x, 170, x + 500, Hd - 170), radius=24, fill=(200, 160, 130, 255))
    im = im.rotate(24, expand=True, resample=Image.BICUBIC)
    im = im.filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(14))
    return np.asarray(im).astype(np.float32) / 255.0
BG = make_bg()
BGSTRIP = make_bgstrip()

GRAIN = [cv2.GaussianBlur(rng.normal(0, 1, (H // 2, W // 2)).astype(np.float32), (0, 0), 0.7) for _ in range(8)]
GRAIN = [cv2.resize(g, (W, H)) * 5.0 for g in GRAIN]

def make_leak(seed):
    r = np.random.default_rng(seed)
    L = np.zeros((H, W, 3), np.float32)
    yy, xx = np.mgrid[0:H, 0:W].astype(np.float32)
    cols = [np.array([255, 150, 60]), np.array([255, 205, 120]), np.array([235, 120, 95]), np.array([255, 235, 190])]
    for k in range(4):
        cx, cy = r.uniform(-0.2, 1.2) * W, r.uniform(0, 1) * H
        sx, sy = r.uniform(0.25, 0.55) * W, r.uniform(0.2, 0.5) * H
        g = np.exp(-(((xx - cx) / sx) ** 2 + ((yy - cy) / sy) ** 2))
        L += g[..., None] * cols[k % 4] * r.uniform(0.5, 1.0)
    return np.clip(L / 255.0, 0, 1)
LEAKS = [make_leak(s) for s in (3, 11, 23)]

def make_flare(R=90):
    yy, xx = np.mgrid[-R:R + 1, -R:R + 1].astype(np.float32)
    r = np.sqrt(xx ** 2 + yy ** 2) + 1e-3
    core = np.exp(-(r / 7) ** 2) + 0.5 * np.exp(-(r / 22) ** 2)
    rays = np.exp(-(np.abs(yy) / 1.6)) * np.exp(-(np.abs(xx) / (R * 0.55))) + np.exp(-(np.abs(xx) / 1.6)) * np.exp(-(np.abs(yy) / (R * 0.35)))
    f = np.clip(core + 0.8 * rays, 0, 1.4)
    return f[..., None] * np.array([1.0, 0.86, 0.6], np.float32)
FLARE = make_flare()
def add_flare(frame, x, y, k):
    R = FLARE.shape[0] // 2
    x, y = int(x), int(y)
    xa, ya, xb, yb = max(0, x - R), max(0, y - R), min(W, x + R + 1), min(H, y + R + 1)
    if xa >= xb or ya >= yb: return
    f = FLARE[ya - (y - R):yb - (y - R), xa - (x - R):xb - (x - R)] * k
    frame[ya:yb, xa:xb] = 255 - (255 - frame[ya:yb, xa:xb]) * (1 - np.clip(f, 0, 1))

# transitions where a light leak sweeps
LEAK_T = [1.25, 3.6, 6.5, 9.0, 12.55, 15.8, 19.4, 23.05, 30.2, 34.25, 40.6, 52.2, 58.8, 63.7, 66.5]

# ---------------------------------------------------------------- text
def font(path, size):
    return ImageFont.truetype(path, size)
F_SEC = font(CZ.format(600), 30)
F_LAB = font(CZ.format(600), 27)
F_SUB = font(MONT.format(600), 38)
F_T1 = font(CZ.format(500), 230)
F_T2 = font(GV, 108)
F_KICK = font(CZ.format(600), 30)
F_END = font(CG.format(500, 'italic'), 58)

def spaced(draw, xy, text, fnt, fill, spacing):
    x, y0 = xy
    for ch in text:
        draw.text((x, y0), ch, font=fnt, fill=fill)
        x += draw.textlength(ch, font=fnt) + spacing
def spaced_len(draw, text, fnt, spacing):
    return sum(draw.textlength(c, font=fnt) + spacing for c in text) - spacing

def pill(text, fnt, fg, bg, spacing=3, padx=30, pady=16, radius=None, alpha=235):
    tmp = ImageDraw.Draw(Image.new('RGBA', (10, 10)))
    tw = spaced_len(tmp, text, fnt, spacing)
    bb = fnt.getbbox('ÀGg')
    th = bb[3] - bb[1]
    w, h = int(tw + 2 * padx), int(th + 2 * pady)
    im = Image.new('RGBA', (w + 40, h + 40), (0, 0, 0, 0))
    sh = Image.new('RGBA', im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((20, 24, 20 + w, 24 + h), radius=radius or h // 2, fill=(40, 20, 15, 70))
    sh = sh.filter(__import__('PIL.ImageFilter', fromlist=['x']).GaussianBlur(8))
    im.alpha_composite(sh)
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), radius=radius or h // 2, fill=bg + (alpha,))
    spaced(d, (20 + padx, 20 + pady - bb[1]), text, fnt, fg, spacing)
    return np.asarray(im).astype(np.float32) / 255.0

def title_card():
    im = Image.new('RGBA', (W, 900), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    k = 'R E C A P'
    kw = d.textlength(k, font=F_KICK)
    d.text(((W - kw) / 2, 60), k, font=F_KICK, fill=(150, 110, 50, 255))
    t = '2026'
    tw = d.textlength(t, font=F_T1)
    d.text(((W - tw) / 2, 110), t, font=F_T1, fill=MAROON + (255,))
    d.line((W / 2 - 120, 440, W / 2 + 120, 440), fill=GOLD + (255,), width=3)
    s2 = 'Setiap Rumah Ada Cerita'
    sw = d.textlength(s2, font=F_T2)
    d.text(((W - sw) / 2, 455), s2, font=F_T2, fill=(168, 118, 52, 255))
    return np.asarray(im).astype(np.float32) / 255.0

F_TAG = font(CZ.format(600), 30)
def end_card():
    logo = Image.open(f'{AS}/logo_color.png').convert('RGBA')
    lw = 560
    logo = logo.resize((lw, int(logo.height * lw / logo.width)), Image.LANCZOS)
    a = Image.new('RGBA', (W, 600), (0, 0, 0, 0))
    a.alpha_composite(logo, ((W - lw) // 2, 20))
    d = ImageDraw.Draw(a)
    tag = 'MEMBINA KEDIAMAN, MEREALISASIKAN IMPIAN'
    f = F_TAG; sz = 30
    while spaced_len(d, tag, f, 3) > 940 and sz > 20:
        sz -= 1; f = font(CZ.format(600), sz)
    tw = spaced_len(d, tag, f, 3)
    spaced(d, ((W - tw) / 2, 20 + logo.height + 45), tag, f, MAROON + (255,), 3)
    b = Image.new('RGBA', (W, 300), (0, 0, 0, 0))
    d = ImageDraw.Draw(b)
    d.line((W / 2 - 110, 20, W / 2 + 110, 20), fill=GOLD + (255,), width=3)
    for i, line in enumerate(['Terima kasih kerana menjadi', 'sebahagian daripada perjalanan kami.']):
        lw2 = d.textlength(line, font=F_END)
        d.text(((W - lw2) / 2, 55 + i * 76), line, font=F_END, fill=MAROON + (255,))
    return np.asarray(a).astype(np.float32) / 255.0, np.asarray(b).astype(np.float32) / 255.0

TITLE = title_card()
ENDC, ENDW = end_card()
SEC_IMG = {s[2]: pill(s[2], F_SEC, (250, 238, 220), (112, 30, 42), spacing=6, padx=40, pady=16, alpha=240) for s in SECTIONS}
LAB_IMG = {}
for sh in SH:
    if sh['label'] and sh['label'] not in LAB_IMG:
        _f = F_LAB
        _t = ImageDraw.Draw(Image.new('RGBA', (4, 4)))
        _sz = 27
        while spaced_len(_t, sh['label'], _f, 3.5) > 860 and _sz > 18:
            _sz -= 1; _f = font(CZ.format(600), _sz)
        LAB_IMG[sh['label']] = pill(sh['label'], _f, (112, 30, 42), (250, 242, 230), spacing=3.5, padx=32, pady=13, alpha=232)
SUB_IMG = {s[2]: pill(s[2], F_SUB, (255, 255, 255), (20, 14, 12), spacing=0, padx=30, pady=16, radius=18, alpha=200)
           for s in SUBS}

def blit(dst, rgba, cx, cy, alpha=1.0):
    h, w = rgba.shape[:2]
    x0, y0 = int(round(cx - w / 2)), int(round(cy - h / 2))
    xa, ya, xb, yb = max(0, x0), max(0, y0), min(W, x0 + w), min(H, y0 + h)
    if xa >= xb or ya >= yb:
        return
    src = rgba[ya - y0:yb - y0, xa - x0:xb - x0]
    a = src[..., 3:4] * alpha
    dst[ya:yb, xa:xb] = dst[ya:yb, xa:xb] * (1 - a) + src[..., :3] * 255 * a

# ---------------------------------------------------------------- strip render
HOLE_P, HOLE_W, HOLE_H = 66, 30, 40
def rrect(img, pa, pb, r):
    (x0, y0), (x1, y1) = pa, pb
    r = min(r, (x1 - x0) // 2, (y1 - y0) // 2)
    c = (0, 0, 0, 0)
    cv2.rectangle(img, (x0 + r, y0), (x1 - r, y1), c, -1)
    cv2.rectangle(img, (x0, y0 + r), (x1, y1 - r), c, -1)
    for cx, cy in ((x0 + r, y0 + r), (x1 - r, y0 + r), (x0 + r, y1 - r), (x1 - r, y1 - r)):
        cv2.circle(img, (cx, cy), r, c, -1, cv2.LINE_AA)
_RM = {}
def rmask(w, h, r):
    k = (w, h, r)
    if k not in _RM:
        m = np.zeros((h, w), np.float32)
        cv2.rectangle(m, (r, 0), (w - 1 - r, h - 1), 1.0, -1)
        cv2.rectangle(m, (0, r), (w - 1, h - 1 - r), 1.0, -1)
        for cx, cy in ((r, r), (w - 1 - r, r), (r, h - 1 - r), (w - 1 - r, h - 1 - r)):
            cv2.circle(m, (cx, cy), r, 1.0, -1, cv2.LINE_AA)
        if len(_RM) > 400: _RM.clear()
        _RM[k] = m
    return _RM[k]

def render_strip(t, cy, s, ang, speed):
    """returns RGBA float (H,W,4) 0..255 of strip in screen space + shadow alpha."""
    # world region visible (generous for rotation)
    half_h = (H / 2) / s * 1.08 + 60
    wy0, wy1 = cy - half_h, cy + half_h
    ph = int(math.ceil((wy1 - wy0) * s))
    pw = int(math.ceil((2 * STRIP_HW + 40) * s))
    patch = np.zeros((ph, pw, 4), np.float32)
    def wx(x): return (x + STRIP_HW + 20) * s
    def wyf(yv): return (yv - wy0) * s
    # strip body
    sy0, sy1 = max(wy0, STRIP_TOP), min(wy1, STRIP_BOT)
    if sy1 > sy0:
        a0, a1 = int(wyf(sy0)), int(wyf(sy1))
        x0, x1 = int(wx(-STRIP_HW)), int(wx(STRIP_HW))
        xs = np.linspace(-1, 1, x1 - x0, dtype=np.float32)
        prof = (1.0 + 0.22 * np.abs(xs) ** 6 - 0.08 * xs)[None, :, None]
        patch[a0:a1, x0:x1, :3] = STRIP * prof
        patch[a0:a1, x0:x1, 3] = 255
        # subtle edge sheen
        e = max(1, int(3 * s))
        patch[a0:a1, x0:x0 + e, :3] = np.array([210, 160, 110], np.float32)
        patch[a0:a1, x1 - e:x1, :3] = np.array([180, 120, 90], np.float32)
        # sprocket holes (transparent)
        k0 = int(math.floor((sy0 - STRIP_TOP) / HOLE_P))
        k1 = int(math.ceil((sy1 - STRIP_TOP) / HOLE_P))
        for k in range(k0, k1 + 1):
            hy = STRIP_TOP + k * HOLE_P + 12
            if hy < STRIP_TOP or hy + HOLE_H > STRIP_BOT:
                continue
            for hx in (-STRIP_HW + 14, STRIP_HW - 14 - HOLE_W):
                pa = (int(wx(hx)), int(wyf(hy)))
                pb = (int(wx(hx + HOLE_W)), int(wyf(hy + HOLE_H)))
                rrect(patch, pa, pb, max(1, int(7 * s)))
        # tiny edge numbers in gold (film edge print)
    # windows
    for sh in SH:
        if sh['y0'] + sh['wh'] < wy0 or sh['y0'] > wy1:
            continue
        active = (sh['start'] - 0.4) <= t <= (sh['end'] + 0.4)
        ww, wh = int(round(sh['ww'] * s)), int(round(sh['wh'] * s))
        if ww < 4 or wh < 4:
            continue
        img = content(sh, t, ww, wh, active).astype(np.float32)
        img = warm(img.astype(np.uint8)).astype(np.float32)
        if not active:
            img = img * 0.62 + np.array([40, 30, 26], np.float32) * 0.38 * 0.35
        # glow on arrival
        g = glow_amt(sh, t)
        if g > 0:
            img = img + (255 - img) * 0.45 * g
        x0 = int(round(wx(-sh['ww'] / 2)))
        y0 = int(round(wyf(sh['y0'])))
        ya, yb = max(0, y0), min(ph, y0 + wh)
        xa, xb = max(0, x0), min(pw, x0 + ww)
        if ya < yb and xa < xb:
            m = rmask(ww, wh, max(2, int(22 * s)))[ya - y0:yb - y0, xa - x0:xb - x0, None]
            patch[ya:yb, xa:xb, :3] = img[ya - y0:yb - y0, xa - x0:xb - x0] * m + patch[ya:yb, xa:xb, :3] * (1 - m)
            # thin ivory frame line
    # motion blur when moving fast
    if speed > 900:
        k = int(min(61, speed / 900 * 7)) | 1
        patch = cv2.blur(patch, (1, k))
    # affine: patch -> screen
    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
    # patch pixel (px,py) -> world-scaled local: lx = px - (STRIP_HW+20)*s, ly = py - (cy-wy0)*s
    ox, oy = (STRIP_HW + 20) * s, (cy - wy0) * s
    M = np.array([[c, -sn, W / 2 - (c * ox - sn * oy)],
                  [sn, c, H / 2 - (sn * ox + c * oy)]], np.float32)
    out = cv2.warpAffine(patch, M, (W, H), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=(0, 0, 0, 0))
    return out, M

def glow_amt(sh, t):
    if sh['name'].startswith('M'):
        return 0.0
    ta = sh['start'] + (0.3 if sh['name'] != 'A1' else 0.25)
    if t < ta - 0.05:
        return 0.0
    u = (t - ta) / 0.7
    if u > 1:
        return 0.0
    return math.sin(min(1, u * 3) * math.pi / 2) * (1 - ease(u)) if u > 0 else 0.0

def full_frame(sh, t):
    dur = sh['end'] - sh['zoom_at']
    prog = min(max((t - sh['zoom_at']) / dur, 0), 1)
    lt = sh['vin'] + max(0.0, t - (sh['start'] - 0.35))
    img = readers[sh['name']].get(lt)
    h, w = img.shape[:2]
    z = 1.0 + 0.04 * prog
    x0, y0, cw, ch = crop_rect(w, h, W / H, sh['focus'], z)
    sub = img[int(y0):int(y0 + ch), int(x0):int(x0 + cw)]
    return warm(cv2.resize(sub, (W, H), interpolation=cv2.INTER_LINEAR)).astype(np.float32)

SHADOW_CACHE = {}
def shadow_from(alpha):
    a = cv2.resize(alpha, (W // 8, H // 8), interpolation=cv2.INTER_AREA)
    a = cv2.GaussianBlur(a, (0, 0), 4)
    a = cv2.resize(a, (W, H), interpolation=cv2.INTER_LINEAR)
    return np.roll(np.roll(a, 18, axis=0), 6, axis=1)

# ---------------------------------------------------------------- frame
prev_cy = None
def render(t):
    global prev_cy
    cy, s, ang = camera(t)
    speed = 0 if prev_cy is None else abs(cy - prev_cy) * FPS * s
    prev_cy = cy
    frame = BG.copy()
    blit(frame, BGSTRIP, 180 + (cy * 0.05) % 110 - 55, 1700, 0.28)
    strip, M = render_strip(t, cy, s, ang, speed)
    a = strip[..., 3:4] / 255.0
    # title card: blur the strip behind
    tc = 0.0
    if 6.15 <= t <= 9.05:
        tc = min(ease((t - 6.2) / 0.6), 1 - ease((t - 8.55) / 0.45))
    if tc > 0.01:
        k = 1 + 2 * int(12 * tc)
        strip = cv2.GaussianBlur(strip, (k, k), 0)
        a = strip[..., 3:4] / 255.0
    sha = shadow_from(a[..., 0])[..., None]
    frame = frame * (1 - 0.35 * sha)
    frame = frame * (1 - a) + strip[..., :3] * a
    # background strip intro: nothing before 0.55
    # full-screen shots
    for sh in SH:
        if sh['mode'] == 'full':
            fa = full_alpha(sh, t)
            if fa > 0:
                ff = full_frame(sh, t)
                frame = frame * (1 - fa) + ff * fa
    # veils for title / end
    if tc > 0.01:
        frame = frame * (1 - 0.72 * tc) + IVORY * 0.72 * tc
        blit(frame, TITLE, W / 2, 900 + 30 * (1 - tc), tc)
    # end: fade to ivory and logo
    if t >= END_T:
        e = ease((t - END_T) / 0.9)
        frame = frame * (1 - e) + BG * e
        ea = ease((t - END_T - 0.35) / 0.8)
        if ea > 0:
            blit(frame, ENDC, W / 2, 800 + 25 * (1 - ea), ea)
        eb = ease((t - END_T - 1.9) / 0.8)
        if eb > 0:
            blit(frame, ENDW, W / 2, 1230 + 20 * (1 - eb), eb)
    # glow bloom around arriving window
    for sh in SH:
        g = glow_amt(sh, t)
        if g > 0.02 and sh['mode'] != 'full' or (sh['mode'] == 'full' and g > 0.02 and full_alpha(sh, t) < 0.5):
            wc = np.array([0.0, 0.0]); cyw = (sh['yc'] - cy) * s
            gx = W / 2 - math.sin(math.radians(ang)) * cyw
            gy = H / 2 + math.cos(math.radians(ang)) * cyw
            rw, rh = sh['ww'] * s * 0.75, sh['wh'] * s * 0.75
            yy, xx = np.ogrid[0:H, 0:W]
            gg = np.exp(-(((xx - gx) / rw) ** 2 + ((yy - gy) / rh) ** 2)).astype(np.float32)
            add = gg[..., None] * np.array([255, 214, 150], np.float32) * 0.35 * g
            frame = 255 - (255 - frame) * (1 - add / 255)
    # light leaks (screen blend)
    for i, lt in enumerate(LEAK_T):
        d = t - lt
        if -0.45 < d < 0.6:
            env = math.exp(-((d - 0.05) / 0.25) ** 2) * (0.55 if lt not in (63.7, 1.25) else 0.75)
            L = LEAKS[i % 3]
            shift = int((d + 0.45) * 500) * (1 if i % 2 else -1)
            L = np.roll(L, shift, axis=1)
            frame = 255 - (255 - frame) * (1 - L * env)
    # golden glints on strip edges near the current window
    if t < END_T + 0.2 and tc < 0.5:
        for sh in SH:
            if sh['start'] <= t < sh['end'] and not sh['name'].startswith('M') and full_alpha(sh, t) < 0.5:
                u = t - sh['start']
                for j, (px, py) in enumerate(((STRIP_HW - 2, sh['y0'] - 20), (-STRIP_HW + 2, sh['y0'] + sh['wh'] + 20))):
                    lx, ly = (px) * s, (py - cy) * s
                    c, sn = math.cos(math.radians(ang)), math.sin(math.radians(ang))
                    X, Y = W / 2 + c * lx - sn * ly, H / 2 + sn * lx + c * ly
                    k = 0.55 + 0.35 * math.sin(u * 5.0 + j * 2.1)
                    add_flare(frame, X, Y, k * min(1, u / 0.4))
    # texts
    for (a0, a1, txt) in SECTIONS:
        if a0 <= t <= a1:
            al = min(ease((t - a0) / 0.4), 1 - ease((t - (a1 - 0.4)) / 0.4))
            blit(frame, SEC_IMG[txt], W / 2, 300 - 14 * (1 - al), al)
    for sh in SH:
        if sh['label'] and not sh['name'].startswith('M'):
            a0, a1 = sh['start'] + 0.45, sh['end'] - 0.2
            if sh['mode'] == 'full':
                a0 = sh['start'] + 0.45
            if a0 <= t <= a1:
                al = min(ease((t - a0) / 0.35), 1 - ease((t - (a1 - 0.3)) / 0.3))
                yl = 1480 if sh['name'] not in ('E1',) else 1500
                blit(frame, LAB_IMG[sh['label']], W / 2, yl + 10 * (1 - al), al)
    for (a0, a1, txt) in SUBS:
        if a0 <= t <= a1:
            al = min(ease((t - a0) / 0.12), 1 - ease((t - (a1 - 0.1)) / 0.1))
            blit(frame, SUB_IMG[txt], W / 2, 1330, al)
    # intro fade from ivory
    # grain + final
    frame += GRAIN[int(t * FPS) % len(GRAIN)][..., None]
    return np.clip(frame, 0, 255).astype(np.uint8)

if __name__ == '__main__':
    if PREVIEW:
        for ts in PREVIEW.split(','):
            tt = float(ts)
            prev_cy = None
            for sh in SH:
                if sh['kind'] == 'v':
                    readers[sh['name']].frame = None
            Image.fromarray(render(tt)).save(f'{S}/prev_{ts}.png')
        sys.exit(0)
    n = int(TOTAL * FPS)
    p = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-s', f'{W}x{H}',
                          '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-crf', '12', '-preset', 'fast',
                          '-pix_fmt', 'yuv420p', OUT], stdin=subprocess.PIPE)
    for i in range(n):
        p.stdin.write(render(i / FPS).tobytes())
        if i % 150 == 0:
            print(i, flush=True)
    p.stdin.close(); p.wait()
    json.dump([{k: v for k, v in sh.items() if k in ('name', 'src', 'start', 'end', 'vin', 'amb', 'kind', 'mode')}
               for sh in SH], open(f'{S}/shots.json', 'w'), indent=1)
