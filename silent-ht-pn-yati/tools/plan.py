import numpy as np, json, sys
m = np.load("/tmp/claude-0/s/472480194831/scratchpad/yati/motion.npy"); FPS = 120.0
d, dx, dy, rad, sh = m.T
# (master a, master b, master speed, kind, scene, issue, reason)
SEG = [
 (3.0, 6.0, 0.75, "hook", "Hook: fasad English Style dari laman", "Master 2x: jalan di laman terlalu laju untuk hook 4 s", "Fasad simetri di tengah bingkai, langit bersih untuk teks; 3.0 s master = 4.0 s"),
 (6.0, 11.2, 1.0, "walk", "Jalan ke porch (laman batu kerikil)", "Kelajuan master 2x sesuai untuk jalan lurus", "Kekal 1.0x: overlay info hartanah perlu ~5 s untuk dibaca"),
 (11.2, 16.0, 0.6, "room", "PORCH", "2x terlalu laju: kipas, tiang, pintu utama lalu dalam 4.8 s", "Showcase porch; gerak ke depan perlahan"),
 (16.0, 17.2, 0.75, "detail", "Pintu utama (kaligrafi)", "Butiran pintu hilang pada 2x", "Detail pintu, ramp keluar dari porch"),
 (17.2, 18.2, 1.5, "door", "Melalui pintu utama", "Kamera terlalu dekat pintu, tangan dalam bingkai", "Lalu cepat; tiada nilai seni bina"),
 (18.2, 22.4, 0.5, "room", "RUANG TAMU", "Siling cove + candelier hanya ~4 s pada 2x; masuk dengan putaran laju (1.26 lebar/s)", "Showcase utama 1.0x asal; perlahan sebelum putaran masuk"),
 (22.4, 25.7, 0.6, "room", "RUANG KELUARGA", "Pan ke kanan agak laju", "Showcase; kelajuan malar semasa pan"),
 (25.7, 27.2, 1.5, "door", "Pintu bilik utama", "Close-up pintu, kabur", "Transisi"),
 (27.2, 33.0, 0.6, "room", "BILIK TIDUR UTAMA", "Pan laju di 30 s (kipas kabur)", "Showcase; kelajuan malar melalui putaran"),
 (33.0, 35.1, 1.25, "door", "Pintu bilik air (aluminium hitam)", "Pintu sangat dekat", "Transisi"),
 (35.1, 38.0, 0.6, "room", "BILIK AIR 1", "Terlalu singkat pada 2x", "Showcase jubin chevron, sinki, tandas"),
 (38.0, 39.0, 0.75, "turn", "Pusing keluar bilik air", "Putaran laju (sehingga 1.18 lebar bingkai/s pada master)", "Kelajuan malar 0.75x semasa putaran; ramp selepasnya"),
 (39.0, 43.0, 1.5, "walk", "Keluar bilik utama ke ruang keluarga", "Ruang keluarga sudah ditunjuk", "Percepat"),
 (43.0, 45.4, 0.6, "room", "RUANG MAKAN", "Imbangan putih berubah kekuningan", "Showcase tingkap & langsir; grade WB"),
 (45.4, 48.4, 2.0, "walk", "Koridor ke bilik tidur", "Jalan lurus koridor", "Percepat (4x asal), tiada putaran"),
 (48.4, 50.5, 0.6, "room", "BILIK TIDUR 4", "Terlalu singkat pada 2x", "Showcase"),
 (50.5, 51.3, 1.0, "turn", "Pusing keluar bilik 4", "Putaran 0.86 lebar/s", "Malar 1.0x semasa putaran"),
 (51.3, 53.3, 1.5, "door", "Koridor & buka pintu bilik 3", "Tangan pada tombol pintu", "Transisi"),
 (53.3, 56.0, 0.6, "room", "BILIK TIDUR 3", "Terlalu singkat pada 2x", "Showcase"),
 (56.0, 56.8, 1.0, "turn", "Pusing keluar bilik 3", "Putaran 0.9 lebar/s", "Malar 1.0x semasa putaran"),
 (56.8, 58.2, 2.0, "door", "Pintu bilik air 2", "Pantulan jurukamera pada pintu kaca hitam 57.4-58.2 s", "Lalu cepat (4x) untuk kurangkan pantulan"),
 (58.2, 61.0, 0.6, "room", "BILIK AIR 2", "Terlalu singkat pada 2x", "Showcase jubin segitiga"),
 (61.0, 63.5, 1.5, "door", "Keluar & pintu bilik 2", "Close-up pintu", "Transisi"),
 (63.5, 66.4, 0.6, "room", "BILIK TIDUR 2", "Terlalu singkat pada 2x", "Showcase"),
 (66.4, 68.9, 1.0, "turn", "Keluar ke ruang makan, masuk dapur", "Putaran berterusan sehingga 0.91 lebar/s", "Malar 1.0x (2x asal) melalui putaran"),
 (68.9, 72.0, 0.6, "room", "RUANG DAPUR", "Kabinet L & peti sejuk lalu cepat", "Showcase"),
 (72.0, 74.4, 0.75, "room", "RUANG DOBI", "Ruang kecil 5x5", "Showcase singkat"),
 (74.4, 76.0, 1.5, "door", "Pintu bilik air 3", "Pintu sangat dekat", "Transisi"),
 (76.0, 78.3, 0.6, "room", "BILIK AIR 3", "Terlalu singkat pada 2x", "Showcase jubin geometri hitam-putih"),
 (78.3, 79.9, 0.75, "turn", "Pusing keluar bilik air 3", "Putaran laju sehingga 1.23 lebar/s", "Malar 0.75x semasa putaran"),
 (79.9, 81.5, 1.5, "walk", "Lalu dapur (lampu loket)", "Ruang sudah ditunjuk; pan perlahan", "Percepat"),
 (81.5, 84.4, 2.0, "walk", "Ruang makan ke ruang tamu", "Jalan lurus, ruang sudah ditunjuk", "Percepat 4x asal; tiada putaran"),
 (84.4, 86.5, 0.5, "end", "PENUTUP: ruang tamu (candelier)", "Kamera berakhir ke langsir (close-up) 86.6-87.9", "Akhiri pada candelier; abaikan close-up langsir"),
]
def vmaster(t):
    # speed at master time t with smoothstep transitions over 0.35 s master around each boundary
    for i,(a,b,v,*_) in enumerate(SEG):
        if a <= t < b: break
    else: return SEG[-1][2]
    w = 0.175
    if i > 0 and t < a + w:
        v0 = SEG[i-1][2]; u = (t - (a - w)) / (2 * w); s = u*u*(3-2*u); return v0 + (v - v0) * s
    if i < len(SEG)-1 and t > b - w:
        v1 = SEG[i+1][2]; u = (t - (b - w)) / (2 * w); s = u*u*(3-2*u); return v + (v1 - v) * s
    return v
