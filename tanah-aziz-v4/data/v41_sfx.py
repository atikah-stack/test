# V4: reka bunyi (kesan bunyi ASAL disintesis dengan numpy/scipy; tiada sampel pihak ketiga, tiada muzik).
# Dialog: penapis lulus-tinggi 75 Hz (angin/dengung rendah) + mampatan lembut 2.5:1 untuk aras konsisten; SFX ditentukur automatik
# kepada sasaran kategori di bawah dialog, ducking hingga -6 dB, kemudian 2 laluan loudnorm -> -14 LUFS / -1 dBTP.
# Guna: python3 data/v41_sfx.py   -> work/mix_v41.wav
import sys, os, subprocess, json
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, os.path.dirname(__file__))
SR = 48000; rng = np.random.default_rng(41)
# ---------------- primitif sintesis ----------------
def T(d): return np.arange(int(d * SR)) / SR
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def env(n, a, r, shape=2.0):
    t = np.linspace(0, 1, n); pk = a / (a + r); e = np.where(t < pk, (t / pk) ** shape, ((1 - t) / (1 - pk)) ** shape); return e
def norm(x): return x / (np.max(np.abs(x)) + 1e-12)
def sweep_noise(d, f0, f1, q=0.6, seg=96):
    """Hingar dengan penapis lulus-jalur yang menyapu f0 -> f1 (ketulan bertindih)."""
    n = int(d * SR); x = rng.standard_normal(n + 4096); out = np.zeros(n); L = n // seg + 1
    for i in range(seg):
        a = i * L; b = min(n, a + 2 * L)
        if a >= n: break
        f = f0 * (f1 / f0) ** (i / (seg - 1)); w = np.hanning(b - a)
        out[a:b] += bp(x[a:b + 2048], f * (1 - q / 2), f * (1 + q / 2))[:b - a] * w
    return out
def whoosh(d=0.5, f0=300, f1=2400, a=0.65, pan=(0, 0)):
    x = norm(sweep_noise(d, f0, f1)) * env(int(d * SR), a, 1 - a, 1.6); return stereo(x, pan)
def stereo(x, pan=(0, 0)):
    p = np.linspace(pan[0], pan[1], len(x)); l = np.cos((p + 1) * np.pi / 4); r = np.sin((p + 1) * np.pi / 4)
    return np.stack([x * l, x * r], 1) * np.sqrt(2)
def impact(d=0.9, f0=70, f1=42, click=0.25):
    t = T(d); ph = 2 * np.pi * np.cumsum(f0 * (f1 / f0) ** (t / d)) / SR; body = np.sin(ph) * np.exp(-t / 0.22)
    tr = lp(rng.standard_normal(len(t)), 1800) * np.exp(-t / 0.012) * click; return stereo(norm(lp(body + tr, 900)))
def tick(f=1900, d=0.035, noise=0.3):
    t = T(d); x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.008) + bp(rng.standard_normal(len(t)), 2500, 7000) * np.exp(-t / 0.003) * noise
    return stereo(norm(x))
def pop(f=740, d=0.11):                                           # pop UI lembut (bukan kartun): sinus dengan sapuan kecil + harmonik
    t = T(d); fr = f * (1 + 0.35 * np.exp(-t / 0.02)); ph = 2 * np.pi * np.cumsum(fr) / SR
    x = (np.sin(ph) + 0.25 * np.sin(2 * ph)) * env(len(t), 0.06, 0.94, 1.0) ** 1.5; return stereo(norm(lp(x, 4000)))
def confirm(f=(659.3, 987.8), d=0.45):
    out = np.zeros(int(d * SR))
    for j, fq in enumerate(f):
        t = T(d - 0.07 * j); x = (np.sin(2 * np.pi * fq * t) + 0.15 * np.sin(4 * np.pi * fq * t)) * np.exp(-t / 0.10) * np.minimum(1, t / 0.004)
        out[int(0.07 * j * SR):int(0.07 * j * SR) + len(x)] += x * (0.8 if j else 1)
    return stereo(norm(out))
def counter(d=0.42, n=11):
    out = np.zeros((int(d * SR) + 2000, 2)); ts = d * (np.linspace(0, 1, n) ** 0.75)
    for j, t0 in enumerate(ts): i = int(t0 * SR); c = tick(2300 + 40 * j, 0.022, 0.2) * (0.55 + 0.45 * j / n); out[i:i + len(c)] += c
    return out
