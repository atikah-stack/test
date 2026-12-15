#!/usr/bin/env python3
"""Pelan v4 (Fasa 3) - sama seperti plan3 (Fasa 2C) KECUALI pembukaan eksterior (0-18 s asal) dilaraskan
untuk masa bacaan hook & maklumat hartanah. plan.py/plan2.py/plan3.py dikekalkan.
Fungsi ramp sama seperti plan2; hanya SEGS disemak semula (had: kelajuan x putaran p90 asal <= ~90 deg/s).

SEGS: (masa_asal_mula, kelajuan_malar, zon, keterangan, label_ruang|None)
Kelajuan malar integer (1/2/3/4/5x) untuk elak judder (sumber 25 fps, tiada interpolasi).
Ramp dinamik: tempoh ramp output R = 0.55 + 0.30*|ds| s (1->2x: 0.85 s, 1->4x: 1.45 s, 1->5x: 1.75 s).
  - Nyahpecut (ke kelajuan lebih rendah): ramp BERAKHIR tepat pada sempadan -> ruang bermula pada kelajuannya.
  - Pecut: ramp BERMULA pada sempadan -> ruang tidak dipendekkan.
Bentuk ramp: smootherstep (terbitan pertama & kedua sifar di hujung = tiada sentakan)."""
import numpy as np

SRC_DUR = 295.52
FPS = 25
MAXS = 5.0

SEGS = [
    # (asal_mula, kelajuan, zon, keterangan, label)
    (0.0,   1, 'EKS',  'Eksterior: hero fasad 1x (hook + harga - zon langit luas, puncak bumbung y>=598)', None),
    (6.0,   3, 'GER',  'Eksterior: berjalan menghampiri porch (spesifikasi hartanah)', None),
    (12.0,  1, 'EKS',  'Porch: tiang hitam & siling (spesifikasi tamat, kemudian label porch)', 'PORCH'),
    (18.0,  5, 'MATI', 'Melintasi porch & naik tangga (berjalan berulang)', None),
    (31.0,  3, 'GER',  'Menghampiri pintu utama (putaran ~1 deg/s)', None),
    (36.5,  1, 'DET',  'Pintu utama: pandangan penuh panel kaligrafi', None),
    (39.5,  2, 'DET',  'Close-up panel & tangan membuka pintu', None),
    (46.0,  1, 'BIL',  'Ruang tamu: pendedahan siling cove LED', 'RUANG TAMU'),
    (50.0,  2, 'BIL',  'Ruang tamu: pan perlahan', None),
    (55.5,  1, 'BIL',  'Ruang makan (Dining Area)', 'RUANG MAKAN'),
    (58.5,  4, 'GER',  'Pan & laluan ke bilik utama (putaran <=10 deg/s)', None),
    (68.0,  2, 'GER',  'Nyahpecut ke pintu bilik utama', None),
    (70.5,  1, 'GER',  'Laluan pintu rapat bilik utama (kekal 1x)', None),
    (74.2,  1, 'BIL',  'Bilik tidur utama: pendedahan, dua tingkap', 'BILIK TIDUR UTAMA'),
    (78.5,  3, 'BIL',  'Bilik tidur utama: pan ke pintu bilik air', None),
    (84.5,  2, 'DET',  'Pintu kaca bilik air & melalui bingkai pintu', None),
    (91.5,  1, 'BIL',  'Bilik air 1: pendedahan & pan sinki/pemanas air (pan pantas - kekal 1x)', 'BILIK AIR 1'),
    (101.5, 3, 'GER',  'Keluar bilik air 1, dinding kosong, buka pintu', None),
    (110.5, 5, 'MATI', 'Koridor panjang (putaran <=10 deg/s)', None),
    (120.0, 3, 'GER',  'Hujung koridor', None),
    (122.5, 2, 'GER',  'Nyahpecut - pintu bilik tidur 2 dibuka', None),
    (127.8, 1, 'BIL',  'Bilik tidur 2: tingkap & kipas', 'BILIK TIDUR 2'),
    (131.5, 2, 'BIL',  'Bilik tidur 2: pan (putaran pantas 134-136 s)', None),
    (136.5, 3, 'GER',  'Pan dinding & ke pintu bilik air 2', None),
    (147.0, 1, 'BIL',  'Bilik air 2: jubin herringbone kelabu', 'BILIK AIR 2'),
    (151.0, 3, 'GER',  'Bilik air 2: pan & keluar ke bilik 3', None),
    (156.8, 1, 'BIL',  'Bilik tidur 3: tingkap & kipas', 'BILIK TIDUR 3'),
    (160.5, 2, 'BIL',  'Bilik tidur 3: pan & pusingan -111 deg', None),
    (168.0, 2, 'GER',  'Keluar bilik 3, pandangan ke ruang tamu & pusingan ke ruang keluarga (pan pantas 172-173 s; 2x tetap - elak naik-turun kelajuan)', None),
    (179.6, 1, 'BIL',  'Ruang keluarga (Family Area)', 'RUANG KELUARGA'),
    (182.6, 4, 'MATI', 'Koridor ke bilik tidur 4 (5x diuji: lebih perlahan kerana ramp - kekal 4x)', None),
    (189.0, 2, 'GER',  'Nyahpecut - pintu bilik tidur 4 dibuka', None),
    (192.6, 1, 'BIL',  'Bilik tidur 4: tingkap', 'BILIK TIDUR 4'),
    (196.0, 2, 'BIL',  'Bilik tidur 4: pan (putaran sehingga 42 deg/s)', None),
    (204.0, 3, 'GER',  'Keluar ke pintu bilik tidur 5', None),
    (208.6, 1, 'BIL',  'Bilik tidur 5: tingkap & kipas', 'BILIK TIDUR 5'),
    (212.6, 3, 'GER',  'Bilik tidur 5: pan keluar & pintu kaca bilik air 3', None),
    (223.2, 1, 'BIL',  'Bilik air 3: shower hujan, jubin kelabu', 'BILIK AIR 3'),
    (227.5, 3, 'BIL',  'Bilik air 3: pan', None),
    (230.0, 4, 'MATI', 'Bilik air 3: kamera berundur (putaran <=9 deg/s)', None),
    (236.0, 3, 'GER',  'Keluar bilik air 3', None),
    (239.7, 1, 'BIL',  'Dapur: pendedahan ruang & tingkap', 'RUANG DAPUR'),
    (244.0, 3, 'BIL',  'Dapur: pan kaunter konkrit & sinki (putaran <=4 deg/s)', None),
    (252.0, 4, 'GER',  'Laluan belakang (pintu belakang)', None),
    (259.8, 1, 'BIL',  'Ruang dobi', 'RUANG DOBI'),
    (264.0, 3, 'GER',  'Ke pintu stor - pintu dibuka', None),
    (269.3, 1, 'BIL',  'Stor (tin cat)', 'RUANG STOR'),
    (272.5, 2, 'GER',  'Keluar stor', None),
    (275.0, 1, 'GER',  'Whip pan 276-278 s (kekal 1x)', None),
    (278.5, 3, 'GER',  'Keluar ke ruang belakang', None),
    (280.0, 4, 'GER',  'Berjalan kembali ke ruang tamu', None),
    (284.5, 3, 'GER',  'Melalui ruang makan ke ruang tamu', None),
    (290.0, 1, 'BIL',  'Penutup: ruang tamu, siling cove, pintu utama (rizab outro)', None),
]


