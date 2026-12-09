# PHASE 1 — Analisis Video Sedia Ada
**Projek:** Standard House Tour With Presenter — Mahligai Idaman
**Sumber:** Google Drive, folder `standard ht zuurenawati` → 1 fail: `copy_E86E3C51-09F6-4F9F-ABDC-114757E985B5.mov` (324 MB)
**Status:** Analisis sahaja. Video asal tidak diedit, tidak dirender dan tidak diubah. Salinan setempat disimpan di `assets/raw/source_house_tour.mov` (tidak di-commit ke Git).

> **Cara laporan ini dibuat**
> - Semua fakta teknikal diukur terus daripada fail (ffprobe, analisis audio, analisis pergerakan kamera frame demi frame, thumbnail setiap 1 saat).
> - Nama ruang ialah **label sementara** berdasarkan apa yang kelihatan. Tiada nama ruang, ukuran atau spesifikasi rumah yang direka.
> - Timestamp merujuk kepada **video sedia ada** (3:32.7), dengan ketepatan anggaran ±1 s.
> - Rujukan visual:
>   - `analisis/peta_ruang.jpg` — 34 segmen ruang dengan thumbnail;
>   - `analisis/pergerakan_kamera_2s.json` — data pergerakan kamera setiap 2 saat;
>   - `analisis/transkrip_whisper_A.json` dan `analisis/transkrip_whisper_B.json` — transkrip dengan masa setiap perkataan.

---

## 1. VIDEO TECHNICAL ANALYSIS

| Perkara | Dapatan (diukur) | Catatan |
|---|---|---|
| Durasi sebenar | **212.72 s = 3:32.7** | Bukan 3:34 seperti dianggarkan |
| Resolusi & nisbah | **1080 × 1920, 9:16** (SAR 1:1) | Sesuai untuk TikTok, Reels dan Shorts |
| Frame rate | **VFR (berubah-ubah)**. Ditanda 25 fps, purata sebenar 44.2 fps | 0–30.8 s: **25 fps**. 30.85–197.5 s: **42.6 fps**. 197.5–198.0 s: **120 fps**. 198.0–212.7 s: **102 fps** |
| Codec video | **H.265 / HEVC Main**, 4:2:0 8-bit, BT.709 SDR, ~12.2 Mbps | Metadata `te_is_reencode=1` dan `DreaminaMetaInfo` menunjukkan fail ini dieksport semula oleh aplikasi keluarga CapCut (kesimpulan daripada metadata) |
| Audio | AAC-LC 44.1 kHz stereo, **~17 kbps** (sangat rendah) | Kiri dan kanan 100% sama, jadi sebenarnya mono. Frekuensi tinggi jatuh mendadak selepas ~12 kHz (kesan bitrate rendah) |
| Kandungan audio | Suara presenter **0–30.6 s** sahaja. **30.6 s hingga tamat: senyap sepenuhnya** | **Tiada muzik latar** dalam fail |
| Kenyaringan suara | Integrated −19.1 LUFS, peak −1.5 dBFS, **tiada clipping** | Hingar latar ~−46 dBFS; senyap antara ayat −50 hingga −58 dBFS (bersih). Tahap suara tetap sama walaupun presenter jauh dari kamera, jadi mungkin guna mikrofon wireless/lavalier (kesimpulan) |
| Subtitle sedia ada | **Tiada.** Disemak pada setiap thumbnail 1 s dan 5 frame saiz penuh | Berbeza dengan maklumat brief ("ada subtitle"). Mungkin fail di Drive ialah versi sebelum subtitle |
| Speed ramp sedia ada | **Tiada speed ramp berlengkung.** Hanya 2 lompatan kelajuan tetap | Lihat jadual di bawah |
| Transition sedia ada | **Tiada.** Tiada satu pun potongan scene (skor scene maksimum 0.04) | Seluruh video ialah **satu rakaman berterusan (one-take)** dari driveway hingga bilik terakhir |
| Pergerakan kamera | Handheld/gimbal berjalan (walk-through), lensa **ultra-wide** | Banyak tilt ke kipas siling. Beberapa whip pan dan goyangan (lihat Bahagian 3) |
| Colour grading | **Tiada grading ketara** (rupa asal telefon) | Luaran: langit mendung kelabu, agak sejuk (b* −5). Dalaman: neutral, saturasi rendah (17–25), luma ~135, tiada highlight terbakar (<1%) |
| Kualiti mampatan | Baik untuk frame statik (perincian muka dan jubin jelas) | Motion blur ketara semasa whip pan dan pada bilah kipas. Tiada blocking teruk dikesan |

**Kelajuan sedia ada (dikira daripada jarak masa antara frame):**

