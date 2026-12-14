#!/usr/bin/env python3
"""Sintesis SFX prosedural (asal, dijana dalam projek ini - tiada aset pihak ketiga).
Output: assets/sfx/*.wav, 48 kHz, stereo, float32, dinormalkan ke puncak -1 dBFS
(aras sebenar ditetapkan dalam mix.py)."""
import os, numpy as np, scipy.io.wavfile as wf
from scipy.signal import butter, sosfilt, fftconvolve

SR = 48000
OUT = os.path.join(os.path.dirname(__file__), '..', '..', 'assets', 'sfx')
os.makedirs(OUT, exist_ok=True)
rng = np.random.default_rng(20261214)

def t_(d): return np.arange(int(d * SR)) / SR
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x, axis=0)
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x, axis=0)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x, axis=0)
def adsr(n, a, d_exp, sustain_end=None):
    t = np.arange(n) / SR
    env = np.minimum(1, t / max(a, 1e-4))
    return env * np.exp(-np.maximum(0, t - a) / d_exp)
def st(m, w=0.0):  # mono -> stereo (w = lebar, dekorelasi ringan)
    if m.ndim == 2: return m
    d = int(0.00045 * SR)
    r = np.concatenate([np.zeros(d), m[:-d]]) if w else m
    return np.stack([m, (1 - w) * m + w * r], 1)
def pan(m, p):  # p: tatasusunan -1..1
    a = (p + 1) * np.pi / 4
    return np.stack([m * np.cos(a), m * np.sin(a)], 1)

def reverb(x, t60=1.2, mix=0.25, tone=6000, pre=0.012):
    n = int(t60 * SR)
    t = np.arange(n) / SR
    ir = rng.standard_normal((n, 2)) * np.exp(-6.9 * t / t60)[:, None]
    ir = lp(ir, tone); ir[: int(pre * SR)] = 0; ir /= np.sqrt((ir ** 2).sum(0))
    xs = st(x)
    wet = np.stack([fftconvolve(xs[:, c], ir[:, c]) for c in range(2)], 1)
    dry = np.vstack([xs, np.zeros((len(wet) - len(xs), 2))])
    return (1 - mix) * dry + mix * wet * 0.6

def sweep_noise(d, f0, f1, q=0.9, shape=None):
    """Hingar dengan jalur lulus yang bergerak (STFT) - asas whoosh."""
    n = int(d * SR); x = rng.standard_normal(n)
    from scipy.signal import stft, istft
    f, tt, Z = stft(x, SR, nperseg=1024, noverlap=768)
    k = np.linspace(0, 1, len(tt))
    if shape is not None: k = shape(k)
    fc = f0 * (f1 / f0) ** k
    lf = np.log2(np.maximum(f, 1))[:, None]
    M = np.exp(-0.5 * ((lf - np.log2(fc)[None, :]) / q) ** 2)
    _, y = istft(Z * M, SR, nperseg=1024, noverlap=768)
    return y[:n]

def fade(x, fi=0.004, fo=0.03):
    n = len(x); a = np.ones(n)
    i, o = int(fi * SR), int(fo * SR)
    a[:i] = np.linspace(0, 1, i); a[n - o:] *= np.linspace(1, 0, o)
    return x * (a[:, None] if x.ndim == 2 else a)

def save(name, x, peak_db=-1.0):
    x = st(x) if x.ndim == 1 else x
    x = fade(x, 0.002, 0.05)
    x = x / np.abs(x).max() * 10 ** (peak_db / 20)
    wf.write(os.path.join(OUT, name), SR, x.astype(np.float32))
    print(f'{name:34s} {len(x)/SR:5.2f} s')

