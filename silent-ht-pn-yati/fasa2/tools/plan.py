"""Pn. Yati silent house tour — Fasa 2 speed plan (master seconds -> output seconds). Native frames only, PTS based."""
import numpy as np, json
S = "/tmp/claude-0/s/472480194831/scratchpad"
FPS_OUT = 30
# (master a, master b, master speed, kind, scene, issue, reason). Effective speed vs original footage = 2 x master speed.
SEG = [
 (3.0, 6.0, 0.75, "hook", "Hook: fasad English Style dari laman", "Master 2x: laman terlalu laju untuk hook 4 s", "Fasad simetri, langit untuk teks; 3.0 s master = 4.0 s"),
 (6.0, 11.2, 0.9, "walk", "Jalan ke porch (laman batu kerikil)", "Gerak lurus, tiada pan", "0.9x: info hartanah ~4 s untuk dibaca (Fasa 1: 1.0x)"),
 (11.2, 16.0, 0.75, "room", "PORCH", "2x terlalu laju: kipas, tiang, pintu utama", "Fasa 2: 0.6x -> 0.75x supaya tidak terlalu panjang (tiada pan)"),
 (16.0, 17.2, 0.75, "detail", "Pintu utama (kaligrafi)", "Butiran pintu hilang pada 2x", "Kelajuan sama dengan porch, tiada ramp"),
 (17.2, 18.2, 1.5, "door", "Melalui pintu utama", "Kamera terlalu dekat pintu, tangan dalam bingkai", "Lalu cepat; tiada nilai seni bina"),
 (18.2, 22.4, 0.65, "room", "RUANG TAMU", "Siling cove + candelier ~4 s pada 2x; masuk dengan putaran 1.38 lebar/s", "Fasa 2: 0.5x -> 0.65x; pan masuk kekal <= 0.9 lebar/s"),
 (22.4, 25.7, 0.6, "room", "RUANG KELUARGA", "Pan ke kanan agak laju", "Showcase; kelajuan malar semasa pan"),
 (25.7, 27.2, 1.5, "door", "Pintu bilik utama", "Close-up pintu, kabur", "Transisi"),
 (27.2, 33.0, 0.75, "room", "BILIK TIDUR UTAMA", "Pan laju 29.7-31.2 s (sehingga 1.23 lebar/s)", "Fasa 2: 0.6x -> 0.75x; malar melalui pan (0.92 lebar/s)"),
 (33.0, 35.1, 1.25, "door", "Pintu bilik air (aluminium hitam)", "Pintu sangat dekat", "Transisi"),
 (35.1, 38.0, 0.6, "room", "BILIK AIR 1", "Terlalu singkat pada 2x", "Showcase jubin chevron, sinki, tandas"),
 (38.0, 39.0, 0.75, "turn", "Pusing keluar bilik air", "Putaran laju (1.18 lebar/s pada master)", "Malar 0.75x semasa putaran"),
 (39.0, 43.0, 1.5, "walk", "Keluar bilik utama ke ruang keluarga", "Ruang keluarga sudah ditunjuk", "Percepat"),
 (43.0, 45.4, 0.6, "room", "RUANG MAKAN", "Imbangan putih berubah kekuningan", "Showcase tingkap & langsir; pembetulan WB"),
 (45.4, 48.4, 2.0, "walk", "Koridor ke bilik tidur", "Jalan lurus koridor", "Percepat (4x asal), tiada putaran"),
 (48.4, 50.5, 0.6, "room", "BILIK TIDUR 4", "Terlalu singkat pada 2x", "Showcase"),
 (50.5, 51.3, 1.0, "turn", "Pusing keluar bilik 4", "Putaran 0.86 lebar/s", "Malar 1.0x semasa putaran"),
 (51.3, 53.3, 1.5, "door", "Koridor & buka pintu bilik 3", "Tangan pada tombol pintu", "Transisi"),
 (53.3, 56.0, 0.6, "room", "BILIK TIDUR 3", "Terlalu singkat pada 2x", "Showcase"),
 (56.0, 56.8, 1.0, "turn", "Pusing keluar bilik 3", "Putaran 0.9 lebar/s", "Malar 1.0x semasa putaran"),
 (56.8, 58.2, 2.0, "door", "Pintu bilik air 2", "Pantulan jurukamera pada pintu kaca hitam 56.9-58.1 s", "Had 4x asal: pantulan hanya ~0.6 s"),
 (58.2, 61.0, 0.6, "room", "BILIK AIR 2", "Terlalu singkat pada 2x", "Showcase jubin segitiga"),
 (61.0, 63.5, 1.5, "door", "Keluar & pintu bilik 2", "Close-up pintu", "Transisi"),
 (63.5, 66.4, 0.6, "room", "BILIK TIDUR 2", "Terlalu singkat pada 2x", "Showcase"),
 (66.4, 68.9, 1.0, "turn", "Keluar ke ruang makan, masuk dapur", "Putaran berterusan sehingga 0.91 lebar/s", "Malar 1.0x melalui putaran"),
 (68.9, 72.0, 0.6, "room", "RUANG DAPUR", "Kabinet L & peti sejuk lalu cepat", "Showcase"),
 (72.0, 74.4, 0.75, "room", "RUANG DOBI", "Ruang kecil 5x5", "Showcase singkat"),
 (74.4, 76.0, 1.5, "door", "Pintu bilik air 3", "Pintu sangat dekat", "Transisi"),
 (76.0, 78.3, 0.6, "room", "BILIK AIR 3", "Terlalu singkat pada 2x", "Showcase jubin geometri hitam-putih"),
 (78.3, 79.9, 0.75, "turn", "Pusing keluar bilik air 3", "Putaran laju sehingga 1.23 lebar/s", "Malar 0.75x semasa putaran"),
 (79.9, 81.5, 1.5, "walk", "Lalu dapur (lampu loket)", "Ruang sudah ditunjuk", "Percepat"),
 (81.5, 84.4, 2.0, "walk", "Ruang makan ke ruang tamu", "Jalan lurus, ruang sudah ditunjuk", "Percepat 4x asal; tiada putaran"),
 (84.4, 86.5, 0.5, "end", "PENUTUP: candelier ruang tamu", "Close-up langsir 86.6-87.9 s", "Push-in halus 1.00 -> 1.03, fade 1.0 s; close-up langsir dibuang"),
]
# Speed transitions: one smoothstep per boundary. Width grows with the size of the change (0.35 s master for small steps,
# up to 1.2 s for 2.0x <-> 0.6x) and ~70 % of it sits inside the faster segment, so rooms keep their showcase speed.
def _bounds():
    B = []
    for i in range(len(SEG) - 1):
        a0, b0, v0 = SEG[i][:3]; a1, b1, v1 = SEG[i + 1][:3]
        wt = min(1.2, max(0.35, 0.35 + 0.6 * abs(v1 - v0)))
        fast_left = v0 > v1
        l = wt * (0.7 if fast_left else 0.3); r = wt - l
        l = min(l, 0.45 * (b0 - a0)); r = min(r, 0.45 * (b1 - a1))
        B.append((b0, l, r, v0, v1))
    return B
