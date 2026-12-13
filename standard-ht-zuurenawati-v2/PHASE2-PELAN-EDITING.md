# PHASE 2 — Pelan Editing & Motion Preview (V2)

**Projek:** Standard House Tour with Presenter V2
**Jenama:** Mahligai Idaman · **Klien:** Pn. Zureenawati · **Lokasi:** Kok Lanas, Kelantan
**Rumah:** Banglo Setingkat · 2,928 KPS · 4 bilik tidur (1 khas kucing) · 4 bilik air · 1 mini office · 1 bilik solat · harga asas bermula RM483,120
**Teknik:** Smooth Speed Ramp — Fast Movement, Slow Reveal (bersama Premium Architectural Flow dan personaliti presenter)
**Tarikh:** 13 Disember 2026
**Status:** Pelan dan **motion preview sahaja**. Tiada render penuh dan tiada eksport akhir. Fail sumber tidak diubah.

> **Ringkasan untuk keputusan pantas**
> 1. **Master baharu** (tanpa subtitle CapCut) telah dianalisis semula. Ia ialah **take yang sama, frame demi frame**, seperti fail V2 lama. Bezanya hanya pada kawasan subtitle yang kini bersih. Audio pula **sama secara bit**: suara presenter ada pada 0–22.1 s, dan selepas itu sifar digital hingga tamat.
> 2. **Dialog asal dikekalkan**, termasuk frasa "2,829 kaki persegi". Satu sahaja yang dibuang: "Haa" pengisi sebelum "4 bilik air" (0.54 s). Keluasan sebenar dipaparkan melalui **animated counter 2,928 KPS** dengan tajuk "Keluasan sebenar rumah" dan nota "Pembetulan keluasan: 2,928 KPS".
> 3. **Hook DILULUSKAN (Susunan A):** 3 baris, iaitu "KALAU KORANG" (SemiBold, putih) / "CAT LOVERS," (ExtraBold, kuning, lebar 108 %) / "WAJIB TENGOK RUMAH NI!" (Bold, putih). Hook berada dalam kawasan langit, x 146–934, 0.1–5.0 s. Cover 4:5 menggunakan center crop; cover 1:1 dianjak ke atas.
> 4. **Kesemua 20 ruang ada label** (nama + ukuran sahaja). Label hanya muncul semasa slow reveal, tidak ketika kamera bergerak laju.
> 5. **Anggaran durasi sebenar** (dikira daripada timeline yang dirender): **2:12.6** (Ending A) atau **2:14.8** (Ending B). Tambah **1.4 s** jika teaser kucing dipakai.
> 6. **Keputusan yang diperlukan daripada anda** ada di bahagian 12.

---

## 1. Analisis teknikal (master baharu)

| Perkara | Hasil |
|---|---|
| Fail | `copy_FA002C5A-3502-435F-85F9-F721EEA6CEDD.mov`, 602.6 MB (Google Drive, fail tunggal) |
| Video | HEVC Main, **1080 × 1920 (9:16)**, **59.94 fps** hampir CFR, 16,355 frame, **4:32.996** |
| Audio | AAC 10.5 kbps, kiri = kanan (mono) |
| Asal-usul | Eksport semula CapCut (`te_is_reencode=1`), sama seperti fail lama |
| Subtitle terbakar | **Tiada.** Kawasan subtitle lama (y 1430–1560) telah disemak setiap frame. Satu-satunya "teks putih" yang dikesan ialah tepi bumbung porch pada 23.05–23.3 s, iaitu objek sebenar |
| Perbandingan dengan fail lama | Frame demi frame sama (selain kawasan subtitle). Beza purata hanya 0.04–0.2 (hingar encode). **Semua masa transkrip dan masa 20 ruang daripada Phase 1 kekal tepat** |
| Audio | **Sama secara bit dengan fail lama:** suara 0–22.1 s, kemudian sifar digital hingga tamat. Bahagian tour tiada bunyi asal, jadi **muzik latar wajib** |
| Ketepatan seek | Disahkan frame-tepat. 9 titik ujian dibandingkan dengan decode berurutan; frame terbaik sentiasa frame yang diminta |

**Rantaian pemprosesan (sama untuk preview dan render akhir):**
- Output **1080 × 1920, 30 fps**, H.264 High, BT.709.
- Retime menggunakan **frame asal 60 fps sahaja**: tiada frame palsu dan tiada interpolasi AI.
- Pada kelajuan ≥ 3×, beberapa frame asal dipadankan (shutter 180°). Hasilnya motion blur semula jadi yang ringan, tanpa stutter.
- Peralihan kelajuan menggunakan lengkung *smoothstep* (0.5 s setiap ramp), jadi tiada lonjakan mendadak.