# 1. Hook: hentakan sinematik lembut (sub + badan ringan + ekor ruang)
d = 1.6; t = t_(d)
f = 58 * np.exp(-t / 0.9) + 36
sub = np.sin(2 * np.pi * np.cumsum(f) / SR) * adsr(len(t), 0.006, 0.42)
body = lp(rng.standard_normal(len(t)), 900) * adsr(len(t), 0.002, 0.05) * 0.5
imp = reverb(sub + body, t60=1.6, mix=0.22, tone=2500)
save('sfx01_hook_soft_impact.wav', hp(imp, 28))

# 2. Hook: whoosh udara pendek (bangkit ke tajuk)
d = 0.55
w = sweep_noise(d, 500, 3800, q=0.85, shape=lambda k: k ** 1.4)
e = np.sin(np.pi * np.linspace(0, 1, len(w)) ** 0.75) ** 2
save('sfx02_hook_air_whoosh.wav', pan(w * e, np.linspace(-0.35, 0.35, len(w))))

# 3. Product reveal: kilauan logam halus (separa harmonik tinggi, menyapu kiri->kanan)
d = 2.4; t = t_(d); n = len(t)
sh = np.zeros((n, 2))
parts = np.sort(rng.uniform(3200, 11000, 26))
for i, fr in enumerate(parts):
    on = 0.05 + 1.1 * i / len(parts)            # masuk berperingkat = sapuan
    env = np.where(t < on, 0, 1 - np.exp(-(t - on) / 0.05)) * np.exp(-np.maximum(0, t - on) / 0.55)
    trem = 1 + 0.35 * np.sin(2 * np.pi * rng.uniform(5, 11) * t + rng.uniform(0, 6))
    s = np.sin(2 * np.pi * fr * t + rng.uniform(0, 6)) * env * trem / np.sqrt(fr / 3000)
    sh += pan(s, np.full(n, -0.6 + 1.2 * i / len(parts)))
air = hp(sweep_noise(d, 6000, 9000, q=0.5), 4000) * np.exp(-t / 0.9) * 0.15
sh += st(air)
save('sfx03_product_metal_shimmer.wav', reverb(sh, t60=1.8, mix=0.35, tone=9000))

# 4. Tipografi: pop lembut (dua nada, A/B)
for nm, f0 in (('sfx04a_type_soft_pop.wav', 760), ('sfx04b_type_soft_pop.wav', 900)):
    d = 0.22; t = t_(d)
    fr = f0 * (0.62 + 0.38 * np.exp(-t / 0.018))
    p = np.sin(2 * np.pi * np.cumsum(fr) / SR) * adsr(len(t), 0.0015, 0.045)
    p += lp(rng.standard_normal(len(t)), 3000) * adsr(len(t), 0.0005, 0.006) * 0.12
    save(nm, reverb(p, t60=0.5, mix=0.15, tone=5000))

# 5. AR: ping UI digital (tiga nada E6/G6/A6 + kembar demo)
for nm, f0 in (('sfx05a_ar_ui_ping_E6.wav', 1318.5), ('sfx05b_ar_ui_ping_G6.wav', 1568.0),
               ('sfx05c_ar_ui_ping_A6.wav', 1760.0)):
    d = 0.9; t = t_(d)
    p = (np.sin(2 * np.pi * f0 * t) + 0.22 * np.sin(2 * np.pi * 2 * f0 * t) * np.exp(-t / 0.04)
         + 0.12 * np.sin(2 * np.pi * 3.01 * f0 * t) * np.exp(-t / 0.02)) * adsr(len(t), 0.003, 0.11)
    dl = int(0.11 * SR); echo = np.concatenate([np.zeros(dl), p[:-dl]]) * 0.28
    x = np.stack([p + 0.6 * echo, 0.75 * p + echo], 1)
    save(nm, reverb(x, t60=0.8, mix=0.2, tone=8000))

