# LAPORAN QC AKHIR — Standard House Tour with Presenter V1 (REVISED FINAL)

**Jenama:** Mahligai Idaman · **Klien:** Kediaman Pn. Zureenawati, Kok Lanas, Kelantan
**Tarikh render:** 13 Disember 2026 · **Status:** Final Approved & Locked oleh klien

Fail final asal dalam `final/` (2:22.4, 11 Disember) **tidak ditimpa**. Semua hasil pembetulan disimpan dalam folder baharu `final_v1_revised/`. Projek V2 tidak disentuh.

---

## 1. Fail yang dihantar (`final_v1_revised/`)

| Fail | Kegunaan |
|---|---|
| `MahligaiIdaman_HouseTour_PnZureenawati_V1_REVISED_FINAL_1080x1920.mp4` | **Video akhir** dengan muzik latar "Chill Wave" dan SFX |
| `MahligaiIdaman_HouseTour_PnZureenawati_V1_REVISED_FINAL_TANPA_MUZIK_SFX_1080x1920.mp4` | **Suara presenter sahaja**, tanpa muzik dan tanpa SFX |
| `COVER_9x16_1080x1920.jpg` | Cover 9:16: hook baharu, tanpa subtitle |
| `COVER_3x4_1080x1440.jpg` | Cover 3:4 (potongan y 240–1680) |
| `COVER_4x5_1080x1350.jpg` | Cover 4:5 (potongan y 285–1635) |
| `QC_helaian_kawalan_V1_revised.jpg` | 27 frame daripada fail akhir: hook, subtitle, kad, kesemua 20 label dan ending |
| `ATRIBUSI_MUZIK_KAPSYEN.txt` | Teks atribusi muzik untuk kapsyen (versi bermuzik sahaja) |

---

## 2. Pembetulan yang dimasukkan (semuanya diluluskan klien)

