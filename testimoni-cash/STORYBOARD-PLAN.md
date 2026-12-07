# Angle 03 — "Bina Rumah Bayar Cash": pakej kelulusan pra-render v3

**Status:** cadangan sahaja. Video akhir **belum dirender**. Saya tunggu kelulusan anda.

| Perkara | Nilai |
|---|---|
| Format | 9:16 · 1080×1920 · 30 fps · H.264 |
| Tempoh | **38.2 s** (dialog 34.2 s + penutup 4.0 s) |
| Aliran | Masalah → Risiko → Kepercayaan → Puas hati |

Storyline, potongan dialog, font, caption dan penutup dikekalkan seperti v2. Hanya pembetulan di bawah yang dibuat.

---

## 0. Pembetulan v3 (ikut arahan anda)

| # | Arahan | Apa yang dibuat |
|---|---|---|
| 1 | **Hook: zoom-in sedikit lagi, tepat di tengah** | Crop A-roll dirapatkan daripada 700 px kepada 630 px lebar. Klien kini digerakkan ke tengah: muka pada X≈553 di awal dan X≈567 semasa punch-in, kerana kepala klien bergerak sendiri. Unsharp ringan ditambah supaya ketajaman kekal. Headline 4 baris, font, warna dan hierarki tidak diubah. |
| 2a | **Crop IMG_3064** | Crop ke aksi tanah dicurah dari baldi backhoe. Nama syarikat pihak ketiga **tidak kelihatan** sepanjang klip (disemak pada 0.4 / 1.0 / 1.8 / 2.7 s). Sumber 4K, jadi crop tidak menjejaskan ketajaman. |
| 2b | **Ganti IMG_4492** | Diganti dengan **IMG_3089**: plate compactor di atas rasuk asas. Hanya tangan dan but pekerja kelihatan, tiada kepala, jadi isu topi keselamatan tidak timbul. Alternatif simpanan ialah IMG_3095 (shot wide tapak). |
| 2c | **B-roll umum** | Footage pembinaan tiada label atau teks yang mengatakan ia tapak rumah Pn. Zunaidah. |
| 3 | **TRUST → KEPERCAYAAN** | Golden Yellow #FFC83D, Montserrat Black, saiz dikecilkan daripada 170 px kepada **98 px**. Lebar kini ±830 px (x 122–952). Kedudukan tengah X=540 kekal. |
| 4a | **"Tenang je" atau "Senang je"** | Disemak dengan dua kaedah. **Keputusan: "Tenang je".** Lihat butiran di bawah jadual. |
| 4b | **Caption sepadan audio** | Dialog akhir ditranskrip semula. Dua caption dibetulkan: **"stage ke mana"**, bukan "kat mana" (Whisper mendengar "ke mana" dalam 3 transkripsi), dan **"Haa, banyak jadi macam tu lah."** ("Haa" memang ada dalam audio). Masa mula 3 caption diselaraskan dengan bentuk gelombang audio (±0.1 s). |
| 5 | **QC penuh** | Lihat bahagian 7. |
| 6 | **Colour grading** | Lihat bahagian 5 dan fail `grading-before-after.jpg` serta `grading-konsistensi.jpg`. |

**Butiran semakan "Tenang je":**
- **Akustik:** bunyi awal perkataan itu ialah letusan pendek ±10 ms, ciri huruf /t/. Huruf /s/ dalam "sebab" berbunyi desis ±30 ms.
- **Whisper large-v3:** tiga daripada empat transkripsi mendengar "tenang". Satu mendengar "kenang", iaitu juga bunyi letusan dan bukan /s/.

---

## 1. Timeline akhir (masa video)

