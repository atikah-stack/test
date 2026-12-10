# PHASE 2 — CREATIVE DIRECTION & EDITING PLAN
**Standard House Tour With Presenter · Pn. Zureenawati · Mahligai Idaman**
Konsep: **PREMIUM ARCHITECTURAL FLOW**: intro presenter yang dinamik × tour seni bina dengan speed ramp sinematik ("FAST MOVEMENT, SLOW REVEAL").

> **Status:** pelan + preview sahaja. **Video penuh BELUM dirender.** Fail sumber tidak diubah.
> Semua preview dipotong daripada **satu timeline induk yang sama** (`plan.py`), jadi apa yang anda lihat dalam preview = apa yang tertulis dalam EDL di bawah.

### REVISI 1 (ikut maklum balas anda)

| Perkara | Sebelum | Kini |
|---|---|---|
| Subtitle | Atas (y 318–440) | **Bawah**: pinggir bawah blok pada y 1395 (jalur 1250–1400), x 180–900 (jauh dari lajur butang kanan), tengah, maks 2 baris |
| Hook | 0.12–2.75 s, y 540 | **0.12–5.0 s**, atas dalam kawasan langit (y 330–476), fade-out 0.45 s. Teks tidak berubah |
| Kad spesifikasi | Kiri bawah, berkotak | **Atas, tengah, tanpa kotak** (bayang + scrim lembut), **+19% saiz**, satu maklumat pada satu masa |
| Dua spesifikasi | Bertindan | **Kiri–kanan serentak** (4 Bilik Tidur \| 4 Bilik Air; 1 Mini Office \| 1 Bilik Solat) |
| Bilik kucing | Kad biasa | **USP: "BILIK KHAS KUCING"** dengan cincin kuning dilukis, ikon kucing melantun + goyang kecil, huruf naik satu demi satu, "KUCING" kuning, garis bawah |
| Kaunter 2,928 | Tamat 12.2 s (frame tengah kiraan nampak 2,855) | Tamat **tepat 2,928 pada 11.55 s** dan kekal 1.8 s |

Dialog, audio bersih, speed ramp, 21 ruang dan label ruang **tidak berubah**. Guide safe zone hanya dalam imej semakan, **tidak** dalam render.

**Perubahan sebelum ini:** label ruang **hanya nama + ukuran** (contoh `RUANG TAMU / 17’ × 16’`). Tiada KPS untuk mana-mana ruang, termasuk ruang kucing. **2,928 KPS kekal** hanya pada spesifikasi utama rumah (kad kaunter di intro dan ringkasan penutup).

---

## Ringkasan pantas

| Perkara | Nilai |
|---|---|
| Anggaran durasi versi utama | **{DUR}** (sasaran 2:00–2:30) |
| Bahagian presenter (selepas dibersihkan) | 27.73 s (asal 30.66 s, buang 2.93 s) |
| Tour (porch → mini office) + penutup | {TOUR} |
| Ruang dalam timeline | **21 / 21** (tiada ruang penting dibuang) |
| Label ruang dirender dalam preview | **7 ruang keyakinan TINGGI sahaja** (Porch, Bilik Kucing, Tandas, Ruang Tamu, Dapur Kering, Bilik Tidur Utama, Bilik Air 1). 14 lagi menunggu pengesahan anda |
| Format output | 1080×1920, **30 fps CFR**, H.264, BT.709 SDR, audio AAC 48 kHz, −14 LUFS |
| Interpolasi frame (AI/optical flow) | **Tidak digunakan.** Semua frame ialah frame asal |

---

## A. PEMETAAN 21 RUANG

Gambar rujukan bernombor: **`analisis/peta_21_ruang.jpg`**. Lencana: **H** = tinggi, **M** = sederhana, **L** = rendah.
*E = masa dalam video sedia ada (fail sumber). R = masa sebenar rakaman (frame ÷ 25).*
*Label sementara Phase 1: zon/segmen pada `analisis/peta_ruang.jpg`.*

