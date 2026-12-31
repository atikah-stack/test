"""HT En. Syakirin V01 — pemapar penuh.
python3 data/render.py --out renders/X.mp4 [--scale 0.6667] [--frames a:b] [--stills k1,k2,...]
Bahagian A (0–25.62 s): masa sumber 1:1 (bingkai PTS terdekat, sumber 60 fps). Bahagian B: peta kelajuan relatif PTS (sumber 90 fps).
Tiada interpolasi/warping/adunan bingkai: setiap bingkai output = satu bingkai sumber sebenar."""
import sys, json, argparse, subprocess, time, cv2, numpy as np
sys.path.insert(0, 'data'); import plan as P
W, H, FPS = 1080, 1920, 30
MAIN = 'assets/src/main/raw_main.mov'; EX = 'assets/src/extra/tambahan/'
PTS = np.loadtxt('work/main_pts.txt')

# ---------- peta kelajuan ----------
def speed_at(s):
    ks = P.SPEED_KEYS
    for (a, va), (b, vb) in zip(ks, ks[1:]):
        if a <= s <= b:
            u = (s - a) / (b - a); u = u * u * (3 - 2 * u); return va + (vb - va) * u
    return ks[-1][1]
def tour_map():
    """masa output (dari 25.62) -> masa sumber, kamiran ds/dt = v(s) (langkah 1 ms)."""
    s, t, out = P.DIALOG_END, 0.0, []
    end = P.SPEED_KEYS[-1][0]; nxt = 0.0
    while s < end:
        if t >= nxt - 1e-9: out.append(s); nxt += 1 / FPS
        s += speed_at(s) * 0.001; t += 0.001
    return np.array(out)
TOUR = tour_map()
NA = int(np.ceil(P.DIALOG_END * FPS))           # bingkai bahagian A: 0..768 (t < 25.62)
NF = NA + len(TOUR)
def src_time(k):
    t = k / FPS
    return t if k < NA else TOUR[k - NA]

# ---------- gred (Bright Natural Architectural, Rec.709) ----------
def tone_lut(gain=1.0, lift=0.02, contrast=1.04, knee=0.80, ceil=0.985):
    x = np.arange(256) / 255.0
    lin = (x ** 2.2) * gain; y = lin ** (1 / 2.2)
    y = 0.5 + (y - 0.5) * contrast; y = y + lift * (1 - y) ** 3
    hi = y > knee; y[hi] = knee + (ceil - knee) * np.tanh((y[hi] - knee) / (ceil - knee))
    return np.clip(y * 255 + 0.5, 0, 255).astype(np.uint8)
LUTS = {}
def grade(F, gain=1.0, sat=1.04, contrast=1.04, wb=(1.0, 1.0, 1.0)):
    key = (round(gain, 3), contrast)
    if key not in LUTS: LUTS[key] = tone_lut(gain, contrast=contrast)
    F = cv2.LUT(F, LUTS[key])
    if wb != (1.0, 1.0, 1.0): F = np.clip(F * np.array(wb, np.float32), 0, 255).astype(np.uint8)
    if abs(sat - 1) > 1e-3:
        g = cv2.cvtColor(F, cv2.COLOR_BGR2GRAY)[..., None].astype(np.float32)
        F = np.clip(g + (F.astype(np.float32) - g) * sat, 0, 255).astype(np.uint8)
    return F
# kawalan dedahan lembut bahagian tour: sasaran median luma 172, had ±0.25 EV, dilicinkan 2 s
EXPO = None
def build_expo():
    global EXPO
    cap = cv2.VideoCapture('work/proxy_main.mp4'); med = []
    while True:
        ok, F = cap.read()
        if not ok: break
        med.append(np.median(cv2.cvtColor(F, cv2.COLOR_BGR2GRAY)))
    med = np.array(med, float); k = np.ones(21) / 21
    sm = np.convolve(np.pad(med, 10, mode='edge'), k, 'valid')
    ev = np.clip(np.log2((172 / 255) ** 2.2 / (sm / 255) ** 2.2), -0.25, 0.25)
    EXPO = ev