ts = np.arange(SEG[0][0], SEG[-1][1], 1/FPS); vs = np.array([vmaster(t) for t in ts]); out = np.cumsum(1/FPS / vs)
total = out[-1]
rows = []
for a,b,v,k,scene,iss,why in SEG:
    i0, i1 = int(a*FPS), int(b*FPS)
    o0 = float(np.interp(a, ts, out - (1/FPS)/vs)); o1 = float(np.interp(b, ts, out))
    pan = float(np.percentile(np.abs(dx[i0:i1]), 90)) * FPS / 180 * v   # frame widths per second of OUTPUT, 90th pct
    rows.append(dict(a=a,b=b,v=v,eff=v*2,kind=k,scene=scene,issue=iss,why=why,o0=round(o0,2),o1=round(o1,2),dur=round(o1-o0,2),pan=round(pan,2)))
json.dump(dict(total=round(total,2), rows=rows, curve=[[round(float(o),3), round(float(v),3)] for o,v in zip(out[::6], vs[::6])]), open("/tmp/claude-0/s/472480194831/scratchpad/yati/plan.json","w"))
print("TOTAL output s", round(total,2), "(+ fade); master used", SEG[0][0], "-", SEG[-1][1])
for r in rows: print(f"{r['a']:5.1f}-{r['b']:5.1f} {r['v']:4.2f}x eff {r['eff']:3.1f}x  out {r['o0']:6.2f}-{r['o1']:6.2f} ({r['dur']:4.2f}s) pan90 {r['pan']:4.2f}  {r['scene']}")
LAB = [("PORCH","18’ × 14’",11.6,15.8,"low"),("RUANG TAMU","14’ × 14’",18.9,22.2,"low"),("RUANG KELUARGA","16’ × 10’",22.8,25.4,"low"),
 ("BILIK TIDUR UTAMA","14’ × 14’",27.6,32.8,"low"),("BILIK AIR 1","8’ × 6’",35.3,37.8,"up"),("RUANG MAKAN","17’ × 11’",43.3,45.2,"low"),
 ("BILIK TIDUR 4","11’ × 12’",48.6,50.4,"low"),("BILIK TIDUR 3","11’ × 12’",53.5,55.9,"mid"),("BILIK AIR 2","5’ × 7’",58.6,60.9,"up"),
 ("BILIK TIDUR 2","11’ × 12’",63.8,66.3,"mid"),("RUANG DAPUR","14’ × 12’",69.2,71.9,"low"),("RUANG DOBI","5’ × 5’",72.4,74.3,"low"),("BILIK AIR 3","7’ × 5’",76.1,78.2,"up")]
mo = lambda t: float(np.interp(t, ts, out))
labs = [dict(name=n, dims=dm, a=a, b=b, pos=p, o0=round(mo(a),2), o1=round(mo(b),2), dur=round(mo(b)-mo(a),2)) for n,dm,a,b,p in LAB]
J = json.load(open("/tmp/claude-0/s/472480194831/scratchpad/yati/plan.json")); J["labels"] = labs
J["marks"] = {k: round(mo(v),2) for k,v in {"info_in":6.3,"info_out":11.0,"end_fade":85.9}.items()}
json.dump(J, open("/tmp/claude-0/s/472480194831/scratchpad/yati/plan.json","w"))
for l in labs: print(f"{l['name']:18} {l['dims']:10} master {l['a']:5.1f}-{l['b']:5.1f}  out {l['o0']:6.2f}-{l['o1']:6.2f}  ({l['dur']:.1f}s) {l['pos']}")
print(J["marks"])