## 2. Transkrip & timestamp (masa sumber)

Perkataan pada 1.5–2.2 s ditulis **"bela kucing"**, mengikut arahan anda.

| Masa (s) | Dialog | Dalam edit |
|---|---|---|
| 0.00–2.68 | Haa, hok mana-mana hok **bela kucing**, | Kekal |
| 2.70–4.84 | minat kucing ataupun **kucing lovers** tu, | Kekal |
| 4.98–6.30 | patut tengok video ni. | Kekal |
| 6.38–7.52 | Sebab apa saya patut tengok? | Kekal |
| 7.54–8.70 | Sebab rumah belakang saya ni | Kekal |
| 8.70–12.04 | berkeluasan 2,829 kaki persegi. ("2,829" pada 9.40–11.02) | **Kekal** (subtitle tidak diserlahkan; counter 2,928 yang dominan) |
| 12.14–15.56 | Ada **4 bilik**, termasuk 1 bilik khas untuk **bilik kucing** lah. | Kekal |
| 15.70–16.24 | "Haa" + jeda | **Dibuang** (senyap di kedua-dua hujung, −47 hingga −58 dB; potongan tidak kedengaran) |
| 16.28–19.68 | **4 bilik air, 1 mini office** dan juga **1 surau**. | Kekal |
| 19.78–21.18 | Nak tengok bahagian dalam macam mana? | Kekal |
| 21.30–22.10 | Jom ikut saya! | Kekal |

- Bahagian presenter dimainkan pada 1.0× dan berdurasi 21.58 s.
- Potongan "Haa" disembunyikan dengan pertukaran framing: shot 1 pada 1.00×, shot 2 dizum ke 1.06×. Jadi potongan kelihatan seperti punch-in yang disengajakan, bukan jump cut.
- Tiada suara AI dan tiada perubahan pada kelajuan suara.
- Ejaan dialek "hok" dikekalkan dalam subtitle kerana itu yang disebut. Boleh ditukar kepada "yang" jika anda mahu (lihat bahagian 12).

## 3. Pemetaan 20 ruang (urutan diluluskan, masa disahkan pada master baharu)

| # | Ruang | Ukuran | Masa sumber | Slow reveal (sumber) | Kelajuan reveal |
|---|---|---|---|---|---|
| 1 | Porch | 20’ × 20’ | 23.0–29.5 | 24.60–26.68 | 0.80× |
| 2 | Ruang Tamu | 17’ × 16’ | 40.0–48.5 | 41.80–44.05 | 0.75× |
| 3 | Ruang Solat | 14’ × 8’ | 55.0–60.5 | 55.60–57.68 | 0.80× |
| 4 | Bilik Air 3 | 8’ × 5’ | 62.0–70.5 | 66.80–68.72 | 0.80× |
| 5 | Ruang Keluarga | 12’ × 14’ | 76.5–82.5 | 78.80–80.88 | 0.80× |
| 6 | Ruang Makan | 12’ × 21’ | 83.0–89.5 | 84.40–86.50 | 0.75× |
| 7 | Dapur Kering | 12’ × 14’ | 90.0–95.5 | 91.40–93.48 | 0.80× |
| 8 | Dapur Basah | 9’ × 8’ | 96.0–99.6 | 96.20–98.24 | 0.85× |
| 9 | Ruang Dobi | 5’ × 8’ | 100.0–103.5 | 100.90–103.10 | 1.00× (presenter beraksi) |
| 10 | Pantry | 7’ × 7’ | 108.0–114.5 | 110.20–112.36 | 0.90× |
| 11 | Bilik Tidur 3 | 14’ × 12’ | 124.0–131.0 | 126.00–128.08 | 0.80× |
| 12 | Bilik Tidur 2 | 14’ × 12’ | 135.5–145.5 | 140.80–142.88 | 0.80× |
| 13 | Bilik Air 2 | 7’ × 5’ | 146.0–150.5 | 147.60–149.64 | 0.85× |
| 14 | Bilik Tidur Utama | 16’ × 15’ | 163.5–169.5 | 164.90–167.00 | 0.75× |
| 15 | Walk-in Closet | 12’ × 8’ | 170.0–175.5 | 170.60–172.64 | 0.85× |
| 16 | Bilik Air 1 | 12’ × 7’ | 176.0–199.5 | 182.00–184.10 | 0.70× |
| 17 | Mini Office | 10’ × 10’ | 213.0–219.5 | 215.60–218.60 | 1.00× (presenter menari) |
| 18 | **Bilik Tidur 4 (Bilik Kucing)** | 12’ × 11’ | 237.5–244.5 | 238.80–241.80 | **0.60×** (5.0 s, paling perlahan) |
| 19 | Tandas 4 | 5’ × 5’ | 245.0–259.5 | 253.60–255.64 | 0.85× |
| 20 | Courtyard | 12’ × 5’ | 263.5–272.6 | 265.80–272.20 | 0.80× (presenter melambai) |