BOUNDS = _bounds()
def vmaster(t):
    for (x, l, r, v0, v1) in BOUNDS:
        if x - l <= t <= x + r:
            u = (t - (x - l)) / (l + r); s = u * u * (3 - 2 * u); return v0 + (v1 - v0) * s
    for (a, b, v, *_) in SEG:
        if a <= t < b: return v
    return SEG[-1][2] if t >= SEG[-1][1] else SEG[0][2]
DT = 1 / 2400.0
MS = np.arange(SEG[0][0], SEG[-1][1] + DT / 2, DT)
VS = np.array([vmaster(t) for t in MS])
OUT = np.concatenate([[0.0], np.cumsum(DT / ((VS[1:] + VS[:-1]) / 2))])
TOTAL = float(OUT[-1])
def o_of_m(m): return float(np.interp(m, MS, OUT))
def m_of_o(t): return float(np.interp(t, OUT, MS))
def v_of_o(t): return vmaster(m_of_o(t))

# Room labels: master window where the room is revealed and stable (name + dimensions only). pos = y (frame px) of label top.
LAB = [("PORCH", "18’ × 14’", 11.6, 15.8, 1290), ("RUANG TAMU", "14’ × 14’", 18.9, 22.2, 1290), ("RUANG KELUARGA", "16’ × 10’", 22.8, 25.4, 1290),
 ("BILIK TIDUR UTAMA", "14’ × 14’", 27.6, 32.8, 1290), ("BILIK AIR 1", "8’ × 6’", 35.3, 37.8, 330), ("RUANG MAKAN", "17’ × 11’", 43.3, 45.2, 1290),
 ("BILIK TIDUR 4", "11’ × 12’", 48.6, 50.4, 380), ("BILIK TIDUR 3", "11’ × 12’", 53.5, 55.9, 380), ("BILIK AIR 2", "5’ × 7’", 58.6, 60.9, 330),
 ("BILIK TIDUR 2", "11’ × 12’", 63.8, 66.3, 350), ("RUANG DAPUR", "14’ × 12’", 69.2, 71.9, 1290), ("RUANG DOBI", "5’ × 5’", 72.4, 74.3, 1290),
 ("BILIK AIR 3", "7’ × 5’", 76.1, 78.2, 330)]
