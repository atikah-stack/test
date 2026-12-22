# Tanah Aziz V3 — Transkrip, Potongan Bersih, Hook & Papan Cerita

**Status:** fasa perancangan sahaja. Belum ada suntingan penuh, masking atau render.

**Proses yang telah dibuat:**
- Satu laluan Whisper large-v3 dengan cap masa setiap perkataan (`data/prep.sh`, `work/words_v3.json`).
- Tiada analisis Whisper berulang. Pengesahan angka dibuat secara akustik dengan analisis spektrum, bukan Whisper semula.
- Tiada muzik atau SFX.

---

## A. Rujukan tambahan (fail Drive `1CDn_sEu…`)

### Dapatan
Fail ini **bukan video**. Ia imej PNG 941×1672 yang **sama bait demi bait** dengan `rujukan-kedudukan-tanah.png` dalam aset V1, iaitu peta rujukan kedudukan tanah. Fail ini dimuat turun ke folder sementara berasingan dan **tidak dimasukkan ke dalam projek, garis masa atau sebagai overlay**.

### Elemen yang sesuai diadaptasi
Semua elemen ini dicipta semula sebagai grafik vektor. Tiada piksel daripada imej ini digunakan.

| Elemen dalam rujukan | Adaptasi V3 |
|---|---|
| Pandangan ortografik atas-bawah dengan anotasi | Asas untuk **Interactive Land Map**. Dipaparkan di atas dron 4B3E sebenar, dijajarkan melalui homografi GCP V1. |
| Garis sempadan lot dengan nod bucu bulat | Sempadan PT 9324 dilukis beranimasi, dengan nod bucu "berdenyut". Warna kuning #FFC83D. Merah dikhaskan untuk CTA. |
| Garis putih simpanan jalan | Garis putih nipis yang dilukis beransur-ansur sebagai konteks akses jalan. |
| Label "pil" berputar mengikut arah jalan | Pil label gelap lut sinar dengan teks Montserrat putih/kuning, dijajar mengikut arah jalan sebenar. |
| Nombor lot jiran (13270, 13272, 13273) | *Hotspot* "kejiranan" sewaktu presenter berkata "dah dikelilingi kejiranan". |
| Label "Kawasan Padang Bola" | *Hotspot* PADANG BOLA, yang lokasinya disahkan dalam peta rujukan. |

### Tidak diadaptasi
- Gaya label kelabu muda atas putih, kerana kurang kontras dan tidak sejajar dengan identiti jenama.
- Peta tidak menunjukkan pantai, masjid atau PETRON, jadi **tiada pin peta** untuk lokasi-lokasi ini.

### ❓ Pengesahan diperlukan
Arahan Map-to-Reality meminta *"Use the original property reference image"*, tetapi arahan rujukan pula menyebut *"Do not extract screenshots or frames for use as overlays"*. Kedua-duanya merujuk fail yang sama.

**Cadangan saya:** guna imej ini sebagai **sumber data geometri sahaja**, iaitu koordinat sempadan dan label yang sudah disahkan melalui GCP V1. Peta dilukis semula sepenuhnya secara vektor, dan imej asal tidak ditindih ke dalam video. Mohon sahkan cadangan ini.

---

## B. Penjajaran peta ↔ dron (Map-to-Reality)

- `anchor_gcp_4B3E_0.json` (V1) memetakan peta rujukan ke bingkai 0 dron 4B3E.
- Sisa 8 titik kawalan: 0.2–6.8 px.
- Bucu PT 9324 yang dipetakan sepadan dengan sempadan dijejak V1 (`VF[0]`) dalam ±4 px.
- Dron 4B3E diputar **180°** berbanding peta rujukan. Peralihan akan memutar dan mengezum peta secara berterusan (interpolasi homografi) sehingga ia bertindih tepat dengan dron sebenar. Geografi kekal tepat sepanjang peralihan.

---

## C. Transkrip mentah (Whisper, mengikut frasa)

| Masa sumber | Ucapan (seperti didengar Whisper) |
|---|---|
| 0.38–7.57 | Kalau takut di lambung ombak, jangan berumah di pantai, tapi kalau takut hadap jam, baiklah bina rumah di pantai pula tuan puan. |
| 8.34–22.3 | Haa, hari ni Abe ada di tanah dekat dengan pantai bisikan bayu tuan puan, di mana kita ada di Semerak, Tok Bali sekarang ni, di mana Abe ada satu lot banglo untuk dibina rumah bersama pakej bina rumah bersama binikai daman. |
| 22.3–33.5 | Haa, tanahnya kat sini tuan puan, berkeluasan **1981** kaki persegi tuan puan, di mana tuan puan boleh bina rumah berkeluasan berbola **1100** kaki persegi dan ke atas. |
| 33.9–47.6 | Desain boleh custom. Haa, yang best ni tuan puan, tanah ni bersebelahan dengan padang bola. Haa, ni anak-anak boleh main bola tuan puan lepas ni. Haa, dan hot base ni juga dah ada, dah akses jalan tan tuan puan, tuan puan boleh tengok. |
| 48.4–61.1 | Haa, dan kalau tuan puan nak pergi ke patah bisikan bayu tu, dekat sangat tuan puan. **900** meter sahaja tuan puan. Sini tuan puan. Haa, tu. Patah bisikan bayu kat sini tuan puan. Haa, kat tuan puan boleh tengok, nanti kita tunjuk kat drone nanti. |
| 61.5–75.1 | Dan kalau ke jalan besar tuan puan, hanya **500** meter sahaja tuan puan. Haa, kat sini tu. Dan kalau tuan puan ke kaneh, akan jumpa masjid Kuala Semerak tuan puan. Haa, kalau kau kiri pulak, mahala ke besuk tu, akan jumpalah Petron Semerak tuan puan. |
| 75.8–87.3 | Haa, tanah ni memang comel tuan puan. Dah dikelilingi kejirannya. Kalau tuan puan boleh tengok, dah ada kejirannya dah. Haa, di sebelah-sebelah rumah ni, dah ada belakang dah. Depan ni pun dah ada rumah-rumah. |
| 88.1–94.3 | Banyak kemudahan yang ada kat sini tuan puan. So, tuan puan tunggu apa lagi? Cepat-cepat pergi NAB, sekarang! |

### Pembetulan ejaan dalam sari kata
Pembetulan ini hanya membetulkan ejaan perkataan yang disebut. Makna tidak diubah.

| Whisper | Sari kata |
|---|---|
| binikai daman | Mahligai Idaman |
| patah bisikan bayu | Pantai Bisikan Bayu |
| berbola | bermula |
| jalan tan | jalan tar |
| kaneh | kanan |
| kejirannya | kejiranan |
| pergi NAB | PM Abe |

