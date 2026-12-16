# VIDEO TANAH AZIZ — LAPORAN FASA 2 (PRATONTON SUNTINGAN PENUH)

Lot PT 9324 · Kuala Semerak, Tok Bali · 6,081 KPS / 565 m²
Status: **PRATONTON — menunggu kelulusan.** Tiada render akhir dibuat.

## 1. Fail pratonton
| Fail | Nota |
|---|---|
| `renders/fasa2/TA-FASA2-PRATONTON-PENUH-v3-720x1280-25fps.mp4` | Salinan tontonan pantas (H.264 fast, CRF 18) |
| `renders/fasa2/TA-FASA2-PRATONTON-PENUH-v3-1080x1920-25fps.mp4` | Kualiti penuh (x264 slow, CRF 14), AAC 256k |
| v1, v2 | Versi dalaman lama (tidak ditimpa) |

Rakaman asal tidak diubah (`assets/src/` baca sahaja).

## 2. Tempoh potongan bersih akhir
**63.64 s (1591 bingkai @ 25 fps)**. Transkrip Fasa 1 = 62.56 s.
- Video ini lebih panjang kerana titik potong Fasa 1 memotong hujung perkataan ("kot", "Tok Bali", "Semerak", "Di mana"). Titik itu dibaiki pada aras gelombang.
- **"sejauh 900 meter sahaja" dibuang dari audio.** Jarak disahkan klien **600 m** (16/12). Ia dipaparkan sebagai grafik "600 m — Pantai Bisikan Bayu" sahaja. Suara tidak dijana atau diubah.
- Turut dibuang: "Ni." · "Di sini" · "So," · "Rugi tak dapat." · ulangan "pantai kat kawasan ni" · 3 jeda ≥ 0.5 s.
- Setiap potongan ada fade sin² 8 ms. Audio presenter berterusan di bawah syot dron.

## 3. Papan cerita (masa output)
| # | Masa | Syot | Grafik |
|---|---|---|---|
| 1 | 0.00–2.60 | Dron 144FC, push-in 1.00→1.05 | HOOK |
| 2 | 2.60–5.92 | Presenter, push-in 1.035 | HOOK (hingga 4.00, kedudukan sama) |
| 3 | 5.92–7.60 | Dron 1836 (tutup potongan 6.60) | — |
| 4–5 | 7.60–14.04 | Presenter (punch-in 1.06 pada 11.04) | Cip KUALA SEMERAK, TOK BALI |
| 6 | 14.04–18.92 | Presenter + panel dron 4B3E di belakang | Sempadan kuning dilukis progresif (reveal selepas hook) |
| 7–8 | 18.92–24.48 | Presenter 1.06 → 1.00 | PAKEJ TANAH + RUMAH / BERMULA / **RM388,000** |
| 9 | 24.48–28.64 | Dron 4B3E skrin penuh | Sempadan 5 bucu + label PT 9324 / 6,081 KPS / 565 m² |
| 10 | 28.64–34.16 | Dron DJI (D-Log digred) | KELUASAN RUMAH / BERMULA **1,400 KPS** |
| 11 | 34.16–36.28 | Presenter | + DESAIN BOLEH CUSTOM |
| 12 | 36.28–42.00 | Presenter 1.06 | (panel imej rujukan asal 36.28–39.10) |
| 13 | 42.00–44.56 | **Dron jalan-utama (akhir klip)** | **Landmark: 600 m Pantai Bisikan Bayu** (dijejak) |
| 14 | 44.56–49.56 | **Dron jalan-utama (awal klip, 0.75×)** | **Landmark: 500 m Jalan Utama Tok Bali** (dijejak) |
| 15 | 49.56–56.92 | Dron 4E71 | Kad kemudahan: 600 m · 500 m · 1 km Masjid · 1.5 km PETRON |
| 16 | 56.92–59.40 | Dron DJI | — |
| 17–19 | 59.40–63.64 | Presenter | CTA BERMINAT? / PM ABE SEKARANG! |

Lihat `qc/TA-F2-PAPAN-CERITA.jpg`.

