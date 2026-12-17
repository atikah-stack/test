# Tanah Aziz V2 — kesan bunyi (SFX) prosedural, disintesis sendiri dengan numpy/scipy (tiada stok, tiada AI).
# Masa peristiwa diambil daripada sauh sumber yang sama dengan grafik (s2o), jadi SFX kekal segerak dengan animasi.
# Keluaran: work/sfx_v2.wav (trek SFX sahaja) dan work/audio_v2_sfx.wav (dialog + SFX, -14 LUFS, puncak <= -1.5 dBTP).
import sys, subprocess, numpy as np
from scipy.signal import butter, sosfilt
sys.path.insert(0, 'data'); from v2_edl import s2o, timeline
SR = 48000; N = timeline()[1] / 25; TO = s2o
rng = np.random.default_rng(7)
def db(x): return 10 ** (x / 20)
def env(n, a, r):                                      # serangan/lepas linear-eksponen
    t = np.arange(n) / SR; e = np.minimum(1, t / max(a, 1e-4)); return e * np.exp(-np.maximum(0, t - a) / r)
def norm(x, pk): return x / (np.abs(x).max() + 1e-9) * db(pk)

def whoosh(dur, f0, f1, pk, shape=0.45):
    """Hingar berjalur dengan pusat frekuensi menyapu f0->f1; sampul naik-turun (puncak pada `shape` tempoh)."""
    n = int(dur * SR); x = rng.standard_normal(n); out = np.zeros(n); blk = 512
    for i in range(0, n, blk):
        u = i / n; fc = f0 * (f1 / f0) ** u
        sos = butter(2, [max(40, fc / 1.8), min(SR / 2 - 100, fc * 1.8)], 'band', fs=SR, output='sos')
        out[i:i + blk] = sosfilt(sos, x[max(0, i - 2048):i + blk])[-len(out[i:i + blk]):]
    t = np.arange(n) / n; e = np.where(t < shape, (t / shape) ** 2, ((1 - t) / (1 - shape)) ** 1.6)
    return norm(out * e, pk)
def pop(pk, f0=620, f1=170, d=0.12):
    n = int(d * SR); t = np.arange(n) / SR; f = f1 + (f0 - f1) * np.exp(-t / 0.018)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.002, 0.035)
    c = sosfilt(butter(2, 2500, 'high', fs=SR, output='sos'), rng.standard_normal(n)) * env(n, 0.0005, 0.004) * 0.25
    return norm(s + c, pk)
def tick(pk, f=2300, d=0.05):
    n = int(d * SR); t = np.arange(n) / SR; return norm(np.sin(2 * np.pi * f * t) * env(n, 0.001, 0.010), pk)
def thump(pk, d=0.38):
    n = int(d * SR); t = np.arange(n) / SR; f = 46 + 70 * np.exp(-t / 0.04)
    s = np.sin(2 * np.pi * np.cumsum(f) / SR) * env(n, 0.003, 0.11)
    b = sosfilt(butter(2, 900, 'low', fs=SR, output='sos'), rng.standard_normal(n)) * env(n, 0.001, 0.03) * 0.5
    return norm(s + b, pk)
def chime(pk, f=(880, 1318.5), d=0.55):
    n = int(d * SR); t = np.arange(n) / SR
    return norm(sum(np.sin(2 * np.pi * fi * t) * (0.6 ** i) for i, fi in enumerate(f)) * env(n, 0.006, 0.16), pk)
def shimmer(dur, pk):
    n = int(dur * SR); t = np.arange(n) / SR; x = sosfilt(butter(2, [3500, 9000], 'band', fs=SR, output='sos'), rng.standard_normal(n))
    e = np.sin(np.pi * t / dur) ** 1.5 * (0.75 + 0.25 * np.sin(2 * np.pi * 11 * t)); return norm(x * e, pk)

T = np.zeros(int(N * SR) + SR)
def at(t, x, centre=False):
    i = int(round((t - (len(x) / SR / 2 if centre else 0)) * SR)); i0 = max(0, i)
    T[i0:i + len(x)] += x[i0 - i:len(T) - i]

EV = []                                                # (masa, jenis, keterangan) untuk laporan
def ev(t, x, what, centre=False): at(t, x, centre); EV.append((round(t, 2), what))

