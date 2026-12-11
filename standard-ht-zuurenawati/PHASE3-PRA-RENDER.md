# PHASE 3 — FINAL REVISION & PRODUCTION: PAKEJ KELULUSAN PRA-RENDER

**Projek:** Standard House Tour with Presenter — Pn. Zureenawati
**Jenama:** Mahligai Idaman
**Hala tuju:** Premium Architectural Flow · Fast Movement, Slow Reveal

**Status:** semua preview pra-render siap. **Render penuh belum dibuat** dan hanya akan dibuat selepas anda luluskan.

Semua preview diambil daripada **timeline induk yang sama** (`tools/plan.py` + `tools/events.py`) dan dirender daripada footage sebenar. Tiada mockup statik. Fail sumber tidak diubah atau ditimpa.

---

## 1. Senarai preview (folder `preview/phase3/`)

| # | Fail | Masa dalam video akhir | Apa yang disemak |
|---|---|---|---|
| 1 | `P1A_subtitle_PlusJakartaSans_UTAMA.mp4` | 0:00–0:27.7 | **Versi A (utama)**: subtitle Plus Jakarta Sans SemiBold. Seksyen presenter penuh: hook, kad klien, spesifikasi, sejadah, side-by-side, USP kucing |
| 1 | `P1B_subtitle_Manrope.mp4` | 0:00–0:27.7 | Versi B: Manrope Bold. Footage, dialog dan masa sama |
| 1 | `P1C_subtitle_DMSans.mp4` | 0:00–0:27.7 | Versi C: DM Sans SemiBold. Footage, dialog dan masa sama |
| 1 | `P1_cover_hook_9x16.jpg`, `P1_cover_hook_3x4.jpg` | 0:02.6 | Cadangan cover/thumbnail: hook sahaja, tanpa subtitle. Versi 3:4 ialah potongan grid profil |
| 2 | `P2_kad_identiti_klien.mp4` | 0:04.3–0:08.4 | Kad klien baharu (mask reveal, ~2.8 s) dan peralihan dari hook |
| 3 | `P3_ikon_sejadah_bilik_solat.mp4` | 0:15.9–0:20.5 | Ikon sejadah (custom) bersama Mini Office |
| 3 | `P3b_set_ikon.png` | — | Set ikon penuh pada saiz besar dan saiz sebenar 60 px |
| 4 | `P4_dua_spesifikasi_side_by_side.mp4` | 0:13.3–0:20.5 | Dua pasangan side-by-side: Bilik Tidur + Bilik Air, kemudian Mini Office + Bilik Solat |
| 5 | `P5_label_ruang_speed_ramp.mp4` | 0:46.2–1:07.0 | Label ruang + speed ramp: Tandas → Courtyard → ramp 7× → Ruang Tamu → Ruang Solat |
| 6 | `P6_penutup_13B_bookend_exterior.mp4` | 2:11.8–2:22.4 | Ending 13B: Mini Office → crossfade 0.7 s → exterior, ringkasan + harga, fade |
| 7 | `analisis/P3_semakan_peta_ruang.jpg` | — | Semakan semula pemetaan 21 ruang (kini 16 dilabel, 5 tanpa label) |
| 7 | `P7b_label_ruang_15_bingkai.jpg` | — | Ke-15 label ruang pada bingkai reveal sebenar |
| 8 | Seksyen 6 di bawah | — | Anggaran durasi terkini |
| + | `P0_safe_zone_semakan.jpg` | 8 bingkai | Semakan zon selamat. **Garis panduan hanya untuk semakan; tidak akan ada dalam render akhir** |

---

## 2. Pembetulan yang dilaksanakan

