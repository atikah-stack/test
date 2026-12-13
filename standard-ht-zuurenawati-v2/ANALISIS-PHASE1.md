# PHASE 1 — Analisis Footage & Creative Direction

**Projek:** Standard House Tour with Presenter V2
**Jenama:** Mahligai Idaman · **Klien:** Pn. Zureenawati · **Lokasi:** Kok Lanas, Kelantan
**Rumah:** Banglo Setingkat · 2,928 KPS · 4 bilik tidur · 4 bilik air · 1 mini office · 1 bilik solat · harga asas bermula RM483,120
**Tarikh analisis:** 13 Disember 2026
**Status:** Analisis sahaja. Tiada editing, render atau perubahan pada fail sumber.

> **Ringkasan untuk keputusan pantas**
> 1. Folder Google Drive mengandungi **satu fail sahaja** (`v2`, 4:33). Tiada footage tambahan atau B-roll berasingan.
> 2. Fail ini ialah **eksport CapCut**, bukan rakaman asal kamera. Ia sudah ada **subtitle CapCut yang terbakar dalam video** (0.4–22.05 s), dan **audio dimatikan sepenuhnya** dari 22.6 s hingga tamat.
> 3. Presenter memang menyebut **"dua ribu lapan ratus dua puluh sembilan" (2,829)**. Cadangan: potong frasa keluasan dan paparkan **2,928 KPS** secara visual. Suara tidak dipalsukan.
> 4. Rakaman adalah **satu take berterusan, 60 fps, gimbal stabil**, tanpa potongan dan tanpa speed ramp sedia ada. Ini sangat sesuai untuk speed ramp dan slow reveal yang licin.
> 5. Kesemua **20 ruang dikenal pasti**: 13 keyakinan tinggi, 7 sederhana. **Tiada shot ending khas**; footage tamat di Courtyard dengan presenter melambai.
> 6. **Cadangan utama: Konsep C, "Cat Lovers Curiosity Tour".** Satu take yang laju, dengan teaser bilik kucing pada saat pertama dan payoff bilik kucing sebagai klimaks. Anggaran durasi 1:50–2:00.

Fail rujukan (folder `analisis/`):

| Fail | Isi |
|---|---|
| `V2_peta_20_ruang.jpg` | Bingkai reveal terbaik untuk 20 ruang + ending, dengan masa sumber dan tahap keyakinan |
| `V2_isu_kapsyen_terbakar.jpg` | Bukti subtitle CapCut lama yang terbakar, termasuk "2,829ft²" |
| `V2_rujukan_hook_ending.jpg` | 8 bingkai calon untuk opening, teaser, cover dan ending |
| `transkrip_whisper_A.json`, `transkrip_whisper_B.json` | Transkrip dengan masa setiap perkataan (dua laluan bebas) |
| `pergerakan_kamera_1s.json` | Kelajuan, goyangan, putaran dan ketajaman kamera setiap saat |

---

## 1. Footage inventory & technical report

### 1.1 Inventori

| Perkara | Hasil |
|---|---|
| Fail dalam folder Drive | **1 fail:** `v2` (tiada sambungan nama fail; kandungan sebenar ialah QuickTime .MOV), 602.7 MB |
| Footage tambahan / B-roll | **Tiada.** Semua "B-roll" perlu diambil daripada fail yang sama |
| Nota | Folder ini sama dengan projek V1. Fail V1 tidak lagi berada dalam folder tersebut |

### 1.2 Spesifikasi teknikal (diukur dengan ffprobe dan analisis setiap frame)

| Perkara | Hasil | Implikasi |
|---|---|---|
| Durasi | **4:32.98** (272.98 s) | — |
| Resolusi / nisbah | **1080 × 1920, 9:16**, piksel segi empat | Terus sesuai untuk Reels/TikTok; tiada stretch atau crop diperlukan |
| Codec video | **HEVC (H.265) Main**, yuv420p, BT.709, ~17.6 Mbps | Kualiti baik |
| Frame rate | **59.94 fps**, hampir CFR (16,102 daripada 16,354 jarak frame tepat 16.7 ms; selebihnya jitter cap masa kecil 18.3 ms) | **Kelebihan besar:** slow motion sebenar sehingga 0.5× tanpa frame palsu |
| CFR / VFR | Praktikalnya **CFR**. Tiada frame berganda (hanya 3 frame hampir serupa) | Retime lebih mudah berbanding V1 (V1 ialah VFR 25 fps) |
| Keyframe | Setiap 0.5 s | Ciri eksport CapCut |
| Metadata | `te_is_reencode=1`, `DreaminaMetaInfo`, encoder Lavf | **Disahkan sebagai eksport semula CapCut**, bukan fail asal kamera |
| Audio | AAC-LC, 44.1 kHz, "stereo" (kiri = kanan, sebenarnya mono), **10.5 kbps** | Kualiti suara rendah (lihat 1.4) |

### 1.3 Adakah footage sudah diedit sebelum ini?

| Semakan | Hasil |
|---|---|
| Potongan (cut) | **Tiada.** Tiada lonjakan perbezaan frame di sepanjang 4:33. Ini satu take berterusan |
| Speed ramp sedia ada | **Tiada bukti.** Kelajuan kamera konsisten dengan orang berjalan (150–650 px/s). Tiada frame berganda, tiada frame blending, tiada perubahan cadence |
| Subtitle terbakar | **Ada, 0.40–22.05 s.** Teks putih CapCut di kawasan **y ≈ 1430–1560 px, x ≈ 110–970 px**, di atas seluar presenter. Kandungannya termasuk "berkeluasan **2,829ft²**" |
| Audio dimatikan | **Ya.** Dari 22.6 s hingga tamat, audio bernilai sifar digital (bukan senyap bilik). Bunyi persekitaran asal telah dibuang |
| Gred warna / penapis | Tidak dapat dipastikan. Warna kelihatan semula jadi dan tidak terlebih proses (lihat 1.5) |

> ⚠️ **Isu kritikal: subtitle CapCut lama terbakar dalam video (0.4–22.05 s).** Subtitle baharu tidak boleh diletakkan begitu sahaja kerana dua lapis teks akan bertindih. Pilihan penyelesaian:
>
> | Pilihan | Cara | Kelebihan | Kekurangan |
> |---|---|---|---|
> | **1 (terbaik)** | Dapatkan **rakaman asal sebelum CapCut** (tanpa subtitle, dengan audio asal) | Bersih sepenuhnya; mungkin juga dapat bunyi persekitaran asal dan audio lebih baik | Bergantung pada ketersediaan fail |
> | 2 | Subtitle baharu dalam **panel frosted/gelap** yang menutup kawasan y 1420–1570 (0–22 s sahaja) | Tidak perlu footage baharu; kemas jika direka dengan baik | Panel agak besar; kedudukan subtitle terikat pada kawasan lama |
> | 3 | **B-roll cutaway** dari ruang dalam rumah semasa presenter menyebut bilik (12–20 s) + pilihan 2 untuk baki | Menutup subtitle lama secara semula jadi dan menambah nilai visual | Masih perlu pilihan 2 untuk 0–12 s |
> | 4 | Zum 1.30× berpaksi atas supaya subtitle keluar bingkai | Tiada panel | Imej lebih lembut (upscale 130%), kaki presenter terpotong. **Tidak disyorkan** |
> | 5 | AI inpainting | — | Risiko artifak di atas seluar presenter yang bergerak. **Tidak disyorkan** |
>
> **Cadangan:** cuba dapatkan rakaman asal terlebih dahulu. Jika tiada, gabungkan pilihan 2 dan 3.