| Masa | Babak | Visual | Grafik |
|---|---|---|---|
| 0:00.0–0:02.4 | **S1 Hook** | A-roll close-up (zoom v3), punch-in 1.00→1.085, SFX impak lembut | Headline 4 baris, fade-out 2.70–2.95 |
| 0:02.4–0:03.3 | S2 | A-roll framing sederhana (tutup potongan dari S1) | — |
| 0:03.3–0:06.0 | S2 | **IMG_3102** (compactor), masuk selepas 3 s pertama | **GUNA WANG / SENDIRI** pada 4.27 + whoosh halus |
| 0:06.0–0:07.5 | S3 | A-roll wide | — |
| 0:07.5–0:09.8 | S3 | **IMG_3064** (crop: tanah dicurah). Menutup 2 jump-cut. | — |
| 0:09.8–0:11.9 | S3 | **IMG_3089** (compactor atas rasuk asas) | — |
| 0:11.9–0:19.8 | S4 | A-roll: wide → close + push-in suspens → punch-in | **BAYARAN DIBUAT, / PROGRESS DAH SAMPAI?** (13.0–17.7) + vignette |
| 0:19.8–0:25.7 | S5 | **IMG_7111a** (staf dan Pn. Zunaidah berbual) | **KEPERCAYAAN** (23.2–25.7) |
| 0:25.7–0:28.0 | S5b | **IMG_3783** (ruang tamu siap) | — |
| 0:28.0–0:30.5 | S5b | A-roll wide → close | — |
| 0:30.5–0:32.7 | S6 | **copy_94BE** (drone, reveal rumah) | — |
| 0:32.7–0:34.2 | S6 | A-roll wajah klien, "betul-betul puas hati" | — |
| 0:34.2–0:38.2 | Penutup | **copy_BE74** (drone) | "Bina rumah bukan sekadar / soal bayaran," (putih) / **"tetapi soal kepercayaan."** (gold). Fade-out ke hitam. Tanpa logo, tanpa CTA. |

## 2. Potongan dialog tepat (raw full interview original, sama seperti Angle 01)

| Babak | Masa video | Potongan raw (mm:ss.ss) |
|---|---|---|
| S1 | 0.00–2.43 | 08:51.06–08:53.49 |
| S2 | 2.43–6.03 | 08:00.30–08:03.90 |
| S3 | 6.03–11.90 | 08:22.66–08:24.09 · 08:25.06–08:25.69 · 08:26.76–08:30.56 |
| S4 | 11.90–19.83 | 09:11.10–09:12.00 · 09:12.34–09:17.27 · 09:18.02–09:20.12 |
| S5 | 19.83–25.67 | 08:54.60–08:55.03 · 08:55.60–08:58.20 · 08:58.74–09:00.44 · 09:01.15–09:02.25 |
| S5b | 25.67–30.50 | 09:04.86–09:06.49 · 09:06.98–09:07.71 · 09:08.32–09:09.35 · 09:09.66–09:11.09 |
| S6 | 30.50–34.20 | 09:20.08–09:21.21 · 09:22.22–09:22.99 · 09:23.44–09:23.71 · 09:24.24–09:25.77 |

## 3. Transkrip akhir (disahkan dengan transkripsi semula audio yang sudah disunting)

> Bila cash ni, kena berhati-hatilah. Sebab bila kita dah keluarkan duit kita sendiri, tapi bila cash ni, kita punya expertise tu tak sampai tahap tu. Kita tak tahu stage ke mana, sebab kita dengar. Orang kata dah claim, dah sampai stage ni, dah claim. Tapi sebenarnya tak sampai. Haa, banyak jadi macam tu lah. Jadi, kepercayaan tu bila dah ada, orang kata ada trust, dia tak ada masalah. Tenang je, tak ada fikir. Benda ni tak siap ke, dah claim tak siap ke. So, dengan Mahligai ni tak ada isu tu. Dia memang betul-betul puas hati.

**Caption (Montserrat Bold putih, kotak hitam 83%, maks. 2 baris):**

| Masa | Caption |
|---|---|
| 0.03–2.42 | Bila cash ni, / kena berhati-hatilah. |
| 2.45–4.25 | Sebab bila kita dah keluarkan |
| 4.25–5.58 | duit kita sendiri, |
| 5.60–7.60 | tapi bila cash ni, |
| 7.60–10.45 | kita punya expertise tu / tak sampai tahap tu. |
| 10.45–12.78 | Kita tak tahu stage ke mana, / sebab kita dengar. |
| 12.80–14.20 | Orang kata dah claim, |
| 14.20–16.42 | dah sampai stage ni, / dah claim. |
| 16.42–17.76 | Tapi sebenarnya tak sampai. |
| 17.76–19.78 | Haa, banyak jadi macam tu lah. |
| 19.83–22.58 | Jadi, kepercayaan tu / bila dah ada, |
| 22.58–25.62 | orang kata ada trust, / dia tak ada masalah. |
| 25.67–27.28 | Tenang je, tak ada fikir. |
| 27.28–30.45 | Benda ni tak siap ke, / dah claim tak siap ke. |
| 30.52–32.24 | So, dengan Mahligai ni / tak ada isu tu. |
| 32.24–34.15 | Dia memang betul-betul / puas hati. |

