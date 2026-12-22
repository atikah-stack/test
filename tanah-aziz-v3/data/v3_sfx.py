# V3.1E: reka bunyi sinematik halus (kesan bunyi ASAL disintesis, tiada sampel pihak ketiga, tiada muzik).
# Audio sahaja: dialog (work/audio_v3.wav) + bas SFX -> ducking -> -14 LUFS / -1 dBTP -> remux dengan aliran video sedia ada.
# Guna: python3 data/v3_sfx.py
import sys, os, subprocess, json
import numpy as np
from scipy.signal import butter, sosfilt, fftconvolve
sys.path.insert(0, os.path.dirname(__file__)); from v3_edl import keep

SR = 48000; K = keep(); DUR = sum(b - a for a, b, _ in K); rng = np.random.default_rng(31)
def s2o(ts):
    o = 0.0
    for a, b, _ in K:
        if a <= ts <= b: return o + ts - a
        o += b - a
    raise ValueError(ts)
TB = s2o(39.84); PW = 0.20                                       # peralihan tolak presenter -> B-roll padang (sama seperti v3_render)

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

# ---------------- senarai acara (masa SUMBER -> masa output) ----------------
EV = []
def at(t_out, snd, db, wet=0.15, align=0.0, name=''):
    """align = saat dalam bunyi yang patut jatuh tepat pada t_out (cth. hujung riser / puncak whoosh)."""
    EV.append((t_out - align, snd, db, wet, name, t_out))
def whoosh_peak(d, a): return d * a                               # kedudukan puncak dalam whoosh

# 1. Hook
at(0.00, whoosh(0.42, 400, 2600, 0.35), -31, 0.2, 0.0, 'hook: whoosh baris 1')
at(0.06, impact(0.8, 62, 40, 0.15), -30, 0.2, 0.0, 'hook: hentaman halus')
at(s2o(2.05), whoosh(0.34, 500, 2400, 0.5), -33, 0.2, whoosh_peak(0.34, 0.5) * 0.6, 'hook: whoosh baris 2')
at(s2o(2.05) + 0.05, impact(0.9, 58, 38, 0.1), -27, 0.25, 0.0, 'hook: bass lembut baris 2')
# 2. Map-to-Reality (tau = ts - 4.30)
m0 = s2o(4.30)
at(m0 + 0.00, whoosh(0.55, 300, 2200, 0.45), -31, 0.2, 0.22, 'peta: zum tembus presenter')
at(m0 + 0.25, scan(1.0), -37, 0.15, 0.0, 'peta: imbasan digital (jalan & lot)')
at(m0 + 0.70, trace(0.70), -38, 0.15, 0.0, 'peta: surihan sempadan lot')
at(m0 + 1.40, confirm((587.3, 880.0), 0.4), -38, 0.25, 0.0, 'peta: lot lengkap')
at(m0 + 1.95, whoosh(0.9, 200, 1400, 0.6), -36, 0.3, 0.0, 'peta: jajaran ke realiti (udara)')
at(m0 + 3.63, whoosh(0.45, 350, 2600, 0.55), -32, 0.2, 0.0, 'peta: zum keluar ke presenter')
# 3. Pantai (dron)
b0 = s2o(11.12)
at(b0 + 0.10, whoosh(0.7, 200, 1600, 0.45), -34, 0.35, 0.32, 'pantai: peralihan udara')
EV.append((b0 + 0.05, ocean(s2o(16.60) - b0 - 0.05), -47, 0.0, 'pantai: ambien ombak sangat rendah', b0))
# 4. PAKEJ
at(s2o(16.60), shimmer(1.1), -35, 0.35, 0.75, 'pakej: pendedahan premium')
at(s2o(20.02), impact(0.7, 66, 44, 0.12), -31, 0.2, 0.0, 'pakej: BINA RUMAH')
at(s2o(20.56), impact(0.8, 60, 40, 0.12), -29, 0.25, 0.0, 'pakej: BERSERTA TANAH')
# 5. Keluasan & blueprint
at(s2o(23.41), tick(1700, 0.04, 0.2), -36, 0.2, 0.0, 'tanah: titik "kat sini"')
at(s2o(24.80), counter(0.42), -37, 0.1, 0.0, 'tanah: pembilang 6,081')
at(s2o(24.80) + 0.46, confirm(), -36, 0.25, 0.0, 'tanah: sah 6,081')
at(s2o(27.62), pencil(1.2), -39, 0.15, 0.0, 'blueprint: grid dilukis')
at(s2o(28.35), whoosh(0.9, 180, 1100, 0.55), -37, 0.3, 0.0, 'blueprint: kamera condong')
at(s2o(28.95), pencil(1.0), -38, 0.15, 0.0, 'blueprint: garis rumah dilukis')
at(s2o(29.55), clunk(0.22, 120), -35, 0.2, 0.0, 'blueprint: binaan 1')
at(s2o(29.85), clunk(0.22, 140), -36, 0.2, 0.0, 'blueprint: binaan 2')
at(s2o(30.92), counter(0.42), -37, 0.1, 0.0, 'blueprint: pembilang 1,400')
at(s2o(32.95), clunk(0.25, 110), -35, 0.25, 0.0, 'blueprint: rumah membesar')
at(s2o(33.88), confirm((784.0, 1174.7), 0.4), -37, 0.25, 0.0, 'blueprint: DESIGN BOLEH CUSTOM')
# 6-7. Gerak isyarat & beku
at(s2o(36.90), whoosh(0.42, 350, 2000, 0.5, (0.4, -0.6)), -35, 0.2, 0.21, 'isyarat: SEBELAH (tangan ke kiri)')
at(s2o(36.95), pop(700), -37, 0.2, 0.0, 'isyarat: pop SEBELAH')
at(s2o(37.80), pop(820), -36, 0.2, 0.0, 'isyarat: pop PADANG BOLA')
at(s2o(38.84), shutter(), -33, 0.15, 0.0, 'beku: shutter')
at(TB - PW, whoosh(0.5, 300, 2600, 0.5, (0.7, -0.7)), -32, 0.2, 0.0, 'padang: tolak ke kiri')
at(s2o(66.95), whoosh(0.5, 300, 1900, 0.5, (-0.3, 0.7)), -35, 0.2, 0.0, 'isyarat: tangan ke kanan (masjid)')
at(s2o(69.05), pop(760), -36, 0.2, 0.0, 'isyarat: pop MASJID')
at(s2o(71.40), whoosh(0.5, 400, 1800, 0.5, (0.3, -0.5)), -38, 0.2, 0.0, 'isyarat: kad masjid berlabuh')
at(s2o(73.90), whoosh(0.45, 300, 1900, 0.5, (-0.3, 0.7)), -35, 0.2, 0.0, 'isyarat: tangan ke kanan (PETRON)')
at(s2o(74.20), pop(820), -36, 0.2, 0.0, 'isyarat: pop PETRON')
# 8. Jarak
at(s2o(52.82), tick(2000, 0.035, 0.25), -35, 0.2, 0.0, 'jarak: klik 600 M')
at(s2o(52.82) + 0.12, confirm(), -37, 0.25, 0.0, 'jarak: sah 600 M')
at(s2o(61.84), tick(1900, 0.035, 0.25), -35, 0.2, 0.0, 'jarak: klik JALAN UTAMA')
at(s2o(63.47), impact(0.6, 70, 48, 0.1), -34, 0.2, 0.0, 'jarak: 500 M (tolak digital)')
at(s2o(63.47) + 0.08, confirm(), -36, 0.25, 0.0, 'jarak: sah 500 M')
# 9. Kejiranan
at(s2o(78.74), whoosh(0.95, 180, 1500, 0.55), -33, 0.35, 0.35, 'kejiranan: sapuan sinematik')
# 10. CTA
c2 = s2o(93.30)
at(s2o(91.00), pop(660), -37, 0.2, 0.0, 'CTA: APA TUNGGU LAGI?')
at(c2, riser(0.65), -33, 0.25, 0.65, 'CTA: whoosh naik')
at(c2, impact(1.0, 60, 38, 0.18), -27, 0.3, 0.0, 'CTA: hentaman PM ABE SEKARANG!')

