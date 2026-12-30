# REV02C — AUDIO SFX SAHAJA. Tiada muzik latar (lagu Raya dibuang sepenuhnya; tiada pengganti).
# Semua SFX disintesis asli (numpy/scipy). Satu bunyi bagi setiap momen; tiada pengulangan berlebihan.
import numpy as np, subprocess, json
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; N = SR * 30; rng = np.random.default_rng(23)
t_ = lambda d: np.arange(int(SR * d)) / SR
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
nz = lambda d: rng.standard_normal(int(SR * d))
def notif(f1=1046.5, f2=1568.0):                                            # notifikasi dua nada lembut (marimba-ish)
    def tone(f, d=0.22): t = t_(d); return (np.sin(2 * np.pi * f * t) + 0.25 * np.sin(2 * np.pi * 2.76 * f * t) * np.exp(-t * 30)) * np.exp(-t * 16) * np.minimum(1, t / 0.002)
    y = np.zeros(int(SR * 0.32)); a = tone(f1); b = tone(f2); y[:len(a)] += a; o = int(0.085 * SR); y[o:o + len(b)] += b[:len(y) - o]; return y * 0.6
def comic(d=0.30):                                                          # punch-in komedi: "boing" + klik
    t = t_(d); f = 240 + 560 * np.exp(-t * 16) + 70 * np.sin(2 * np.pi * 24 * t) * np.exp(-t * 7)
    klik = np.zeros(len(t)); k = bp(nz(0.012), 2500, 8000) * np.exp(-t_(0.012) * 300); klik[:len(k)] = k
    return 0.85 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 9) * np.minimum(1, t / 0.003) + 0.5 * klik
def softpop(f=700, d=0.10): t = t_(d); return np.sin(2 * np.pi * f * (1 + 0.5 * np.exp(-t * 70)) * t) * np.exp(-t * 48) * np.minimum(1, t / 0.0015)
def whoosh(d, f0, f1, peak=0.6):
    x = nz(d); y = np.zeros_like(x); n = 28; L = len(x) // n
    for k in range(n):
        fc = f0 * (f1 / f0) ** (k / (n - 1)); s = slice(k * L, (k + 1) * L if k < n - 1 else len(x)); y[s] = bp(x, fc * 0.7, min(fc * 1.4, 20000))[s]
    u = np.linspace(0, 1, len(x)); return y * np.where(u < peak, (u / peak) ** 2, ((1 - u) / (1 - peak)) ** 1.6)
def boom(d=2.0, f0=85, f1=30):                                              # hentaman bass dalam
    t = t_(d); f = f1 + (f0 - f1) * np.exp(-t * 5); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.0) * np.minimum(1, t / 0.004) + 0.25 * lp(nz(d), 700) * np.exp(-t * 9)
def ambience(d=3.75):                                                       # suasana udara terbuka: angin lembut berayun + desir daun
    t = t_(d); w = lp(nz(d), 500) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.23 * t + 1.0)); lv = bp(nz(d), 2500, 7000) * 0.18 * (0.5 + 0.5 * np.sin(2 * np.pi * 0.41 * t) ** 2)
    e = np.minimum(1, t / 0.9) * np.minimum(1, (d - t) / 0.7); return (w + lv) * e
L = np.zeros((N, 2)); EV = []
def sfx(x, t, db, name, pan=0.0, width=0.0):
    i = int(round(t * SR)); x = x[:N - i]; e = np.abs(x); act = x[e > e.max() * 0.05]          # bahagian aktif
    x = x / (np.sqrt(np.mean(act ** 2)) + 1e-9) * 10 ** (db / 20)                          # aras RMS (kenyaringan) setiap SFX, bukan puncak
    d = int(0.011 * SR * width); xr = np.concatenate([np.zeros(d), x])[:len(x)] if d else x
    L[i:i + len(x), 0] += x * np.sqrt((1 - pan) / 2) * 1.414; L[i:i + len(x), 1] += xr * np.sqrt((1 + pan) / 2) * 1.414; EV.append((round(t, 3), name, db))
sfx(notif(), 0.00, -21, 'pop notifikasi — dialog baris 1')
sfx(notif(1174.7, 1760.0), 2.30, -21, 'pop notifikasi — dialog baris 2')
sfx(hp(comic(), 110), 6.17, -17, 'punch-in komedi — "Ada je…"')
sfx(softpop(760), 8.50, -21, 'pop teks halus — baris 1 punchline')
sfx(softpop(620, 0.12), 11.14, -19, 'pop teks halus — BESAR SIKIT.')
sfx(hp(whoosh(0.62, 250, 9000, 0.86), 150), 12.30, -19, 'whoosh sinematik — pecutan dron', width=1)
sfx(boom(), 12.88, -14, 'hentaman bass dalam — pendedahan rumah')
sfx(hp(whoosh(0.50, 350, 7000, 0.85), 150), 14.52, -23, 'swoosh arah — ramp ke syot wira', pan=-0.25, width=1)
sfx(boom(1.2, 95, 40), 15.00, -19, 'hentaman lembut — pendedahan peringkat 2')
sfx(hp(whoosh(0.45, 500, 5000, 0.6), 200), 16.95, -26, 'swoosh arah — ramp 5x wira', pan=0.3, width=1)
sfx(hp(whoosh(0.40, 500, 4500, 0.7), 200), 19.32, -24, 'swoosh arah — potongan fly-by', pan=-0.3, width=1)
sfx(hp(whoosh(0.40, 450, 4000, 0.7), 200), 22.88, -25, 'swoosh arah — potongan fasad', pan=0.3, width=1)
sfx(ambience(), 26.25, -31, 'suasana atmosfera halus — penutup', width=3)
ir = rng.standard_normal(int(SR * 0.9)) * np.exp(-np.linspace(0, 8, int(SR * 0.9))); ir = lp(ir, 6000); ir /= np.abs(ir).sum() ** .5 * 7
L = L + 0.10 * np.stack([fftconvolve(L[:, c], ir)[:N] for c in (0, 1)], 1)            # ruang halus supaya semula jadi
L[-int(0.25 * SR):] *= np.linspace(1, 0, int(0.25 * SR))[:, None]
pk = np.abs(L).max(); L = L * (10 ** (-1.5 / 20) / pk) if pk > 10 ** (-1.5 / 20) else L   # had puncak keselamatan
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_s24le', 'work/mix02c.wav'], input=L.astype(np.float64).tobytes(), check=True)
json.dump(EV, open('work/sfx02c_events.json', 'w'), ensure_ascii=False, indent=1); print('SFX', len(EV), 'acara | puncak', round(20 * np.log10(np.abs(L).max()), 1), 'dBFS')
