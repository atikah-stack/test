#!/usr/bin/env python3
"""Campuran Fasa 3: dialog asal (tidak diubah) + bas SFX dengan ducking sidechain.
Output: work/p3/sfx_bus.wav, work/p3/mix.wav, renders/fasa3/SFX-decision-list.csv"""
import os, csv, numpy as np, scipy.io.wavfile as wf
from scipy.ndimage import uniform_filter1d

SR = 48000
ROOT = os.path.join(os.path.dirname(__file__), '..', '..')
P = lambda *a: os.path.join(ROOT, *a)
os.makedirs(P('work', 'p3'), exist_ok=True); os.makedirs(P('renders', 'fasa3'), exist_ok=True)

# (masa_mula, fail, jenis, sasaran_LUFS (tetingkap aktif 0.8 s, sebelum duck), kedalaman_duck_dB, pencetus visual, tujuan)
EVENTS = [
    (0.00, 'sfx02_hook_air_whoosh.wav', 'Whoosh udara pendek', -32, 6, 'Baris hook 1 "NAK RUMAH SEJUK?" naik (0.15 s)', 'Tarik perhatian pada saat pertama'),
    (0.42, 'sfx01_hook_soft_impact.wav', 'Hentakan sinematik lembut', -31, 3, 'Baris hook 2 emas "JANGAN SKIP BENDA NI!" mendarat (0.42 s)', 'Beri berat pada hook tanpa menutup suara'),
    (7.70, 'sfx03_product_metal_shimmer.wav', 'Kilauan logam halus', -34, 6, 'Teks metalik ALUMINIUM / BUBBLE FOIL + sapuan kilau (7.55-9.90 s)', 'Tekankan sifat logam/reflektif produk'),
    (17.50, 'sfx04a_type_soft_pop.wav', 'Pop tipografi lembut', -36, 4, '"TIPS" kelihatan (17.42-17.50 s)', 'Rentak tipografi kinetik'),
    (17.66, 'sfx04b_type_soft_pop.wav', 'Pop tipografi lembut', -36, 4, '"BINA RUMAH" kelihatan (17.58-17.66 s)', 'Rentak tipografi kinetik'),
    (19.38, 'sfx11_transition_soft_whoosh.wav', 'Whoosh peralihan lembut', -34, 6, 'Lap berbulu ke B-roll IMG_6992 (19.48-19.93 s)', 'Lancarkan peralihan ke B-roll'),
    (20.16, 'sfx05a_ar_ui_ping_E6.wav', 'Ping UI digital', -34, 5, 'Pin AR "ATAP GENTING" (20.15 s)', 'Isyarat label AR muncul'),
    (21.06, 'sfx05b_ar_ui_ping_G6.wav', 'Ping UI digital', -34, 5, 'Pin AR "KEKUDA" (21.05 s)', 'Isyarat label AR muncul'),
    (23.36, 'sfx05c_ar_ui_ping_A6.wav', 'Ping UI digital', -34, 5, 'Pin AR "ALUMINIUM BUBBLE FOIL" (23.35 s)', 'Isyarat label AR muncul (nada menaik = urutan)'),
    (29.60, 'sfx06_hero_tech_whoosh.wav', 'Whoosh teknologi', -32, 5, 'Ilustrasi teknikal masuk + lapisan tersusun (29.55-30.40 s)', 'Tanda masuk ke segmen penjelasan'),
    (30.78, 'sfx07_sun_soft_rising_tone.wav', 'Nada naik lembut', -35, 5, 'Matahari muncul, skala 0.6 -> 1 (30.80 s)', 'Perkenal sumber haba'),
    (30.95, 'sfx08_heat_airflow.wav', 'Aliran udara atmosfera', -38, 6, 'Garisan sinaran haba mengalir (30.95 s ->)', 'Rasa haba bergerak ke bumbung'),
    (32.06, 'sfx09_foil_digital_zoom.wav', 'Whoosh zum digital', -34, 6, 'Kamera zum x1.9 ke lapisan foil (32.10-32.75 s)', 'Iringi gerakan zum'),
    (33.30, 'sfx10_heat_reflection_energy.wav', 'Bunyi tenaga memantul', -32, 5, 'Anak panah pantulan dilukis, stagger 0.1 s (33.30-33.75 s)', 'Mesej utama: haba dipantulkan'),
    (39.60, 'sfx11_transition_soft_whoosh.wav', 'Whoosh peralihan lembut', -34, 6, 'Lap keluar ilustrasi ke B-roll IMG_6993 (39.70-40.15 s)', 'Kembali ke rakaman sebenar'),
    (52.11, 'sfx05a_ar_ui_ping_E6.wav', 'Ping UI digital', -34, 5, 'Pin AR demo "ALUMINIUM BUBBLE FOIL" (52.10 s)', 'Label AR demonstrasi akhir'),
    (52.51, 'sfx05b_ar_ui_ping_G6.wav', 'Ping UI digital', -34, 5, 'Pin AR demo "ATAP GENTING" (52.50 s)', 'Label AR demonstrasi akhir'),
]