### 1.4 Kualiti audio

| Ukuran | Hasil |
|---|---|
| Kandungan | Suara presenter **0.0–21.8 s sahaja**. Selepas 22.6 s: sifar digital hingga tamat |
| Lebar jalur frekuensi | Kuat hingga ~2 kHz; **−25 dB pada 4 kHz**, −38 dB pada 6 kHz. Bunyi agak "tumpul", seperti telefon |
| Puncak / clipping | Puncak −5.6 dBFS, **tiada clipping** |
| Loudness semasa bercakap | ≈ −15 LUFS (momentary); RMS −20 hingga −27 dBFS |
| Hingar latar | Rendah (bunyi angin luar sangat sedikit) |
| Kesimpulan | Suara jelas dan boleh difahami, tetapi kurang "presence" kerana mampatan 10.5 kbps. Frekuensi tinggi yang hilang tidak boleh dipulihkan dengan EQ biasa |

### 1.5 Exposure & white balance (dianalisis setiap saat)

| Bahagian | Purata luma (0–255) | Highlight terpotong | Imbangan putih (R/B pada permukaan neutral) |
|---|---|---|---|
| Eksterior + presenter | 127 | 0.04% | 1.01 (neutral) |
| Porch | 135 | 0.03% | 1.03 |
| Ruang dalaman (purata) | 129–146 | 0.00–0.17% | 1.02–1.07 (sedikit hangat) |
| Courtyard | 131 | 0.11% | 1.01 |

- **Exposure sangat baik dan konsisten.** Tiada highlight terbakar, termasuk langit biru dan tingkap.
- Langit cerah biru dengan awan putih: jauh lebih menarik daripada langit mendung dalam V1.
- Dinding beige bilik tidur sedikit hangat (R/B sehingga 1.07). Ini warna sebenar dinding dan lampu, bukan masalah besar.

### 1.6 Pergerakan kamera, kestabilan & motion blur

- **Gimbal: ya.** Goyangan biasa hanya **0.3–0.8 px/frame**, dan ufuk kekal lurus. Berjalan lancar mengikut presenter (follow shot).
- **Kelajuan:** perlahan semasa presenter bercakap (10–40 px/s). Semasa tour biasanya 150–650 px/s, iaitu kelajuan berjalan biasa.
- **Bahagian goyang / whip pan:**

| Masa (E) | Apa berlaku | Status |
|---|---|---|
| 47.5–50.5 | Pusing laju dari Ruang Tamu ke dinding kosong | Elakkan; boleh jadi **titik transisi whip** |
| 60.0–61.8 | Whip pan paling kuat (27°/s) keluar Ruang Solat | Tidak sesuai ditayang; sesuai sebagai **transisi whip** |
| 70.8–71.6 | Whip ke dinding kosong (blur tinggi) | Potong / transisi |
| 82.8–83.5 | Pusing masuk Ruang Makan | Transisi |
| 99.0–100.4, 102.8–103.6 | Pusing di Dapur Basah / Ruang Dobi | Laju 4–6× |
| 112.5–115.6 | Keluar Pantry (goyang 4–5 px/frame) | Laju atau whip |
| 128.8–130.8 | Keluar Bilik Tidur 3 (goyang 5 px/frame) | Laju atau whip |
| 199.5–203.6 | Keluar Bilik Air 1, dinding kosong, sangat kabur | **Potong** |
| 212.8–213.5, 219.0–220.6 | Masuk / keluar Mini Office | Transisi |
| 272.6–272.98 | Kamera berpusing semasa rakaman tamat | Jangan guna |

- **Motion blur:** muncul hanya pada whip pan di atas. Bahagian reveal setiap ruang tajam.

### 1.7 Bahagian menarik vs kurang sesuai

**Menarik:**
- 0–22 s: presenter bertenaga dengan latar banglo putih dan langit biru (shot hook yang kuat).
- 8.6 s: presenter berpaling dan menunjuk rumah.
- 41–48 s: chandelier dan kipas Ruang Tamu.
- 84–87 s: chandelier kedua dengan lampu dinding.
- 101–102 s: presenter bergaya di pintu belakang.
- 182–185 s: tab mandi dan jubin herringbone hitam.
- 216–218 s: presenter menari di Mini Office.
- 239–241 s: **bilik kucing**, presenter mendepangkan tangan.
- 266–271 s: presenter melambai di dalam Courtyard berjaring (penutup semula jadi).

**Kurang sesuai:**
- Whip pan dan dinding kosong (jadual 1.6).
- Laluan berulang melalui dewan utama: 71–76, 115–123, 151–163 s.
- Koridor sisi 220–226 s.
- Detik terakhir 272.6 s.

### 1.8 Potensi speed ramp

Sangat tinggi. Satu take berterusan + 60 fps + gimbal stabil ialah bahan ideal untuk:
- laluan pantas 3–8×;
- reveal perlahan 0.6–0.8× (slow motion sebenar daripada 60 fps);
- whip pan sedia ada yang boleh digunakan sebagai sambungan transisi yang tidak kelihatan.

---

## 2. Transkrip asal dengan timestamp

Dua laluan Whisper large-v3 (dengan dan tanpa prompt), ditambah semakan segmen berasingan untuk nombor. Masa dalam saat sumber (E).

| Masa (E) | Transkrip asal (loghat Kelantan, verbatim) | Nota |
|---|---|---|
| 0.00–4.84 | "**Haa**, hok mana-mana, hok **[bela?]** kucing, minat kucing ataupun kucing lovers tu," | "Hok" = "yang". Perkataan 1.54–2.22 s kurang jelas: AI mendengar *perok/pegok/pegang*; subtitle CapCut lama menulis "suka bela". **Perlu pengesahan** |
| 4.98–6.30 | "patut tengok video ni." | — |
| 6.38–7.52 | "Sebab apa saya patut tengok?" | Maksud sebenar "kenapa *awak* patut tengok" (tersasul ganti nama) |
| 7.54–8.70 | "Sebab rumah belakang saya ni" | Presenter berpaling menunjuk rumah |
| 8.70–12.04 | "berkeluasan **dua ribu lapan ratus dua puluh sembilan** kaki persegi." | ❌ **Salah sebut: 2,829.** Yang betul ialah 2,928 |
| 12.14–15.56 | "Ada 4 bilik, termasuk 1 bilik khas untuk **bilik** kucing **lah**." | "Bilik … bilik" berulang |
| 15.70–19.68 | "**Haa**, 4 bilik air, 1 mini office dan juga 1 surau." | — |
| 19.78–21.80 | "Nak tengok bahagian dalam macam mana? Jom ikut saya." | Ajakan semula jadi ke tour |
| 22.6–272.98 | *(tiada audio, sifar digital)* | Whisper menghasilkan "Terima kasih kerana menonton!" di sini. Ini halusinasi dan diabaikan |

**Pengesahan keluasan:**
- Segmen 9.2–11.2 s ditranskrip berasingan dengan arahan tulis nombor dalam perkataan.
- Hasilnya *"Keluasan dua ribu lapan ratus dua puluh sembilan"*. Kedua-dua separuh disemak berasingan: "dua ribu lapan ratus" + "dua puluh sembilan".
- **Disahkan presenter menyebut 2,829**, sama seperti transkrip CapCut.

