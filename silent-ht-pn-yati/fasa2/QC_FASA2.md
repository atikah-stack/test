# QC Fasa 2 — Silent House Tour Pn. Yati (preview kelulusan, bukan render akhir)

Fail: `PREVIEW_FASA2_PN_YATI.mp4` — 104.00 s (1:44), 3120 bingkai, 1080×1920, 30 fps CFR. Tiada muzik, tiada SFX. Master asal tidak diubah.

## Keputusan semakan

| Semakan | Keputusan | Status |
|---|---|---|
| Spesifikasi | 1080×1920, 30/1 fps CFR (3120 bingkai), H.264 High, yuv420p, BT.709 julat TV, 16.47 Mbps, 214.2 MB | Lulus |
| Tempoh sebenar | 104.00 s (1:44); pelan 103.99 s | Lulus |
| Audio | aac 48000 Hz 2ch, trek senyap (puncak -91.0 dB). Tiada muzik, tiada SFX | Lulus |
| Master asal | Dibaca sahaja (fail baca-sahaja, sha256 tidak berubah); tidak ditimpa | Lulus |
| Retime | Mengikut PTS; masa master sentiasa maju; 4648 bingkai asli unik digunakan | Lulus |
| Interpolasi | Tiada optical flow. 2765 bingkai output = 1 bingkai asli; 355 bingkai (segmen ≥ 1.25×) = purata 2–8 bingkai asli (kesan bidai) | Lulus |
| Kelancaran ramp | Perubahan kelajuan maksimum 0.103× master sebingkai (Fasa 2 awal: 0.293); peralihan besar 0.65–1.2 s | Lulus |
| Had kelajuan | Efektif 1.0×–4.0× berbanding asal (had 4×) | Lulus |
| Frame pacing | 0 bingkai pendua/beku sebelum fade; beza median antara bingkai 7.02 | Lulus |
| Lonjakan gerakan | 10 bingkai pada 0:17.9–0:18.2: melalui pintu utama (jeriji hitam-putih dekat kamera); kandungan rakaman, dilembutkan dengan bidai 360° | Diterima |
| Zon selamat | Hook x 82–998 / y 300–512 (zon atas x 60–1020); info x 120–960 / y 1190–1531; 13 label x 120–960, y 330–1444 | Lulus |
| Masa overlay | Hook 0:00–0:04; info 0:04.2–0:08.3; label hanya selepas ruang didedahkan, kelajuan malar sepanjang label (sedikit ramp di hujung beberapa label) | Lulus |
| Kebolehbacaan | Teks putih dengan bayang lembut dan bayang jejari; diperiksa pada bingkai sebenar setiap label (lihat Label ruang) | Lulus |
| Konsistensi warna | Ruang Makan dan penutup dibetulkan; bilik berwarna tidak disentuh (lihat Warna) | Lulus |
| Pantulan jurukamera | Crop 1.08× tidak menyembunyikan pantulan; framing asal dikekalkan pada 4× | Diterima |

## Garis masa speed ramp (master → output)

| Master (s) | Babak | Master × | Efektif × | Output | Tempoh |
|---|---|---|---|---|---|
| 3.0–6.0 | Hook: fasad English Style dari laman | 0.75 | 1.5 | 0:00.0–0:04.0 | 4.00 s |
| 6.0–11.2 | Jalan ke porch (laman batu kerikil) | 0.9 | 1.8 | 0:04.0–0:09.8 | 5.82 s |
| 11.2–16.0 | PORCH | 0.75 | 1.5 | 0:09.8–0:16.2 | 6.40 s |
| 16.0–17.2 | Pintu utama (kaligrafi) | 0.75 | 1.5 | 0:16.2–0:17.8 | 1.57 s |
| 17.2–18.2 | Melalui pintu utama | 1.5 | 3.0 | 0:17.8–0:18.6 | 0.79 s |
| 18.2–22.4 | RUANG TAMU | 0.65 | 1.3 | 0:18.6–0:25.0 | 6.43 s |
| 22.4–25.7 | RUANG KELUARGA | 0.6 | 1.2 | 0:25.0–0:30.4 | 5.46 s |
| 25.7–27.2 | Pintu bilik utama | 1.5 | 3.0 | 0:30.4–0:31.6 | 1.20 s |
| 27.2–33.0 | BILIK TIDUR UTAMA | 0.75 | 1.5 | 0:31.6–0:39.4 | 7.70 s |
| 33.0–35.1 | Pintu bilik air (aluminium hitam) | 1.25 | 2.5 | 0:39.4–0:41.2 | 1.83 s |
| 35.1–38.0 | BILIK AIR 1 | 0.6 | 1.2 | 0:41.2–0:46.0 | 4.80 s |
| 38.0–39.0 | Pusing keluar bilik air | 0.75 | 1.5 | 0:46.0–0:47.3 | 1.34 s |
| 39.0–43.0 | Keluar bilik utama ke ruang keluarga | 1.5 | 3.0 | 0:47.3–0:50.2 | 2.87 s |
| 43.0–45.4 | RUANG MAKAN | 0.6 | 1.2 | 0:50.2–0:54.1 | 3.88 s |
| 45.4–48.4 | Koridor ke bilik tidur | 2.0 | 4.0 | 0:54.1–0:55.9 | 1.80 s |
| 48.4–50.5 | BILIK TIDUR 4 | 0.6 | 1.2 | 0:55.9–0:59.3 | 3.40 s |
| 50.5–51.3 | Pusing keluar bilik 4 | 1.0 | 2.0 | 0:59.3–1:00.1 | 0.85 s |
| 51.3–53.3 | Koridor & buka pintu bilik 3 | 1.5 | 3.0 | 1:00.1–1:01.6 | 1.49 s |
| 53.3–56.0 | BILIK TIDUR 3 | 0.6 | 1.2 | 1:01.6–1:06.0 | 4.44 s |
| 56.0–56.8 | Pusing keluar bilik 3 | 1.0 | 2.0 | 1:06.0–1:06.9 | 0.83 s |
| 56.8–58.2 | Pintu bilik air 2 | 2.0 | 4.0 | 1:06.9–1:07.8 | 0.86 s |
| 58.2–61.0 | BILIK AIR 2 | 0.6 | 1.2 | 1:07.8–1:12.3 | 4.52 s |
| 61.0–63.5 | Keluar & pintu bilik 2 | 1.5 | 3.0 | 1:12.3–1:14.2 | 1.90 s |
| 63.5–66.4 | BILIK TIDUR 2 | 0.6 | 1.2 | 1:14.2–1:18.9 | 4.78 s |
| 66.4–68.9 | Keluar ke ruang makan, masuk dapur | 1.0 | 2.0 | 1:18.9–1:21.6 | 2.63 s |
| 68.9–72.0 | RUANG DAPUR | 0.6 | 1.2 | 1:21.6–1:26.7 | 5.15 s |
| 72.0–74.4 | RUANG DOBI | 0.75 | 1.5 | 1:26.7–1:29.9 | 3.21 s |
| 74.4–76.0 | Pintu bilik air 3 | 1.5 | 3.0 | 1:29.9–1:31.2 | 1.27 s |
| 76.0–78.3 | BILIK AIR 3 | 0.6 | 1.2 | 1:31.2–1:35.0 | 3.79 s |
| 78.3–79.9 | Pusing keluar bilik air 3 | 0.75 | 1.5 | 1:35.0–1:37.1 | 2.14 s |
| 79.9–81.5 | Lalu dapur (lampu loket) | 1.5 | 3.0 | 1:37.1–1:38.3 | 1.14 s |
| 81.5–84.4 | Ruang makan ke ruang tamu | 2.0 | 4.0 | 1:38.3–1:39.9 | 1.64 s |
| 84.4–86.5 | PENUTUP: candelier ruang tamu | 0.5 | 1.0 | 1:39.9–1:44.0 | 4.08 s |

