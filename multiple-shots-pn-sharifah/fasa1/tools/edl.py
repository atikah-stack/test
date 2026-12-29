# Proposed EDL — 110 BPM grid (beat = 60/110 s), output 30 fps, 1080x1920
B = 60 / 110
# (id, clip, section, src_in, src_out, tl_in, tl_out, speed_note, overlay, reversed)
def bt(n): return round(n * B, 3)
EDL = [
 (1, "C6A86F1B", "HOOK – eksterior hero", 0.00, 4.80, 0.000, 4.000, "1.20× tetap (25→30 fps, 1:1 bingkai)", "HOOK 2 baris", False),
 (2, "EB095D05", "Pendekatan + lokasi", 2.50, 9.00, 4.000, bt(13), "ramp 2.5×→1.6× (purata 2.10×)", "Lokasi", False),
 (3, "IMG_4165", "Ruang tamu reveal", 1.00, 8.20, bt(13), bt(20), "ramp 2.5×→1.4× pada drop (purata 1.89×)", "Harga RM384,000", False),
 (4, "IMG_4164", "Candelier – detail", 0.10, 1.74, bt(20), bt(23), "1.00× + push-in 5%", "2,324 KPS", False),
 (5, "IMG_4167", "Siling – putaran", 0.40, 5.40, bt(23), bt(28), "1.83× tetap", "2,324 KPS (mula di #04)", False),
 (6, "IMG_4195", "Dapur – pembukaan", 0.10, 3.90, bt(28), bt(32), "1.74× ease-out", "–", False),
 (7, "IMG_4189", "Dapur – jalan kering→basah", 3.00, 11.40, bt(32), bt(39), "ramp 1.6×→2.5×→1.6× (purata 2.20×)", "–", False),
 (8, "IMG_4190", "Dapur – L-kaunter + tingkap", 1.10, 4.90, bt(39), bt(43), "1.74×", "–", False),
 (9, "IMG_4187", "Dapur – lampu loket", 0.20, 1.29, bt(43), bt(45), "1.00×", "–", False),
 (10, "IMG_4206", "Dapur – unit tinggi LED", 0.30, 1.94, bt(45), bt(48), "1.00× + push-in 4%", "–", False),
 (11, "IMG_4221", "Bilik tidur 1 – masuk pintu", 0.00, 4.40, bt(48), bt(52), "2.02×", "4 BILIK TIDUR", False),
 (12, "IMG_4223", "Bilik tidur 2 – pan", 0.50, 4.70, bt(52), bt(56), "1.93×", "(sambungan)", False),
 (13, "IMG_4198", "Bilik air – push-in", 0.20, 4.20, bt(56), bt(60), "1.83×", "4 BILIK AIR", False),
 (14, "IMG_4202", "Bilik air – rain shower", 0.50, 2.14, bt(60), bt(63), "1.00× + push-in 4%", "–", False),
 (15, "IMG_4210", "Bilik air – jubin herringbone", 0.00, 1.08, bt(63), bt(65), "1.00×", "–", False),
 (16, "IMG_4163", "Syot neutral – ruang tamu", 0.40, 5.00, bt(65), bt(70), "1.69×", "Ringkasan 4/4/1 (Bilik Solat)", False),
 (17, "02CAB7C5", "Drone top-down", 0.30, 3.60, bt(70), bt(74), "1.51×", "–", False),
 (18, "C6A86F1B", "Penutup hero (loop)", 0.00, 7.00, bt(74), 44.000, "terbalik 1.93× → bingkai akhir = bingkai pertama video", "–", True),
]
