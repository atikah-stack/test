# LAPORAN QC AKHIR — Standard House Tour with Presenter, Pn. Zureenawati

**Jenama:** Mahligai Idaman · **Konsep:** Premium Architectural Flow (Fast Movement, Slow Reveal)
**Tarikh render:** 11 Disember 2026 · **Semakan 2:** label RUANG KELUARGA ditambah (lihat seksyen 7)

---

## 1. Fail yang dihantar (folder `final/`)

| Fail | Kegunaan |
|---|---|
| `MahligaiIdaman_HouseTour_PnZureenawati_FINAL_1080x1920.mp4` | **Video akhir** dengan muzik latar "Chill Wave" (CC BY 4.0, perlu atribusi dalam kapsyen) |
| `MahligaiIdaman_HouseTour_PnZureenawati_FINAL_TANPA_MUZIK_1080x1920.mp4` | Versi **tanpa muzik latar** (suara presenter + SFX halus sahaja), untuk paid ads pada masa hadapan |
| `COVER_9x16_1080x1920.jpg` | Cover 9:16: hook sahaja, tanpa subtitle |
| `COVER_3x4_1080x1440.jpg` | Cover 3:4 (potongan grid profil), hook dalam kawasan selamat |
| `ATRIBUSI_MUZIK_KAPSYEN.txt` | Teks atribusi muzik untuk kapsyen |
| `QC_helaian_kawalan_final.jpg` | 27 bingkai daripada fail akhir untuk semakan visual (termasuk Ruang Keluarga 1:19.3) |

---

## 2. Spesifikasi eksport (diukur dengan ffprobe pada fail akhir)

| Perkara | Sasaran | Hasil | Status |
|---|---|---|---|
| Resolusi | 1080 × 1920 | 1080 × 1920 | ✅ |
| Nisbah aspek | 9:16 | 9:16, piksel segi empat; footage asal tidak di-stretch atau dimampat | ✅ |
| Frame rate | 30 fps CFR | 30/1 (r_frame_rate = avg_frame_rate), 4,272 frame | ✅ |
| Codec video | H.264 | H.264 High, yuv420p, BT.709 (tv range), CRF 16 preset slow, ~12.9 Mbps | ✅ |
| Format | MP4 | MP4, faststart (sesuai untuk muat naik) | ✅ |
| Audio | — | AAC-LC 192 kbps, 48 kHz, stereo | ✅ |
| **Durasi akhir** | ~2:22 (julat 2:00–2:30) | **2:22.4** (142.40 s) | ✅ |
| Watermark | Tiada | Tiada | ✅ |
| Safe zone guide | Tiada | Tiada (disahkan pada helaian kawalan) | ✅ |
| Fail sumber | Tidak diubah | `source_house_tour.mov` hanya dibaca; tidak ditimpa | ✅ |
| Saiz fail | — | 232 MB (bermuzik), 230 MB (tanpa muzik) | — |

---

## 3. Audio

| Semakan | Bermuzik | Tanpa muzik |
|---|---|---|
| Loudness bersepadu (EBU R128) | **−14.1 LUFS** | **−14.2 LUFS** |
| True peak | −1.4 dBFS | −1.5 dBFS |
| Ducking muzik semasa presenter bercakap | ✅ | — |
| Suara presenter jelas di atas muzik | ✅ | ✅ |

**Pembetulan audio yang dibuat semasa QC akhir:**
- **Masalah:** trek "Chill Wave" berdurasi 4:00. Apabila drop diselaraskan dengan ramp pertama, trek itu habis pada 1:55.6 dalam video. Ini bermakna ~27 saat terakhir (termasuk ending) tiada muzik. Masalah ini juga wujud dalam preview P6 sebelum ini.
- **Penyelesaian:**
  - Muzik dipanjangkan dengan mengulang satu frasa 16 bar (38.4 s pada 100 BPM).
  - Titik sambungan dipilih secara automatik pada bahagian trek yang paling serupa (korelasi 0.98) dan diselaraskan pada tahap sampel, dengan crossfade 30 ms.
  - Sambungan berlaku pada 1:16.1 dalam video dan tidak kedengaran sebagai potongan.
- **Hasil:** muzik kini berterusan sepanjang tour dan ending, kemudian fade bersama visual (2:17.9 → 2:22.4).

**Versi tanpa muzik:**
- Mengandungi suara presenter dan SFX halus (whoosh/pop) sahaja.
- Bahagian tour (0:28–2:22) kebanyakannya senyap kecuali SFX, kerana footage asal tiada audio selepas presenter selesai bercakap. Ini memberi ruang untuk muzik iklan pada masa hadapan.

---

## 4. Semakan kandungan & visual

