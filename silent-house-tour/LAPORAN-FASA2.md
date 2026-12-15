# SILENT HOUSE TOUR – PN. SITI MADIEHA
## Fasa 2: Produksi Overlay Ruang (Opsyen A – Garis Arkitek)

**Status:** pratonton produksi untuk kelulusan. Ini bukan video akhir untuk diterbitkan.

**Fail utama:** `SHT-FASA2-OPSYEN-A-LABEL-1080x1920-25fps.mp4` (fail berasingan). Master bersih V2 (`renders/fasa1b/SHT-v2-PRATONTON-BERSIH-…mp4`) tidak diubah.

---

### 1. Video master

| Perkara | Nilai |
|---|---|
| Garis masa | `data/plan2.py`, **tidak diubah** (speed ramp adaptif 1.0–5.0x) |
| Durasi | 3:20.48 (200.48 s, 5012 bingkai), sama dengan master V2 |
| Kaedah | Bingkai sumber yang sama dipilih semula daripada rakaman asal. Label diadun terus pada bingkai itu dan dikod **sekali** sahaja, jadi tiada kehilangan generasi daripada master V2 |
| One-take | Kekal. Tiada potongan, crop, stabilisasi atau transisi buatan |

### 2. Reka bentuk Opsyen A (dikekalkan)

| Elemen | Spesifikasi |
|---|---|
| Nama ruang | Montserrat Bold 52 px, putih, jarak huruf 0.05em |
| Dimensi | Poppins Medium 38 px, krim hangat `#F1E3C4` |
| Garis aksen | 4 px menegak, emas champagne lembut `#E3C995` |
| Kedudukan | Kiri bawah, x = 72 px, y ≈ 1196–1320, jajaran kiri tetap untuk semua 15 ruang |
| Latar | Tiada kotak, tiada gradien |
| Bayang teks | Halus: 0 1px 2px α0.55 + 0 0 1px α0.30 + 0 3px 16px α0.42. Sedikit diperkuat daripada pratonton Fasa 1B kerana kebanyakan latar ialah dinding dan lantai putih (luma 120–190). Diguna secara seragam |
| Animasi masuk | Garis tumbuh dari bawah (0.45 s). Nama naik 22 px + fade (mula 0.10 s, 0.55 s). Dimensi menyusul (mula 0.24 s, 0.55 s, naik 18 px). Keluk kubik ease-out. Jumlah ≈ 0.79 s untuk semua elemen, 0.55 s bagi setiap elemen |
| Animasi keluar | Fade-out 0.35 s (ease-in) dengan angkat 8 px |
| Lantunan / overshoot | Tiada (keluk dihadkan 0–1) |

### 3. Jadual masa overlay (dikemas kini)

Peraturan seragam:
1. Label muncul 0.35 s selepas segmen 1.0x ruang bermula (ditunda jika putaran × kelajuan ≥ 30°/s).
2. Label hilang (fade-out **tamat**) pada yang terawal antara: kelajuan melebihi 1.5x (margin 0.1 s), putaran × kelajuan > 60°/s selepas 2.5 s, kamera keluar ruang, atau had 5.0 s.

| No. | Ruang | Dimensi | Masuk asal | Keluar asal | Masuk output | Keluar output | Label muncul | Label hilang | Tempoh | Penentu tamat | Keyakinan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | PORCH | 15′ × 11′ | 12.0 | 45.5 | 7.5 | 30.1 | 7.86 | 12.86 | 5.00 s | had 5.0 s | Tinggi – disahkan pelan |
| 02 | RUANG TAMU | 16′ × 15′ | 45.5 | 55.5 | 30.1 | 38.4 | 30.99 | 35.99 | 5.00 s | had 5.0 s | Tinggi – disahkan pelan |
| 03 | RUANG MAKAN | 15′ × 11′ | 55.5 | 61.5 | 38.4 | 43.2 | 38.79 | 41.90 | 3.11 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 04 | BILIK TIDUR UTAMA | 17′ × 14′ | 72.6 | 112.5 | 49.2 | 79.0 | 51.19 | 56.10 | 4.91 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 05 | BILIK AIR 1 | 9′ × 6′ | 89.0 | 103.5 | 61.2 | 75.0 | 64.38 | 69.38 | 5.00 s | had 5.0 s | Tinggi – disahkan pelan |
| 06 | BILIK TIDUR 2 | 12′ × 12′ | 128.0 | 140.6 | 85.5 | 93.8 | 86.23 | 89.50 | 3.27 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 07 | BILIK AIR 2 | 8′ × 5′ | 145.5 | 155.5 | 96.3 | 103.8 | 97.66 | 101.78 | 4.12 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 08 | BILIK TIDUR 3 | 12′ × 12′ | 156.8 | 172.0 | 104.8 | 114.5 | 105.10 | 108.94 | 3.84 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 09 | RUANG KELUARGA | 13′ × 12′ | 177.5 | 183.0 | 117.2 | 121.9 | 118.90 | 121.94 | 3.05 s | keluar ruang | Tinggi – disahkan pelan |
| 10 | BILIK TIDUR 4 | 12′ × 11′ | 192.8 | 203.5 | 126.8 | 134.0 | 126.90 | 130.42 | 3.52 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 11 | BILIK TIDUR 5 | 12′ × 11′ | 209.0 | 216.5 | 137.2 | 143.0 | 138.02 | 141.26 | 3.24 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 12 | BILIK AIR 3 | 7′ × 5′ | 222.5 | 238.0 | 146.0 | 156.5 | 147.30 | 151.42 | 4.12 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 13 | RUANG DAPUR | 13′ × 12′ | 239.5 | 255.0 | 157.4 | 168.1 | 158.37 | 163.34 | 4.97 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 14 | RUANG DOBI | 8′ × 5′ | 259.5 | 268.5 | 170.0 | 177.1 | 170.68 | 175.02 | 4.34 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 15 | RUANG STOR | 9′ × 6′ | 268.8 | 274.5 | 177.3 | 182.3 | 178.07 | 181.42 | 3.35 s | kelajuan >1.5x | Tinggi – disahkan pelan |

