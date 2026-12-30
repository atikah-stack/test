# REV02B (SFX lebih jelas; muzik Raya kekal dominan) — muzik Raya YANG DIBEKALKAN (diambil audio sahaja daripada fail Drive; tiada imej/rakaman daripadanya digunakan)
# + SFX asli disintesis (numpy/scipy). Muzik 0.00-30.00 s tanpa ubah tempo/pic; pudar akhir 29.35-30.00.
import numpy as np, subprocess, json
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; N = SR * 30; rng = np.random.default_rng(11)
raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', 'assets/src/raya/raya_supplied.mp4', '-vn', '-t', '30', '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-'], capture_output=True, check=True).stdout
MUS = np.frombuffer(raw, np.float32).reshape(-1, 2).astype(np.float64); MUS = np.vstack([MUS, np.zeros((max(0, N - len(MUS)), 2))])[:N]
t_ = lambda d: np.arange(int(SR * d)) / SR
def lp(x, f): return sosfilt(butter(2, f, 'low', fs=SR, output='sos'), x)
def hp(x, f): return sosfilt(butter(2, f, 'high', fs=SR, output='sos'), x)
def bp(x, a, b): return sosfilt(butter(2, [a, b], 'band', fs=SR, output='sos'), x)
nz = lambda d: rng.standard_normal(int(SR * d))
def pop(f=900, d=0.09): t = t_(d); return np.sin(2 * np.pi * f * (1 + 0.6 * np.exp(-t * 60)) * t) * np.exp(-t * 45)
def bubble(d=0.16):                                                            # pop main-main (nada naik)
    t = t_(d); f = 380 + 900 * (t / d) ** 0.6; return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 22) * np.minimum(1, t / 0.004)
def tick(f=2400, d=0.05): t = t_(d); return (np.sin(2 * np.pi * f * t) * 0.6 + 0.4 * bp(nz(d), 2000, 7000)) * np.exp(-t * 90)
def whoosh(d, f0, f1, peak=0.6):
    x = nz(d); y = np.zeros_like(x); n = 24; L = len(x) // n
    for k in range(n):
        fc = f0 * (f1 / f0) ** (k / (n - 1)); s = slice(k * L, (k + 1) * L if k < n - 1 else len(x)); y[s] = bp(x, fc * 0.7, min(fc * 1.4, 20000))[s]
    u = np.linspace(0, 1, len(x)); return y * np.where(u < peak, (u / peak) ** 2, ((1 - u) / (1 - peak)) ** 1.5)
def boom(d=1.4, f0=90, f1=34):
    t = t_(d); f = f1 + (f0 - f1) * np.exp(-t * 6); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.6) + 0.3 * lp(nz(d), 900) * np.exp(-t * 10)
def riser(d): t = t_(d); f = 300 * (1 + 5 * (t / d) ** 2); return (0.5 * np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.6 * hp(nz(d), 2500)) * (t / d) ** 3
def shimmer(d=1.6): t = t_(d); return sum(np.sin(2 * np.pi * f * t) for f in (1318.5, 1975.5, 2637)) * np.exp(-t * 3) / 3
SFX = np.zeros((N, 2)); EV = []
def sfx(x, t, g, name, pan=0.0):
    i = int(round(t * SR)); x = x[:N - i] * g; SFX[i:i + len(x), 0] += x * (1 - pan) ** .5 / 2 ** .5 * 1.414; SFX[i:i + len(x), 1] += x * (1 + pan) ** .5 / 2 ** .5 * 1.414
    EV.append((round(t, 3), name))
def clear(x, f=160): return hp(x, f)                                        # buang lumpur frekuensi rendah -> SFX jelas di atas muzik
def revwhoosh(d=1.2): t = t_(d); return hp(nz(d), 1200) * (t / d) ** 2.5          # bunyi naik gaya cymbal terbalik (disintesis)
def comic(d=0.22):                                                          # pop komedi: "boing" + klik
    t = t_(d); f = 260 + 520 * np.exp(-t * 18) + 60 * np.sin(2 * np.pi * 26 * t) * np.exp(-t * 8)
    klik = np.concatenate([pop(1600, 0.05), np.zeros(len(t) - int(0.05 * SR))])
    return 0.8 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 11) + 0.5 * klik