| Semakan | Status |
|---|---|
| Hook "4 BILIK TIDUR, TAPI SATU / KHAS UNTUK KUCING!" (Montserrat ExtraBold, tidak diubah) 0:00–0:05 | ✅ |
| Subtitle Versi A, Plus Jakarta Sans SemiBold 48 px, maks 2 baris, kata kunci #FFD54A, fade | ✅ |
| Transkrip "Layout dia tu **pon** sangat-sangat privacy tau." | ✅ |
| Kad klien **50 px** "KEDIAMAN PN. ZUREENAWATI / Kok Lanas, Kelantan", mask reveal | ✅ |
| Ikon spesifikasi **68 px** (Lucide + sejadah custom) | ✅ |
| Kaunter berhenti tepat **2,928 KPS** | ✅ (bingkai 0:12.0) |
| Dua spesifikasi side-by-side | ✅ |
| USP "BILIK KHAS KUCING" | ✅ |
| Nama ruang **60 px** Bold; ukuran **44 px SemiBold kuning #FFD54A**; bayang lebih kuat | ✅ |
| **16 label ruang** disahkan, termasuk **RUANG KELUARGA 12’ × 14’** (No. 11, disahkan klien, 1:18.4–1:20.4); tiada KPS per ruang | ✅ |
| 21 ruang kekal dalam video; 5 ruang tanpa label (Stor, Ruang Dobi 2, Ruang Dobi, Pantry, Mini Office) tidak dibuang | ✅ |
| Ringkasan ending dibesarkan ~12% (36→40 / 32→36 px, ikon 40→45 px) | ✅ |
| Harga RM483,120 saiz tidak diubah (84 px) | ✅ |
| Tiada BRC, tiada stock footage | ✅ |
| Hanya 2 font family: Montserrat + Plus Jakarta Sans | ✅ |
| Semua elemen dalam safe zone x 90–990, y 288–1536 (lint automatik ke atas semua elemen) | ✅ tiada amaran |
| Frame hitam | Hanya 0.17 s terakhir (fade penutup, disengajakan) |
| Frame beku (≥0.5 s) | Tiada |
| Sambungan 4 bahagian render | Lancar: frame berterusan 0–4,271, perbezaan piksel di sempadan sama seperti frame sekeliling |
| Speed ramp | Smoothstep, tiada lompatan; dialog 1.0× tanpa ramp |

---

## 5. Atribusi muzik (untuk kapsyen, versi bermuzik sahaja)

> Music: "Chill Wave" Kevin MacLeod (incompetech.com)
> Licensed under Creative Commons: By Attribution 4.0
> https://creativecommons.org/licenses/by/4.0/

Tiada lesen dibeli, seperti yang diarahkan.

---

## 6. Nota

- Audio asal presenter direkam pada 17 kbps. Kualitinya telah dikemas secara ringan (EQ dan pengurangan hingar) tetapi tidak boleh dipulihkan sepenuhnya.
- Rakaman goyang pada E 192–196 s (Bilik Air 1) dilalui dalam laluan pantas dan tidak dijadikan reveal.

---

## 7. Semakan 2 — penambahan label RUANG KELUARGA (disahkan klien)

| Perkara | Butiran |
|---|---|
| Ruang | No. 11 **RUANG KELUARGA 12’ × 14’** (E 115.5–119.8 s), antara Bilik Tidur 3 dan Bilik Tidur 2 |
| Masa dalam video | 1:18.44 – 1:20.41, semasa ruang diperlihatkan dengan jelas (hold 1.2×) |
| Reka bentuk | Sama seperti label lain: Plus Jakarta Sans Bold 60 px putih; ukuran SemiBold 44 px kuning #FFD54A; center; atas-tengah (y 600); soft shadow; mask reveal; SFX pop halus yang sama |
| Jumlah | 21 ruang: **16 dilabel**, 5 tanpa label |
| Bahagian yang dirender semula | Bahagian video 1:11.2–1:46.8 sahaja; bahagian lain disalin terus tanpa encode semula |
| Bukti tiada perubahan lain | Perbandingan frame-demi-frame dengan versi sebelum: frame 0:00–1:17.5 dan 1:24.7–2:22.4 **identik**. Frame 1:17.6–1:24.7 di luar label hanya berbeza pada tahap pembundaran encoder (PSNR ≥ 47.5 dB, tidak kelihatan) |
| Audio | Muzik, dialog dan ducking identik dengan versi sebelum. Perbezaan hanya pada 1:18.0–1:19.0 (SFX pop label). Loudness kekal −14.1 / −14.2 LUFS, TP −1.4 / −1.5 dBFS |
| Durasi, frame, sync | Kekal 142.40 s, 4,272 frame, 30 fps CFR; audio dan video sama panjang |
| Safe zone | Lint automatik semula: tiada amaran |
| Tidak diubah | Subtitle, muzik, speed ramp, hook, ending, harga, cover 9:16 & 3:4 |
