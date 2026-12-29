# PN SHARIFAH — REVISI 03: SUNTINGAN KREATIF DIPACU MUZIK

**Status:** pratonton gerakan penuh, untuk semakan sahaja. Master akhir belum dirender dan menunggu kelulusan.
**Fail utama:** `PREVIEW_REV03_PN_SHARIFAH_40s.mp4` (40.000 s, 1080×1920, 30 fps CFR, Rec.709, H.264 crf14 + AAC 48 kHz stereo 256 k)
**Asas:** Rev02 (`rev02_creative/` kekal tidak diubah sebagai sandaran). Footage asal tidak disentuh.

---

## 1. Analisis muzik (fail Google Drive yang dibekalkan)

| Perkara | Hasil (diukur, bukan diandaikan) |
|---|---|
| Fail | 64.5 s, AAC 44.1 kHz (dinaikkan ke 48 kHz untuk adunan) |
| Tempo | **120.0 BPM**, sisihan selang ketukan 16 ms (tempo stabil, band rakaman sebenar) |
| Grid | ketukan = 0.32 + 0.5k s; garis bar = 0.32 + 2k s |
| Bunyi TikTok | bermula di **60.50 s** (lagu terpotong ~60.47). Dibuang sepenuhnya; tiada bunyi notifikasi dalam pratonton |
| Kelantangan rujukan | −14.5 LUFS, puncak 0.0 dBFS |

**Struktur lagu (masa sumber):**

| Sumber (s) | Bahagian | Nota |
|---|---|---|
| 0.20–7.30 | Intro stop-time | stab band + vokal "Maso kecik ambo…" |
| **7.305** | **Band penuh masuk** | pukulan paling kuat dalam intro |
| 8.32–18.3 | Verse 1 | "Nok jadi ore / Nok buleh ko besar" |
| 18.32–20.30 | Turnaround instrumental | pukulan 18.32 / 18.82 / 19.32 / 19.82 + 20.065 / 20.19 |
| 20.3–28.3 | Breakdown stop-time | (dilangkau) |
| 28.3–40.3 | Verse 2 | (dilangkau) |
| **40.30** | **Korus** | "Hooo… hidup ini perjalane" |
| 50.65–51.55 | **Band berhenti** | vokal tahan "ujiey"; band masuk semula 51.565 |
| ~54–60.47 | Outro gitar | aksen 56.315, 57.065, 57.565, 57.815, 58.81, 59.065 |

**Penemuan penting:** tiada *drum fill* snare klasik di 18–20 s. Kawasan itu ialah turnaround instrumental, jadi montaj dipotong pada pukulan sebenar turnaround tersebut, bukan pada fill rekaan.

**Lirik:** dirujuk daripada kapsyen dalam video rujukan. ASR Whisper berhalusinasi (mengulang baris) dan tidak digunakan.

### Pilihan susunan

| | Sumber | Panjang | Korelasi sampul | Lompatan spektrum di sambungan* | Keputusan |
|---|---|---|---|---|---|
| **A (dipilih)** | 0.19–20.30 + 40.30–60.19 | **40.0 s** | **0.903** | **9.97** | Sambungan hampir tidak kedengaran |
| A (masa asal 0.32) | 0.32–20.32 + 40.32–60.32 | 40.0 s | 0.904 | 11.38 | Memotong serangan stab pertama |
| B | 0.19–20.30 + 38.30–60.19 | 42.0 s | 0.078 | 13.45 | Turnaround berulang; sambungan kedengaran. Ditolak |

\*Rujukan: lompatan semula jadi dalam lagu asal ialah 9.08 dan 9.76. Nilai A berada dalam julat bunyi lagu yang tidak dipotong.

**Mengapa A berfungsi:** frasa penutup di 20.00–20.32 dan 40.00–40.32 adalah sama (pukulan di x.065 dan x.19). Sambungan 20.30 → 40.30 jatuh tepat pada akhir frasa yang serupa.

**Butiran sambungan:**
- Penjajaran −0.25 ms.
- Crossfade equal-power 25 ms di TL 20.11.
- De-click 4 ms di permulaan.
- Fade 0.30 s di hujung.
- Pic dan tempo tidak diubah.

