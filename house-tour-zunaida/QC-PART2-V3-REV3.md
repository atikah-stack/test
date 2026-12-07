# Part 2 V3 — rev. 3 (final refinement): laporan QC

Tempoh: **2:25.9** (rev. 2: 2:28.3). Beza 2.4 s = jeda teragak-agak di 0:20 (tiada perkataan) + ekor senyap/hitam selepas 'Bye'. Teks penuh audio V3 disemak perkataan demi perkataan: **sama 100%** dengan versi rev. 2 — tiada ayat owner dibuang.

## 1. Perubahan rev. 3

- Hook kekal: BAKAL ADA COFFEE BAR & BILIK KARAOKE DALAM RUMAH! — kini tepat di tengah (X = 540), padding kiri/kanan sama.
- Sari kata 50 → **56 px**, putih + kuning, sentence case, center, kotak di tengah X = 540 (lebar maks 756 px, dalam safe zone).
- Semua label bilik: kotak di tengah X = 540; bar kuning + teks dipusatkan sebagai satu kumpulan; animasi masuk kini 'scale' dari tengah (dulu meluncur dari kiri).
- Kad spesifikasi: **6 BILIK TIDUR dan 6 BILIK AIR muncul serentak**, kad di tengah X = 540.
- 'Ilustrasi Cadangan': kelihatan pada **setiap frame** gambar karaoke (hook 0:02–0:03 dan 1:19.0–1:25.9), di tengah X = 540.
- 0:20: tiga lompatan kecil (bunyi 'emm' + jeda 4.5 s antara 'So' dan 'kita konsep memang') diganti **satu potongan bersih**.
- 1:56.2 (dulu 1:58.4): titik masuk dialih ke celah sebelum 'Rumah' + fade-in 50 ms.
- Penutup: footage owner berjalan hingga frame terakhir — **tiada skrin hitam / fade hitam** selepas 'Bye' (dulu 0.5 s hitam).
- Video akhir kini memakai **fail audio yang sama** dengan audio preview.
- Kekal: tiada muzik latar, tiada outro Mahligai Idaman.

## 2. Timestamp semakan anda (lama → baru)

| Anda minta semak | Masa baru | Apa di situ | Volume sebelum → selepas (suara sahaja) | Klik |
|---|---|---|---|---|
| 0:20–0:23 | 0:20.3 | jeda teragak-agak 'So … kita konsep memang' (kini satu potongan) | -17.0 → -11.5 dB (+5.5) | tiada (0.03) |
| 1:03.8 | 1:01.6 | tersasul 'dryer dengan apa' dibuang | -17.8 → -16.1 dB (+1.7) | tiada (0.07) |
| 1:21.1 | 1:19.0 | jeda 5.3 s berjalan ke karaoke (ditutup gambar ilustrasi) | -17.2 → -11.8 dB (+5.4) | tiada (0.00) |
| 1:37.7 | 1:35.5 | 'Okey' sebelum 'so kita akan tour' | -14.5 → -12.9 dB (+1.6) | tiada (0.29) |
| 1:43.5 | 1:41.3 | ulangan 'Okay. So, okay. So ni bilik saya.' | -10.4 → -11.4 dB (-1.1) | tiada (0.14) |
| 1:54.0 | 1:51.8 | ayat tergantung 'Okey so ni ruang.' | -14.0 → -12.6 dB (+1.4) | tiada (0.16) |
| 1:58.4 | 1:56.2 | 'dia dah lupa…' dibuang; terus 'Rumah ni ada 6 bilik' | -13.6 → -11.9 dB (+1.7) | tiada (0.77) |
| 2:12.3 | 2:10.0 | jeda 2.2 s → 0.35 s sebelum 'So setakat inilah' | -15.0 → -12.7 dB (+2.4) | tiada (0.00) |

Semua 14 titik potongan: perbezaan volume suara dalam ±6 dB (variasi biasa percakapan), tiada lonjakan sampel/klik (nisbah < 1 = lebih kecil daripada lonjakan biasa dalam percakapan). Kekuatan keseluruhan −13.9 LUFS.

Nota 1:35.5 & 1:41.3: 'so' selepas potongan diukur — kuat dan jelas; bacaan rendah sebelum ini disebabkan jeda pendek selepas 'so', bukan potongan.

## 3. Alignment — diukur pada piksel (frame 1080×1920, footage disembunyikan atas latar magenta)

Pusat = (tepi kiri + tepi kanan kotak) / 2. Lulus jika 540 ± 3 px dan tepi kanan ≤ 918 px (safe zone kanan).

