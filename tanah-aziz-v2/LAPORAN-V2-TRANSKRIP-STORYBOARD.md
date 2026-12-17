# VIDEO TANAH AZIZ V2 — TRANSKRIP, POTONGAN BERSIH, HOOK & STORYBOARD

**Status:** Perancangan sahaja. Belum ada suntingan, matte atau render. **Menunggu kelulusan.** Hook belum dimuktamadkan.

## 0. Pemprosesan yang telah dibuat (sekali sahaja)
| Langkah | Hasil |
|---|---|
| HDR HLG → SDR BT.709 | `work/mezz_4k_sdr.mp4` (2160×3840, 1841 bingkai) dan `work/proxy_1080_sdr.mp4` (1080×1920 + audio). ±9 min |
| Transkripsi | **Satu** larian Whisper large-v3, cap masa per perkataan → `work/words_v2.json`. ±4.5 min |
| Audio/transkrip V1 | Tidak diguna |

Cap masa Whisper boleh tersasar ±0.3 s. Titik potong muktamad akan dilaraskan pada onset tenaga audio semasa suntingan. Larian Whisper tidak akan diulang.

## 1. ⚠️ Perlu pengesahan anda (dengar klip dalam `renders/semak-audio/`)
| Klip | Masa sumber | Whisper dengar | Data V1 yang disahkan | Isu |
|---|---|---|---|---|
| `B-keluasan.m4a` | 17.2–20.4 | "berkeluasan **1,081** kaki persegi" | **6,081 KPS** | Angka bercanggah. Grafik hanya akan guna 6,081 KPS. Jika presenter memang sebut 1,081, ayat ini perlu dipotong atau angka tidak dipaparkan |
| `C-pantai-jarak.m4a` | 45.0–50.2 | "Pantai Bisikan Bayu dalam *nerah* **100** meter sahaja" | **600 m** | Angka bercanggah. Jika bukan "600", cadangan: potong angka dan kekalkan "berdekatan dengan Pantai Bisikan Bayu" |
| `D-jalan-500m.m4a` | 50.4–56.7 | "*kaos* ni tu adalah *kaos batas*, dan dalam 500 meter sahaja. Besar tuan puan" | Jalan Utama Tok Bali 500 m | Tidak jelas apa yang 500 m (jalan utama?) |
| `A-pembuka-musim.m4a` | 0.0–3.9 | "Musim-musim *boleh dua belah* ni" | — | Kemungkinan "bulan dua belas" (musim tengkujuh) |
| `E-kanan-kiri.m4a` | 57.0–65.6 | kanan → Masjid Kuala Semerak, kiri → PETRON Semerak | Masjid 1 km, PETRON 1.5 km | Tiada jarak disebut; arah tunjuk tangan sepadan dengan ucapan |
| `F-penutup.m4a` | 69.6–72.2 | "Cepat *pengen* habis sekarang tuan puan, jom!" | — | Kemungkinan "cepat sebelum habis" |

## 2. Transkrip V2 (cap masa sumber)
Bacaan Whisper yang salah dibetulkan dalam [kurungan]; *condong* bermaksud belum pasti.