# ---------------- campuran ----------------
def load(p):
    return np.frombuffer(subprocess.run(['ffmpeg', '-v', 'error', '-i', p, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'],
                                        capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).astype(np.float64)
if __name__ == '__main__':
    D = load('work/audio_v3.wav'); N = len(D); BUS = np.zeros((N + SR * 2, 2))
    TRIM = json.load(open('data/v3_sfx_trim.json')) if os.path.exists('data/v3_sfx_trim.json') else {}   # trim per acara: sasaran 19-29 dB bawah dialog
    for t0, snd, db, wet, name, tv in EV:
        db = db + TRIM.get(name, 0.0)
        x = verb(snd, wet); x = x / (np.max(np.abs(x)) + 1e-12) * 10 ** (db / 20); i = int(round(t0 * SR))
        if i < 0: x = x[-i:]; i = 0
        BUS[i:i + len(x)] += x[:len(BUS) - i]
    BUS = BUS[:N]
    # ducking: dialog berkuasa -> SFX turun hingga 6 dB (serangan 15 ms, lepas 250 ms)
    e = np.sqrt(lp(np.mean(D ** 2, 1), 8, 1).clip(0)); edb = 20 * np.log10(e + 1e-9)
    g_db = -6.0 * np.clip((edb + 42) / 12, 0, 1); g = 10 ** (g_db / 20)
    gs = np.empty_like(g); v = 1.0; ka, kr = np.exp(-1 / (0.015 * SR)), np.exp(-1 / (0.25 * SR))
    for i in range(0, N, 48):                                         # kawalan per ms (cukup licin)
        tgt = g[i]; k = ka if tgt < v else kr; v = tgt + (v - tgt) * k ** 48; gs[i:i + 48] = v
    M = D + BUS * gs[:, None]
    raw = 'work/mix_v31e_raw.wav'; final = 'work/mix_v31e.wav'
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', raw],
                   input=M.astype(np.float32).tobytes(), check=True)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', 'work/sfx_bus_v31e.wav'],
                   input=(BUS * gs[:, None]).astype(np.float32).tobytes(), check=True)
    # kenyaringan: dua laluan loudnorm -> -14 LUFS, -1 dBTP
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json', '-f', 'null', '-'],
                       capture_output=True, text=True).stderr; j = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
    af = (f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:"
          f"measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000")
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', af, '-c:a', 'pcm_s24le', final], check=True)
    json.dump([dict(t=round(tv, 3), name=n, db=db + TRIM.get(n, 0.0)) for _, _, db, _, n, tv in EV], open('work/sfx_v31e_events.json', 'w'), indent=1, ensure_ascii=False)
    print('acara SFX:', len(EV), '| tempoh', round(N / SR, 3))