| Brief | Pelaksanaan |
|---|---|
| **1. Hook** | Teks tidak berubah: "4 BILIK TIDUR, TAPI SATU / KHAS UNTUK KUCING!". Montserrat ExtraBold 800, putih + kuning #FFD54A, tengah, 0.12–5.0 s, pop-up berperingkat dan fade keluar. Saiz dikecilkan kepada 52/70 px dalam lebar maksimum 840 px (x 120–960), jadi ada margin 120 px kiri dan kanan. Kedudukan y ≈ 350–490, di langit dan dalam potongan cover 3:4 |
| **2. Subtitle** | Tiga versi (A/B/C). Saiz 48 px, sentence case, putih, kata kunci kuning #FFD54A, bayang hitam lembut, tiada kotak, tiada outline. Muncul **fade 0.2 s penuh satu ayat** (gerakan 4 px), tiada bounce dan tiada animasi perkataan demi perkataan. Maksimum 2 baris (disemak automatik setiap render). Tengah, bawah (pinggir bawah y 1395, x 180–900). Masa diselaraskan dengan cap masa perkataan: setiap ayat bermula ≤0.1 s sebelum perkataan pertama |
| Transkrip | **"Layout dia tu pon sangat-sangat privacy tau."** ("pon", bukan "puan"/"pun"). Ayat lain dikekalkan seperti percakapan asal |
| **3. Kad klien** | "KEDIAMAN PN. ZUREENAWATI" (Plus Jakarta Sans Bold) / garisan kuning nipis 2 px / "Kok Lanas, Kelantan" (Plus Jakarta Sans Medium). Putih, tengah, bayang lembut, mask reveal, 5.15–7.95 s. Tiada kotak, ikon atau border. Kad ini menggantikan kad "Pn. Zureenawati" dan "Kok Lanas" yang lama. Muncul 0.15 s selepas hook hilang dan hilang sebelum "Banglo Setingkat" (8.20 s), jadi tiada pertindihan |
| **4. Spesifikasi & ikon** | Ikon Lucide outline, stroke 1.75, **kuning #FFD54A** dengan teks putih. Saiz 60 px dikekalkan. Pop-up lembut. Dua item side-by-side dengan lebar sama (320 px) dan jarak 80 px. Turutan: Banglo Setingkat → 2,928 KPS (kaunter, berhenti tepat pada 2,928) → 4 Bilik Tidur \| 4 Bilik Air → 1 Mini Office \| 1 Bilik Solat → BILIK KHAS KUCING |
| Bilik Solat | `moon-star` diganti dengan **ikon sejadah custom**, kerana Lucide tiada ikon sejadah/prayer mat. Sejadah dilukis dalam perspektif dengan mihrab dan rumbai, pada grid 24×24 yang sama dengan Lucide: stroke 1.75, hujung dan sambungan bulat, warna sama (lihat `P3b_set_ikon.png`) |
| Pagar BRC | Tiada USP, teks, ikon atau overlay BRC. Tiada stock footage |
| **5. Label ruang** | "NAMA RUANG" Plus Jakarta Sans Bold 54 px / garisan kuning / "17’ × 16’" Plus Jakarta Sans Medium 38 px. Mask reveal. Nama dan ukuran sahaja, tiada KPS. Kedudukan tetap y 600 (atas-tengah). **Pengecualian:** Ruang Tamu dan Ruang Makan di y 1400 (lantai) supaya tidak menutup chandelier, dan Porch di y 1330 supaya tidak menutup bumbung |
| Semakan peta | 8 ruang M dinaikkan kepada disahkan. 6 ruang kekal tanpa label (lihat seksyen 4) |
| **6. Editing flow** | Tidak dibina semula. Timeline induk Phase 2 dikekalkan: ramp smoothstep, holds 1.2×, dialog 1.0× tanpa speed ramp, pembersihan filler/jeda sama. Tiada stretch atau distort (zoom seragam sahaja) |
| **7. Muzik** | A — "Chill Wave" (Kevin MacLeod). Drop pada ramp pertama, ducking semasa presenter bercakap, whoosh halus pada ramp laju, pop lembut pada ikon. Lihat seksyen 7 untuk lesen |
| **8. Ending** | **13B Bookend**: Mini Office → crossfade sinematik 0.7 s (dengan whoosh lembut) → exterior rumah dengan push-in perlahan 1.00→1.08×. Ringkasan (Banglo Setingkat · 2,928 KPS / 4 Bilik Tidur · 4 Bilik Air / Kok Lanas, Kelantan) dipaparkan di langit (y 380), kemudian "Harga asas bermula / RM483,120" (mask reveal) di atas porch. Dim lembut, kemudian fade |
| **9. Typography** | 2 font family sahaja dalam video akhir: Montserrat + Plus Jakarta Sans (seksyen 3). Poppins tidak lagi digunakan |
| **10. Safe zone** | Semua teks dalam x 90–990, y 288–1536. Tiada teks di kawasan butang kanan (x > 900, y > 1100). Hook dan kad klien dalam potongan cover 3:4 |