---

## D. ⚠️ Semakan angka (akustik, tanpa Whisper semula)

| Ucapan | Whisper | Bukti akustik (frikatif /s/) | Status |
|---|---|---|---|
| Keluasan tanah | "1981" | Tiada /s/ selepas "berkeluasan"; bunyi bersuara ~0.86 s, kemudian satu /s/ di hujung. Corak ini sepadan dengan **"enam ribu lapan puluh satu"**. "Seribu sembilan ratus…" akan mempunyai /s/ di awal. | ✅ **6,081 KPS**, sepadan maklumat disahkan |
| Saiz rumah | "1100" | Satu /s/ ("seribu"), kemudian bunyi bersuara ~0.64 s tanpa /s/ kedua. Corak ini sepadan dengan **"seribu empat ratus"**. "Seribu seratus" akan ada /s/ kedua. | ✅ **1,400 KPS** |
| Jarak pantai | "900" | Tiada /s/ awal dikesan, jadi lebih cenderung "enam". Namun pengesan juga terlepas /s/ dalam "bisikan" di kawasan ini, maka bukti ini **tidak muktamad**. | ❓ **Perlu didengar oleh klien** |
| Jalan besar | "500" | Selaras dengan maklumat disahkan | ✅ 500 M |

**Klip semakan:** `renders/semak-audio/V3-SEMAK-*.m4a` (pepatah pembuka, keluasan, saiz rumah, jarak pantai, arah PETRON).

**Peraturan yang diluluskan sebelum ini:** jika presenter tersalah sebut, sebutan itu dibuang dan angka betul dipaparkan dalam grafik. Jika jarak pantai yang disebut ialah "sembilan ratus", baris *"[…] meter sahaja tuan puan"* akan dibuang. Grafik akan memaparkan **600 M**, dan "dekat sangat tuan puan" menjadi penutup ayat.

**Harga RM388,000 tidak disebut dalam V3.** Mengikut arahan ("use relevant information according to the actual V3 dialogue"), harga **tidak dipaparkan** melainkan diluluskan secara khusus, contohnya sebagai kad CTA.

---

## E. Potongan bersih yang dicadangkan (`data/v3_edl.py`)

**Dibuang:**
- Semua "Haa" (12 kali).
- Pengulangan "tuan puan" berganda.
- "hot base ni juga dah ada" (frasa tidak jelas).
- Ulangan "Sini tuan puan. Haa, tu. Pantai Bisikan Bayu kat sini tuan puan".
- "Haa, kat sini tu".
- Ulangan "kalau tuan puan boleh tengok, dah ada kejiranan dah… sebelah-sebelah rumah ni, dah ada belakang dah".
- Jeda janggal.

| # | Sumber | Ucapan disimpan |
|---|---|---|
| 1 | 0.34–7.74 | Kalau takut dilambung ombak, jangan berumah di tepi pantai, tapi kalau [tak] takut …, baiklah bina rumah di pantai pula tuan puan. |
| 2 | 8.68–13.56 | Hari ni Abe ada di tanah dekat dengan Pantai Bisikan Bayu tuan puan, |
| 3 | 14.10–16.11 | di mana kita ada di Semerak, Tok Bali sekarang ni, |
| 4 | 16.64–22.37 | Abe ada satu lot banglo untuk dibina rumah bersama pakej bina rumah bersama Mahligai Idaman. |
| 5 | 22.62–23.76 | Tanahnya kat sini, |
| 6 | 24.51–26.97 | berkeluasan 6,081 kaki persegi, |
| 7 | 27.59–33.32 | di mana tuan puan boleh bina rumah berkeluasan bermula 1,400 kaki persegi dan ke atas. |
| 8 | 33.79–34.63 | Design boleh custom. |
| 9 | 35.08–38.98 | Yang best ni tuan puan, tanah ni bersebelahan dengan padang bola. |
| 10 | 39.57–42.57 | Ni anak-anak boleh main bola tuan puan lepas ni. |
| 11 | 44.64–45.99 | Dah akses jalan tar, |
| 12 | 46.62–47.88 | tuan puan boleh tengok. |
| 13 | 48.50–52.08 | Dan kalau tuan puan nak pergi ke Pantai Bisikan Bayu tu, dekat sangat tuan puan. |
| 14 | 52.76–53.85 | [600/900?] meter sahaja tuan puan. *(bergantung pada semakan D)* |
| 15* | 59.94–60.99 | Nanti kita tunjuk kat drone. *(pilihan: isyarat semula jadi untuk beralih ke dron)* |
| 16 | 61.37–65.20 | Dan kalau ke jalan besar tuan puan, hanya 500 meter sahaja tuan puan. |
| 17 | 66.59–70.45 | Dan kalau tuan puan ke kanan, akan jumpa Masjid Kuala Semerak tuan puan. |
| 18 | 71.36–75.58 | Kalau ke kiri pulak, [arah ke Besut] tu, akan jumpalah PETRON Semerak tuan puan. |
| 19 | 76.20–78.06 | Tanah ni memang comel tuan puan. |
| 20 | 78.52–79.44 | Dah dikelilingi kejiranan. |
| 21* | 85.64–87.39 | Depan ni pun dah ada rumah-rumah. *(pilihan)* |
| 22 | 88.03–89.61 | Banyak kemudahan yang ada kat sini tuan puan. |
| 23 | 89.89–94.44 | So, tuan puan tunggu apa lagi? Cepat-cepat PM Abe sekarang! |

**Anggaran tempoh:**
- **~68.0 s** dengan baris pilihan.
- **~65.2 s** tanpa baris pilihan.
- Tanpa baris 14 (jika jarak disebut salah): ~64.1 s.

Semuanya dalam sasaran 60–65 s, atau di bawah had 75 s. Beberapa sempadan potongan masih jatuh di tengah suku kata (−18 hingga −36 dB). Sempadan ini akan dihaluskan pada tahap bentuk gelombang semasa suntingan.

---

## F. Sudut pemasaran terkuat

**"Rumah impian dekat pantai — tanpa tinggal di tepi ombak."**

Pepatah pembuka presenter sendiri memberi pembukaan yang kuat dari segi budaya. Tanah ini dekat pantai (Pantai Bisikan Bayu), tetapi berada dalam kejiranan yang sudah ada, bersebelahan padang bola, dengan akses jalan tar dan pakej tanah + rumah bersama Mahligai Idaman.

*Nota:* tiada tuntutan keselamatan seperti "bebas banjir" atau "selamat dari hakisan". Mesej hanya merujuk kepada fakta jarak dan persekitaran.

