"""EDL for HT_Syakirin_V2. Main-video times are converted to the raw (natural-speed) timeline:
raw = t for t < 25.6, raw = 1.5*t - 12.8 after (main plays the tour at 1.5x with every frame kept).
Speeds below are relative to natural speed: dialogue/rooms/doors 1x, walks 1.5-2x, stable corridors <= 3x."""

FPS = 30
RAMP_OUT = 0.35          # eased speed change per side, output seconds (brief 0.25-0.45 s)

# External inserts: file, src_in, speed (25 fps drone at 1.2x = one drone frame per output frame, no interpolation)
EXT = {
 'A': ('assets/src/A_IMG_3747.mov', 'phone'),
 'B': ('assets/src/B_IMG_3733.mov', 'phone'),
 'C': ('assets/src/C_DJI_0375.mov', 'drone'),
 'D': ('assets/src/D_DJI_0378.mov', 'drone'),
}

# (id, purpose, [(src_in, src_out, speed)], ext_key or None)
CLIPS = [
 ('intro_a', 'Hook + pantun + sapaan: satu shot luas, Aisyah berjalan 1x', [(0.05, 14.30, 1.0)], None),
 ('ins_A',   'Klip A: puncak bumbung (pada "moden tradisional")',        [(2.00, 3.20, 1.0)], 'A'),
 ('ins_C',   'Drone C: penjuru rumah, bumbung & tiang',                  [(1.40, 2.96, 1.2)], 'C'),
 ('intro_b', 'Aisyah: keluasan, bilik, ajakan',                          [(16.80, 25.85, 1.0)], None),
 ('price',   'Drone D: fasad & pintu utama (harga)',                     [(15.50, 18.86, 1.2)], 'D'),
 ('gesture', 'Aisyah buka tangan, tunjuk tangga & pintu kaca',           [(29.00, 33.60, 1.0)], None),
 ('ins_B',   'Klip B: pintu kaca berbingkai gelap (veranda)',            [(0.90, 2.30, 1.0)], 'B'),
 ('veranda', 'Veranda hadapan (pandangan luas pintu kaca)',              [(35.00, 38.80, 1.0), (38.80, 39.60, 1.5)], None),
 ('main',    'Entrance -> ruang tamu -> makan -> keluarga -> dapur -> dobi -> stor', [
     (42.80, 46.60, 2.0),   # jalan ke tangga entrance
     (46.60, 53.30, 1.0),   # kanopi + pintu D1 dibuka (kelajuan semula jadi)
     (53.30, 54.30, 1.2),   # melangkah masuk
     (54.30, 57.60, 2.0),   # bingkai pintu + lonjakan cahaya (gain diratakan)
     (57.60, 59.60, 1.5),   # pan ke ruang tamu
     (59.60, 70.60, 1.0),   # ruang tamu: gerak tangan, pintu kaca, siling + kipas
     (70.60, 76.10, 1.0),   # ruang makan: lampu gantung
     (76.10, 77.60, 1.5),   # pan ke ruang keluarga
     (77.60, 82.60, 1.0),   # ruang keluarga
     (82.60, 85.10, 2.0),   # jalan ke dapur
     (85.10, 94.40, 1.0),   # dapur: kaunter L, lampu, jubin corak
     (94.40, 100.40, 1.0),  # ruang dobi + buka pintu D5
     (100.40, 102.40, 1.5), # masuk stor
     (102.40, 107.10, 1.0), # stor
 ], None),
 ('hall',    'Ruang keluarga -> bilik utama -> bilik air 1 -> bilik 2', [
     (109.60, 112.60, 2.0), (112.60, 115.60, 3.0), (115.60, 119.10, 1.0),
     (119.10, 120.90, 1.5), (120.90, 126.60, 1.0), (126.60, 130.10, 1.5),
     (130.10, 140.60, 1.0), (140.60, 144.10, 2.0), (144.10, 146.90, 3.0),
     (146.90, 148.60, 1.5), (148.60, 154.40, 1.0),
 ], None),
 ('ba2',     'Bilik air 2 (pintu dalam bilik 2)',                         [(156.60, 167.60, 1.0)], None),
 ('b3',      'Laluan -> bilik tidur 3',                                   [(173.10, 176.10, 3.0), (176.10, 178.10, 1.5), (178.10, 183.60, 1.0), (183.60, 185.00, 2.0)], None),
 ('ba3',     'Bilik air 3 dari laluan bersama (disusun semula: baris 14)', [(199.10, 201.60, 1.5), (201.60, 209.10, 1.0)], None),
 ('b4',      'Bilik tidur 4 (disusun semula: baris 15)',                  [(185.40, 187.60, 1.0), (187.60, 190.10, 1.5), (190.10, 195.60, 1.0), (195.60, 196.40, 2.0)], None),
 ('end',     'Kembali ke ruang utama, lambaian, akhir menghadap pintu kaca', [(211.60, 215.20, 2.0), (215.20, 220.40, 1.0), (220.40, 222.80, 1.5), (222.80, 223.50, 1.0)], None),
]

LABELS = [
 (1, 'Veranda', '15′ × 5′', 'veranda', 35.60, 2.6),
 (2, 'Entrance', '11′ × 5′', 'main', 49.70, 2.6),
 (3, 'Ruang Tamu', '16′ × 15′', 'main', 60.00, 2.8),
 (4, 'Ruang Makan', '12′ × 15′', 'main', 73.20, 2.6),
 (5, 'Ruang Keluarga', '18′ × 11′', 'main', 78.00, 2.8),
 (6, 'Dapur', '15′ × 14′', 'main', 85.80, 2.8),
 (7, 'Ruang Dobi', '5′ × 6′', 'main', 94.80, 2.6),
 (8, 'Stor', '10′ × 6′', 'main', 102.60, 2.6),
 (9, 'Bilik Tidur Utama', '20′ × 17′', 'hall', 121.20, 3.5),
 (10, 'Bilik Air 1', '8′ × 6′', 'hall', 133.40, 2.8),
 (11, 'Bilik Tidur 2', '12′ × 11′', 'hall', 149.00, 2.8),
 (12, 'Bilik Air 2', '6′ × 5′', 'ba2', 162.00, 2.8),
 (13, 'Bilik Tidur 3', '12′ × 12′', 'b3', 178.50, 2.8),
 (14, 'Bilik Air 3', '8′ × 5′', 'ba3', 201.90, 2.8),
 (15, 'Bilik Tidur 4', '11′ × 14′', 'b4', 190.40, 2.8),
]

# Subtitles start after the hook (brief: no subtitles before frame 120). Raw times.
SUBS = [
 (4.58, 6.85, 'Usahlah segan, marilah bersama,'),
 (6.90, 9.75, 'kita meninjau segenap ruangnya.'),
 (9.98, 11.75, 'Tuan-tuan, di belakang Aisyah ketika ini,'),
 (12.15, 14.15, 'tersergam indah banglo yang berkonsepkan'),
 (14.25, 15.75, 'moden tradisional,'),
 (16.05, 19.95, 'yang berkeluasan 2,187 kaki persegi,'),
 (19.97, 22.75, 'ada empat bilik tidur dan juga tiga bilik air.'),
 (22.80, 24.15, 'Apa tunggu lagi?'),
 (24.25, 25.70, 'Jom kita house tour!'),
]
SPOKEN_HOOK = [(0.10, 1.94, 'Kayu cengal ukiran lama,'), (1.94, 4.58, 'dipadan kaca, nampak bergaya.')]
