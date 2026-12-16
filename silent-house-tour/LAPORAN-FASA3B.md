# LAPORAN FASA 3B — Penghalusan Tipografi Hook

**Status:** PRATONTON SAHAJA. Render penuh belum dibuat dan menunggu kelulusan. Versi Fasa 3 (`design/opening.html`, `renders/fasa3/`) dikekalkan tanpa perubahan; versi 3B menggunakan fail baharu `design/opening3b.html` dan `renders/fasa3b/`.

## 1. Warna kuning — PERLU TINDAKAN

Imej rujukan "NAK HOUSE TOUR!" **tidak sampai bersama mesej** dan tiada dalam repo, jadi warna belum dapat disampel.

- Warna sementara yang digunakan ialah **#FFD43B**. Ini kuning korporat yang sama dengan video house tour MI sebelum ini (cerah, bukan oren, mustard atau champagne).
- Sebagai perbandingan, imej rujukan lain dalam repo ("2 TINGKAT?", `kolam-minta-besar/assets/img/ref-hook.jpg`) disampel pada median **#EDC55C**, iaitu lebih pudar.
- Setelah imej dihantar, warna akan disampel terus dari piksel teks dan ditukar pada satu pemboleh ubah sahaja (`--hooky`). Tiada perubahan lain diperlukan.

## 2. Saiz — +20% tidak muat dalam zon selamat

Pada +20% (baris 1 = 51.6 px, baris 2 = 57.6 px), baris 2 selebar 860 px. Bersama bayang, kotaknya ialah x93–987. Ini melepasi had kanan kotak 2B (x930) dan juga had rasmi TikTok (x960).

Mengikut arahan ("use the largest possible proportional size that fits"), dua saiz maksimum disediakan:

| Pilihan | Baris 1 (putih) | Baris 2 (kuning) | Kenaikan | Kotak sempadan sebenar (termasuk bayang & animasi) | Had yang dipenuhi |
|---|---|---|---|---|---|
| **A (disyorkan, patuh 2B)** | Montserrat Black 900, 44.6 px | Montserrat Black 900, 49.8 px | +3.7% | x151–929, y441–570 | Kotak 2B x60–930 (0/99 bingkai melanggar) |
| B (had rasmi platform) | Montserrat Black 900, 48.2 px | Montserrat Black 900, 53.8 px | +12% | x121–959, y443–578 | TikTok x≤960, IG/FB x≤1045 (lulus); kotak 2B x≤930 tidak lulus |

Tentang Pilihan B:

- Rizab kanan 150 px dalam kotak 2B ialah rizab tambahan kami sendiri untuk lajur butang kanan, yang terletak di bahagian bawah skrin.
- Pada ketinggian hook (y 440–580), tiada butang platform.
- Pilihan B tetap dalam had TikTok rasmi (kanan 120 px), tetapi tidak memenuhi minimum Fasa 2B yang ditetapkan.

Tipografi lain:

- Kedua-dua baris kini Montserrat Black 900, tanpa regangan atau mampatan.
- Jarak huruf: baris 1 .01em, baris 2 0.
- Nisbah baris 1 : baris 2 = 0.896, jadi baris 2 lebih dominan (lebih besar dan berwarna kuning).
- Jarak baris: line-height 1.10 + 6 px.
- Kedudukan dijajarkan ke tengah.
- Bayang lembut dikekalkan (sama seperti Fasa 3).

## 3. Kedudukan

Hook berada di zon langit, di atas puncak bumbung. Ruang kosong antara bawah hook (y570) dan puncak bumbung (y≈620–637 dalam 0–4 s) ialah kira-kira 50 px, jadi fasad tidak dilindungi.

Dalam potongan 1:1 (y420–1500), bayang bermula 21 px dari tepi atas. Hook masih penuh kelihatan, tetapi tidak boleh dinaikkan lagi.

## 4. Garis masa baharu (s output)

| Peringkat | Sebelum (Fasa 3) | Fasa 3B |
|---|---|---|
| Hook | 0.30–3.60 | **0.00–4.00**: masuk 0.30 s (baris 2 +0.06 s), statik ~3.3 s, fade-out 0.35 s (3.65–4.00) |
| Harga | 3.85–6.50 | 4.20–6.60 |
| Lokasi + spesifikasi | 6.75–10.85 | 6.85–10.90 |
| Label PORCH | 11.18–16.18 | 11.18–16.18 (tidak berubah) |

- Tiada pertindihan. Bingkai pertama/terakhir yang kelihatan: hook 0.04–3.96, harga 4.24–6.56, spesifikasi 6.88–10.88, PORCH 11.20–16.16.
- Bahagian bawah dakwat "RM378K" (y563) kekal di atas puncak bumbung hingga harga hilang.
- Speed ramp, plan4, label bilik Pilihan A, dimensi, maklumat hartanah dan urutan one-take tidak diubah.
- Durasi penuh kekal **182.56 s (3:02.56)**.

## 5. Fail (`renders/fasa3b/`)

| Fail | Kandungan |
|---|---|
| `SHT-FASA3B-OPENING-A-PRATONTON-0-17s-1080x1920-25fps.mp4` | Pratonton gerakan, Pilihan A |
| `SHT-FASA3B-OPENING-B-PRATONTON-0-17s-1080x1920-25fps.mp4` | Pratonton gerakan, Pilihan B |
| `SHT-FASA3B-SKRIN-HOOK-A/B-1080x1920.png` | Tangkapan skrin resolusi penuh (t = 2.0 s) |
| `SHT-FASA3B-ZON-SELAMAT-HOOK-A/B-1080x1920.png` | Garis zon selamat dan kotak sempadan sebenar |
| `SHT-FASA3B-COVER-9x16-4x5-1x1-A/B.jpg` | Pratonton cover 9:16, 4:5 dan 1:1 |
| `SHT-FASA3B-ANIMASI-HOOK-A.jpg` | Jujukan animasi masuk dan keluar (0.04 → 4.00 s) |

Spesifikasi MP4: H.264 High, CRF 14, 1080×1920, 25 fps CFR, tanpa audio, 425 bingkai, 0 bingkai berulang.