## 4. Landmark Reveal (imej rujukan 9:16 baharu)
- **Sumber imej:** dilampirkan dalam chat. Ia belum muncul dalam senarai folder Drive (16/12). Imej digunakan sebagai rujukan reka bentuk dan geografi sahaja. Ia tidak dipaparkan, dijana semula atau dilanjutkan.
- **Padanan dengan semua klip dron (SIFT + RANSAC):**
  - Hanya `jalan-utama-ke-tanah` sepadan dengan jelas: bingkai 0–168, 17–34 inlier.
  - Klip lain: ≤ 14 inlier (tiada padanan).
- **Jalan Utama Tok Bali:**
  - Pin rujukan diunjur ke bingkai 48. Titik jatuh di tepi jalan utama, bersebelahan deretan kedai.
  - Dijejak KLT tempatan (bingkai 0–125, ≥ 382 inlier). Jitter median 0.12 px, p95 0.46 px.
- **Pantai Bisikan Bayu:**
  - Jalur pantai (pasir + gigi air) jelas kelihatan di bahagian atas akhir klip, sejajar dengan rujukan (pantai di timur laut).
  - Titik diletak pada jalur pasir dan dijejak pada bingkai 250–379 (jitter median 0.12 px).
  - Titik menunjuk jalur pantai itu, bukan satu kedudukan tepat pada pin rujukan.
- **PT 9324:** dipaparkan dengan sempadan yang dijejak dalam 4B3E (syot 6 dan 9). Lot tidak boleh ditanda dengan tepat dalam klip jalan-utama, jadi tiada penunjuk lot di sana.
- **Tidak ditanda (tidak disahkan):** Masjid Kuala Semerak dan PETRON. Jarak 1 km / 1.5 km dipaparkan dalam kad kemudahan sahaja, tanpa pin.
- **Reka bentuk label:**
  - Jarak: Montserrat Black, kuning #FFC83D. Nama: Montserrat SemiBold, putih.
  - Latar gelap lut sinar, ikon Lucide (waves / route), garis penunjuk nipis, titik kuning.
  - Turutan pendedahan: titik → garis → label.
  - Label pudar apabila titik menghampiri tepi bingkai.
- Fail: `qc/TA-F2-LANDMARK-PENGESAHAN.jpg`, `qc/jejak_kestabilan.json`.

## 5. Pengesahan jejak sempadan 4B3E
Data verteks Fasa 1A (GCP + KLT/homografi gabungan) digunakan. Tiada drift dikesan.

| Segmen | Bingkai | Jitter median | p95 | Maks |
|---|---|---|---|---|
| Panel 14.04–18.92 | 0–244 | 0.06 px | 0.18 | 0.40 |
| Skrin penuh 24.48–28.64 | 180–388 | 0.10 px | 0.24 | 0.43 |

Lukisan progresif 5 bucu, isi 18 %, cahaya lembut, garis 7 px, #FFC83D.

## 6. Grafik harga dan hartanah
- Harga bermula RM388,000 dipaparkan dengan pendedahan kiri→kanan pada 23.20 s, ketika "RM388,000" disebut.
- Harga tidak dikira naik dari 0. Ini untuk mengelakkan tangkapan skrin menunjukkan harga salah.
- Tajuk kad "PAKEJ TANAH + RUMAH" menjelaskan bahawa harga ini untuk pakej, bukan tanah sahaja.
- 6,081 KPS (utama) / 565 m² (sekunder). 1,400 KPS + DESAIN BOLEH CUSTOM.
- Fail: `qc/TA-F2-GRAFIK-HARGA-HARTANAH.jpg`, `qc/TA-F2-GRAFIK-KEMUDAHAN.jpg`, `qc/TA-F2-CTA.jpg`.

## 7. Hook dan thumbnail
- HOOK kekal 0.00–4.00 s pada kedudukan sama merentasi peralihan dron→presenter. Saiz diukur: x 109–971, y 318–462 (dalam zon selamat).
- Cover: `qc/TA-F2-COVER-THUMBNAIL.jpg`. Zon selamat 3:4 dan UI bawah ditunjukkan dalam `qc/TA-F2-COVER-ZON-SELAMAT.jpg`.

