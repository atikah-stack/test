# Pn Sharifah — Versi Storytelling House Tour (Pratonton Gerak Penuh)

**Status:** pratonton 1080p (proksi), belum ada master akhir. Revision 03 (`rev03_muzik/`) tidak disentuh dan kekal sebagai projek berasingan.

| Perkara | Nilai |
|---|---|
| Fail | `PREVIEW_STORYTELLING_PN_SHARIFAH_47s.mp4` |
| Format | 1080×1920, 30 fps, H.264 High ~14.7 Mbps, AAC 48 kHz |
| Tempoh | 47.40 s (1,422 bingkai) |
| Suara latar | ElevenLabs, suara **DakStone** (gaya Take B yang diluluskan), model v4, bahasa Melayu |
| Kenyaringan | −14.0 LUFS, puncak −1.5 dBFS |
| Grade | Bright Natural (grade Rev03 diguna semula) |

## 1. Struktur cerita (garis masa)

Suara latar dipotong pada senyap dan **jeda** disisipkan untuk masa komedi dan ketegangan:
- +0.8 s jeda lucu selepas pantun;
- +0.5 s drum-roll selepas "berapa?";
- +0.4 s sebelum harga;
- +1.0 s sambutan selepas "ringgit!".

| TL (s) | Rakaman | Naratif / kapsyen | Animasi |
|---|---|---|---|
| 0.00–4.00 | Drone 88972FAB | "4 BILIK TIDUR, 4 BILIK AIR / SIAP ADA / **BILIK SOLAT!**" | Pop setiap perkataan; BILIK SOLAT! paling besar, kuning, punch |
| 4.00–8.33 | Drone EB095D05 mendekat | "KALI NI KITA SINGGAH DI…" → 📍 Selising, Pasir Puteh / KELANTAN | Ganti teks lancar; pin merah jatuh + riak |
| 8.33–12.60 | Drone 84DCBF4A hadapan | "RUMAH NI BERKELUASAN" **2,324 KPS** | Kiraan naik, mendarat tepat pada sebutan "empat" |
| 12.60–16.20 | IMG_4165 ruang tamu (reveal ramp) | "MASUK-MASUK JE…" → "BUKAN MAIN / **LUAS** / RUANG TAMU DIA!" | LUAS mengembang (tracking terbuka) |
| 16.20–17.50 | IMG_4169 siling | "CUBA TENGOK SILING TU…" | Pop |
| 17.50–19.03 | IMG_4164 chandelier | "SIAP / **CHANDELIER** / LAGI!" | Punch + kilauan halus |
| 19.03–24.03 | IMG_4163 langsir | Pantun serif italik: *Nasi kerabu lauk solok lada, rumah lagu ni berapa agaknya?* | Muncul-naik perlahan; **jeda lucu** dengan bunyi record scratch + "? ? ?" melantun |
| 24.03–27.00 | IMG_4194 reveal dapur | "HAA… YANG NI MESTI ORANG RUMAH / **SUKA!**" | SUKA! bergoyang (playful) |
| 27.00–28.90 | IMG_4193 kabinet | "KABINET DAPUR / **PENUH**" | Punch |
| 28.90–30.30 | IMG_4206 kaunter | "SIAP ADA / **KAUNTER SARAPAN**" | Pop |
| 30.30–32.10 | IMG_4221 bilik tidur | "BILIK TIDUR ADA / **EMPAT**" (saiz besar) | Punch + thump |
| 32.10–33.53 | IMG_4198 bilik air | "BILIK AIR PUN / **EMPAT!**" | Typewriter + ding |
| 33.53–35.57 | IMG_4202 rain shower (slow-mo 0.5×) | "YANG NI SIAP / **RAIN SHOWER**" | Pop |
| 35.57–37.73 | EB095D05 pintu hadapan | "DAH BOLEH AGAK HARGA DIA / **BERAPA?**" | Bergoyang + drum-roll |
| 37.73–39.73 | 02CAB7C5 top-down | "HARGA ASAS BERMULA" | Muncul ikut sebutan |
| 39.73–42.86 | Drone 88972FAB (bookend dengan hook) | **RM384,000** besar kuning | Punch, kilat putih, konfeti, ding; **dibaca 3.08 s** (≥ 2.5 s) |
| 42.96–47.40 | Kolaj 4 jalur: ruang tamu · dapur · bilik tidur · bilik air | "KORANG PALING SUKA / **RUANG MANA?**" | Jalur masuk berselang kiri/kanan, denyut di hujung |

> Masa setiap kapsyen diambil terus daripada **cap masa perkataan** suara latar (`audio/vo_word_timestamps.json`, ASR faster-whisper large-v3) dan dianjak mengikut jeda yang disisipkan.