| Masa video | Kadar paparan | Anggaran kelajuan vs masa sebenar* | Durasi sebenar dalam rakaman* |
|---|---|---|---|
| 0.0 – 30.8 s | 25 fps | **1.0×** (presenter bercakap) | 30.8 s |
| 30.85 – 197.5 s | 42.6 fps | **~1.70×** (malar, tanpa ramp) | ~283 s (7,077 frame) |
| 197.5 – 198.0 s | 120 fps | ~4.8× (lompatan singkat) | ~2.3 s |
| 198.0 – 212.7 s | 102 fps | **~4.08×** | ~60 s (1,497 frame) |

\* Andaian: rakaman asal 25 fps, sama seperti bahagian presenter. Andaian ini munasabah kerana video ialah satu rakaman berterusan tanpa potongan, tetapi ia tetap **kesimpulan**, bukan nilai yang tertulis dalam fail.

**Penemuan penting untuk editing:**
- Bahagian yang dipercepatkan **tidak membuang frame**. Semua 9,409 frame adalah unik, tiada satu pun yang berulang.
- Ini bermakna footage tour boleh **diperlahankan semula hingga 1.0× (kelajuan sebenar) dengan frame asli**. Tiada interpolasi atau kesan "jelly" diperlukan.
- Speed ramp baharu boleh dibina dengan bebas dari ~1.0× hingga 6×.

---

## 2. PRESENTER ANALYSIS (0.0 – 30.8 s)

**Visual:**
- Lokasi: driveway hadapan rumah, langit mendung, lantai basah.
- 0–2.5 s: kamera muncul dari belakang pintu pagar (reveal semula jadi).
- Kamera bergerak perlahan ke hadapan (dolly-in). Presenter kecil dalam frame pada 0–10 s, kemudian medium shot dari ~14 s.
- 30–32 s: presenter berpusing dan berjalan masuk ke anjung (ini titik peralihan ke tour).
- Pergerakan stabil (goyangan rendah, 0.2–0.9 px), kecuali sedikit goyangan pada 6–8 s.

### 2.1 Transkrip (berdasarkan audio sebenar)
Dua kali transkripsi Whisper large-v3 dibuat dan dibandingkan. Ditambah semakan tenaga dan pitch suara pada setiap titik yang meragukan.

| Masa | Dialog | Catatan |
|---|---|---|
| 0.00 – 3.38 | "Setiap bilik tidur mempunyai bilik air sendiri." | Video bermula terus dengan ayat ini, tanpa salam atau pengenalan |
| 3.45 – 3.75 | *(bunyi bersuara rendah — kemungkinan **"aa"**)* | Filler. Dikesan dalam satu transkrip sahaja, disokong oleh pitch suara |
| 3.75 – 7.18 | "Layout dia tu **pun/puan** sangat-sangat privacy tau." | "pun" atau "puan" kurang jelas, perlu didengar semula |
| 7.18 – 7.35 | *(kemungkinan **"Okey"**)* | Keyakinan rendah |
| 7.45 – 10.22 | "Rumah ni, banglo ni, hampir 3,000 kaki" | "ni" diulang (rumah **ni** banglo **ni**) |
| 10.22 – 13.62 | "iaitu 2,928 **kaki** persegi." | Whisper dengar **"daki"**, kemungkinan presenter tersasul. Nombor 2,928 jelas tetapi **perlu disahkan dengan spesifikasi klien** |
| 13.85 – 14.30 | *(jeda 0.45 s)* | Awkward pause |
| 14.30 – 16.38 | "Ada 4 bilik tidur, 4 bilik air." | |
| 16.38 – 20.54 | "Ada satu mini ofis dan satu bilik ··· solat." | Jeda 0.2 s (18.70–18.90) dan **0.35 s (19.15–19.50)** di tengah "bilik ··· solat" |
| 20.50 – 20.80 | *(kemungkinan **"Okey"**)* | Keyakinan rendah |
| 20.80 – 22.25 | "Dan dikatakan dan ···" | **Jeda 0.6 s (22.25–22.85).** Ayat berulang dan tergantung |
| 22.85 – 28.98 | "difahamkan juga satu daripada bilik tidur tu **dijadikan** bilik kucing yang saiznya mega ··· dan luas." | Whisper dengar "dijarikan", kemungkinan sebutan laju "dijadikan". Jeda 0.3 s (27.75–28.05) |
| 28.98 – 30.54 | "Jomlah, kita house tour, jom!" | "jom" diulang. Sesuai sebagai CTA peralihan ke tour |

### 2.2 Filler, pengulangan dan jeda

