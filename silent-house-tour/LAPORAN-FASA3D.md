# LAPORAN FASA 3D — Penghalusan Akhir Hook

**Status:** PRATONTON 4 SAAT SAHAJA. Render penuh belum dibuat dan menunggu kelulusan. Versi 3C dikekalkan; versi 3D menggunakan fail baharu `design/opening3d.html`.

## Perubahan (hanya satu)

| Item | 3C | 3D |
|---|---|---|
| "BANGLO MODERN CONTEMPORARY" (Montserrat Bold 700, putih) | 39 px | 39 px (tidak berubah) |
| "JOM TOUR!" (Montserrat Black 900) | 108 px, dakwat 640 × 79 | **122 px (+13%)**, dakwat 723 × 89 (x176–898, y498–586) |

Kedudukan, jajaran tengah, jarak baris (4 px), bayang, animasi dan masa (tepat 0–4 s) tidak berubah. Kini lebar "JOM TOUR!" (723 px) hampir sama dengan baris 1 (739 px), jadi kedua-dua baris lebih seimbang.

## Warna dan rujukan

Screenshot Bali Style / Split-Level masih **tidak sampai** ke sesi ini. Tiada fail imej baharu diterima, dan lampiran dalam mesej tidak sampai ke sesi kod.

Kuning masih **#FFC83D (sementara)**, diambil dari gaya hook "RUMAH / SPLIT LEVEL" dalam projek `banglo-video`. Nisbah saiz juga belum dipadankan dengan piksel rujukan sebenar.

## Zon selamat (99 bingkai, kotak alfa sebenar termasuk bayang dan animasi)

| Semakan | Keputusan |
|---|---|
| Kotak sempadan kesatuan | **x147–929, y423–618** |
| Kotak 2B (x60–930, y220–1440) | 0 bingkai melanggar |
| Had kanan TikTok (x960) | Lulus (margin 31 px) |
| IG/FB Reels | Lulus |
| Potongan 1:1 (y420–1500) | Lulus |
| Potongan 4:5 (y285–1635) | Lulus |
| Puncak bumbung sebenar (diukur setiap bingkai) | Minimum y626 pada 3.96 s, ketika hook hampir hilang |

Jarak dari bahagian bawah dakwat "JOM TOUR!" (y586) ke puncak bumbung ialah ≥ 40 px; tepi bayang yang lembut berhenti pada y618.

Pada +15% (124 px), kotak hanya bertambah 2 px. Saya pilih 122 px supaya ruang di atas bumbung kekal selesa.

## Fail (`renders/fasa3d/`)

| Fail | Kandungan |
|---|---|
| `SHT-FASA3D-HOOK-PRATONTON-0-4s-1080x1920-25fps.mp4` | H.264 High, CRF 14, 25 fps CFR, 100 bingkai, tanpa audio, 0 bingkai berulang |
| `SHT-FASA3D-SKRIN-HOOK-1080x1920.png` | Tangkapan skrin resolusi penuh (t = 2.0 s) |
| `SHT-FASA3D-ZON-SELAMAT-HOOK-1080x1920.png` | Semakan zon selamat |
| `SHT-FASA3D-COVER-9x16-4x5-1x1.jpg` | Pratonton cover |
