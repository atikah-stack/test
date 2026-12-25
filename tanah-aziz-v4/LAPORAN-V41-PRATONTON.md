# TANAH AZIZ V4.1 — Penghalusan Audio Presenter & Potongan Bersih · Laporan Pratonton

**Skop:** penghantaran presenter, kejelasan dialog dan potongan bersih sahaja. Semua grafik, MG, tipografi, overlay, peralihan, rakaman dron, sempadan, blueprint, harga, CTA dan SFX V4 yang diluluskan **dikekalkan**. Hanya masanya diselaraskan semula dengan dialog baharu.

**Fail:**
- `data/v41_edl.py` (EDL baharu), `data/v41_render.py`, `data/v41_sfx.py`.
- V4 (`v4_edl.py`, `v4_render.py`, `v4_sfx.py`, `LAPORAN-V4-PRATONTON.md`) tidak diubah.

**Pratonton:** `renders/TA-V41-PRATONTON-720x1280-30fps.mp4` (H.264, 720×1280, 30 fps). Video tidak di-commit.

**Tempoh:** 69.12 s (V4) → **63.65 s** (V4.1).

**Status:** menunggu kelulusan sebelum eksport akhir 1080×1920.

---

## A. Kaedah

- Transkripsi Whisper V4 dalam cache digunakan semula. Seluruh video tidak ditranskripsi semula.
- Setiap titik potongan diukur terus pada gelombang: tenaga 10 ms, jalur frekuensi 5 ms (rendah/tengah/tinggi) dan peta frikatif /s/.
- Potongan hanya dibuat dalam senyap, atau dalam tutupan konsonan (/t/, /p/, /d/, /b/, /k/). Tiada suku kata atau hujung perkataan dipotong. Fade 15 ms digunakan pada setiap sambungan.
- Suara asal dikekalkan pada 1.0x, tanpa regangan masa, pemampatan jeda buatan atau suara gantian.
- **Semakan "dengar":** setiap segmen dan setiap sambungan disemak dengan transkripsi pendek klip terpencil. Ini menggantikan pendengaran manusia, kerana tiada pembesar suara dalam persekitaran ini. Semakan ini juga mendedahkan beberapa kesilapan dalam V4 yang berpunca daripada masa perkataan Whisper yang tersasar (lihat B).

## B. ⚠️ Kesilapan V4 yang ditemui & dibetulkan

| Sumber (s) | V4 | V4.1 |
|---|---|---|
| 50.51–51.83 | Sebutan **"enam ribu lapan puluh satu"** terbuang. Whisper meletakkan "kaki persekitaran" di situ, sedangkan struktur bunyinya ialah nombor itu | **Dipulihkan.** Kini disebut penuh: "Tanah ni berkeluasan **6,081 kaki persegi**" |
| 90.93–91.28 | **"Semerak"** dalam "Petron Semerak" terbuang (disebut selepas jeda 0.7 s) | **Dipulihkan.** Jeda dipendekkan kepada ±0.2 s, punch-in menutup potongan |
| 93.33–93.92 | **"tuan puan tunggu"** terbuang (disangka "dah dah") | **Dipulihkan:** "So apa lagi tuan puan tunggu?" |
| 97.00–97.35 | "pantai **pula**" terpotong dalam tutupan /p/ (kedengaran "pantai p-") | **Dipulihkan.** Kini tamat pada tutupan /t/ selepas "pula" |
| 79.05 | Sari kata "jalan tar" muncul 1.2 s terlalu awal | Diselaraskan ke 80.26. Skrin belah dan label "AKSES JALAN TAR" kini pada sebutan |

## C. Pembetulan yang diminta

| Output V4.1 | Output V4 | Sumber (s) | Pembetulan |
|---|---|---|---|
| 4.47 | 4.47–6.36 | 4.62–9.20 | **"Memang duduk hadap jem" (tersekat) dibuang sepenuhnya.** Kini terus: "…kawasan bandar yang jem? → Nak cari ketenangan, biarlah ada waktu untuk healing…" |
| 5.67 | 7.57 | 13.17–13.37 | Sisa "ke" (ekor ayat yang dibuang) sebelum "biarlah" dibuang |
| 13.72 | 14.03 | 22.86–23.24 | **"Haa"** sebelum "Di mana kat sini…" dibuang |
| 17.33 | 19.95 | 27.24–27.55 | **"Haa"** sebelum "Tok Bali…" dibuang |
| 27.93 | 31.27 | 47.98–48.78 | **"Haa"** (0.8 s) dibuang. Kini "**Tanah ni berkeluasan 6,081 kaki persegi.**" |
| 31.87 | 34.75 | 53.04–54.36 | "tuan puan, haa" selepas "kaki persegi" dibuang |
| 35.22 | 39.61 | 59.16–59.31 | Vokal teragak-agak "aa" sebelum "seribu empat ratus" dibuang |
| 40.16 | 44.83 | 66.56–66.90 | Sisa permulaan palsu **"bermula,"** sebelum "Harga pakej bermula…" dibuang |
| 49.46 | 54.34 | 82.39–82.76 | **"Haa"** sebelum "Keluar je…" dibuang |
| 57.06 | 62.12 | 92.06–92.57 | **"Haa"** sebelum "So apa lagi…" dibuang |
| 58.66 | 63.44 | 94.31–94.44 | Gagap **"dah dah"** → "Dah tu duduk kat bandar…" |
| 61.57 | 66.15 | 102.83–103.62 | **"Haa, so"** sebelum CTA dibuang. Kini terus "**Berminat boleh PM Abe sekarang!**" |