---

## 3. Analisis presenter & dialog

| Aspek | Penilaian |
|---|---|
| Gaya penyampaian | Santai, mesra, seperti bercakap dengan kawan. Loghat Kelantan memberi identiti lokal yang autentik |
| Personaliti & tenaga | Ceria dan bertenaga sederhana-tinggi. Banyak senyum. Di dalam rumah, dia **menari, bergaya dan melambai** (101, 216–218, 239–241, 266–271 s). Sangat sesuai untuk gaya lifestyle dan playful |
| Ekspresi muka | Senyum lebar, mata ke kamera, ekspresi "teruja" pada "kucing lovers" dan "Jom ikut saya" |
| Intonasi | Naik pada soalan ("Sebab apa saya patut tengok?", "…macam mana?"). Penekanan pada nombor. Tempo laju |
| Bahasa badan | Tangan aktif: kira dengan jari (9.8 s), tunjuk rumah dengan berpaling (8.6 s), tangan terbuka. Kadang-kadang tangan digenggam di depan badan (12–19 s, kurang dinamik) |
| Jeda semula jadi | Pendek dan kemas: 4.84–4.98, 6.30–6.38, 12.04–12.14, 15.56–15.70, 19.68–19.78 s. **Tiada awkward gap** |
| Filler words | "Haa" (0.00–0.58, 15.70–16.04) |
| Pengulangan | "bilik khas untuk **bilik** kucing"; "Sebab … Sebab" (7.0, 7.5) |
| Kesilapan isi | Keluasan **2,829** (sepatutnya 2,928); "saya" sepatutnya "awak/korang" (6.9 s) |

**Potensi opening hook daripada dialog:**
1. "Hok mana-mana hok [bela] kucing, minat kucing ataupun **kucing lovers** tu, patut tengok video ni." (0–6.3 s) **← paling kuat.** Ia memanggil terus audiens sasaran
2. "Ada 4 bilik, termasuk **1 bilik khas untuk kucing**." (12.1–15.5 s). Boleh dijadikan jawapan selepas hook visual
3. "Nak tengok bahagian dalam macam mana? **Jom ikut saya.**" (19.8–21.8 s). Sambungan ke tour

---

## 4. Cadangan pembersihan dialog

### 4.1 Penyelesaian salah sebut keluasan (2,829 → 2,928)

| Pilihan | Cara | Penilaian |
|---|---|---|
| **A (disyorkan)** | **Potong 8.70–12.10** ("berkeluasan 2,829 kaki persegi"). Ayat menjadi *"Sebab rumah belakang saya ni **ada 4 bilik**, termasuk 1 bilik khas untuk kucing."* Sambungan dilindungi oleh punch-in 100→110% dan **kaunter animasi "2,928 KPS"** yang muncul tepat pada potongan | Tatabahasa kekal betul dan maksud tidak berubah. Suara tidak dipalsukan. Keluasan betul dipaparkan secara visual. Subtitle lama "2,829ft²" juga hilang bersama potongan ini |
| B | Potong seluruh blok 6.38–12.10 ("Sebab apa saya patut tengok? Sebab rumah … kaki persegi") | Lebih ringkas (−5.7 s), tetapi hilang soalan retorik yang membina rasa ingin tahu |
| C | Kekalkan audio, betulkan pada skrin sahaja | ❌ Penonton dengar 2,829 tetapi nampak 2,928. Mengelirukan |
| D | Mute / tutup nombor dengan SFX | ❌ Kedengaran janggal |
| E | Jana semula suara (AI voice clone) | ❌ Dilarang: memalsukan suara presenter |

**Nota visual untuk pilihan A:** pada 8.6 s presenter sedang berpaling ke rumah, dan pada 12.14 s dia menghadap kamera. Jump cut ini perlu ditutup dengan punch-in + animasi kaunter + whoosh lembut, atau dengan B-roll ringkas rumah.

### 4.2 Perbandingan transkrip

| Asal (21.8 s) | Selepas pembersihan, pilihan A (~17.5 s) |
|---|---|
| Haa, hok mana-mana, hok [bela] kucing, minat kucing ataupun kucing lovers tu, patut tengok video ni. | Haa, hok mana-mana hok [bela] kucing, minat kucing ataupun kucing lovers tu, patut tengok video ni. *(kekal; "Haa" di awal memberi tenaga)* |
| Sebab apa saya patut tengok? | Sebab apa saya patut tengok? *(kekal: soalan retorik)* |
| Sebab rumah belakang saya ni berkeluasan 2,829 kaki persegi. | Sebab rumah belakang saya ni ✂ |
| Ada 4 bilik, termasuk 1 bilik khas untuk bilik kucing lah. | ada 4 bilik, termasuk 1 bilik khas untuk bilik kucing lah. **[Kaunter visual: 2,928 KPS]** |
| Haa, 4 bilik air, 1 mini office dan juga 1 surau. | ✂ 4 bilik air, 1 mini office dan juga 1 surau. *("Haa" kedua dipotong, 15.56–16.04)* |
| Nak tengok bahagian dalam macam mana? Jom ikut saya. | Nak tengok bahagian dalam macam mana? Jom ikut saya. |

**Gaya subtitle:**
- Subtitle mengikut audio, ditulis dalam sentence case dengan ejaan standard yang ringan: "hok" → "yang", "mini office", "surau", "lah" dibuang.
- Subtitle tidak menambah maklumat yang tidak disebut.
- Pemotongan "bilik" berulang dalam audio (14.76–15.12) boleh diuji dalam Phase 2, tetapi berisiko kedengaran terpotong. Lalai: audio dikekalkan; subtitle menulis "1 bilik khas untuk kucing".

---

## 5. Creative direction: tiga konsep

### Konsep A: Premium Architectural Flow (Fast Movement, Slow Reveal)

| Aspek | Huraian |
|---|---|
| Creative direction | Elegan dan tenang. Fokus pada seni bina, cahaya dan ruang. Label ruang minimal, reveal perlahan setiap ruang |
| Visual mood | Bersih, terang, neutral-premium. Langit biru sebagai pembuka mewah |
| Editing rhythm | Laluan 3–5× dengan smoothstep. Setiap ruang ditahan 3–3.5 s pada 0.7×. Transisi whip pada titik sedia ada |
| Kesesuaian presenter | Sederhana. Tenaga ceria dan tarian presenter kurang serasi dengan mood yang terlalu tenang |
| Kesesuaian footage | Tinggi (60 fps, gimbal, cahaya baik) |
| Storytelling | Lemah-sederhana. USP kucing hanya muncul di hujung tanpa pembinaan |
| Retention | Sederhana. Lebih 2 minit dengan muzik sahaja (tiada suara selepas 22 s) berisiko penonton keluar |
| Kelebihan | Kelihatan mewah; konsisten dengan V1 |
| Kekurangan | Panjang; kurang memanfaatkan personaliti presenter dan USP kucing; terasa ulangan V1 |
| Durasi anggaran | **2:15–2:25** |
| Kesukaran | Sederhana-tinggi |

### Konsep B: One-Take Speed Ramp Social Tour

