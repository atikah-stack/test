# SILENT HOUSE TOUR – PN. SITI MADIEHA
## Fasa 2B: Pelarasan Kedudukan (Zon Selamat), Opsyen A

**Status:** pratonton produksi untuk kelulusan. Ini bukan video akhir.

**Fail:** `SHT-FASA2B-OPSYEN-A-LABEL-SAFEZONE-1080x1920-25fps.mp4`. Versi Fasa 2 sebelum ini (`renders/fasa2/`) dan master bersih V2 tidak diubah.

### 1. Perubahan (hanya kedudukan)

| Perkara | Fasa 2 | Fasa 2B |
|---|---|---|
| Kedudukan mendatar (garis emas) | x = 72 px | **x = 120 px** |
| Kedudukan menegak (mula blok) | y ≈ 1196 px | **y = 1140 px** |

**Tidak diubah:**
- Fon, saiz, berat dan warna.
- Garis emas 4 px dan bayang teks.
- Jajaran kiri.
- Animasi masuk dan keluar.
- Masa label (`work/overlay.json` sama), speed ramp dan durasi (200.48 s).
- Nama ruang dan dimensi.

Teks tidak diubah saiz, dimampatkan atau diregang.

### 2. Rujukan zon selamat (1080 × 1920)

Tiada spesifikasi rasmi tunggal daripada Meta atau TikTok yang ditemui. Antara muka setiap platform juga berubah mengikut panjang kapsyen dan jenis kandungan (organik atau iklan). Oleh itu, kotak selamat yang digunakan ialah **gabungan paling ketat** daripada panduan yang diterbitkan:

| Platform | Atas | Bawah | Kiri | Kanan | Sumber |
|---|---|---|---|---|---|
| TikTok | 108 px | 320 px | 60 px | 120 px | Ignite Social Media |
| Instagram / Facebook Reels | 220 px | 420 px | 35 px | 35 px (kotak 1010×1280) | Ignite Social Media |
| Reels (sisi) | – | – | 48 px | 48 px | panduan sistem reka bentuk jenama |
| Rizab tambahan kami (kapsyen panjang dan butang kanan) | – | 480 px | – | 150 px | Fasa 1B |
| **Kotak selamat digunakan** | **y ≥ 220** | **y ≤ 1440** | **x ≥ 60** | **x ≤ 930** | gabungan |

Potongan cover tengah: 1:1 = y 420–1500, 4:5 = y 285–1635 (lebar penuh).

### 3. Pengesahan setiap ruang

Kotak piksel sebenar (alfa > 1%) dikira pada **setiap bingkai** label. Ini merangkumi animasi masuk (garis tumbuh dan teks naik), paparan penuh, animasi keluar (fade dengan angkat 8 px), dimensi, garis emas dan bayang teks.

| No. | Ruang | Dimensi | Masa label (s) | Bingkai | Kotak piksel sebenar | Jarak kiri / kanan / bawah (px) | Status |
|---|---|---|---|---|---|---|---|
| 01 | PORCH | 15′ × 11′ | 7.86–12.86 | 125 | x 112–366, y 1137–1268 | 52 / 564 / 172 | Lulus |
| 02 | RUANG TAMU | 16′ × 15′ | 30.99–35.99 | 125 | x 112–555, y 1136–1269 | 52 / 375 / 171 | Lulus |
| 03 | RUANG MAKAN | 15′ × 11′ | 38.79–41.90 | 78 | x 112–604, y 1137–1269 | 52 / 326 / 171 | Lulus |
| 04 | BILIK TIDUR UTAMA | 17′ × 14′ | 51.19–56.10 | 123 | x 112–742, y 1137–1268 | 52 / 188 / 172 | Lulus |
| 05 | BILIK AIR 1 | 9′ × 6′ | 64.38–69.38 | 125 | x 112–470, y 1137–1268 | 52 / 460 / 172 | Lulus |
| 06 | BILIK TIDUR 2 | 12′ × 12′ | 86.23–89.50 | 82 | x 112–562, y 1137–1270 | 52 / 368 / 170 | Lulus |
| 07 | BILIK AIR 2 | 8′ × 5′ | 97.66–101.78 | 103 | x 112–480, y 1137–1270 | 52 / 450 / 170 | Lulus |
| 08 | BILIK TIDUR 3 | 12′ × 12′ | 105.10–108.94 | 96 | x 112–562, y 1137–1270 | 52 / 368 / 170 | Lulus |
| 09 | RUANG KELUARGA | 13′ × 12′ | 118.90–121.94 | 76 | x 112–707, y 1137–1270 | 52 / 223 / 170 | Lulus |
| 10 | BILIK TIDUR 4 | 12′ × 11′ | 126.90–130.42 | 88 | x 112–568, y 1137–1270 | 52 / 362 / 170 | Lulus |
| 11 | BILIK TIDUR 5 | 12′ × 11′ | 138.02–141.26 | 81 | x 112–563, y 1137–1270 | 52 / 367 / 170 | Lulus |
| 12 | BILIK AIR 3 | 7′ × 5′ | 147.30–151.42 | 103 | x 112–481, y 1137–1268 | 52 / 449 / 172 | Lulus |
| 13 | RUANG DAPUR | 13′ × 12′ | 158.37–163.34 | 124 | x 112–596, y 1137–1270 | 52 / 334 / 170 | Lulus |
| 14 | RUANG DOBI | 8′ × 5′ | 170.68–175.02 | 109 | x 112–537, y 1137–1269 | 52 / 393 / 171 | Lulus |
| 15 | RUANG STOR | 9′ × 6′ | 178.07–181.42 | 84 | x 112–541, y 1137–1269 | 52 / 389 / 171 | Lulus |