| # | Masa | Transkrip |
|---|---|---|
| 1 | 0.09–3.42 | Musim-musim [*bulan dua belas*] ni kat tuan puan, memang kena hadap dengan ujian tuan puan, |
| 2 | 3.42–6.00 | tapi tak apa, hari ni Abe hadap juga ujian pun, |
| 3 | 6.00–6.58 | walaupun ujian, ← **permulaan palsu** |
| 4 | 6.58–8.38 | hari ni Abe nak tunjuk tanah kat tuan puan, |
| 5 | 8.38–10.56 | tanah di Semera[k], Tok Bali tuan puan, |
| 6 | 10.56–13.11 | lot banglo tuan puan, untuk dibina rumah, |
| 7 | 13.11–15.58 | pa[k]e[j] tanah dan bina rumah bersama [Mahligai Idaman], |
| 8 | 15.58–20.14 | di mana tanah ni pun tuan puan, berkeluasan **[1,081 ⚠️]** kaki persegi, |
| 9 | 20.14–25.52 | di mana tuan puan boleh bina rumah bermula 1,400 kaki persegi ke atas dengan [Mahligai Idaman]. |
| 10 | 25.62–26.85 | De[sign] boleh custom, |
| 11 | 26.85–31.90 | di mana harga pa[kej] bermula RM388,000 sahaja dan ke atas tuan puan. |
| 12 | 32.36–32.39 | **Haa,** ← pengisi |
| 13 | 32.39–34.64 | [*kawasan*] ni comel tuan puan, ~~tuan puan~~ boleh tengok, ← ulangan |
| 14 | 35.20–38.36 | tanah ni bersebelah[an] dengan pa[dang] bola tuan puan, |
| 15 | 38.36–38.71 | **haa,** ← pengisi |
| 16 | 38.71–40.40 | anak-anak boleh main bola, |
| 17 | 40.40–42.90 | dan dah ada [*akses jalan tar*] tuan puan. |
| 18 | 42.90–43.22 | **Haa,** ← pengisi |
| 19 | 43.22–45.10 | dan satu lagi paling best ialah, |
| 20 | 45.10–50.10 | tanah ni berdekatan dengan Pantai Bisik[an] Bayu, dalam *[?]* **[100 ⚠️]** meter sahaja, |
| 21 | 50.10–50.55 | **haa tu,** ← pengisi |
| 22 | 50.55–54.98 | [*kawasan/jalan*] ni tu adalah [*?*], dan dalam 500 meter sahaja. |
| 23 | 55.62–56.65 | Besar tuan puan, |
| 24 | 56.65–57.02 | **haa,** ← pengisi |
| 25 | 57.02–61.38 | kalau tuan puan sebelah kan[an], akan jumpa Masjid Kuala Semer[ak], |
| 26 | 61.38–65.56 | di mana kalau ke kiri, akan jumpa P[ETRON] Semer[ak] tuan puan. |
| 27 | 65.98–66.08 | **Haa,** ← pengisi |
| 28 | 66.08–67.87 | memang tanah ni comel tuan puan, |
| 29 | 67.87–68.22 | **haa,** ← pengisi |
| 30 | 68.22–69.70 | so, apa tunggu lagi? |
| 31 | 69.70–72.00 | Cepat [*sebelum*] habis sekarang tuan puan, jom! |

### Pengisi, ulangan, jeda dan permulaan palsu
| Jenis | Masa sumber | Tindakan cadangan |
|---|---|---|
| Pengisi "Haa" ×7 | 32.36, 38.36, 42.90, 50.10 ("haa tu"), 56.65, 65.98, 67.87 | Buang semua (±2.4 s) |
| Permulaan palsu | 6.00–6.58 "walaupun ujian," | Buang |
| Ulangan | 33.74–34.28 "tuan puan" (kali ke-2) | Buang |
| Ayat bertindih | 3.86–6.00 "hari ni Abe hadap juga ujian pun" | Buang (bertindih dengan ayat 1) |
| Jeda > 0.4 s | 13.16 (0.40), 31.92 (0.40), 34.60 (0.57), 45.25 (0.52), 53.19 (0.62), 57.81 (0.43), 60.73 (0.50), 65.57 (0.40), 68.60 (0.48), 69.75 (0.51) | Pendekkan kepada 0.20–0.30 s, kecuali jeda dramatik sebelum "apa tunggu lagi?" |
| Ekspresi Kelantan | "tuan puan", "comel", "Abe", "paling best", "jom" | **Dikekalkan** |
| "tuan puan" | 21 kali | Kekal (gaya presenter); hanya ulangan berganda dibuang |