---

## 3. Sistem tipografi (default = Versi A)

| Elemen | Font | Saiz @1080×1920 | Warna |
|---|---|---|---|
| Hook | Montserrat ExtraBold 800 | 52 / 70 | Putih / kuning |
| Subtitle | **Plus Jakarta Sans SemiBold 600** (B: Manrope Bold, C: DM Sans SemiBold) | 48, line-height 1.26 | Putih + kata kunci #FFD54A |
| Identiti klien | Plus Jakarta Sans Bold 700, jarak huruf .06em | 46 | Putih |
| Lokasi | Plus Jakarta Sans Medium 500 | 34 | Putih |
| Nama ruang | Plus Jakarta Sans Bold 700, jarak huruf .08em | 54 | Putih |
| Ukuran ruang | Plus Jakarta Sans Medium 500 | 38 | Putih |
| Kaunter keluasan | Montserrat Bold 700 | 64 + "KPS" 32 | Putih / kuning |
| Spesifikasi (tajuk/label) | Plus Jakarta Sans SemiBold 600 | 42 / 32 (nombor 60, Bold) | Putih |
| USP kucing | Plus Jakarta Sans Bold 700, jarak huruf .08em | 46 | Putih + "KUCING" kuning |
| Ringkasan penutup | Plus Jakarta Sans SemiBold/Medium | 36 / 32 | Putih, ikon kuning |
| Harga | Plus Jakarta Sans Medium (label) + Montserrat Bold (nilai) | 34 / 84 | Putih / kuning |

Jika anda memilih B atau C, hanya font subtitle ditukar. Jika B/C dipilih, video akan mempunyai 3 family: tambah satu untuk subtitle. Untuk kekal pada 2 family, label klien/ruang/spesifikasi boleh ditukar ke font subtitle yang sama. Ini perlu anda putuskan.

**Palet:** #FFFFFF, #FFD54A (kata kunci, ikon, garisan aksen, harga). Tiada kotak gelap. Hanya "scrim" bayang radial lembut (maks 30%) di belakang teks atas untuk kebolehbacaan.

**Fail font** (`assets/fonts/`, lesen SIL OFL 1.1): `plus-jakarta-sans-latin-500/600/700-normal.woff2`, `manrope-latin-700-normal.woff2`, `dm-sans-latin-600-normal.woff2`, `Montserrat-VF.ttf`. Status "loaded" disahkan setiap render; tiada fallback.

---

## 4. Semakan semula pemetaan ruang (21 ruang kekal dalam video)

**Kaedah:**
- Setiap ruang M/L disemak dengan 7 bingkai merentasi tempohnya.
- **Label dipaparkan hanya jika (a) jenis ruang jelas kelihatan dalam footage, dan (b) kedudukannya sepadan dengan turutan senarai anda.** Turutan senarai anda sepadan dengan laluan presenter untuk semua ruang H, jadi turutan dijadikan bukti kedua.
- Ruang yang jenisnya tidak dapat dilihat **tidak dilabel**. Ruang itu tetap ada dalam video sebagai laluan.