---

## G. Lima cadangan hook (dua baris, Montserrat Black, putih + #FFC83D)

1. **TAKUT DILAMBUNG OMBAK?** / **INI TANAH DEKAT PANTAI.** — Selari dengan pepatah. ⭐ *Disyorkan*
2. **NAK RUMAH DEKAT PANTAI?** / **LOT BANGLO DI SEMERAK!**
3. **PANTAI DEKAT, PADANG BOLA** / **SEBELAH TANAH!**
4. **LOT BANGLO 6,081 KPS** / **DEKAT PANTAI BISIKAN BAYU**
5. **TANAH + RUMAH** / **BERSAMA MAHLIGAI IDAMAN**

---

## H. Papan cerita berasaskan cap masa

Masa output ialah anggaran (versi ~68 s dengan baris pilihan).

| Output | Sumber | Ucapan | Visual & teknik |
|---|---|---|---|
| 0.0–3.6 | 0.34–3.9 | Kalau takut dilambung ombak, jangan berumah di tepi pantai, | **Hook.** Presenter di jalan dengan *punch-in* 1.12→1.06 (ease-out). Hook dua baris muncul huruf demi huruf (kinetik) dalam zon selamat, dengan baris kuning di belakang presenter (matte). |
| 3.6–7.4 | 3.9–7.74 | tapi kalau…, baiklah bina rumah di pantai pula | **Map-to-Reality.** Zum lancar keluar dari presenter ke peta vektor PT 9324 (gaya garis putih, kertas gelap). Sempadan kuning dilukis bucu demi bucu, dan label pil "PT 9324" muncul. Peta kemudian berputar 180° dan berskala melalui homografi GCP sehingga bertindih tepat dengan dron 4B3E sebenar. Sempadan bersambung sebagai garis yang dijejak V1. |
| 7.4–12.3 | 8.68–13.56 | Hari ni Abe ada di tanah dekat dengan Pantai Bisikan Bayu | Kembali ke presenter melalui zum lancar dari pusat lot. Tag lokasi "KUALA SEMERAK · TOK BALI" ditaip kinetik. |
| 12.3–20.0 | 14.10–22.37 | Semerak, Tok Bali … lot banglo … pakej … Mahligai Idaman | **Editorial Multi-Panel.** Grid 3 panel beranimasi: presenter (kiri, tinggi penuh), dron 1A84 2.6–7.2 s (belum digunakan di V1/V2), dan panel tipografi "LOT BANGLO / PAKEJ TANAH + RUMAH / MAHLIGAI IDAMAN". Panel berubah saiz mengikut keyframe. |
| 20.0–23.6 | 22.62–26.97 | Tanahnya kat sini, berkeluasan 6,081 kaki persegi | **Interactive Land Map.** Dron 4B3E atas-bawah dengan sempadan dijejak. *Hotspot* "ketukan" (gelang berdenyut) pada lot memaparkan kad 6,081 KPS / 565 m² / PT 9324. |
| 23.6–29.4 | 27.59–33.32 | bina rumah … bermula 1,400 kaki persegi dan ke atas | **Blueprint Reveal (konsep).** Wireframe generik jejak ~130 m² (≈1,400 kps) dilukis di atas lot yang dijejak, kemudian "naik" sebagai wireframe 2.5D. Label kekal: **ILUSTRASI KONSEP SAHAJA — BUKAN PELAN BINAAN YANG DILULUSKAN**. Kad "RUMAH BERMULA 1,400 KPS". |
| 29.4–30.2 | 33.79–34.63 | Design boleh custom. | Garis wireframe "menyusun semula" dengan bentuk bumbung generik bertukar dua kali. Teks "DESIGN BOLEH CUSTOM". Tiada pelan bilik. |
| 30.2–34.1 | 35.08–38.98 | … bersebelahan dengan padang bola. | **Gerak isyarat 1** (sumber ~36.4–38.4, tangan terbuka menyapu ke kiri skrin): panel "SEBELAH / PADANG BOLA" mengembang dari tapak tangan mengikut keyframe kedudukan tangan. **Editorial Freeze Frame** ≤0.6 s pada hujung sapuan: presenter dipotong dengan garis tepi putih dan latar nyahtepu. |
| 34.1–37.1 | 39.57–42.57 | anak-anak boleh main bola | B-roll kontekstual dari rakaman V3 sendiri (sumber ~39–40.5, kamera berpusing ke padang). Kemudian *hotspot* PADANG BOLA pada peta interaktif, mengikut lokasi yang disahkan dalam peta rujukan. |
| 37.1–39.7 | 44.64–47.88 | Dah akses jalan tar, tuan puan boleh tengok. | **Gerak isyarat 2** (sumber ~45.0–45.6, lengan menunjuk ke jalan): teks "AKSES JALAN TAR" "terbentang" dari hujung jari di sepanjang permukaan jalan (2.5D, diikat pada jalan). |
| 39.7–44.4 | 48.50–53.85 (+59.94–60.99) | Pantai Bisikan Bayu … dekat sangat … [meter] … tunjuk kat drone | Peralihan *seamless zoom* ke dron 144 (pantai). Kad "PANTAI BISIKAN BAYU / 600 M". Tiada pin arah. |
| 44.4–49.3 | 61.37–65.20 | jalan besar … 500 meter | Dron JU (jalan utama) dengan bingkai baharu (pangkas berbeza, ken-burns perlahan). Kad "JALAN UTAMA TOK BALI / 500 M". |
| 49.3–53.1 | 66.59–70.45 | ke kanan … Masjid Kuala Semerak | **Gerak isyarat 3** (sumber ~67.4–70.2, lengan diangkat tinggi): kad "MASJID KUALA SEMERAK / 1 KM" muncul dari tangan dan naik ke langit. Tiada anak panah arah. |
| 53.1–57.3 | 71.36–75.58 | ke kiri … PETRON Semerak | **Gerak isyarat 4** (sumber ~71.4–75.0, lengan lurus): kad "PETRON SEMERAK / 1.5 KM" muncul dari tangan. Kad Masjid berkumpul ke multi-panel kecil di atas. |
| 57.3–61.9 | 76.20–79.44 (+85.64–87.39) | Tanah ni memang comel … dikelilingi kejiranan | Rakaman V3 sebenar (deretan rumah di latar). **Editorial Freeze Frame** dengan label "KEJIRANAN SEDIA ADA". Kemudian peta interaktif: *hotspot* lot jiran 13270 / 13272 / 13273 menyala satu demi satu. |
| 61.9–68.0 | 88.03–94.44 | Banyak kemudahan … tunggu apa lagi? … PM Abe sekarang! | **Multi-panel ringkasan** (grid 2×2: 6,081 KPS · 1,400 KPS · PANTAI 600 M · JALAN UTAMA 500 M), kemudian presenter *punch-in* 1.18 dan pil CTA merah "JOM, PM ABE SEKARANG!". |

