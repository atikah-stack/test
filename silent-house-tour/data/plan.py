#!/usr/bin/env python3
"""Pelan speed ramp Silent House Tour (Fasa 1).
Kelajuan malar INTEGER sahaja (1x/2x/3x) supaya langkah bingkai seragam - tiada judder
tanpa interpolasi; nilai pecahan hanya wujud dalam lengkung ramp.
SEGS: (masa_asal_mula, kelajuan, zon, keterangan). Kelajuan malar per segmen, kemudian
dilicinkan (Hann 0.9 s dalam masa OUTPUT) -> ease-in/ease-out tanpa lompatan.
Fungsi: curve() -> (u, T, s): masa output u (25 fps), masa asal T, kelajuan s."""
import numpy as np

SRC_DUR = 295.52
FPS = 25
SMOOTH = 1.2          # s (masa output) - panjang lengkung ease
MAXS = 3.0

SEGS = [
    (0.0, 1.0, 'EKS', 'Eksterior: pandangan pembukaan rumah'),
    (3.5, 2.0, 'GER', 'Eksterior: berjalan menghampiri anjung'),
    (12.0, 1.0, 'EKS', 'Anjung: tiang hitam & siling porch'),
    (18.0, 2.0, 'GER', 'Bergerak melalui porch, naik tangga'),
    (31.0, 2.0, 'GER', 'Menghampiri pintu utama (tangga terakhir)'),
    (35.0, 1.0, 'DET', 'Pintu utama: tolakan perlahan ke panel kaligrafi'),
    (36.5, 1.0, 'DET', 'Pintu utama laser-cut kaligrafi (detail)'),
    (42.0, 1.0, 'DET', 'Pintu utama dibuka dengan tangan'),
    (46.0, 1.0, 'BIL', 'Ruang tamu: pendedahan siling cove LED'),
    (52.0, 1.0, 'BIL', 'Ruang tamu: pan ke arah koridor'),
    (57.5, 2.0, 'GER', 'Berjalan ke pintu bilik 1'),
    (67.0, 2.0, 'GER', 'Nyahpecut - menghampiri pintu bilik 1'),
    (72.5, 2.0, 'MATI', 'Dinding putih kosong selepas pintu (tiada maklumat)'),
    (74.2, 1.0, 'BIL', 'Bilik tidur 1: pendedahan (2 tingkap)'),
    (80.0, 1.0, 'BIL', 'Bilik tidur 1: pan ke pintu bilik air'),
    (84.5, 1.0, 'DET', 'Pintu kaca bilik air (corak daun)'),
    (89.0, 1.0, 'GER', 'Melalui pintu bilik air 1 (kekal 1x - elak lonjakan singkat)'),
    (91.0, 1.0, 'BIL', 'Bilik air 1: jubin herringbone beige'),
    (101.5, 2.0, 'GER', 'Keluar bilik air 1'),
    (104.0, 3.0, 'MATI', 'Dinding putih / pusingan (tiada maklumat)'),
    (108.5, 2.0, 'GER', 'Buka pintu ke koridor'),
    (113.0, 3.0, 'GER', 'Koridor panjang'),
    (122.5, 2.0, 'GER', 'Nyahpecut - menghampiri pintu bilik 2'),
    (127.8, 1.0, 'BIL', 'Bilik tidur 2: tingkap & kipas'),
    (131.5, 2.0, 'GER', 'Pan dinding kosong'),
    (135.5, 1.0, 'BIL', 'Bilik tidur 2: tingkap besar'),
    (140.5, 2.0, 'GER', 'Ke pintu bilik air 2'),
    (147.0, 1.0, 'BIL', 'Bilik air 2: jubin herringbone kelabu'),
    (154.5, 1.0, 'GER', 'Keluar bilik air 2 (kekal 1x - elak lonjakan singkat)'),
    (156.8, 1.0, 'BIL', 'Bilik tidur 2: sudut tingkap'),
    (163.5, 2.0, 'MATI', 'Pan dinding kosong'),
    (167.0, 2.0, 'GER', 'Ke pintu keluar bilik 2'),
    (172.5, 1.0, 'BIL', 'Pandangan dewan dari pintu (lampu cove)'),
    (177.5, 2.0, 'GER', 'Keluar ke koridor (pan)'),
    (181.0, 3.0, 'GER', 'Koridor ke bilik 3'),
    (189.0, 2.0, 'GER', 'Nyahpecut - buka pintu bilik 3'),
    (192.6, 1.0, 'BIL', 'Bilik tidur 3: tingkap'),
    (196.0, 2.0, 'GER', 'Pan dinding'),
    (199.5, 1.0, 'BIL', 'Bilik tidur 3: tingkap kedua'),
    (202.5, 2.0, 'GER', 'Keluar ke pintu bilik 4'),
    (206.0, 2.0, 'GER', 'Nyahpecut - buka pintu bilik 4'),
    (208.6, 1.0, 'BIL', 'Bilik tidur 4: tingkap & kipas'),
    (216.0, 1.0, 'DET', 'Pintu kaca bilik air 3'),
    (221.5, 1.0, 'GER', 'Melalui pintu bilik air 3 (kekal 1x - elak lonjakan singkat)'),
    (223.2, 1.0, 'BIL', 'Bilik air 3: shower hujan, jubin kelabu'),
    (230.0, 1.0, 'BIL', 'Bilik air 3: kamera berundur perlahan'),
    (236.0, 2.0, 'GER', 'Keluar bilik air 3'),
    (239.7, 1.0, 'BIL', 'Dapur: pendedahan ruang & tingkap'),
    (245.0, 1.0, 'BIL', 'Dapur: kaunter konkrit & sinki'),
    (254.0, 2.0, 'GER', 'Ke kawasan belakang'),
    (260.0, 1.0, 'BIL', 'Ruang basah / belakang'),
    (264.0, 2.0, 'GER', 'Ke pintu stor'),
    (267.0, 2.0, 'GER', 'Nyahpecut - buka pintu stor'),
    (269.3, 1.0, 'BIL', 'Stor'),
    (274.0, 2.0, 'GER', 'Keluar stor, jalan kembali'),
    (280.0, 2.0, 'GER', 'Koridor ke ruang tamu'),
    (284.5, 1.0, 'BIL', 'Penutup: ruang tamu, siling cove, pintu utama'),
]