Titik whip / pusingan laju yang dilalui pada kelajuan tinggi (tidak dijadikan reveal): 48–50, 60–61.8, 71, 83, 99–100, 103, 113–115, 129–131, 199.5–203.6 (dinding kabur), 213, 219–220 s. Footage selepas 272.6 s tidak digunakan.

## 4. Timeline editing & pemetaan speed ramp (Ending A)

Kelajuan perjalanan: **3–5×** secara biasa, sehingga **6×** untuk laluan panjang atau berulang (koridor, hall). Setiap ramp memecut dan memperlahan secara licin dalam 0.5 s.

| # | Output | Tempoh | Sumber (E) | Kelajuan | Bahagian |
|---|---|---|---|---|---|
| 1 | 0:00.00–0:15.70 | 15.70 s | 0.00–15.70 | 1.00× | Presenter 1 |
| 2 | 0:15.70–0:21.58 | 5.88 s | 16.24–22.12 | 1.00× | Presenter 2 |
| 3 | 0:21.58–0:23.10 | 1.52 s | 22.12–24.60 | 1.00× → 2.00× → 0.80× | Laluan → PORCH |
| 4 | 0:23.10–0:25.70 | 2.60 s | 24.60–26.68 | 0.80× | REVEAL 1. PORCH |
| 5 | 0:25.70–0:29.88 | 4.18 s | 26.68–41.80 | 0.80× → 4.00× → 0.75× | Laluan → RUANG TAMU |
| 6 | 0:29.88–0:32.88 | 3.00 s | 41.80–44.05 | 0.75× | REVEAL 2. RUANG TAMU |
| 7 | 0:32.88–0:35.86 | 2.98 s | 44.05–55.60 | 0.75× → 4.50× → 0.80× | Laluan → RUANG SOLAT |
| 8 | 0:35.86–0:38.46 | 2.60 s | 55.60–57.68 | 0.80× | REVEAL 3. RUANG SOLAT |
| 9 | 0:38.46–0:40.90 | 2.44 s | 57.68–66.80 | 0.80× → 4.50× → 0.80× | Laluan → BILIK AIR 3 |
| 10 | 0:40.90–0:43.30 | 2.40 s | 66.80–68.72 | 0.80× | REVEAL 4. BILIK AIR 3 |
| 11 | 0:43.30–0:45.73 | 2.44 s | 68.72–78.80 | 0.80× → 5.00× → 0.80× | Laluan → RUANG KELUARGA |
| 12 | 0:45.73–0:48.33 | 2.60 s | 78.80–80.88 | 0.80× | REVEAL 5. RUANG KELUARGA |
| 13 | 0:48.33–0:49.88 | 1.54 s | 80.88–84.40 | 0.80× → 3.00× → 0.75× | Laluan → RUANG MAKAN |
| 14 | 0:49.88–0:52.68 | 2.80 s | 84.40–86.50 | 0.75× | REVEAL 6. RUANG MAKAN |
| 15 | 0:52.68–0:54.47 | 1.79 s | 86.50–91.40 | 0.75× → 3.50× → 0.80× | Laluan → DAPUR KERING |
| 16 | 0:54.47–0:57.07 | 2.60 s | 91.40–93.48 | 0.80× | REVEAL 7. DAPUR KERING |
| 17 | 0:57.07–0:58.34 | 1.27 s | 93.48–96.20 | 0.80× → 3.00× → 0.85× | Laluan → DAPUR BASAH |
| 18 | 0:58.34–1:00.74 | 2.40 s | 96.20–98.24 | 0.85× | REVEAL 8. DAPUR BASAH |
| 19 | 1:00.74–1:02.11 | 1.38 s | 98.24–100.90 | 0.85× → 2.50× → 1.00× | Laluan → RUANG DOBI |
| 20 | 1:02.11–1:04.31 | 2.20 s | 100.90–103.10 | 1.00× | REVEAL 9. RUANG DOBI |
| 21 | 1:04.31–1:06.47 | 2.16 s | 103.10–110.20 | 1.00× → 4.00× → 0.90× | Laluan → PANTRY |
| 22 | 1:06.47–1:08.87 | 2.40 s | 110.20–112.36 | 0.90× | REVEAL 10. PANTRY |
| 23 | 1:08.87–1:11.57 | 2.70 s | 112.36–126.00 | 0.90× → 6.00× → 0.80× | Laluan → BILIK TIDUR 3 |
| 24 | 1:11.57–1:14.17 | 2.60 s | 126.00–128.08 | 0.80× | REVEAL 11. BILIK TIDUR 3 |
| 25 | 1:14.17–1:17.14 | 2.96 s | 128.08–140.80 | 0.80× → 5.00× → 0.80× | Laluan → BILIK TIDUR 2 |
| 26 | 1:17.14–1:19.74 | 2.60 s | 140.80–142.88 | 0.80× | REVEAL 12. BILIK TIDUR 2 |
| 27 | 1:19.74–1:21.67 | 1.94 s | 142.88–147.60 | 0.80× → 3.00× → 0.85× | Laluan → BILIK AIR 2 |
| 28 | 1:21.67–1:24.07 | 2.40 s | 147.60–149.64 | 0.85× | REVEAL 13. BILIK AIR 2 |
| 29 | 1:24.07–1:27.05 | 2.98 s | 149.64–164.90 | 0.85× → 6.00× → 0.75× | Laluan → BILIK TIDUR UTAMA |
| 30 | 1:27.05–1:29.85 | 2.80 s | 164.90–167.00 | 0.75× | REVEAL 14. BILIK TIDUR UTAMA |
| 31 | 1:29.85–1:31.42 | 1.57 s | 167.00–170.60 | 0.75× → 3.00× → 0.85× | Laluan → WALK-IN CLOSET |
| 32 | 1:31.42–1:33.82 | 2.40 s | 170.60–172.64 | 0.85× | REVEAL 15. WALK-IN CLOSET |
| 33 | 1:33.82–1:36.31 | 2.49 s | 172.64–182.00 | 0.85× → 4.50× → 0.70× | Laluan → BILIK AIR 1 |
| 34 | 1:36.31–1:39.31 | 3.00 s | 182.00–184.10 | 0.70× | REVEAL 16. BILIK AIR 1 |
| 35 | 1:39.31–1:44.99 | 5.68 s | 184.10–215.60 | 0.70× → 6.00× → 1.00× | Laluan → MINI OFFICE |
| 36 | 1:44.99–1:47.99 | 3.00 s | 215.60–218.60 | 1.00× | REVEAL 17. MINI OFFICE |
| 37 | 1:47.99–1:51.79 | 3.80 s | 218.60–238.80 | 1.00× → 6.00× → 0.60× | Laluan → BILIK TIDUR 4 |
| 38 | 1:51.79–1:56.79 | 5.00 s | 238.80–241.80 | 0.60× | REVEAL 18. BILIK TIDUR 4 |
| 39 | 1:56.79–1:59.58 | 2.79 s | 241.80–253.60 | 0.60× → 5.00× → 0.85× | Laluan → TANDAS 4 |
| 40 | 1:59.58–2:01.98 | 2.40 s | 253.60–255.64 | 0.85× | REVEAL 19. TANDAS 4 |
| 41 | 2:01.98–2:04.64 | 2.67 s | 255.64–265.80 | 0.85× → 4.50× → 0.80× | Laluan → COURTYARD |
| 42 | 2:04.64–2:12.64 | 8.00 s | 265.80–272.20 | 0.80× | REVEAL 20. COURTYARD + Penutup A (lambaian) |

