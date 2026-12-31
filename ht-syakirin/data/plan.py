# Pelan suntingan HT En. Syakirin V01 — satu sumber kebenaran untuk masa, teks dan pemetaan kelajuan.
FPS = 30
DIALOG_END = 25.62                                      # disahkan: kata terakhir "tour" tamat ±25.5; sumber bertukar 60->90 fps tepat 25.62
HY = (480, 556)                                         # pusat menegak hook baris 1/2 (bawah blok ±585; puncak bumbung tertinggi ±740-785)
# Bahagian A: masa output = masa sumber (dialog 1:1, tiada potongan — penyampaian sudah bersih)
BROLL = [  # (out0, out1, fail, src0, kelajuan)  — DJI 25 fps pada 1.2x = tepat 1 bingkai sumber / bingkai output 30 fps
 (4.00, 5.40, 'IMG_3733.MOV', 0.85, 1.0),
 (6.93, 9.87, 'dji_fly_20261220_180114_0378_1797774564507_video_d_logm.mov', 15.56, 1.2),
 (12.10, 14.30, 'dji_fly_20261220_180004_0375_1797774571786_video_d_logm.mov', 1.36, 1.2),
 (14.30, 15.73, 'IMG_3747.MOV', 1.95, 1.0)]
# Sari kata (frasa; masa rujukan disahkan dengan Whisper large-v3 + jeda tenaga). {..} = sorotan kuning.
CAPS = [
 (4.45, 6.75, 'Usahlah segan, marilah bersama,'),
 (6.80, 9.80, 'kita meninjau segenap ruangnya.'),
 (9.92, 11.95, 'Tuan-puan, di belakang Aisyah\nketika ini,'),
 (12.05, 14.22, 'tersergam indah banglo\nyang berkonsepkan'),
 (14.24, 15.72, '{Modern Traditional},'),
 (23.18, 24.32, 'Apa tunggu lagi?'),
 (24.34, 25.62, 'Jom kita {house tour}!')]
# Grafik maklumat (masa output)
PRICE = (7.05, 9.80)          # 2.75 s
CLIENT = (9.95, 12.05)
AREA = (16.55, 19.93); COUNT = (16.87, 17.47)
BED = 20.08; BATH = 21.63; SPEC_END = 22.87
# Bahagian B: peta kelajuan tour (masa sumber -> kelajuan relatif kepada sumber yang sudah dipercepat)
SPEED_KEYS = [  # disusun semula: lebihan >1.0x diskala λ=1.6, had 1.92x; pendedahan bilik/pintu kekal 0.95–1.0x
 (25.62, 1.0),
 (27.0, 1.0),
 (28.0, 1.8),
 (33.0, 1.8),
 (34.5, 1.0),
 (36.0, 1.0),
 (37.0, 1.64),
 (39.0, 1.64),
 (40.0, 1.0),
 (44.5, 1.0),
 (45.5, 1.32),
 (46.5, 1.0),
 (54.0, 1.0),
 (55.0, 1.48),
 (56.5, 0.95),
 (59.0, 0.95),
 (60.0, 1.32),
 (64.0, 1.32),
 (65.0, 1.0),
 (71.0, 1.0),
 (71.6, 1.48),
 (72.5, 1.0),
 (74.5, 1.0),
 (75.2, 1.0),
 (78.0, 1.0),
 (79.0, 1.92),
 (81.0, 1.92),
 (87.5, 1.92),
 (88.6, 1.0),
 (95.0, 1.0),
 (101.5, 1.0),
 (102.5, 1.8),
 (103.5, 1.92),
 (107.0, 1.92),
 (108.0, 1.0),
 (114.0, 1.0),
 (121.0, 1.0),
 (122.5, 1.92),
 (127.0, 1.92),
 (128.0, 1.0),
 (133.0, 1.32),
 (134.5, 1.0),
 (141.0, 1.0),
 (149.5, 1.0),
 (150.5, 1.8),
 (155.0, 1.8),
 (156.5, 1.0),
 (158.68, 1.0),
]
FADE_OUT = 0.35
ROOMS = [  # (src0, src1, nama, ukuran) — ruang mengikut urutan sebenar (label pilihan, TIDAK dibakar)
 (25.62, 36, 'Veranda', "15′ × 5′"), (36, 46, 'Entrance', "11′ × 5′"), (46, 55, 'Ruang Tamu', "16′ × 15′"), (55, 60, 'Ruang Makan', "12′ × 15′"),
 (60, 65, 'Ruang Keluarga', "18′ × 11′"), (65, 71, 'Dapur', "15′ × 14′"), (71, 75, 'Ruang Dobi', "5′ × 6′"), (75, 81, 'Stor', "10′ × 6′"),
 (89, 95, 'Bilik Tidur Utama', "20′ × 17′"), (95, 103, 'Bilik Air 1', "8′ × 6′"), (108, 114, 'Bilik Tidur 2', "12′ × 11′"), (114, 122, 'Bilik Air 2', "6′ × 5′"),
 (128, 133, 'Bilik Tidur 3', "12′ × 12′"), (133, 141, 'Bilik Tidur 4', "11′ × 14′"), (141, 150, 'Bilik Air 3', "8′ × 5′")]
