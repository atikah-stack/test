# TANAH AZIZ V4 — KUALA SEMERAK, TOK BALI · Laporan Pratonton

**Arah kreatif:** *Lifestyle Cinematic Real Estate + Architectural Motion Graphics*. Kisahnya ialah lari daripada jem bandar ke ketenangan pantai, lalu menjadikan rumah impian satu realiti.
**Projek berasingan:** `tanah-aziz-v4/`. V1 (`tanah-aziz/`), V2 (`tanah-aziz-v2/`) dan V3 (`tanah-aziz-v3/`) tidak diubah.
**Pratonton:** `renders/TA-V4-PRATONTON-720x1280-30fps.mp4` (H.264, 720×1280, 30 fps, AAC 48 kHz). Video tidak di-commit.
**Status:** menunggu kelulusan sebelum eksport akhir 1080×1920.

---

## A. Bahan mentah & analisis

| Perkara | Nilai |
|---|---|
| Presenter V4 (Drive `1osw5vfh…`) | `assets/src/raw-presenter-v4.mov`: HEVC 1080×1920, ~59.98 fps, BT.709, AAC 44.1 kHz stereo, **106.54 s** |
| Transkripsi | whisper.cpp large-v3, **satu laluan sahaja**, dicache dalam `work/whisper_v4.json` (log: `work/whisper_v4.log`) |
| Peta tenaga | `work/db10.npy` (10 ms) + peta frikatif /s/ `work/fric.npy` untuk menyemak titik potong dan sebutan angka |
| Matte presenter | RVM resnet50 (model V1), hanya untuk julat hook, emosi, gerak isyarat dan CTA. Disimpan dalam `work/matte/` dan digunakan untuk mengukur kedudukan kepala serta mengaudit pertindihan |

**Pembetulan pendengaran Whisper (dialek Kelantan).** Makna tidak diubah. Semua dibuat berdasarkan bukti akustik dan maklumat rasmi:
- "hot jam" = *hok jem* (yang jem)
- "patah" = *pantai*
- "SS Jalan Star" = *jalan tar*
- "besuk" = *Besut*
- "punggu" = *tunggu*
- "pingin abis" = *PM Abe*
- "dikelapi" = *dikelilingi*
- "1981" = **6,081**: tiada /s/ selepas "berkeluasan" dan ada satu /s/ di hujung ("…satu"), corak yang sama seperti V3.
- "1000 peratus" = **1,400** ("seribu empat ratus").
- "900" = **600**: tiada /s/ awal "sembilan" dikesan pada kedua-dua sebutan (31.0 s dan 37.4 s). /s/ dalam "Bisikan" dan "seribu" dikesan dengan jelas di kawasan sama. Kesimpulan ini sama seperti V3: ucapan ialah "enam ratus".

## B. Potongan bersih (fasa 1): 106.54 s → **69.12 s**

Setiap sempadan diletakkan dalam jeda sebenar (< −45 dB) atau dalam tutupan konsonan yang disahkan dengan analisis spektrum 5 ms. Fade 15 ms digunakan pada setiap sambungan. Suara asal dikekalkan pada 1.0x tanpa regangan masa.