def seg_speed(T):
    starts = np.array([s[0] for s in SEGS]); sp = np.array([s[1] for s in SEGS])
    return sp[np.searchsorted(starts, T, side='right') - 1]

def curve(smooth=SMOOTH):
    dT = 0.001
    T = np.arange(0, SRC_DUR, dT)
    s = seg_speed(T)
    u = np.concatenate([[0], np.cumsum(dT / s[:-1])])
    # sampel semula pada grid output seragam, licinkan dalam masa output
    du = 0.002
    ug = np.arange(0, u[-1], du)
    sg = np.interp(ug, u, s)
    w = np.hanning(int(smooth / du) | 1); w /= w.sum()
    pad = len(w) // 2
    sg = np.convolve(np.pad(sg, pad, mode='edge'), w, 'valid')[:len(ug)]
    sg = np.minimum(sg, MAXS)
    Tg = np.concatenate([[0], np.cumsum(sg[:-1] * du)])
    Tg *= SRC_DUR / Tg[-1] if Tg[-1] > SRC_DUR else 1   # jaga hujung
    return ug, Tg, sg

def frame_map(fps=FPS):
    ug, Tg, sg = curve()
    n = int(np.floor(ug[-1] * fps))
    uo = np.arange(n) / fps
    To = np.interp(uo, ug, Tg)
    keep = To <= SRC_DUR - 1.0 / fps          # jangan melepasi bingkai terakhir sumber
    return uo[keep], To[keep], np.interp(uo, ug, sg)[keep]

if __name__ == '__main__':
    uo, To, so = frame_map()
    print(f'Durasi asal {SRC_DUR:.2f} s -> anggaran akhir {len(uo)/FPS:.2f} s ({len(uo)} bingkai)')
    print(f'kelajuan min {so.min():.2f} maks {so.max():.2f}; perubahan maks/bingkai {np.abs(np.diff(so)).max():.3f}')
    for i, (t0, sp, z, desc) in enumerate(SEGS):
        t1 = SEGS[i + 1][0] if i + 1 < len(SEGS) else SRC_DUR
        k = np.searchsorted(To, [t0, t1])
        print(f'{t0:7.1f}-{t1:6.1f} {sp:3.1f}x {z:4s} out {uo[min(k[0],len(uo)-1)]:6.2f}-{uo[min(k[1],len(uo)-1)]:6.2f}  {desc}')
