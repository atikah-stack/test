# Aziz Demam — Revisi Hook (selepas Preview 3)

Hanya hook pembukaan berubah. Animasi, timing (0.15–4.10 s), footage dan semua keputusan Preview 3 yang lain kekal.

## Tipografi
| Baris | Teks | Font | Saiz (auto-fit) | Warna |
|---|---|---|---|---|
| 1 | DEMAM PON GAGAH | Montserrat ExtraBold 800 | 58 px | Putih |
| 2 | NAK HOUSE TOUR! | Montserrat Black 900 | 69 px | Kuning keemasan #FFD54A (sedia ada) |

- Kedua-dua baris di tengah; jarak antara baris 10 px (diukur pada piksel teks).
- Saiz dikira automatik ikut lebar kotak; tiada stretch/compress.
- Bayang lembut sedia ada dikekalkan.

## Kedudukan — kotak gable
- Kotak (anggaran, piksel bingkai 1080×1920): x 150–930, y 280–480, iaitu muka putih gable di bawah bumbung, di atas jalur gelap.
- Margin dalam 45 px. Teks sebenar: x 198–882, y 329–429; pusat blok y 379, pusat kotak y 380.
- Tangkapan skrin rujukan (kotak dan rujukan tipografi) tidak diterima dalam sesi; kotak ini anggaran daripada footage. Jika kotak tuan berbeza, beri koordinat/tangkapan semula dan saiz akan dikira semula automatik.

## Fail (`preview3_hook_revisi/`)
- `P1_hook_DEMAM_PON_GAGAH_v4.mp4`: preview hook 0–6 s dengan audio.
- `P1b_hook_zon_selamat_v4.mp4`: overlay zon selamat.
- `P1c_hook_kotak_gable_QC.mp4`: QC dengan kotak merah anggaran.
- `cover/`: 9:16, 4:5, 3:4, 1:1 (bingkai 1.10 s). `cover/alternatif_senyum_4.3s/`: alternatif.

## QC
- Lint: tiada amaran; kedua-dua baris dalam kotak (x dan y).
- Crop cover 1:1 (y 200–1280) dan 4:5 (y 150–1500): hook dalam bingkai dengan margin ≥ 120 px dari atas.
- Final render belum dibuat.