**Pecahan durasi (Ending A):** presenter 21.6 s · perjalanan laju 51.3 s · slow reveal 59.8 s.

**Ending B** menggantikan baris 42 dengan dua baris:
- Courtyard 3.2 s (label);
- crossfade 0.7 s → eksterior (sumber 22.3–26.9 s, 0.75×, push-in 1.00 → 1.06), dengan info, harga dan jenama.

**Teaser kucing (pilihan):** 1.4 s Bilik Kucing (sumber 239.35 s, 0.7×, zoom-out 1.04 → 1.00) di depan presenter. Hook bermula serentak.

## 5. Elemen grafik (sistem reka bentuk)

| Elemen | Fon / warna | Kedudukan | Masa (output) |
|---|---|---|---|
| Hook | 3 baris Montserrat (lihat 5A) | Atas-tengah, x 146–934, y 296–495 | 0.10–5.00 s. Setiap baris muncul berturutan (fade + naik 12 px + scale 90 → 100 % + blur-in); "CAT LOVERS," berdenyut sekali (3 %); keluar dengan fade + mengecil 2 % |
| Klien | PJS 700 "KEDIAMAN PN. ZUREENAWATI" + garis kuning + ikon pin lokasi + "Kok Lanas, Kelantan" | Atas | 5.20–8.50 s |
| Kaunter keluasan | Tajuk PJS "KELUASAN SEBENAR RUMAH"; nombor Montserrat 700; "KPS" kuning | Atas | 8.75–13.15 s. Kiraan bermula ketika presenter menyebut angka (9.40 s) dan **mendarat pada 2,928** pada 11.0 s |
| Nota pembetulan | ⓘ "Pembetulan keluasan: **2,928 KPS**" (PJS 500, kecil) | Bawah kaunter | 11.30–13.15 s |
| Spesifikasi | Ikon Lucide outline (kuning) + nilai + label PJS | Atas | [4 Bilik Tidur \| 1 Bilik Khas Kucing] 13.25–15.68 · [4 Bilik Air \| 1 Mini Office] 15.72–17.91 · [1 Bilik Solat] 18.01–19.86. Setiap item muncul tepat ketika disebut |
| Subtitle | Plus Jakarta Sans, sentence case, maksimum 2 baris, kata kunci kuning, tiada panel | Bawah-tengah, x 180–900, tepi bawah y 1395 | Ikut audio asal |
| Label ruang | NAMA putih PJS 700 / ukuran kuning PJS 600, garis nipis kuning, bayang lembut | Tengah, y 600 (Porch y 1300) | Mask reveal semasa slow reveal sahaja |
| USP bilik kucing | Cincin kuning terlukis + ikon kucing + "BILIK KHAS **KUCING**" + garis + jejak tapak kaki | Atas, y 300 | Sepanjang reveal 5.0 s; label "BILIK TIDUR 4 / 12’ × 11’" menyusul 1.2 s kemudian |
| Penutup | Info (rumah + KPS, lokasi), "Harga asas bermula **RM483,120**" (Montserrat), wordmark "MAHLIGAI IDAMAN" | Atas | ~5 s terakhir |

