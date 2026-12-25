# QC — Full Motion Preview V2 · Silent House Tour Pn. Yati

Preview untuk kelulusan, **bukan render akhir**.

Fasa 2B (pembuangan objek) **dibatalkan sepenuhnya**. Preview ini dibina semula daripada enjin Fasa 2 asal tanpa sebarang tampalan, pembuangan objek atau inpainting. Semua objek, perabot dan keadaan rumah kekal seperti dalam footage asal.

## Fail
| Fail | Isi |
|---|---|
| `PREVIEW_V2_PN_YATI.mp4` | Preview penuh 1:44 |
| `HOOK_V2_4s.mp4` | Hook 4 s (120 bingkai) |
| `HOOK_V2_4s_zon_selamat.mp4` | Hook dengan panduan zon selamat |
| `HOOK_V2_SCREENSHOT.jpg` | Tangkapan hook pada pose akhir (2.0 s) |
| `HOOK_V2_ZON_SELAMAT.jpg` | Tangkapan dengan zon platform, zon hook, potongan kulit 3:4 dan sempadan teks yang diukur |
| `STORYBOARD_V2.jpg` | 33 babak dengan masa output dan kelajuan |
| `qc_v2.json` | Data QC mentah |
| `tools/` | `ov.html`, `events.py` (hook baharu), `storyboard.py` |

## Hook baharu (satu-satunya perubahan)

| Perkara | Nilai | Status |
|---|---|---|
| Teks | Dua baris sahaja: `POV: TUAN RUMAH DAH` / `TAK SABAR NAK RAYA!`. Tiada teks lain, tiada emoji | Lulus |
| Baris 1 | Montserrat ExtraBold (800), putih #FFFFFF, 66 px | Lulus |
| Baris 2 | Montserrat Black (900), kuning #FFC83D, 74 px (**+12%** daripada baris 1) | Lulus |
| Saiz maksimum | Dihadkan oleh panjang baris 2: 74 px = 926 px lebar, hampir penuh zon hook 960 px | Lulus |
| Kadar bentuk | Tiada scaleX, jarak huruf normal (0), tiada regangan atau mampatan | Lulus |
| Susun atur | Tengah; jarak antara baris 14 px; blok y 300–457 | Lulus |
| Latar | Tiada kotak hitam; bayang teks lembut dan bayang jejari yang lutsinar di tepi | Lulus |
| Animasi | Pop-up dengan lantunan halus (skala 0.62 → 1.038 → 1.00): baris 1 0.10–0.65 s, baris 2 0.28–0.83 s; pudar keluar 3.55–4.00 s | Lulus |
| Tempoh | Tepat 4.0 s (output 0:00.0–0:04.0, 120 bingkai). Info hartanah bermula 0:04.2 seperti dahulu | Lulus |
| Zon selamat | Baris 1 x 114–966, baris 2 x 77–1003 (dalam zon hook x 60–1020, bebas butang platform). Semasa lantunan, puncak 1.038× tetap dalam x 60–1020 | Lulus |
| Kulit 3:4 (grid profil TikTok/IG) | Potongan y 240–1680; hook y 300–457 kekal penuh dalam potongan | Lulus |
| Fasad | Bumbung bermula ~y 620, di bawah hook; fasad penuh kelihatan | Lulus |

## Bahagian lain (tidak diubah)

| Semakan | Keputusan | Status |
|---|---|---|
| Bandingan dengan preview Fasa 2 | Bingkai 0:04.0–1:44.0 hampir sama bingkai demi bingkai: PSNR minimum 45.2 dB, median identik, 0 bingkai < 40 dB. Hanya hook yang berbeza | Lulus |
| Speed ramp, urutan ruang, ukuran ruang, info hartanah, label, gred warna, pergerakan kamera, transisi, penutup | Enjin, pelan dan tetapan Fasa 2 yang sama digunakan | Lulus |
| Spesifikasi | 1080×1920 (9:16), 30/1 fps CFR, 3120 bingkai, H.264 High, yuv420p, BT.709 julat TV, 16.48 Mbps, 214.2 MB | Lulus |
| Tempoh | 104.00 s (1:44) | Lulus |
| Audio | AAC 48 kHz stereo, trek senyap (puncak −91 dB). Tiada muzik, tiada SFX | Lulus |
| Retime | Mengikut PTS, sentiasa maju, 4648 bingkai asli; tiada interpolasi optical flow | Lulus |
| Frame pacing | 0 bingkai pendua/beku; perubahan kelajuan maksimum 0.10× sebingkai; kelajuan 1.0×–4.0× asal | Lulus |
| Lonjakan gerakan | 0:17.9–0:18.2 semasa melalui pintu utama (kandungan rakaman, sama seperti Fasa 2) | Diterima |
| Pantulan jurukamera | Framing asal dikekalkan (sama seperti Fasa 2) | Diterima |
| Master asal | Baca sahaja; sha256 `8159bdf17962f91e…` tidak berubah | Lulus |
| Preview Fasa 2 sebelum ini | `fasa2/PREVIEW_FASA2_PN_YATI.mp4` dikekalkan; sha256 `50c883e1059bf110…` tidak berubah | Lulus |

## Garis masa label (tidak berubah)

PORCH 0:10.4 · RUANG TAMU 0:19.6 · RUANG KELUARGA 0:25.7 · BILIK TIDUR UTAMA 0:32.2 · BILIK AIR 1 0:41.5 · RUANG MAKAN 0:50.7 · BILIK TIDUR 4 0:56.1 · BILIK TIDUR 3 1:01.9 · BILIK AIR 2 1:08.3 · BILIK TIDUR 2 1:14.6 · RUANG DAPUR 1:22.1 · RUANG DOBI 1:27.3 · BILIK AIR 3 1:31.3
