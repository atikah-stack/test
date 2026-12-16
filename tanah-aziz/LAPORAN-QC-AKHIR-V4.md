# VIDEO TANAH AZIZ — LAPORAN QC AKHIR (V4)

**Fail:** `renders/fasa2/TA-FASA2-AKHIR-V4-1080x1920-25fps.mp4` (180 MB)

| Spesifikasi | Keputusan |
|---|---|
| Resolusi / nisbah | 1080 × 1920, 9:16 ✅ |
| Kadar bingkai | 25 fps, 1602 bingkai ✅ |
| Format | MP4, H.264 High (yuv420p, CRF 14, slow), AAC 256k 48 kHz, faststart ✅ |
| Tempoh | **64.08 s** (video = audio = 64.080 s) ✅ |
| Muzik / SFX | Tiada ✅ |

Render mengikut V4 yang diluluskan tanpa perubahan kreatif tambahan. Sumber yang diguna semula: matte presenter, data jejak sempadan dan landmark, dan 1014 overlay daripada cache.

## Semakan
| Perkara | Keputusan | Bukti |
|---|---|---|
| Aliran & rentak | 19 syot, susunan sama dengan V4. Setiap perubahan bingkai besar jatuh tepat pada titik potong yang dirancang (2.60, 6.60, 8.28, 24.92, 29.08, 34.60, 42.44, 45.00, 50.00, 57.36, 59.84). | `qc-v4/TA-F2-PAPAN-CERITA.jpg` |
| Pembingkaian & zum | Punch-in 100→108 % (2.60–6.60), punch-in 1.06 dan push-in kekal. Muka tidak dipotong. | `TA-F2-KINETIK.jpg`, `TA-F2-MASKING.jpg` |
| Tipografi | Montserrat sahaja, putih #FFFFFF / kuning #FFC83D. HOOK, SEMERAK KO? / TOK BALI KO?, harga, rumah (**DESIGN BOLEH CUSTOM**), landmark, kemudahan dan CTA semuanya konsisten. | `TA-F2-HOOK-SKRIN.jpg`, `TA-F2-GRAFIK-*.jpg`, `TA-F2-CTA.jpg` |
| Subtitle | 38 cue, maksimum 2 baris (6 cue dua baris), x 93–986, y 1388–1499. Tiada pertindihan dengan grafik. | `TA-F2-SUBTITLE-SEMUA.jpg`, `subtitle_semakan.json` |
| Audio | Audio asal presenter sahaja. −14.3 LUFS, puncak sebenar −1.4 dBFS, LRA 1.8. Tiada senyap > 0.8 s. "Ada tuan puan, ada ni" lengkap. "900 meter" tiada. | ebur128 / silencedetect |
| Penyegerakan A/V | Satu EDL bingkai untuk video dan audio. Tempoh sama tepat. Cue subtitle diselaraskan dengan onset suara. | `data/edl_v2.py`, `work/f2/subsnap.json` |
| Penjajaran grafik | Kad harga berpusat (pusat 539.5 / 540 px). Panel dron dikunci pada x = 540. | `TA-F2-GRAFIK-HARGA-HARTANAH.jpg` |
| Jejak sempadan | Jitter median 0.06–0.10 px, p95 ≤ 0.24 px. Tiada drift. | `qc-v4/jejak_kestabilan.json` |
| Jejak landmark | Jalan utama dan pantai: jitter median 0.12 px, p95 ≤ 0.46 px. | `TA-F2-LANDMARK-PENGESAHAN.jpg` |
| Zon selamat | Semua teks dalam x 96–984, y 260–1500. Hook muat dalam potongan thumbnail 3:4 (y 240–1680) dan jauh dari UI bawah (y > 1540). | `TA-F2-COVER-ZON-SELAMAT.jpg` |
| Maklumat hartanah | PT 9324 · Kuala Semerak, Tok Bali · 6,081 KPS / 565 m² · Pakej tanah + rumah bermula RM388,000 · Rumah bermula 1,400 KPS · 600 m Pantai Bisikan Bayu · 500 m Jalan Utama Tok Bali · 1 km Masjid Kuala Semerak · 1.5 km PETRON Semerak ✅ | — |
| Bingkai hilang / hitam / beku | 1602/1602 bingkai dibaca. blackdetect: tiada. freezedetect (0.5 s): tiada. Satu-satunya perubahan besar di luar titik potong (49.40 s) ialah pertukaran subtitle semasa dron bergerak; diperiksa bingkai demi bingkai, tiada glitch. | — |

## Nota baki (tidak menghalang)
- Asap kelihatan di latar presenter sekitar 28–36 s (asal rakaman).
- Thumbnail cover (`TA-F2-COVER-THUMBNAIL.jpg`, 3.00 s) termasuk subtitle.
- Jarak Masjid dan PETRON diambil dari brief. Kedua-duanya tanpa pin peta.