## 4. Overlay terpilih

| Masa video | Fail | Bahagian klip | Pemprosesan |
|---|---|---|---|
| 3.30–6.03 | `IMG_3102.mov` (compactor, shot depan) | 0.3–3.6 s | Gred individu, push-in 4%, conform 30 fps |
| 7.47–9.80 | `IMG_3064.mov` (backhoe, tanah dicurah) | 0.4–3.2 s | **Crop** (sorok nama syarikat), gred individu, conform 30 fps |
| 9.80–11.90 | `IMG_3089.mov` (compactor atas rasuk asas) | 1.8–4.3 s | Gred individu, conform 30 fps |
| 19.83–25.67 | `IMG_7111a.mov` (staf dan Pn. Zunaidah berbual) | 1.5–7.3 s | Kawal highlight dinding, laju asal |
| 25.67–28.03 | `IMG_3783.mov` (ruang tamu) | 0.6–3.4 s | Neutralkan kehangatan, conform 30 fps |
| 30.50–32.67 | `copy_94BE.mov` (drone) | 0.3–2.9 s | Angkat midtone, hijau dalam, conform 30 fps |
| 34.20–38.20 | `copy_BE74.mov` (drone, diputar) | 1.0–5.8 s | Panaskan sedikit supaya sepadan, conform 30 fps |

**Conform 30 fps:** footage asal 25 fps. Sebelum ini ia ditukar ke 30 fps dengan menggandakan satu bingkai setiap 6 bingkai. Pada IMG_3064, kamera bergerak (pan), jadi gandaan ini nampak tersekat-sekat (judder). Kini setiap bingkai sumber dipaparkan sekali sahaja, iaitu laju 1.2×, licin dan tanpa bingkai rekaan. IMG_7111a (orang bercakap) dikekalkan pada laju asal.

**Tidak digunakan:**

| Fail | Sebab |
|---|---|
| IMG_4492 | Pekerja tanpa topi keselamatan (arahan anda) |
| IMG_3095 | Shot wide dengan pekerja jauh. Simpanan alternatif. |
| IMG_3098 | Kebanyakan frame tanah rata |
| IMG_2723.PNG | Screenshot pegun |
| IMG_3772, IMG_7194, IMG_7098, IMG_7111b, IMG_7115a/b, IMG_7124, IMG_3787, IMG_8202, IMG_8207, Zunaidah_Tumpat_Final_New | Sebab sama seperti v2 |

## 5. Colour grading: Natural Premium Cinematic (setiap klip digred berasingan, bukan satu LUT)

Semua nilai ialah ukuran sebenar pada bingkai rujukan, skala 0–255.

| Klip | Isu asal | Pembetulan | Ukuran sebelum → selepas |
|---|---|---|---|
| IMG_3102 | Highlight hampir clip, tanah kuning pucat, shadow hitam pekat | Highlight rolloff, kawalan kuning tanah, hijau lebih dalam, clarity + sharpness, angkat shadow sedikit | Highlight p99 244 → 224 · clip 0.8% → 0% · warna tanah 46° → 39° (kurang kuning) · kecerahan tanah 171 → 157 · hijau 80 → 65 (lebih dalam) · shadow 0 → 4 |
| IMG_3064 | Langit/awan terlalu terang, tanah pucat | Crop, kawalan highlight, tanah lebih kaya, hijau dalam | Highlight 243 → 219 · clip 0.4% → 0% · tanah 45° → 39° · hijau 78 → 59 |
| IMG_3089 | Sedikit terlalu hangat, tanah kuning | White balance dineutralkan, kawalan tanah dan hijau | Highlight 243 → 222 · clip 0.7% → 0% · tanah 45° → 40° |
| IMG_7111a | 5% dinding over-exposed | Highlight rolloff | Highlight 245 → 231 · clip 5.1% → 0% |
| IMG_3783 | Interior agak hangat | Kurangkan merah/tambah biru sedikit, kontras ringan | Kekal natural |
| copy_94BE | Terlalu gelap berbanding A-roll | Angkat midtone, hijau dalam | Kecerahan purata 85 → 89 |
| copy_BE74 | Sejuk kebiruan | Panaskan sedikit | Lebih sepadan dengan A-roll |
| A-roll | — | Gred asal Angle 01 dikekalkan (diluluskan) | — |