| # | Ruang | Ukuran | Status | Bukti |
|---|---|---|---|---|
| 1 | Porch | 20’ × 20’ | ✅ Dilabel | Porch beratap, kipas siling |
| 2 | Bilik Kucing | 12’ × 11’ | ✅ Dilabel | Disebut presenter; pintu sisi dari porch |
| 3 | Stor | 6’ × 5’ | ⛔ Tiada label | Bilik kecil kosong di dalam bilik kucing; tiada rak/ciri stor. Boleh juga walk-in wardrobe |
| 4 | Ruang Dobi 2 | 5’ × 5’ | ⛔ Tiada label | Lobi kecil berpintu kaca; tiada paip/mesin basuh |
| 5 | Tandas | 5’ × 5’ | ✅ Dilabel | Tandas duduk + rain shower |
| 6 | Courtyard | 12’ × 5’ | ✅ **Dinaikkan** | Ruang terbuka berbumbung jaring besi (E 64–68). Satu-satunya ruang terbuka dalam rumah |
| 7 | Ruang Tamu | 17’ × 16’ | ✅ Dilabel | Chandelier, siling berlapis |
| 8 | Ruang Solat | 14’ × 8’ | ✅ **Dinaikkan** | Lantai kayu (berbeza dengan ruang lain) + **tempat wuduk** bertingkat dengan paip (E 95.5) |
| 9 | Bilik Air 3 | 8’ × 5’ | ✅ **Dinaikkan** | Bilik air (tandas, singki, rain shower); bersebelahan Ruang Solat, ikut turutan senarai |
| 10 | Bilik Tidur 3 | 14’ × 12’ | ✅ **Dinaikkan** | Bilik tidur (kipas, tingkap, pintu bilik air hitam); ikut turutan. BT2 dan BT3 sama ukuran (14’ × 12’) |
| 11 | Ruang Keluarga | 12’ × 14’ | ✅ Disahkan klien | Disahkan oleh klien selepas render akhir (E 115.5–119.8 s); label ditambah |
| 12 | Bilik Tidur 2 | 14’ × 12’ | ✅ **Dinaikkan** | Bilik tidur dengan bilik air en-suite (E 128.8) |
| 13 | Bilik Air 2 | 7’ × 5’ | ✅ **Dinaikkan** | En-suite Bilik Tidur 2 (masuk terus dari bilik) |
| 14 | Ruang Makan | 12’ × 21’ | ✅ **Dinaikkan** | Chandelier kedua, ruang terbuka terus ke dapur (E 139.9) |
| 15 | Dapur Kering | 12’ × 14’ | ✅ Dilabel | Kabinet tinggi, ketuhar terbina |
| 16 | Dapur Basah | 9’ × 8’ | ✅ **Dinaikkan** | Hood, singki bawah tingkap, pintu belakang berkunci digital |
| 17 | Ruang Dobi | 5’ × 8’ | ⛔ Tiada label | Soket dinding sahaja; tiada mesin basuh/paip |
| 18 | Pantry | 7’ × 7’ | ⛔ Tiada label | Bilik kecil kosong; tiada rak/kabinet pantry |
| 19 | Bilik Tidur Utama | 16’ × 15’ | ✅ Dilabel | Bilik besar + alkov |
| 20 | Bilik Air 1 | 12’ × 7’ | ✅ Dilabel | Tab mandi bebas, herringbone hitam |
| 21 | Mini Office | 10’ × 10’ | ⛔ Tiada label | Bilik kosong, tiada perabot pejabat. Padan ikut turutan (ruang terakhir) sahaja |

**Ringkasan:** 16 dilabel, 5 tanpa label (Ruang Keluarga disahkan klien selepas render akhir).

**Nota:**
- Nombor BT2/BT3 dan BA2/BA3 berdasarkan turutan senarai anda. Jika susunan pelan berbeza, beritahu saya dan label boleh ditukar.
- Label 6 ruang yang tidak dilabel akan dipaparkan jika anda sahkan ruang tersebut (beri nombor + masa E).
- Spesifikasi "1 Mini Office" (dari dialog presenter) dan B-roll Mini Office kekal. Hanya label pada reveal ruang 21 yang tidak dipaparkan.

---

## 5. Timeline induk (ringkas, masa output)

| Masa | Bahagian |
|---|---|
| 0:00.0–0:05.0 | Hook (atas) + subtitle (bawah) |
| 0:05.15–0:07.95 | Kad identiti klien |
| 0:08.2–0:20.0 | Banglo Setingkat → 2,928 KPS → 4 Bilik Tidur \| 4 Bilik Air → 1 Mini Office \| 1 Bilik Solat (B-roll Mini Office 15.95–17.75, Ruang Solat 17.75–20.90) |
| 0:22.4–0:26.1 | USP "BILIK KHAS KUCING" |
| 0:27.7–0:30.3 | Pusing 1.0× → ramp ke porch (drop muzik) |
| 0:30.3–2:16.4 | Tour 21 ruang: laluan pantas 2–7× + reveal 1.2× + 16 label (Ruang Keluarga ditambah selepas pengesahan klien) |
| 2:16.4–2:22.4 | Ending 13B: crossfade → exterior + ringkasan + harga → fade |

Subtitle (masa output): 0.05–3.42 · 3.59–7.04 · 7.11–9.79 · 9.79–13.25 · 13.55–15.97 · 16.07–20.01 · 20.11–22.37 · 22.37–26.12 · 26.15–27.69.