**Mikro-pelarasan:** permulaan dimajukan 0.13 s (0.19 berbanding 0.32) supaya stab pertama (0.205) tidak terpotong. Hook kini mula tepat pada bunyi pertama.

**Pemetaan:** TL = sumber − 0.19 (bahagian 1); TL = sumber − 20.19 (bahagian 2).

Peta ketukan penuh: `BEATMAP_REV03.jpg` dan `muzik/peta_ketukan_penuh.json`. Bandingan dengar: `muzik/SUSUNAN_A_40s_DIPILIH.m4a` dan `muzik/SUSUNAN_B_42s_PERBANDINGAN.m4a`.

---

## 2. Penyegerakan semula: suntingan ikut muzik

| TL (s) | Momen muzik | Momen visual |
|---|---|---|
| 0.00 | Stab pertama | Hook terus muncul (tiada hitam, tiada fade-in); baris 1 pop |
| 0.83 | Aksen snare | Baris 2 "SIAP ADA BILIK SOLAT!" pop |
| 3.55–4.00 | Akhir frasa intro | Hook keluar + whoosh speed ramp |
| 4.00–7.10 | Intro stop-time | Drone mendekati rumah; label lokasi dijejak pada pintu |
| **7.10** | **Band penuh masuk (7.305 sumber)** | Potong ke reveal ruang tamu (push 1.05→1) |
| 7.30–8.13 | 2 ketukan | Harga mengira naik, mendarat pada downbeat 8.13 |
| 10.133 / 10.367 / 10.633 | Ketukan + separuh ketukan | Panel kolaj 01 masuk satu demi satu |
| 12.00–12.13 | Akhir bar | Kolaj keluar (topeng) ke ruang tamu skrin penuh |
| 15.633 / 17.133 | Garis bar | Bina tenaga: siling berputar (4173 → 4167, arah putaran sama) |
| 18.133 → 20.133 | Turnaround | Montaj 5 syot (15/15/15/7/8 bingkai, makin laju) |
| **20.133** | **KORUS "Hooo"** | Reveal dapur skrin penuh |
| 24.133 / 24.633 | Ketukan | Kolaj 02: panel atas dari atas, panel bawah dari bawah (slow-mo) |
| 25.633–26.133 | Garis frasa | Panel bawah kembang ke skrin penuh |
| 27.867 | Downbeat | Bilik tidur |
| **30.467–31.367** | **Band berhenti ("ujiey")** | Rain shower slow-mo 0.5× (momen sunyi) |
| **31.367** | **Band masuk semula** | Bilik air luas |
| 33.633 | Outro gitar | Eksterior + kad ringkasan (4 / 4 / 1 BILIK SOLAT) |
| 36.133 | Aksen gitar | Drone top-down |
| 37.367 | Aksen outro | Pull-back penutup (88972FAB terbalik) → loop ke bingkai 0 |

**Prinsip:** tidak semua ketukan dipotong. Syot panjang (ruang tamu 4.5 s, reveal dapur 2.5 s, eksterior 2.5 s) memberi masa membaca overlay. Potongan laju hanya pada turnaround (montaj).

---

## 3. Garis masa terkini (EDL)