## 3. Cadangan potongan bersih
**Pilihan B (disyorkan): kekalkan pembuka musim, dipendekkan.**
> "Musim-musim bulan dua belas ni kat tuan puan, memang kena hadap dengan ujian tuan puan, tapi tak apa, ‖ hari ni Abe nak tunjuk tanah kat tuan puan, tanah di Semerak, Tok Bali tuan puan, lot banglo tuan puan, untuk dibina rumah, pakej tanah dan bina rumah bersama Mahligai Idaman, di mana tanah ni pun tuan puan, berkeluasan 6,081* kaki persegi, di mana tuan puan boleh bina rumah bermula 1,400 kaki persegi ke atas dengan Mahligai Idaman. Design boleh custom, di mana harga pakej bermula RM388,000 sahaja dan ke atas tuan puan. ‖ Kawasan ni comel tuan puan, ‖ boleh tengok, tanah ni bersebelahan dengan padang bola tuan puan, ‖ anak-anak boleh main bola, dan dah ada akses jalan tar tuan puan. ‖ Dan satu lagi paling best ialah, tanah ni berdekatan dengan Pantai Bisikan Bayu, dalam 600* meter sahaja, ‖ [ayat 22–23*] ‖ kalau tuan puan sebelah kanan, akan jumpa Masjid Kuala Semerak, di mana kalau ke kiri, akan jumpa PETRON Semerak tuan puan. ‖ Memang tanah ni comel tuan puan, ‖ so, apa tunggu lagi? Cepat sebelum habis sekarang tuan puan, jom!"

(‖ = titik potong; * = bergantung pada pengesahan Seksyen 1)

| Simpan | Masa sumber | Tempoh |
|---|---|---|
| K1 | 0.09–3.86 | 3.77 |
| K2 | 6.58–31.90 | 25.32 |
| K3 | 32.39–33.74 | 1.35 |
| K4 | 34.28–38.36 | 4.08 |
| K5 | 38.71–42.90 | 4.19 |
| K6 | 43.22–50.10 | 6.88 |
| K7 | 50.55–56.65 | 6.10 (bergantung pengesahan) |
| K8 | 57.02–65.56 | 8.54 |
| K9 | 66.08–67.87 | 1.79 |
| K10 | 68.22–72.00 | 3.78 |

**Pilihan A:** buang pembuka musim (K1), mula terus pada "Hari ni Abe nak tunjuk tanah…". Rentak lebih laju, tetapi kehilangan sentuhan peribadi.

## 4. Sudut pemasaran terkuat
**"Lot banglo keluarga di Semerak: sebelah padang bola, dekat pantai, pakej tanah + rumah dari RM388,000, design boleh custom."**

Ucapan V2 menekankan perkara yang tidak ada dalam V1:
- padang bola bersebelahan ("anak-anak boleh main bola"),
- akses jalan tar,
- arah ke masjid (kanan) dan PETRON (kiri).

Jadi V2 sesuai dengan sudut **keluarga dan gaya hidup**, berbanding V1 yang berfokus pada lokasi dan spesifikasi.

## 5. Lima hook dua baris (belum dimuktamadkan)
| # | Baris 1 | Baris 2 | Asas dalam ucapan |
|---|---|---|---|
| 1 ⭐ | LOT BANGLO SEBELAH PADANG BOLA | DI SEMERAK, TOK BALI | Ayat 5, 6, 14 |
| 2 | TANAH + RUMAH DI TOK BALI | BERMULA RM388,000 | Ayat 7, 11 |
| 3 | TANAH SEBELAH PADANG BOLA, | PANTAI PUN DEKAT! | Ayat 14, 20 |
| 4 | MUSIM HUJAN PUN ABE TURUN, | SEBAB LOT NI MEMANG COMEL! | Ayat 1–2, 28 (Pilihan B sahaja) |
| 5 | NAK BINA RUMAH IDAMAN DI TOK BALI? | DESIGN BOLEH CUSTOM! | Ayat 9, 10 |

Cadangan saya: **#1** (paling unik berbanding V1) atau **#2** (paling jelas dari segi harga).