# Hook (0–4 s): sapuan masuk ringan; pop perkataan baris 1; hentakan pada "PANTAI PUN DEKAT!"
ev(0.00, whoosh(0.40, 3000, 900, -24, 0.2), 'hook: sapuan masuk')
for i in range(4): ev(0.18 + 0.11 * i, pop(-25 - i, 700 + 60 * i), f'hook: pop perkataan {i + 1}')
ev(0.73, thump(-17), 'hook: hentakan PANTAI PUN DEKAT')
for i in range(3): ev(0.75 + 0.13 * i, pop(-21, 520 + 80 * i), f'hook: pop baris 2 ({i + 1})')
# Peralihan & teks
ev(4.00, whoosh(0.55, 500, 2600, -21), 'hook -> dron lot banglo', True)
ev(4.15, tick(-27), 'LOT BANGLO'); ev(4.33, tick(-28, 2600), 'teks lot baris 2')
ev(6.60, whoosh(0.50, 400, 2200, -22, 0.6), 'skrin pisah naik')
ev(8.44, whoosh(0.34, 2200, 500, -24, 0.4), 'skrin pisah turun')
ev(10.44, whoosh(0.62, 350, 3800, -15, 0.5), 'whip-pan ke dron lot', True)
ev(10.69, shimmer(0.95, -28), 'dinding cahaya sempadan lot')
ev(11.34, pop(-21, 480, 140), '6,081 KPS'); ev(11.84, tick(-29), 'PT 9324 / 565 m²')
ev(15.47, pop(-19), '1,400 KPS')
for i in range(3): ev(18.90 + 0.27 * i, pop(-25, 640 + 50 * i), f'harga pakej baris {i + 1}')
ev(20.52, tick(-28), 'RM'); ev(21.68, thump(-15), 'RM388,000 hentakan'); ev(21.68, pop(-19, 760, 200), 'RM388,000 pop')
ev(28.71, tick(-28), 'TANAH NI'); ev(29.29, pop(-19), 'PADANG BOLA')
ev(30.77, pop(-23), 'ANAK-ANAK'); ev(31.22, pop(-22, 560), 'MAIN BOLA')
ev(32.60, whoosh(0.50, 500, 2400, -21, 0.55), 'pisah pepenjuru jalan tar')
ev(36.00, pop(-19), 'PALING BEST')
ev(37.32, whoosh(0.62, 350, 3800, -15, 0.5), 'whip-pan ke dron pantai', True)
ev(38.16, tick(-27), 'PANTAI BISIKAN BAYU'); ev(40.26, thump(-18, 0.3), '600 hentakan'); ev(40.26, pop(-19, 700), '600 pop')
ev(41.24, tick(-26, 2000), 'M')
ev(41.88, whoosh(0.30, 2400, 700, -27, 0.4), 'potongan ke jalan', True)
t5 = TO(53.68) + 0.05; ev(t5, whoosh(0.55, 300, 1800, -24, 0.75), '500 M bangkit'); ev(t5 + 0.42, thump(-22, 0.25), '500 M mendarat')
ev(TO(59.25) + 0.05, chime(-26), 'panel Masjid 1 KM'); ev(TO(63.20) + 0.05, chime(-26, (987.8, 1480)), 'panel PETRON 1.5 KM')
ev(55.28, whoosh(0.40, 600, 2200, -25), 'potongan ke dron DJI', True)
ev(55.46, tick(-28), 'TANAH NI'); ev(56.04, pop(-19), 'COMEL!')
ev(57.73, pop(-22), 'APA TUNGGU'); ev(57.85, pop(-20, 560), 'LAGI?')
ev(58.86, pop(-18, 680, 190), 'CTA'); ev(58.86, chime(-27, (1046.5, 1568)), 'CTA kilau')

T = T[:int(round(N * SR))]
def wav(path, x): subprocess.run(['ffmpeg', '-y', '-v', 'error', '-f', 'f32le', '-ar', str(SR), '-ac', '1', '-i', '-', '-c:a', 'pcm_s24le', path], input=x.astype(np.float32).tobytes(), check=True)
wav('work/sfx_v2.wav', T)
# Campuran: dialog (sudah -14 LUFS) + SFX; penghad puncak; normalisasi akhir dua laluan tidak perlu (SFX rendah) -> semak sahaja
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', 'work/audio_v2.wav', '-i', 'work/sfx_v2.wav', '-filter_complex',
                '[0:a]aresample=48000,aformat=channel_layouts=mono[d];[1:a]aformat=channel_layouts=mono[s];[d][s]amix=inputs=2:normalize=0,alimiter=limit=0.84:attack=2:release=60:level=false',
                '-ar', '48000', '-c:a', 'pcm_s24le', 'work/audio_v2_sfx.wav'], check=True)
with open('work/sfx_v2_peristiwa.txt', 'w') as f:
    for t, w in EV: f.write(f'{t:6.2f}  {w}\n')
print(len(EV), 'peristiwa SFX')