Sari kata dikemas kini serentak, supaya tiada "Haa" dalam audio mahupun teks.

## D. Frasa penting — disahkan lengkap

| Frasa | Output (s) | Status |
|---|---|---|
| Pantai Bisikan Bayu | ±20.0 | ✓ lengkap |
| 600 meter je | ±21.1 | ✓ lengkap. Presenter menyebut "**je**" (= sahaja) dalam ayat ini. Versi "600 meter sahaja" hanya ada dalam ulangan yang dibuang, dan penggunaannya memerlukan sambatan di tengah ayat (boleh dibuat jika dikehendaki) |
| 500 meter sahaja | ±22.2 | ✓ lengkap |
| 6,081 kaki persegi | ±29.3 | ✓ **dipulihkan** (lihat B) |
| 1,400 kaki persegi dan ke atas | ±35.3 | ✓ lengkap |
| Design boleh custom | ±38.7 | ✓ lengkap |
| Harga pakej bermula RM388,000 | ±40.2 | ✓ lengkap, tanpa sisa permulaan palsu |
| Masjid Kuala Semerak | ±52.3 | ✓ lengkap |
| Petron Semerak | ±55.9 | ✓ **dipulihkan** (lihat B) |
| Berminat boleh PM Abe sekarang | ±61.6 | ✓ lengkap, tanpa "Haa, so" |

## E. Visual: dikekalkan dan masanya diselaraskan semula

- **Hook:** kini bersambung terus ke babak lifestyle dengan peralihan zum-tembus yang sama. Babak presenter "memang duduk hadap jem" sudah tiada.
- **Lokasi:**
  - Ikon pin dan "KUALA SEMERAK" kini muncul pada sebutan "Semerak".
  - "TOK BALI" muncul pada sebutan "Tok Bali".
  - Peralihan ke 600 M berlaku pada jeda sebelum "dekat sangat je".
- **6,081 KPS:** kaunter kini bergerak serentak dengan sebutan sebenar "enam ribu lapan puluh satu". SFX pembilang dan pengesahan ikut serta.
- **Jalan tar:** skrin belah dan "AKSES JALAN TAR" diselaraskan pada sebutan.
- **Gerak isyarat:** punch-in baharu (1.20x) menutup potongan "Semerak". Kad MASJID dan PETRON kekal.
- **CTA:** "BERMINAT DENGAN / LOT NI?" muncul pada "berminat", manakala "PM ABE SEKARANG!" dan loceng pengesahan muncul pada "PM Abe".
- **SFX:** 60 acara asal yang sama, semuanya dijana semula pada masa baharu, dengan aras dan ducking yang sama.

## F. QC: diukur pada pratonton akhir

| Semakan | Keputusan |
|---|---|
| Tempoh / format | **63.62 s**, 1,908 bingkai, 720×1280, 30 fps, H.264 + AAC 256k 48 kHz |
| Sambungan dialog | 18 segmen, 17 sambungan. Setiap satu berada dalam senyap atau tutupan konsonan, dan semuanya disemak satu persatu (klip sambungan terpencil) |
| Main balik penuh | Transkripsi audio pratonton akhir (dialog + SFX) mengalir lengkap dari "Pernah tak…" hingga "…PM Abe sekarang". **Tiada "Haa"**, tiada permulaan palsu, dan tiada hujung perkataan terpotong |
| "dah dah" | Whisper masih menulis "dah dah tu" dalam konteks penuh. Semakan gelombang menunjukkan hanya **satu** suku kata "dah" (94.51–94.68) sebelum tutupan /t/ "tu", jadi ini artifak model bahasa |
| Liputan sari kata | **0 ms** ucapan tanpa teks |
| Zon selamat | **0 pelanggaran** daripada 4,842 penempatan sprite |
| Pemusatan | Semua sari kata dan tipografi pada **X=540** |
| Pertindihan dengan presenter | Hook, IMPIAN, kad MASJID/PETRON dan CTA: 0%. Satu bacaan (`f_jt` pada 49.47) ialah positif palsu dalam peralihan tolak-kanan, kerana label itu milik babak keluar |
| Audio | **−14.0 LUFS**, puncak −1.0 dBTP, LRA 1.6 LU |

## G. Had yang masih ada

1. **"600 meter je"**: ayat asal disebut dengan "je". Versi "600 meter sahaja" wujud dalam ulangan yang dibuang. Ia boleh digunakan jika tuan mahu, tetapi memerlukan sambatan di tengah ayat.
2. **Tiada pendengaran manusia** dalam persekitaran ini. Semakan "dengar" dibuat melalui transkripsi klip terpencil dan analisis gelombang. Mohon dengar terutamanya titik 4.5 s, 27.9–31.9 s, 40.2 s, 55.9–57.1 s dan 58.7 s.
3. Had V4 yang lain (tiada rakaman pantai aras tanah, tiada garis laluan, wireframe generik) kekal tanpa perubahan.
