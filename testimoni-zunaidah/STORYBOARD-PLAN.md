# Testimoni Suami Pn. Zunaidah — Pakej Kelulusan Pra-Render

**Status:** cadangan sahaja. Video akhir BELUM dirender. Saya tunggu kelulusan anda.
**Format:** 9:16 · 1080×1920 · 30 fps · MP4 H.264 · **anggaran 41.0 s**
**Angle:** Servis after-sales · klien bagi 11/10

---

## 0. Perkara untuk dimaklumkan dahulu

| # | Isu | Status / cadangan |
|---|-----|-------------------|
| 1 | **Raw lama ada caption terbakar.** Raw pertama (copy_374C08B1…mov) ada caption pada gambar. | **Selesai.** Folder Drive kini ada fail baharu **"raw full iv"** (1.01 GB, HEVC 1080×1920, 25 fps, 11:32). Fail ini **bersih, tanpa caption**. Audionya sama 100% dengan raw lama (offset 0.00 s), jadi semua timestamp transkrip kekal sah. Saya guna fail baharu ini. |
| 2 | **Tiada rakaman serah kunci rasmi.** | S3 guna **IMG_7098**: staf menyerahkan papan "Tahniah untuk rumah baru!" dan hamper kepada Pn. Zunaidah. Ia **tidak dilabel** sebagai "serah kunci". Ia hanya visual sokongan semasa klien menyebut "lepas serah kunci". |
| 3 | **Tiada rakaman kerja baiki defect.** | S5 kekal pada **wajah klien** (A-roll). Grafik "Lapor → Tindakan → Selesai ✓" ditanda sebagai ilustrasi. **Tiada** rakaman projek lain digunakan sebagai kerja pembaikan. |
| 4 | **"10 apa 10" vs "10 per 10"** | Setelah dialog dipotong dan ditranskrip semula (Whisper large-v3), audio jelas berbunyi **"Kalau 10 per 10, saya bagi 11"**. Caption guna "10 per 10". |
| 5 | **Raw ada 2 animasi zoom** (wide→close 02:44.8–02:45.1, close→wide 03:11.3–03:11.6) | Tiada titik potong jatuh dalam animasi ini (ada semakan automatik dalam `cuts_plan.py`). Zoom pada 03:11 ditutup overlay S4. |
| 6 | **copy_BE74 (drone) dirakam sisi** | Akan diputar 90° dan di-crop ke 9:16. Ia digunakan untuk kad penutup. |
| 7 | **Zunaidah_Tumpat_Final_New** | Tidak digunakan kerana resolusi rendah (514×914). |
| 8 | **IMG_7115b (tilam)** | Saya label **"Hadiah tilam rumah baharu"**, berdasarkan kempen hadiah tilam Mahligai Idaman. **Sila sahkan** tilam ini memang hadiah kepada Pn. Zunaidah. Jika bukan, label dibuang. |

Semua fail dalam dua folder Drive berjaya diakses. Tiada fail rosak.

---

## 1. Timeline akhir dan potongan dialog

Sumber dialog: `assets/src/new/rawfull.mov`. Masa raw dalam saat (mm:ss.s).

| Babak | Masa video | Potongan raw (dialog yang dikekalkan) | Dialog |
|---|---|---|---|
| **S1 Hook** | 0:00.0–0:03.3 | 178.84–182.10 (02:58.8–03:02.1) | "Kalau 10 per 10, saya bagi 11" |
| **S2** | 0:03.3–0:11.4 | 159.50–160.16 · 160.58–164.76 · 165.22–167.00 · 167.80–169.30 | "Tapi yang surprise elemen dia, yang kita tak jangkalah, di luar jangkaan kita, is after-sales service dia" |
| **S3** | 0:11.4–0:17.9 | 223.35–225.81 · 226.32–230.40 | "Kita tak expect, kita kebiasaannya, biasa developer ni biasa lepas serah kunci, that's it" |
| **S4** | 0:17.9–0:22.5 | 190.80–193.56 · 196.40–198.18 | "Bila kita cakap je, tindakan tu diambil cepat" |
| **S5** | 0:22.5–0:29.2 | 261.32–264.38 · 264.90–268.60 | "Hari ni ada defect, kita ni, bagi tahu je, esok lusa dah sampai dah, dah siap dah" |
| **S6** | 0:29.2–0:31.7 | 270.76–271.10 · 272.20–274.38 | "So, something yang extra lah" |
| **S7** | 0:31.7–0:38.0 | 198.46–201.30 · 202.44–203.10 · 203.50–206.30 | "So, sangat-sangat berpuas hati. Memang… memang puas hati betul" |
| **END** | 0:38.0–0:41.0 | (tiada dialog, muzik sahaja) | Teks penutup + logo |

**Yang dibuang:** jeda panjang, gagap "yang yang", "aa", "after" yang berulang, "lepas tu cepat" (diganti terus dengan "tindakan tu diambil cepat") dan "bagitahu dah okey dah okey benda tu kan".
**Yang tidak diubah:** tiada dialog baharu, tiada suara AI, tiada susunan perkataan dalam ayat yang ditukar.
**Semakan:** audio potongan disambung dan ditranskrip semula. Hasilnya: "Kalau 10 per 10, saya bagi 11… di luar jangkaan kita is after sales service dia. Kita tak expect… lepas serah kunci, that's it. Bila kita cakap je, tindakan tu diambil cepat. Hari ni ada defect… bagi tahu je, besok lusa dah sampai dah, dah siap. So, something yang extra lah. So, sangat-sangat berpuas hati. Memang puas hati betul." Ayat lengkap dan tiada perkataan terputus.

---

## 2. Overlay terpilih dan kedudukannya

