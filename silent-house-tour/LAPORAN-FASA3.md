# LAPORAN FASA 3 — Opening Hook & Maklumat Hartanah (Pakej Kelulusan)

**Projek:** Silent House Tour — Pn. Siti Madieha
**Status:** PRATONTON OPENING SAHAJA. Render produksi penuh/akhir **belum** dibuat dan menunggu kelulusan.

## 1. Fail yang dihantar (`renders/fasa3/`)

| Fail | Kandungan |
|---|---|
| `SHT-FASA3-OPENING-PRATONTON-0-17s-1080x1920-25fps.mp4` | Pratonton gerakan opening penuh (0–17 s output): hook → harga → lokasi + spesifikasi → label Porch |
| `SHT-FASA3-SKRIN-01-HOOK.png` | Tangkapan skrin sebenar dari MP4, t = 2.20 s |
| `SHT-FASA3-SKRIN-02-HARGA.png` | t = 5.40 s |
| `SHT-FASA3-SKRIN-03-LOKASI-SPESIFIKASI.png` | t = 9.40 s |
| `SHT-FASA3-SKRIN-04-LABEL-PORCH.png` | t = 13.50 s (label Pilihan A tidak berubah) |
| `SHT-FASA3-ZON-SELAMAT.jpg` | Helaian semakan zon selamat dan kotak sempadan sebenar |
| `SHT-FASA3-THUMB-9x16-1080x1920.jpg`, `-4x5-1080x1350.jpg`, `-1x1-1080x1080.jpg` | Thumbnail kulit dari bingkai hook sebenar |

Spesifikasi MP4: H.264 High, CRF 14, 1080×1920, 25 fps CFR, yuv420p BT.709, **tanpa audio**. 425 bingkai, 0 bingkai berulang, tiada interpolasi, crop atau penstabilan. Semua bingkai dipilih terus dari fail asal (`raw-original.mov`, SHA-256 tidak berubah).

## 2. Garis masa opening (dikemas kini, plan4)

Hanya bahagian eksterior diubah. Hero fasad dipanjangkan pada 1x (src 0–6 s, sebelum ini 0–3.5 s) supaya hook dan harga duduk di atas langit yang tenang. Selepas itu kamera bergerak pada 3x ke porch, kemudian 1x di porch. Tiada potongan, freeze frame atau peralihan buatan.

| Peringkat | Muncul → hilang (s output) | Masa asal | Kelajuan | Zon |
|---|---|---|---|---|
| 1. Hook | 0.30 → 3.60 (papar penuh ±3.0 s, fade-out 0.35 s) | 0.3–3.6 | 1x | Langit, tengah |
| 2. Harga | 3.85 → 6.50 | 3.85–~6.7 | 1x → ramp | Langit, tengah |
| 3. Lokasi + spesifikasi | 6.75 → 10.85 | ~6.9–13.7 | 3x → 1x | Kiri bawah, lajur label bilik |
| 4. Label PORCH | 11.18 → 16.18 | 14.0–~18.9 | 1x | x120 y1140 (Pilihan A) |

Jurang antara peringkat ialah 0.25–0.33 s. Tiada dua peringkat bertindih, dan semua maklumat hilang sebelum label Porch muncul.

## 3. Durasi

| Versi | Durasi |
|---|---|
| 2C (plan3) | 180.08 s (3:00.08) |
| **Fasa 3 (plan4)** | **182.56 s (3:02.56)**, +2.48 s kerana hero fasad 1x yang lebih panjang |

Selepas porch (src ≥ 18 s), strategi speed ramp 2C kekal. Masa 14 label bilik yang lain dianjak +2.48 s secara automatik dan disahkan semula (`work/overlay_plan4.json`). Semua kekal di dalam ruang masing-masing, tiada pertindihan, dan setiap label dipapar ≥ 3 s.

## 4. Tipografi (ukuran sebenar yang dirender, piksel 1080×1920)

| Elemen | Fon | Saiz CSS | Warna | Kotak dakwat sebenar (x, y) | Lebar × tinggi dakwat |
|---|---|---|---|---|---|
| Hook baris 1 "BANGLO 5 BILIK TIDUR" | Montserrat ExtraBold 800, ls .02em | 43 px | Putih #FFFFFF | x272–808, y455–486 | 537 × 32 |
| Hook baris 2 "SYURGA KELUARGA BESAR!" | Montserrat Black 900, ls .01em | 48 px | #FFD36A | x176–902, y514–548 | 727 × 35 |
| "HARGA ASAS BERMULA" + garis rambut | Montserrat Bold 700, ls .24em | 26 px | Putih; garis champagne #E3C995 | x252–833, y439–458 | 582 × 20 |
| "RM378K" | Montserrat Black 900 | 100 px | "RM" champagne #E3C995, "378K" putih | x323–762, y490–563 | 440 × 74 |
| Pengepala "PN. SITI MADIEHA" | Montserrat SemiBold 600, ls .18em | 24 px | Krim #F1E3C4 | x148–432, y1089–1106 | 285 × 18 |
| Baris spesifikasi (4) | Poppins Medium 500 | 36 px | Putih | x147–569, y1138–1357 | terlebar 419 ("Kok Lanas, Kelantan") |
| Ikon Lucide (map-pin, ruler, bed-double, bath) | Lucide v0.460.0, garis 2 | 38 px | Champagne #E3C995 | lajur x≈147–185 | 38 × 38 |
| Garis menegak | — | 4 × 270 px | Champagne #E3C995 | x120–124, y1088–1357 | — |