1. **Hook baharu:** "SETIAP BILIK TIDUR ADA" (putih) / "BILIK AIR?? MEWAHHH!!" (kuning #FFD54A).
   - Montserrat ExtraBold 56 px (lebar 106 %) / 66 px (tracking −0.03 em), di tengah, di kawasan langit.
   - Animasi asal V1 dikekalkan. Hook dipaparkan 0:00.12–0:05.00.
2. **Audio "sendiri" dipulihkan:** potongan pertama dialihkan dari 3.54 s ke 3.785 s, jadi suku kata "-ri" tidak lagi terpotong. Subtitle disegerakkan semula. Tiada suara AI.
3. **Empat label ditambah:** STOR 6’ × 5’, PANTRY 7’ × 7’, WARDROBE 12’ × 8’ dan MINI OFFICE 10’ × 10’. Kini ada **20 label**.
4. **Wardrobe dilalui pada 3×** (sebelum ini 6×), dengan smooth ramp masuk dan keluar. Label dipaparkan **2.23 s**.

---

## 3. Spesifikasi eksport (diukur dengan ffprobe pada fail akhir)

| Perkara | Sasaran | Hasil | Status |
|---|---|---|---|
| Resolusi | 1080 × 1920 | 1080 × 1920 (9:16, piksel segi empat) | ✅ |
| Frame rate | 30 fps CFR | 30/1 (r = avg), **4,328 frame** | ✅ |
| Codec video | Sama seperti V1 asal | H.264 High, yuv420p, BT.709 tv range, CRF 16 preset slow, ~12.8 Mbps | ✅ |
| Format | MP4 | MP4 faststart | ✅ |
| Audio | Sama seperti V1 asal | AAC-LC 192 kbps, 48 kHz, stereo | ✅ |
| **Durasi akhir** | **2:24.26** | **2:24.27** (144.267 s = 4,328 frame; sasaran 144.255 s dibundarkan ke frame penuh) | ✅ |
| Panjang audio = video | Sama | 144.267 s / 144.267 s | ✅ |
| Watermark / debug overlay / safe zone guide | Tiada | Tiada (disemak pada helaian kawalan dan cover) | ✅ |
| Fail sumber | Tidak diubah | `source_house_tour.mov` hanya dibaca | ✅ |
| Saiz fail | — | 235 MB (bermuzik), 232 MB (tanpa muzik & SFX) | — |

---

## 4. Audio

| Semakan | Bermuzik + SFX | Presenter sahaja |
|---|---|---|
| Loudness bersepadu (EBU R128) | **−14.1 LUFS** | **−14.2 LUFS** |
| True peak | **−1.4 dBFS** | **−1.5 dBFS** |
| Muzik dan SFX selepas presenter habis bercakap (0:29–2:24) | Ada (RMS −12.2 dB) | **Senyap sepenuhnya** (puncak 0.0): tiada muzik, tiada SFX |
| "sendiri" (0:03.40–0:03.96) | ✅ | Envelope menurun berterusan −11 → −23 dB, kemudian naik ke "aa… layout". Tiada lompatan atau potongan |
| Audio terpotong dalam dialog | Tiada | Tiada. Bahagian senyap (< −60 dB) hanya pada jeda semula jadi (0:05.46, 0:08.74) dan selepas ayat terakhir tamat (0:28.0) |
| Ducking muzik semasa presenter bercakap | ✅ | — |

Muzik ialah trek yang sama ("Chill Wave", dipanjangkan dengan satu frasa 16 bar seperti V1 asal), dengan penjajaran drop yang sama. Fade akhir mengikut durasi baharu.

---

## 5. Semakan visual dan kandungan

| Semakan | Status |
|---|---|
| Hook 56 / 66 px dalam safe zone sepanjang animasi: x 124–958 termasuk shadow (margin ≥ 120 px), y 350–505 | ✅ |
| Lint automatik pada **semua** elemen (subtitle maks 2 baris; x 90–990; y 288–1536) | ✅ tiada amaran |
| Subtitle Plus Jakarta Sans SemiBold, kata kunci kuning, fade | ✅ |
| Kad klien, kaunter 2,928 KPS, spesifikasi 4 + 4, Mini Office + Bilik Solat, USP "BILIK KHAS KUCING" (0:22.6–0:26.4) | ✅ |
| **20 label nama + ukuran**, setiap satu pada ruang yang betul (lihat helaian kawalan) | ✅ |
| Label Bilik Air 1 hanya selepas kamera berada di dalam bilik air (2:00.85); label Wardrobe hilang sebelum kamera keluar dari alkov | ✅ |
| Ending B (bookend luar rumah), ringkasan dan harga RM483,120 | ✅ |
| Frame hitam | Hanya 0.2 s terakhir (fade penutup, disengajakan) |
| Frame beku (≥ 0.5 s) | Tiada |
| Sambungan 4 bahagian render (frame 1082 / 2164 / 3246) | Lancar: perbezaan piksel di sempadan sama seperti frame sekeliling |
| Speed ramp | Smoothstep, tiada lompatan. Ramp baharu Wardrobe maks 0.31× setiap frame. Dialog pada 1.0× |
| Cover 9:16, 3:4, 4:5 | Hook penuh dalam ketiga-tiga crop, tanpa subtitle, JPEG kualiti maksimum daripada frame render tanpa mampatan (CRF 1) |

---

## 6. Jadual 20 label (masa dalam video akhir)

| # | Label | Masa | # | Label | Masa |
|---|---|---|---|---|---|
| 1 | PORCH | 0:30.69–0:32.99 | 11 | BILIK TIDUR 2 | 1:22.97–1:24.94 |
| 2 | BILIK KUCING | 0:36.35–0:38.65 | 12 | BILIK AIR 2 | 1:27.44–1:29.25 |
| 3 | **STOR** | 0:40.73–0:42.53 | 13 | RUANG MAKAN | 1:31.59–1:33.56 |
| 4 | TANDAS | 0:48.91–0:50.88 | 14 | DAPUR KERING | 1:35.91–1:38.20 |
| 5 | COURTYARD | 0:53.22–0:55.19 | 15 | DAPUR BASAH | 1:40.52–1:42.66 |
| 6 | RUANG TAMU | 0:59.72–1:02.02 | 16 | **PANTRY** | 1:48.68–1:50.31 |
| 7 | RUANG SOLAT | 1:04.37–1:06.51 | 17 | BILIK TIDUR UTAMA | 1:53.19–1:55.49 |
| 8 | BILIK AIR 3 | 1:09.48–1:11.28 | 18 | **WARDROBE** | 1:56.32–1:58.55 |
| 9 | BILIK TIDUR 3 | 1:14.46–1:16.43 | 19 | BILIK AIR 1 | 2:00.85–2:03.32 |
| 10 | RUANG KELUARGA | 1:18.70–1:20.67 | 20 | **MINI OFFICE** | 2:15.44–2:18.24 |

Label tebal ialah empat label yang ditambah dalam pembetulan ini.

---

## 7. Atribusi muzik (versi bermuzik sahaja)

> Music: "Chill Wave" Kevin MacLeod (incompetech.com)
> Licensed under Creative Commons: By Attribution 4.0
> https://creativecommons.org/licenses/by/4.0/

## 8. Nota

- Versi kedua kini **tanpa muzik dan tanpa SFX**, seperti diminta. Versi tanpa muzik V1 asal mengandungi SFX.
  - Selepas presenter selesai bercakap (0:28), audio versi ini senyap kerana footage asal tiada audio. Ini memberi ruang untuk muzik iklan.
- Audio asal presenter direkam pada 17 kbps dan hanya dikemas secara ringan, sama seperti V1 asal.