| Output (s) | Sumber (s) | Dialog |
|---|---|---|
|  0.00– 4.47 |   0.15–  4.62 | Pernah tak tuan puan terfikir nak lari daripada kawasan bandar yang jem? |
|  4.47– 6.36 |   6.34–  8.24 | Memang duduk hadap jem. |
|  6.36– 7.57 |   9.20– 10.41 | Nak cari ketenangan, |
|  7.57–11.12 |  13.13– 16.68 | biarlah ada waktu untuk healing, boleh pergi pantai ke apa. |
| 11.12–19.95 |  18.05– 26.88 | Jom saya realisasikan impian tuan puan tu menjadi realiti tuan puan. Haa, di mana kat sini saya ada satu lot banglo tuan puan di Semerak, Tok Bali. |
| 19.95–25.21 |  27.14– 32.40 | Di mana tanah ni tuan puan, dekat sangat je dengan Pantai Bisikan Bayu tuan puan, 600 meter je. |
| 25.21–33.72 |  42.00– 50.51 | Hanyalah 500 meter sahaja daripada jalan besar tuan puan. Jadi tanah yang saya nak tunjuk ni kat sini tuan puan, haa tanah ni berkeluasan 6,081 |
| 33.72–36.26 |  51.90– 54.45 | kaki persegi tuan puan. Haa, |
| 36.27–39.61 |  55.45– 58.80 | boleh bina rumah di atas tanah ni dengan keluasan bermula |
| 39.61–44.83 |  59.05– 64.26 | 1,400 kaki persegi dan ke atas. Design tuan puan boleh custom tuan puan. |
| 44.83–49.55 |  66.50– 71.22 | Harga pakej bermula RM388,000 dan ke atas tuan puan. |
| 49.55–59.40 |  77.40– 87.25 | Sebelah ni dah ada padang bola tuan puan, dan dah ada jalan tar tuan puan. Haa, keluar je daripada jalan besar, ke kanan ada Masjid Kuala Semerak, |
| 59.40–62.12 |  87.68– 90.40 | ke kiri ke Besut ni ada pula Petron Semerak. |
| 62.12–63.44 |  92.00– 93.33 | Haa, so apa lagi tuan puan tunggu? |
| 63.44–66.15 |  94.29– 97.00 | Dah tu duduk kat bandar, meh kita duduk kat kawasan pantai pula. |
| 66.15–69.12 | 102.78–105.75 | Haa, so berminat, boleh PM Abe sekarang! |

### Dialog yang dibuang

| Sumber (s) | Dibuang | Sebab |
|---|---|---|
| 4.62–6.34 | "lama dah duduk dekat bandar tuan puan kan," | Ulangan "bandar" |
| 8.24–9.20 | "hadap ke apa," | Pengisi |
| 10.41–13.13 | "kalau nak carilah tanah dekat ni, pantai ke apa ke," | Ayat tergantung; "pantai ke apa" diulang selepas itu |
| 16.68–18.05 | "tak apa tuan puan," | Pengisi |
| 32.40–42.00 | "daripada Pantai Bisikan Bayu tu kat sini tuan puan, situ Pantai Bisikan Bayu tuan puan, haa 600 meter sahaja, dan tak jauh pun daripada jalan besar tuan puan," | Ulangan nama pantai dan jarak |
| 50.51–51.90 | "kaki persekitaran." | Sebutan tersalah, kemudian dibetulkan oleh presenter ("kaki persegi") |
| 54.45–55.45 | senyap 1.0 s | Jeda |
| 58.80–59.05 | jeda 0.25 s sebelum "1,400" | Dipendekkan |
| 64.26–66.50 | "haa jangan risau, di mana harga bermula," | Permulaan palsu; diganti dengan ayat lengkap "Harga pakej bermula…" |
| 71.22–77.40 | "Haa cantik tuan puan, tanah ni di mana tanah ni juga dikelilingi dengan… dah ada dah," | Permulaan palsu yang tidak lengkap |
| 87.25–87.68 | jeda 0.4 s | Dipendekkan |
| 90.40–92.00 | "tuan puan." | Ekor berulang |
| 93.33–94.29 | "dah dah" | Gagap |
| **97.00–102.78** | **"Jangan risau, tak risau lah pasal ombak apa tu, tak ada ombak, ombak tak ada mari kawasan sini tuan puan."** | **Kenyataan tidak disokong tentang ombak (dibuang seperti diarahkan)** |

## C. Aset (fasa 2): semua aset produksi sebenar

Tiada stok, tiada AI, tiada rakaman rujukan dan tiada imej rujukan yang dimasukkan dalam garis masa.