| Aspek | Huraian |
|---|---|
| Creative direction | Tour satu take yang laju dan mengikut beat. "20 ruang dalam 1 minit" |
| Visual mood | Bertenaga, terang dan kontras sedikit tinggi |
| Editing rhythm | Laluan 5–8× mengikut beat (110–125 BPM). Setiap ruang 1.2–1.8 s pada 1×. Label pop ringkas |
| Kesesuaian presenter | Tinggi. Sesuai dengan gaya ceria |
| Kesesuaian footage | Sangat tinggi. Satu take tanpa potongan ialah bahan ideal |
| Storytelling | Sederhana. Lebih kepada "pengalaman" berbanding cerita |
| Retention | Tinggi untuk 60–80 s; sesuai untuk paid ads |
| Kelebihan | Pendek dan mudah dikongsi |
| Kekurangan | Ruang terlalu pantas; maklumat ukuran sukar dibaca; bilik kucing kurang "momen" |
| Durasi anggaran | **1:05–1:20** |
| Kesukaran | Sederhana |

### Konsep C: Cat Lovers Curiosity Tour (Hybrid presenter + one-take) **← DISYORKAN**

| Aspek | Huraian |
|---|---|
| Creative direction | Dibina sepenuhnya di sekeliling ayat presenter sendiri: *"kucing lovers patut tengok video ni"*. Video **dibuka dengan teaser 1 s bilik kucing**, kemudian presenter. Seterusnya tour satu take yang laju, dengan **penanda progres "Bilik Kucing"** kecil dan **payoff slow-mo** apabila sampai ke bilik kucing. Tamat dengan lambaian di Courtyard |
| Visual mood | Lifestyle ceria + seni bina bersih. Warna semula jadi yang terang |
| Editing rhythm | Laluan 4–7× (smoothstep), reveal 2–2.8 s pada 0.75–1×. **Momen presenter** (tarian, pose, lambaian) ditahan pada 1× sebagai pattern interrupt. Bilik kucing ditahan lebih lama (4–5 s, 0.6×) |
| Kesesuaian presenter | **Sangat tinggi.** Memanfaatkan personaliti, loghat dan aksi spontan presenter |
| Kesesuaian footage | Sangat tinggi. Teaser dan payoff diambil daripada fail yang sama, tanpa mengubah susunan tour |
| Storytelling | **Kuat.** Ada janji (hook), rasa ingin tahu (penanda progres), dan payoff (bilik kucing) |
| Retention | **Tinggi.** Ada curiosity gap yang jujur: teaser menunjukkan bilik itu wujud, dan payoff menunaikannya |
| Kelebihan | Berbeza daripada V1; USP menjadi tulang belakang cerita; durasi lebih padat |
| Kekurangan | Lebih banyak elemen grafik perlu diseimbangkan; teaser perlu kemas supaya tidak terasa clickbait |
| Durasi anggaran | **1:50–2:00** (bilik kucing muncul sekitar 1:40) |
| Kesukaran | Tinggi |

### 5.1 Perbandingan ringkas

| Kriteria | A Premium | B Social | **C Cat Lovers** |
|---|---|---|---|
| Hook | ★★★ | ★★★★ | ★★★★★ |
| Retention | ★★★ | ★★★★ | ★★★★★ |
| Nampak premium | ★★★★★ | ★★★ | ★★★★ |
| Maklumat ruang jelas | ★★★★★ | ★★ | ★★★★ |
| Guna personaliti presenter | ★★ | ★★★★ | ★★★★★ |
| USP bilik kucing | ★★ | ★★ | ★★★★★ |
| Sesuai paid ads | ★★ | ★★★★★ | ★★★★ (versi 60 s boleh dipotong) |
| Durasi | 2:15–2:25 | 1:05–1:20 | 1:50–2:00 |

### 5.2 Recommendation utama: Konsep C

Konsep C dipilih berdasarkan bukti daripada footage, bukan kerana V1:

1. **Dialog presenter memang menetapkan sudut "kucing lovers"** pada saat pertama. Video yang menunaikan janji itu akan terasa jujur.
2. **Suara hanya ada 22 s.** Baki tour bergantung pada muzik, grafik dan aksi presenter. Format lebih padat (1:50–2:00) dengan momen presenter sebagai interrupt lebih selamat untuk retention berbanding 2:20.
3. **Footage 60 fps satu take** membolehkan slow-mo sebenar pada payoff bilik kucing dan laluan laju yang licin.
4. **Presenter ekspresif** (tarian dan lambaian) sesuai untuk pendekatan lifestyle-playful.
5. Boleh dipotong menjadi **versi 60 s** (Konsep B) untuk paid ads tanpa penggambaran semula.

---

## 6. Hook proposal (8 + 2 pilihan)

Hook berdasarkan dialog dan visual sebenar. Bukan hook V1.

| # | Sudut | Hook (maks 2 baris) | Visual pembuka |
|---|---|---|---|
| 1 | Cat lovers | **KUCING LOVERS,** / rumah ni ada bilik khas untuk kucing! | Teaser bilik kucing 240 s → presenter 0.6 s |
| 2 | Curiosity | 4 bilik tidur… / **SATU UNTUK KUCING?** | Presenter 0.6 s, kaunter "4" |
| 3 | Engagement | Tag kawan yang / **sayang kucing lebih dari diri sendiri** | Presenter 1.6 s |
| 4 | Curiosity + retention | Bilik kucing ada kat mana? / **Tengok sampai habis** | Teaser 240 s kabur → presenter |
| 5 | Unique feature | Banglo 2,928 KPS / **dengan bilik khas kucing** | Eksterior 0.6 s, langit biru |
| 6 | Lifestyle | Rumah impian untuk keluarga… / **dan kucing kesayangan** | Presenter 0.6 s |
| 7 | Architectural | Banglo setingkat dengan / **courtyard terbuka di tengah rumah** | Courtyard 268 s → eksterior |
| 8 | Dream home | Banglo putih, langit biru, / **20 ruang dalam satu tour** | Eksterior 22.6 s |
| 9 | Storytelling | Hok mana-mana hok bela kucing… / **video ni untuk korang** | Presenter 0.6 s (subtitle = hook) |
| 10 | Kelantan lokal | Banglo Kok Lanas / **yang ada bilik kucing sendiri** | Eksterior + pin lokasi |

**Cadangan utama: Hook #1** (atau #4 untuk paid ads). Ia selari dengan ayat presenter sendiri pada 0–4.8 s, jadi hook teks dan suara saling menguatkan.

| Perkara | Cadangan |
|---|---|
| Opening footage | **Cold open 1.0–1.2 s** bilik kucing (E 239.0–240.2, presenter mendepangkan tangan, 0.8×) → potong ke presenter E 0.0 ("Haa…") |
| Durasi hook | 2.8–3.2 s (berakhir sekitar "kucing lovers tu", 4.6 s) |
| Animasi teks | Mask reveal per baris (naik 24 px, 0.35 s, ease-out). Kata kunci "KUCING LOVERS" dengan warna kuning + skala 1.04 → 1.0 |
| Font | Montserrat ExtraBold 800, 64 px (baris kunci) / 52 px (baris kedua) |
| Warna | Putih #FFFFFF + kata kunci kuning #FFD54A. Bayang lembut 0 3px 14px rgba(0,0,0,.45) |
| Kedudukan | Atas-tengah, **y 330–520**, x 90–990 (di bawah UI atas platform, di atas wajah presenter) |
| Overlay | Tiada kotak penuh. Gradient gelap halus di bahagian atas (0→25%) untuk bacaan di atas langit cerah |
| SFX | Pop lembut pada kata kunci. **Pilihan:** bunyi "meow" pendek dan halus pada teaser (berlesen, dari perpustakaan SFX bebas royalti; perlu kelulusan) |