| Jenis | Masa | Cadangan |
|---|---|---|
| Filler "aa" (kemungkinan) | 3.45–3.75 | Potong |
| "Okey" (kemungkinan) | 7.18–7.35, 20.50–20.80 | Potong jika didengar sebagai filler |
| Pengulangan "ni" | 7.45–8.56 | Boleh dikekalkan (gaya santai) atau potong "rumah ni" |
| Nombor berulang ("hampir 3,000 kaki iaitu 2,928") | 8.56–10.78 | Pilihan: kekalkan nombor tepat sahaja, dengan grafik nombor besar |
| Jeda | 13.85–14.30, 18.70–18.90, 19.15–19.50, 22.25–22.85, 27.75–28.05 | Pendekkan kepada ≤0.15 s |
| Frasa berulang "Dan dikatakan dan" | 20.54–22.85 | Potong. Mula terus pada "Difahamkan juga…" |
| "jom" berulang | 30.28–30.54 | Pilihan: tamatkan pada "Jomlah, kita house tour!" |

**Anggaran selepas dikemas:** 30.8 s → **~24–26 s**. Kelajuan percakapan kekal **1.0×**.

### 2.3 Batasan memotong bahagian presenter
- Kamera sentiasa bergerak (dolly-in) dan presenter bergerak, jadi **setiap potongan akan kelihatan sebagai jump cut**.
- Cara menutupnya:
  - **B-roll overlay** pada titik potongan;
  - **punch-in zoom** berselang (100% ↔ 110–115%) dengan transform halus;
  - kedua-duanya digabung.
- **Tiada speed ramp** semasa presenter bercakap.

### 2.4 Peluang B-roll overlay
B-roll diambil daripada footage tour yang sama, dipaparkan pada 1.0×.

| Dialog | B-roll dicadangkan (timestamp video sedia ada) |
|---|---|
| "Setiap bilik tidur mempunyai bilik air sendiri" | Montaj 3–4 bilik air: 57–61, 100–103, 130–133, 180–186 |
| "Layout … privacy" | Koridor dengan pintu-pintu bilik (164–168) atau pandangan panjang ruang utama (106–108) |
| "hampir 3,000 kaki / 2,928 kaki persegi" | Shot luar rumah (0–2 reveal pagar, 32–35 fasad dan anjung) + **counter nombor animasi** |
| "4 bilik tidur, 4 bilik air" | Grid 2×2 bilik dengan ikon katil dan ikon tab mandi |
| "mini ofis dan bilik solat" | **Perlu klien kenal pasti** ruang mana satu. Calon visual: Bilik B berlantai kayu (90–96) |
| "bilik kucing yang saiznya mega dan luas" | **Perlu klien kenal pasti**. Ini USP paling unik, jadi wajar diberi shot khas |
| "Jomlah, kita house tour" | Presenter berpusing (30–32) → whoosh masuk ke anjung |

### 2.5 Visual effects dan motion graphics untuk bahagian presenter
- **Lower third nama presenter** (jika dibenarkan): 3–4 s pada awal medium shot (~14 s).
- **Stat card** muncul serentak dengan dialog: luas, bilangan bilik tidur, bilik air, ofis dan bilik solat, setiap satu dengan ikon. Animasi pop dan stagger 0.1 s.
- **Counter nombor** "2,928 kaki persegi" (count-up 0.8 s) apabila presenter menyebut nombor itu.
- **Sorotan "BILIK KUCING"**: teks besar dengan ikon kucing dan sedikit scale bounce. Ini titik rasa ingin tahu ("curiosity hook").
- Tiada speed ramp dan tiada kesan berat pada wajah presenter.

---

## 3. HOUSE TOUR ANALYSIS (30.8 – 212.7 s)

Rujuk `analisis/peta_ruang.jpg` untuk thumbnail setiap segmen.