| Babak | Aset | Nota |
|---|---|---|
| Lifestyle "ketenangan" | `pantai-udara-v3.jpg` (DJI 2427×4314) | Rapat pada laut dan hutan ru (zum 1.95–2.05, resolusi asli, tajam) |
| Lifestyle "healing" | Dron V1 `144FC4FD` (0.6 s+, 0.8x) | Pembingkaian rapat 1.62→1.50. *Nota: `pantai-video-v3.mov` ialah klip yang sama dengan `144FC4FD`* |
| Lokasi | Dron V1 `183605CB` | **Belum digunakan dalam V3.** Establishing ke arah darat dan bukit |
| 600 M | `pantai-udara-v3.jpg` | Pembingkaian **lebar** (kampung → laut), berbeza daripada babak lifestyle |
| 500 M | V1 `jalan-utama-ke-tanah.mov` (4.1 s+) | Jalan berturap sebenar (bukan tanah berpasir). **Tiada surihan laluan**, kerana laluan tidak disahkan |
| Sempadan + seni bina | Dron V1 `4B3E` + jejak homografi V1 (`VF_copy_4B3E.npy`, poligon GCP) | Sempadan PT 9324 dijejak setiap bingkai |
| Padang bola | Dron V1 `4E71482E` (2.6 s+) | **Belum digunakan dalam V3** |
| Jalan tar | `padang-bola-v3.mov` 6.55 s+ | Bahagian jalan tar aras tanah. **V3 hanya menggunakan 0.3–2.7 s (tiang gol)** |
| Kejiranan | `kejiranan-v3.jpg` | Pembingkaian baharu (bahagian tengah dan atas, zum 1.18→1.28) |
| Imbas semula pantai | `pantai-udara-v3.jpg` resolusi tinggi | Rapat pada laut (zum 2.05) |

## D. Papan cerita sebenar (output)