---

## 7. Subtitle & typography proposal

### 7.1 Penilaian font (untuk presenter V2 yang ceria)

| Font | Karakter | Bacaan pada telefon | Sesuai untuk |
|---|---|---|---|
| **Plus Jakarta Sans** | Moden, mesra, geometri lembut | ★★★★★ | Subtitle, label, kad |
| **Montserrat** | Tegas, geometri, berjenama | ★★★★ | Hook, kaunter, harga |
| Manrope | Teknikal, bersih | ★★★★ | Subtitle sinematik |
| DM Sans | Neutral, padat | ★★★★ | Subtitle klasik |
| Poppins | Bulat dan playful (sangat biasa di TikTok) | ★★★★ | Gaya dinamik, tetapi kurang unik |
| Inter | Sangat neutral, korporat | ★★★★★ | Kurang personaliti |
| Outfit | Bulat moden, playful-premium | ★★★★ | Hook alternatif yang mesra |

**Pasangan disyorkan (maks 2 family):** **Montserrat** (hook, kaunter, harga, tajuk) + **Plus Jakarta Sans** (subtitle, label ruang, kad). Ia konsisten dengan identiti visual V1 untuk jenama, tetapi diberi gaya animasi baharu.
**Alternatif lebih playful:** Outfit + Plus Jakarta Sans.

### 7.2 Tiga gaya subtitle

> Semua gaya: sentence case, maksimum 2 baris, lebar teks maksimum 720 px (x 180–900).
> **Untuk 0–22 s, subtitle mesti menutup subtitle lama (y 1430–1560)** kecuali rakaman asal diperoleh.

| | **S1: Frosted Keyword Pill** (disyorkan) | S2: Cinematic Fade | S3: Dynamic Word Pop |
|---|---|---|---|
| Font | Plus Jakarta Sans SemiBold 600 | Manrope Medium 500 | Plus Jakarta Sans Bold 700 |
| Saiz | 48 px | 46 px | 52 px |
| Warna | Putih; kata kunci #FFD54A | Putih 95% | Putih; perkataan aktif #FFD54A |
| Highlight kata kunci | Bilangan, "kucing", nama ruang | Tiada (sinematik) | Setiap perkataan aktif ikut masa sebenar (word timestamps) |
| Latar / shadow | **Panel frosted** rgba(20,20,20,.55) + blur 12 px, radius 22 px, padding 18/28. **Menutup sepenuhnya subtitle lama** | Bayang lembut 0 2px 10px rgba(0,0,0,.5). Perlu panel gelap 0–22 s | Bayang tebal + outline nipis 2 px. Perlu panel 0–22 s |
| Animasi | Fade + naik 10 px (0.18 s), keluar fade 0.12 s | Fade perlahan 0.3 s per frasa | Pop skala 0.92→1.0 per perkataan (0.12 s) |
| Alignment | Tengah | Tengah | Tengah |
| Kedudukan | Tengah-bawah: **panel y 1420–1570 untuk 0–22 s**; selepas itu teks y 1300–1395 | Tengah-bawah y 1300–1395 | Tengah-bawah y 1300–1395 |
| Kesesuaian | Paling selamat untuk isu subtitle terbakar; kemas dan premium | Elegan tetapi kurang tenaga | Paling bertenaga; risiko berserabut |

### 7.3 Typography elemen lain (Konsep C)

| Elemen | Font / saiz | Gaya |
|---|---|---|
| Hook | Montserrat 800, 64 / 52 px | Putih + kuning, mask reveal |
| Kad identiti klien | Plus Jakarta Sans 700, 48 px "KEDIAMAN PN. ZUREENAWATI" + 600, 30 px "Kok Lanas, Kelantan" + ikon pin | Garisan aksen kuning, mask reveal kiri→kanan |
| Spesifikasi rumah | Plus Jakarta Sans 700, 52 px nombor + 600, 26 px label, ikon 64 px | Side-by-side 2 lajur, pop berturutan |
| Kaunter keluasan | Montserrat 700, 96 px "2,928" + Plus Jakarta Sans 600, 32 px "KPS" | Kira 0 → 2,928 dalam 1.2 s, ease-out, berhenti tepat |
| Label ruang | Plus Jakarta Sans 700, 58 px nama (huruf besar, jarak 0.08em) + 600, 42 px ukuran #FFD54A | Mask reveal, soft shadow. Tiada KPS per ruang |
| Penanda progres "Bilik Kucing" | Plus Jakarta Sans 600, 26 px dalam pil kecil + ikon kucing outline | Atas-kiri y 300 (dalam safe zone), muncul sekali-sekala |
| Ending / harga | Montserrat 700, 84 px "RM483,120" + Plus Jakarta Sans 600, 32 px "Harga asas bermula" | Fade + naik, garisan kuning |

---

## 8. Motion graphics & ikon

Ikon: **Lucide outline** (stroke 2 px, bucu bulat), putih dengan aksen kuning. Tiada emoji dan tiada sticker kartun.

| Grafik | Cadangan | Ikon |
|---|---|---|
| Kad identiti klien | Mask reveal + garisan kuning tumbuh | `map-pin` |
| Penanda lokasi | Pin jatuh lembut (drop 12 px + bounce kecil) di sebelah "Kok Lanas, Kelantan" | `map-pin` |
| Kaunter keluasan | 0 → 2,928, angka monospace (tabular-nums) supaya tidak bergoyang. **Diletakkan pada titik potongan 8.70→12.14** untuk menutup jump cut | `ruler` / `scan` |
| Ikon spesifikasi | Banglo Setingkat, 4 Bilik Tidur, 4 Bilik Air, 1 Mini Office, 1 Bilik Solat: pop berturutan ikut dialog (12.6, 16.0, 17.5, 18.6 s) | `house`, `bed-double`, `bath`, `monitor`, **sejadah custom SVG** |
| Side-by-side spesifikasi | 2 lajur (Bilik Tidur / Bilik Air), kemudian (Mini Office / Bilik Solat) | — |
| USP bilik kucing | Pil "BILIK KHAS KUCING" + ikon `cat` dengan garisan nadi lembut. Muncul pada teaser, semasa "1 bilik khas untuk kucing" (14.3 s), dan pada payoff | `cat` |
| Nama & ukuran ruang | Lihat 7.3. Muncul hanya semasa reveal | — |
| Reveal harga | Pada ending: "Harga asas bermula" → RM483,120 dengan garisan kuning | `tag` (pilihan) |
| Tajuk ending | "Mahligai Idaman" + ringkasan spesifikasi satu baris | — |

**Ikon bilik solat:** Lucide tidak ada ikon sejadah. Cadangan: **custom SVG sejadah dalam perspektif** (garis luar + corak mihrab ringkas), dengan stroke 2 px yang sama. Konsep yang sama berjaya digunakan dalam V1.

---

## 9. Room mapping lengkap 20 ruang + speed ramp

Masa E = saat dalam fail `v2`. Laju "laluan" = kelajuan dari ruang sebelumnya ke reveal ini. Lihat `analisis/V2_peta_20_ruang.jpg` untuk bingkai setiap ruang.

