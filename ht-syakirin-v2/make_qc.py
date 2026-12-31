#!/usr/bin/env python3
"""Write QC_Syakirin_V2.txt from measured values of the final file + edit data."""
import json
from edl import SUBS, SPOKEN_HOOK, EXT, CLIPS

g = json.load(open('work/gfx_times.json')); m = json.load(open('work/map.json')); meas = json.load(open('work/final_meas.json'))
extra = json.load(open('work/extra_checks.json')); aud = json.load(open('work/audio_log.json'))
C = {c['id']: c for c in m['clips']}; fr = m['frames']
def fmt(t): return f"{int(t//60):02d}:{t%60:05.2f}"
OA = C['intro_a']['out_in'] - C['intro_a']['src_in']; OB = C['intro_b']['out_in'] - C['intro_b']['src_in']
def o(x): return max(x + (OA if x < C['intro_a']['src_out'] else OB), 0)
def spd(t, h):
    a, b = int(t * 30), int((t + h) * 30)
    v = [(fr[k + 1][1] - fr[k][1]) * 30 for k in range(a, b - 1)]
    return f'{min(v):.2f}–{max(v):.2f}×'
L = []
L += ['QC — HT_Syakirin_V2.mp4  (Mahligai Idaman · House Tour En. Syakirin · High Retention V2)', '=' * 78]
L += ['SUMBER',
      '  Video utama : copy_2A7CF6A0-33DE-4DAA-B106-0A28826C5686.mov (Drive 1Ux4i8JiGR4yziGq8lOJ5hD-5F1mnjRES), 351,054,402 bait — padan dengan brief',
      '                2:38.68, 1080×1920 potret, HEVC SDR BT.709 (bukan HDR/D-Log → tiada penukaran), audio AAC 44.1 kHz',
      '  Suntingan sedia ada (dikesan dengan padanan frame): 0:00–0:25.6 = rakaman asal 1×; selepas itu seluruh tour',
      '                dimainkan 1.5× seragam pada 90 fps (semua frame asal disimpan), tiada potongan, tiada sari kata/grafik.',
      '                Salinan kerja dipetakan semula ke masa asal (raw = 1.5·t − 12.8) supaya kelajuan tidak berganda.',
      '  Audio utama : suara 0:00–0:26 sahaja; trek senyap selepas itu.',
      '  Klip tambahan (semua dibuka, audio kamera dimatikan):']
for k, (path, kind) in EXT.items():
    L.append(f'    {k}  {path.split("/")[-1]:18s} {"telefon 60 fps H.264 BT.709" if kind=="phone" else "drone 1214×2160 25 fps H.264 BT.709 (bukan D-Log)"}')
L += ['', 'TRANSKRIP (dialog Aisyah, 1×, masa = video akhir)']
for a, b, t in SPOKEN_HOOK: L.append(f'  {fmt(o(a))}–{fmt(o(b))}  {t}   [semasa hook — tiada sari kata, mengikut brief]')
for a, b, t in SUBS: L.append(f'  {fmt(o(a))}–{fmt(o(b))}  {t}')
L += ['  Frasa hook disahkan dalam dialog: "tersergam indah banglo yang berkonsepkan moden tradisional" (00:12.1–00:15.7).',
      '  Whisper mendengar "asyiketik" → disahkan "Aisyah ketika". Tiada dialog jelas semasa tour.', '']
h = meas['hook']
L += ['HOOK', f'  00:00.00–00:04.00, frame 0–119; hilang pada frame 120. Montserrat 800 #FFFFFF 51 px / 900 #FFC83D 58.65 px (+15%), bayang nipis, tiada kotak.',
      f'  Huruf+bayang: x {h["bbox"][0]}–{h["bbox"][1]}, y {h["bbox"][2]}–{h["bbox"][3]} (pusat {h["center"][0]:.0f}, {h["center"][1]:.0f}); puncak bumbung y {h["roof_y_range"][0]}–{h["roof_y_range"][1]}; jarak min {h["min_gap_to_roof"]} px.',
      '  Satu shot luas tanpa potongan; Aisyah berjalan 1×. Cover menggunakan bingkai hook yang sama (kedudukan sama).', '']