| Masa | Babak | Grafik / pergerakan |
|---|---|---|
| 0.00–4.47 | **Hook** atas kepala | "TAK PENAT KE / HADAP **JEM?**" (putih) + "JOM DUDUK / DEKAT PANTAI!" (kuning #FFC83D, 85/72 = **18% lebih besar**). Montserrat Black, pusat X=540, 0°, pop skala, tolak masuk digital 1.04→1.10. "JEM?" pop berasingan dan berdenyut tepat pada sebutan "jem" (3.95 s) |
| 4.47–6.36 | Presenter | Punch-in 1.16→1.19 menutup potongan lompat |
| 6.36–11.12 | **Lifestyle / healing** | Peralihan zum-tembus. Foto pantai → dron pantai. Tipografi halus "KETENANGAN", "HEALING" (fokus masuk). Ambien ombak |
| 11.12–15.87 | **Emosi** | Potong ke presenter dengan punch-in 1.22→1.10. "IMPIAN / JADI REALITI" atas kepala, selari dengan "impian" dan "realiti" |
| 15.87–20.76 | **Lokasi** | *Whip* ke atas ke dron establishing. Ikon pin Lucide (pop + denyut), "KUALA SEMERAK / T O K  B A L I". Ikon pada tajuk sahaja; **tiada pin pada peta** |
| 20.76–25.21 | **600 M** | Larut silang ke foto udara lebar. "— PANTAI BISIKAN BAYU" + kaunter **0→600 M** mendarat pada "600 meter" |
| 25.21–28.55 | **500 M** | Tolak ke kiri ke jalan berturap. "— JALAN UTAMA TOK BALI" + kaunter **0→500 M** |
| 28.55–36.26 | **Sempadan PT 9324** | *Dive* ke dron atas-bawah. Poligon kuning dilukis dengan cahaya dan isian lutsinar pada "kat sini". "PT 9324", "— KELUASAN TANAH", kaunter **0→6,081 KPS**, "565 m²" |
| 36.26–44.83 | **Transformasi seni bina** | Mod blueprint (nyahtepu + tona biru) → grid 2 m → garis tapak + anjakan putus-putus + tanda sudut → kamera condong → wireframe 3D generik. "RUMAH BERMULA / **1,400 KPS** / & KE ATAS". Penafian **"ILUSTRASI KONSEP SAHAJA — BUKAN PELAN BINAAN YANG DILULUSKAN"**. Tiada bilik dan tiada dimensi |
| 43.10–44.83 | Design custom | "DESIGN BOLEH / **CUSTOM**" pada "custom". Bumbung bertukar gable → hip → rata |
| 44.83–49.55 | **Harga** | Kabur ke latar gelap + grid. "PAKEJ BINA RUMAH" / "BERSERTA TANAH" / "HARGA BERMULA" / kaunter **RM0 → RM388,000** mendarat pada sebutan. Hentaman terkawal dengan sapuan cahaya nipis |
| 49.55–54.54 | **Kemudahan** | Dron padang bola penuh → skrin belah (garis kuning) dengan jalan tar aras tanah. Ikon Lucide "SEBELAH PADANG BOLA" / "AKSES JALAN TAR" |
| 54.54–62.12 | **Gerak isyarat** | Tolak ke kanan ke presenter. Kad UI terapung "MASJID KUALA SEMERAK 1 KM" (kiri, ikut tangan kanan yang diangkat) dan "PETRON SEMERAK 1.5 KM" (kanan, ikut tangan kiri), di atas paras kepala. Punch-in menutup potongan 59.40 |
| 62.12–66.15 | **Imbas semula** | Larut ke foto kejiranan ("— KEJIRANAN SEDIA ADA") → celup cahaya ke pantai ("— PANTAI BISIKAN BAYU") |
| 66.15–69.12 | **CTA** | Kembali ke presenter. "BERMINAT DENGAN / LOT NI?" (putih) + "PM ABE SEKARANG!" (kuning) atas kepala, pusat, pop, tolak masuk 1.06→1.12. "sekarang" penuh dan pengakhiran semula jadi |

Sembilan jenis peralihan berbeza digunakan: zum-tembus, whip-up, larut silang, tolak kiri, dive, kabur-gelap, tolak kanan, larut, dan celup cahaya. Potongan keras dengan perubahan skala digunakan pada 4.47, 11.12, 49.55 dan 66.15. Setiap potongan lompat dialog berada di bawah B-roll atau ditutup dengan punch-in.

## E. Sari kata (fasa 5)

- Montserrat **Bold (700)** 55 px pada 1080×1920. Fail fon OFL dimuat turun daripada Fontsource ke `assets/fonts/`.
- Huruf ayat, putih dengan kata kunci kuning, bayang halus, **tanpa kotak hitam**.
- Pop-up gaya *sitcom* (skala 0.92→1.0, 0.14 s), maksimum 2 baris, dasar pada y=1445, pusat X=540.
- Nama tempat dan "tuan puan" tidak dipecahkan ke dua baris.
- Pada CTA, tipografi CTA meliputi ucapan tanpa sari kata berganda, mengikut duluan V3 yang diluluskan.

## F. SFX (fasa 6): 60 acara, semua **asli** (disintesis dengan numpy/scipy), tiada muzik

| Kategori | Aras di bawah dialog aktif |
|---|---|
| Aksen (hentaman) | 19.5 dB (± trim) |
| Peralihan (whoosh) | 22.5 dB |
| UI (pop, ping, kaunter, pengesahan) | 24.5 dB |
| Tekstur (pensel, imbasan, kilauan) | 25.5 dB |
| Ambien ombak | 27 dB |

Peta penempatan mengikut brief:
- **Hook:** hentaman lembut + whoosh
- **Pantai:** ambien ombak
- **Peralihan dron:** sapuan udara
- **Lokasi:** ping digital
- **Sempadan:** sapuan surihan
- **Blueprint:** lukisan teknikal (pensel + imbasan)
- **Harga:** hentaman bass terkawal
- **Kad:** pop UI minimum
- **CTA:** loceng pengesahan premium

Pemprosesan:
- **Dialog:** lulus-tinggi 75 Hz (angin dan dengung rendah, tanpa merosakkan ucapan) + mampatan lembut 2.5:1 untuk aras konsisten.
- **Ducking** SFX hingga −6 dB semasa ucapan.
- **Kenyaringan:** dua laluan loudnorm → **−14.0 LUFS**, puncak benar **−1.0 dBTP**.
- Senarai acara dalam `work/sfx_v4_events.json`; skrip dalam `data/v4_sfx.py`.

## G. QC (fasa 7): keputusan diukur pada pratonton akhir

| Semakan | Keputusan |
|---|---|
| Tempoh / format | **69.12 s**, 2,073 bingkai, 720×1280, 30 fps, H.264 + AAC 256k 48 kHz |
| Ucapan terpotong | Semua 15 sambungan berada dalam senyap (−47 hingga −80 dB) atau tutupan konsonan (−24 hingga −34 dB pada hujung bunyi sengau atau vokal, dengan fade 15 ms). Tiada suku kata dibuang |
| Pengisi / ulangan / kenyataan ombak | Dibuang (senarai B) |
| Maklumat hartanah | PT 9324 · Kuala Semerak, Tok Bali · 6,081 KPS / 565 m² · rumah 1,400 KPS & ke atas · design boleh custom · RM388,000 (harga bermula) · 600 M Pantai Bisikan Bayu · 500 M Jalan Utama Tok Bali · Masjid Kuala Semerak 1 KM · Petron Semerak 1.5 KM · sebelah padang bola · akses jalan tar. **Tiada maklumat rekaan, tiada teks pemegang tempat** |
| Liputan sari kata | 10 ms ucapan (> −35 dB) tanpa teks, iaitu permulaan pop CTA. Selebihnya diliputi sepenuhnya |
| Zon selamat (x 60–960 / 1020 atas y 700, y 220–1470) | **0 pelanggaran** daripada 5,213 penempatan sprite yang diaudit (dakwat sebenar) |
| Pemusatan | Semua sari kata dan tipografi bertingkat berpusat tepat pada **X=540**. Putaran dan skew 0° |
| Pertindihan dengan presenter | Hook, IMPIAN, kad MASJID/PETRON dan CTA: **0%** liputan kepala, muka atau tangan (diaudit dengan matte RVM yang ditransformasi) |
| Jejak sempadan | Poligon PT 9324 menggunakan homografi V1 setiap bingkai pada `4B3E` (tiada hanyutan dalam semakan visual) |
| Herotan | Tiada regangan: semua rakaman dan foto menggunakan skala seragam (cover / zum) tanpa tepi kosong |
| Audio | **−14.0 LUFS**, puncak −1.0 dBTP, LRA 1.8 LU. SFX 19.5–27 dB di bawah dialog aktif, dengan ducking |
| Warna / kulit | Gred ringan (kontras +6%, ketepuan +6%). Ton kulit presenter kekal semula jadi |


## H. Had yang masih ada

1. **Tiada rakaman pantai aras tanah** (pasir dan ombak) dalam aset. Babak lifestyle menggunakan foto dan dron udara yang menunjukkan laut di sebalik hutan ru. Klip pantai V3 ialah klip yang sama dengan dron V1 `144FC4FD`.
2. **Jarak "600"**: berdasarkan analisis akustik, sama seperti V3. Sila dengar 23.9 s dalam pratonton. Jika presenter sebenarnya menyebut "sembilan ratus", baris "600 meter je" akan dibuang dan 600 M dipaparkan melalui grafik sahaja.
3. **Laluan ke jalan utama tidak dilukis**, kerana tiada data laluan yang disahkan. Kaunter dan label sahaja dipaparkan.
4. **Wireframe rumah ialah massa generik** (tapak 10×13 m ≈ 1,400 KPS), dengan penafian. Ia bukan reka bentuk sebenar.
5. **Pratonton 720p 30 fps.** Eksport akhir 1080×1920 hanya selepas kelulusan.