INFO_M = (6.15, 9.85)    # property info overlay (master s)
HOOK_O = (0.0, 4.0)      # hook (output s)
END_PUSH = (84.4, 86.5, 1.00, 1.03)
FADE_OUT = 1.0           # output seconds
REFL = (56.8, 58.2)      # camera-operator reflection (master)

# White-balance correction windows (master a, b, gain R, gain B), feathered over 0.4 s master. Neutral rooms are untouched.
WB_WIN = [(18.3, 22.4, 0.93, 1.14, 1.00),   # ruang tamu: ceiling 1.085/0.845 -> ~1.03/0.93 (cove LED warmth kept on walls)
          (43.0, 45.6, 0.91, 1.22, 1.07),   # ruang makan: AWB + auto-exposure shift (walls 1.30/0.52 vs 1.07/0.82 elsewhere, 15% darker)
          (67.0, 68.8, 0.95, 1.09, 1.00),   # same dining space on the way to the kitchen
          (84.4, 86.6, 0.985, 1.02, 1.00),  # penutup: chandelier view
          (85.9, 86.6, 0.97, 1.05, 1.00)]   # penutup: warmer drift in the last 0.7 s as the camera nears the curtains
WB_FEATHER = 0.4
def wb_gain(m):
    r = b = e = 1.0
    for a, z, gr, gb, ex in WB_WIN:
        if a - WB_FEATHER < m < z + WB_FEATHER:
            u = min(1, (m - (a - WB_FEATHER)) / WB_FEATHER, ((z + WB_FEATHER) - m) / WB_FEATHER); u = max(0, u); s = u * u * (3 - 2 * u)
            r *= 1 + (gr - 1) * s; b *= 1 + (gb - 1) * s; e *= 1 + (ex - 1) * s
    return r * e, b * e, e

def table():
    rows = []
    mo = np.load(S + "/yati/motion.npy"); dx = mo[:, 1]
    for a, b, v, k, scene, iss, why in SEG:
        i0, i1 = int(a * 120), int(b * 120)
        pan = float(np.percentile(np.abs(dx[i0:i1]), 90)) * 120 / 180 * v
        rows.append(dict(a=a, b=b, v=v, eff=round(v * 2, 2), kind=k, scene=scene, issue=iss, why=why, o0=round(o_of_m(a), 2), o1=round(o_of_m(b), 2),
                         dur=round(o_of_m(b) - o_of_m(a), 2), pan=round(pan, 2), fpo=round(4 * v, 2)))
    labs = [dict(name=n, dims=d, a=a, b=b, y=y, o0=round(o_of_m(a), 2), o1=round(o_of_m(b), 2), dur=round(o_of_m(b) - o_of_m(a), 2)) for n, d, a, b, y in LAB]
    return rows, labs

if __name__ == "__main__":
    rows, labs = table()
    print("TOTAL output", round(TOTAL, 2), "s")
    for r in rows: print(f"{r['a']:5.1f}-{r['b']:5.1f} {r['v']:4.2f}x eff {r['eff']:3.1f}x out {r['o0']:6.2f}-{r['o1']:6.2f} ({r['dur']:4.2f}s) pan {r['pan']:.2f} {r['scene']}")
    for l in labs: print(f"{l['name']:18} out {l['o0']:6.2f}-{l['o1']:6.2f} ({l['dur']:.1f}s)")
    print("info out", round(o_of_m(INFO_M[0]), 2), round(o_of_m(INFO_M[1]), 2))
    curve = [[round(float(o), 3), round(float(v), 3)] for o, v in zip(OUT[::240], VS[::240])]
    json.dump(dict(total=round(TOTAL, 2), rows=rows, labels=labs, curve=curve, info=[round(o_of_m(x), 2) for x in INFO_M]), open(S + "/yati/plan2.json", "w"), ensure_ascii=False)