Tiada orange & teal, tiada oversaturation dan tiada crush shadow. Lihat `grading-before-after.jpg` untuk sebelum/selepas setiap footage pembinaan, dan `grading-konsistensi.jpg` untuk kesinambungan tona dari temu bual ke pembinaan, interior dan drone.

## 6. Motion graphic (tidak berubah kecuali KEPERCAYAAN)

| Grafik | Masa | Spesifikasi |
|---|---|---|
| Hook | 0.0–2.95 | BINA RUMAH (putih 64) / **BAYAR CASH** (gold 122) / MACAM MANA NAK (putih 60) / **PERCAYA KONTRAKTOR?** (gold 66) |
| GUNA WANG / SENDIRI | 4.27–6.03 | — |
| BAYARAN DIBUAT, / PROGRESS DAH SAMPAI? | 13.0–17.7 | — |
| **KEPERCAYAAN** | 23.2–25.7 | Gold, 98 px |
| Penutup | 34.2–38.2 | Teks naik berperingkat, fade-out ke hitam. Tanpa logo dan CTA. |

## 7. Keputusan QC penuh

**Pusat X=540.**
- 208 bingkai diukur:
  - setiap 0.5 s sepanjang video, dan
  - setiap 0.05 s dalam setiap tetingkap animasi, iaitu sebelum, semasa dan selepas.
- Pengukuran guna bounding box sebenar pada render latar hijau rata.
- Headline, grafik dan kotak caption: sisihan maksimum **1.5 px**. Purata keseluruhan ukuran **0.34 px**.
- Teks caption ±2.5 px kerana bentuk glyph dalam kotak yang sudah tepat di tengah.
- Offset optik kecil (1–2 px) diberi pada MACAM MANA NAK, SENDIRI, BAYARAN DIBUAT dan baris penutup.
- Guideline merah hanya dalam `semakan-tengah-540.jpg`, tidak dalam video.

**Video.**
- 1,146 bingkai (38.2 s).
- Decode bersih, tiada frame rosak.
- Tiada bingkai hitam, tiada flash frame, tiada frame beku.
- Setiap sempadan shot berbeza framing, jadi tiada jump-cut A-roll ke A-roll yang sama.
- Judder 25→30 fps pada B-roll telah dibetulkan.

**Dialog.**
- Tiada klik di 19 titik potong.
- Transkripsi semula: ayat lengkap, tiada perkataan terputus.

**Muzik vs suara.** Di v2, muzik terlalu kuat dalam S4–S6: hampir sama kuat atau lebih kuat daripada suara. Kini:

| Langkah | Butiran |
|---|---|
| Paras suara diratakan setiap babak | S6 +6 dB, S5b +4 dB |
| Muzik direndahkan | — |
| Ducking lembut | Muzik turun sedikit setiap kali klien bercakap |
| **Suara lebih kuat daripada muzik** | S1 15.1 · S2 19.2 · S3 14.0 · S4 15.0 · S5 14.7 · S5b 15.3 · S6 14.3 dB |
| Loudness akhir | −14.6 LUFS, true peak di bawah −1.5 dBTP |

**HyperFrames check.**
- 0 ralat.
- Ada amaran struktur fail, sama seperti Angle 01.
- Dua amaran tempoh bacaan caption kerana caption mengikut rentak percakapan.

## Fail

| Fail | Kandungan |
|---|---|
| `storyboard/storyboard.jpg` | 23 bingkai sebenar (v3) |
| `preview-hook.jpg` | Animasi hook 0.1 / 0.3 / 0.6 / 0.85 / 1.2 / 2.85 s |
| `preview-grafik.jpg` | Semua grafik |
| `grading-before-after.jpg` | Sebelum/selepas IMG_3102, IMG_3064, IMG_4492→IMG_3089 |
| `grading-konsistensi.jpg` | Tona 8 sumber selepas gred |
| `semakan-tengah-540.jpg` | QC pusat |
| `audio-preview.mp3` | Dialog + muzik dengan baki audio baharu |