| # | Masa video | Ruang (label sementara) | Apa yang kelihatan |
|---|---|---|---|
| 02 | 30.8–36.5 | Jalan ke anjung | Presenter berjalan dari driveway ke car porch |
| 03 | 36.5–39.5 | Anjung | Tilt ke kipas siling 8 bilah, lantai jubin gelap berjalur cerah |
| 04 | 39.5–42.5 | Pintu sisi (dari anjung) | Pintu dengan gril putih |
| 05 | 42.5–48.5 | **Bilik A** | Dinding beige, kipas, tingkap bergril, pintu kayu gelap |
| 06 | 48.5–52.5 | Ruang kecil dalam/bersebelahan Bilik A | **Pusingan laju 32°/s** (50–52) |
| 07 | 52.5–62.0 | **Bilik air 1** | Jubin herringbone, tandas, rain shower |
| 08 | 62.0–67.5 | Pintu gelangsar bergril ke luar | Tilt ke kerangka besi |
| 09 | 67.5–74.5 | Kembali ke anjung | Kipas siling besar, pemandangan sisi rumah |
| 10 | 74.5–80.5 | Veranda/laluan depan | Lantai pebble-wash, lampu gantung, tingkap ber-shutter |
| 11 | 80.5–82.5 | Pintu utama | Pintu dengan gril putih |
| 12 | 82.5–87.0 | **Ruang utama** | Chandelier cincin kristal, siling bercornice, lampu wall-washer, lantai jubin berkilat |
| 13 | 87.0–90.0 | Koridor | **Goyang/mengejut** (86–88) |
| 14 | 90.0–96.5 | **Bilik B (lantai corak kayu)** | 2 tingkap besar, platform putih rendah (95). Satu-satunya bilik berlantai kayu |
| 15 | 96.5–99.0 | Laluan | Pintu gelangsar kaca |
| 16 | 99.0–104.5 | **Bilik air 2** | Tandas, rain shower, cermin bulat |
| 17 | 104.5–108.5 | Ruang utama (pandangan panjang) | **Whip pan 104–106** (1,014 px/s), kemudian pandangan panjang yang cantik (106–108) |
| 18 | 108.5–114.5 | **Bilik C** | Kipas, tingkap, pintu |
| 19 | 114.5–119.5 | **Bilik D** | Tingkap besar |
| 20 | 119.5–127.5 | **Bilik E** | Tingkap besar. **Gerakan mengejut dan blur (124–126)** |
| 21 | 127.5–135.0 | **Bilik air 3** | Tandas, shower |
| 22 | 135.0–140.0 | Ruang utama (2 chandelier) | Pandangan luas ruang utama |
| 23 | 140.0–152.5 | **Dapur** | Kabinet putih penuh tinggi, ketuhar terbina dalam, hood, countertop hitam, sinki bawah tingkap. Mengejut pada 140–142 |
| 24 | 152.5–156.0 | Pintu belakang | Pintu hitam berkunci digital, jubin herringbone |
| 25 | 156.0–163.0 | Bilik kecil berhampiran dapur | Lantai kelabu. **Whip pan 162–164 (1,768 px/s — paling laju)** |
| 26 | 164.0–168.0 | Koridor | 2 pintu |
| 27 | 168.0–172.0 | **Bilik F** | Bilik luas, 2 tingkap, kipas |
| 28 | 172.0–177.0 | Alcove dalam Bilik F | Ruang ceruk dengan kipas dinding. Fungsi tidak disahkan |
| 29 | 177.0–179.5 | Pintu bilik air | Pintu hitam |
| 30 | 179.5–196.0 | **Bilik air utama** | Tab mandi freestanding, dinding herringbone hitam, cermin bulat, rain shower, partition kaca. **Goyang 192–196** |
| 31 | 196.0–199.5 | Ruang kecil | Kelajuan melompat ke ~4.8× kemudian ~4.08× |
| 32 | 199.5–203.5 | **Bilik G** | Kipas. **Terlalu laju (4.08×)** |
| 33 | 203.5–206.5 | Koridor | Kotak DB elektrik, pintu hitam berkunci digital |
| 34 | 206.5–212.7 | **Bilik H** | Tingkap besar bergril. **Video tamat mengejut** pada close-up gril tingkap, tiada penutup |

**Bilangan ruang yang kelihatan:**
- 8 ruang jenis bilik (A–H), termasuk 2 ruang kecil;
- 4 bilik air;
- 1 dapur;
- 1 ruang utama.

Presenter menyebut 4 bilik tidur, 1 mini ofis, 1 bilik solat dan 1 bilik kucing. Saya **tidak dapat memadankan** bilik mana yang mana berdasarkan visual sahaja. Perlukan pengesahan klien.

### 3.1 Penilaian kelajuan dan kestabilan
Ukuran ialah pergerakan pada skrin 1080 px.

| Kategori | Masa video | Bukti |
|---|---|---|
| **Terlalu laju** | 198–212.7 (seluruh segmen 4.08×) | 3 ruang (Bilik G, koridor, Bilik H) habis dalam 15 s; putaran sehingga 80°/s |
| **Terlalu laju (whip pan)** | 104–106, 162–164, 212 | 1,014 / 1,768 / 1,645 px/s, dengan motion blur |
| **Gerakan mengejut / goyang** | 50–52, 86–88, 94–96, 98–100, 124–126, 140–142, 192–196 | Lompatan antara frame 38–54 px, goyangan 9–19 px |
| **Terlalu perlahan / panjang** | Tiada yang benar-benar perlahan (semua sudah 1.7×) | Tetapi 3 bilik air biasa (07, 16, 21) dan 5 bilik dengan rupa hampir sama (C, D, E, G, H) terasa **berulang** |
| **Wajib dikekalkan (highlight)** | 82.5–87, 104.5–108.5, 135–140 (ruang utama); 140–152 (dapur); 179.5–192 (bilik air utama); 90–96 (Bilik B); 74.5–80.5 (veranda) | Ciri premium dan kemasan berbeza |
| **Sesuai untuk architectural reveal** | 0–2.5 (pagar → rumah); 80.5–84 (pintu utama → chandelier); 106–108 (pandangan panjang); 141–143 (masuk dapur); 179.5–182 (pintu → tab mandi) | Ada "frame dalam frame" (pintu atau bingkai) yang membuka kepada ruang |
| **Sesuai untuk paparan ukuran / keluasan** | 84–86 dan 137–139 (ruang utama); 92–94 (Bilik B); 112–114, 117–119, 122–124, 168–170, 209–211 (bilik); 143–150 (dapur); 182–186 (bilik air utama) | Kamera agak statik dan pandangan luas, jadi ruang untuk overlay |