Peralihan kelajuan: smoothstep, panjang 0.35–1.2 s master mengikut saiz perubahan, ~70% dalam segmen yang lebih laju.

## Label ruang

| Ruang | Dimensi | Output | Tempoh | Efektif semasa label | y |
|---|---|---|---|---|---|
| PORCH | 18’ × 14’ | 0:10.3–0:15.9 | 5.60 s | 1.5–1.5× | 1290 |
| RUANG TAMU | 14’ × 14’ | 0:19.6–0:24.7 | 5.08 s | 1.3–1.3× | 1290 |
| RUANG KELUARGA | 16’ × 10’ | 0:25.7–0:30.0 | 4.33 s | 1.2–1.2× | 1290 |
| BILIK TIDUR UTAMA | 14’ × 14’ | 0:32.2–0:39.1 | 6.93 s | 1.5–1.5× | 1290 |
| BILIK AIR 1 | 8’ × 6’ | 0:41.5–0:45.7 | 4.17 s | 1.2–1.2× | 330 |
| RUANG MAKAN | 17’ × 11’ | 0:50.6–0:53.8 | 3.16 s | 1.2–1.31× | 1290 |
| BILIK TIDUR 4 | 11’ × 12’ | 0:56.1–0:59.1 | 2.99 s | 1.2–1.32× | 380 |
| BILIK TIDUR 3 | 11’ × 12’ | 1:01.9–1:05.9 | 4.00 s | 1.2–1.23× | 380 |
| BILIK AIR 2 | 5’ × 7’ | 1:08.3–1:12.1 | 3.82 s | 1.2–1.35× | 330 |
| BILIK TIDUR 2 | 11’ × 12’ | 1:14.6–1:18.8 | 4.17 s | 1.2–1.23× | 350 |
| RUANG DAPUR | 14’ × 12’ | 1:22.1–1:26.6 | 4.50 s | 1.2–1.2× | 1290 |
| RUANG DOBI | 5’ × 5’ | 1:27.3–1:29.8 | 2.53 s | 1.5–1.62× | 1290 |
| BILIK AIR 3 | 7’ × 5’ | 1:31.3–1:34.8 | 3.49 s | 1.2–1.35× | 330 |

## Pembetulan warna (tetingkap master)

| Master (s) | Ruang | Gain R | Gain B | Pendedahan |
|---|---|---|---|---|
| 18.3–22.4 | Ruang Tamu | 0.93 | 1.14 | 1.0 |
| 43.0–45.6 | Ruang Makan | 0.91 | 1.22 | 1.07 |
| 67.0–68.8 | Ruang makan (lalu ke dapur) | 0.95 | 1.09 | 1.0 |
| 84.4–86.6 | Penutup | 0.985 | 1.02 | 1.0 |
| 85.9–86.6 | Penutup (0.7 s akhir) | 0.97 | 1.05 | 1.0 |

## Pantulan jurukamera

Crop dinamik 1.08× (naik ~0.85 s semasa putaran, turun ~0.6 s) diuji: pantulan berada di tengah pintu kaca yang memenuhi bingkai, jadi crop tidak menyembunyikannya. Framing asal dikekalkan dengan speed ramp 4× (had maksimum). Dalam preview, bahagian pantulan (master 56.9–58.1 s) kini mengambil 0.70 s output pada 2.5–4.0× asal, dengan purata 6.3 bingkai asli sebingkai yang melembutkan butiran.