| # | TL (s) | Fail sumber | Sumber masuk–keluar (s) | Kelajuan | Transisi / nota |
|---|---|---|---|---|---|
| 01 | 0.000–4.000 | 88972FAB | 4.24–9.00 | 1.20× | Hook – 88972FAB (src 4.24–9.00) |
| 02 | 4.000–7.100 | EB095D05 | 2.50–9.00 | 1.58–2.46× (lengkung 2.5→2.25→1.6) | Pendekatan + lokasi dijejak |
| 03 | 7.100–11.100 | IMG_4165 | 0.30–5.60 | 1.00–2.41× (lengkung 2.4→1.3→1→1) | Reveal ruang tamu (band masuk) + harga |
| C1a | 10.133–12.320 | IMG_4164 | 0.10–1.49 | 0.64× | Kolaj 01 – candelier |
| C1b | 10.367–12.387 | IMG_4169 | 2.20–4.22 | 1.01× | Kolaj 01 – siling kayu + candelier (4169) |
| C1c | 10.633–12.453 | IMG_4163 | 0.40–2.60 | 1.22× | Kolaj 01 – langsir |
| 05 | 11.900–15.633 | IMG_4165 | 5.60–9.40 | 1.03× | Ruang tamu – pan bersambung + KPS |
| 06 | 15.633–17.133 | IMG_4173 | 0.20–1.96 | 1.20× | Bina tenaga – siling kayu berputar |
| 07 | 17.133–18.133 | IMG_4167 | 0.40–2.12 | 1.78× | Bina tenaga – siling (putaran sama arah) |
| M1 | 18.133–18.633 | IMG_4164 | 1.50–1.98 | 1.03× | Montaj – candelier |
| M2 | 18.633–19.133 | IMG_4195 | 1.00–1.60 | 1.29× | Montaj – lampu loket (crop 4K) |
| M3 | 19.133–19.633 | IMG_4193 | 2.00–2.60 | 1.29× | Montaj – kabinet kaca (crop 4K) |
| M4 | 19.633–19.867 | IMG_4190 | 3.00–3.28 | 1.40× | Montaj – kabinet L + tingkap |
| M5 | 19.867–20.133 | IMG_4194 | 7.40–7.72 | 1.37× | Montaj – kaunter sarapan LED |
| 09 | 20.133–22.633 | IMG_4194 | 1.60–6.00 | 0.93–2.27× (lengkung 0.9→2.2→1.6) | KORUS – reveal dapur penuh |
| 10 | 22.633–25.100 | IMG_4189 | 5.00–10.60 | 2.00–2.40× (lengkung 2.4→2.4→2) | Dapur – jalan kering→basah |
| C2a | 24.133–26.133 | IMG_4187 | 0.10–1.20 | 0.56× | Kolaj 02 – lampu loket (slow-mo) |
| C2b | 24.633–27.867 | IMG_4206 | 0.10–2.10 | 0.62× | Kolaj 02 – kaunter sarapan → kembang skrin penuh |
| 11 | 27.867–29.633 | IMG_4221 | 0.00–4.00 | 2.10–2.52× (lengkung 2.4→2) | Bilik tidur 1 – masuk pintu |
| 12 | 29.633–30.467 | IMG_4223 | 0.50–2.30 | 2.25× | Bilik tidur 2 – pan |
| 13 | 30.467–31.367 | IMG_4202 | 0.50–0.95 | 0.52× | Band berhenti – rain shower (slow-mo 0.5×) |
| 14 | 31.367–33.633 | IMG_4198 | 0.20–3.60 | 1.28–1.77× (lengkung 1.8→1.3) | Band masuk semula – bilik air luas |
| 15 | 33.633–36.133 | 84DCBF4A | 0.50–3.46 | 1.20× | Eksterior hadapan + kad ringkasan |
| 16 | 36.133–37.367 | 02CAB7C5 | 0.30–3.18 | 2.40× | Drone top-down |
| 17 | 37.367–40.000 | 88972FAB | 7.40–4.28 (terbalik) | 1.20× | Penutup – 88972FAB terbalik → loop |

- 88972FAB ialah fail yang sama dengan Rev01 (gred Bright Natural, reframe 1.12×).
- C6A86F1B: **KIV**, tidak digunakan di mana-mana.
- **IMG_4210 dibuang.** Statik 1.08 s dan mengulangi bilik air yang sudah ditunjuk; masa itu diberi kepada momen band berhenti.

### Masa grafik gerakan

| Overlay | Tetingkap TL (s) | Nota |
|---|---|---|
| Hook baris 1 / 2 | 0.02 / 0.84 → keluar 3.55–4.00 | Saiz, warna, kedudukan dan bayang dikunci (lint: kotak sama seperti Rev01) |
| Lokasi (dijejak) | 4.60–6.85 | Titik pin pop di 5.12; label diselaraskan ke x ≤ 900 (di luar rel UI kanan) |
| Harga | 7.30–9.95 | Kiraan 0.83 s, mendarat 8.13. **Boleh dibaca ≈1.82 s (Rev02: 1.50 s, +0.32 s)** |
| KPS | 12.60–15.40 | |
| Bilik tidur | 28.00–30.40 | Digit 1→4 pada ketukan |
| Bilik air | 30.60–33.45 | Digit 1→4; "4" mendarat pada pukulan band masuk semula |
| Ringkasan | 33.85–36.05 | Baris berperingkat 0.22 s; **1 BILIK SOLAT** bersinar di +0.9 s (balasan kepada hook) |