Bayang untuk semua teks dan ikon: `0 1px 2px rgba(0,0,0,.50), 0 0 2px rgba(0,0,0,.28), 0 4px 22px rgba(0,0,0,.42)`. Tiada kotak latar, tiada gradien berat dan tiada mampatan huruf.

### Nota penting tentang saiz hook

Brief meminta baris 1 ±64–68 px dan baris 2 ±68–76 px. Pada saiz itu, baris 2 "SYURGA KELUARGA BESAR!" akan selebar ±960–1070 px. Ini melebihi lebar tengah yang selamat untuk semua platform dan potongan 1:1/4:5, iaitu 780 px (x150–930). Teks akan terpotong atau dilindungi UI TikTok/Reels di sebelah kanan.

Saiz akhir diselaraskan mengikut lebar sebenar teks, seperti yang dibenarkan dalam brief ("Adjust the final font size according to actual text width and safe zone requirements"):

- Baris 1 ditetapkan 43 px dan baris 2 ditetapkan 48 px.
- Baris 2 tetap lebih besar dan lebih tebal (900 berbanding 800).
- Dengan bayang, kotak sempadan hook ialah x159–920. Ini muat dengan margin dalam x60–930.
- Pada ujian pertama (baris 2 pada 52 px), bayang mencecah x953 dan gagal semakan. Saiz itu sudah dibetulkan.

Teks hook tidak diubah, dipendekkan atau diolah semula.

## 5. Semakan zon selamat (kotak sempadan alfa sebenar, setiap bingkai, termasuk bayang dan animasi)

Kotak paling ketat yang digunakan ialah x 60–930, y 420–1440. Kotak ini menggabungkan zon selamat TikTok, IG Reels dan FB Reels dengan potongan 1:1 (y420–1500) dan 4:5 (y285–1635).

| Elemen | Bingkai disemak | Kotak sempadan kesatuan (x0, y0 – x1, y1) | Bingkai melanggar |
|---|---|---|---|
| Hook | 82 | 159, 441 – 920, 570 | 0 |
| Harga | 66 | 250, 427 – 835, 586 | 0 |
| Lokasi + spesifikasi + ikon | 103 | 112, 1078 – 584, 1380 | 0 |
| Label PORCH | 125 | 112, 1137 – 366, 1268 | 0 |

Semua elemen lulus untuk TikTok, IG Reels, FB Reels, 1:1 dan 4:5, serta minimum Fasa 2B.

Pada thumbnail 1:1, hook berada dekat bahagian atas (dakwat bermula 35 px dari tepi atas potongan) tetapi masih penuh di dalam potongan.

Kedudukan grafik berbanding seni bina:

- Hook dan harga berada di langit di atas puncak bumbung. Puncak bumbung berada pada y ≥ 585 sepanjang peringkat harga, dan bahagian bawah dakwat "RM378K" ialah y563. Grafik tidak menutup fasad.
- Spesifikasi berada di atas lantai porch yang gelap dan di sebelah tiang. Pintu utama tidak dilindungi.

## 6. Maklumat hartanah — persembahan

- Semua nilai digunakan **tepat seperti yang diberi**: Kok Lanas, Kelantan · 2,289 KPS · 5 Bilik Tidur · 3 Bilik Air · RM378K. Tiada maklumat tambahan, tiada pembundaran dan tiada teks placeholder.
- Harga dipaparkan bersama label "HARGA ASAS BERMULA" sepanjang masa. Harga tidak pernah dipaparkan bersendirian, jadi ia tidak terbaca sebagai harga binaan akhir.
- Nama klien "PN. SITI MADIEHA" dipaparkan sebagai pengepala kecil (maklumat sekunder). Ia boleh dibuang jika tidak mahu ditunjukkan.
- Ikon: Lucide sahaja (lesen ISC, `assets/icons/LICENSE`), dengan saiz dan garis seragam. Tiada emoji.

## 7. Animasi

| Peringkat | Animasi |
|---|---|
| Hook | Baris 1 fade + skala 0.94→1.00 (0.55 s). Baris 2 bermula +0.15 s (0.60 s). Ease-out kubik, tiada lantunan. |
| Harga | Label naik 12 px + fade. Garis rambut dilukis keluar (scaleX). "RM378K" fade + skala halus (+0.15 s). |
| Spesifikasi | Garis champagne tumbuh dari atas. Pengepala diikuti 4 baris, setiap satu berselang 0.12 s, naik 18 px + fade. |
| Semua | Fade-out 0.35 s (ease-in). |

## 8. Yang tidak diubah

- Label bilik Pilihan A: kedudukan x120 y1140, Montserrat Bold 52, Poppins Medium 38, putih / #F1E3C4 / garis #E3C995 4 px, bayang dan animasi.
- 15 ruang dan dimensinya.
- Urutan one-take dan strategi speed ramp 2C selepas porch.
- Tiada muzik, SFX, suara, trek audio, logo, outro atau gred warna.

## 9. Menunggu kelulusan

1. Teks hook, saiz (43/48 px) dan kedudukan
2. Tipografi dan susun atur harga
3. Susun atur lokasi + spesifikasi (dan sama ada nama klien dikekalkan)
4. Animasi dan garis masa opening (durasi baharu 3:02.56)

Render produksi penuh hanya akan dibuat selepas kelulusan.
