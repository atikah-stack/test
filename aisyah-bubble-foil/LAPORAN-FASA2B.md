# AISYAH – ALUMINIUM BUBBLE FOIL · Fasa 2B (pindaan arah A) + Laporan QC

**Status:** pratonton untuk kelulusan. Ini **bukan render akhir**. Tiada muzik atau SFX.
Master clean cut tidak diubah: SHA-256 `816dcd59…3494` sama untuk `renders/aisyah-clean-cut-preview.mp4` dan salinan `assets/video/master.mp4`.

## 1. Pindaan yang dibuat

| # | Permintaan | Pelaksanaan |
|---|---|---|
| 1 | Hook baharu di atas kepala | "NAK RUMAH SEJUK?" (Montserrat Black 78 px, putih) / "JANGAN SKIP BENDA NI!" (66 px, #FFC83D). Lebar diukur ~865/878 px, jadi margin kiri-kanan ≥100 px tanpa regangan. Kedudukan y 478–640, dipusatkan pada bingkai. Kepala Aisyah paling tinggi pada y 723 (diukur pada semua 133 bingkai, termasuk push-in), jadi ruang ≥80 px. Text Behind Subject dibuang. Animasi slide-up + fade berperingkat (0.15 / 0.42 s), kemudian statik. Push-in 1.00→1.05 dikenakan pada footage sahaja, jadi kedudukan tajuk tidak berubah. |
| 2 | Product reveal | IMG_6991 dikekalkan (6.72–10.60). "ALUMINIUM" diberi gradien perak logam dan "BUBBLE FOIL" gradien emas logam. Satu sapuan cahaya halus melalui gradien teks. Sapuan skrin penuh dan glow dibuang; tinggal bayang lembut sahaja. |
| 3 | Penjejakan AR | Ditukar daripada anjakan global kepada **penjejakan setempat per titik** (phase correlation patch, ke hadapan dan ke belakang dari bingkai rujukan): `data/ltrack.py`. Titik: genting merah, nod kekuda (persilangan anggota), permukaan foil; dalam demo: foil dan jalur genting. Diselaraskan setiap bingkai (25 fps). Kedudukan cip dipilih supaya tidak keluar bingkai atau bertindih (genting: bawah titik, kekuda: atas titik, foil: kiri titik). |
| 4 | Hero pantulan haba | Keratan 2.5D dibina semula dengan kedalaman: genting (berlekuk), reng (keratan segi empat), **RUANG UDARA** (tona biru + garis dimensi), foil (lapisan aluminium atas/bawah + baris gelembung + gradien logam), kekuda keluli (rangka hadapan + belakang pudar), siling dan ruang rumah. Tag: "ILUSTRASI TEKNIKAL · TIDAK MENGIKUT SKALA". Anak panah haba beralun dengan aliran berterusan. Zum ×1.9 ke ruang udara dan foil untuk pantulan. Sisa haba kecil ditunjukkan dengan garis putus-putus nipis, tanpa angka atau dakwaan 100%. |
| 5 | Sari kata | 22 frasa, Montserrat SemiBold 50 px, sentence case, tengah, maksimum 2 baris (`text-wrap: balance`), putih dengan kata kunci emas. Bayang hitam + gradien bawah lembut. Kedudukan y 1290–1440 (dalam safe zone). Masa daripada cap masa perkataan audio clean cut. |
| 6 | Kesinambungan | IMG_6991 6.72–10.60, IMG_6992 19.60–25.60, IMG_6993 39.70–42.70 dikekalkan. Semua peralihan B-roll ditukar kepada **wipe berbulu lembut** 0.45 s. Hero masuk dengan fade 0.5 s: topeng bulat asal sempat meletakkan bulatan gelap di atas wajah, jadi dibuang selepas disemak dalam gerakan. Hero keluar dengan wipe lembut yang mendedahkan IMG_6993 di bawahnya. |
| 7 | Kualiti visual | Kad dibuang kerana mengulang sari kata: "Nak bina rumah?", cip "IKUT BAJET" dan cip "Dipasang SEBELUM ATAP". Tinggal 2 kad sahaja (Peringatan 40.64 s, Semak Tips 46.0 s), kedua-duanya di atas (y 300). Tajuk "TIPS" kini beranimasi per baris, bukan per perkataan. Tiada penajaman tambahan. Saturasi B-roll dipadankan dengan master (SAT ~10 berbanding 11.7). |

## 2. Semakan dialek (sari kata)

Disemak semula pada audio clean cut: whisper large-v3 dijalankan 3 kali (tanpa prompt, dengan prompt dialek, dan model `id`).

| Masa | Fasa 1 | Sari kata sekarang | Bukti |
|---|---|---|---|
| 17.4 s | "hok tak nak rasa panas" | **"hok tok sir rasa panas"** | Larian dengan prompt dialek mendengar "tok sir"; larian lain tidak mendengar "nak". "Tok sir" = tak mahu (Kelantan). |
| 33.0 s | "pantul ke balik" | "pantul ke balik" | Disahkan oleh 2 daripada 3 larian. |
| 56.3 s | "pasang atap deh" | **"pasang atap dah"** | Ketiga-tiga larian: "atap dah". |
| 2.4 s | "ramai orang tak tahu" | dikekalkan | 2 daripada 3 larian. |
| 23.2 s | "hok ni" | dikekalkan (masih ditanda kurang pasti) | Larian mendengar "go/goh ni". |

Sila dengar dan sahkan dua perubahan bertanda tebal.

## 3. Penempatan dan safe zone

- **Hook:** y 478–640. Kedudukan dalam crop: 1:1 (y 420–1500) dengan margin atas 58 px; 4:5 (y 285–1635); 9:16 jauh di bawah had UI atas (~250).
- **Sari kata:** y 1290–1440, lebar ≤880 px (x 100–980).
- **Kad:** y 300–~470.
- **Label AR:** semua di atas y ~1290. Tiada pertindihan dengan sari kata, termasuk demo pada 55.8 s.
- **Lajur ikon kanan:** tiada teks pada x > 980 untuk y 1000–1650.

## 4. QC akhir pratonton (A2)

| Semakan | Keputusan |
|---|---|
| Resolusi / fps / tempoh | 1080×1920, 25 fps, 1436 bingkai, 57.44 s ✔ |
| Audio | −14.0 LUFS, puncak −1.9 dBFS, LRA 4.0. Sama dengan audio master (RMS beza 0.0016, iaitu artifak encode AAC sahaja; tiada anjakan). Tiada muzik/SFX ✔ |
| Penyegerakan | Audio master dipakai terus, jadi lip-sync tidak berubah. Sari kata mengikut cap masa perkataan ✔ |
| `hyperframes check` | 0 ralat, runtime 0, motion 0, kontras 16/16 WCAG AA ✔ (amaran struktur fail sahaja) |
| Kilatan / bingkai hitam | Tiada. Kecerahan min bingkai 16.8–106. Lompatan terbesar pada 5.24 s (potongan hook asal) dan 50.9–51.3 s (pan kamera asal) ✔ |
| Peralihan | Disemak setiap 2 bingkai: 6.64, 10.08, 19.44, 25.08, 29.50, 39.64, 42.18 ✔ |
| Sari kata | 22/22 ≤2 baris, nama produk tidak terpecah, tiada pertindihan ✔ |
| Master | Tidak diubah (SHA sama) ✔ |

## 5. Fail

| Fail | Isi |
|---|---|
| `01-hook-baharu.mp4` | 0–6.72 s |
| `02-product-reveal.mp4` | 5.0–11.0 s |
| `03-hero-pantulan-haba.mp4` | 29.3–40.3 s |
| `04-sari-kata-pratonton.mp4` + `04b-semua-sari-kata.jpg` | 10.9–29.6 s + semua 22 frasa |
| `05-cover-*.jpg` | Cover 9:16, 4:5, 1:1 + perbandingan crop (tanpa sari kata) |
| `06-pratonton-penuh-A2.mp4` | Penuh 57.44 s |
