"""Edit decision list for HT_Syakirin_Final (times are seconds in standard1.mov = raw 3:49 minus 3.88 s)."""

FPS = 30
RAMP_OUT = 0.35          # eased speed change duration in OUTPUT seconds (brief: 0.25-0.45 s)

# Each clip: (id, purpose, [(src_in, src_out, speed), ...]) - sub-segments are contiguous inside a clip.
# Hard cuts happen only between clips.
CLIPS = [
 ('intro_a',  'Aisyah: pantun (hook 0-4 s di atas wide fasad)', [(0.05, 7.26, 1.0)]),
 ('ins_door', 'Sisipan "meninjau": pintu kerawang D1 dibuka',   [(52.40, 53.30, 1.0)]),
 ('ins_tamu', 'Sisipan: pandangan luas ruang tamu',             [(60.30, 61.10, 1.0)]),
 ('intro_b',  'Aisyah: nama, konsep, spesifikasi, ajakan',      [(8.96, 25.80, 1.0)]),
 ('price',    'Shot harga: Aisyah depangkan tangan di fasad',   [(28.00, 31.00, 1.0)]),
 ('veranda',  'Veranda hadapan',                                [(33.90, 35.60, 1.6), (35.60, 38.80, 1.0), (38.80, 39.60, 1.5)]),
 ('main',     'Entrance → ruang tamu → makan → keluarga → dapur → dobi → stor', [
     (42.80, 46.60, 2.0),   # jalan ke tangga entrance
     (46.60, 53.10, 1.0),   # kanopi + pintu D1 dibuka (bunyi pintu asal)
     (53.10, 54.30, 1.2),   # melangkah masuk
     (54.30, 57.60, 2.5),   # lalu bingkai pintu + lonjakan cahaya (gain dibetulkan)
     (57.60, 59.60, 1.5),   # pan ke ruang tamu
     (59.60, 70.60, 1.0),   # ruang tamu: gerak tangan, pintu kaca, siling + kipas
     (70.60, 76.10, 1.0),   # ruang makan: chandelier
     (76.10, 77.60, 1.4),   # pan ke ruang keluarga
     (77.60, 82.60, 1.0),   # ruang keluarga
     (82.60, 85.10, 2.5),   # jalan ke dapur
     (85.10, 94.40, 1.0),   # dapur: kabinet, sinki, lantai mozek, pendant
     (94.40, 100.40, 1.0),  # ruang dobi + buka pintu stor
     (100.40, 102.40, 2.0), # masuk stor
     (102.40, 107.10, 1.15),# stor
 ]),
 ('hall',     'Ruang keluarga → bilik utama → bilik air 1 → bilik 2', [
     (109.60, 112.60, 2.5), (112.60, 115.60, 3.0), (115.60, 119.10, 1.0),
     (119.10, 120.90, 2.0), (120.90, 126.60, 1.0), (126.60, 130.10, 1.5),
     (130.10, 140.60, 1.0), (140.60, 144.10, 2.0), (144.10, 146.90, 3.0),
     (146.90, 148.60, 1.3), (148.60, 154.40, 1.0),
 ]),
 ('ba2',      'Bilik air 2 (en-suite bilik 2)',                 [(156.60, 159.90, 1.0), (159.90, 167.60, 1.0)]),
 ('b3',       'Laluan → bilik tidur 3',                         [(173.10, 176.10, 3.5), (176.10, 178.10, 1.3), (178.10, 183.60, 1.0), (183.60, 185.00, 2.0)]),
 ('ba3',      'Bilik air 3 (disusun semula: baris 14)',         [(199.10, 201.60, 1.3), (201.60, 209.10, 1.0)]),
 ('b4',       'Bilik tidur 4 (disusun semula: baris 15)',       [(185.40, 187.60, 1.15), (187.60, 190.10, 1.5), (190.10, 195.60, 1.0), (195.60, 196.40, 2.0)]),
 ('end',      'Kembali ke ruang tamu, lambaian Aisyah',         [(211.60, 215.20, 2.0), (215.20, 220.60, 1.0)]),
]

# Room labels: (no, name, dims, clip, src_start, hold_out_seconds)
LABELS = [
 (1, 'Veranda', '15′ × 5′', 'veranda', 35.90, 2.3),
 (2, 'Entrance', '11′ × 5′', 'main', 49.70, 2.6),
 (3, 'Ruang Tamu', '16′ × 15′', 'main', 60.00, 2.8),
 (4, 'Ruang Makan', '12′ × 15′', 'main', 73.20, 2.8),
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

# Intro words (standard1 time) for subtitles - phrase split, sentence case
SUBS = [
 (0.10, 2.00, 'Kayu cengal ukiran lama,'),
 (2.00, 4.58, 'dipadan kaca, nampak bergaya.'),
 (4.58, 6.85, 'Usahlah segan, marilah bersama,'),
 (6.90, 9.75, 'kita meninjau segenap ruangnya.'),
 (9.90, 12.00, 'Tuan-tuan, di belakang Aisyah ketika ini,'),
 (12.04, 14.75, 'tersergam indah banglo yang berkonsepkan'),
 (14.80, 16.05, 'moden tradisional,'),
 (16.11, 19.90, 'yang berkeluasan 2,187 kaki persegi,'),
 (19.97, 22.75, 'ada empat bilik tidur dan juga tiga bilik air.'),
 (22.80, 24.15, 'Apa tunggu lagi?'),
 (24.25, 25.70, 'Jom kita house tour!'),
]