> Bukan semua footage perlu speed ramp. Highlight sebaiknya pada **1.0–1.2× tanpa ramp**. Ramp digunakan hanya pada laluan dan pertukaran ruang.

---

## 4. EDITING RECOMMENDATION TABLE

Kelajuan "sedia ada" dan "cadangan" dikira berbanding **masa sebenar rakaman** (anggaran, andaian 25 fps). Semua cadangan boleh dibuat dengan frame asli.

| Masa video | Scene | Ruang | Keadaan sedia ada | Kelajuan sedia ada | Kelajuan dicadang | Kesan video | Kedudukan overlay | Sebab | Keutamaan |
|---|---|---|---|---|---|---|---|---|---|
| 0.0–2.5 | Kamera muncul dari pagar | Luar / pagar | Reveal semula jadi, mendung | 1.0× | 1.0× | Grade cerah + sedikit punch-in | Tajuk/hook atas (y 300–520) | Reveal terbaik untuk pembukaan | High |
| 2.5–30.8 | Presenter bercakap | Driveway | Satu take, ada filler dan jeda | 1.0× | **1.0× (kekal)**, potong filler/jeda | Punch-in pada setiap potongan, B-roll overlay | Subtitle y ~1150–1350; stat card atas | Kemaskan pacing tanpa ubah suara | High |
| 30.8–36.5 | Berjalan ke anjung | Driveway → anjung | Lompatan ke 1.7× pada 30.85 | 1.0→1.7× | Ramp 1.0→2.5× (ease-in) | Whoosh + motion blur ringan | — | Peralihan tenaga dari intro ke tour | Medium |
| 36.5–39.5 | Tilt ke kipas | Anjung | Stabil | ~1.7× | 1.5× | — | Label "ANJUNG" (jika disahkan) | Detail kipas siling | Low |
| 39.5–42.5 | Masuk pintu sisi | Pintu sisi | Laluan | ~1.7× | 3× | Whoosh | — | Transit sahaja | Low |
| 42.5–48.5 | Bilik A | Bilik A | Kipas blur, presenter tunjuk | ~1.7× | Ramp 3×→1.1× | Room reveal | Label bilik + ukuran (bawah tengah) | Reveal bilik pertama | Medium |
| 48.5–52.5 | Ruang kecil | Ruang kecil | **Pusingan laju 32°/s** | ~1.7× | 4× atau potong | — | — | Mengejut, kurang informasi | Medium |
| 52.5–62.0 | Bilik air 1 | Bilik air 1 | Stabil | ~1.7× | 1.5× (pendekkan ~50%) | — | Label "BILIK AIR" + ikon | Bilik air pertama; kekalkan satu shot | Medium |
| 62.0–67.5 | Pintu gelangsar bergril | Bilik A → luar | Tilt ke kerangka | ~1.7× | 2.5× atau potong | — | — | Kurang menarik | Low |
| 67.5–74.5 | Anjung semula | Anjung | Laluan | ~1.7× | 3× | Ramp transit | — | Ulang ruang yang sama | Low |
| 74.5–80.5 | Veranda depan | Laluan depan | Gerak sisi, lampu gantung | ~1.7× | 1.5× | Sedikit vignette | — | Detail luar yang cantik | Medium |
| 80.5–87.0 | Pintu utama → ruang utama | Ruang utama | Reveal chandelier | ~1.7× | Ramp 3×→**1.0×** | **Architectural reveal**, whoosh-in, sedikit glow pada chandelier | Label ruang + ukuran (atas tengah) | Highlight utama rumah | **High** |
| 87.0–90.0 | Koridor | Koridor | **Goyang, lompatan 45 px** | ~1.7× | 4× atau potong | Stabilisasi | — | Ganggu visual | High |
| 90.0–96.5 | Bilik B lantai kayu | Bilik B | Lompatan 46 px pada 94–96 | ~1.7× | 1.1× (90–94), potong 94–96 | Reveal | Label + ukuran | Kemasan lantai berbeza (calon ofis/solat — perlu sahkan) | High |
| 96.5–99.0 | Laluan | Laluan | Lompatan 38 px pada 98–100 | ~1.7× | 4× | — | — | Transit | Low |
| 99.0–104.5 | Bilik air 2 | Bilik air 2 | Stabil | ~1.7× | 2× atau gabung dalam montaj bilik air | — | Ikon | Berulang dengan bilik air 1 dan 3 | Low |
| 104.5–106.0 | Whip pan | Ruang utama | **1,014 px/s, goyang** | ~1.7× | Jadikan **whip transition** (4–6×) | Directional blur | — | Gunakan whip sebagai transition | Medium |
| 106.0–108.5 | Pandangan panjang | Ruang utama | Stabil, simetri | ~1.7× | **1.0×** | Grade + sedikit push-in | Ukuran panjang ruang (atas) | Pandangan terbaik untuk tunjuk keluasan | **High** |
| 108.5–127.5 | Bilik C, D, E | Bilik C–E | Berulang, mengejut 124–126 | ~1.7× | 1.3× bagi satu reveal setiap bilik (~2.5 s), 3–4× di laluan, potong 124–126 | Room reveal | Label + ukuran setiap bilik | Kurangkan pengulangan, kekal informatif | Medium |
| 127.5–135.0 | Bilik air 3 | Bilik air 3 | Stabil | ~1.7× | 2.5× atau montaj | — | — | Berulang | Low |
| 135.0–140.0 | Ruang utama (2 chandelier) | Ruang utama | Pandangan luas | ~1.7× | 1.2× | — | Ukuran ruang tamu/makan | Tunjuk zon ruang | Medium |
| 140.0–152.5 | Dapur | Dapur | Mengejut 140–142, kemudian stabil | ~1.7× | Ramp 3×→**1.0–1.1×** | Reveal; zoom ringan ke ketuhar/hood | Label "DAPUR" + ukuran + ikon kabinet/ketuhar | Ruang jualan utama | **High** |
| 152.5–156.0 | Pintu belakang | Dapur | Stabil | ~1.7× | 2× | — | Label kunci digital (jika disahkan) | Detail keselamatan | Low |
| 156.0–164.0 | Bilik kecil + whip pan | Bilik kecil | **Whip 1,768 px/s (paling laju), blur** | ~1.7× | 2.5× bilik; potong atau jadikan whip transition pada 162–164 | Directional blur | — | Elak blur teruk | High |
| 164.0–168.0 | Koridor 2 pintu | Koridor | Laluan | ~1.7× | 3× | — | — | Transit | Low |
| 168.0–177.0 | Bilik F + alcove | Bilik F | Bilik luas | ~1.7× | 1.1× reveal; 2× alcove | Room reveal | Label + ukuran (bilik tidur utama jika disahkan) | Bilik paling luas dalam footage | High |
| 177.0–192.0 | Bilik air utama | Bilik air utama | Highlight (tab mandi, herringbone hitam) | ~1.7× | **1.0×** | Reveal melalui pintu; glow halus | Label + ikon tab mandi | Ciri premium paling menonjol | **High** |
| 192.0–196.0 | Presenter close-up dalam bilik air | Bilik air utama | **Goyang 13–19 px**, herotan lensa ultra-wide | ~1.7× | Potong atau 2× + stabilisasi | Stabilisasi | — | Goyang dan wajah terherot | High |
| 196.0–199.5 | Ruang kecil | Ruang kecil | Lompatan kelajuan 1.7→4.8→4.08× | 1.7–4.8× | 3× malar | — | — | Peralihan kelajuan kasar | Medium |
| 199.5–203.5 | Bilik G | Bilik G | **Terlalu laju** | ~4.08× | 1.3× bagi reveal | Room reveal | Label + ukuran | Bilik tidak sempat dilihat | High |
| 203.5–206.5 | Koridor (DB box) | Koridor | Terlalu laju | ~4.08× | 3× | — | — | Transit | Low |
| 206.5–212.7 | Bilik H → close-up gril | Bilik H | **Terlalu laju; tamat mengejut** | ~4.08× | 1.2× reveal, kemudian tutup dengan outro | Fade/whip ke outro | Label + ukuran, kemudian CTA | Perlukan penutup | **High** |