## 8. Masking
- Kad dan panel dikomposit di belakang presenter menggunakan matte RVM ResNet50 yang di-cache (`alpha_r50_full.mkv`).
- Fail: `qc/TA-F2-MASKING.jpg`, `qc/TA-F2-MASKING-ZOOM.jpg`.

## 9. Konsistensi subtitle
- 38 cue. Maksimum 2 baris (6 cue dua baris). Baris diimbangi (text-wrap: balance).
- Kotak teks: x 93–986 (termasuk stroke 7 px), y 1388–1499. Tiada pertindihan dengan hook, kad (y ≤ 714) atau CTA.
- Kata kunci kuning: frasa penuh diutamakan, contohnya "Masjid Kuala Semerak" dan "Petron Semerak".
- Fail: `qc/TA-F2-SUBTITLE-SEMUA.jpg`, `qc/subtitle_semakan.json`.

## 10. Penyegerakan A/V
- **Video ↔ audio:**
  - Satu EDL bingkai (`data/edl_v2.py`) untuk kedua-duanya.
  - Video 1591 bingkai = 63.640 s. Audio AAC 63.640 s.
  - Tiada anjakan; bibir selaras secara pembinaan.
- **Subtitle:**
  - Cue pada sempadan segmen EDL adalah tepat, kerana jeda diukur pada gelombang.
  - Cue dalaman dilaraskan ke permulaan suara selepas lembah tenaga (≤ ±0.30 s). Subtitle muncul 50 ms sebelum suara. Rujuk `work/f2/subsnap.json`.
  - Whisper (tanpa DTW) tidak cukup tepat untuk ukuran ms. Ia hanya digunakan untuk semakan kandungan.
- **Semakan kandungan Whisper pada audio akhir:**
  - Tiada "900".
  - "So," dan "Rugi tak dapat" telah dibuang.
  - Selebihnya sepadan dengan subtitle.
- **Audio:**
  - Rantaian: HPF 85 Hz → afftdn (angin) → EQ dialog → kompresor → loudnorm.
  - −14.3 LUFS, TP −1.4 dBFS, LRA 1.8.
  - Tiada muzik, tiada SFX.

## 11. Isu yang masih tinggal
1. **Kelulusan penjajaran tanah Fasa 1A** — sempadan lot PT 9324 masih menunggu pengesahan klien.
2. **Imej rujukan 9:16** belum ada dalam folder Drive. Salinan yang dilampirkan dalam chat telah digunakan.
3. **Jarak Masjid (1 km) dan PETRON (1.5 km)** diambil dari brief, bukan dari ucapan. Kedua-duanya tidak ditanda pada peta.
4. **Penunjuk pantai** menunjuk jalur pantai yang kelihatan, bukan titik tepat pin rujukan.
5. **Asap** kelihatan di latar presenter sekitar 28–36 s (asal rakaman).
6. **Ejaan subtitle:** sebutan "pata'" ditulis sebagai "pantai", dan "Abel/Abah" ditulis sebagai "Abe".
7. **Cover thumbnail** masih termasuk subtitle. Versi bersih boleh dijana semasa render akhir.

## 12. Aliran kerja pratonton (mulai sekarang)
`python3 data/f2_render.py <mula> <tamat> <nama> --preview` menghasilkan 720×1280, 25 fps, x264 fast.
- Overlay di-cache mengikut hash kandungan reka bentuk dan parameter bingkai (`work/f2/ovc/`). Grafik yang tidak berubah tidak dirender semula.
- Matte presenter (`alpha_r50_full.mkv`) dan data jejak (`VF_copy_4B3E.npy`, `track_landmark.json`) diguna semula.
- Pembetulan kecil dirender ikut segmen sahaja.
- 1080×1920 kualiti penuh hanya untuk kelulusan akhir.

## Skrip
`data/edl_v2.py`, `f2_audio.py`, `f2_subs.py`, `f2_subsnap.py`, `f2_render.py`, `f2_qc.py`, `f2_avsync.py`, `f2_verify.py`, `f2l_match.py`, `f2l_viz.py`, `f2l_local.py`, `f2l_global.py`, `f2l_track.py`, `design/f2_overlay.html`, `design/f2_cues.js`.
