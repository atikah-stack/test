# LAPORAN REVISI AKHIR — Standardisasi Warna & Tipografi

**Status:** TANGKAPAN SKRIN SEBENAR UNTUK KELULUSAN. Render penuh revisi belum dibuat.

Render akhir sebelum ini (`renders/final/`) dikekalkan. Fail reka bentuk baharu ialah `design/opening4.html` dan `design/label4.html`; fail lama tidak diubah.

## 1. Warna seragam

Hanya dua warna teks digunakan: **#FFC83D** (kuning, sama dengan "JOM TOUR!") dan **#FFFFFF**. Champagne #E3C995 dan krim #F1E3C4 telah dibuang sepenuhnya. Semua teks dan ikon legap 100% pada peringkat paparan penuh.

Warna selepas pengekodan H.264 diukur pada piksel dalaman teks dalam bingkai video sebenar:

| Elemen | Median RGB selepas encode |
|---|---|
| JOM TOUR! (render akhir) | #FEC73B |
| RM378K | #FEC73B |
| Nama klien / ikon / garis | #FFC73B |
| Dimensi bilik | #FEC73B |

Ketiga-tiga elemen baharu sama dengan hook; perbezaan daripada #FFC83D hanya ≤ 2 tahap akibat penukaran YUV.

## 2. Harga

| Item | Sebelum | Revisi |
|---|---|---|
| HARGA ASAS BERMULA | Montserrat Bold 26 px, jarak huruf .24em, putih | Montserrat Bold **30 px (+15%)**, jarak huruf **.08em**, putih |
| RM378K | Black 100 px; "RM" champagne, "378K" putih | Black 100 px, **keseluruhan #FFC83D** |
| Garis hiasan | 2 px champagne | 3 px **#FFC83D** |
| Bayang | Lembut | Lebih kuat: `0 2px 3px .60, 0 0 2px .40, 0 5px 24px .50` |

## 3. Maklumat hartanah (+10%)

| Item | Sebelum | Revisi |
|---|---|---|
| PN. SITI MADIEHA | Montserrat SemiBold 24 px, .18em, krim | Montserrat **Bold 26.4 px**, .06em, **#FFC83D** |
| Baris maklumat | Poppins Medium 36 px | Montserrat **SemiBold 39.6 px**, jarak huruf 0, #FFFFFF |
| Ikon Lucide | 38 px, garis 2, champagne | **42 px, garis 2.5, #FFC83D** |
| Garis menegak | 4 × 270 px champagne | 4 × 297 px **#FFC83D** |

Kandungan maklumat tidak berubah, tiada kotak latar, dan susun atur kekal.

## 4. Label bilik (15 ruang, Pilihan A)

| Item | Sebelum | Revisi |
|---|---|---|
| Nama ruang | Montserrat Bold 52 px | Montserrat **ExtraBold 58 px**, .04em, #FFFFFF |
| Dimensi | Poppins Medium 38 px, krim | **Poppins Bold 44 px, #FFC83D** |
| Garis menegak | 4 px champagne | **5 px #FFC83D** (tinggi 134 px, mengikut blok teks yang lebih tinggi) |
| Bayang | — | `0 2px 3px .60, 0 0 2px .40, 0 4px 20px .48` |

Perkara yang tidak berubah:

- Kedudukan x=120, y=1140
- Animasi
- Masa label
- Nama dan dimensi ruang

Fon baharu: Poppins 700 (@fontsource/poppins 5.1.0, OFL).

## 5. Zon selamat (kotak alfa sebenar setiap bingkai, termasuk bayang dan animasi)

Semakan dibuat terhadap zon x60–930, y420–1440 (TikTok, IG/FB Reels, 1:1, 4:5). **Jumlah bingkai yang melanggar: 0.**

| Elemen | Kotak kesatuan | Bingkai |
|---|---|---|
| Hook (tidak berubah) | x147–929, y423–618 | 99 |
| Harga | x258–823, y424–594 | 59 |
| Maklumat hartanah | x112–636, y1074–1410 | 101 |
| BILIK TIDUR UTAMA (terpanjang) | x112–813, y1135–1284 | 115 |
| RUANG KELUARGA | x112–772, y1135–1284 | 76 |
| 13 label lain | x112–≤660, y1135–1284 | — |

Tiada pelarasan kedudukan diperlukan.

Bahagian bawah dakwat RM378K (y567) kekal di atas puncak bumbung (minimum y588 pada 6.56 s). Hanya hujung bayang yang lembut menyentuh puncak bumbung semasa 0.1 s terakhir fade-out, iaitu ketika legap < 25%.

## 6. Tidak berubah

- Hook dan durasinya (4 s)
- Speed ramp plan4
- Durasi video 3:02.56
- Urutan ruang dan masa overlay
- Footage one-take tanpa gred warna
- Tiada audio

## 7. Fail (`renders/revisi-warna/`)

| Fail | Kandungan |
|---|---|
| `SHT-REV-SKRIN-01-HARGA.png` | Harga (5.4 s) |
| `SHT-REV-SKRIN-02-MAKLUMAT-HARTANAH.png` | Maklumat hartanah (9.4 s) |
| `SHT-REV-SKRIN-03-RUANG-TAMU.png` | Ruang Tamu (31.08 s) |
| `SHT-REV-SKRIN-04-BILIK-TIDUR-UTAMA.png` | Bilik Tidur Utama (50.52 s) |
| `SHT-REV-SKRIN-05-BILIK-AIR-1.png` | Bilik Air 1 (61.91 s) |
| `SHT-REV-SKRIN-06-RUANG-KELUARGA.png` | Tambahan: Ruang Keluarga (112.16 s) |
| `SHT-REV-ZON-SELAMAT.jpg` | Helaian zon selamat |

Semua tangkapan skrin diambil dari klip H.264 CRF 14 yang dirender melalui pipeline sebenar, dalam resolusi penuh 1080×1920.

## 8. Render penuh revisi (selepas kelulusan)

**Fail:** `renders/revisi-warna/SHT-FINAL-REVISI-WARNA-PN-SITI-MADIEHA-1080x1920-25fps.mp4`. Ini fail berasingan; render akhir sebelum ini dalam `renders/final/` dikekalkan tanpa perubahan.

| Item | Nilai |
|---|---|
| Codec | H.264 High, CRF 14 |
| Resolusi | 1080×1920 |
| Kadar bingkai | 25 fps CFR |
| Format warna | yuv420p, BT.709 |
| Durasi | **182.56 s (3:02.56)**, 4564 bingkai |
| Kadar bit | ~16.7 Mbps |
| Audio | **Tiada trek audio** |
| Bingkai berulang | 0 |

- Fail asal tidak berubah (SHA-256 `2bf3d78f…`).
- Helaian kenalan `SHT-FINAL-REVISI-HELAIAN-KENALAN.jpg` menunjukkan hook, harga, maklumat hartanah dan 15 label bilik dengan warna dan tipografi baharu.