## 6. Storyboard (Pilihan B; masa output anggaran)
| # | Output | Ucapan (sumber) | Visual | Teknik |
|---|---|---|---|---|
| 1 | 0.0–3.8 | K1 "Musim-musim… tapi tak apa," | Drone **1A84 0–3.5 s** (belum diguna V1): hampiran ke kawasan lot di bawah langit mendung. HOOK editorial rata kiri, kinetik per perkataan | Pendedahan drone sinematik, tipografi kinetik |
| 2 | 3.8–7.8 | "hari ni Abe nak tunjuk tanah… Semerak, Tok Bali tuan puan," | Presenter (sumber 6.6–10.6), punch-in 1.25× dari 4K. "SEMERAK, TOK BALI" gergasi di langit, **di belakang** presenter | Zum keyframe, teks di belakang presenter |
| 3 | 7.8–12.8 | "lot banglo… bersama Mahligai Idaman," | **Skrin pisah dinamik**: atas presenter (potongan ketat 4K), bawah drone **1836 1.7–4.3 s** (belum diguna V1). Pembahagi bergerak mengikut rentak. "TANAH + RUMAH" | Skrin pisah dinamik |
| 4 | 12.8–17.4 | "di mana tanah ni pun… berkeluasan 6,081 KPS," | Presenter berpusing dan menunjuk (pan laju sumber 16–18 s) → **whip-pan** ke drone **4B3E 0–3.6 s** skrin penuh. **Dinding cahaya 3D** naik dari 5 bucu sempadan (data jejak V1). "6,081 KPS" terbaring atas lot (2.5D) | Whip-pan, sempadan dinding cahaya dijejak tanah, tipografi ruang 2.5D |
| 5 | 17.4–22.8 | "boleh bina rumah bermula 1,400 KPS… Mahligai Idaman." | Presenter separuh badan (sumber 20–25). Tipografi editorial rata kiri "RUMAH BERMULA / 1,400 KPS" (tiada kad terapung) | Tipografi kinetik/editorial |
| 6 | 22.8–29.1 | "Design boleh custom… RM388,000 sahaja…" | Presenter punch-in perlahan 1.0→1.12. **"RM388,000" gergasi di langit di belakang presenter**; "DESIGN BOLEH CUSTOM" kinetik kecil | Teks di belakang presenter, zum keyframe |
| 7 | 29.1–34.5 | "Kawasan ni comel… bersebelahan dengan padang bola" | Presenter menunjuk ke kiri skrin (sumber 36–39) → **B-roll kontekstual**: potongan 4K ke tiang gol dalam footage V2 sendiri (bukan stok) | B-roll kontekstual, pemadanan gerakan |
| 8 | 34.5–38.7 | "anak-anak boleh main bola, dan dah ada akses jalan tar" | Presenter; label editorial "PADANG BOLA · SEBELAH LOT" / "AKSES JALAN TAR". Pilihan: **JU 3.75–5.0 s** (satu-satunya julat JU belum diguna) untuk "jalan tar" | Tipografi kinetik |
| 9 | 38.7–45.6 | "satu lagi paling best… Pantai Bisikan Bayu, 600 m" | Pan laju sumber 44–46 s → **padanan gerakan** ke drone **144FC 2.6–6.1 s** (laut di ufuk; V1 guna 0–2.6 sahaja). "PANTAI BISIKAN BAYU · 600 M" | Padanan gerakan, drone sinematik |
| 10 | 45.6–51.7 | ayat 22–23 (500 m) | Syot jalan lurus panjang, badan penuh. **"500 M" terbaring atas permukaan jalan** menjauh ke titik lenyap; presenter berdiri di hadapan teks (matte) | Tipografi ruang 2.5D (satah jalan dijejak) |
| 11 | 51.7–60.2 | "kalau sebelah kanan… Masjid… ke kiri… PETRON" | Syot jalan yang sama. Label ikut arah tangan presenter: kiri skrin "MASJID KUALA SEMERAK · 1 KM", kanan skrin "PETRON SEMERAK · 1.5 KM". Muncul tepat ketika tangan diangkat | Tipografi kinetik dengan arah sebenar ucapan |
| 12 | 60.2–62.0 | "memang tanah ni comel tuan puan," | Drone **DJI 7.6–9.4 s** (belum diguna V1), gred D-Log baharu, push-in perlahan. "COMEL!" | Drone sinematik |
| 13 | 62.0–65.8 | "so, apa tunggu lagi? Cepat… jom!" | Presenter jalan panjang, punch-in 1.3× dari 4K. "APA TUNGGU LAGI?" di langit di belakang presenter; CTA aksen merah jenama | Teks di belakang presenter, CTA |