def scan(d=0.9):
    t = T(d); x = norm(sweep_noise(d, 900, 4200, 0.35)) * (0.6 + 0.4 * np.sin(2 * np.pi * 28 * t) ** 2) * env(len(t), 0.3, 0.7, 1.2)
    tone = np.sin(2 * np.pi * np.cumsum(1200 + 1400 * t / d) / SR) * 0.10 * env(len(t), 0.3, 0.7, 1.2)
    return stereo(norm(x + tone), (-0.5, 0.5))
def trace(d=0.7):
    t = T(d); fr = 520 + 380 * (t / d); x = np.sin(2 * np.pi * np.cumsum(fr) / SR) * 0.5 + bp(rng.standard_normal(len(t)), 2000, 5000) * 0.35
    return stereo(norm(x * env(len(t), 0.15, 0.85, 1.0)))
def pencil(d=1.1):
    t = T(d); g = np.abs(lp(rng.standard_normal(len(t)), 9)); g = g / g.max()
    x = bp(rng.standard_normal(len(t)), 2600, 6500) * (0.35 + 0.65 * g) * env(len(t), 0.1, 0.9, 1.0); return stereo(norm(x), (-0.3, 0.3))
def clunk(d=0.22, f=130):
    t = T(d); x = np.sin(2 * np.pi * f * t) * np.exp(-t / 0.05) + bp(rng.standard_normal(len(t)), 300, 1500) * np.exp(-t / 0.012) * 0.6
    return stereo(norm(lp(x, 1600)))
def shutter():
    out = np.zeros((int(0.18 * SR), 2))
    for t0, g in ((0.0, 1.0), (0.055, 0.7)):
        t = T(0.05); x = bp(rng.standard_normal(len(t)), 1800, 7000) * np.exp(-t / 0.006) + np.sin(2 * np.pi * 420 * t) * np.exp(-t / 0.01) * 0.3
        i = int(t0 * SR); out[i:i + len(t)] += stereo(norm(x)) * g
    return out
def shimmer(d=1.1):                                               # pendedahan premium: hingar udara + nada lembut naik
    t = T(d); air = norm(sweep_noise(d, 1500, 6000, 0.5)) * 0.6
    pad = sum(np.sin(2 * np.pi * f * t) for f in (220, 330, 440)) / 3 * 0.5
    return stereo(norm((air + pad) * env(len(t), 0.7, 0.3, 1.8)))
def riser(d=0.65):
    t = T(d); x = norm(sweep_noise(d, 250, 3500, 0.5)) * (t / d) ** 2.2
    x += np.sin(2 * np.pi * np.cumsum(180 + 420 * (t / d) ** 2) / SR) * 0.25 * (t / d) ** 2; x[-int(0.015 * SR):] *= np.linspace(1, 0, int(0.015 * SR))
    return stereo(norm(x))
def ocean(d):
    t = T(d); n = rng.standard_normal(len(t)); pink = lp(n, 900, 1) + 0.5 * lp(n, 250, 1)
    wv = 0.55 + 0.45 * np.sin(2 * np.pi * 0.16 * t - np.pi / 2) ** 2; x = norm(pink) * wv * np.minimum(1, t / 0.6) * np.minimum(1, (d - t) / 0.6)
    L = x; R = np.roll(x, 900); return np.stack([L, R], 1)

# ---------------- reverb ringkas (gam ruang) ----------------
IR = rng.standard_normal(int(0.7 * SR)) * np.exp(-np.arange(int(0.7 * SR)) / SR / 0.16); IR = lp(IR, 5000); IR /= np.sqrt((IR ** 2).sum())
def verb(x, wet):
    if wet <= 0: return x
    w = np.stack([fftconvolve(x[:, c], IR)[:len(x) + len(IR) - 1] for c in range(2)], 1)
    y = np.zeros_like(w); y[:len(x)] = x; return y + w * wet

def ping(f=1568.0, d=0.6):                                        # ping digital lokasi: dua nada bersih + FM halus
    t = T(d); x = np.zeros(len(t))
    for j, (fq, g) in enumerate(((f, 1.0), (f * 1.5, 0.45))):
        tt = np.maximum(0, t - 0.05 * j); x += np.sin(2 * np.pi * fq * tt + 0.6 * np.sin(2 * np.pi * 7 * tt)) * np.exp(-tt / 0.16) * (tt > 0) * g
    return stereo(norm(x * np.minimum(1, t / 0.003)))
