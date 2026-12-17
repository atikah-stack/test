# VIDEO TANAH AZIZ V2 — PRATONTON GERAKAN (DARI JALAN KE TANAH)

**Fail:** `renders/TA-V2-PRATONTON-GERAKAN-720x1280-25fps.mp4` (pratonton 720×1280, 25 fps, x264 fast)
**Tempoh:** **58.56 s** (1464 bingkai). Render akhir 1080×1920 **belum dibuat**; menunggu kelulusan.

## 1. Pembetulan maklumat & potongan (Pilihan A)
| Perkara | Tindakan |
|---|---|
| Pembuka musim tengkujuh | Dibuang. Video bermula terus "Hari ni Abe nak tunjuk tanah…" |
| Keluasan | Semakan akustik (bukan Whisper): tiada bunyi /s/ pada permulaan nombor → "**enam** ribu lapan puluh satu". Ayat dikekalkan; grafik **6,081 KPS** |
| Jarak pantai | Sebutan tidak pasti ("dalam … meter sahaja") **dibuang** dari audio. Grafik memaparkan **600 M** |
| Jalan Utama Tok Bali | Ucapan "500 meter" dikekalkan; grafik **500 M · JALAN UTAMA TOK BALI** |
| Masjid / PETRON | Tiada jarak disebut. Grafik memaparkan **1 KM** / **1.5 KM** |
| Pengisi dibuang | "Haa" pada 32.3, 42.8, 50.4 ("haa tu"), 56.5, 68.0 (sumber) |
| Jeda dipendekkan | 13.3, 34.8, 45.4, 53.3, 58.0, 60.9, 65.7, 68.8, 69.9 (sumber) |
| Dikekalkan | "haa" yang bercantum dengan "anak-anak" (38.4) dan "Haa, memang…" (65.9): tidak dapat dipisah tanpa memotong perkataan |

Audio asli presenter sahaja: −14.5 LUFS, puncak −1.4 dBFS. Setiap titik potong berada dalam senyap (−56 hingga −67 dB), kecuali potongan pada onset perkataan. Tiada muzik dan tiada SFX.

