# REVISI 04 — SFX SAHAJA (tiada muzik, tiada suara). SFX asli disintesis; diimbang ikut kenyaringan (RMS bahagian aktif).
import numpy as np, subprocess, json, sys
sys.path.insert(0, 'data')
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; N = SR * 30; rng = np.random.default_rng(41)
t_ = lambda d: np.arange(int(SR * d)) / SR
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
nz = lambda d: rng.standard_normal(int(SR * d))
def notif(f1=1046.5, f2=1568.0):
    def tone(f, d=0.22): t = t_(d); return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 30)) * np.exp(-t * 16) * np.minimum(1, t / 0.002)
    y = np.zeros(int(SR * 0.32)); a = tone(f1); b = tone(f2); y[:len(a)] += a; o = int(0.085 * SR); y[o:o + len(b)] += b[:len(y) - o]; return y
def comic(d=0.32):                                                          # hentaman komedi: "bonk" + boing pendek
    t = t_(d); f = 210 + 620 * np.exp(-t * 18) + 60 * np.sin(2 * np.pi * 22 * t) * np.exp(-t * 7)
    bonk = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * np.minimum(1, t / 0.002)
    thud = np.sin(2 * np.pi * np.cumsum(110 * np.exp(-t * 10) + 50) / SR) * np.exp(-t * 18)
    k = np.zeros(len(t)); c = bp(nz(0.012), 2500, 8000) * np.exp(-t_(0.012) * 300); k[:len(c)] = c
    return bonk + 0.7 * thud + 0.5 * k
def softpop(f=700, d=0.10): t = t_(d); return np.sin(2 * np.pi * f * (1 + 0.5 * np.exp(-t * 70)) * t) * np.exp(-t * 48) * np.minimum(1, t / 0.0015)
def riser(d=1.4):
    t = t_(d); u = t / d; f = 220 * (1 + 4 * u ** 2)
    return (0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.35 * np.sin(2 * np.pi * np.cumsum(f * 1.5) / SR) + 0.6 * bp(nz(d), 1500, 9000) * u) * u ** 2.2
def whoosh(d, f0, f1, peak=0.6):
    x = nz(d); y = np.zeros_like(x); n = 28; L = len(x) // n
    for k in range(n):
        fc = f0 * (f1 / f0) ** (k / (n - 1)); s = slice(k * L, (k + 1) * L if k < n - 1 else len(x)); y[s] = bp(x, fc * 0.7, min(fc * 1.4, 20000))[s]
    u = np.linspace(0, 1, len(x)); return y * np.where(u < peak, (u / peak) ** 2, ((1 - u) / (1 - peak)) ** 1.6)
def boom(d=2.0, f0=85, f1=30):
    t = t_(d); f = f1 + (f0 - f1) * np.exp(-t * 5); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.0) * np.minimum(1, t / 0.004) + 0.25 * lp(nz(d), 700) * np.exp(-t * 9)
def shutter():                                                              # pengatup kamera: klik buka + gerakan cermin + klik tutup
    def click(d=0.018, lo=1800, hi=9000): t = t_(d); return bp(nz(d), lo, hi) * np.exp(-t * 260)
    y = np.zeros(int(SR * 0.16)); a = click(); y[:len(a)] += a; m = bp(nz(0.05), 400, 2500) * np.exp(-t_(0.05) * 60) * 0.35
    o = int(0.012 * SR); y[o:o + len(m)] += m; b = click(0.02, 1200, 7000) * 0.8; o = int(0.095 * SR); y[o:o + len(b)] += b; return y
L = np.zeros((N, 2)); EV = []
def sfx(x, t, db, name, pan=0.0, width=0.0):
    i = int(round(t * SR)); x = x[:N - i]; e = np.abs(x); act = x[e > e.max() * 0.05]
    x = x / (np.sqrt(np.mean(act ** 2)) + 1e-9) * 10 ** (db / 20)
    d = int(0.011 * SR * width); xr = np.concatenate([np.zeros(d), x])[:len(x)] if d else x
    L[i:i + len(x), 0] += x * np.sqrt((1 - pan) / 2) * 1.414; L[i:i + len(x), 1] += xr * np.sqrt((1 + pan) / 2) * 1.414; EV.append((round(t, 3), name, db))
sfx(notif(), 0.15, -22, 'pop notifikasi halus — dialog sindiran')
sfx(hp(comic(), 90), 5.00, -16, 'punch-in komedi — EH, SIAPA CAKAP?!')
sfx(softpop(760), 7.15, -19, 'pop kemunculan teks — Ni, Cikgu Sharifah…')
sfx(softpop(680), 10.15, -20, 'pop kemunculan teks — RUMAH DAH SIAP,')
sfx(hp(riser(1.45), 180), 11.55, -21, 'riser sinematik ke pendedahan', width=2)
sfx(hp(whoosh(0.62, 250, 9000, 0.86), 150), 12.40, -18, 'whoosh pecutan dron', width=1)
sfx(boom(), 13.00, -14, 'hentaman pendedahan rumah')
sfx(softpop(820), 13.70, -21, 'pop kemunculan teks — MENGAJAR KAT KAMPUNG!')
sfx(hp(whoosh(0.50, 400, 6000, 0.75), 180), 19.10, -24, 'whoosh pecutan dron — puncak 6x', pan=0.25, width=1)
sfx(hp(whoosh(0.55, 350, 7000, 0.6), 180), 20.55, -23, 'whoosh pecutan dron — terjunan ke fasad', pan=-0.25, width=1)
sfx(hp(shutter(), 300), 25.00, -16, 'pengatup kamera — foto penyerahan kunci')
ir = rng.standard_normal(int(SR * 0.9)) * np.exp(-np.linspace(0, 8, int(SR * 0.9))); ir = lp(ir, 6000); ir /= np.abs(ir).sum() ** .5 * 7
L = L + 0.10 * np.stack([fftconvolve(L[:, c], ir)[:N] for c in (0, 1)], 1)
pk = np.abs(L).max(); L = L * (10 ** (-1.5 / 20) / pk) if pk > 10 ** (-1.5 / 20) else L
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', 'work/mix04.wav'], input=L.astype(np.float64).tobytes(), check=True)
json.dump(EV, open('work/sfx04_events.json', 'w'), ensure_ascii=False, indent=1); print('SFX', len(EV), 'acara | puncak', round(20 * np.log10(np.abs(L).max()), 1), 'dBFS')