**Keseluruhan:** semua label berada dalam x 112–742, y 1136–1270.
- Label terpanjang ialah BILIK TIDUR UTAMA (hujung kanan x 742).
- Jarak minimum: kiri 52 px, kanan 188 px, bawah 170 px dari kotak selamat.
- Jarak minimum dari tepi bingkai: kiri 112 px, kanan 338 px.

| Semakan | Keputusan |
|---|---|
| UI TikTok (atas 108, bawah 320, kanan 120) | Lulus, bawah label y 1270 vs had 1600 |
| UI Facebook Reels (atas 220, bawah 420) | Lulus, y 1270 vs had 1500 |
| UI Instagram Reels (atas 220, bawah 420, sisi 35) | Lulus |
| Cover 1:1 tengah (y 420–1500) | Lulus, di dalam dengan jarak 230 px dari bawah |
| Cover 4:5 tengah (y 285–1635) | Lulus |
| Kedudukan seragam 15 ruang | Lulus, garis emas pada x 120 untuk semua |

**Nota (untuk iklan berbayar sahaja):**
- Sesetengah panduan iklan Reels berbayar mengesyorkan bahagian bawah kira-kira 35% bingkai (y > ~1250) dikosongkan kerana butang CTA iklan. Saya tidak dapat mengesahkan angka ini dengan dokumentasi rasmi Meta.
- Bahagian bawah label (y 1270, termasuk bayang) akan melepasi had itu kira-kira 20 px. Untuk siaran organik, ini tidak menjadi masalah.
- Jika video akan dijadikan iklan, label boleh dinaikkan kira-kira 30 px. Ini tidak dibuat kerana anda menetapkan y = 1140.

**Pratonton platform sebenar:** aplikasi TikTok, Instagram dan Facebook tidak dapat diakses dari persekitaran ini. Pengesahan dibuat berdasarkan spesifikasi di atas. Untuk pengesahan akhir, disyorkan:
- muat naik sebagai draf peribadi (tanpa terbit); atau
- semak dengan lapisan zon selamat dalam alat seperti Adobe Express atau Kapwing.

### 4. QC teknikal

| Semakan | Keputusan | Status |
|---|---|---|
| Format | H.264 High, 1080×1920, yuv420p, BT.709, 25/1 fps CFR (0 selang tidak sekata), 5012 bingkai, 200.48 s, ~16.3 Mbps (CRF 14) | Lulus |
| Audio | Tiada (1 aliran video) | Lulus |
| Nyahkod penuh | Tiada ralat | Lulus |
| Bingkai berulang | 0 (langkah sumber min 1, maks 5) | Lulus |
| Master tidak berubah | Bahagian atas vs master V2: PSNR purata 52.7 dB (perbezaan hanya daripada pengekodan berasingan) | Lulus |
| Speed ramp / durasi / masa label | Sama dengan Fasa 2 | Lulus |

### 5. Fail

- `SHT-FASA2B-OPSYEN-A-LABEL-SAFEZONE-1080x1920-25fps.mp4`: pratonton penuh.
- `LEMBARAN-PENGESAHAN-ZON-SELAMAT-15-RUANG.jpg`: lembaran pengesahan zon selamat untuk 15 ruang.
- `tangkapan/01–15-*.png`: tangkapan skrin bersih 1080×1920.

### Sumber rujukan zon selamat

- [Ignite Social Media: What are the safe zones for TikToks and Instagram Reels](https://www.ignitesocialmedia.com/content-creation/what-are-the-safe-zones-for-tiktoks-and-instagram-reels/)
- [Canadian Tire Brand Design System: Margins and safe space](https://brand-qa2.canadiantire.ca/en/ctr/design-system/omni-channel/motion/margins-and-safe-space.html)
- [Adobe Express: Set safe zones for social media posts](https://helpx.adobe.com/express/web/publish-and-share/share-to-social-media/optimize-your-design-for-social-media-using-social-safezones.html)
- [Kapwing: Instagram Reels Safe Zones](https://www.kapwing.com/video-editor/instagram-reels/safe-zone)
