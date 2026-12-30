#!/usr/bin/env python3
"""Write QC_Syakirin.txt from the final file's measured values + edit data."""
import json, subprocess, sys
from edl import SUBS, LABELS, CLIPS

F = sys.argv[1]
g = json.load(open('work/gfx_times.json')); m = json.load(open('work/map.json')); meas = json.load(open('work/final_meas.json'))
def fmt(t): return f"{int(t//60):02d}:{t%60:05.2f}"
L = []
L.append('QC — HT_Syakirin_Final.mp4  (Mahligai Idaman · House Tour En. Syakirin)')
L.append('=' * 72)
L.append('SUMBER')
L.append('  Fail     : standard1.mov (Drive 15X6o6sXukBfGpQHzvRTb773_0VW_XHP-), 496,818,893 bait, SHA-256 47c2b85c…a42b9')
L.append('  Spesifik : 3:45.14, 1080×1920 potret (tiada putaran), HEVC SDR BT.709 (bukan HDR → tiada tonemap), 59.94p VFR, AAC 44.1 kHz')
L.append('  Audio    : trek standard1 senyap selepas 0:32. Audio diambil daripada fail asal iPhone (IMG_original.mov) yang')
L.append('             disahkan identik (korelasi 0.9999 pada ofset +3.880 s). Tiada muzik, tiada VO, tiada suara dipercepat.')
L.append('')
L.append('FAIL AKHIR (dibuka semula & diukur)')
for k, v in meas['probe'].items(): L.append(f'  {k:14s}: {v}')
L.append('')
L.append('TRANSKRIP (dialog, 1×, masa = video akhir)')
A0 = m['clips'][3]['out_in'] - m['clips'][3]['src_in']
for a, b, t in SUBS: L.append(f'  {fmt(max(a + A0, 0))}–{fmt(b + A0)}  {t}')
L.append('  Nota: Whisper mendengar "asyiketik"; disahkan sebagai "Aisyah ketika" mengikut brief. Tour tiada dialog jelas.')
L.append('')
L.append('GRAFIK INTRO')
L.append(f'  Hook        : 00:00.00–00:04.00 (frame 0–119; tiada pada frame 120). Montserrat 800 #FFFFFF / 900 #FFC83D (+15%).')
L.append(f'  Nama/lokasi : {fmt(g["name"][0])}–{fmt(g["name"][1])}  En. Syakirin • 📍 Wakaf Tapai, Terengganu')
L.append(f'  Keluasan    : {fmt(g["area"])} kira naik 0.5 s → "2,187 kps", tahan hingga {fmt(m["clips"][3]["out_out"])}')
L.append(f'  4 Bilik Tidur {fmt(g["bed"])} · 3 Bilik Air {fmt(g["bath"])} (selari dengan sebutan)')
L.append(f'  Harga       : {fmt(g["price"][0])}–{fmt(g["price"][1])} ({g["price"][1]-g["price"][0]:.1f} s) "Harga asas bermula / RM361,000" — sebelum label Veranda')
L.append('')
L.append('MASA AKHIR 15 RUANG (label masuk → keluar; kelajuan di bawah label)')
fr = m['frames']
def spd(t, h):
    a, b = int(t * 30), int((t + h) * 30)
    v = [(fr[k + 1][1] - fr[k][1]) * 30 for k in range(a, b - 1)]
    return f'{min(v):.2f}–{max(v):.2f}×'
for (no, name, dims, t, hold) in g['labels']:
    sp = spd(t, hold)
    L.append(f'  {no:02d} {name:18s} {dims:10s} {fmt(t)}–{fmt(t+hold)}  ({hold:.1f} s, {sp})')
L.append('  Susunan 13–15 diikut: Bilik Tidur 3 → Bilik Air 3 → Bilik Tidur 4 (shot sebenar disusun semula,')
L.append('  potongan di bingkai pintu/laluan). Bilik 3 = pintu kanan hujung laluan; Bilik 4 = pintu hitam kiri; BA3 = pintu putih hujung.')
L.append('')
L.append('SUSUNAN KLIP (sumber standard1 → video akhir)')
for c in m['clips']:
    L.append(f'  {c["id"]:9s} {fmt(c["out_in"])}–{fmt(c["out_out"])}  src {fmt(c["src_in"])}–{fmt(c["src_out"])}  {c["purpose"]}')
L.append('')
extra = json.load(open('work/extra_checks.json'))
meas['checks'] = [[k, ok in (True, 'True'), n] for k, ok, n in meas['checks']]
L.append('SEMAKAN')
for k, ok, note in meas['checks'] + extra: L.append(f'  [{"LULUS" if ok else "GAGAL"}] {k}: {note}')
L.append('')
L.append('STATUS: ' + ('AKHIR — semua semakan lulus.' if all(c[1] for c in meas['checks'] + extra) else 'PERLU SEMAKAN — lihat item GAGAL.'))
open('QC_Syakirin.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