| # | Ruang (disahkan anda) | Ukuran | Masa E (s) | Masa R (s) | Frame reveal dipilih (E) | Keyakinan | Petunjuk visual / ketidakpastian |
|---|---|---|---|---|---|---|---|
{MAP}

**Ruang yang tidak tersenarai dalam 21 ruang (dikekalkan sebagai laluan pantas, tiada label):**
- E 74.5–80.5: anjung/veranda depan (dari porch ke pintu utama). Bukan dalam senarai, jadi dilalui pantas.
- E 87–89.5, 96.5–98.8, 164–167.5: koridor.
- E 192–196: bahagian pancuran dalam Bilik Air 1 (presenter tunjuk rain shower). Rakaman **bergoyang**, jadi dilalui pantas.
- E 196–203.5: bilik kecil kosong (mungkin walk-in wardrobe) + bilik yang mungkin Bilik Tidur Utama dilawati semula. **Dibuang melalui match-cut bingkai pintu** (lihat B).
- E 203.5–206.5: koridor dengan kotak DB dan pintu hitam berkunci digital.

**Perlu pengesahan anda (tidak dilabel sehingga disahkan):** 3 Stor, 4 Ruang Dobi 2 (**L**), 6 Courtyard, 8 Ruang Solat, 9–13, 14 Ruang Makan, 16 Dapur Basah, 17 Ruang Dobi (**L**), 18 Pantry (**L**), 21 Mini Office. Rujuk nombor pada `peta_21_ruang.jpg`. Jika ada yang tersalah padan, beri nombor dan masa E yang betul.

---

## B. EDL — EDIT DECISION LIST

### B1. Pembersihan dialog presenter (1.0×, tiada speed ramp semasa bercakap)

**Dibuang (masa sumber):**

| Masa sumber (s) | Durasi (s) | Apa yang dibuang |
|---|---|---|
{REMOVED}

- **Dikekalkan dengan sengaja:** "Rumah ni, banglo ni…" (pembetulan semula jadi; tiada jeda bersih untuk dipotong tanpa bunyi janggal), "hampir 3,000 kaki" (asli), jeda nafas pendek antara ayat.
- Semua potongan dibuat pada titik tenaga audio paling rendah (disemak setiap 10 ms) dengan **crossfade 12 ms**.
- **Jump cut disembunyikan dengan:**
  - punch-in berselang (1.00 → 1.07 → 1.00 → 1.035 → 1.08×);
  - B-roll skrin penuh (Mini Office, kemudian Ruang Solat) yang menutup 2 potongan di tengah (termasuk potongan 2.16 s yang paling besar).
- **Audio suara:** HPF 85 Hz, NR ringan (afftdn 6 dB), potong 280 Hz −2 dB, presence 3.2 kHz +2.5 dB, +1 dB high shelf. **Audio asal 17 kbps tidak boleh dipulihkan sepenuhnya**; ini hanya kemas ringan.

**Subtitle (masa output):**

| Masa | Teks | Kata kunci kuning |
|---|---|---|
{SUBS}

**Perkataan yang disemak semula dengan klip audio berasingan (Whisper large-v3, 2 tetapan decode).** Dengar sendiri: `preview/00_semak_perkataan_audio.mp4`.

| Perkataan | Keputusan | Tindakan |
|---|---|---|
| "pun / puan" (E 4.6–5.0) | 3 daripada 4 decode = **"puan"** | Subtitle guna "puan" (diapit koma). **Sila sahkan** |
| "aa" (E 3.5–3.8) | Bunyi isian sahaja (decode beri teks rawak = tiada perkataan) | Dibuang |
| "Okey" (E 7.4–7.55) | Disahkan "Okey" (bermula sebaik sebelum "rumah") | Dibuang |
| "daki / naki" (E 12.6–13.2) | Sebutan tergelincir untuk **"kaki"** | Subtitle tulis "kaki persegi" |
| "dijarikan" (E 25.1–25.9) | Snippet decode = **"dijadikan"** | Subtitle tulis "dijadikan" |
| "banglo" (E 8.0–8.3) | Decode "banglu/bangun"; konteks = banglo | Subtitle tulis "banglo" |
| "kita" (E 29.3–29.8) | Disahkan | — |