- Kaunter 2,928 sentiasa dominan. Subtitle "2,829" pula kekal putih biasa (tidak diserlahkan), jadi dua angka keluasan tidak bersaing.
- Ikon Bilik Solat: Lucide tiada ikon sejadah, jadi ikon tersuai dilukis mengikut grid dan gaya garisan Lucide.
- **Logo:** tiada fail logo dalam folder. Preview menggunakan wordmark teks "MAHLIGAI IDAMAN". Sila hantar fail logo (PNG lutsinar atau SVG) jika mahu logo sebenar.

## 5A. Hook 3 baris — DILULUSKAN (Susunan A)

**Status:** diluluskan oleh klien (Susunan A). Saiz fon, warna, kedudukan dan susunan dikunci. Tiada pembesaran atau regangan tambahan.

| Baris | Teks | Tipografi | Saiz akhir |
|---|---|---|---|
| 1 | KALAU KORANG | Montserrat SemiBold (600), putih | 54 px, lebar 456 px |
| 2 | CAT LOVERS, | Montserrat ExtraBold (800), kuning #FFD54A, lebar mendatar 108 %, jarak huruf +0.02 em | 82 px, lebar 652 px (termasuk denyut 3 %) |
| 3 | WAJIB TENGOK RUMAH NI! | Montserrat Bold (700), putih | 55 px (dikecilkan automatik daripada 58 px supaya tidak melebihi 800 px), lebar 787 px |

- Ketiga-tiga baris diselaraskan di tengah, dengan jarak baris rapat (1.04) dan bayang lembut.
- Hook berada sepenuhnya di kawasan langit, iaitu **y 296–495**. Puncak bumbung dalam shot ini berada pada y ≈ 523–570, jadi hook tidak menutup bumbung.
- **Zon selamat sepanjang animasi (diukur pada setiap frame, 0–5 s, termasuk halo blur):** x 146–934 · y 296–512.
  - Margin kiri dan kanan ≥ 140 px, dengan lebar maksimum 800 px.
  - Kekal di atas bumbung, dan tiada teks terpotong semasa scale-up.
  - Untuk memastikan ini, animasi masuk diperhalus kepada naik 12 px + blur 4 px + scale 90 → 100 %, dan animasi keluar kepada fade + mengecil 2 % (tidak lagi bergerak ke atas).
- **Potongan cover (diluluskan):**

| Format | Potongan | Fail |
|---|---|---|
| 9:16 | Penuh 1080 × 1920 | `P15_cover_9x16.jpg` |
| 4:5 | **Center crop**, y 285–1635 (1080 × 1350) | `P15_cover_4x5_tengah.jpg` |
| 1:1 | **Dianjak ke atas**, y 250–1330 (1080 × 1080). Hook utuh | `P15_cover_1x1_dianjak.jpg` |

Perbandingan: `P15_perbandingan_cover.jpg`. Cover diambil pada 0:02.5 dan memaparkan hook sahaja, tanpa subtitle.

## 5B. B-roll drone di bahagian opening

**Fail:** `copy_61E62782-3227-4298-8829-8249C0AEF32C.mov` (Google Drive, fail tambahan)

