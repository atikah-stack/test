# Muzik instrumental ASLI (disintesis numpy/scipy — tiada sampel, tiada muzik berhak cipta) + SFX asli, 120 BPM, 30.00 s.
# 0-5 intro main-main (pluck pizzicato, petikan jari, bass staccato) | 5.0 henti piring hitam + jeda komedi | 7-9 riser + gulungan
# snare memecut | 9.0 hentaman bass + beat drop | 9-26 rentak sinematik bertenaga (Am-F-C-G) | 26-30 tarik-keluar, udara, hentaman jenama.
import numpy as np, subprocess, json, sys
from scipy.signal import butter, sosfilt, fftconvolve
SR = 48000; DUR = 30.0; N = int(SR * DUR); BPM = 120; B = 60 / BPM; rng = np.random.default_rng(7)
t_ = lambda d: np.arange(int(SR * d)) / SR
def env(d, a=0.005, r=None, k=6.0):
    t = t_(d); e = np.minimum(1, t / max(a, 1e-4)); return e * (np.exp(-k * t / d) if r is None else np.clip(1 - (t - d + r) / r, 0, 1))
def lp(x, f, o=2): return sosfilt(butter(o, f, 'low', fs=SR, output='sos'), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, 'high', fs=SR, output='sos'), x)
def bp(x, lo, hi, o=2): return sosfilt(butter(o, [lo, hi], 'band', fs=SR, output='sos'), x)
def nz(d): return rng.standard_normal(int(SR * d))
def mtof(m): return 440 * 2 ** ((m - 69) / 12)
def saw(f, d):
    t = t_(d); y = np.zeros_like(t)
    for k in range(1, 24):
        if f * k > 16000: break
        y += np.sin(2 * np.pi * f * k * t) / k
    return y * 0.6
def pluck(f, d=0.5, bright=0.5):                                       # Karplus-Strong
    n = int(SR * d); p = max(2, int(SR / f)); buf = rng.uniform(-1, 1, p); y = np.zeros(n)
    for i in range(n):
        y[i] = buf[i % p]; buf[i % p] = 0.5 * (buf[i % p] + buf[(i + 1) % p]) * (0.996 - 0.004 * (1 - bright))
    return lp(y, 2500 + 5000 * bright)
def kick(d=0.45, f0=150, f1=45):
    t = t_(d); f = f1 + (f0 - f1) * np.exp(-t * 28); ph = 2 * np.pi * np.cumsum(f) / SR
    return np.sin(ph) * np.exp(-t * 7) + 0.25 * lp(nz(d), 3000) * np.exp(-t * 90)
def clap(d=0.25):
    y = bp(nz(d), 900, 4500) * np.exp(-t_(d) * 22)
    for o in (0.008, 0.016): y[int(o * SR):] += 0.6 * bp(nz(d - o), 900, 4500)[:len(y) - int(o * SR)] * np.exp(-t_(d - o) * 60)[:len(y) - int(o * SR)]
    return y * 0.7
def hat(d=0.06, o=False): return hp(nz(d), 7000) * np.exp(-t_(d) * (25 if o else 70)) * 0.35
def snap(d=0.12): return bp(nz(d), 1800, 6000) * np.exp(-t_(d) * 55) * 0.8
def snare(d=0.18): return (0.6 * bp(nz(d), 1500, 7000) + 0.4 * np.sin(2 * np.pi * 190 * t_(d))) * np.exp(-t_(d) * 24)
def crash(d=2.2): return hp(nz(d), 4500) * np.exp(-t_(d) * 2.2) * 0.35
def sub(f, d): t = t_(d); return np.sin(2 * np.pi * f * t) * env(d, 0.01, 0.06)
M = np.zeros((N, 2)); SFX = np.zeros((N, 2)); EV = []
def put(bus, x, t, g=1.0, pan=0.0):
    i = int(round(t * SR))
    if i >= N: return
    x = x[:N - i] * g; bus[i:i + len(x), 0] += x * np.sqrt(0.5 * (1 - pan)) * 1.4142 / 1.4142; bus[i:i + len(x), 1] += x * np.sqrt(0.5 * (1 + pan)) * 1.4142 / 1.4142
def sfx(x, t, g, name, pan=0.0): put(SFX, x, t, g, pan); EV.append((round(t, 3), name))
# ---------- 0-5: intro main-main (A minor, pizzicato) ----------
mot = [(0.0, 69), (0.5, 72), (0.75, 76), (1.0, 74), (1.5, 72), (2.0, 69), (2.5, 72), (2.75, 76), (3.0, 79), (3.5, 77), (3.75, 76), (4.0, 74), (4.5, 72)]
for tt, m in mot: put(M, pluck(mtof(m), 0.45, 0.6), tt, 0.40, pan=0.25 * np.sin(m))
for tt, m in [(0, 45), (1, 41), (2, 48), (3, 43), (4, 45)]:                   # bass staccato bermain
    for q in (0, 0.75): put(M, lp(saw(mtof(m), 0.22), 600) * env(0.22, 0.004, 0.08), tt + q, 0.30)