### B2. Timeline penuh (versi utama, penutup A)

*Kelajuan sedia ada = kelajuan dalam video asal berbanding masa sebenar. Kelajuan baharu = berbanding masa sebenar rakaman. "ease" = lengkung smoothstep (ease-in/out). Semua ramp ialah {RAMP} s.*

| # | Output | Durasi (s) | Sumber E (s) | Sedia ada | Kelajuan baharu & lengkung | Segmen | Overlay | Kesan |
|---|---|---|---|---|---|---|---|---|
{EDL}

**Peraturan retime:**
- **Reveal = 1.2× masa sebenar.** Pada 1.2×, 25 fps sumber jadi tepat 30 frame asal setiap saat output: setiap frame unik, tiada frame berulang, tiada interpolasi.
- Dialog = 1.0× (25 → 30 fps: 1 frame diulang setiap 5 frame, sama seperti mana-mana penukaran 25→30).
- Laluan: ease-in → laju malar (2–7×) → ease-out. **Motion blur dibina dengan purata frame asal yang dilangkau** (shutter 180°), bukan interpolasi.
- **Retime dibuat sebelum eksport CFR**: setiap frame output dipetakan terus ke indeks frame asal (log penuh disimpan).
- **Titik khas yang anda tandakan:**
  - **30.85 s** (lompatan 1.0×→1.7× tiba-tiba): diganti dengan pusingan 1.0× + ramp licin 1.0→2.1→1.2× ke porch.
  - **104–106, 124–126, 140–142 s:** dilalui dalam laluan beramp. Tiada reveal pada pergerakan kasar.
  - **162–164 s (whip teruk):** dijadikan whip-transition pantas (~0.4 s, dengan whoosh). Tiada reveal di situ.
  - **192–196 s (goyang):** dilalui pada ≤4×. Tiada reveal.
  - **197.5–212.7 s (terlalu laju, asal 4.08× dengan lompatan 4.8×):**
    - laluan kini **≤4× sebelum match-cut dan ~2.9× selepasnya**, dengan ease;
    - mendarat 1.2× pada Mini Office;
    - bahagian dinding kosong dibuang melalui match-cut bingkai pintu supaya kelajuan boleh diturunkan tanpa memanjangkan video.

---

## C. VISUAL DESIGN SYSTEM

**Font (dimuat terus dalam renderer daripada `assets/fonts/`, status "loaded" disahkan setiap render; tiada fallback):**

| Elemen | Font & berat | Saiz (px @1080×1920) | Warna / gaya |
|---|---|---|---|
| Hook baris 1 | Montserrat ExtraBold 800 | 56 (auto-kecil jika >920 px) | Putih |
| Hook baris 2 | Montserrat ExtraBold 800 | 74 | #FFD43B |
| Subtitle | Poppins SemiBold 600 | 46, line-height 1.28, maks 2 baris seimbang, lebar 720 | Putih + bayang lembut + outline nipis; kata kunci #FFD43B. Bawah (pinggir bawah y 1395) |
| Nama ruang | Poppins SemiBold 600 | 58, HURUF BESAR, jarak huruf 0.07em | Putih + bayang |
| Ukuran ruang | Poppins Medium 500 | 40, jarak huruf 0.05em | Putih |
| Keluasan rumah (2,928) | Poppins Bold 700 | 62 + unit "KPS" 34 | Putih, unit #FFD43B |
| Spesifikasi: nombor (4, 1) | Poppins Bold 700 | 62 | Putih |
| Spesifikasi: label (Bilik Tidur …) | Poppins Medium 500 | 31 | Putih |
| Spesifikasi: tajuk (Banglo Setingkat) | Poppins SemiBold 600 | 40 | Putih |
| USP "BILIK KHAS KUCING" | Poppins SemiBold 600 | 48, jarak huruf 0.08em | Putih + "KUCING" #FFD43B |
| Ikon spesifikasi | Lucide outline, stroke 1.75 | 60 (dahulu 48) | Putih + bayang |
| Info klien / lokasi | Poppins Medium 500 | 40 / label 31 | Putih |
| Harga asas — label | Poppins Medium 500 | 36 | Putih |
| Harga asas — nilai | Montserrat Bold 700 | 96 | #FFD43B |