## 2. Garis masa & teknik
| Output | Syot | Teknik |
|---|---|---|
| 0.00–4.00 | **HOOK** "TANAH SEBELAH PADANG BOLA / PANTAI PUN DEKAT!" (Montserrat Black, putih + #FFC83D, 4 s) | Kinetik per perkataan (back-out), punch-out 1.30→1.12, **teks di belakang presenter** (tangan melintas di hadapan) |
| 4.00–6.60 | Drone **1A84 0–2.6 s** (tidak diguna V1) | Drone reveal, push 1.12→1.03→1.10, "LOT BANGLO" editorial + tag lokasi |
| 6.60–8.76 | **Skrin pisah** presenter / drone **1836 1.7–3.9 s** | Pembahagi kuning beranimasi, "PAKEJ TANAH + RUMAH · BERSAMA MAHLIGAI IDAMAN" |
| 8.76–10.44 | Presenter berpusing | **Whip-pan** (anjakan + kabur gerakan) |
| 10.44–13.76 | Drone **4B3E 0–3.3 s**, data sempadan V1 | Masuk dengan whip; **dinding cahaya 3D** naik dari bucu; **"6,081 KPS" terbaring atas lot (2.5D)**; PT 9324 · 565 m² |
| 13.76–18.72 | Presenter | Punch-in pada "1,400" (1.03→1.16), anjakan kedudukan; "RUMAH BERMULA **1,400** KPS KE ATAS" rata kiri |
| 18.72–25.24 | Presenter | "DESIGN BOLEH CUSTOM" kinetik; punch-out → punch-in 1.20 pada harga; **"RM 388,000" di belakang presenter** |
| 25.24–27.24 | Presenter ("Kawasan ni comel") | Syot bernafas, 1.14→1.18 |
| 27.24–30.60 | Presenter menunjuk ke kiri skrin | "SEBELAH / PADANG BOLA" masuk dari arah tunjuk |
| 30.60–34.96 | Presenter → **skrin pisah pepenjuru** dengan drone **JU 3.75–5.0 s** (0.54×) | "ANAK-ANAK MAIN BOLA"; "DAH ADA AKSES JALAN TAR" condong mengikut pembahagi |
| 34.96–37.32 | Presenter | Punch-in berterusan 1.0→1.30, "PALING BEST", whip sebenar kamera |
| 37.32–39.76 | Drone **144FC 2.6–5.0 s** (V1 guna 0–2.6) | **Match motion** dari whip; "PANTAI BISIKAN BAYU **600 M**" |
| 39.76–45.08 | Jalan panjang | Punch-out 1.24→1.0; **"500 M" + "JALAN UTAMA TOK BALI" terbaring atas jalan (2.5D, dijejak tanah)**, dilindungi kaki presenter |
| 45.08–53.16 | Jalan panjang | Papan tanda bertiang 2.5D ikut arah tangan: **MASJID KUALA SEMERAK 1 KM** (kiri skrin = kanan presenter), **PETRON SEMERAK 1.5 KM** (kanan skrin = kiri presenter); punch 1.14/1.0/1.0→1.06 |
| 53.16–55.12 | Drone **DJI 7.56–9.3 s** (tidak diguna V1), gred | "TANAH NI COMEL!" |
| 55.12–58.56 | Presenter | Punch 1.30 → 1.46 ("apa tunggu lagi?") → 1.26→1.33; **"APA TUNGGU LAGI?" di belakang presenter**; CTA merah jenama **"JOM, PM ABE SEKARANG!"** |

Identiti V2: tiada kad maklumat terapung seperti V1. Tipografi editorial rata kiri dan teks gergasi digunakan; merah jenama (#D81E3C, disampel daripada logo pada baju) hanya pada CTA. Tiada drone dibalikkan masa.

## 3. Data diguna semula / dijana
| Item | Sumber |
|---|---|
| Sempadan PT 9324 | `../tanah-aziz/work/f1a/VF_copy_4B3E.npy` (V1, tidak dijejak semula) |
| Gred DJI | Kaedah Reinhard V1 |
| Matte presenter baharu | RVM resnet50, **4 julat sahaja** (749 bingkai, ±3 min) |
| Jejak satah jalan | Baharu, KLT + RANSAC homografi (sumber 51.6–65.8 s), presenter dikecualikan dengan matte |
| Tipografi | 80 sprite Playwright (DPR 2) dirender sekali, dianimasikan dengan keyframe dalam Python |
| Presenter | Mezzanine SDR 4K: setiap punch-in diambil daripada 4K (tajam sehingga 2×) |

## 4. QC pratonton
- 720×1280, 25 fps, 1464 bingkai; video = audio = 58.56 s.
- blackdetect, freezedetect (> 0.6 s), silencedetect (> 0.8 s): **tiada**.
- Semua teks dalam x 96–984. Hook pada y ±320–540, dalam zon thumbnail 3:4. Sari kata pada y ±1400–1500.

## 5. Perkara untuk perhatian anda
1. **Sari kata yang masih tidak pasti** (bacaan Whisper; audio tidak diubah): "**Kawasan** ni comel" (25.2 s), "dah ada **akses jalan tar**" (32.6 s), "Cepat **sebelum** habis" (56.4 s).
2. Frasa "[jalan] ni tu adalah …" (39.8–42.4 s) tidak diberi sari kata kerana tidak jelas. Grafik "JALAN UTAMA TOK BALI" dipaparkan di situ.
3. Penghalusan yang dirancang untuk render akhir: semasa whip-pan pertama (10.44–10.7 s), tepi bingkai yang dicerminkan kelihatan di bawah kabur gerakan. Saya akan gantikan dengan peralihan dua-bingkai sebenar.
4. Kepala presenter menutup sedikit bahagian bawah "388,000" hanya ketika dia bergerak ke atas. Angka kekal boleh dibaca.
