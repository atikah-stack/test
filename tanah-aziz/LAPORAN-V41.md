# VIDEO TANAH AZIZ — V4.1 PEMBERSIHAN AUDIO (pratonton segmen)

Rujukan induk: V4 akhir (64.08 s). Visual V4 yang diluluskan tidak diubah. Hanya 3 segmen dirender (720×1280, 25 fps).

## Kaedah audit
- **Imbasan akustik:** seluruh audio yang dikekalkan diimbas untuk bunyi bersuara yang mantap (vokal atau nasal berpanjangan ≥ 160 ms, fluks spektrum rendah), dan untuk jeda ≥ 0.30 s.
- **Calon:** 20 calon ditemui. Setiap satu dikelaskan mengikut konteks, jeda di sekelilingnya dan transkripsi.
- **Ketepatan:** imbasan ini mengesan sendiri "err" sebelum Masjid (src 65.58–65.84), yang tidak dikesan oleh transkrip asal.
- **Bukan filler:** 15 calon ialah sebahagian daripada perkataan sebenar (contohnya "ribu", "bermula", "besar", "sini", "sekarang"), jadi ia dikekalkan.

## Filler dan jeda yang dibuang
| # | Jenis | Masa sumber | Masa V4 | Masa V4.1 | Tindakan |
|---|---|---|---|---|---|
| 1 | Jeda 0.51 s ("di Semerak, ‖ Tok Bali") | 13.71–14.22 | 13.39–13.90 | 13.39–13.70 | Dipendekkan kepada 0.31 s. Potongan pada 13.60 disembunyikan dengan langkah skala 1.06 → 1.03. |
| 2 | Filler **"Aa"** sebelum "Di mana kat sini" | 42.20–42.42 | 36.80–37.02 | dibuang (36.52) | Titik masuk 42.44, pada onset "Di". |
| 3 | Jeda 0.63 s ("kat sini ‖ memang") | 43.17–43.80 | 37.77–38.40 | 37.25–37.50 | Dipendekkan kepada 0.25 s. Potongan pada 37.44 disembunyikan dengan langkah skala 1.06 → 1.00. |
| 4 | Filler **"err"** ("akan jumpa ‖ err ‖ Masjid") | 65.56–65.86 | 53.43–53.73 | dibuang (52.44) | Titik masuk 65.88 (−54 dB). Jeda semula jadi kira-kira 0.24 s sebelum "Masjid". Potongan jatuh dalam syot dron, jadi tiada jump cut. |
| 5 | Filler **"Aa"** sebelum "Memang sangat comel" | 69.80–70.26 | 57.40–57.86 | dibuang (56.04) | Titik masuk 70.28. Potongan jatuh pada pertukaran syot dron DJI. |

**Dikekalkan (tidak pasti):** "mem(ang)" pada src 43.78–44.06. Ia mungkin satu sebutan "memang" penuh, jadi dikekalkan supaya dialog bermakna tidak terpotong.

## Pengesahan
- **Titik potong:** semua jatuh dalam senyap (≤ −56 dB) atau tepat pada onset perkataan ("Di" dan "Memang"). Fade 8 ms.
- **Transkripsi semakan (satu kelompok):** "Di mana kat sini memang banyak kemudahan tuan puan … jumpa Masjid Kuala Semerak dan kalau ke kanan akan jumpa Petron Semerak tuan puan. Memang sangat comel tuan puan." Tiada "aa" atau "err", dan tiada perkataan terpotong.
- **Audio:** −14.3 LUFS, TP −1.4 dBFS, LRA 1.7. Tiada muzik dan tiada SFX.

## Garis masa
**Tempoh baharu: 62.24 s (1556 bingkai)**, iaitu −1.84 s berbanding V4.
- Semua masa V4 dipetakan melalui masa sumber (`work/f2/peta_v4_v41.json`, `data/f41_remap.py`). Ini meliputi subtitle, kad, sempadan, landmark, kemudahan, CTA dan syot.
- Masa grafik dan subtitle relatif kepada ucapan tidak berubah.
- Pembetulan subtitle: sempadan "Di mana kat sini memang" / "banyak kemudahan" kini tepat pada onset "banyak" (37.80).

## Fail pratonton
- `TA-V41-BANDING-A-JEDA-SEMERAK.mp4`
- `TA-V41-BANDING-B-AA-JEDA-DIMANA.mp4`
- `TA-V41-BANDING-C-ERR-MASJID-AA-MEMANG.mp4`

Setiap satu memainkan V4 dahulu, kemudian V4.1, masing-masing dengan audionya sendiri. Bingkai pada setiap titik potong ada dalam `TA-V41-POTONGAN-BINGKAI.jpg`.