---

## 4. Montaj turnaround (pengganti "drum fill")

| Syot | Bingkai | Kandungan | Sebab |
|---|---|---|---|
| M1 4164 | 15 | Candelier | Bersambung dengan tema siling |
| M2 4195 | 15 | Lampu loket (crop) | Peralihan ke dapur |
| M3 4193 | 15 | Kabinet kaca (crop) | Butiran premium |
| M4 4190 | 7 | Kabinet L + tingkap | Makin laju |
| M5 4194 | 8 | Kaunter sarapan LED | Bingkai sebelum reveal syot sama |

Setiap syot sekurang-kurangnya 7 bingkai (0.23 s), jadi tiada kelipan dan setiap syot masih boleh dikenal. M5 dan reveal korus menggunakan klip yang sama (4194), jadi korus terasa seperti "kamera ditarik keluar" dan bukan potongan rawak.

Montaj tiada SFX; pukulan band sudah cukup. Hanya swell terbalik yang lembut ke korus.

---

## 5. Kolaj

### Kolaj 01 (TL 10.13–12.46)
- Atas 4164 candelier (masuk dari kiri), tengah **4169** siling kayu + candelier (masuk dari kanan), bawah 4163 langsir (masuk dari kiri).
- Tepi ke tepi, tiada sempadan, teks atau regangan.
- Keluar berperingkat dengan topeng ke ruang tamu skrin penuh.

### Kolaj 02 (TL 24.13–27.87)
- Atas 4187 lampu loket (dari atas), bawah 4206 kaunter sarapan (dari bawah), kedua-duanya slow-mo.
- Pilihan reka: panel bawah **kembang ke skrin penuh** (25.63–26.13) manakala panel atas keluar ke atas.
- Bingkai sumber yang digunakan dalam montaj tidak diulang.

---

## 6. Gred: pembetulan HDR → SDR (penting, didedahkan)

Semasa menyemak, saya menemui **pepijat dalam skrip mezzanine Rev02 dan proksi Fasa 1**:
- `ffprobe` memulangkan `arib-std-b67,` (ada koma di hujung).
- Akibatnya, semakan HLG gagal dan footage iPhone HLG/BT.2020 dinyahkod terus seolah-olah Rec.709.
- Kesannya: warna sedikit pudar (ketepuan 12.8 berbanding 18.6) dan gamut tidak tepat.

**Pembetulan dalam Rev03:**
- Semua 17 klip iPhone dibina semula dengan rantai yang betul: zscale → linear (npl 203) → primari BT.709 → tonemap hable → BT.709.
- Kecerahan setiap klip **dikalibrasi semula supaya sepadan dengan Rev02 yang telah diluluskan**. Gain dicari supaya median luma sama, termasuk 4169, 4173, 4190 dan 4193; lihat `qc/kalibrasi_gain_hlg.json`.
- Vibrance HLG dikurangkan ke 0.06 kerana warna asal kini betul.
- Putih kekal neutral; warna dinding, kayu siling dan kabinet terpelihara.
- Tiada vignette, HDR palsu, hitam dihancurkan atau kelipan.

**Resolusi (pratonton menggunakan proksi 1080p seperti diminta):**
- Ruang tamu (4163/4164/4165/4167/4169/4172/4173) hanya wujud dalam 1080p.
- Drone ialah 1080×1920.
- Klip dapur dan bilik air 4K (4187, 4193, 4195, 4198, 4202, 4206) **sudah dibina dalam 4K** (`MASTER4K=1`), tetapi disimpan untuk master akhir. Crop montaj M2/M3 (zum 1.5–1.86×) akan lebih tajam dalam master.

---

## 7. Reka bunyi

Dikurangkan **daripada 43 isyarat (Rev02) kepada 22 isyarat**. Muzik memacu; SFX hanya menandakan momen penting.