| Masa video | Fail | Bahagian klip | Tujuan |
|---|---|---|---|
| 0:03.8–0:06.6 | `copy_94BE.mov` (drone rumah) | 0.3–3.1 s | Tutup potongan dalam S2 |
| 0:09.6–0:11.4 | `IMG_3772.mov` (depan rumah) | 0.4–2.2 s | Latar tipografi "After-sales service" |
| 0:13.6–0:17.9 | `IMG_7098.mov` (papan tahniah + hamper kepada Pn. Zunaidah) | 0.2–4.5 s | Visual "lepas serah kunci" (tidak dilabel sebagai serah kunci) |
| 0:17.9–0:22.5 | `IMG_7194.mov` (staf berbual dengan Pn. Zunaidah di ruang tamu) | 1.0–5.5 s | "Bila kita cakap je": komunikasi staf dan klien; juga menutup zoom 03:11 |
| 0:29.2–0:31.7 | `IMG_7115b.mov` (staf dan Pn. Zunaidah membuka balutan tilam) | 2.3–4.8 s | "Something yang extra" |
| 0:31.7–0:35.4 | `IMG_7124.mov` (foto kumpulan bersama suami) | 2.5–6.2 s | "Sangat-sangat berpuas hati" |
| 0:38.0–0:41.0 | `copy_BE74.mov` (drone, diputar) | 1.0–4.0 s | Kad penutup |

A-roll (klien) dipaparkan pada 0:00–0:03.8, 0:06.6–0:09.6, 0:11.4–0:13.6, 0:22.5–0:29.2 dan 0:35.4–0:38.0.
Setiap jump-cut A-roll ditutup dengan **punch-in selang** (wide 800 px → 700 px crop), seperti projek lepas.
Overlay **tidak digunakan:** IMG_3783, IMG_3787, IMG_7111a/b, IMG_7115a, IMG_8202 (BTS tripod), IMG_8207 dan Zunaidah_Tumpat_Final_New. Semuanya boleh ditukar jika anda mahu.

---

## 3. Tema grafik (ikut contoh rujukan "Kenapa bukan 2 tingkat?")

- **Tajuk / grafik:** Montserrat **Black (900)**, HURUF BESAR, putih + **emas lembut #EEC55B**, bayang lembut kabur, **tanpa kotak**. Langit/latar atas digelapkan sedikit (scrim) supaya tajuk jelas.
- **Caption:** **kotak gelap bucu bulat** (#15161B, 85%, radius 16), Montserrat **Bold** 50 px putih, kata kunci **emas**, sentence case, maksimum 2 baris, pop-up gaya sitcom. Tiada gradient hitam di bawah.
- **Kedudukan caption:** tengah-bawah, y≈1290 (dalam zon selamat: atas 250, bawah 400, kiri 100, kanan 180).
- **Ejaan wajib:** Mahligai Idaman · After-sales service · Defect · Something yang extra. ("Peace of mind" tidak disebut dalam dialog yang dipilih.)
- **Kata kunci emas:** 10 per 10 · 11 · surprise · After-sales service · expect · serah kunci · cepat · defect · siap · something yang extra · berpuas hati · puas hati.

## 4. Motion graphic (minimal)

| Masa | Grafik |
|---|---|
| 0:00–0:03.3 | Tajuk hook 4 baris: **SERVIS AFTER-SALES / MAHLIGAI IDAMAN, / KLIEN BAGI / 10/10** (putih), punch-in perlahan 1.00→1.08 |
| 0:02.3 | Baris rating **10/10 bergolek ke 11/10!** dan bertukar emas + SFX impak lembut |
| 0:09.6–0:11.4 | **AFTER-SALES** (emas) / **SERVICE** (putih) atas rumah |
| 0:20.7–0:22.5 | **TINDAKAN** (putih) / **PANTAS** (emas) |
| 0:23.0–0:29.2 | Jalur kotak gelap **LAPOR → TINDAKAN → SELESAI ✓**, langkah aktif bertukar emas |
| 0:29.4–0:31.7 | Tag kecil kotak gelap **"Hadiah tilam rumah baharu"** (perlu pengesahan) |
| 0:38.0–0:41.0 | **PENYERAHAN KUNCI / BUKAN PENGAKHIRAN / PERKHIDMATAN KAMI.** (baris akhir emas) + logo |

## 5. Muzik dan audio

- **Muzik:** muzik asal baharu yang dijana untuk projek ini (bebas hak cipta). Gaya: piano lembut, string hangat, inspirational corporate, ±80 BPM. Sampel: `bgm-preview.mp3`. Pratonton audio kasar (dialog yang sudah dipotong + muzik): `audio-preview.mp3` (41.3 s).
- **Mix:** muzik pada −24 LUFS di bawah dialog (ducking), naik pada kad penutup. Fade-out 1.5 s.
- **Dialog:** denoise ringan (afftdn), high-pass 80 Hz, crossfade 12 ms pada setiap potongan, loudness akhir −14 LUFS.
- **SFX:** satu impak lembut pada 11/10, satu whoosh halus masuk tipografi After-sales.

## 6. Gred warna

Natural dan hangat (+4% merah, −5% biru, kontras ringan). Overlay dipadankan dengan A-roll.

## 7. Semakan sebelum render

- Tiada black frame, flash frame atau frame beku. Diff piksel diperiksa di setiap sempadan potongan dan overlay; blackdetect dijalankan.
- Caption kekal dalam zon selamat dan tidak bertindih dengan grafik.
- Audio: tiada klik di titik potong; loudness −14 LUFS.

**Storyboard:** `storyboard/storyboard.jpg` (v2: 17 bingkai sebenar, tema grafik ikut contoh rujukan).