Masa dalam saat. "Masuk/Keluar output" ialah masa ruang dalam video 3:20.48.

**Pembetulan berbanding Fasa 1B:**
- **Porch:** masa masuk asal dibetulkan ke 12.0 s (porch dibingkai penuh), supaya label 7.86–12.86 berada dalam julat ruang.
- **Bilik Air 1:** label dianjak dari 61.53 ke **64.38 s**. Sebelum ini label muncul semasa kamera masih melalui bingkai pintu kaca; ruang hanya kelihatan jelas dari ≈64.0 s.
- **Ruang Keluarga:** label kini tamat tepat pada masa kamera keluar ruang (121.94 s); sebelum ini ia melepasi masa keluar.
- **Label pendek dipanjangkan ke ≥ 3 s:** Ruang Makan 2.69→3.11, Bilik Tidur 2 2.85→3.27, Bilik Tidur 5 2.82→3.24, Ruang Stor 2.89→3.35. Peraturan "hilang sebelum 1.25x" ditukar kepada "fade-out tamat sebelum 1.5x", jadi label masih hilang sebelum transisi laju (2–5x).
- **Masa lain** diselaraskan mengikut peraturan yang sama (contohnya Ruang Tamu 4.69→5.00 s).

**Semakan:**
- 15/15 label hadir.
- Tiada tindihan: jurang minimum antara label 2.8 s.
- Setiap label berada dalam julat masuk/keluar ruangnya.
- Tempoh 3.05–5.00 s (jumlah 60.8 s).
- Kelajuan semasa label dipaparkan 1.00–1.33x. Tiada label pada 2x ke atas.
- Putaran × kelajuan semasa label: purata 1–20°/s. Maksimum 56°/s, pada Bilik Tidur 4, semasa pan perlahan ke tingkap (gerakan asal 1x).
- Bilik Air 1 dipaparkan di dalam tempoh Bilik Tidur Utama (en-suite), selepas label Bilik Tidur Utama tamat.

### 4. Pengesahan zon selamat

Kotak piksel sebenar (alfa > 2%, termasuk bayang) bagi **semua 1522 bingkai label**: **x 66–691, y 1195–1322**.

| Zon | Had | Label | Status |
|---|---|---|---|
| UI atas TikTok / Reels / FB | y < 150 | y ≥ 1195 | Lulus |
| Kapsyen + nama akaun (bawah) | y > 1440 | y ≤ 1322 (jarak 118 px) | Lulus |
| Butang kanan (like/komen/kongsi) | x > 930 | x ≤ 691 (jarak 239 px) | Lulus |
| Margin kiri | x ≥ 64 | x ≥ 66 | Lulus |
| Potongan cover 1:1 (y 420–1500) | – | Di dalam | Lulus |
| Potongan cover 4:5 (y 285–1635) | – | Di dalam | Lulus |
| Kedudukan seragam | – | Sama untuk 15 ruang | Lulus |

Imej: `PENGESAHAN-ZON-SELAMAT.png`.

### 5. QC teknikal

| Semakan | Keputusan | Status |
|---|---|---|
| Format | H.264 High, 1080×1920 (9:16), yuv420p, BT.709, 25/1 fps CFR (0 selang tidak sekata), 5012 bingkai, 200.48 s, ~16.3 Mbps (CRF 14, preset slow) | Lulus |
| Audio | Tiada trek audio (1 aliran video sahaja) | Lulus |
| Nyahkod penuh | Tiada ralat | Lulus |
| Bingkai berulang | 0. Langkah sumber min 1, maks 5 (sama dengan master V2) | Lulus |
| Master tidak berubah | Bahagian atas (y < 1080) vs master V2: PSNR min 46.6 dB / purata 52.8 dB untuk semua bingkai. Zon label pada 3490 bingkai tanpa label: purata 72.8 dB. Perbezaan hanya daripada pengekodan berasingan | Lulus |
| Overlay | Diadun hanya pada 1522 bingkai berlabel, dalam jalur y 1080–1440 | Lulus |
| Nama & dimensi | 15 nama dan dimensi disalin tepat daripada senarai klien. Tiada kaki persegi, tiada label Veranda | Lulus |
| Fon | Montserrat 700 & Poppins 500 (SIL OFL), dibenam melalui fail woff2 tempatan, bukan fon ganti | Lulus |
| Tiada elemen terlarang | Tiada hook, lokasi, keluasan, gaya, logo, outro, muzik, SFX atau audio | Lulus |

### 6. Fail

- `SHT-FASA2-OPSYEN-A-LABEL-1080x1920-25fps.mp4`: pratonton penuh dengan 15 label.
- `tangkapan/01–15-*.png`: tangkapan skrin sebenar 1080×1920 daripada video (setiap label kira-kira 1.6 s selepas muncul).
- `LEMBARAN-15-LABEL.jpg`: semua 15 tangkapan dalam satu lembaran.
- `PENGESAHAN-ZON-SELAMAT.png`.
- Skrip: `data/overlay.py` (masa), `design/label.html` + `design/shoot.js` (grafik), `data/render.py --overlay` (adunan).

### 7. Untuk kelulusan

1. Rupa dan masa label Opsyen A diluluskan?
2. Langkah seterusnya (belum dibuat): hook pembukaan, maklumat hartanah, logo/outro, audio, mengikut arahan anda.