| Perkara | Hasil |
|---|---|
| Format | HEVC, **1080 × 1920 (9:16)**, 30 fps (240 frame), **7.97 s**, BT.709 |
| Kandungan | Shot drone **landskap 16:9** (orbit perlahan mengelilingi rumah) yang sudah diletakkan di tengah bingkai 9:16, pada **y 655–1263 (1080 × 608)**. Ruang atas dan bawah diisi salinan kabur klip yang sama (gaya CapCut) |
| Penggunaan | **Fail digunakan seadanya**: tiada stretch, compress, crop atau zum; 1.0×, semua 240 frame. Bahagian kabur atas dan bawah menjadi latar yang bersih untuk kaunter, ikon dan subtitle |
| Audio drone | Tidak digunakan. **Audio asal presenter berterusan** sepanjang overlay |
| Gred | Gred eksterior Natural Architectural yang sama seperti shot presenter |

**Penempatan (output, tanpa teaser):**

| Masa | Visual | Dialog | Grafik |
|---|---|---|---|
| 0:00.0–0:05.0 | Presenter | "Haa, hok mana-mana hok bela kucing … patut tengok video ni." | Hook Susunan A (0.1–5.0) + subtitle |
| 0:05.0–0:07.7 | Presenter | "Sebab apa saya patut tengok? Sebab …" | Kad klien + pin lokasi (5.2–8.5) |
| **0:07.73–0:15.70** | **Drone** (dissolve halus 0.3 s masuk) | "… rumah belakang saya ni berkeluasan 2,829 kaki persegi. Ada 4 bilik, termasuk 1 bilik khas untuk bilik kucing lah." | **Kaunter 2,928 KPS** (8.75–12.70) + nota pembetulan · ikon [4 Bilik Tidur → 1 Bilik Khas Kucing] mengikut dialog (12.76 / 13.84) · subtitle |
| 0:15.70–0:21.58 | Presenter (clean cut di sempadan ayat, framing punch-in) | "4 bilik air, 1 mini office dan juga 1 surau. Nak tengok bahagian dalam macam mana? Jom ikut saya!" | Ikon [4 Bilik Air → 1 Mini Office] → [1 Bilik Solat] · subtitle |
| 0:21.58– | House tour bermula | — | — |

- Drone masuk tepat pada perkataan "rumah belakang saya ni", jadi visual rumah selari dengan dialog. Klip 7.97 s dimainkan penuh dan berakhir tepat di sempadan ayat (0:15.70). Di titik itu juga potongan "Haa" berlaku, jadi potongan dialog tersebut kini tersembunyi di bawah peralihan drone → presenter.
- Presenter kembali sebelum house tour bermula, iaitu ~5.9 s sebelum tour.
- **Durasi keseluruhan tidak berubah**, kerana drone ialah overlay dan bukan sisipan: 2:12.6 (Ending A) / 2:14.8 (Ending B).
- Jika teaser kucing dipakai, keseluruhan opening (termasuk drone) beranjak +1.4 s.
- Nota: jika fail drone asal (landskap 4K, tanpa latar kabur) tersedia, pilihan lain boleh disediakan, contohnya pan menegak penuh skrin. Fail semasa sudah memadai dan tidak dimampatkan.

Fail preview: `P16_opening_drone_dialog_sahaja.mp4` dan `P16_opening_drone_dengan_muzik_sementara_M2.mp4` (0:00–0:24, opening lengkap hingga permulaan tour), serta `P16_opening_drone_zon_selamat.mp4` (bahagian drone dengan garis panduan zon selamat).

## 6. Tiga gaya subtitle (pilih satu)

| Gaya | Ciri | Fail preview |
|---|---|---|
| **S1 Clean Fade** | PJS SemiBold 48 px; seluruh frasa fade-in 0.2 s dengan naik 4 px | `P06_subtitle_gaya_S1.mp4` |
| **S2 Word Highlight** | PJS Bold 47 px; seluruh frasa muncul malap, dan setiap perkataan menjadi terang tepat ketika disebut (masa per perkataan daripada transkrip) | `P06_subtitle_gaya_S2.mp4` |
| **S3 Smooth Pop-up** | PJS Bold 46 px; frasa membesar 94 % → 100 % dengan blur-in lembut | `P06_subtitle_gaya_S3.mp4` |

## 7. Gred warna — Natural Architectural

- Eksterior: lengkung S yang sangat ringan dengan highlight dilindungi, supaya langit biru dan awan kekal semula jadi.
- Interior: midtone dicerahkan sedikit. Cast hangat dinding dineutralkan (R/B 1.05 → ~1.03), dengan ketepuan +3 %.
- Peralihan eksterior ↔ interior dibuat licin di pintu utama dan pintu sisi. Tiada HDR, tiada oversaturation, dan warna kulit kekal asli.

## 8. Pilihan muzik (preview dengan muzik sebenar)