for k in range(10):                                                         # petikan jari 2 & 4 + shaker
    if k % 2: put(M, snap(), k * B, 0.55)
    put(M, hat(0.05), k * B + B / 2, 0.30)
M[:int(5.0 * SR)] *= 1.60                                                     # intro lebih ringan -> drop lebih berkesan
# henti piring hitam: salin 4.30-5.00 muzik dan perlahankan (tape-stop), kemudian senyap 5.0-7.0
seg = M[int(4.30 * SR):int(5.00 * SR)].copy(); M[int(4.30 * SR):] = 0
r = np.linspace(1.0, 0.0, len(seg)) ** 1.6; pos = np.cumsum(r); pos = pos / pos[-1] * (len(seg) - 1)
ts = np.stack([np.interp(pos, np.arange(len(seg)), seg[:, c]) for c in (0, 1)], 1) * np.linspace(1, 0.2, len(seg))[:, None]
M[int(4.30 * SR):int(4.30 * SR) + len(ts)] += ts
# ---------- 7-9: riser + gulungan snare memecut ----------
d = 2.0; t = t_(d); f = 200 * (1 + 6 * (t / d) ** 2); rz = np.sin(2 * np.pi * np.cumsum(f) / SR) * (t / d) ** 2 * 0.25
put(M, rz + 0.5 * bp(nz(d), 1500, 6000) * (t / d) ** 3, 7.0, 0.8)
tt = 7.0
while tt < 8.95:
    put(M, snare(0.12), tt, 0.25 + 0.45 * (tt - 7) / 2); tt += B / 2 if tt < 8.0 else (B / 4 if tt < 8.5 else B / 8)
# ---------- 9-26: beat drop ----------
CH = [(45, [57, 60, 64]), (41, [53, 57, 60]), (48, [55, 60, 64]), (43, [55, 59, 62])]   # Am F C G, 1 bar (2 s) setiap satu
for bar in range(int((26 - 9) / 2) + 1):
    t0 = 9 + bar * 2; root, ch = CH[bar % 4]
    for b in range(4):
        tb = t0 + b * B
        if tb >= 26: break
        put(M, kick(), tb, 0.95)
        if b in (1, 3): put(M, clap(), tb, 0.55)
        for h in range(4):
            put(M, hat(0.05 if h % 2 == 0 else 0.09, h == 2), tb + h * B / 4, 0.26 if h == 2 else 0.18)
        put(M, lp(saw(mtof(root), B * 0.9), 380 + 300 * (b % 2)) * env(B * 0.9, 0.005, 0.08), tb + B / 2, 0.42)   # bass offbeat
        put(M, sub(mtof(root - 12) * 2, B * 0.9), tb, 0.35)
    if t0 < 26:                                                                 # stab kord + arp
        for m in ch: put(M, lp(saw(mtof(m), 0.32), 2400) * env(0.32, 0.004, 0.12), t0, 0.10)
        for i, m in enumerate([ch[0] + 12, ch[1] + 12, ch[2] + 12, ch[1] + 12] * 2):
            ta = t0 + i * B / 2
            if ta < 26: put(M, pluck(mtof(m), 0.35, 0.8), ta, 0.16, pan=0.4 * (-1) ** i)
for tc in (9.0, 13.0, 19.5): put(M, crash(), tc, 0.55)
# ---------- 26-30: tarik-keluar ----------
for m in [57, 60, 64, 69]:
    d = 4.0; put(M, lp(saw(mtof(m), d), 1200) * np.minimum(1, t_(d) / 0.4) * np.exp(-t_(d) * 0.35), 26.0, 0.13)