| TL (s) | Isyarat | dB |
|---|---|---|
| 0.00 | Impak sub pembukaan (di bawah stab pertama) | −13 |
| 3.55 | Whoosh speed ramp | −16 |
| 5.10 | Pin lokasi | −24 |
| 6.55 | Riser pendek eksterior → dalaman (band hit ialah impaknya) | −19 |
| 7.30 / 7.34–8.13 / 8.13 | Klik harga, 8 tik sangat perlahan, klik mendarat | −24 / −36 / −24 |
| 10.10 / 10.33 / 10.60 | Swish panel kolaj 01 | −21 |
| 11.97 | Sapuan keluar kolaj 01 | −22 |
| 13.44 | KPS mendarat | −25 |
| 19.55 | Swell terbalik ke korus | −20 |
| 20.20 | Kilauan reveal dapur | −29 |
| 24.10 / 24.60 | Swish panel kolaj 02 | −21 |
| 25.60 | Whoosh panel kembang | −19 |
| 29.62 / 32.12 | Kiraan bilik tidur / bilik air mendarat | −25 |
| 34.78 | **Chime 1 BILIK SOLAT** | −21 |
| 37.25 / 37.36 | Whoosh pull-back + impak lembut penutup dengan ekor reverb | −18 / −17 |

Semua SFX disintesis sendiri (tiada sampel). Senarai penuh: `qc/sfx_cues_rev03.json`.

---

## 8. Laporan QC teknikal (diukur pada fail pratonton)

| Semakan | Hasil |
|---|---|
| Tempoh | **40.000 s**, 1200 bingkai ✅ |
| Resolusi / fps | 1080×1920, 30/1 CFR ✅ |
| Warna | primari BT.709, TV range ✅ |
| Kelantangan bersepadu | **−14.0 LUFS** ✅ |
| True peak | **−3.8 dBTP** (had ≤ −1) ✅ |
| LRA | 3.2 LU |
| Audio | AAC 48 kHz stereo 256 k; tiada klip; fade 0.30 s di hujung; tiada bunyi TikTok ✅ |
| Bingkai hitam | **0** ✅ |
| Bingkai pendua sebenar (sumber sama dua kali dalam satu lapisan) | **0** ✅. Bingkai 461 (Rev02) tiada lagi |
| Bingkai hampir sama (beza < 0.15) | **0** ✅ |
| Kadens drone | tepat 1 atau 2 bingkai sumber per bingkai output (1.2× / 2.4×), tiada optical flow ✅ |
| Sambungan muzik | lompatan spektrum 9.97 (semula jadi 9.08–9.76); lompatan sampel 0.0033 ✅ |
| Loop | penutup ialah hook terbalik; PSNR sambungan loop 21.4 dB (gerakan berterusan, bukan lompatan) ✅ |
| Overlay | semua dalam zon selamat x 84–900, y ≤ 1324; lint lulus ✅ |
| Konsistensi warna | luma purata 136; dalaman 127–185; drone 100–122 (eksterior sengaja lebih gelap; langit/pokok) ✅ |

**Pembetulan dalam QC:**
- Pada render pertama, semakan log sumber mengesan bingkai berulang pada hook (bingkai 100–119) dan drone eksterior 15 (bingkai selang-seli). Puncanya: kadar bingkai mezzanine drone dibaca sebagai 25 fps secara tidak konsisten, dan pembundaran "banker's rounding" berlaku pada .5.
- Kedua-dua dibetulkan. Hanya bahagian 0–300 dan 900–1200 dirender semula; bahagian tengah diguna semula kerana tiada pendua.
- QC kedua: **0 pendua**.

**Senarai semak 14 pembetulan teknikal:**
1. ✅ Pendua bingkai 461 tiada.
2. ✅ Reframe 1.12× dikekalkan.
3. ✅ 4167 → 4169 dalam kolaj 01.
4. ✅ Harga +0.32 s.
5. ✅ 4210 dibuang.
6. ✅ Ramp lengkung kosinus lancar.
7. ✅ Transisi disemak bingkai demi bingkai.
8. ✅ Jejakan lokasi tanpa hanyut (dipeta semula daripada jejakan Rev02).
9. ✅ Gred kolaj selaras (kalibrasi luma).
10. ✅ Loop selepas muzik.
11. ✅ Tiada bingkai hitam, pendua atau beku.
12. ✅ Tiada regangan; nisbah dikekalkan.
13. ⚠️ 4K tersedia dan dibina, tetapi pratonton menggunakan proksi 1080p. 4K untuk master.
14. ✅ Zon selamat IG/FB/TikTok.