Ketiga-tiga trek ialah karya **Kevin MacLeod (incompetech.com)**, lesen **Creative Commons Attribution 4.0 (CC BY 4.0)**.
- Penggunaan komersial dibenarkan **dengan kredit yang boleh dilihat** (dalam kapsyen post).
- Untuk iklan berbayar atau jika tidak mahu kredit, incompetech menjual Standard License berbayar.

| Pilihan | Trek | Gaya | Penyelarasan dengan video | Fail preview |
|---|---|---|---|---|
| **M1** | "Werq" | Upbeat Lifestyle, 125 BPM | Bahagian break yang lebih lembut berada di bawah dialog. **Drop (93.14 s trek) jatuh tepat ketika house tour bermula** (0:21.6). Trek dipanjangkan 24 bar (46.08 s, sambungan selari rentak, korelasi 0.83) supaya cukup panjang | `P13_muzik_M1_Upbeat_Lifestyle_Werq.mp4` |
| **M2** | "Chill Wave" | Chill House, 100 BPM | Build-up di bawah dialog, kemudian **drop (152.72 s) pada permulaan tour**. Dipanjangkan 16 bar (38.4 s, korelasi 0.98) | `P13_muzik_M2_Chill_House_Chill_Wave.mp4` |
| **M3** | "Inspired" | Modern Architectural, ~117 BPM | Tenaga malar dari awal. Tiada drop dan tiada sambungan | `P13_muzik_M3_Modern_Architectural_Inspired.mp4` |

- Ketiga-tiga preview muzik menggunakan petikan yang sama, iaitu output 0:14–0:44 (akhir dialog → permulaan tour → Porch → Ruang Tamu → Ruang Solat).
- Paras muzik: −22 dB di bawah dialog, naik ke −9 dB pada permulaan tour, dan fade bersama gambar di penghujung.
- Mix dinormalkan kepada **−14 LUFS, true peak −1.5 dBFS** (diukur: −14.1 LUFS / −1.5 dBFS untuk ketiga-tiga pilihan).
- **Tiada SFX tambahan** dalam mana-mana preview, mengikut arahan. Cadangan SFX (whoosh halus pada ramp laju dan pop lembut pada label) hanya akan ditambah jika anda luluskan.
- Preview selain P13 yang melibatkan tour menggunakan M2 sebagai muzik **sementara** sahaja. Ini bukan keputusan akhir.
- Nota: V1 telah menggunakan "Chill Wave". Jika mahu V2 berbeza daripada V1, M1 atau M3 lebih sesuai.

Teks kredit (contoh untuk M1):
> Music: "Werq" Kevin MacLeod (incompetech.com)
> Licensed under Creative Commons: By Attribution 4.0
> http://creativecommons.org/licenses/by/4.0/

## 9. Dua pilihan ending

| Pilihan | Aliran | Fail |
|---|---|---|
| **A — Courtyard** | Slow reveal Courtyard (0.8×) dan presenter melambai. Label Courtyard dipaparkan dahulu, kemudian info, harga RM483,120 dan wordmark Mahligai Idaman muncul berperingkat (gambar dimalapkan 30 %). Fade ke hitam 0.9 s | `P14_penutup_A_courtyard.mp4` |
| **B — Exterior Bookend** | Courtyard (label), kemudian crossfade 0.7 s kembali ke fasad rumah (sama seperti pembukaan) dengan push-in perlahan. Info, harga dan jenama dipaparkan di atas langit. Fade ke hitam | `P14_penutup_B_bookend_eksterior.mp4` |

Kedua-duanya tanpa stretch dan tanpa upscale; hanya punch-in ≤ 6 %.

## 10. Senarai motion preview (folder `preview/`)

Semua preview dirender daripada **pergerakan footage sebenar** dengan enjin yang sama yang akan digunakan untuk render akhir. Ini **petikan**, bukan render penuh.