---

## I. Pemilihan dron (V1/V2 boleh guna semula)

| Klip | Julat V3 | Kegunaan | Nota guna semula |
|---|---|---|---|
| 4B3E (50 fps) | 0–7.8 s | Map-to-Reality, peta interaktif, blueprint | Satu-satunya klip dengan penjejakan sempadan disahkan (V1) dan GCP. Rawatan grafik V3 berbeza sepenuhnya. |
| 1A84 (62.5 fps) | 2.6–7.2 s | Panel konteks lot banglo | **Belum digunakan** dalam V1/V2 |
| 144 (62.5 fps) | 2.6–6.1 s | Pantai | Julat ini digunakan dalam V2. Dibezakan dengan bingkai, kelajuan dan tipografi baharu. |
| JU (50 fps) | 5.0–7.6 s | Jalan utama | Sebahagian digunakan dalam V1 dengan rawatan lain |
| Rakaman V3 sendiri | ~39–40.5 s, 76–87 s | Padang, kejiranan | B-roll kontekstual asli |

Dron tidak akan diterbalikkan dan geografi tidak diubah.

---

## J. Pelan keyframe & motion graphics

- **Punch-in presenter:** 1.05–1.20× sahaja (sumber 1080p). Ada penstabilan ringan untuk rakaman sambil berjalan. Ease-out pada perubahan skala dan smoothstep pada hanyutan.
- **Gerak isyarat (4 momen):** penjejakan separa manual. Keyframe tangan dibuat setiap 3–5 bingkai pada titik utama, diisi dengan aliran optik KLT, kemudian dilicinkan (One-Euro / Savitzky-Golay).
  - Grafik dilekatkan pada kedudukan tangan dengan lag 2–3 bingkai, skala 0.6→1.0 (back-out) dan kelegapan 0→1. Ia kemudian "dilepaskan" ke kedudukan tetap dalam zon selamat.
  - Matte RVM memastikan tangan tidak menutup teks penting. Teks diletakkan di luar laluan lengan.
- **Map-to-Reality:**
  - Peta vektor dibina daripada koordinat yang disahkan.
  - Garis dilukis dengan pelarasan *stroke-dash* (ease-in-out).
  - Peralihan ke dron menggunakan interpolasi homografi I → H dalam 1.2 s, dengan putaran 180° yang lancar dan silang-lembut ke dron.
- **Interactive Map:** gelang *tap* berdenyut (skala 0.4→1.4, kelegapan 1→0, 0.6 s), kemudian kad muncul dari titik *hotspot* (back-out).
- **Blueprint:** garis wireframe dilukis mengikut panjang laluan, kemudian diekstrusi 2.5D setinggi ~1 tingkat dengan homografi lot V1. Penafian dipaparkan sepanjang ia kelihatan.
- **Freeze Frame (2 kali):** pada jeda semula jadi, setiap satu ≤0.6 s. Presenter dipotong, diberi garis tepi putih 6 px, latar dinyahtepukan 70%, dan kad editorial ditambah. Audio diteruskan tanpa jurang.
- **Multi-panel:** grid dengan pinggir 12 px dan bingkai nipis putih/kuning. Panel bertukar saiz dengan smoothstep.
- **Tipografi:**
  - Montserrat Black untuk angka dan tajuk.
  - ExtraBold untuk label.
  - SemiBold untuk tag kecil.
  - Sari kata tanpa latar hitam padu, dengan bayang lembut.
- **Zon selamat:** audit automatik V2 diguna semula (x 60–960, y 220–1470), bersama zon kulit muka (*cover*) pada bingkai pertama.

---

## K. Keputusan yang diperlukan
1. Pilihan hook (1–5).
2. Jarak pantai dalam klip `V3-SEMAK-4`: "enam ratus" atau "sembilan ratus"?
3. Peta rujukan: setuju digunakan sebagai **data geometri sahaja**, dengan peta dilukis semula secara vektor?
4. Baris pilihan 15 ("Nanti kita tunjuk kat drone") dan 21 ("Depan ni pun dah ada rumah-rumah"): simpan atau buang?
5. Harga RM388,000: tidak dipaparkan (kerana tidak disebut), atau dipaparkan sebagai kad CTA?
6. Kelulusan papan cerita untuk memulakan suntingan, masking (RVM untuk julat terpilih sahaja) dan pratonton gerakan.

---

## L. Keputusan klien (disahkan) & tindakan

**Maklumat hartanah tetap, digunakan secara konsisten:**
- PT 9324
- 6,081 KPS / 565 m²
- Kuala Semerak, Tok Bali
- Pantai Bisikan Bayu 600 M
- Jalan Utama Tok Bali 500 M
- PETRON Semerak 1.5 KM
- Masjid Kuala Semerak 1 KM
- Rumah bermula 1,400 KPS

### Jarak pantai: dialog dikekalkan ("600 meter je tuan puan")
Analisis akustik tambahan dibuat tanpa Whisper:
- Dalam ayat 51.4–54.4 s, pengesan frikatif **berjaya mengesan /s/ awal dalam "sangat" (51.46 s)**. Namun tiada langsung /s/ di awal nombor.
- "Sembilan" bermula dengan /s/ yang kuat, manakala "enam" bermula dengan vokal.
- "Sahaja" juga tidak menunjukkan /s/, iaitu sebutan Kelantan "je".

Kesimpulan: ucapan ialah **"enam ratus meter je"**. Whisper tersilap dengar sebagai "900". Dialog penuh dikekalkan dan grafik memaparkan 600 M. Jika klien mendengar sebaliknya dalam klip `V3-SEMAK-4`, baris ini dibuang dan 600 M dipaparkan melalui grafik sahaja.

### Dialog
- **"Nanti kita tunjuk kat drone"** dikekalkan sebagai peralihan ke dron.
- **"Depan ni pun dah ada rumah-rumah"** dikekalkan. Rakaman 85.6–87.3 s menunjukkan Aziz menunjuk ke deretan rumah di seberang padang, jadi ia menyokong nilai jualan kejiranan. Momen ini juga calon *freeze frame* "KEJIRANAN SEDIA ADA".
- **Tempoh anggaran: ~68.0 s** (23 segmen), dalam had 75 s.