## 2. Tipografi
- **Fon:** Montserrat ExtraBold/Black (utama), Poppins Bold (lokasi/harga sub), serif italik untuk pantun.
- **Warna:** putih #FFFFFF; satu kata kunci kuning **#FFC83D** bagi setiap frasa.
- **Gaya:** bayang hitam lembut, tiada kotak.
- **Kebolehbacaan:** gradien gelap lembut ditambah *secara automatik* hanya apabila latar terlalu cerah (contohnya bilik air putih dan langsir).
- **Saiz dan zon selamat:** maksimum 3 baris; lebar teks ≤ 930 px dalam zon selamat x 75–1005; kedudukan atas-tengah (y ≈ 440–780), jauh dari rel kanan dan kapsyen TikTok bawah.
- **Kawalan animasi:** tidak setiap perkataan dianimasi besar. Hanya kata kunci menerima punch/typewriter/expand.

## 3. Audio
| Lapisan | Keterangan |
|---|---|
| Suara latar | DakStone (ElevenLabs). HPF 85 Hz, EQ kejelasan +1.5 dB @ 3.2 kHz, mampatan ringan |
| Muzik | **Instrumental asli disintesis** (bukan muzik pihak ketiga): 120 BPM, C–G–Am–F, marimba, bass pluck, kick/clap/shaker. Bahagian "sneaky" semasa pantun, berhenti untuk jeda lucu, drum-roll + pad sebelum harga, chord stab semasa dedah harga, penutup gembira. Tiada vokal |
| Ducking | Muzik turun 11 dB automatik apabila suara latar bercakap |
| SFX | 56 isyarat (`audio/sfx_cues.json`): pop, pin jatuh, tik kiraan, whoosh LUAS, kilauan chandelier, record scratch, boing, thump EMPAT, taip, ding harga, pop konfeti, swish panel |
| Semakan ASR campuran akhir | Semua frasa jelas didengar di atas muzik |

## 4. QC
| Semakan | Keputusan |
|---|---|
| Bingkai / tempoh | 1,422 / 47.400 s ✅ |
| Bingkai hitam | 0 ✅ |
| Bingkai pendua sebenar (sumber beku) | 0 ✅ (14 bingkai beku drone di bawah panel penutup dikesan pada render pertama dan **sudah dibaiki**) |
| Bingkai hampir sama | 0 ✅ |
| Kenyaringan | −14.0 LUFS, puncak −1.5 dBFS ✅ |
| Harga boleh dibaca | 3.08 s ✅ |
| C6A86F1B (KIV) | Tidak digunakan ✅ |
| Bilik solat | Disebut dalam teks hook sahaja; **tiada bilik dilabel sebagai bilik solat** ✅ |
| Dedah harga | Visual eksterior sahaja. Tiada perabot, langsir atau kabinet dalam syot harga ✅ |

## 5. Perkara yang perlu Puan semak / sahkan
1. **Lesen ElevenLabs:** akaun kini pelan **Free**. Pelan percuma biasanya tidak membenarkan penggunaan komersial. Sebelum terbit, naik taraf sekurang-kurangnya ke **Starter**, kemudian jana semula narasi akhir (≈815 kredit) supaya audio dilindungi lesen komersial.
2. **Sebutan:**
   - "Puteh" didengar oleh ASR sebagai "Putih". Ini mungkin hanya normalisasi ASR; sila dengar pada 7.2 s.
   - "lauk solok" kedengaran seperti "laut sonok" (≈20.0 s). Jika perlu dibaiki, hanya baris pantun dijana semula (≈60 kredit) dengan ejaan fonetik.
3. **Tetapan suara:** model v4 tidak menyokong Speed/Style. Stability 35% / Similarity 75% dihantar, tetapi ElevenLabs tidak mengesahkan sama ada ia diguna. Tenaga dan nada dikawal melalui tag emosi ([excited], [playful], [dramatically]…).
4. **Muzik:** muzik ini muzik asli yang disintesis sendiri sebagai *placeholder* bebas hak cipta. Jika mahu muzik yang lebih "produksi", ElevenLabs Music boleh digunakan. Kosnya akan dimaklumkan sebelum menjana.
5. **Harga asas vs kelengkapan:** naratif menyebut "siap chandelier", "kabinet dapur penuh", "siap kaunter sarapan", "siap rain shower". Untuk mengelak salah faham bahawa semua ini termasuk dalam harga asas, dicadangkan teks kecil pada syot harga, contohnya:
   *"Harga asas tertakluk kepada spesifikasi. Kelengkapan dalam video mungkin pakej tambahan."*
   Teks ini **belum dimasukkan**. Perlu kelulusan Puan atas ayat dan fakta sebenar pakej.

## 6. Fail
- `PREVIEW_STORYTELLING_PN_SHARIFAH_47s.mp4`: pratonton gerak penuh
- `CONTACT_SHEET_STORYTELLING.jpg`: 20 bingkai berlabel masa
- `audio/`: VO mentah, VO garis masa (dengan jeda), muzik, SFX, cap masa perkataan, senarai SFX
- `qc/qc_st.json`: data QC
- `tools/`: skrip garis masa, tipografi, render, audio, campuran, QC

Master 4K akhir **belum** dirender.