| # | Deliverable | Fail | Durasi |
|---|---|---|---|
| 1–4 | Analisis teknikal, transkrip, pemetaan ruang, timeline & speed ramp | Dokumen ini (bahagian 1–4) | — |
| 5 | Hook (Susunan A, diluluskan) | `P05_hook_tanpa_teaser.mp4`, `P05_hook_dengan_teaser_kucing.mp4` | 6.0 / 7.4 s |
| 6 | 3 gaya subtitle (seluruh bahagian presenter) | `P06_subtitle_gaya_S1.mp4`, `…S2.mp4`, `…S3.mp4` | 22.1 s setiap satu |
| 7 | Pembetulan keluasan (dialog 2,829 + kaunter 2,928 + nota) | `P07_pembetulan_keluasan.mp4` | 9.5 s |
| 8 | Kaunter animasi (elemen sahaja) | `P08_kaunter_animasi.mp4` | 4.5 s |
| 9 | Ikon spesifikasi sebelah-menyebelah | `P09_ikon_spesifikasi_sebelah_menyebelah.mp4` | 8.1 s |
| 10 | Speed ramp antara ruang (Ruang Tamu → Ruang Keluarga), dengan bacaan masa sumber & kelajuan di bawah zon selamat (untuk semakan sahaja) | `P10_speed_ramp_antara_ruang.mp4` | 19.0 s |
| 11 | Label kesemua 20 ruang (petikan reveal setiap ruang, disambung) | `P11_label_20_ruang.mp4` | 62.1 s |
| 12 | Sorotan bilik kucing (Mini Office → koridor 6× → reveal 0.6× + lencana USP) | `P12_sorotan_bilik_kucing.mp4` | 13.3 s |
| 13 | 3 pilihan muzik (petikan sama) | `P13_muzik_M1_…`, `P13_muzik_M2_…`, `P13_muzik_M3_…` | 30 s setiap satu |
| 14 | 2 ending | `P14_penutup_A_courtyard.mp4`, `P14_penutup_B_bookend_eksterior.mp4` | 13.3 / 15.5 s |
| 15 | Zon selamat (dengan garis panduan 4:5, 1:1 dan margin hook) + cover 9:16 / 4:5 / 1:1 | `P15_zon_selamat.mp4`, `P15_perbandingan_cover.jpg`, `P15_cover_9x16.jpg`, `P15_cover_4x5_tengah.jpg`, `P15_cover_1x1_dianjak.jpg` | 16 s |
| 16 | Anggaran durasi akhir | Ringkasan & bahagian 4 | — |
| + | Opening lengkap dengan B-roll drone (hook A → drone + kaunter + ikon → presenter → tour) | `P16_opening_drone_dialog_sahaja.mp4`, `P16_opening_drone_dengan_muzik_sementara_M2.mp4`, `P16_opening_drone_zon_selamat.mp4` | 24.0 / 24.0 / 8.8 s |

Preview P07 dan P09 dibuat sebelum drone ditambah; **P16 menunjukkan opening yang terkini**. Preview P06 (S1–S3) dan P07 menggunakan audio dialog sahaja (tiada muzik), supaya penyelarasan subtitle dengan suara mudah disemak.

## 11. Zon selamat, cover & QC

- **Zon selamat:** setiap elemen diperiksa secara automatik (lint) pada setiap render.
  - Hasil: **tiada pelanggaran**. Semua elemen berada dalam x 90–990, y 288–1536, dan subtitle dalam x 180–900 (tepi bawah ≤ y 1395, maksimum 2 baris).
  - Hook berada dalam x 140–940 dengan lebar maksimum 800 px.
- **Cover:** cover diambil pada 0:02.5, hook sahaja tanpa subtitle. Format 9:16, 4:5 (center crop) dan 1:1 (dianjak ke atas) disediakan (lihat 5A).
- **Speed ramp** (log setiap frame, P10):
  - kelajuan maksimum 5.0× dalam petikan (6.0× pada laluan panjang);
  - perubahan kelajuan paling besar 0.42× setiap frame, iaitu licin dan tanpa lonjakan;
  - masa sumber sentiasa bergerak ke hadapan (tiada frame berulang atau undur).
- **Kebolehbacaan label:** semua 20 label disemak pada saiz penuh, termasuk di atas dinding jubin cerah (Bilik Air 3, Dapur Basah). Teks putih dan kuning kekal jelas dengan bayang lembut dan scrim halus.
- **Audio:** mix −14.1 LUFS, true peak −1.5 dBFS, sama untuk M1, M2 dan M3. Dialog −14.5 LUFS di bahagian presenter, dan muzik tidak menenggelamkan suara.

## 12. Keputusan yang diperlukan sebelum render penuh

1. **Gaya subtitle:** S1 Clean Fade / S2 Word Highlight / S3 Smooth Pop-up.
2. **Muzik:** M1 Werq / M2 Chill Wave / M3 Inspired. Sahkan juga cara kredit CC BY (kapsyen) atau pembelian Standard License.
3. **Ending:** A (Courtyard) atau B (Exterior Bookend).
4. **Teaser kucing 1.4 s** pada pembukaan: ya atau tidak.
5. **Ejaan dialek:** kekal "hok" (seperti disebut) atau tukar kepada "yang".
6. **Logo:** hantar fail logo Mahligai Idaman jika mahu menggantikan wordmark teks.
7. **SFX tambahan** (whoosh halus dan pop label): ya atau tidak.

Selepas kelulusan, langkah seterusnya ialah render penuh kedua-dua versi (dengan muzik dan tanpa muzik) beserta laporan QC.