### Lain-lain
- **Peta rujukan:** digunakan sebagai data geometri sahaja. Peta dilukis semula secara vektor daripada koordinat yang disahkan (GCP V1 dan `VF_copy_4B3E`). Imej asal tidak dimasukkan ke dalam garis masa atau sebagai overlay.
- **Harga:** RM388,000 tidak dipaparkan.
- **Seterusnya:** menunggu pilihan hook akhir sebelum pratonton gerakan.

---

## M. Pratonton gerakan (720×1280, 25 fps): kelulusan kreatif akhir

**Hook diluluskan:** "TAKUT DILAMBUNG OMBAK?" (putih) / "TENGOK TANAH NI!" (kuning #FFC83D, ~18% lebih besar). Spesifikasi:
- Montserrat Black, berpusat, 4 s.
- Muncul dengan *scale pop* (back-out).
- Zum keyframe halus 1.00→1.035 sepanjang tempoh hook.
- **Teks di belakang presenter:** matte RVM dikomposit semula di atas teks. Pertindihan dihadkan supaya hanya rambut menyentuh baris 2, kerana pertindihan penuh menutup huruf "TA" dalam "TANAH". Baris 1 dimuatkan ke lebar ~830 px dalam zon selamat; baris 2 guna skala yang sama, jadi kekal 1.18×.
- Baris 1 muncul seiring "Kalau takut dilambung ombak". Baris 2 muncul selepas "ombak".
- Punch-in presenter 1.12→1.06.

| Fail | Sumber | Kandungan |
|---|---|---|
| `TA-V3-PRATONTON-1-HOOK-PETA` | 0.30–13.60 | Hook → zum menembusi presenter → peta vektor dilukis (jalan, lot jiran, padang, PT 9324) → peta berputar 180° dan berskala mengikut homografi GCP V1 sehingga terkunci pada dron 4B3E → sempadan mengikut jejak V1 → kembali ke presenter |
| `TA-V3-PRATONTON-2-PAKEJ` | 14.05–22.40 | Tag lokasi → multi-panel (presenter · dron 1A84 tanah sebenar · wireframe rumah konsep + penafian) → tipografi kinetik berurutan PAKEJ / **BINA RUMAH** / **BERSERTA TANAH** / BERSAMA MAHLIGAI IDAMAN |
| `TA-V3-PRATONTON-3-GERAK-ISYARAT` | 35.05–39.00 + 66.55–75.60 | 3 gerak isyarat sebenar (lihat di bawah) |
| `TA-V3-PRATONTON-4-BLUEPRINT` | 22.60–34.65 | Peta interaktif (sempadan dijejak, *hotspot* berdenyut, kad 6,081 KPS) → kad dron condong 48° → grid tinjauan → tapak → dinding → bumbung (rumah generik ~130 m² ≈ 1,400 kps, skala sebenar ikut px/m lot) → kad 1,400 KPS & KE ATAS → "Design boleh custom" (bumbung bertukar gable → hip → rata) |

### Gerak isyarat
Penjejakan separa manual: arah tunjuk ditetapkan secara manual, kemudian titik hujung siluet matte dikira dan dilicinkan dengan Savitzky-Golay. Grafik dikekang dalam zon selamat.

1. **Padang bola:** sapuan tangan kiri. "SEBELAH" melekat pada tangan, kemudian kad PADANG BOLA lahir dari tangan dan dilepaskan ke kedudukan rehat. Diikuti **freeze frame editorial** (0.6 s): latar dinyahtepu dan presenter diberi garis tepi putih.
2. **Masjid Kuala Semerak 1 KM:** lengan diangkat. Kad mengikut tangan, kemudian berehat di atas.
3. **PETRON Semerak 1.5 KM:** lengan lurus. Kad masjid mengecil ke panel rujukan, dan kad PETRON lahir dari tangan.

Isyarat "jalan tar" tidak digunakan kerana tangan kurang jelas. Tiga isyarat masih dalam had 3–4 yang diluluskan.

### Kepatuhan
- Tiada imej rujukan dalam garis masa: peta dilukis semula secara vektor daripada koordinat (`G['poly']` + H).
- Tiada harga, muzik atau SFX. Audio presenter asal digunakan dengan fade 12 ms di setiap potongan.
- Penafian "ILUSTRASI KONSEP SAHAJA — BUKAN PELAN BINAAN YANG DILULUSKAN" dipaparkan setiap kali wireframe kelihatan.
- Tiada pin atau anak panah arah untuk masjid, PETRON atau pantai.
- Audit zon selamat (x 60–960, y 220–1470) dibuat secara automatik semasa render.

### Sari kata yang perlu disahkan
- "tapi kalau takut **hadap jem**" (Whisper: "hadap jam"). Ditafsir sebagai *jem* = kesesakan lalu lintas.
- "**menghala ke Besut** tu" (Whisper: "mahala ke besuk").

### Keputusan semakan teknikal
- Tempoh pratonton: 12.3 s, 7.8 s, 12.0 s dan 10.2 s.
- Kesemuanya 720×1280 pada 25 fps.
- Audit zon selamat: **0 pelanggaran** untuk keempat-empat pratonton.
- Audio pratonton 1: −17.1 LUFS, puncak −0.6 dBFS (audio asal tanpa pemprosesan).

---

## N. V3.1: Penghalusan kecil & potongan bersih akhir

### Punca dialog terpotong dalam V3
Sempadan potongan V3 di-"snap" ke titik tenaga terendah dalam ±0.15 s di sekitar cap masa Whisper. Cap masa Whisper hanyut ~0.1–0.6 s, jadi beberapa potongan jatuh di tengah suku kata. V3.1 membina semula **setiap** sempadan daripada peta pulau ucapan (senyap <−45 dB ≥40 ms) dan peta frikatif /s/, tanpa Whisper semula.

| Ayat | V3 | V3.1 |
|---|---|---|
| "…baiklah bina rumah di pantai **pula tuan puan**." | tamat 7.74 s | tamat **8.18 s** (ucapan tamat 8.10 s) |
| "**ber**keluasan 6,081 kaki **persegi**" | 24.51–26.97 s ("ber-" & "-gi" terpotong) | **24.76 s**–… ("ber-" bermula 24.81 s; /s/ "persegi" pada 27.16 s) |
| "…kaki persegi dan ke **atas**." | tamat 33.32 s | tamat **33.68 s** (/s/ akhir "atas" berakhir ~33.6 s) |
| "Design boleh **custom**." | tamat 34.63 s | tamat **34.90 s** |
| "…dengan **padang bola**." | tamat 38.98 s | tamat **39.42 s** ("padang bola" pada 38.84–39.36 s) |
| "Dah akses jalan **tar**," | tamat 45.99 s | tamat **46.33 s** |
| "600 meter je tuan **puan**." | tamat 53.85 s | tamat **54.14 s** |
| "…Masjid Kuala Semerak tuan **puan**." | tamat 70.45 s | tamat **70.92 s** |
| "…PETRON Semerak tuan **puan**." | tamat 75.58 s | tamat **75.84 s** |

### Pembersihan
- **Dibuang:** "tuan puan" berganda selepas "kat sini" dan "jalan tar"; "hot base ni juga dah ada"; ulangan lokasi pantai; ulangan kejiranan; "Haa, kat sini tu".
- **Jeda janggal dipendekkan:** sebelum "Design" (0.37 s), sebelum "tunggu apa lagi" (0.49 s) dan sebelum "Cepat-cepat" (0.81 s).
- **Dikekalkan (tidak boleh dipotong tanpa memotong suku kata):**
  - "Haa," yang bercantum terus dengan "hari ni…", "dan kalau…" dan "ni anak-anak…".
  - "…persegi tuan puan, di mana tuan puan…": tiada jeda selamat.
- Semua 19 sambungan diukur senyap (−55 hingga −75 dB RMS ±10 ms), dengan fade 12 ms.
- **Tempoh akhir: 72.8 s, 20 segmen** (dalam had 75 s). Audio presenter asal: −16.5 LUFS, tanpa pemprosesan.
- **Sari kata:** cap masa Whisper yang jatuh dalam senyap (hanyut awal) dijajarkan ke onset ucapan sebenar seterusnya.
- **Grafik:** semua grafik diselaraskan semula dengan onset sebenar: pakej (19.78/20.02/20.60/21.47 s), "kat sini" (23.41 s), "berkeluasan" (24.81 s), "seribu…" (30.96 s), "dan ke atas" (~33.0 s), masjid (69.05 s), PETRON (74.20 s).

### Hook
- Hook kini berada **di atas kepala**, tanpa pertindihan (kesan teks di belakang presenter dibuang). Kepala tertinggi sepanjang 4 s ialah y≈672, jadi dasar kumpulan hook diletakkan pada y≈628. Bahagian atas ≥ y 480 berada dalam zon kulit muka 4:5.
- Kedua-dua baris dimuatkan ke lebar maksimum zon selamat, 843 px dakwat (x 60–960, pusat 510), termasuk overshoot pop (≤1.5%) dan zum keyframe (≤2%).
- **Had fizikal:** baris 1 ("TAKUT DILAMBUNG OMBAK?", 22 aksara Montserrat Black) sudah hampir memenuhi lebar zon selamat dalam V3, jadi ia hanya boleh membesar ~4% tanpa memecah baris atau memampatkan fon. Baris 2 membesar **~37%**. Hierarki kini lebih kuat (baris 2 kuning ≈1.5× tinggi baris 1).

### Padang bola (rakaman produksi baharu)
- **Fail:** `padang-bola-v3.mov`: 1080×1920, HEVC SDR BT.709, ~89.9 fps, 12 s, tiada audio. Pan ke kanan merentasi padang bola sebenar: tiang gol pada 0–4 s; jalan dan rumah berdekatan lot pada 6–11 s, selaras dengan "Kawasan Padang Bola" dalam peta rujukan.
- **Segmen dipilih:** 0.30–2.66 s (tiang gol jelas), gerak perlahan 0.85x, zum keyframe 1.10→1.02.
- **Peralihan sepadan gerak isyarat:** freeze frame editorial pada "padang bola" (38.84–39.42 s, tangan kanan menunjuk ke kanan), kemudian **tolakan mendatar ke kiri** dengan kabur gerakan (0.4 s), searah dengan pan kamera ke kanan.
- **Kesinambungan:** kad gerak isyarat "PADANG BOLA" terbang dari kedudukan rehatnya dan **mendarat sebagai label dijejak** di atas palang tiang gol sebenar. Penjejakan dibuat dengan korelasi fasa pan per bingkai, dengan garis penunjuk dan titik pada palang.
- Sari kata "anak-anak boleh **main bola**" dipaparkan di atas B-roll. Tiada overlay tambahan.

### V3.1b: Pembetulan penjajaran tipografi
- **Punca:** semua tipografi berasaskan tengah berpusat pada x=510 (pusat zon selamat lama x 60–960), bukan pada pusat komposisi sebenar. Ini menyebabkan anjakan 30 px ke kiri.
- **Pembetulan:** satu pemalar `CX = 540` (720p → 360) digunakan untuk hook (kedua-dua baris), sari kata, tag lokasi, tipografi pakej, kad 6,081 / 1,400, penafian blueprint, garis penunjuk kad dan kumpulan "DESIGN BOLEH CUSTOM".
- **Grafik tidak diubah:** grafik dijejak pada tanah (label peta, sempadan lot) dan kad gerak isyarat kekal pada kedudukan sengaja masing-masing.
- **Sauh:** setiap sprite berpusat pada kotak sempadan dakwat sebenarnya. Animasi skala/pop berpaksi pada pusat itu, jadi pusat mendatar terkunci. Tipografi berada dalam ruang skrin, tidak terikat pada gerakan kamera atau penjejakan presenter. Putaran dan skew adalah 0°.
- **Audit jidar (1080 px):** semua sari kata, hook, pakej, kad info, penafian dan DESIGN BOLEH CUSTOM berpusat pada **540.0** dengan jidar kiri = kanan (perbezaan < 1.5 px).
- **Zon selamat:** hook kekal dalam saiz asal (dakwat 113–967 px). Had kanan 960 dikenakan hanya pada rel ikon UI (y > 700). Kawasan hook (y 496–631) mempunyai jidar simetri.
- Saiz fon, warna dan animasi tidak diubah. Garis panduan merah hanya terdapat dalam imej semakan, bukan dalam output.

### V3.1c: Pantai & lokasi (aset produksi baharu)

**Analisis aset**

| Aset | Butiran | Kesesuaian |
|---|---|---|
| 01 `pantai-video-v3.mov` | Video dron DJI, 1080×1920, H.264 SDR BT.709, 62.5 fps, 6.1 s, tiada audio. Pandangan serong ke arah laut: dron bergerak ke hadapan merentasi kampung, belukar dan hutan ru, menuju garisan pantai. | Sangat sesuai sebagai syot pengenalan lokasi. Pergerakan semula jadi ke arah laut sepadan dengan "dekat dengan Pantai Bisikan Bayu". |
| 02 `pantai-udara-v3.jpg` | Foto dron DJI FC9113, 2427×4314 (9:16), 10 Dis 2026, altitud ~174 m. Kawasan dan pandangan yang sama seperti Aset 01. | Sesuai untuk penerangan jarak 600 M. Dibingkai rapat pada laut dan hutan ru supaya tidak mengulang komposisi video. |

**Penilaian pendekatan**
1. **B-roll pantai sinematik skrin penuh: DIPILIH (Aset 01, 11.1–16.6 s).**
2. **Foto udara animasi: DIPILIH (Aset 02, 600 M).** Hanya zum keyframe perlahan dan seragam. Parallax tidak digunakan, kerana memisahkan lapisan foto memerlukan topeng rekaan yang boleh mengherotkan geografi.
3. **Peralihan presenter → dron:** zum-tembus ringkas 0.32 s, dipotong dalam jeda sebenar "dekat | dengan Pantai…" (10.91–11.32 s).
4. **Multi-panel: ditolak.** Pakej multi-panel bermula sejurus selepas (16.6 s), jadi dua multi-panel berturut-turut akan berulang dan sesak.
5. **Kekal presenter sahaja: ditolak.** "Dekat dengan Pantai Bisikan Bayu" adalah tuntutan visual, dan kini ada bukti visual sebenar.

**Pelaksanaan**
- **10.91 → 16.60 s:** "…dengan Pantai Bisikan Bayu tuan puan, di mana kita ada di Semerak, Tok Bali sekarang ni,". Aset 01 dimainkan pada masa nyata (0.35–5.83 s), dengan tolakan keyframe 1.00 → 1.06 ke arah pantai. Tag **KUALA SEMERAK · TOK BALI** dikekalkan pada kedudukan dan masa asal, dengan bayang lembut di belakangnya supaya mudah dibaca. Seterusnya potong terus ke multi-panel PAKEJ.
- **49.95 → 54.14 s:** "…Pantai Bisikan Bayu tu, dekat sangat tuan puan. 600 meter je tuan puan." Aset 02 dibingkai rapat pada laut dan hutan ru (zum 1.25 → 1.45, skala seragam), dengan larut silang 0.32 s. Kad info berpusat **KE PANTAI BISIKAN BAYU · 600 M** (gaya sama seperti kad 6,081) muncul pada "600". Tiada pin atau anak panah geografi.
- Audio presenter berterusan tanpa sebarang pemotongan. Gred warna `look()` yang sama digunakan. Aset tidak diregangkan atau dibalikkan.

**Sari kata ditambah:** semakan mendapati 44.9–65.4 s dan 76.2–94.5 s belum mempunyai sari kata. Sari kata ini kini dibina daripada teks EDL yang diluluskan dan cap masa Whisper sedia ada, tanpa transkripsi semula.

## O. QC pratonton penuh V3.1c (720×1280, 25 fps, 72.8 s)

**Audio & potongan bersih**
- 20 segmen dan 19 sambungan, semuanya dalam senyap sebenar (−55 hingga −75 dB RMS ±10 ms), dengan fade 12 ms. Tiada suku kata terpotong.
- Audio presenter asal tanpa pemprosesan: −16.5 LUFS. Tiada muzik dan tiada SFX.
- Pengisi yang tinggal hanyalah tiga "Haa," yang bercantum terus dengan perkataan seterusnya tanpa jeda. Membuangnya akan memotong suku kata, jadi ia dikekalkan.

**Sari kata**
- Liputan penuh: semakan setiap 10 ms menunjukkan **0 ms** ucapan (> −35 dB) tanpa sari kata.
- Sari kata yang sebelum ini tiada (44.9–65.4 s dan 76.2–94.5 s) kini lengkap dan disahkan.
- Penyegerakan: setiap sari kata bermula pada onset ucapan sebenar. Dua sari kata dibetulkan:
  - "baiklah…" dianjak dari 5.74 ke 6.12 s ("jem" tamat 5.78; "baiklah" bermula 6.14).
  - "So, tuan puan" bermula 90.13 s (frikatif /s/ pada 90.15).
- Gaya: Montserrat 800, 46 px, putih #FFFFFF dan kuning #FFC83D, berpusat x=540, dengan bayang teks lembut. **Tiada latar hitam pejal.**

**Tipografi & penjajaran**
- Semua tipografi berasaskan tengah berpusat pada CX=540, dengan jidar kiri = kanan (perbezaan < 1.5 px). Hook berada di atas kepala tanpa pertindihan.
- Fon hanya Montserrat 600/800/900. Putaran dan skew 0°, dan tiada hanyutan mendatar semasa skala.
- Audit zon selamat bagi setiap bingkai pratonton penuh: lihat keputusan render.

**Kualiti visual & sempadan adegan**
- Sempadan adegan dilaraskan mengikut EDL V3.1:
  - blueprint dilanjutkan hingga 34.95 s ("custom" penuh, tiada kilatan presenter 0.2 s);
  - kad masjid kekal hingga 70.95 s;
  - kad PETRON kekal hingga 75.90 s ("tuan puan" penuh).
- Elemen yang dikekalkan: Map-to-Reality, PAKEJ BINA RUMAH BERSERTA TANAH, blueprint dan penafian, B-roll padang bola dengan peralihan tolak, kad gerak isyarat, dron pantai (lokasi) dan foto udara 600 M.

## P. V3.1D: Penghalusan 21 saat terakhir (00:50 → tamat)

**Pembetulan audio "Dah dikelilingi kejiranan"**
- **Punca:** segmen V3.1 tamat pada 79.46 s, iaitu selepas "Dah dikelilingi". Seluruh perkataan **"kejiranan" (79.51–79.97 s)** terpotong, sebab itulah sebutan kedengaran tidak jelas.
- **Analisis gelombang:**
  - "kejira-nan" berakhir dengan nasal /n/ pada 79.95–79.97 s (centroid ~200–330 Hz);
  - letusan /k/ "Kalau" bermula pada 79.98 s.
  - Sempadan baharu ialah **79.972 s**, dalam penutupan /k/, dengan fade 12 ms.
- Ayat ini direkodkan ~3 dB lebih perlahan daripada ayat sebelumnya, jadi penguatan halus **+2.5 dB** dikenakan pada segmen ini sahaja. Tiada EQ dan tiada penjanaan suara.
- **Alternatif dinilai:** "Kalau tuan puan boleh tengok, dah ada kejiranan dah" (79.98–81.95 s). Ia tidak diperlukan kerana ayat asal kini lengkap dan lebih ringkas. Menggabungkan kedua-duanya akan berulang.

**500 M:** "JALAN UTAMA TOK BALI" (putih) muncul pada "jalan besar" (61.84 s), dan "500 M" (kuning, 250 px) pada "500 meter" (63.47 s). Kedua-dua baris berpusat di langit atas kepala; kedudukan dasar diukur daripada matte RVM baharu (61.40–65.40 s). Tolakan digital halus 1.12 → 1.20 berlaku pada "500". Tiada kotak latar.

**Masjid / PETRON:** kad berkotak diganti dengan tag tanpa kotak:
- ikon Lucide dalam bulatan kuning, dengan pop dan denyut cincin;
- nama (putih) dan jarak (kuning) disapu masuk dari kiri.
- Tag mengikut tangan, tetapi diletakkan di ruang langit di atas lengan, tidak menutup muka atau tangan. Kemudian ia berehat di ruang negatif. Tag masjid mengecil ke penjuru kiri atas semasa PETRON.

**Kejiranan:**
- **Pilihan:** foto dron DJI (2026-12-10, ~292 m) dijadikan **overlay skrin penuh tersendiri**, dari 78.74 hingga 87.40 s, merangkumi "Dah dikelilingi kejiranan" dan "Depan ni pun dah ada rumah-rumah".
  - Tolakan 100 → 112 % dengan hanyutan kedudukan ke kelompok rumah sedia ada.
  - Skala seragam: tiada regangan, tiada flip.
- **Tidak digabungkan dengan dron 4B3E:** dron itu sudah digunakan untuk lot, jadi menggabungkannya akan berulang dan sesak. Foto ini menunjukkan konteks kejiranan yang lebih luas dengan kualiti tinggi.
- Tipografi "KEJIRANAN" (putih) dan "SEDIA ADA" (kuning) muncul berurutan pada "kejiranan" (79.50 s).

**Titik jualan akhir:**
- Pendedahan kata kunci tambahan sebelum CTA **tidak ditambah**. "Banyak kemudahan" diikuti terus oleh CTA atas kepala, jadi dua tipografi langit berturut-turut akan melemahkan CTA.
- Ringkasan jarak juga akan mengulang maklumat 600 M, 500 M, 1 KM dan 1.5 KM yang baru dipaparkan.

**CTA akhir:**
- "APA TUNGGU LAGI?" (putih) muncul pada "tunggu" (91.00 s); "PM ABE SEKARANG!" (kuning, dominan) muncul pada "PM Abe" (93.30 s).
- Saiz fon sama seperti hook. Kedua-dua baris berpusat pada x=540, dengan dasar y 482 (kepala tertinggi ~521 pada hujung).
- Tolakan presenter 100 → 110 %.
- Sari kata "tunggu apa lagi?" dan "Cepat-cepat PM Abe sekarang!" dibuang supaya tidak berganda.
- Segmen akhir dilanjutkan ke 94.75 s, jadi Aziz menghabiskan ayat dan CTA lengkap ditahan ~1.4 s.

**Tempoh baharu: 73.54 s** (+0.52 s untuk "kejiranan", +0.20 s untuk tahan CTA).

## Q. Render akhir V3.1D (diluluskan)
- **Fail:** `renders/TA-V3.1D-AKHIR-1080x1920-25fps.mp4` (tidak di-commit).
- **Video:** 1080×1920, 25 fps, H.264 (x264 slow, CRF 14, ~24.8 Mbps), BT.709.
- **Audio:** AAC 256 kbps.
- **Tempoh:** 73.54 s.
- **Kenyaringan:** −16.5 LUFS, puncak −0.4 dBFS. Tiada muzik dan tiada SFX.
- **Zon selamat:** 0 pelanggaran.

## R. V3.1E: Reka bunyi sinematik halus

- **Sumber bunyi:** **45 kesan bunyi asal disintesis** dalam `data/v3_sfx.py` (numpy/scipy). Tiada sampel pihak ketiga, jadi tiada isu lesen. Tiada muzik.
- **Penyegerakan:** setiap acara diletakkan pada masa sebenar animasi dalam timeline yang diluluskan, menggunakan masa sumber yang sama seperti `v3_render.py` dan ditukar dengan `s2o()`.

| Bahagian | Kesan |
|---|---|
| Hook | whoosh pendek + hentaman halus (baris 1); whoosh + bass lembut (baris 2) |
| Map-to-Reality | zum tembus; imbasan digital (jalan/lot); surihan sempadan; klik sah lot lengkap; udara semasa jajaran ke dron; zum keluar |
| Pantai | peralihan udara; ambien ombak sangat rendah (11.1–16.6 s) |
| PAKEJ | pendedahan premium (shimmer); hentaman lembut pada BINA RUMAH dan BERSERTA TANAH |
| Keluasan & blueprint | klik titik; pembilang digital 6,081 dan 1,400; bunyi sah; lukisan garis (grid, rumah); whoosh kamera condong; bunyi binaan mekanikal halus; sah DESIGN BOLEH CUSTOM |
| Beku & padang | shutter; whoosh tolak ke kiri (pan stereo kanan → kiri) |
| Gerak isyarat | whoosh berarah mengikut tangan (SEBELAH, masjid, PETRON) + pop UI lembut |
| Jarak | klik + sah 600 M; klik JALAN UTAMA; hentaman lembut + sah 500 M |
| Kejiranan | sapuan sinematik |
| CTA | pop halus APA TUNGGU LAGI?; whoosh naik → hentaman terkawal pada PM ABE SEKARANG! |

**Campuran**
- **Tahap SFX:** setiap acara diukur dan dilaraskan ke sasaran kategori: hentaman ~19 dB, peralihan ~22 dB, UI ~24 dB, tekstur ~25 dB dan ambien ~29 dB di bawah dialog (RMS 400 ms). Keputusan: **19.0–28.5 dB di bawah dialog** (median 23 dB). Trim disimpan dalam `data/v3_sfx_trim.json`.
- **Ducking:** SFX turun sehingga 6 dB apabila dialog aktif (serangan 15 ms, lepas 250 ms).
- **Kawalan frekuensi:** semua hentaman dihadkan dengan lulus-rendah (≤ 900 Hz badan) supaya bass tidak berlebihan; tekstur frekuensi tinggi dihadkan ≤ 7 kHz.
- **Kenyaringan:** loudnorm dua laluan (linear): **−14.0 LUFS, −1.0 dBTP**, LRA 3.3 LU.
- **Audio sahaja:** aliran video 1080×1920 V3.1D disalin tanpa dikod semula (`-c:v copy`) dan audio baharu (AAC 256 kbps) di-remux. Tiada bingkai dirender semula, tiada Whisper, matte atau penjejakan.
- **Fail:**
  - `TA-V3.1E-SFX-1080x1920-25fps.mp4` (sedia sebagai versi akhir);
  - `TA-V3.1E-PRATONTON-SFX-720x1280-25fps.mp4` (pratonton).
