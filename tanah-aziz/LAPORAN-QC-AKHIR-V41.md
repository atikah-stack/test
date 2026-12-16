# VIDEO TANAH AZIZ — LAPORAN QC AKHIR (V4.1)

**Fail:** `renders/fasa2/TA-FASA2-AKHIR-V4.1-1080x1920-25fps.mp4` (178 MB)
Fail V4 asal tidak disentuh: `TA-FASA2-AKHIR-V4-1080x1920-25fps.mp4`.

| Spesifikasi | Keputusan |
|---|---|
| Resolusi / nisbah | 1080 × 1920, 9:16 ✅ |
| Kadar bingkai | 25 fps, 1556 bingkai ✅ |
| Format | MP4, H.264 High (yuv420p, CRF 14, slow), AAC 256k 48 kHz, faststart ✅ |
| Tempoh | **62.24 s** (video = audio = 62.240 s). V4 = 64.08 s, jadi 1.84 s lebih pendek ✅ |
| Muzik / SFX | Tiada ✅ |

## Pembersihan audio V4.1 (diluluskan)
| Perkara | Masa sumber | Tindakan |
|---|---|---|
| "Aa" | 42.20–42.42 | Dibuang |
| "err" (sebelum "Masjid") | 65.56–65.86 | Dibuang |
| "Aa" | 69.80–70.26 | Dibuang |
| Jeda "berada \| di Semerak" | 13.71–14.22 | 0.51 s dipendekkan kepada 0.31 s |
| Jeda "kat sini \| memang" | 43.17–43.80 | 0.63 s dipendekkan kepada 0.25 s |
| "mem(ang)" yang tidak pasti | — | Dikekalkan |

Setiap titik potong jatuh dalam senyap atau tepat pada onset perkataan. Satu transkripsi kelompok mengesahkan tiada lagi "aa" atau "err". Semua elemen visual V4 kekal; masa grafik dan subtitle dipetakan semula dengan `work/f2/peta_v4_v41.json`.

## Semakan
| Perkara | Keputusan | Bukti |
|---|---|---|
| Aliran & rentak | 19 syot, susunan sama dengan V4. Setiap perubahan bingkai besar jatuh pada potongan yang dirancang (2.60, 6.60, 8.28, 24.72, 28.88, 34.40, 41.56, 44.12, 49.12, 56.04, 58.00). Perubahan di 48.52 ialah pertukaran subtitle semasa gerakan dron, bukan glitch. | `qc-v41/TA-F2-PAPAN-CERITA.jpg` |
| Pembingkaian & zum | Punch-in 100→108 %, punch-in 1.06 dan push-in kekal seperti V4. Muka tidak dipotong. | `TA-F2-KINETIK.jpg`, `TA-F2-MASKING.jpg` |
| Tipografi | Montserrat, putih/kuning. HOOK, SEMERAK KO? / TOK BALI KO?, RM388,000, 1,400 KPS + DESIGN BOLEH CUSTOM, landmark, kemudahan dan CTA. | `TA-F2-HOOK-SKRIN.jpg`, `TA-F2-GRAFIK-*.jpg`, `TA-F2-CTA.jpg` |
| Subtitle | 38 cue, maksimum 2 baris (6 cue dua baris), x 93–986, y 1388–1499. Tiada pertindihan dengan grafik. | `TA-F2-SUBTITLE-SEMUA.jpg`, `subtitle_semakan.json` |
| Audio | Audio asal presenter sahaja. −14.3 LUFS, puncak −1.4 dBFS, LRA 1.7. Tiada senyap > 0.8 s. | ebur128 / silencedetect |
| Penyegerakan A/V | Satu EDL bingkai untuk video dan audio; tempoh sama tepat. | `data/edl_v2.py` |
| Penjajaran grafik | Kad harga berpusat; panel dron dikunci pada x = 540. | `TA-F2-GRAFIK-HARGA-HARTANAH.jpg` |
| Jejak sempadan / landmark | Data jejak sama dengan V4: sempadan median 0.06–0.10 px (p95 ≤ 0.24), landmark median 0.12 px (p95 ≤ 0.46). | `qc-v4/jejak_kestabilan.json` |
| Zon selamat | Semua teks dalam zon selamat; hook muat dalam potongan thumbnail 3:4. | `TA-F2-COVER-ZON-SELAMAT.jpg` |
| Maklumat hartanah | PT 9324 · Kuala Semerak, Tok Bali · 6,081 KPS / 565 m² · Pakej tanah + rumah bermula RM388,000 · Rumah bermula 1,400 KPS · 600 m Pantai Bisikan Bayu · 500 m Jalan Utama Tok Bali · 1 km Masjid Kuala Semerak · 1.5 km PETRON Semerak. Tiada "900 meter". | papan cerita |
| Bingkai hilang / hitam / beku | blackdetect, freezedetect: tiada. Tiada bingkai gelap. | ffmpeg |

**Status: LULUS — sedia untuk diterbitkan.**