def thump(d=0.35, f=90):                                          # dentuman rendah lembut (potongan keras)
    t = T(d); x = np.sin(2 * np.pi * f * (1 - 0.3 * t / d) * t) * np.exp(-t / 0.07); return stereo(norm(lp(x, 500)))

# ---------------- acara (masa OUTPUT, pemalar daripada v4_render) ----------------
import v41_render as R
s2o = R.s2o
EV = []
CAT = {'aksen': 19.5, 'peralihan': 22.5, 'ui': 24.5, 'tekstur': 25.5, 'ombak': 27.0}   # dB di bawah dialog aktif
def at(t, snd, cat, wet=0.15, align=0.0, name='', trim=0.0):
    EV.append((t - align, snd, cat, wet, name, t, trim))
# 1. Hook
at(0.04, whoosh(0.40, 420, 2600, 0.35), 'peralihan', 0.2, 0, 'hook: whoosh TAK PENAT KE')
at(0.08, impact(0.8, 62, 40, 0.15), 'aksen', 0.2, 0, 'hook: hentaman lembut')
at(1.45, whoosh(0.34, 500, 2400, 0.5), 'peralihan', 0.2, 0.10, 'hook: whoosh JOM DUDUK')
at(1.50, impact(0.9, 58, 38, 0.1), 'aksen', 0.25, 0, 'hook: bass lembut DEKAT PANTAI', -1.0)
at(R.T_JEM, tick(1500, 0.05, 0.25), 'ui', 0.2, 0, 'hook: tegas JEM')
# 2. Lifestyle
at(R.T_LF0, whoosh(0.70, 220, 1700, 0.5), 'peralihan', 0.35, 0.35, 'lifestyle: zum tembus (udara)')
EV.append((R.T_LF0 - 0.10, ocean(R.T_LF1 - R.T_LF0 + 0.25), 'ombak', 0.0, 'lifestyle: ambien ombak', R.T_LF0, 0.0))
at(s2o(9.84) - 0.05, shimmer(1.2), 'tekstur', 0.4, 0, 'lifestyle: KETENANGAN', -1.5)
at(R.T_LFV, whoosh(0.5, 300, 1500, 0.5), 'peralihan', 0.3, 0.25, 'lifestyle: foto -> dron', -2.0)
at(s2o(14.45), shimmer(1.2), 'tekstur', 0.4, 0, 'lifestyle: HEALING', -1.5)
# 3. Emosi
at(R.T_LF1, thump(0.35, 85), 'aksen', 0.2, 0, 'emosi: potongan ke presenter', -2.0)
at(s2o(19.15), pop(700), 'ui', 0.2, 0, 'emosi: IMPIAN')
at(s2o(20.95), shimmer(1.0), 'tekstur', 0.35, 0.15, 'emosi: JADI REALITI')
# 4. Lokasi
at(R.T_EM1, whoosh(0.55, 250, 2600, 0.5, (0, 0)), 'peralihan', 0.3, 0.27, 'lokasi: sapuan udara (whip)')
at(s2o(26.05), ping(), 'ui', 0.3, 0, 'lokasi: ping digital pin', 1.0)
at(s2o(26.27), whoosh(0.5, 300, 1400, 0.6), 'peralihan', 0.3, 0.3, 'lokasi: KUALA SEMERAK', -2.0)
# 5. 600 M
at(R.T_LO1, whoosh(0.8, 200, 1200, 0.55), 'peralihan', 0.35, 0.40, 'pantai 600: larut udara', -1.5)
at(R.T_600 - 0.95, counter(1.0, 13), 'ui', 0.1, 0, 'pantai 600: pembilang')
at(R.T_600 + 0.10, confirm(), 'ui', 0.25, 0, 'pantai 600: sah 600 M')
# 6. 500 M
at(R.T_RD0, whoosh(0.45, 300, 2600, 0.5, (0.7, -0.7)), 'peralihan', 0.2, 0.17, 'jalan: tolak ke kiri')
at(R.T_500 - 0.75, counter(0.80, 11), 'ui', 0.1, 0, 'jalan: pembilang')
at(R.T_500 + 0.10, confirm(), 'ui', 0.25, 0, 'jalan: sah 500 M')
# 7. Tanah
tb = s2o(46.95)
at(R.T_LD0, whoosh(0.6, 180, 1400, 0.5), 'peralihan', 0.3, 0.21, 'tanah: menyelam ke atas-bawah')
at(tb, trace(0.80), 'tekstur', 0.15, 0, 'tanah: surihan sempadan PT 9324', 1.0)
at(tb + 0.55, pop(760), 'ui', 0.2, 0, 'tanah: PT 9324')
at(tb + 0.78, confirm((587.3, 880.0), 0.4), 'ui', 0.25, 0, 'tanah: sempadan lengkap', -1.5)
at(s2o(50.52), counter(s2o(51.80) - s2o(50.52), 14), 'ui', 0.1, 0, 'tanah: pembilang 6,081')
at(s2o(51.80) + 0.06, confirm(), 'ui', 0.25, 0, 'tanah: sah 6,081')
# 8. Seni bina
at(R.T_AR, shimmer(1.0), 'tekstur', 0.3, 0.3, 'seni bina: mod blueprint', -2.0)
at(R.T_AR + 0.15, pencil(1.1), 'tekstur', 0.15, 0, 'seni bina: grid dilukis')
at(R.T_AR + 0.75, pencil(1.0), 'tekstur', 0.15, 0, 'seni bina: garis blueprint')
at(R.T_AR + 1.55, scan(1.1), 'tekstur', 0.15, 0, 'seni bina: kamera condong', -1.5)
at(R.T_AR + 1.55 + 0.45, clunk(0.22, 120), 'ui', 0.2, 0, 'seni bina: dinding')
at(R.T_AR + 1.55 + 0.90, clunk(0.22, 140), 'ui', 0.2, 0, 'seni bina: bumbung')
at(s2o(59.10), impact(0.6, 70, 48, 0.1), 'aksen', 0.2, 0, 'seni bina: 1,400 KPS', -3.0)
at(s2o(62.55), pop(680), 'ui', 0.2, 0, 'seni bina: DESIGN BOLEH')
at(s2o(63.20), confirm((784.0, 1174.7), 0.4), 'ui', 0.25, 0, 'seni bina: CUSTOM')
at(s2o(63.55), tick(1800, 0.04, 0.2), 'ui', 0.2, 0, 'seni bina: bumbung tukar 1')
at(s2o(63.95), tick(2000, 0.04, 0.2), 'ui', 0.2, 0, 'seni bina: bumbung tukar 2')
# 9. Harga
at(R.T_PR, whoosh(0.6, 200, 1000, 0.6), 'peralihan', 0.35, 0.3, 'harga: kabur ke latar', -2.0)
at(R.T_PR + 0.08, impact(0.6, 70, 46, 0.1), 'aksen', 0.2, 0, 'harga: PAKEJ BINA RUMAH', -3.5)
at(s2o(67.05), impact(0.6, 64, 44, 0.1), 'aksen', 0.2, 0, 'harga: BERSERTA TANAH', -3.0)
at(s2o(67.55), tick(1700, 0.04, 0.2), 'ui', 0.2, 0, 'harga: HARGA BERMULA')
at(R.T_RM0, counter(R.T_RM1 - R.T_RM0, 18), 'ui', 0.1, 0, 'harga: pembilang RM')
at(R.T_RM1, impact(1.1, 56, 34, 0.15), 'aksen', 0.3, 0, 'harga: hentaman bass terkawal RM388,000')
at(R.T_RM1 + 0.02, shimmer(1.0), 'tekstur', 0.35, 0.0, 'harga: kilauan', -2.0)
# 10. Kemudahan
at(R.T_FA0, thump(0.3, 95), 'aksen', 0.2, 0, 'kemudahan: potongan', -3.0)
at(s2o(77.90), pop(720), 'ui', 0.2, 0, 'kemudahan: SEBELAH PADANG BOLA')
at(R.T_SPL, whoosh(0.55, 300, 1800, 0.5), 'peralihan', 0.2, 0.2, 'kemudahan: skrin belah', -1.0)
at(s2o(80.56), pop(800), 'ui', 0.2, 0, 'kemudahan: AKSES JALAN TAR')
# 11. Gerak isyarat
at(R.T_FA1, whoosh(0.45, 300, 2400, 0.5, (-0.7, 0.7)), 'peralihan', 0.2, 0.15, 'isyarat: tolak ke kanan')
at(s2o(86.20), pop(760), 'ui', 0.2, 0, 'isyarat: kad MASJID')
at(s2o(88.85), pop(840), 'ui', 0.2, 0, 'isyarat: kad PETRON')
# 12. Imbas semula
at(R.T_RC0, whoosh(0.7, 200, 1300, 0.5), 'peralihan', 0.35, 0.15, 'imbas: larut ke kejiranan', -2.0)
at(R.T_RC0 + 0.30, tick(1600, 0.04, 0.2), 'ui', 0.2, 0, 'imbas: tag kejiranan', -1.0)
at(R.T_RCB, shimmer(0.9), 'tekstur', 0.35, 0.18, 'imbas: celup cahaya ke pantai')
EV.append((R.T_RCB - 0.1, ocean(R.T_CT - R.T_RCB + 0.2), 'ombak', 0.0, 'imbas: ambien ombak', R.T_RCB, 0.0))
# 13. CTA
at(s2o(103.70), pop(660), 'ui', 0.2, 0, 'CTA: BERMINAT DENGAN LOT NI?')
at(s2o(104.30) - 0.45, riser(0.5), 'peralihan', 0.25, 0.5, 'CTA: naik halus', -2.0)
at(s2o(104.30), confirm((659.3, 987.8, 1318.5), 0.7), 'aksen', 0.35, 0, 'CTA: loceng pengesahan premium', -1.5)

