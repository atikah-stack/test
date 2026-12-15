#!/usr/bin/env python3
"""Pemetaan ruang + pelan masa label (berdasarkan plan2 & analisis gerakan sumber).
Output: work/overlay.json + jadual markdown ke stdout."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import importlib
PLAN = os.environ.get('PLAN', 'plan2')
plan2 = importlib.import_module(PLAN)   # nama 'plan2' dikekalkan untuk keserasian
OUTJ = 'overlay.json' if PLAN == 'plan2' else f'overlay_{PLAN}.json'
from scipy.ndimage import uniform_filter1d as uf

# Ruang: nama tepat & dimensi pelanggan; masa masuk/keluar ruang dalam rakaman ASAL (s),
# ditentukan daripada semakan bingkai 1 fps + arah kamera (yaw kumulatif), disahkan dengan pelan lantai klien
# (pelan lantai klien, salinan lokal sahaja, tidak di-commit).
ROOMS = [
    # nama, dimensi, masuk, keluar, keyakinan, bukti, label_seg_start (segmen plan2 tempat label dipaparkan)
    ('PORCH', "15′ × 11′", 12.0, 45.5, 'Tinggi – disahkan pelan', 'Porch di hadapan Living Area (pelan); bumbung bertiang hitam di hadapan pintu utama D1; label dipapar semasa porch dibingkai penuh dari luar (12–18 s)', 12.0),
    ('RUANG TAMU', "16′ × 15′", 45.5, 55.5, 'Tinggi – disahkan pelan', 'Living Area (pelan): ruang pertama selepas pintu utama D1; siling cove LED; dilihat semula pada penutup 284–295 s', 46.0),
    ('RUANG MAKAN', "15′ × 11′", 55.5, 61.5, 'Tinggi – disahkan pelan', 'Dining Area (pelan) terletak terus di belakang Living Area dalam ruang terbuka yang sama; kamera bergerak ke utara dari ruang tamu (zon kipas kedua), kemudian belok kanan ke bukaan 6′ menuju bilik utama', 55.5),
    ('BILIK TIDUR UTAMA', "17′ × 14′", 72.6, 112.5, 'Tinggi – disahkan pelan', 'Master Bedroom (pelan): dimasuki dari Dining melalui laluan sisi; 2 tingkap W1 di dinding hadapan; bilik air en-suite (Bath 1)', 74.2),
    ('BILIK AIR 1', "9′ × 6′", 89.0, 103.5, 'Tinggi – disahkan pelan', 'Bath 1 (pelan): en-suite bilik utama, pintu D4; jubin herringbone beige', 89.0),
    ('BILIK TIDUR 2', "12′ × 12′", 128.0, 140.6, 'Tinggi – disahkan pelan', 'Bedroom 2 (pelan): pintu kanan pertama di koridor dari bilik utama; kamera belok kanan masuk, kemudian belok kiri (dinding utara) ke Bath 2 — sepadan pelan', 127.8),
    ('BILIK AIR 2', "8′ × 5′", 145.5, 155.5, 'Tinggi – disahkan pelan', 'Bath 2 (pelan): bilik air berkongsi antara Bedroom 2 & 3 (dua pintu D5) — kamera masuk dari Bilik 2 dan keluar terus ke Bilik 3', 147.0),
    ('BILIK TIDUR 3', "12′ × 12′", 156.8, 172.0, 'Tinggi – disahkan pelan', 'Bedroom 3 (pelan): dimasuki terus dari Bath 2; keluar melalui pintu D3 ke Family Area dengan pandangan ke Dining/Living', 156.8),
    ('RUANG KELUARGA', "13′ × 12′", 177.5, 183.0, 'Tinggi – disahkan pelan', 'Family Area (pelan): ruang tengah antara Bilik 3, Dapur dan koridor pendek ke Bilik 4/5 & Bath 3 — sepadan dengan simpang berkipas dalam rakaman', 179.6),
    ('BILIK TIDUR 4', "12′ × 11′", 192.8, 203.5, 'Tinggi – disahkan pelan', 'Bedroom 4 (pelan): koridor pendek menghadap pintu kaca Bath 3 dengan pintu kiri & kanan (186 s); kamera masuk pintu KANAN (timur) = Bedroom 4', 192.6),
    ('BILIK TIDUR 5', "12′ × 11′", 209.0, 216.5, 'Tinggi – disahkan pelan', 'Bedroom 5 (pelan): pintu bertentangan Bilik 4 (kiri/barat), bersebelahan Bath 3', 208.6),
    ('BILIK AIR 3', "7′ × 5′", 222.5, 238.0, 'Tinggi – disahkan pelan', 'Bath 3 (pelan): di hujung koridor antara Bedroom 5 & 4, pintu kaca D4 dari Family Area', 223.2),
    ('RUANG DAPUR', "13′ × 12′", 239.5, 255.0, 'Tinggi – disahkan pelan', 'Kitchen (pelan): sebelah barat Family Area; kaunter dengan sinki & tingkap', 239.7),
    ('RUANG DOBI', "8′ × 5′", 259.5, 268.5, 'Tinggi – disahkan pelan', 'Wash (pelan): di utara dapur melalui pintu D2; jubin separas pinggang, paip & perangkap lantai', 259.8),
    ('RUANG STOR', "9′ × 6′", 268.8, 274.5, 'Tinggi – disahkan pelan', 'Store (pelan): dimasuki dari Wash melalui pintu D3; berisi tin cat', 269.3),
]

# Mula label paling awal (masa ASAL) bagi ruang yang pendedahannya terlindung bingkai pintu:
# Bilik Air 1 - kamera melalui pintu kaca sehingga ~92 s asal (64.0 s output); ruang jelas selepasnya.
MIN_START = {'BILIK AIR 1': 92.2}
# Fasa 2C (plan3): porch 12-14 s asal dirizab untuk maklumat hartanah akan datang (hook/harga/lokasi) - label porch mula 14 s.
if PLAN in ('plan3', 'plan4'): MIN_START['PORCH'] = 14.0

def main():
    uo, To, so = plan2.frame_map()
    s = np.load(os.path.join(os.path.dirname(__file__), '..', 'work', 'motion_src.npz'))
    ok = s['inl'] >= 10
    dxc = np.interp(np.arange(len(ok)), np.where(ok)[0], s['dx'][ok])   # abaikan bingkai gagal jejak (dinding kosong)
    yaw = uf(np.abs(dxc) / 1080 * 64 * 25, 13)         # deg/s asal (purata 0.5 s)
    def U(T): return float(np.interp(T, To, uo))
    starts = [x[0] for x in plan2.SEGS]
    rows = []
    for name, dim, tin, tout, conf, why, seg in ROOMS:
        seg = next(x[0] for x in plan2.SEGS if x[4] == name)   # segmen 1x berlabel ruang ini dalam pelan aktif
        # label muncul: 0.35 s selepas segmen 1x bermula, ditunda sehingga putaran kamera < 30 deg/s (maks +1.2 s)
        a = max(U(seg) + 0.35, U(MIN_START.get(name, 0)))
        for d in np.arange(0, 1.21, 0.04):
            T = np.interp(a + d, uo, To)
            if np.interp(T, s['t'], yaw) * np.interp(a + d, uo, so) < 30: a = a + d; break
        # label hilang (Fasa 2, peraturan seragam) - fade-out 0.35 s TAMAT sebelum yang terawal antara:
        #  (i) kelajuan melebihi 1.5x (0.1 s margin), (ii) putaran x kelajuan > 60 deg/s selepas 2.5 s paparan,
        #  (iii) kamera keluar ruang, (iv) had 5.0 s.
        m = (uo > a) & (so > 1.5)
        cand = {'kelajuan >1.5x': (uo[m][0] if m.any() else uo[-1]) - 0.1, 'had 5.0 s': a + 5.0, 'keluar ruang': U(tout)}
        mm = (uo > a + 2.5) & (uo < a + 5.0)
        rr = np.interp(np.interp(uo[mm], uo, To), s['t'], yaw) * so[mm]
        if (rr > 60).any(): cand['putaran'] = uo[mm][np.argmax(rr > 60)]
        note = min(cand, key=cand.get); b = cand[note]
        if b - a < 2.5: note += ' (PERIKSA: <2.5 s)'
        rows.append(dict(name=name, dim=dim, src_in=tin, src_out=tout, out_in=round(U(tin), 2), out_out=round(U(tout), 2),
                         label_in=round(a, 2), label_out=round(b, 2), dur=round(b - a, 2), conf=conf, why=why, note=note,
                         speed_at_out=round(float(np.interp(b, uo, so)), 2)))
    json.dump(rows, open(os.path.join(os.path.dirname(__file__), '..', 'work', OUTJ), 'w'), ensure_ascii=False, indent=1)
    print('| No. | Ruang | Dimensi | Masuk asal | Keluar asal | Masuk output | Keluar output | Label muncul | Label hilang | Tempoh | Penentu tamat | Keyakinan |')
    print('|---|---|---|---|---|---|---|---|---|---|---|---|')
    for i, r in enumerate(rows, 1):
        print(f"| {i:02d} | {r['name']} | {r['dim']} | {r['src_in']:.1f} | {r['src_out']:.1f} | {r['out_in']:.1f} | {r['out_out']:.1f} | "
              f"{r['label_in']:.2f} | {r['label_out']:.2f} | {r['dur']:.2f} s | {r['note']} | {r['conf']} |")

if __name__ == '__main__':
    main()