Gaya: Montserrat Black/ExtraBold/SemiBold; putih #FFFFFF; kuning #FFC83D untuk angka penting dan sempadan; merah jenama hanya pada CTA. Tiada kad maklumat terapung seperti V1. Subtitle dalam zon selamat.

## 7. Semakan silang garis masa V1 (V4.1 akhir) — pembetulan
Saya telah menyemak `data/f2_render.py` V1 (SHOTS + panel):

| Klip | Julat yang diguna V1 | Belum diguna | Guna dalam V2 |
|---|---|---|---|
| 1A84 | — | **0–3.5 s** (sebelum asap) | Syot 1 |
| 144FC | 0–2.6 | **2.6–6.1** | Syot 9 |
| 1836 | 0–1.68 | **1.68–4.33** | Syot 3 |
| DJI | 0–5.52, 5.60–7.56 | **7.56–9.37** | Syot 12 |
| JU | 0–3.75 (0.75×), 5.0–7.56 | **3.75–5.0** | Syot 8 (pilihan) |
| 4E71 | 0.05–6.97 | 6.97–7.45 sahaja | Tidak diguna |
| **4B3E** | **0–4.88 (panel kecil dipotong) + 3.6–7.76 skrin penuh** | Tiada julat yang benar-benar baru | Syot 4: 0–3.6 s **skrin penuh** (V1 hanya papar sebagai panel kecil), dengan rawatan dinding cahaya baharu |

**Pembetulan:** penilaian sebelum ini menyatakan 4B3E 0–3.6 s "belum diguna V1". Itu tidak tepat, kerana julat itu muncul dalam panel kecil V1 (14.28–19.16 s). Ia satu-satunya klip dengan data sempadan yang disahkan, jadi saya cadang guna semula data jejaknya dengan rawatan visual berbeza.

Tiada drone dibalikkan masa dan tiada ciri geografi diubah.

## 8. Segmen untuk setiap teknik
| Teknik | Segmen sumber | Matte baharu? |
|---|---|---|
| Rentak dinamik | Seluruh EDL | — |
| Pembingkaian & zum keyframe | 6.6–10.6, 26–32, 68–72 | — |
| Tipografi kinetik | Syot 1, 5, 8, 11, 12 | — |
| Teks di belakang presenter | 6.6–10.6, 25.6–31.9, 68.2–72.0 | Ya (±14 s) |
| Tipografi ruang 2.5D | Jalan 50.5–65.6 (+ 4B3E dengan homografi V1) | Ya (±15 s, presenter menghalang teks atas jalan) |
| Skrin pisah dinamik | 10.6–15.6 + 1836 | — |
| Sempadan dinding cahaya 3D | 4B3E 0–3.6 (data V1) | — |
| Whip-pan | Sumber 15.6–18 → 4B3E | — |
| Padanan gerakan | Sumber 44–46 → 144FC | — |
| Drone sinematik | 1A84, 144FC, 1836, DJI | — |
| B-roll kontekstual | Tiang gol (potongan 4K), JU 3.75–5.0 | — |

Jumlah matte baharu: **±29 s (±725 bingkai)**, hanya pada segmen di atas. Anggaran ±4 min.

## 9. Anggaran tempoh akhir
| Versi | Tempoh |
|---|---|
| **Pilihan B** (disyorkan) | **±64–66 s** |
| Pilihan A (tanpa pembuka musim) | ±60–62 s |
| Jika ayat 22–23 dibuang | tolak ±6 s |

## 10. Kelulusan diperlukan
1. Sahkan angka dalam klip audio Seksyen 1: keluasan (6,081?), jarak pantai (600 m?) dan maksud ayat 22 (500 m apa?).
2. Pilihan B (kekalkan pembuka musim, dipendekkan) atau Pilihan A?
3. Pilih satu hook daripada Seksyen 5, atau minta variasi.
4. Storyboard Seksyen 6 diluluskan?
5. CTA: presenter V2 tidak sebut "PM". Boleh guna "JOM, PM ABE SEKARANG!" sebagai teks CTA, atau hanya "APA TUNGGU LAGI? JOM!"?
