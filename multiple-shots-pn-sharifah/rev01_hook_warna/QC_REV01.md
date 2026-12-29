# REVISION 01 — Pembetulan warna hook pembukaan (Pn Sharifah)
**Status:** 3 preview 4 s untuk kelulusan. Belum ada render akhir. Fail asal tidak diubah.

## Fail
| Fail | Kandungan |
|---|---|
| `PREVIEW_A_BRIGHT_NATURAL_C6A86F1B.mp4` | Versi A: cerah semula jadi |
| `PREVIEW_B_BRIGHT_CINEMATIC_C6A86F1B.mp4` | Versi B: cerah, sinematik premium |
| `PREVIEW_ALT_88972FAB.mp4` | Alternatif drone 88972FAB, dedahan dibetulkan (gred A) |
| `BANDING_SEBELUM_SELEPAS.jpg` | Asal vs A vs B vs 88972FAB, pada bingkai yang sama (sumber 2.0 s) |
| `MASK_FASAD_DIJEJAK.jpg` | Mask lembut fasad pada bingkai pertama dan terakhir |

**Spesifikasi setiap preview:**
- 1080×1920, 30 fps CFR, 120 bingkai, 4.00 s.
- H.264 High, BT.709 TV range, tanpa audio.
- Drone 25 fps pada 1.20× (1 bingkai sumber = 1 bingkai output; tiada interpolasi).

**Sumber:**
- C6A86F1B: 0.00–4.80 s.
- 88972FAB: 4.24–9.04 s (bahagian push-in).

## Hook — tidak diubah
| Perkara | Ukuran |
|---|---|
| Teks | "4 BILIK TIDUR, 4 BILIK AIR" / "SIAP ADA BILIK SOLAT!" |
| Baris 1 | Montserrat 800, #FFFFFF, 62 px, x 108–972, y 300–362 |
| Baris 2 | Montserrat 900, #FFC83D, 74.4 px, x 70–1010, y 378–452 |
| Bayang teks | Sama seperti Fasa 1 |
| Animasi | Sama: pop back-out 0.62 → 1.038 → 1; baris 1 pada 0.10 s, baris 2 pada 0.28 s; pudar + naik 12 px dari 3.55 hingga 4.00 s |
| **Satu-satunya perubahan** | Gradien gelap atas **30% → 13%** |

## Kaedah gred
Gred dibuat dalam linear-light, dengan nisbah luminans supaya hue/warna rumah kekal.

1. **Dedahan global** (A +0.68 EV, B +0.58 EV). Gain berkurang secara lembut pada piksel cerah supaya langit biru dan dinding putih tidak terlebih dedah.
2. **Mask fasad lembut, dijejak:**
   - Poligon pada bingkai pertama → transformasi similariti (aliran optik LK + RANSAC, ciri dalam kawasan rumah sahaja) → feather Gaussian σ 38 px.
   - Dalam mask, tambahan dedahan dikenakan **hanya pada bahagian gelap**: porch, pintu masuk, tingkap, trim coklat.
   - A +1.20 EV, B +1.07 EV.
3. **Bahu highlight lembut** di atas 72% linear; tiada klip.
4. **Angkat bayang + midtone** (toe), titik hitam dan putih kekal.
5. **Versi B sahaja:**
   - S-curve midtone ringan;
   - highlight hangat dan bayang sejuk yang sangat halus;
   - langit biru sedikit lebih dalam;
   - vinyet 6%.
6. **Vibrance:** A +14%, B +18%. Lebih pada warna pudar; warna rumah tidak ditukar.

## Ukuran QC (luma 0–255, purata 120 bingkai; dikira sebelum overlay)
| Versi | Fasad (purata) | Fasad (julat sepanjang gerakan) | Fasad p10 (bahagian gelap) | Seluruh bingkai | Hitam < 3% | Putih terklip | Langit | Ketepuan langit |
|---|---|---|---|---|---|---|---|---|
| C6A86F1B asal | 58.7 | 57.3–59.4 | 12.4 | 98.9 | 0.47% | 0.047% | 194 | 0.123 |
| **A Bright Natural** | **100.8** | 99.5–101.7 | 30.3 | 133.0 | 0.19% | 0.111% | 218 | 0.157 |
| **B Cinematic Premium** | **92.1** | 90.6–92.9 | 24.2 | 124.2 | 0.24% | 0.000% | 204 | 0.154 |
| 88972FAB asal | 73.5 | 64.7–83.2 | 15.8 | 71.3 | 2.89% | 0.000% | 173 | 0.110 |
| **88972FAB gred A** | **124.8** | 114.1–135.7 | 37.6 | 106.8 | 0.77% | 0.020% | 208 | 0.149 |

**Tafsiran:**
- **Fasad lebih cerah:**
  - C6A86F1B: +72% (A) dan +57% (B).
  - Bahagian paling gelap (p10) naik 2–2.4×, jadi porch, tangga dan corak pintu kini kelihatan.
- **Tiada hitam hancur:** piksel hitam berkurang berbanding asal.
- **Highlight dan langit:**
  - Highlight terklip ≤ 0.11% (A) / 0% (B).
  - Langit kekal biru; ketepuan naik sedikit, tidak pudar.
- **Konsisten sepanjang gerakan kamera:**
  - Fasad C6A86F1B berubah ±1 unit sahaja sepanjang 4 s.
  - Pada 88972FAB, kecerahan naik secara semula jadi kerana kamera turun mendekati dinding putih dan pokok keluar dari bingkai. Perubahan yang sama ada dalam footage asal; nisbah gred kekal tetap.

## Nota
- C6A86F1B: tin cat/beg kecil di porch dikekalkan (tiada pembuangan objek).
- 88972FAB: hujung kereta kelihatan di tepi kiri bawah ~1.5 s pertama. Hook berada di atas pokok gelap, jadi teks paling mudah dibaca.
- Versi A: di bahagian awan paling putih, baris 1 (putih) bergantung pada bayang teks. Masih jelas pada skrin telefon.