from scipy.signal import lfilter
def lufs(x):  # BS.1770 K-weighting, tanpa gating (klip pendek)
    y = lfilter([1.53512485958697, -2.69169618940638, 1.19839281085285], [1, -1.69065929318241, 0.73248077421585], x, axis=0)
    y = lfilter([1, -2, 1], [1, -1.99004745483398, 0.99007225036621], y, axis=0)
    return -0.691 + 10 * np.log10((y ** 2).mean(0).sum() + 1e-12)

def load(p):
    sr, x = wf.read(p)
    assert sr == SR, p
    x = x.astype(np.float32)
    if x.dtype.kind == 'i' or np.abs(x).max() > 1.5: x /= 32768.0
    return x if x.ndim == 2 else np.stack([x, x], 1)

dlg = load(P('assets', 'audio', 'master.wav'))
N = len(dlg)

# sidechain: aktiviti suara (RMS 10 ms) -> gain duck, serangan 20 ms, lepas 220 ms
m = dlg.mean(1); hop = SR // 100
rms = np.sqrt(uniform_filter1d(m ** 2, hop)[::hop] + 1e-12)
db = 20 * np.log10(rms)
act = np.clip((db + 40) / 12, 0, 1)                 # -40 dB -> 0, -28 dB -> 1
sm = np.zeros_like(act); a_up, a_dn = 1 - np.exp(-1 / 2), 1 - np.exp(-1 / 22)
for i in range(1, len(act)):
    c = a_up if act[i] > sm[i - 1] else a_dn
    sm[i] = sm[i - 1] + c * (act[i] - sm[i - 1])
act_s = np.interp(np.arange(N) / SR, np.arange(len(sm)) / 100, sm)

bus = np.zeros((N, 2), np.float32); rows = []
for t0, fn, kind, pk, duck, trig, why in EVENTS:
    x = load(P('assets', 'sfx', fn))
    x = x * 10 ** ((pk - lufs(x[: int(0.8 * SR)])) / 20)      # pk = sasaran LUFS
    pkdb = 20 * np.log10(np.abs(x).max())
    i0 = int(round(t0 * SR)); i1 = min(N, i0 + len(x)); x = x[: i1 - i0]
    g = 10 ** (-duck * act_s[i0:i1] / 20)
    bus[i0:i1] += x * g[:, None]
    mean_duck = 20 * np.log10(g.mean())
    rows.append([f'{t0:.2f}', f'{(i1 - i0) / SR:.2f}', fn, kind, f'{pk}', f'{pkdb:.1f}', f'{duck}', f'{mean_duck:.1f}', trig, why,
                 'Disintesis asal dalam projek ini (data/sfx/synth.py) - tiada aset pihak ketiga'])

# akhir 57.44 s: pastikan tiada ekor terpotong mendadak
bus[-int(0.05 * SR):] *= np.linspace(1, 0, int(0.05 * SR))[:, None]
mix = dlg + bus
wf.write(P('work', 'p3', 'sfx_bus.wav'), SR, bus)
wf.write(P('work', 'p3', 'mix.wav'), SR, mix.astype(np.float32))
print('mix peak dBFS (sampel):', 20 * np.log10(np.abs(mix).max()), ' dlg:', 20 * np.log10(np.abs(dlg).max()))
print('bus peak dBFS:', 20 * np.log10(np.abs(bus).max()))

with open(P('renders', 'fasa3', 'SFX-decision-list.csv'), 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f)
    w.writerow(['masa_mula_s', 'durasi_s', 'fail', 'jenis_bunyi', 'sasaran_LUFS', 'puncak_dBFS', 'duck_maks_dB', 'purata_duck_dB',
                'pencetus_visual', 'tujuan', 'sumber_lesen'])
    w.writerows(rows)
print(len(rows), 'peristiwa')