| No | Ruang | Ukuran | Masuk (E) | Keluar (E) | Reveal terbaik | Laluan | Reveal | Durasi label | Kedudukan label | Keyakinan | Sebab |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 1 | Porch | 20’ × 20’ | 23.0 | 29.5 | 25.0–27.5 | 2× (dari presenter) | 0.8× | 2.4 s | Bawah-tengah y≈1300 (bumbung & kipas di atas) | **Tinggi** | Car porch, kipas siling besar, lantai jubin berbingkai. Laluan sisi 30–39.5 s ke pintu utama: 5× |
| 2 | Ruang Tamu | 17’ × 16’ | 40.0 | 48.5 | 42.5–45.0 | 3× | 0.75× | 2.6 s | Bawah-tengah y≈1300 (chandelier di atas) | **Tinggi** | Pintu utama dibuka, chandelier + kipas, siling berlapis |
| 3 | Ruang Solat | 14’ × 8’ | 55.0 | 60.5 | 56.0–58.0 | 5× (dinding kosong 49–51 s laju) | 0.8× | 2.2 s | Atas-tengah y≈600 | **Tinggi** | Pintu gelangsar kaca, lantai kayu, tingkap ke sawah |
| 4 | Bilik Air 3 | 8’ × 5’ | 62.0 | 70.5 | 67.0–69.0 | Whip 60–61.8 s | 0.8× | 2.0 s | Atas-tengah y≈600 | **Tinggi** | Bersebelahan Ruang Solat; rain shower, mozek |
| 5 | Ruang Keluarga | 12’ × 14’ | 76.5 | 82.5 | 79.0–81.5 | Whip 71 s + 5× (dewan 72–76) | 0.8× | 2.4 s | Atas-tengah y≈600 | **Tinggi** | Pintu kaca bergril di belakang; sama seperti yang disahkan klien dalam V1 |
| 6 | Ruang Makan | 12’ × 21’ | 83.0 | 89.5 | 84.5–87.0 | Whip 83 s | 0.75× | 2.6 s | Bawah-tengah y≈1300 (chandelier) | **Tinggi** | Chandelier kedua, lampu wash dinding, bukaan ke dapur |
| 7 | Dapur Kering | 12’ × 14’ | 90.0 | 95.5 | 91.5–93.5 | 3× | 0.8× | 2.4 s | Atas-tengah y≈600 | **Tinggi** | Kabinet putih penuh, ketuhar terbina |
| 8 | Dapur Basah | 9’ × 8’ | 96.0 | 99.6 | 96.3–98.3 | 2.5× | 0.9× | 2.0 s | Atas-tengah y≈600 | **Tinggi** | Hood, kabinet L, singki bawah tingkap |
| 9 | Ruang Dobi | 5’ × 8’ | 100.0 | 103.5 | 101.0–102.8 | Whip 99–100 s | 1× (presenter bergaya) | 1.8 s | Atas-tengah y≈600 | **Sederhana** | Jubin herringbone separuh tinggi dan pintu belakang kunci digital (ciri ruang basah/dobi); tiada mesin basuh |
| 10 | Pantry | 7’ × 7’ | 108.0 | 114.5 | 110.0–112.5 | 4× (laluan 103.6–108) | 0.9× | 2.0 s | Atas-tengah y≈600 | **Sederhana** | Bilik kecil berpintu coklat, kosong; ikut turutan selepas Dobi. Ruang 104–107 s (lantai kelabu) juga mungkin sebahagian kawasan dapur/dobi |
| 11 | Bilik Tidur 3 | 14’ × 12’ | 124.0 | 131.0 | 126.0–128.5 | 6× (dewan + R. Keluarga 115–124) | 0.8× | 2.2 s | Atas-tengah y≈600 | **Sederhana** | Bilik tidur pertama di sayap kiri; ikut turutan senarai |
| 12 | Bilik Tidur 2 | 14’ × 12’ | 135.5 | 145.5 | 141.0–143.0 | Whip 129–131 s + 4× | 0.8× | 2.2 s | Atas-tengah y≈600 | **Sederhana** | Bilik tidur dengan pintu hitam ke en-suite; ikut turutan |
| 13 | Bilik Air 2 | 7’ × 5’ | 146.0 | 150.5 | 147.5–149.5 | 2× | 0.9× | 1.8 s | Atas-tengah y≈600 | **Tinggi** | En-suite Bilik Tidur 2 |
| 14 | Bilik Tidur Utama | 16’ × 15’ | 163.5 | 169.5 | 164.8–167.3 | 6× (dewan 151–163) | 0.75× | 2.6 s | Atas-tengah y≈600 | **Tinggi** | Bilik terbesar, tingkap dua sisi, alkov |
| 15 | Walk-in Closet | 12’ × 8’ | 170.0 | 175.5 | 170.8–172.8 | 2× | 0.9× | 1.8 s | Atas-tengah y≈600 | **Sederhana** | Ruang alkov berlampu dinding antara bilik dan bilik air; tiada almari dipasang |
| 16 | Bilik Air 1 | 12’ × 7’ | 176.0 | 199.5 | 182.0–185.0 | 3× (176–181) | 0.7× | 2.8 s | Atas-tengah y≈600 | **Tinggi** | Tab mandi berdiri, jubin herringbone hitam, shower kaca frosted. 186–194 s (dalam shower, tekstur rendah) dilaju 5× |
| 17 | Mini Office | 10’ × 10’ | 213.0 | 219.5 | 215.5–218.5 | **Potong** 199.5–203.6 (dinding kabur) + 6× (204–213) | 1× (presenter menari) | 2.4 s | Atas-tengah y≈600 | **Sederhana** | Bilik bertingkap besar di koridor sisi; ikut turutan |
| 18 | Bilik Tidur 4 (Bilik Kucing) | 12’ × 11’ | 237.5 | 244.5 | 238.8–242.5 | 6× (koridor + porch + pintu sisi 220–237) | **0.6× payoff** | **4.0 s** + pil USP | Atas-tengah y≈600 | **Sederhana** | Masuk dari pintu sisi porch (sama seperti V1); pintu hitam ke tandas di dalam |
| 19 | Tandas 4 | 5’ × 5’ | 245.0 | 259.5 | 253.5–256.0 | 3× | 0.9× | 1.8 s | Atas-tengah y≈600 | **Tinggi** | Tandas dalam Bilik Kucing; rain shower, mozek |
| 20 | Courtyard | 12’ × 5’ | 263.5 | 272.6 | 266.0–271.0 | 4× (259.5–263.5) | 0.8× | 2.4 s | Bawah-tengah y≈1300 (langit & jaring di atas) | **Tinggi** | Jaring besi, bumbung terbuka, presenter melambai |
| 21 | Ending | — | — | — | — | — | — | — | — | — | Tiada shot ending khas; lihat seksyen 14 |

**Laluan berulang yang dicadang dilajukan 6–8× atau dipotong:** dewan utama 71–76, 115–123 dan 151–163 s; koridor 220–226 s.

### 9.1 Penilaian teknik pacing

| Teknik | Sesuai? | Sebab |
|---|---|---|
| Smooth speed ramp (smoothstep) | ✅ Ya | Gimbal stabil + 60 fps |
| **Fast Movement, Slow Reveal** | ✅ **Teras** | Ada ruang reveal yang jelas setiap bilik |
| Constant speed | ❌ | 4:33 terlalu panjang |
| Speed ramp ikut beat | ✅ Untuk laluan | Muzik 100–120 BPM; ramp dikunci pada downbeat |
| Selective cuts | ✅ Terhad | Hanya untuk dinding kabur (199.5–203.6) dan jump cut dialog |
| **Continuous one-take** | ✅ **Disyorkan** | Footage asal satu take; whip pan sedia ada menjadi sambungan tidak kelihatan |

