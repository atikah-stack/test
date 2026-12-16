# LAPORAN FINAL — Silent House Tour, Pn. Siti Madieha

**Fail:** `renders/final/SHT-FINAL-PN-SITI-MADIEHA-1080x1920-25fps.mp4` (tidak di-commit)

## Spesifikasi (disahkan dengan ffprobe)

| Item | Nilai |
|---|---|
| Codec | H.264 High, CRF 14, preset slow, faststart |
| Resolusi | 1080 × 1920 (9:16) |
| Kadar bingkai | 25 fps CFR |
| Format warna | yuv420p, BT.709, julat TV |
| Durasi | **182.56 s (3:02.56)**, 4564 bingkai |
| Kadar bit | ~16.7 Mbps |
| Audio | **Tiada trek audio** |

- Tiada interpolasi, frame blending, crop, penstabilan atau gred warna.
- Setiap bingkai dipilih terus dari fail asal: 0 bingkai berulang, langkah sumber 1–5 bingkai.
- Fail asal tidak berubah (SHA-256 `2bf3d78f…b1d3`).

## Kandungan

| Masa (s) | Elemen |
|---|---|
| 0.00–4.00 | Hook 3D: "BANGLO MODERN CONTEMPORARY" (Montserrat Bold 39 px, putih) / "JOM TOUR!" (Montserrat Black 122 px, #FFC83D) |
| 4.20–6.60 | HARGA ASAS BERMULA / RM378K |
| 6.85–10.90 | PN. SITI MADIEHA · Kok Lanas, Kelantan · 2,289 KPS · 5 Bilik Tidur · 3 Bilik Air (ikon Lucide) |
| 11.18 → | 15 label bilik Pilihan A (masa mengikut `work/overlay_plan4.json`) |

Rentetan label bilik: PORCH, RUANG TAMU, RUANG MAKAN, BILIK TIDUR UTAMA, BILIK AIR 1, BILIK TIDUR 2, BILIK AIR 2, BILIK TIDUR 3, RUANG KELUARGA, BILIK TIDUR 4, BILIK TIDUR 5, BILIK AIR 3, RUANG DAPUR, RUANG DOBI, RUANG STOR.

Speed ramp mengikut plan4, iaitu strategi 2C dengan hero fasad 1x selama 6 s.

## Semakan kualiti

- Zon selamat: 1757 bingkai yang mempunyai overlay disemak menggunakan kotak alfa sebenar (termasuk bayang dan animasi). **0 bingkai** melanggar kotak x60–930, y420–1440. Kotak ini merangkumi TikTok, IG Reels, FB Reels, 1:1 dan 4:5.
- Tiada pertindihan antara opening dan label bilik (0 bingkai bertindih).
- Helaian kenalan `SHT-FINAL-HELAIAN-KENALAN.jpg` memaparkan 3 peringkat opening dan 15 label bilik, satu bingkai di tengah tempoh setiap label.

## Nota

Kuning hook (#FFC83D) diambil dari gaya hook "SPLIT LEVEL" dalam projek `banglo-video`. Screenshot rujukan Bali / Split-Level tidak sampai ke sesi ini. Pengguna meluluskan rupa ini sebelum render.