---

## 5. CREATIVE RECOMMENDATIONS
Cadangan ini masih tertakluk kepada maklumat klien, USP dan creative direction yang akan diberi.

| Perkara | Cadangan | Sebab |
|---|---|---|
| **Editing concept** | "Presenter-led room-by-room tour" dalam bentuk bab: Intro → Luar & anjung → Ruang utama → Bilik-bilik → Dapur → Bilik air utama → Penutup + CTA. Setiap bab dibuka dengan room reveal dan label | Footage ialah satu take berterusan; struktur bab beri ritma dan memudahkan penonton |
| **Opening hook** | 0–3 s: montaj 3 shot terbaik pada 1.0× (chandelier ruang utama, tab mandi bilik air utama, dapur) + teks besar "2,928 KAKI PERSEGI · 4 BILIK · BILIK KUCING MEGA" (tertakluk pengesahan), kemudian masuk presenter. Alternatif: buka dengan pagar → reveal rumah (0–2.5 s) | Video sedia ada bermula di tengah ayat tanpa hook visual. "Bilik kucing mega" ialah USP unik yang menimbulkan rasa ingin tahu |
| **Font** | **Montserrat** (ExtraBold/Black untuk tajuk, SemiBold untuk subtitle) | Selaras dengan video Mahligai Idaman sebelum ini; mudah dibaca di telefon; sokong huruf Melayu |
| **Typography hierarchy** | H1 label ruang: 64–72 px HURUF BESAR, Black. H2 ukuran/keluasan: 44–52 px, Bold. Subtitle: 46–52 px sentence case, SemiBold. Nota kecil: 30–34 px | Hierarki jelas: ruang → ukuran → dialog |
| **Subtitle style** | Maksimum 2 baris, putih dengan outline/bayang hitam, kata kunci (nombor dan nama ruang) kuning `#FFD43B`. Muncul per frasa dengan sorotan kata semasa (karaoke ringan). Kedudukan y ~1150–1350 | Video sering ditonton tanpa bunyi; nombor penting perlu menonjol |
| **Icon library** | **Lucide** (lesen ISC, bebas komersial): bed-double, bath, ruler, chef-hat, sofa, briefcase, cat, door-open, lock. Ikon bilik solat dan ikon lain yang tiada dalam Lucide dilukis custom dengan gaya garisan yang sama | Konsisten, ringan, bebas lesen |
| **Colour palette** | Charcoal `#1F1F1F` (panel/teks), Warm white `#FAF7F2`, Greige `#CFC6BB` (padan dinding), aksen kuning `#FFD43B`; merah hanya untuk CTA (selaras dengan outro sedia ada) | Diambil daripada rumah itu sendiri (fasad putih, bumbung dan kerangka hitam, dinding beige) |
| **Text animation** | Label ruang: slide-up 12 px + fade 0.25 s, ease out. Ukuran: count-up nombor 0.6–0.8 s. Stat card: stagger 0.08–0.1 s. Keluar: fade 0.15 s | Kemas dan profesional, tidak mengganggu footage |
| **Motion graphics** | Garisan ukuran (dimension line) beranimasi melintang ruang pada shot statik; stat card intro; mini pelan lantai (jika klien beri pelan); progress bar bab di atas | Paparkan maklumat teknikal secara visual |
| **Video effects** | Stabilisasi pada segmen goyang; directional blur pada whip transition; glow halus pada chandelier; tiada light leak berat | Footage bersih, jadi kesan minimum mengekalkan rupa premium |
| **Transition style** | Whip/whoosh (gunakan whip pan sedia ada), "door reveal" melalui bingkai pintu, match-cut berasaskan arah gerakan. Elak dissolve panjang | Satu take dan banyak pintu sesuai untuk transition berasaskan gerakan |
| **Speed ramp curves** | Laluan: ease-in-out cubic 1.0×→3–4×→1.0× (ramp 0.3–0.5 s). Reveal: mendarat pada 1.0–1.1× dan tahan 1.5–3 s. Elak lompatan tanpa ease (seperti pada 30.85 s dan 197.5 s sekarang) | Rasa sinematik; ruang penting mudah dihayati |
| **Background music** | Muzik moden ringan (pop/house akustik) ~100–115 BPM untuk intro (di-duck −18 hingga −20 dB di bawah suara), naik ke ~118–124 BPM semasa tour untuk sync ramp. **Mesti berlesen/royalty-free** | Bahagian tour kini senyap sepenuhnya; muzik beri tenaga dan ritma |
| **Sound effects** | Whoosh (ramp/whip), pop lembut (label dan ikon), klik/tick (counter nombor), bunyi pintu ringan (door reveal). Tahap rendah | Menyokong motion graphics tanpa bising |
| **Colour correction** | Naikkan exposure dan whites ~+0.2–0.3 EV, neutralkan white balance (luar terlalu sejuk), saturasi +10–15%, contrast sederhana. Langit mendung boleh dicerahkan sedikit, tetapi **sky replacement tidak dicadangkan** (menyerupai mengubah realiti hartanah) | Dalaman kini nampak kelabu/pudar; rumah putih dan beige akan nampak lebih bersih dan cerah |
| **Social media safe zones** | Teks penting dalam x 90–990 dan y 288–1536. Elak lajur kanan bawah (x > 900, y > 1100) kerana butang TikTok/IG. Subtitle tidak lebih rendah daripada y ~1400 | Mengelak teks dilindung UI platform |
| **Final duration** | **Versi utama: 2:00–2:30** (dari 3:32.7). Kekalkan semua ruang; potong pengulangan dan laluan. **Pilihan versi pendek: 45–60 s** untuk TikTok/Reels | Retention lebih baik. Footage sebenar sudah ~6:15 masa nyata; perlu dipilih, bukan sekadar dilajukan |