---

## 9. Ulasan pengarah kreatif

### Penambahbaikan berbanding Rev02
- **Suntingan kini benar-benar ikut lagu:**
  - Band masuk = reveal ruang tamu.
  - Turnaround = montaj.
  - Korus "Hooo" = reveal dapur.
  - Band berhenti = rain shower slow-mo.
  - Outro gitar = eksterior + drone.
- **Hook bermula pada bunyi pertama.** Tiada senyap atau hitam; baris 2 pop pada aksen snare.
- **Kisah "bilik solat" ditutup:** hook menjanjikan → kad ringkasan membalas dengan sinar + chime.
- **Warna lebih tepat** selepas pembetulan HLG (kayu siling dan kabinet lebih semula jadi). Kecerahan kekal seperti Rev02.
- **Lebih padat:** 40 s (Rev02 44 s), SFX hampir separuh, tiada bingkai pendua.
- **Kolaj 02 lebih sinematik** dengan panel kembang ke skrin penuh.

### Kelemahan yang masih ada
- **Visual:**
  - Crop montaj M2/M3 sedikit lembut dalam pratonton (proksi 1080p dizum 1.5–1.86×). Akan tajam dalam master 4K.
  - Montaj M1 (4164 candelier) sengaja gelap (luma 82) untuk kontras. Jika terasa terlalu gelap, boleh dinaikkan +10%.
  - Ruang tamu hanya 1080p: zum maksimum terhad (push 1.06).
  - Eksterior drone lebih gelap daripada dalaman (luma ~107 berbanding ~150). Ini semula jadi (langit mendung, pokok), tetapi boleh dicerahkan sedikit.
- **Audio:**
  - Breakdown dan verse 2 lagu dilangkau. Ini wajar untuk 40 s, tetapi lirik bahagian 1 ("Nok buleh ko besar") terus ke korus "Hooo"; peminat lagu mungkin perasan.
  - True peak −3.8 dBTP bermaksud ada ruang ~2.8 dB jika mahu muzik lebih "keras". Tidak perlu untuk −14 LUFS.

### Cadangan pelarasan akhir (pilihan)
1. Master akhir dalam 4K sumber (crop montaj dan kolaj 02 lebih tajam).
2. Pertimbangkan +0.2 s pada kad ringkasan jika 1 BILIK SOLAT perlu lebih lama di skrin.
3. Kulit muka depan: bingkai 1.6 s (hook + rumah) disyorkan.

### Had dan nota lesen muzik
- **Lagu rujukan ialah rakaman band berhak cipta** (dimuat naik di TikTok). Ia digunakan **hanya untuk pratonton dalaman**.
- Untuk diterbitkan:
  - gunakan bunyi yang sama daripada pustaka bunyi platform (TikTok/IG) semasa memuat naik, dengan video dieksport tanpa muzik; atau
  - dapatkan lesen.
- Saya boleh sediakan versi **SFX sahaja (tanpa muzik)** untuk tujuan itu.
- Tiada ruang solat khusus dalam footage. "1 Bilik Solat" hanya dinyatakan pada kad ringkasan, bukan sebagai label bilik.

---

## 10. Kandungan folder

| Fail | Kandungan |
|---|---|
| `PREVIEW_REV03_PN_SHARIFAH_40s.mp4` | Pratonton penuh (muzik + SFX + gred + ramp + transisi + kolaj + overlay) |
| `klip/01–08` | Sedutan: hook, pendekatan + band masuk, kolaj 01, bina tenaga + montaj + korus, kolaj 02, bilik + stop + bilik air, ringkasan + penutup, sambungan loop |
| `CONTACT_SHEET_REV03.jpg` | 20 bingkai wakil |
| `BEATMAP_REV03.jpg` | Peta ketukan, bahagian lagu dan titik suntingan |
| `muzik/` | Susunan A dan B (dengar), metrik sambungan, peta ketukan penuh |
| `qc/` | QC JSON, senarai SFX, kalibrasi gain HLG |
| `tools/` | Enjin Rev03 (timeline, render, gred, mezzanine, adunan, SFX, overlay, analisis ketukan) |