---

## 6. Anggaran durasi terkini

| Bahagian | Durasi |
|---|---|
| Presenter (A-roll 22.78 s + B-roll 4.95 s) | 27.73 s |
| Pusingan ke porch | 0.50 s |
| Laluan pantas (speed ramp) | 60.49 s |
| Reveal ruang (1.2×) | 47.67 s |
| Ending 13B | 6.00 s |
| **Jumlah** | **142.4 s = 2:22.4** (sasaran 2:00–2:30 ✅) |

---

## 7. Muzik & lesen

- **Trek:** "Chill Wave" — Kevin MacLeod (incompetech.com), ISRC USUAN1600048, lesen **Creative Commons Attribution 4.0 (CC BY 4.0)**.
- **Disemak di laman incompetech (FAQ):**
  - Lesen percuma ialah CC BY 4.0. Syaratnya kredit mesti diberi dan mudah dilihat ("Do I have to put the credit where people can see it? Yes").
  - Untuk video dalam talian, kredit diletakkan dalam **deskripsi/kapsyen post**.
  - CC BY 4.0 membenarkan penggunaan komersial dengan syarat kredit diberi.
- **Kredit untuk kapsyen** (TikTok / Facebook / Instagram):
  > Music: "Chill Wave" Kevin MacLeod (incompetech.com)
  > Licensed under Creative Commons: By Attribution 4.0
  > https://creativecommons.org/licenses/by/4.0/
- **Perhatian:**
  - Jika video akan dijalankan sebagai **iklan berbayar** (kapsyen kredit mungkin tidak dipaparkan) atau anda tidak mahu meletakkan kredit, incompetech menyediakan **Standard License** berbayar untuk "projects where attribution is not wanted or is impossible".
  - Jika muncul tuntutan hak cipta automatik, incompetech menasihatkan pastikan kredit ada dalam teks deskripsi.
  - Ini bukan nasihat undang-undang. Keputusan akhir berkenaan lesen untuk iklan ialah keputusan syarikat anda.

---

## 8. QC pra-render (status preview)

| Semakan | Status |
|---|---|
| Fon dimuat (Montserrat, Plus Jakarta Sans 500/600/700, Manrope 700, DM Sans 600) | ✅ setiap render |
| Subtitle ≤ 2 baris, dalam x 180–900 | ✅ disemak automatik (lint) |
| Semua elemen dalam x 90–990 | ✅ lint: tiada amaran |
| Hook tidak dikecilkan automatik (muat 840 px pada 52/70 px) | ✅ |
| Kaunter berhenti tepat 2,928 | ✅ (11.55 s, kekal hingga 13.35 s) |
| Tiada pertindihan hook / kad klien / spesifikasi / subtitle | ✅ semakan masa + `P0_safe_zone_semakan.jpg` |
| Tiada speed ramp semasa dialog | ✅ dialog 1.0× |
| Tiada KPS per ruang; 2,928 KPS hanya pada spesifikasi rumah + ringkasan | ✅ |
| Tiada BRC / stock footage | ✅ |
| Garis panduan safe zone dalam final | ❌ tidak akan dimasukkan (hanya dalam `P0_…`) |

**Eksport akhir selepas kelulusan:**
- 1080 × 1920, 9:16, 30 fps CFR, H.264 (libx264 CRF 16, preset slow), yuv420p BT.709;
- AAC 192 kbps 48 kHz, −14 LUFS / TP −1.5;
- MP4 faststart, tiada watermark, tiada safe zone guide;
- fail sumber tidak disentuh.

Selepas render: QC report akhir, durasi akhir dan teks atribusi muzik.

---

## 9. Keputusan yang diperlukan

1. **Font subtitle:** A (Plus Jakarta Sans, utama) / B (Manrope) / C (DM Sans).
2. **Kad klien, ikon sejadah, side-by-side, label ruang + speed ramp, ending 13B:** lulus atau ada pembetulan.
3. **Pemetaan ruang:** setuju 15 label (6 tanpa label), atau sahkan mana-mana daripada 6 ruang tersebut.
4. **Lesen muzik:** setuju guna CC BY 4.0 dengan kredit dalam kapsyen, atau beli Standard License (jika video akan dijadikan iklan berbayar).