for i, m in enumerate([81, 76, 72, 69, 76, 72, 69, 64]): put(M, pluck(mtof(m), 0.8, 0.7), 26.0 + i * B / 2, 0.14 * (1 - i / 10), pan=0.4 * (-1) ** i)
put(M, kick(0.9, 120, 35), 26.0, 0.7)
# ---------- SFX ----------
def pop(f=900, d=0.09): t = t_(d); return np.sin(2 * np.pi * f * (1 + 0.6 * np.exp(-t * 60)) * t) * np.exp(-t * 45)
def notif(): return pop(1320, 0.12) * 0.7 + np.concatenate([np.zeros(int(0.07 * SR)), pop(1760, 0.14)])[:int(0.12 * SR)] * 0.6
def whoosh(d, f0, f1, peak=0.6):
    x = nz(d); y = np.zeros_like(x); n = 24; L = len(x) // n
    for k in range(n):
        u = k / (n - 1); fc = f0 * (f1 / f0) ** u; s = slice(k * L, (k + 1) * L if k < n - 1 else len(x)); y[s] = bp(x, fc * 0.7, min(fc * 1.4, 20000))[s]
    t = np.linspace(0, 1, len(x)); return y * np.where(t < peak, (t / peak) ** 2, ((1 - t) / (1 - peak)) ** 1.5)
def boom(d=1.6, f0=90, f1=32):
    t = t_(d); f = f1 + (f0 - f1) * np.exp(-t * 6); return np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t * 2.4) + 0.35 * lp(nz(d), 900) * np.exp(-t * 10)
def recstop(d=0.55):
    t = t_(d); f = 380 * (1 - t / d) ** 1.8 + 20; return (np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * 0.25 + 0.4 * bp(nz(d), 300, 2500)) * (1 - t / d) * lp(np.ones_like(t), 50)
def revriser(d=1.0): x = hp(nz(d), 1500); t = t_(d); return x * (t / d) ** 3
def shimmer(d=1.4): t = t_(d); return sum(np.sin(2 * np.pi * f * t) for f in (1318.5, 1975.5, 2637)) * np.exp(-t * 3.2) / 3
sfx(notif(), 0.32, 0.55, 'pop notifikasi — kad komen muncul')
sfx(pop(700, 0.08), 0.42, 0.30, 'pop teks komen')
sfx(recstop(), 4.95, 0.75, 'henti piring hitam')
sfx(pop(520, 0.10), 5.08, 0.55, 'pop teks "Kejap."')
sfx(whoosh(0.35, 400, 3000), 6.98, 0.45, 'pop/whoosh "DRONE BELUM"')
sfx(pop(980, 0.10), 7.48, 0.50, 'pop "NAIK LAGI."')
sfx(revriser(1.0), 8.0, 0.55, 'reverse riser')
sfx(whoosh(0.7, 300, 9000, 0.85), 8.32, 0.65, 'whoosh pecutan ke pendedahan')
sfx(boom(), 9.0, 0.95, 'hentaman bass — pendedahan')
sfx(whoosh(0.40, 600, 5000, 0.7), 12.78, 0.45, 'whoosh speed ramp (atas -> pepenjuru)')
sfx(whoosh(0.40, 500, 4500, 0.7), 19.30, 0.42, 'whoosh speed ramp (wira -> fly-by)')
sfx(whoosh(0.5, 3500, 400, 0.3), 23.15, 0.30, 'whoosh pecutan fly-by')
sfx(whoosh(3.6, 2500, 250, 0.35), 26.05, 0.42, 'udara sinematik — tarik-keluar')
sfx(boom(1.8, 70, 30) * 0.7 + shimmer(1.8) * 0.25, 27.6, 0.60, 'hentaman jenama halus')
# ---------- campuran ----------
def verb(x, d=1.2, w=0.18):
    ir = rng.standard_normal(int(SR * d)) * np.exp(-np.linspace(0, 7, int(SR * d))); ir = lp(ir, 5000); ir /= np.abs(ir).sum() ** 0.5 * 6
    return x + w * np.stack([fftconvolve(x[:, c], ir)[:len(x)] for c in (0, 1)], 1)
M = verb(M); SFX = verb(SFX, 0.8, 0.12)
fade = np.ones(N); fade[-int(0.6 * SR):] = np.linspace(1, 0, int(0.6 * SR)) ** 1.5
MIX = (M * 0.9 + SFX * 1.0) * fade[:, None]
raw = 'work/mix_raw.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-', '-c:a', 'pcm_f32le', raw], input=MIX.astype(np.float32).tobytes(), check=True)
m = subprocess.run(['ffmpeg', '-hide_banner', '-i', raw, '-af', 'loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json', '-f', 'null', '-'], capture_output=True, text=True).stderr
j = json.loads(m[m.rindex('{'):m.rindex('}') + 1])
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', raw, '-af', f"loudnorm=I=-14:TP=-1.0:LRA=11:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true,aresample=48000",
                '-t', '30', '-c:a', 'pcm_s24le', 'work/mix.wav'], check=True)
json.dump(EV, open('work/sfx_events.json', 'w'), ensure_ascii=False, indent=1); print('SFX', len(EV), 'acara; mix -> work/mix.wav')