**Palet:** #FFFFFF (utama), #FFD43B (selektif: kata kunci, unit, garisan, harga), #1F1F1F (kad lutsinar 46%).

**Ikon (Lucide 0.460.0, outline, stroke 1.75):**
- Disahkan wujud: `house`, `bed-double`, `bath`, `cat`, `monitor`, `map-pin`, `car`, `ruler`, `fence`, `user`, `moon-star`.
- Ikon yang digunakan: klien `user`, lokasi `map-pin`, jenis rumah `house`, keluasan `ruler`, `bed-double`, `bath`, `monitor`, kucing `cat`.
- **Tiada ikon masjid/sejadah dalam Lucide.** Bilik Solat kini guna `moon-star` dalam revised preview (anda minta ikon ruang solat). Boleh ditukar jika tidak sesuai.

**Animasi:**
- **Hook:** pop berperingkat (0.22 s antara baris, 0.45 s ease-back lembut, naik 34 px + skala 0.88→1), keluar fade 0.3 s.
- **Subtitle:** pop halus per frasa (0.18 s: fade + naik 10 px + skala 0.965→1), keluar 0.12 s. **Bukan karaoke perkataan demi perkataan.**
- **Spesifikasi (atas):** pop-up halus (naik 28 px + fade + skala 0.9→1, 0.5 s). Item kanan menyusul 0.12 s selepas kiri. Item lama keluar (0.3 s) **sebelum** item baharu masuk. Urutan ikut dialog:
  - 5.15 s Pn. Zureenawati (Klien)
  - 6.70 s Kok Lanas, Kelantan
  - 8.20 s Banglo Setingkat
  - 9.85 s 2,928 KPS (kiraan bermula pada sebutan "2,928", berhenti tepat 2,928 pada 11.55 s)
  - 13.55 s 4 Bilik Tidur | 4 Bilik Air
  - 16.17 s 1 Mini Office | 1 Bilik Solat
  - 22.37 s BILIK KHAS KUCING
- **Label ruang:** muncul selepas deceleration selesai.
  - nama naik 20 px + fade (0.45 s);
  - garisan kuning 120×3 px dilukis dari tengah (bermula +0.18 s);
  - ukuran naik 16 px + fade (+0.32 s);
  - keluar fade 0.4 s.
  - Tiada garisan dimensi pada lantai (elak tafsiran ukuran tidak tepat). Tiada progress bar.
- **Harga:** label fade, nilai **mask reveal** dari bawah (0.55 s), garisan nipis dilukis.
- **Bayang/scrim:** bayang teks lembut + scrim jejari kabur (maks 30% hitam) di belakang label ruang, ringkasan dan harga. **Bukan kotak legap.**

**Susun atur & zon selamat (`preview/00_safe_zone.jpg`):**
- Semua teks dalam x 90–990, y 288–1536.
- Tiada teks dalam zon butang kanan bawah (x>900, y>1100).
- Hook (y 540–700) selamat untuk cover 3:4 (y 240–1680).
- **Hierarki bahagian presenter:** atas = hook (0–5 s) kemudian spesifikasi (y 300–520); tengah = presenter & rumah; bawah = subtitle (y 1250–1400). Ketiga-tiganya tidak bertindih.
- Subtitle di bawah melintasi bahagian badan/kaki presenter (bukan wajah); bayang + outline nipis mengekalkan kebolehbacaan.
- Subtitle x 180–900, jadi tidak masuk lajur butang kanan TikTok/IG/FB (x>900, y>1100).
- Label ruang di jalur atas-tengah (y ≈600). Porch: y ≈1330 di atas driveway gelap.

**Colour correction (sama untuk semua, beza luar/dalam diadun licin di pintu):**