# 6. Ilustrasi teknikal: whoosh teknologi (sapuan hingar + nada digital naik)
d = 1.1; t = t_(d)
w = sweep_noise(d, 260, 4200, q=0.7, shape=lambda k: k ** 1.2)
e = np.sin(np.pi * np.clip(t / d, 0, 1) ** 0.6) ** 2
tone = np.sin(2 * np.pi * np.cumsum(220 * (8 ** (t / d))) / SR) * e * 0.12
gl = (rng.random(len(t)) < 0.0009).astype(float); gl = lp(bp(gl, 2500, 7000), 6000) * 0.8 * e
save('sfx06_hero_tech_whoosh.wav', reverb(pan(w * e + tone + gl, np.linspace(-0.5, 0.45, len(t))),
                                          t60=1.0, mix=0.2, tone=7000))

# 7. Matahari: nada naik lembut
d = 1.3; t = t_(d)
fr = 196 * 2 ** (t / d * 1.0)
x = sum(a * np.sin(2 * np.pi * k * np.cumsum(fr) / SR) for k, a in ((1, 1), (2, .35), (3, .12), (4, .06)))
e = np.minimum(1, t / 0.45) ** 1.6 * np.exp(-np.maximum(0, t - 0.55) / 0.28)
save('sfx07_sun_soft_rising_tone.wav', reverb(x * e, t60=1.4, mix=0.3, tone=4000))

# 8. Aliran haba: aliran udara atmosfera
d = 2.4; t = t_(d)
a = bp(rng.standard_normal(len(t)), 250, 1400) * (1 + 0.4 * np.sin(2 * np.pi * 0.9 * t))
a += 0.5 * sweep_noise(d, 700, 1600, q=0.6)
e = np.sin(np.pi * np.clip(t / d, 0, 1)) ** 1.5
save('sfx08_heat_airflow.wav', st(a * e, 0.8))

# 9. Zum foil: whoosh zum digital
d = 0.85; t = t_(d)
w = sweep_noise(d, 380, 5200, q=0.75, shape=lambda k: 0.5 - 0.5 * np.cos(np.pi * k))
e = np.sin(np.pi * np.clip(t / 0.72, 0, 1)) ** 2 * (t < 0.72) + 0
e = np.maximum(e, np.exp(-np.maximum(0, t - 0.36) / 0.12) * (t > 0.36) * 0.0)
z = np.sin(2 * np.pi * np.cumsum(500 * 2.5 ** np.clip(t / 0.65, 0, 1)) / SR) * e * 0.1
save('sfx09_foil_digital_zoom.wav', reverb(st(w * e + z, 0.6), t60=0.7, mix=0.15, tone=8000))

# 10. Pantulan haba: bunyi tenaga memantul (kilauan kaca + sapuan turun-naik)
d = 1.6; t = t_(d); n = len(t)
x = np.zeros((n, 2))
for i, (fr, at) in enumerate(((2093, 0.0), (2637, 0.1), (3136, 0.2), (3951, 0.3))):  # 4 garisan pantulan, stagger 0.1
    s = np.sin(2 * np.pi * fr * t) * np.where(t < at, 0, np.exp(-np.maximum(0, t - at) / 0.32)) * np.minimum(1, np.maximum(0, t - at) / 0.01)
    x += pan(s, np.full(n, [-.45, .45, -.2, .2][i]))
sw = sweep_noise(d, 5000, 1800, q=0.6, shape=lambda k: np.sqrt(k)) * np.exp(-t / 0.35) * 0.35
x += st(sw, 0.7)
save('sfx10_heat_reflection_energy.wav', reverb(x, t60=1.6, mix=0.35, tone=9000))

# 11. Peralihan B-roll: whoosh lembut
d = 0.7; t = t_(d)
w = sweep_noise(d, 900, 2600, q=0.8, shape=lambda k: 0.5 - 0.5 * np.cos(np.pi * k))
e = np.sin(np.pi * np.clip(t / d, 0, 1) ** 0.9) ** 2
save('sfx11_transition_soft_whoosh.wav', pan(w * e, np.linspace(0.4, -0.4, len(t))))
