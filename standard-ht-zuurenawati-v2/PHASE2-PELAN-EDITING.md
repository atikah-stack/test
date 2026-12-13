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
> 3. **Hook:** "KALAU KORANG CAT LOVERS," (putih) / "WAJIB TENGOK RUMAH NI!" (kuning), Montserrat ExtraBold, atas-tengah, 0.1–5.0 s.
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

TIMELINE_TABLE

**Pecahan durasi (Ending A):** presenter 21.6 s · perjalanan laju 51.3 s · slow reveal 59.8 s.

**Ending B** menggantikan baris 42 dengan dua baris:
- Courtyard 3.2 s (label);
- crossfade 0.7 s → eksterior (sumber 22.3–26.9 s, 0.75×, push-in 1.00 → 1.06), dengan info, harga dan jenama.

**Teaser kucing (pilihan):** 1.4 s Bilik Kucing (sumber 239.35 s, 0.7×, zoom-out 1.04 → 1.00) di depan presenter. Hook bermula serentak.

## 5. Elemen grafik (sistem reka bentuk)

| Elemen | Fon / warna | Kedudukan | Masa (output) |
|---|---|---|---|
| Hook | Montserrat ExtraBold; baris 1 putih, baris 2 kuning #FFD54A | Atas-tengah, y ≈ 340 | 0.10–5.00 s. Setiap baris naik dari mask dengan blur-in dan jarak huruf mengetat; baris 2 "berdenyut" sekali; keluar dengan fade + angkat |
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

PREVIEW_TABLE

## 11. Zon selamat, cover & QC

QC_SECTION

## 12. Keputusan yang diperlukan sebelum render penuh

1. **Gaya subtitle:** S1 Clean Fade / S2 Word Highlight / S3 Smooth Pop-up.
2. **Muzik:** M1 Werq / M2 Chill Wave / M3 Inspired. Sahkan juga cara kredit CC BY (kapsyen) atau pembelian Standard License.
3. **Ending:** A (Courtyard) atau B (Exterior Bookend).
4. **Teaser kucing 1.4 s** pada pembukaan: ya atau tidak.
5. **Ejaan dialek:** kekal "hok" (seperti disebut) atau tukar kepada "yang".
6. **Logo:** hantar fail logo Mahligai Idaman jika mahu menggantikan wordmark teks.
7. **SFX tambahan** (whoosh halus dan pop label): ya atau tidak.

Selepas kelulusan, langkah seterusnya ialah render penuh kedua-dua versi (dengan muzik dan tanpa muzik) beserta laporan QC.
