#!/usr/bin/env python3
"""Pemetaan ruang + pelan masa label (berdasarkan plan2 & analisis gerakan sumber).
Output: work/overlay.json + jadual markdown ke stdout."""
import sys, os, json, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
import plan2
from scipy.ndimage import uniform_filter1d as uf

# Ruang: nama tepat & dimensi pelanggan; masa masuk/keluar ruang dalam rakaman ASAL (s),
# ditentukan daripada semakan bingkai 1 fps + arah kamera (yaw kumulatif).
ROOMS = [
    # nama, dimensi, masuk, keluar, keyakinan, bukti, label_seg_start (segmen plan2 tempat label dipaparkan)
    ('PORCH', "15′ × 11′", 19.5, 45.5, 'Tinggi', 'Bumbung porch bertiang hitam di hadapan pintu utama; label dipapar semasa porch dibingkai penuh dari luar (12–18 s)', 12.0),
    ('RUANG TAMU', "16′ × 15′", 45.5, 55.5, 'Tinggi', 'Ruang pertama selepas pintu utama; siling cove LED; dilihat semula pada penutup 284–295 s', 46.0),
    ('RUANG MAKAN', "15′ × 11′", 55.5, 61.5, 'Rendah – PERLU PENGESAHAN', 'Zon terbuka bersebelahan ruang tamu, siling rata tanpa cove, kipas berasingan. Calon lain: ruang berkaunter rendah di sebelah dapur (277–283 s)', 55.5),
    ('BILIK TIDUR UTAMA', "17′ × 14′", 72.6, 112.5, 'Tinggi', 'Bilik pertama, paling luas (2 tingkap), satu-satunya bilik dengan bilik air en-suite', 74.2),
    ('BILIK AIR 1', "9′ × 6′", 89.5, 103.5, 'Tinggi', 'Bilik air en-suite dalam bilik utama; jubin herringbone beige (unik); paling besar daripada tiga', 89.0),
    ('BILIK TIDUR 2', "12′ × 12′", 128.0, 140.6, 'Sederhana', 'Bilik tidur ke-2 dalam urutan kamera; penomboran 2–5 mengikut urutan lawatan, bukan pelan', 127.8),
    ('BILIK AIR 2', "8′ × 5′", 145.5, 155.5, 'Sederhana', 'Bilik air bersama di koridor (pintu kaca); nombor 2 vs 3 (8′×5′ vs 7′×5′) tidak dapat disahkan dari rakaman', 147.0),
    ('BILIK TIDUR 3', "12′ × 12′", 156.8, 172.0, 'Sederhana', 'Bilik berbeza daripada Bilik 2: dimasuki pada arah ~150–165° (Bilik 2 pada ~300°), bertentangan bilik air 2', 156.8),
    ('RUANG KELUARGA', "13′ × 12′", 177.5, 183.0, 'Rendah – PERLU PENGESAHAN', 'Ruang tengah berkipas di simpang koridor bilik, bersebelahan ruang tamu. Ruang ini dilalui sekejap sahaja', 179.6),
    ('BILIK TIDUR 4', "12′ × 11′", 192.8, 203.5, 'Sederhana', 'Bilik tidur ke-4 dalam urutan kamera', 192.6),
    ('BILIK TIDUR 5', "12′ × 11′", 209.0, 216.5, 'Sederhana', 'Bilik tidur ke-5; bersebelahan pintu kaca bilik air 3', 208.6),
    ('BILIK AIR 3', "7′ × 5′", 222.5, 238.0, 'Sederhana', 'Bilik air bersama (shower hujan, jubin kelabu); nombor bergantung pada pengesahan Bilik Air 2', 223.2),
    ('RUANG DAPUR', "13′ × 12′", 239.5, 255.0, 'Tinggi', 'Kaunter konkrit dengan 2 sinki, kipas ekzos, tingkap', 239.7),
    ('RUANG DOBI', "8′ × 5′", 259.5, 268.5, 'Sederhana', 'Ruang basah selepas pintu belakang: jubin separas pinggang, paip & perangkap lantai (tiada mesin basuh)', 259.8),
    ('RUANG STOR', "9′ × 6′", 268.8, 274.5, 'Tinggi', 'Bilik kecil berisi tin cat, dimasuki dari ruang dobi', 269.3),
]

def main():
    uo, To, so = plan2.frame_map()
    s = np.load(os.path.join(os.path.dirname(__file__), '..', 'work', 'motion_src.npz'))
    yaw = uf(np.abs(s['dx']) / 1080 * 64 * 25, 13)         # deg/s asal (purata 0.5 s)
    def U(T): return float(np.interp(T, To, uo))
    starts = [x[0] for x in plan2.SEGS]
    rows = []
    for name, dim, tin, tout, conf, why, seg in ROOMS:
        k = starts.index(seg)
        # label muncul: 0.35 s selepas segmen 1x bermula, ditunda sehingga putaran kamera < 30 deg/s (maks +1.2 s)
        a = U(seg) + 0.35
        for d in np.arange(0, 1.21, 0.04):
            T = np.interp(a + d, uo, To)
            if np.interp(T, s['t'], yaw) * np.interp(a + d, uo, so) < 30: a = a + d; break
        # label hilang: fade-out (0.35 s) tamat sebelum kelajuan > 1.25x
        m = (uo > a) & (so > 1.25)
        b_fast = uo[m][0] if m.any() else uo[-1]
        b = b_fast - 0.4
        note = ''
        if b - a > 5.0:
            b = a + 5.0; note = 'Dihadkan 5.0 s'
        if b - a < 2.5:
            b = a + 2.6; note = 'Dilanjut ke 2.6 s (bahagian dalam bilik pada ≤2x)'
        rows.append(dict(name=name, dim=dim, src_in=tin, src_out=tout, out_in=round(U(tin), 2), out_out=round(U(tout), 2),
                         label_in=round(a, 2), label_out=round(b, 2), dur=round(b - a, 2), conf=conf, why=why, note=note,
                         speed_at_out=round(float(np.interp(b, uo, so)), 2)))
    json.dump(rows, open(os.path.join(os.path.dirname(__file__), '..', 'work', 'overlay.json'), 'w'), ensure_ascii=False, indent=1)
    print('| No. | Ruang | Dimensi | Masuk asal | Keluar asal | Masuk output | Keluar output | Label muncul | Label hilang | Tempoh | Keyakinan |')
    print('|---|---|---|---|---|---|---|---|---|---|---|')
    for i, r in enumerate(rows, 1):
        print(f"| {i:02d} | {r['name']} | {r['dim']} | {r['src_in']:.1f} | {r['src_out']:.1f} | {r['out_in']:.1f} | {r['out_out']:.1f} | "
              f"{r['label_in']:.2f} | {r['label_out']:.2f} | {r['dur']:.1f} s | {r['conf']} |" + (f" {r['note']}" if r['note'] else ''))

if __name__ == '__main__':
    main()