| | Luar (presenter, porch) | Dalam |
|---|---|---|
| Lengkung tona | angkat bayang 0.18→0.215, midtone 0.5→0.55 | 0.2→0.225, 0.5→0.56 |
| White balance | R ×1.022, B ×0.962 (neutralkan langit mendung yang sejuk, b* −5 → ~−1.5) | tiada perubahan (sudah neutral) |
| Saturasi | ×1.07 | ×1.12 |
| Highlight | putih dihadkan ~0.985 (dinding putih tidak terbakar; klip <0.3%) | sama |

Tiada glow chandelier tiruan, vignette berat, light leak, HDR tiruan, sky replacement atau sharpening. Lihat `preview/12_warna_sebelum_selepas.mp4` (kiri asal, kanan gred).

---

## D. PREVIEW GERAKAN (MP4 sebenar daripada footage asal)

Semua dalam `preview/`. 1080×1920, 30 fps, dengan audio (muzik pilihan A kecuali dinyatakan).

| # | Fail | Isi |
|---|---|---|
| 1 | `01_hook_gate_reveal.mp4` | Hook atas reveal pagar (0–4.2 s) |
| 2 | `02_dialog_presenter_bersih.mp4` | Keseluruhan bahagian presenter yang dibersihkan + subtitle + kad + B-roll |
| 3 | `03_animasi_spek_rumah.mp4` | Kaunter 2,928 KPS, 4 bilik tidur/4 bilik air, mini office/bilik solat |
| 4 | `04_transisi_presenter_ke_tour_muzikA/B/C.mp4` | Riser → beat drop → ramp → porch reveal. **3 versi muzik** untuk perbandingan |
| 5 | `05_reveal_bilik_kucing.mp4` | Porch → laluan → Bilik Kucing |
| 6 | `06_overlay_ukuran_bilik.mp4` | Label nama + ukuran (Bilik Tidur Utama) |
| 7 | `07_reveal_ruang_tamu.mp4` | Veranda → Ruang Tamu → Ruang Solat (label Ruang Solat ditahan, menunggu pengesahan) |
| 8 | `08_reveal_dapur.mp4` | Ruang Makan → Dapur Kering → Dapur Basah → Ruang Dobi |
| 9 | `09_reveal_bilik_air_utama.mp4` | Laluan → Bilik Air 1 (tab mandi, jubin herringbone hitam) |
| 10 | `10_ramp_akhir_dibetulkan.mp4` | Bahagian akhir yang terlalu laju, kini beramp + match-cut → Mini Office |
| 11 | `11_animasi_harga_asas.mp4` | Harga asas RM483,120 (mask reveal) |
| 12 | `12_warna_sebelum_selepas.mp4` | Split-screen: presenter, Ruang Tamu, Dapur Kering, Bilik Air 1 |
| 13A | `13A_penutup_mini_office.mp4` | **Penutup A:** kekal di Mini Office, 1.0× + push-in perlahan, ringkasan spek + harga, redup & fade |
| 13B | `13B_penutup_bookend_luar.mp4` | **Penutup B:** kembali ke shot luar rumah (presenter berjalan ke porch) + ringkasan + harga, fade |
| — | `00_safe_zone.jpg` | Overlay zon selamat atas 4 frame sebenar |
| — | `00_semak_perkataan_audio.mp4` | 5 klip audio asal untuk semakan perkataan |

Penutup: tiada CTA, logo atau outro tambahan dimasukkan (menunggu kelulusan).

---

## MUZIK (3 pilihan, semua instrumental, berlesen untuk kegunaan komersial dengan kredit)

| Pilihan | Lagu | Kenapa | Lesen |
|---|---|---|---|
| **A (disyorkan)** | "Chill Wave" — Kevin MacLeod | Struktur semula jadi: breakdown lembut di bawah dialog → build → **senyap sejenak → drop tepat pada ramp pertama** (offset muzik {OFFA} s) | CC BY 4.0 |
| B | "Werq" — Kevin MacLeod | Lebih bertenaga/funky; drop juga diselaraskan dengan ramp pertama | CC BY 4.0 |
| C | "Wallpaper" — Kevin MacLeod | Moden, tenang, malar (tiada drop; riser SFX menanda peralihan) | CC BY 4.0 |