---

## 6. QUALITY CONTROL — masalah dan batasan

| # | Isu | Kesan | Cadangan / batasan |
|---|---|---|---|
| 1 | **VFR** (25 / 42.6 / 102 / 120 fps dalam satu fail) | Boleh menyebabkan masalah sync dan judder dalam editor/platform | Tukar ke CFR 30 fps semasa edit akhir. Frame asli tetap boleh digunakan untuk re-time |
| 2 | **Audio 17 kbps AAC, mono** | Suara sedikit "pudar", frekuensi atas hilang >12 kHz. **Tidak boleh dipulihkan sepenuhnya** | EQ ringan, de-noise ringan, normalisasi ke −14 LUFS. Jika ada fail audio asal (mic wireless atau rakaman asal), sila beri, kualitinya lebih baik |
| 3 | Tiada audio semasa tour | Bahagian 30.6–212.7 s senyap | Perlu muzik dan SFX. Tiada bunyi asal (contoh pintu dibuka) yang boleh digunakan |
| 4 | Tiada subtitle dalam fail | Berbeza dengan brief | Tiada batasan burned-in; subtitle boleh dibina bersih. Jika ada versi lain dengan subtitle, sila beri jika mahu dirujuk |
| 5 | Muzik tidak tergabung dengan suara | — | **Baik.** Suara bersih tanpa BGM, jadi muzik baharu boleh dimasukkan dengan bebas |
| 6 | Bahagian presenter satu take dengan kamera bergerak | Potongan filler/jeda akan kelihatan sebagai jump cut | B-roll overlay dan punch-in zoom |
| 7 | Whip pan dan blur: 104–106, 162–164, 212 | Frame kabur | Potong atau jadikan transition |
| 8 | Goyang/mengejut: 50–52, 86–88, 94–96, 98–100, 124–126, 140–142, 192–196 | Kurang profesional | Potong, lajukan atau stabilisasi. Stabilisasi akan crop ~5–10% |
| 9 | Herotan lensa ultra-wide | Presenter di tepi frame kelihatan meregang (contoh 180–196) | Elak shot presenter di tepi frame. Pembetulan lensa akan crop sedikit |
| 10 | Langit mendung dan lantai basah (luar) | Rupa luaran suram | Grade cerah sederhana sahaja; tidak mengubah keadaan sebenar |
| 11 | Video tamat mengejut (212.7 s) | Tiada penutup | Perlu outro/CTA (outro khas Mahligai Idaman boleh digunakan semula jika diluluskan) |
| 12 | Lompatan kelajuan tanpa ease (30.85 s dan 197.5 s) | Terasa kasar | Gantikan dengan ramp berlengkung |
| 13 | Perkataan yang perlu disahkan | "daki/kaki", "dijarikan/dijadikan", "pun/puan", "Okey" (2×), "aa" | Klien atau tim dengar semula sebelum subtitle akhir |
| 14 | Nama ruang belum disahkan | Bilik solat, mini ofis, bilik kucing dan bilik tidur utama tidak dapat dikenal pasti daripada visual | Perlukan senarai ruang dan ukuran daripada klien |
| 15 | Nombor 2,928 kaki persegi | Disebut presenter sahaja | Perlu disahkan dengan spesifikasi rasmi sebelum dipaparkan sebagai grafik |

---

### Maklumat yang diperlukan untuk Phase 2
1. Nama setiap ruang, dipadankan dengan label sementara A–H (contoh: "Bilik B = bilik solat?").
2. Ukuran setiap ruang dan keluasan keseluruhan (sahkan 2,928 kaki persegi).
3. USP, harga/pakej (jika mahu dipaparkan), lokasi, dan nama presenter (jika mahu lower third).
4. Versi akhir yang dikehendaki: versi utama (2:00–2:30), versi pendek (45–60 s), atau kedua-duanya.
5. Fail audio asal (jika ada) dan sahkan sama ada outro khas Mahligai Idaman digunakan.
6. Muzik: ada lagu pilihan berlesen, atau saya cadangkan dari sumber royalty-free.
