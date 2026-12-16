# LAPORAN FASA 3C — Penggantian Hook

**Status:** PRATONTON 4 SAAT SAHAJA. Render penuh belum dibuat dan menunggu kelulusan. Versi 3 dan 3B dikekalkan; versi 3C menggunakan fail baharu `design/opening3c.html` dan `renders/fasa3c/`.

## 1. Rujukan — PERLU TINDAKAN

Screenshot "Banglo Bali Style" dan "Banglo Split-Level" **tidak sampai bersama mesej**. Ia juga tiada dalam folder Drive projek (yang hanya mengandungi video asal) dan tiada dalam repo.

Sebagai rujukan sementara, saya guna gaya hook "RUMAH / SPLIT LEVEL" daripada projek `banglo-video` dalam repo:

| Ciri | Nilai daripada `banglo-video` |
|---|---|
| Fon | Montserrat |
| Warna | Putih + kuning **#FFC83D** |
| Bayang | `0 4px 0 rgba(0,0,0,.35), 0 6px 28px rgba(0,0,0,.55)` |
| Line-height | 1.02 |

**Warna kuning, bayang dan nisbah saiz belum disampel dari screenshot sebenar.** Setelah screenshot dihantar, warna dan skala akan dipadankan. Warna hanya perlu ditukar pada satu pemboleh ubah (`--hooky`).

## 2. Tipografi (ukuran sebenar yang dirender)

| Baris | Fon | Saiz | Warna | Dakwat (x, y) |
|---|---|---|---|---|
| BANGLO MODERN CONTEMPORARY | Montserrat Bold 700, ls 0 | 39 px | #FFFFFF | x172–910, y441–468 (lebar 739) |
| JOM TOUR! | Montserrat Black 900, ls −.01em | 108 px | #FFC83D (sementara) | x218–857, y497–575 (lebar 640, tinggi 79) |

- "JOM TOUR!" kira-kira 2.8× lebih tinggi daripada baris 1, jadi ia jelas dominan.
- Baris 1 ialah baris terpanjang (26 aksara). Hanya saiznya dikecilkan supaya muat dalam lebar tengah yang selamat; baris 2 tidak dipengaruhi.
- Jarak antara baris: 4 px. Tiada regangan atau mampatan.

## 3. Kedudukan dan zon selamat

Semakan dibuat pada setiap bingkai (99 bingkai) menggunakan kotak sempadan alfa sebenar, termasuk bayang dan animasi.

| Item | Nilai |
|---|---|
| Kotak sempadan kesatuan | **x147–929, y423–606** |
| Bingkai yang melanggar kotak 2B (x60–930, y220–1440) | 0 |
| Had kanan TikTok (x960) | Lulus |
| IG/FB Reels (x35–1045, y≥220) | Lulus |
| Potongan 1:1 (y420–1500) | Lulus; bayang 3 px dari tepi atas, dakwat 21 px |
| Potongan 4:5 (y285–1635) | Lulus |

Hook berada di langit, di atas bumbung. Bahagian bawah dakwat "JOM TOUR!" berada pada y575, manakala puncak bumbung pada y≈626–637 dalam 0–4 s. Fasad tidak dilindungi.

## 4. Masa

| Item | Nilai |
|---|---|
| Hook | Tepat 0.00–4.00 s; kelihatan dari bingkai 0.04 hingga 3.96 |
| Masuk | Baris 1: 0.00–0.30 s; baris 2: 0.06–0.36 s (fade + skala halus 0.94→1, tiada lantunan) |
| Keluar | Fade-out 3.65–4.00 s |

Garis masa harga, spesifikasi dan label PORCH kekal seperti Fasa 3B (4.20 / 6.85 / 11.18 s).

## 5. Tidak berubah

- Speed ramp (plan4, 3:02.56)
- Harga dan maklumat hartanah
- 15 label bilik Pilihan A, termasuk kedudukan dan animasi
- Urutan one-take
- Tiada muzik, SFX atau audio

## 6. Fail (`renders/fasa3c/`)

| Fail | Kandungan |
|---|---|
| `SHT-FASA3C-HOOK-PRATONTON-0-4s-1080x1920-25fps.mp4` | Pratonton gerakan 4 s (H.264 High, CRF 14, 25 fps CFR, tanpa audio, 100 bingkai, 0 berulang) |
| `SHT-FASA3C-SKRIN-HOOK-1080x1920.png` | Tangkapan skrin resolusi penuh (t = 2.0 s) |
| `SHT-FASA3C-ZON-SELAMAT-HOOK-1080x1920.png` | Garis zon selamat dan kotak sempadan sebenar |
| `SHT-FASA3C-COVER-9x16-4x5-1x1.jpg` | Pratonton cover |