- **Kredit wajib** (dalam kapsyen/deskripsi post), contoh: *"Chill Wave" Kevin MacLeod (incompetech.com), Licensed under Creative Commons: By Attribution 4.0 License, http://creativecommons.org/licenses/by/4.0/*
- **ElevenLabs** (connector anda) tidak digunakan: akaun di peringkat **free**, yang biasanya tidak membenarkan penggunaan komersial. Tiada kredit dibelanjakan.
- **Mixkit** menyekat muat turun automatik (HTTP 429).
- **Jika anda ada akaun muzik berlesen** (contoh Artlist/Epidemic), beri trek dan saya akan selaraskan semula.

**Campuran audio:**
- muzik di-duck ~−13 dB di bawah suara;
- naik ke paras tour selepas "jom!";
- SFX dijana sendiri (tiada sampel pihak ketiga): riser + impact ringan pada drop, whoosh pada ramp laju, pop halus pada label/kad;
- loudness akhir **−14 LUFS, true peak −1.5 dBTP** (2-pass).

---

## E. QC TEKNIKAL

| Perkara | Status / batasan |
|---|---|
| VFR (25/42.6/120/102 fps) | Dikendalikan. Semua 9,409 frame dinyahkod mengikut indeks (seek disahkan tepat frame, beza 0.00). Output CFR 30 fps |
| Andaian 25 fps rakaman asal | Disahkan: pergerakan kamera per-frame berterusan merentas sempadan 30.85 s (0.28→0.91→1.47→1.19 px/frame), audio presenter selari pada 25 fps |
| Pemeliharaan frame | Reveal 1.2× = 100% frame asal unik. Dialog 1.0× = frame asal + ulangan 25→30. Laluan laju = frame asal + purata frame asal (motion blur) |
| Interpolasi | **Tiada.** Tiada optical-flow / frame AI |
| Had retime | Laju maks 7× (veranda/koridor panjang). Bawah 1.2× tidak digunakan kecuali dialog (1.0×) dan penutup (1.0×) |
| Stabilisasi | **Tidak digunakan dalam preview** (tiada crop). E 192–196 (goyang) hanya dilalui pantas. Jika mahu, vidstab boleh digunakan dengan crop ~5–8% pada segmen itu sahaja |
| Audio | Sumber AAC 17 kbps mono, tiada frekuensi >12 kHz. EQ/NR ringan sahaja, **tidak dipulihkan sepenuhnya**. Tour asal senyap, jadi hanya muzik + SFX |
| Footage yang tiada | Tiada shot fasad luar tanpa presenter, tiada drone. **Pagar BRC keliling tidak kelihatan dengan jelas dalam mana-mana frame** (hanya dinding panel putih di sisi tanah sekitar E 70.8–76.5, identiti belum disahkan). USP pagar BRC tidak dipaparkan sehingga anda tunjukkan shot |
| Pemetaan belum disahkan | 14 ruang (M/L): label tidak dirender sehingga disahkan |
| Bilik Solat ikon | Tiada dalam Lucide, jadi kad tanpa ikon dalam preview |
| Anggaran durasi | {DUR} (penutup A). Penutup B ≈ sama (+0.05 s) |
| Fon | Poppins Medium/SemiBold/Bold + Montserrat VF (OFL), status `loaded` disemak pada setiap render |

---

## KEPUTUSAN YANG DIPERLUKAN SEBELUM RENDER PENUH
1. **Pemetaan ruang:** sahkan atau betulkan 14 ruang bertanda M/L (rujuk `peta_21_ruang.jpg`).
2. **Muzik:** pilih A / B / C (atau beri trek berlesen sendiri).
3. **Ikon Bilik Solat:** `moon-star` (dalam revised preview) diterima?
4. **Penutup:** 13A (Mini Office) atau 13B (bookend luar rumah).
5. **Subtitle "puan" atau "pun"** (dengar `00_semak_perkataan_audio.mp4`, klip 1).
6. **Pagar BRC:** ada shot lain? Jika tiada, USP ini tidak dipaparkan.
7. **Label kad klien:** "Pn. Zureenawati / Rumah klien": betul, atau mahu ditukar/dibuang?