| Masa | Grafik | Kotak (x kiri–kanan) → pusat |
|---|---|---|
| 0:00.4 | Hook (sedang animasi) | y330-383 x328-754 c=541.0  ·  y398-560 x191-889 c=540.0 |
| 0:00.9 | Hook | y331-384 x329-753 c=541.0  ·  y400-558 x184-894 c=539.0  ·  y574-625 x255-825 c=540.0 |
| 0:01.3 | Hook | y331-384 x329-753 c=541.0  ·  y400-558 x184-895 c=539.5  ·  y574-625 x255-825 c=540.0 |
| 0:02.5 | Hook + Ilustrasi Cadangan | y331-384 x329-753 c=541.0  ·  y400-558 x184-895 c=539.5  ·  y574-625 x255-825 c=540.0  ·  y1090-1167 x221-858 c=539.5 |
| 0:03.5 | COFFEE BAR + sari kata | y320-421 x269-809 c=539.0  ·  y1369-1427 x330-749 c=539.5 |
| 0:04.3 | COFFEE BAR + sari kata | y320-421 x269-810 c=539.5  ·  y1369-1427 x330-749 c=539.5 |
| 0:12.5 | sari kata | y1369-1427 x213-866 c=539.5 |
| 0:21.0 | DREAM KITCHEN ISLAND | y320-416 x188-891 c=539.5  ·  y1302-1428 x323-757 c=540.0 |
| 0:22.5 | sari kata | y1303-1418 x257-821 c=539.0 |
| 0:33.7 | sari kata | y1369-1419 x331-746 c=538.5 |
| 0:40.6 | CUSTOM-MADE KITCHEN + oleh Sri Dekor | y320-445 x169-910 c=539.5  ·  y1302-1418 x283-796 c=539.5 |
| 0:45.2 | sari kata | y1369-1428 x218-859 c=538.5 |
| 0:57.5 | LAUNDRY AREA | y320-421 x216-863 c=539.5  ·  y1369-1428 x203-873 c=538.0 |
| 0:58.2 | LAUNDRY AREA | y320-421 x216-863 c=539.5  ·  y1369-1428 x203-873 c=538.0 |
| 1:07.4 | sari kata | y1369-1428 x305-774 c=539.5 |
| 1:11.3 | PANTRY AREA + dalam proses | y320-460 x243-836 c=539.5  ·  y1302-1428 x232-847 c=539.5 |
| 1:15.2 | sari kata | y1302-1428 x217-861 c=539.0 |
| 1:18.6 | Ilustrasi Cadangan (frame pertama) | y1090-1167 x221-858 c=539.5 |
| 1:19.9 | PRIVATE KARAOKE ROOM + Ilustrasi Cadangan | y320-416 x177-902 c=539.5  ·  y1090-1167 x221-858 c=539.5  ·  y1370-1428 x223-855 c=539.0 |
| 1:22.0 | Ilustrasi Cadangan (tengah) | y1090-1167 x221-858 c=539.5  ·  y1368-1419 x229-851 c=540.0 |
| 1:25.4 | Ilustrasi Cadangan (frame akhir) | y1090-1167 x221-858 c=539.5  ·  y1369-1427 x314-767 c=540.5 |
| 1:27.2 | sari kata | y1302-1427 x222-857 c=539.5 |
| 1:38.3 | sari kata | y1369-1427 x212-866 c=539.0 |
| 1:40.6 | MUJI-INSPIRED BEDROOM | y320-416 x171-908 c=539.5  ·  y1369-1428 x263-816 c=539.5 |
| 1:51.9 | sari kata | y1302-1427 x193-888 c=540.5 |
| 1:57.1 | Kad 6 BILIK TIDUR / 6 BILIK AIR | y470-702 x162-917 c=539.5  ·  y1369-1419 x240-840 c=540.0 |
| 2:06.7 | sari kata | y1369-1428 x229-850 c=539.5 |
| 2:17.9 | sari kata | y1302-1418 x247-833 c=540.0 |
| 2:25.6 | sari kata | y1371-1428 x480-600 c=540.0 |

**Keputusan: 0 grafik tersasar / di luar safe zone** (julat pusat 538.0–541.0 px; beza 1–2 px datang daripada bentuk huruf, tidak kelihatan).

Susunan menegak (tiada bertindih): label bilik y 320–460 · kad spesifikasi y 470–702 · Ilustrasi Cadangan y 1090–1167 · sari kata y 1302–1428 (semua di antara had atas 288 dan had bawah 1536).

## 4. Penutup

- 'Bye' tamat 2:25.6, video tamat 2:25.9 — footage owner sehingga frame terakhir (kecerahan frame akhir ≈ 106/255, bukan hitam).

## 5. Tetapan export akhir (selepas APPROVE FINAL RENDER)

- 1080×1920, 9:16, MP4, H.264 (High profile), 30 FPS, ~17 Mbps (julat 15–20), AAC 320 kbps, +faststart (boleh main terus di telefon).
- Anggaran saiz: ~316 MB.