**Dialog presenter (0–22 s) kekal 1.0×.** Tiada percepatan suara.

---

## 10. Overlay & B-roll mapping

Tiada footage tambahan dalam Drive. Semua overlay diambil daripada fail `v2` sendiri. **Tiada stock footage.**

| Dialog presenter (E) | Overlay dicadang | Sumber (E) | Masa cadangan dalam video (anggaran Konsep C) | Sebab |
|---|---|---|---|---|
| Cold open | Teaser bilik kucing (presenter mendepangkan tangan) | 239.0–240.2 | 0:00–0:01.2 | Janji visual hook #1 |
| "…kucing lovers tu" (3.9–4.8) | Kekal presenter + hook | 0.0–4.8 | 0:01.2–0:06 | Wajah presenter penting untuk kepercayaan |
| "Sebab rumah belakang saya ni" (7.5–8.7) | Presenter berpaling ke rumah (asal) | 7.5–8.7 | ~0:08 | Gerak semula jadi; tiada overlay |
| Titik potongan 8.70→12.14 | Kaunter 2,928 KPS + punch-in | — | ~0:09.5 | Menutup jump cut |
| "Ada 4 bilik" (12.6–13.4) | Cutaway pantas 3 bilik tidur (0.4 s setiap satu) | 127.5 / 142.0 / 166.0 | ~0:10 | Sokong maklumat; tutup subtitle lama |
| "1 bilik khas untuk kucing" (13.8–15.5) | Bilik kucing kabur/separuh + pil "BILIK KHAS KUCING" | 240.5 | ~0:12 | Curiosity: nampak sekilas, penuh nanti |
| "4 bilik air" (16.0–16.8) | 2 cutaway bilik air | 183.5 / 254.5 | ~0:13.5 | Tunjuk kualiti bilik air |
| "1 mini office" (17.0–18.2) | Mini Office (presenter menari) | 217.0 | ~0:14.5 | Visual menarik |
| "1 surau" (18.6–19.7) | Ruang Solat lantai kayu + ikon sejadah | 57.0 | ~0:15.5 | Sokong dialog |
| "Jom ikut saya" (21.3–21.8) | Kembali ke presenter → eksterior → porch | 21.3–23 | ~0:17 | Transisi ke tour |

**Fokus wajib:**
- Eksterior (0–26, 227–230 s).
- Bilik kucing (238–244 s).
- Mini office (213–219 s).
- Ruang solat (55–60 s).
- Butiran seni bina: chandelier 43 dan 85 s, jubin herringbone 183 s, courtyard berjaring 266 s.

---

## 11. Audience retention strategy

**Masalah:** presenter menyebut bilik kucing pada 0:14, tetapi bilik itu muncul pada 87% laluan tour (E 238 s). Dalam Konsep C ia muncul sekitar 1:40.

**Penilaian delayed reveal:** sesuai **jika ada janji yang jelas dan jujur**. Penonton perlu tahu bilik itu memang wujud dan akan ditunjukkan, supaya tidak terasa tertipu.

| Taktik | Pelaksanaan |
|---|---|
| **Teaser** | Cold open 1.2 s bilik kucing sebenar sebelum presenter. Penonton nampak hadiahnya dahulu |
| **Curiosity gap** | Hook #1/#4 + cutaway separuh (kabur ringan) pada "1 bilik khas untuk kucing" |
| **Penanda progres** | Pil kecil dengan ikon outline `cat` (bukan emoji) + "Bilik Kucing ⟶" di atas-kiri. Muncul 2 s pada 0:45 dan 1:20 sebagai peringatan halus. Bukan sepanjang masa |
| **Pacing variation** | Laluan laju 4–7× ↔ reveal 0.75× ↔ momen presenter 1× (101, 216–218, 239–241, 266–271 s) |
| **Pattern interruption** | Setiap 6–9 s: whip transition, pop label, atau aksi presenter (tarian, pose, lambaian) |
| **Visual payoff** | Bilik kucing: slow-mo 0.6×, pil "BILIK KHAS KUCING" + label "BILIK TIDUR 4 · 12’ × 11’", muzik lift. 4–5 s |
| **Tidak menipu** | Teaser hanya menggunakan footage bilik yang sama; tiada klaim yang tidak ditunjukkan |

**Versi pendek 60 s (pilihan paid ads):** potong reveal sederhana. Pindahkan payoff bilik kucing lebih awal secara jujur sebagai "flash-forward" berlabel, atau gunakan Konsep B.

---

## 12. Colour grading proposal

Footage sudah terdedah dengan baik. Pembetulan perlu minimum.

| Gaya | Exposure | Highlights | Shadows | Contrast | White balance | Saturation | Skin | Sharpen | Nilai |
|---|---|---|---|---|---|---|---|---|---|
| **Natural Architectural** (disyorkan) | 0 | −8 | +5 | +5 | Dalaman −150 K (neutralkan R/B 1.05 → ~1.02); luar kekal | +3 | Dilindungi (qualifier hue kulit) | Ringan 10% | Warna dinding & jubin tepat; langit kekal biru semula jadi |
| Warm Lifestyle | +0.1 | −5 | +8 | +3 | +200 K | +8 | Lebih hangat | 10% | Mesra tetapi dinding beige jadi kekuningan |
| Clean Neutral | +0.1 | −10 | +10 | −5 | R/B = 1.00 penuh | 0 | Neutral | 8% | Sangat bersih, sedikit klinikal |
| Cinematic Premium | −0.1 | −15 | −5 | +12 | Teal-orange ringan | −5 | Oren | 12% | ❌ Mengubah warna sebenar rumah; tidak disyorkan |

**Elakkan:** HDR keterlaluan, vignette berat, dan tolak saturasi langit sehingga tidak semula jadi.

---

## 13. Audio & sound design proposal

### 13.1 Suara presenter (0–22 s)

| Langkah | Tetapan |
|---|---|
| High-pass | 80 Hz (buang dengung angin rendah) |
| Noise reduction | Ringan sahaja (−6 dB), kerana hingar latar sudah rendah |
| EQ | −2 dB @ 300 Hz (kurangkan "kotak"); +2.5 dB @ 2.5–3.5 kHz (presence); tiada boost di atas 5 kHz kerana kandungan itu sudah hilang |
| Kompresi | 3:1, attack 10 ms, release 120 ms, kurangkan ~4 dB |
| Loudness akhir | −14 LUFS bersepadu, true peak −1.5 dBFS |
| AI voice enhancement | Boleh diuji **hanya dengan kelulusan**, kerana ia menjana semula frekuensi dan boleh mengubah warna suara. Lalai: tidak digunakan |
| **Terbaik** | Audio asal daripada rakaman sebelum CapCut |

### 13.2 Muzik & SFX