def expo_gain(s):
    if s < P.DIALOG_END: return 1.0
    i = min(len(EXPO) - 1, int(s * 10)); w = min(1, (s - P.DIALOG_END) / 1.0)   # masuk perlahan 1 s
    return 2 ** (EXPO[i] * w)

# ---------- sprite ----------
SPR = {}
def spr(name):
    if name not in SPR:
        a = cv2.imread(f'work/gfx/{name}.png', -1).astype(np.float32) / 255
        a = cv2.resize(a, (a.shape[1] // 2, a.shape[0] // 2), interpolation=cv2.INTER_AREA)
        al = a[..., 3:4]; ys, xs = (al[..., 0] > 0.15).nonzero()
        SPR[name] = (a[..., :3] * al, al, ((xs.min() + xs.max()) / 2, (ys.min() + ys.max()) / 2), (xs.min(), xs.max(), ys.min(), ys.max()))
    return SPR[name]
LOG = []
def place(F, name, cx, cy, scale=1.0, alpha=1.0, k=None):
    if alpha <= 0.003: return
    rgb, al, (icx, icy), ink = spr(name)
    if abs(scale - 1) > 1e-3:
        rgb = cv2.resize(rgb, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR); al = cv2.resize(al, None, fx=scale, fy=scale, interpolation=cv2.INTER_LINEAR)[..., None]
        icx, icy = icx * scale, icy * scale; ink = tuple(v * scale for v in ink)
    x0 = int(round(cx - icx)); y0 = int(round(cy - icy)); h, w = al.shape[:2]
    if k is not None: LOG.append((k, name, x0 + ink[0], x0 + ink[1], y0 + ink[2], y0 + ink[3]))
    fx0, fy0 = max(0, x0), max(0, y0); fx1, fy1 = min(W, x0 + w), min(H, y0 + h)
    if fx1 <= fx0 or fy1 <= fy0: return
    sr = rgb[fy0 - y0:fy1 - y0, fx0 - x0:fx1 - x0] * alpha; sa = al[fy0 - y0:fy1 - y0, fx0 - x0:fx1 - x0] * alpha
    roi = F[fy0:fy1, fx0:fx1].astype(np.float32) / 255
    F[fy0:fy1, fx0:fx1] = np.clip((sr + roi * (1 - sa)) * 255 + 0.5, 0, 255).astype(np.uint8)
eo = lambda u: 1 - (1 - min(1.0, max(0.0, u))) ** 3
ss = lambda u: (lambda v: v * v * (3 - 2 * v))(min(1.0, max(0.0, u)))
def env(t, a, b, fin=0.25, fout=0.15):
    return min(eo((t - a) / fin), 1 - ss((t - (b - fout)) / fout)) if a <= t < b else 0.0

def overlays(F, k):
    t = k / FPS
    if t < 4.0:                                                          # HOOK — statik penuh 0–4 s
        place(F, 'hk1', 540, P.HY[0], k=k); place(F, 'hk2', 540, P.HY[1], k=k); return
    CY = 1350                                                            # sari kata: tengah-bawah
    for i, (a, b, _) in enumerate(P.CAPS):
        if a <= t < b:
            u = eo((t - a) / 0.15); fo = 1 - ss((t - (b - 0.08)) / 0.08)
            place(F, f'cap{i}', 540, CY, scale=0.96 + 0.04 * u, alpha=u * fo, k=k)
    a, b = P.PRICE                                                       # harga dalam langit (DJI 0378)
    if a <= t < b:
        e1 = env(t, a, b); place(F, 'pr1', 540, 350 + 16 * (1 - eo((t - a) / 0.25)), alpha=e1, k=k)
        u = eo((t - a - 0.15) / 0.22); e2 = env(t, a + 0.15, b)
        place(F, 'pr2', 540, 442, scale=0.92 + 0.08 * u, alpha=e2, k=k)
    a, b = P.CLIENT                                                      # pelanggan + lokasi di atas rumah
    if a <= t < b:
        place(F, 'nm', 540, 380 + 16 * (1 - eo((t - a) / 0.25)), alpha=env(t, a, b), k=k)
        place(F, 'loc', 540, 458 + 16 * (1 - eo((t - a - 0.12) / 0.25)), alpha=env(t, a + 0.12, b), k=k)
    a, b = P.AREA                                                        # keluasan + kiraan sekali
    if a <= t < b:
        place(F, 'ar1', 540, 390 + 16 * (1 - eo((t - a) / 0.25)), alpha=env(t, a, b), k=k)
        if t >= P.COUNT[0]:
            vals = json.load(open('work/count_vals.json')); c0, c1 = P.COUNT
            v = int(round(2187 * eo((t - c0) / (c1 - c0)))); v = min(vals, key=lambda q: abs(q - v))
            place(F, f'n{v}', 540, 490, alpha=env(t, c0, b, fin=0.12), k=k)
    if P.BED <= t < P.SPEC_END:                                          # ikon ikut ucapan
        u = eo((t - P.BED) / 0.22); place(F, 'bed', 540, 410, scale=0.92 + 0.08 * u, alpha=env(t, P.BED, P.SPEC_END, fin=0.22), k=k)
    if P.BATH <= t < P.SPEC_END:
        u = eo((t - P.BATH) / 0.22); place(F, 'bath', 540, 510, scale=0.92 + 0.08 * u, alpha=env(t, P.BATH, P.SPEC_END, fin=0.22), k=k)

def pushin(F, t):
    for a, b, z, cy in ((5.40, 6.93, 1.04, 1150), (9.87, 12.10, 1.035, 1150)):
        if a <= t < b:
            s = 1 + (z - 1) * ss((t - a) / (b - a)); M = np.float32([[s, 0, 540 * (1 - s)], [0, s, cy * (1 - s)]])
            return cv2.warpAffine(F, M, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT)
    return F

# ---------- B-roll ----------
def load_broll(seg):
    o0, o1, f, s0, sp = seg; cap = cv2.VideoCapture(EX + f); fr = {}
    ks = range(int(np.ceil(o0 * FPS - 1e-6)), int(np.ceil(o1 * FPS - 1e-6)))
    want = {k: s0 + (k / FPS - o0) * sp for k in ks}
    cap.set(cv2.CAP_PROP_POS_MSEC, max(0, (s0 - 0.5) * 1000)); prev = None; pt = -1
    todo = sorted(want.items(), key=lambda kv: kv[1])
    while todo:
        ok, Fr = cap.read()
        if not ok: break
        ct = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
        while todo and todo[0][1] < ct - 1e-4 + (1 / 120):          # bingkai PTS terdekat
            kk, st = todo.pop(0); use = Fr if (prev is None or abs(ct - st) <= abs(pt - st)) else prev
            fr[kk] = use
        prev, pt = Fr, ct
    for kk, st in todo: fr[kk] = prev
    out = {}
    for kk, Fr in fr.items():
        if Fr.shape[:2] != (H, W):
            s = W / Fr.shape[1]; Fr = cv2.resize(Fr, (W, int(round(Fr.shape[0] * s))), interpolation=cv2.INTER_AREA); y = (Fr.shape[0] - H) // 2; Fr = Fr[y:y + H]
        dji = 'dji' in f
        out[kk] = grade(Fr, gain=1.06 if dji else 1.0, sat=0.94 if dji else 1.04, contrast=1.02 if dji else 1.04, wb=(0.985, 1.0, 1.01) if dji else (1, 1, 1))
    return out, {kk: want[kk] for kk in fr}

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--out'); ap.add_argument('--scale', type=float, default=1.0)
    ap.add_argument('--frames', default=None); ap.add_argument('--stills', default=None); ap.add_argument('--crf', default='16')
    A = ap.parse_args(); build_expo(); T0 = time.time()
    ks = list(range(NF))
    if A.frames: a, b = map(int, A.frames.split(':')); ks = list(range(a, min(b, NF)))
    stills = set(map(int, A.stills.split(','))) if A.stills else None
    if stills: ks = sorted(stills)
    ow, oh = int(round(W * A.scale / 2) * 2), int(round(H * A.scale / 2) * 2)
    enc = None
    if not stills:
        enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'bgr24', '-s', f'{ow}x{oh}', '-r', str(FPS), '-i', '-',
            '-c:v', 'libx264', '-preset', 'slow', '-crf', A.crf, '-pix_fmt', 'yuv420p', '-profile:v', 'high', '-x264-params', 'keyint=60:min-keyint=30',
            '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', '-color_range', 'tv', '-r', str(FPS), A.out], stdin=subprocess.PIPE)
    # bingkai sumber utama diperlukan (indeks PTS terdekat), dibaca berurutan
    need = {}
    for k in ks:
        if any(o0 <= k / FPS < o1 for o0, o1, *_ in P.BROLL): continue
        st = src_time(k); i = int(np.clip(np.searchsorted(PTS, st), 1, len(PTS) - 1)); i = i if abs(PTS[i] - st) < abs(PTS[i - 1] - st) else i - 1
        need.setdefault(i, []).append(k)
    used = sorted(need); MAP = {k: i for i, kl in need.items() for k in kl}
    json.dump({'NF': NF, 'NA': NA, 'map': {str(k): int(i) for k, i in MAP.items()}}, open('work/srcmap.json' if not A.frames and not stills else 'work/srcmap_part.json', 'w'))
    cap = cv2.VideoCapture(MAIN); ci = -1; cache = {}; bro = {}; bsrc = {}; done = 0
    if used and used[0] > 50: cap.set(cv2.CAP_PROP_POS_FRAMES, used[0] - 30); ci = used[0] - 31
    pend = list(ks); ui = 0
    for k in pend:
        t = k / FPS; seg = next((s for s in P.BROLL if s[0] <= t < s[1]), None)
        if seg:
            if k not in bro: b, sm = load_broll(seg); bro.update(b); bsrc.update(sm)
            F = bro.pop(k).copy()
        else:
            i = MAP[k]
            while ci < i:
                ok, Fr = cap.read(); ci += 1
                if not ok: raise SystemExit(f'gagal baca bingkai {ci}')
                if ci == i: cache = {i: Fr}
            Fr = cache[i]
            F = grade(Fr, gain=expo_gain(PTS[i]), sat=1.04)
            F = pushin(F, t)
        overlays(F, k)
        if k >= NF - int(P.FADE_OUT * FPS):                                  # pudar keluar 0.35 s
            F = (F.astype(np.float32) * (1 - ss((k - (NF - P.FADE_OUT * FPS)) / (P.FADE_OUT * FPS)))).astype(np.uint8)
        if (ow, oh) != (W, H): F = cv2.resize(F, (ow, oh), interpolation=cv2.INTER_AREA)
        if stills: cv2.imwrite(f'work/still_{k:05d}.png', F)
        else: enc.stdin.write(F.tobytes())
        done += 1
        if done % 300 == 0: print(f'{done}/{len(pend)} bingkai, {time.time()-T0:.0f}s', flush=True)
    if enc: enc.stdin.close(); enc.wait()
    json.dump([[int(r[0]), r[1]] + [float(v) for v in r[2:]] for r in LOG], open('work/overlay_log.json', 'w')); json.dump({str(k): float(v) for k, v in bsrc.items()}, open('work/broll_src.json', 'w'))
    print(f'siap {done} bingkai dalam {time.time()-T0:.0f}s; NF={NF} ({NF/FPS:.2f}s)')
if __name__ == '__main__': main()