def thump(d=0.9): return boom(d, 120, 40) + 0.35 * bp(nz(d), 1500, 6000) * np.exp(-t_(d) * 40)          # hentaman dengan "crack" atas
# --- keutamaan: pop dialog, pop komedi punch-in, whoosh pecutan, hentaman dedah, hentaman wira, tarik-keluar terbalik ---
sfx(clear(pop(1150, 0.10) + 0.4 * np.pad(tick(3200), (0, 2400))), 0.02, 0.55, 'pop dialog — baris 1')
sfx(clear(pop(1350, 0.10) + 0.4 * np.pad(tick(3600), (0, 2400))), 2.30, 0.75, 'pop dialog — baris 2')
sfx(clear(comic(), 120), 6.17, 1.00, 'pop komedi — punch-in "Ada je…"')
for t, n in [(8.50, 'CUMA'), (8.84, 'PERSIAPAN'), (9.35, 'RAYA'), (10.25, 'KALI NI')]: sfx(clear(tick()), t, 0.30, f'tik — {n}')
sfx(clear(pop(620, 0.12)), 11.14, 0.60, 'pop — BESAR'); sfx(clear(pop(820, 0.12)), 11.60, 0.65, 'pop — SIKIT.')
sfx(clear(riser(1.3), 400), 11.58, 0.45, 'riser ke pendedahan')
sfx(clear(whoosh(0.55, 300, 9000, 0.85), 200), 12.36, 0.85, 'whoosh pecutan ke pendedahan')
sfx(boom(), 12.88, 0.42, 'hentaman bass — pendedahan atas-bawah')
sfx(clear(whoosh(0.50, 400, 9000, 0.85), 200), 14.52, 0.80, 'whoosh pecutan ke syot wira')
sfx(thump(), 15.00, 0.50, 'hentaman syot wira (selari hentaman lagu 15.00)')
sfx(clear(whoosh(0.45, 600, 6000, 0.7), 200), 16.85, 0.45, 'whoosh speed ramp wira')
sfx(clear(whoosh(0.40, 500, 4500, 0.7), 200), 19.32, 0.45, 'whoosh potongan fly-by')
sfx(clear(whoosh(0.40, 500, 4500, 0.7), 200), 22.88, 0.40, 'whoosh potongan fasad')
sfx(clear(revwhoosh(1.0), 300), 25.32, 0.55, 'cymbal terbalik ke tarik-keluar')
sfx(clear(whoosh(3.4, 2500, 250, 0.30), 150), 26.31, 0.60, 'udara tarik-keluar terbalik')
sfx(clear(shimmer(), 600) * 0.7 + boom(1.6, 70, 30) * 0.35, 27.59, 0.50, 'hentaman jenama + kilauan emas')
ir = rng.standard_normal(int(SR * 0.8)) * np.exp(-np.linspace(0, 7, int(SR * 0.8))); ir = lp(ir, 5000); ir /= np.abs(ir).sum() ** .5 * 6
SFX = SFX + 0.12 * np.stack([fftconvolve(SFX[:, c], ir)[:N] for c in (0, 1)], 1)
fade = np.ones(N); fade[int(29.35 * SR):] = np.linspace(1, 0, N - int(29.35 * SR)) ** 1.5
MIX = (MUS + SFX * 0.62) * fade[:, None]
rw = 'work/mix02b_raw.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f64le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', rw], input=MIX.astype(np.float64).tobytes(), check=True)
def meas(f):
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', f, '-af', 'loudnorm=I=-14:TP=-1.0:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
    return json.loads(m[m.rindex('{'):m.rindex('}') + 1])
j = meas(rw); g = -14.0 - float(j['input_i'])
for it in range(3):                                  # gandaan linear + penghad puncak telus (tiada mampatan dinamik pada lagu)
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', rw, '-af', f"aresample=192000,volume={g:.2f}dB,alimiter=limit=0.82:attack=1:release=60:level=disabled,aresample=48000",
                    '-t', '30', '-c:a', 'pcm_s24le', 'work/mix02b.wav'], check=True)
    k = meas('work/mix02b.wav'); d = -14.0 - float(k['input_i'])
    if abs(d) < 0.15: break
    g += d
print('gandaan', round(g, 2), 'dB | I', k['input_i'], 'TP', k['input_tp'])
json.dump(EV, open('work/sfx02b_events.json', 'w'), ensure_ascii=False, indent=1); print('SFX', len(EV), 'acara')