L += ['GRAFIK & SISIPAN INTRO',
      f'  Nama/lokasi   : {fmt(g["name"][0])}–{fmt(g["name"][1])}  En. Syakirin • pin • Wakaf Tapai, Terengganu (ruang langit)',
      f'  Klip A        : {fmt(C["ins_A"]["out_in"])}–{fmt(C["ins_A"]["out_out"])}  IMG_3747 00:02.00–00:03.20 (puncak bumbung penuh) pada "moden tradisional"',
      f'  Drone C       : {fmt(C["ins_C"]["out_in"])}–{fmt(C["ins_C"]["out_out"])}  DJI 0375 00:01.40–00:02.96 (1.2×, satu frame drone setiap frame output)',
      f'  Keluasan      : {fmt(g["area"])} kira naik 0.5 s → "2,187 kps", tahan hingga {fmt(C["intro_b"]["out_out"])}',
      f'  4 Bilik Tidur : {fmt(g["bed"])} · 3 Bilik Air {fmt(g["bath"])} (ikon garis katil & tab mandi, ikut sebutan)',
      f'  Punch-in      : 100→104% pada hujung "marilah bersama"; 100→104.5% pada "Apa tunggu lagi?" (jumlah dengan zum stabil 3% ≤ 107.6%)',
      f'  Harga (D)     : {fmt(g["price"][0])}–{fmt(g["price"][1])} ({g["price"][1]-g["price"][0]:.1f} s) DJI 0378 00:15.50–00:18.86 (1.2×) "Harga asas bermula / RM361,000"',
      f'  Kembali       : {fmt(C["gesture"]["out_in"])} pada gerak tangan Aisyah (00:29 video utama)',
      f'  Klip B        : {fmt(C["ins_B"]["out_in"])}–{fmt(C["ins_B"]["out_out"])}  IMG_3733 00:00.90–00:02.30 selepas gerak tangan, sebelum pandangan luas veranda', '']
L.append('MASA AKHIR 15 RUANG (label masuk → keluar; kelajuan di bawah label)')
for (no, name, dims, t, hold) in g['labels']:
    L.append(f'  {no:02d} {name:18s} {dims:10s} {fmt(t)}–{fmt(t+hold)}  ({hold:.1f} s, {spd(t, hold)})')
L += ['  Urutan 13–15 ikut senarai klien: Bilik Tidur 3 → Bilik Air 3 → Bilik Tidur 4 (shot sebenar disusun semula; potongan',
      '  di bingkai pintu/laluan bersama; tiada dialog terputus). Bilik 3 = pintu kanan hujung laluan; Bilik 4 = pintu hitam kiri;',
      '  Bilik Air 3 = pintu putih dari laluan bersama.', '']
L.append('SUSUNAN KLIP (masa asal → video akhir)')
for c in m['clips']:
    sp = ', '.join(f'{a:.1f}–{b:.1f}@{s:g}×' for a, b, s in c['segs'])
    L.append(f'  {c["id"]:8s} {fmt(c["out_in"])}–{fmt(c["out_out"])}  {"[" + c["ext"] + "] " if c.get("ext") else ""}{c["purpose"]}')
    L.append(f'           {sp}')
L += ['', 'AUDIO',
      '  Suara: trek video utama 0:00–0:25.8, 1×, tanpa ubah pic (HPF 80 Hz, denoise ringan, kompresor lembut).',
      '  Bunyi ruang: video utama senyap selepas 0:27 → bunyi ruang bersih daripada rakaman asal iPhone yang sama (korelasi',
      f'  0.9999), hanya pada {len(aud["runs_1x"])} segmen 1× (tiada langkah dipercepat) + room tone berterusan. Whoosh halus semasa masuk',
      f'  rumah ({fmt(aud["whoosh"][0])}), satu pop lembut pada harga ({fmt(aud["pop"])}). Tiada muzik, tiada VO.', '']
L.append('SEMAKAN (fail akhir dibuka semula)')
for k, v in meas['probe'].items(): L.append(f'  {k:14s}: {v}')
for k, ok, note in meas['checks'] + extra: L.append(f'  [{"LULUS" if ok else "GAGAL"}] {k}: {note}')
L += ['', 'KEKURANGAN / NOTA',
      '  • Dua frasa pantun pertama (00:00–00:04.5) tiada sari kata kerana brief menangguhkan sari kata hingga hook tamat.',
      '  • Langit drone C/D mendung (rakaman asal); warna dipadankan ringan sahaja — langit tidak dijana atau diubah.',
      '  • Bunyi ruang tour diambil daripada fail asal iPhone yang sama kerana video utama tiada audio tour.',
      '  • Kelajuan tour seragam 1.5× pada video utama diganti dengan ramp berasaskan masa asal: ruang/pintu/gerak tangan 1×,',
      '    jalan 1.5–2×, koridor stabil maksimum 3× — tiada kelajuan berganda.']
ok = all(c[1] for c in meas['checks'] + extra)
L += ['', 'STATUS: ' + ('AKHIR — semua semakan lulus.' if ok else 'PERLU SEMAKAN — lihat item GAGAL.')]
open('QC_Syakirin_V2.txt', 'w').write('\n'.join(L) + '\n'); print('\n'.join(L))