def ramp_len(ds):            # tempoh ramp dalam masa OUTPUT (s)
    return 0.55 + 0.30 * abs(ds)

def _smoother(x):
    x = np.clip(x, 0, 1); return x * x * x * (x * (6 * x - 15) + 10)

def speed_of_T(T):
    starts = np.array([s[0] for s in SEGS] + [SRC_DUR]); sp = np.array([float(s[1]) for s in SEGS])
    k = np.searchsorted(starts, T, side='right') - 1
    s = sp[np.clip(k, 0, len(sp) - 1)].astype(float)
    for i in range(1, len(SEGS)):
        a, b = sp[i - 1], sp[i]
        if a == b: continue
        Tb = starts[i]
        Lo = ramp_len(b - a) * (a + b) / 2           # panjang ramp dalam masa asal
        if b < a:   # nyahpecut sebelum sempadan
            Lo = min(Lo, 0.9 * (Tb - starts[i - 1])); t0, t1 = Tb - Lo, Tb
        else:       # pecut selepas sempadan
            Lo = min(Lo, 0.9 * (starts[i + 1] - Tb)); t0, t1 = Tb, Tb + Lo
        m = (T >= t0) & (T < t1)
        # gabung dengan MIN: ramp bertindih (pecut lalu terus nyahpecut) jadi puncak licin, bukan lompatan
        s[m] = np.minimum(s[m], a + (b - a) * _smoother((T[m] - t0) / (t1 - t0)))
    return np.minimum(s, MAXS)

def frame_map(fps=FPS):
    dT = 0.0005
    T = np.arange(0, SRC_DUR, dT); s = speed_of_T(T)
    u = np.concatenate([[0], np.cumsum(dT / s[:-1])])
    n = int(np.floor(u[-1] * fps))
    uo = np.arange(n) / fps
    To = np.interp(uo, u, T); so = np.interp(uo, u, s)
    keep = To <= SRC_DUR - 1.0 / fps
    return uo[keep], To[keep], so[keep]

def out_time(Tq):
    uo, To, so = frame_map()
    return np.interp(Tq, To, uo)

if __name__ == '__main__':
    uo, To, so = frame_map()
    print(f'Durasi asal {SRC_DUR:.2f} s -> v4 {len(uo)/FPS:.2f} s ({len(uo)} bingkai)')
    print(f'kelajuan min {so.min():.2f} maks {so.max():.2f}; perubahan maks/bingkai {np.abs(np.diff(so)).max():.3f}')
    for i, (t0, sp, z, d, lab) in enumerate(SEGS):
        t1 = SEGS[i + 1][0] if i + 1 < len(SEGS) else SRC_DUR
        print(f'{t0:7.1f}-{t1:6.1f} {sp}x {z:4s} out {np.interp(t0,To,uo):6.2f}-{np.interp(t1,To,uo):6.2f}  {d}' + (f'  [{lab}]' if lab else ''))