# ---------------- campuran ----------------
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                                        capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
def wdb(x, n=4800):                                                # RMS tetingkap 100 ms (dB), pasangan stereo dipurata
    m = np.mean(x ** 2, 1); k = len(m) // n; return 10 * np.log10(m[:k * n].reshape(k, n).mean(1) + 1e-15)
if __name__ == '__main__':
    R.build_audio()
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', 'work/dialog_v41.wav', '-af',
                    'highpass=f=75:poles=2,acompressor=threshold=-24dB:ratio=2.5:attack=8:release=180:knee=6', '-c:a', 'pcm_f32le', 'work/dialog_v41_proc.wav'], check=True)
    D = load('work/dialog_v41_proc.wav'); N = len(D); BUS = np.zeros((N + SR * 3, 2))
    dw = wdb(D); DREF = float(np.mean(dw[dw > dw.max() - 22]))       # aras dialog aktif
    rep = []
    for t0, snd, cat, wet, name, tv, trim in EV:
        x = verb(snd, wet); x = x / (np.max(np.abs(x)) + 1e-12)
        lvl = wdb(x, 2400).max() if len(x) >= 2400 else 10 * np.log10(np.mean(x ** 2) + 1e-15)
        g = DREF - CAT[cat] + trim - lvl; x = x * 10 ** (g / 20); i = int(round(t0 * SR))
        if i < 0: x = x[-i:]; i = 0
        BUS[i:i + len(x)] += x[:len(BUS) - i]; rep.append(dict(t=round(tv, 3), name=name, kategori=cat, bawah_dialog_dB=round(CAT[cat] - trim, 1)))
    BUS = BUS[:N]
    e = np.sqrt(lp(np.mean(D ** 2, 1), 8, 1).clip(0)); edb = 20 * np.log10(e + 1e-9)
    g_db = -6.0 * np.clip((edb - (DREF - 22)) / 12, 0, 1); g = 10 ** (g_db / 20)
    gs = np.empty_like(g); v = 1.0; ka, kr = np.exp(-1 / (0.015 * SR)), np.exp(-1 / (0.25 * SR))
    for i in range(0, N, 48):
        tgt = g[i]; k = ka if tgt < v else kr; v = tgt + (v - tgt) * k ** 48; gs[i:i + 48] = v
    M = D + BUS * gs[:, None]
    raw = 'work/mix_v41_raw.wav'; final = 'work/mix_v41.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', raw], input=M.astype(np.float32).tobytes(), check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', 'work/sfx_bus_v41.wav'],
                   input=(BUS * gs[:, None]).astype(np.float32).tobytes(), check=True)
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr; j = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
    af = (f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', af, '-c:a', 'pcm_s24le', final], check=True)
    json.dump(rep, open('work/sfx_v41_events.json', 'w'), indent=1, ensure_ascii=False)
    print('acara SFX:', len(EV), '| dialog aktif', round(DREF, 1), 'dBFS | tempoh', round(N / SR, 3))