| Perkara | Cadangan |
|---|---|
| Muzik selepas 22 s | **Wajib**, kerana tiada audio langsung. Ini juga memberi kebebasan penuh untuk speed ramp ikut beat |
| Genre | Chill house / upbeat lo-fi pop, ceria dan sedikit playful (sesuai tema kucing), tidak kebudak-budakan |
| BPM | **105–118** (ramp pada setiap 2 atau 4 bar) |
| Ducking | −12 dB di bawah suara 0–22 s, naik pada "Jom ikut saya" |
| Whoosh speed ramp | Halus, −18 dB, hanya pada ramp besar dan whip |
| Pop ikon | Klik lembut −20 dB pada setiap ikon/label |
| Transisi | Riser 0.6 s sebelum payoff bilik kucing |
| Pilihan | "Meow" halus pada teaser/payoff (perlu kelulusan) |

**Sumber muzik (perlu semakan per trek sebelum guna; tiada lesen dibeli tanpa kelulusan):**

| Sumber | Komersial | Paid ads | Atribusi | Nota |
|---|---|---|---|---|
| Kevin MacLeod / incompetech (CC BY 4.0) | Ya | Ya, dengan atribusi | Wajib | Digunakan dalam V1 ("Chill Wave"). Atribusi dalam iklan agak janggal |
| Pixabay Music (Pixabay Content License) | Ya | Ya | Tidak wajib | Sesetengah trek berdaftar Content ID; perlu semak setiap trek |
| TikTok Commercial Music Library | Ya | Ya (dalam TikTok sahaja) | Tidak | Hanya sah di TikTok |
| Meta Sound Collection | Ya | Ya (FB/IG sahaja) | Tidak | Hanya sah di Facebook/Instagram |
| Epidemic Sound / Artlist | Ya | Ya (pelan perniagaan) | Tidak | **Berbayar**: tidak dibeli tanpa kelulusan |

**Cadangan:** sediakan **versi bermuzik (CC BY atau Pixabay)** dan **versi tanpa muzik** (seperti V1), supaya muzik platform boleh ditambah semasa paid ads.

---

## 14. Ending proposal

Footage **tidak mempunyai shot ending khas**. Ia tamat di Courtyard (E 272.98) dengan kamera berpusing. Tiga cadangan menggunakan footage sebenar:

| # | Ending | Footage | Isi | Nilai |
|---|---|---|---|---|
| **E1 (disyorkan)** | **Courtyard Wave Bookend** | E 266.0–271.0 presenter melambai di courtyard (0.8×), freeze-blur pada 271.0 | Lambaian = "selamat tinggal" yang semula jadi. Ringkasan spesifikasi + **"Harga asas bermula RM483,120"** + logo/nama Mahligai Idaman | Paling jujur dan hangat; menutup tour di tempat ia berakhir |
| E2 | Architectural Exterior Bookend | Crossfade dari courtyard ke **eksterior bersih E 22.1–25.5** (langit biru, tiada subtitle lama) | Spesifikasi + harga di atas banglo putih | Bookend dengan opening; nampak premium. Ulang shot yang sudah dilihat |
| E3 | Cat Room Payoff Ending | Courtyard lambai → flash 1.2 s bilik kucing (240 s) dengan pil "Bilik khas kucing ✓" → harga | Mengingatkan USP di saat akhir | Kuat untuk retention dan share; sedikit lebih panjang |

**Paparan harga:** disyorkan **di ending** selepas penonton melihat keseluruhan rumah (nilai dahulu, harga kemudian), bersama ringkasan "Banglo Setingkat · 2,928 KPS · 4+4". Harga **tidak** disyorkan dalam hook, kerana dialog presenter fokus kepada kucing; harga awal akan mengganggu cerita.

---

## 15. Social media safe zone & format

| Perkara | Cadangan |
|---|---|
| Format akhir | 1080 × 1920, 9:16, 30 fps (atau 60 fps untuk slow-mo lebih licin), H.264, AAC 48 kHz |
| Platform | TikTok, Facebook Reels, Instagram Reels |
| Safe zone teks | x 90–990, y 288–1536. Elak sudut kanan bawah x > 900 & y > 1100 (butang platform) |
| Hook | y 330–520 |
| Subtitle | x 180–900; teks bawah ≤ y 1395. **0–22 s:** panel penutup y 1420–1570 (panel sahaja melepasi 1536; teks kekal di dalam) |
| Kad klien, ikon, label ruang | Atas-tengah y ≈ 600, atau bawah-tengah y ≈ 1300 untuk ruang dengan chandelier/bumbung |
| Harga | Tengah y ≈ 1000–1100 |
| Cover 3:4 | Potongan 1080 × 1440 dari tengah (y 240–1680). **Subtitle lama (y 1430–1560) berada dalam potongan ini**, jadi cover mesti diambil daripada bingkai bersih ≥ 22.05 s (cth. eksterior 22.6 s atau bilik kucing 240 s), atau ditutup dengan teks hook |
| Integriti imej | Tiada stretch/squeeze. Footage sudah 9:16 asli; zum hanya untuk punch-in ringan (≤ 110%) |

---

## 16. Anggaran durasi setiap konsep

| Konsep | Intro + dialog | Tour (20 ruang) | Ending | **Jumlah** |
|---|---|---|---|---|
| A Premium Architectural Flow | 18 s | ~1:52 (reveal 3–3.5 s, laluan 3–5×) | 7 s | **2:15–2:25** |
| B One-Take Social | 14 s (dialog dipendekkan) | ~52 s (reveal 1.2–1.8 s, laluan 5–8×) | 4 s | **1:05–1:20** |
| **C Cat Lovers Curiosity** | 19 s (teaser + dialog bersih) | ~1:32 (reveal 2–2.8 s, bilik kucing 4–5 s, laluan 4–7×) | 6 s | **1:50–2:00** |

---

## 17. Maklumat yang perlu disahkan sebelum Phase 2

1. **Rakaman asal tanpa subtitle CapCut**: adakah fail asal kamera (sebelum CapCut) tersedia? Ini menyelesaikan isu subtitle terbakar dan mungkin memberi audio yang lebih baik serta bunyi persekitaran.
2. **Perkataan pada 1.5–2.2 s**: "hok **bela** kucing" (seperti subtitle CapCut lama) atau perkataan lain? AI tidak dapat memastikan.
3. **Penyelesaian keluasan**: setuju dengan pilihan A (potong frasa 2,829 dan paparkan 2,928 KPS secara visual)?
4. **Ruang keyakinan sederhana** (sila semak `V2_peta_20_ruang.jpg`):
   - No. 9 Ruang Dobi (E 100–103.5);
   - No. 10 Pantry (E 108–114.5);
   - No. 11 dan 12, Bilik Tidur 3 dan 2 (turutan);
   - No. 15 Walk-in Closet (E 170–175.5);
   - No. 17 Mini Office (E 213–219.5);
   - No. 18 Bilik Kucing (E 237.5–244.5).
5. **Creative direction**: Konsep A, B atau C (disyorkan C)?
6. **Hook**: pilihan daripada 10 hook (disyorkan #1)?
7. **Subtitle**: S1, S2 atau S3 (disyorkan S1)?
8. **Ending**: E1, E2 atau E3 (disyorkan E1)?
9. **Muzik**: sumber yang dibenarkan (CC BY dengan atribusi seperti V1, atau Pixabay tanpa atribusi)? Perlukan versi tanpa muzik?
10. **SFX "meow"** pada teaser/payoff: dibenarkan atau tidak?

---

**STOP AT PHASE 1.** Tiada storyboard, timeline, motion preview atau render dibuat. Fail sumber `v2` hanya dibaca, tidak diubah, dan tidak dimasukkan ke dalam repo.
