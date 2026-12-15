# STANDARD HOUSE TOUR – AZIZ DEMAM · Preview 3

Status: **PREVIEW SAHAJA — belum final render.** Tiada muzik, tiada SFX.

Preview 3 dibina di atas Preview 2. Perkara berikut kekal sama:
- clean cut presenter, suara asal dan subtitle;
- B-roll eksterior, bilik tidur dan bilik air;
- overlay spesifikasi (2,289 KPS, 5 bilik tidur, 3 bilik air);
- grading;
- penutup "MISI HOUSE TOUR / SELESAI! 😅".

Semua fail berada dalam `preview3/`.

> **Overlay ruang mengikut arahan terkini anda:** hanya **nama ruang + dimensi dalam kaki**.
> - Tiada KPS bagi setiap ruang dan tiada jumlah keluasan semua ruang.
> - Keluasan rumah **2,289 KPS** kekal dalam intro presenter.

---

## Fail

| Fail | Isi |
|---|---|
| `PREVIEW_3_LENGKAP_AZIZ_DEMAM.mp4` | **Video penuh Preview 3** (2:26.3) |
| `P1_hook_DEMAM_PON_GAGAH.mp4` · `P1b_hook_zon_selamat.mp4` | Hook baharu |
| `cover/` (+ `alternatif_senyum_4.3s/`) | Cover 9:16 · 4:5 · 3:4 · 1:1 |
| `P4_label_ruang_dimensi_montaj.mp4` | Kesemua 15 overlay ruang berturutan (66 s) |
| `P4b_label_porch/bilik_air_3/ruang_dapur_zon_selamat.mp4` | QC zon selamat label |
| `P5_salah_masuk_bilik_sebelum_selepas.mp4` | Perbandingan: Preview 2 · Pilihan A · Pilihan B (dipilih) |
| `../EDL_PREVIEW_3.txt` | EDL penuh (masa sumber ↔ output) |

## 1. Hook

| Baris | Font | Sasaran | Hasil | Warna |
|---|---|---|---|---|
| DEMAM PON GAGAH | Montserrat Medium 500 | 64 px | **64 px** | Putih |
| NAK HOUSE TOUR! | Montserrat Black 900 | 94–100 px | **94 px** (auto-fit, tiada regangan) | Kuning asal |

- **Susun atur:** di tengah, jarak antara baris **10 px**, pusat blok kekal pada y ≈ 381 (di atas kepala Aziz).
- **Kekal sama:** animasi, masa dan bayang.
- ⚠️ **Zon selamat:** baris 2 pada 94 px selebar ~925 px (x 79–1004). Ini melebihi zon teks umum saya (x 120–960, 840 px).
  - Untuk hook sahaja, saya gunakan zon **x 60–1020**. Di jalur atas ini (y 318–440) tiada butang platform di tepi.
  - Semua crop cover menggunakan lebar penuh 1080 px.
  - Margin kiri/kanan ≥ 76 px.
  - Jika mahu kekal dalam x 120–960, saiz maksimum ialah 84 px (seperti Preview 2).

## 2–3. Pengenalan ruang (disahkan dengan footage)

| # | Label | Dimensi | Sumber hold (s) | Output (s) | Bukti footage |
|---|---|---|---|---|---|
| 1 | **PORCH** | 15’ × 11’ | 34.0–38.0 | 25.7–29.1 | Bawah bumbung porch, lantai jubin, menghadap pintu utama |
| – | *(tiada label — pintu utama)* | – | 41.4–45.4 | 31.0–34.3 | Footage dikekalkan, label PINTU UTAMA dibuang |
| 2 | **RUANG TAMU** | 16’ × 15’ | 47.4–54.2 | 35.5–41.2 | Zon siling berlampu cove |
| 3 | **RUANG MAKAN** | 15’ × 11’ | 55.2–59.0 | 42.0–45.2 | Ruang terbuka selepas siling cove, Aziz menunjuk (**hold baharu**, sebelum ini laluan 3×) |
| 4 | **BILIK TIDUR UTAMA** | 17’ × 14’ | 68.0–74.0 | 48.5–53.5 | Dahulu "BILIK TIDUR 1" |
| 5 | **BILIK AIR 1** | 9’ × 6’ | 81.0–86.6 | 56.1–60.8 | |
| 6 | **BILIK TIDUR 2** | 12’ × 12’ | 101.0–106.0 | 65.9–70.0 | |
| 7 | **BILIK AIR 2** | 8’ × 5’ | 114.0–119.0 | 73.0–77.2 | |
| 8 | **BILIK TIDUR 3** | 12’ × 12’ | 128.0–133.0 | 81.3–85.5 | |
| 9 | **BILIK TIDUR 4** | 12’ × 11’ | 150.4–155.4 | 92.3–96.5 | |
| 10 | **BILIK TIDUR 5** | 12’ × 11’ | 162.0–166.6 | 99.0–102.8 | |
| 11 | **BILIK AIR 3** | 7’ × 5’ | 175.4–180.6 | 106.1–110.4 | Aziz duduk atas tandas (humor dikekalkan) |
| 12 | **RUANG KELUARGA** | 13’ × 12’ | 190.0–194.6 | 112.5–116.4 | Ruang terbuka besar bersebelahan dapur |
| 13 | **RUANG DAPUR** | 13’ × 12’ | 198.4–203.6 | 118.5–122.8 | Kaunter + sinki berkembar di bawah tingkap |
| 14 | **RUANG DOBI** | 8’ × 5’ | 215.9–218.7 (1.0×) | 127.2–130.0 | Lihat nota ⚠️ di bawah |
| 15 | **RUANG STOR** | 9’ × 6’ | 220.4–224.7 | 131.1–134.7 | Bilik tin cat; termasuk momen Aziz lap hidung |
| – | *(tiada label)* | – | 224.7–238.6 (ramp adaptif) | 134.7–140.6 | Laluan ke penutup; melalui semula ruang dapur |

> ⚠️ **Urutan DOBI → STOR (sila sahkan).**
> - Footage menunjukkan Aziz membuka **pintu coklat** di hujung dapur (sumber 215 s).
> - Di dalamnya ada bilik berdinding **jubin herringbone** dengan **paip air di dinding dan perangkap air di lantai**, iaitu ciri bilik dobi (216–218.6 s).
> - Dari bilik itu dia masuk ke **bilik bersebelahan yang berisi tin cat** (219.5–225 s). Bilik tin cat ini berdinding putih; jubin yang kelihatan di tepi pintunya ialah dinding bilik dobi.
> - Oleh itu: bilik berjubin = **RUANG DOBI**, bilik tin cat = **RUANG STOR**.
> - Jika anda maksudkan sebaliknya, kedua-dua label boleh ditukar dengan satu baris.
>
> **"Ruang B" (2:16 dalam Preview 2)** ialah ruang dapur yang dilalui semula dalam perjalanan ke ruang tamu. Ruang ini **tidak dilabel** untuk mengelakkan showcase berulang. Ia kini menjadi laluan ramp adaptif (2.0–3.0×) terus ke penutup.

**QC ketepatan spesifikasi:**
- Teks setiap overlay dijana terus daripada jadual yang disahkan (`ROOM_DIMS` dalam `tools/events.py`). Lint memadankan setiap label dengan dimensinya, dan 15/15 sepadan.
- Satu frame bagi setiap label telah disemak untuk memastikan label berada dalam ruang yang betul.
- Tiada nilai KPS bagi setiap ruang dipaparkan.
- 2,289 KPS **tidak** digantikan dengan jumlah ruang.

## 4. Reka bentuk overlay ruang
- **Nama ruang:** Montserrat Bold 700, putih, 58 px, jarak huruf 0.06em.
- **Garis kuning nipis** di bawah nama.
- **Dimensi:** ikon Lucide *ruler* + "15’ × 11’", Montserrat ExtraBold 800, kuning, 62 px.
- **Susun atur:** di tengah, latar telus, bayang lembut tanpa kotak.
- **Animasi:**
  - Nama muncul melalui mask, garis memanjang, kemudian dimensi naik selepas 0.35 s.
  - Keluar dengan pudar dan sedikit terangkat **sebelum** kamera meninggalkan ruang (label tamat 0.1 s sebelum hold berakhir).
- **Masa bacaan:** 2.6–5.5 s setiap ruang. RUANG DOBI dimainkan pada 1.0× supaya cukup masa membaca.
- **Kedudukan:** sama (y 520) untuk semua ruang, **kecuali dua** yang dialihkan supaya tidak menutup tingkap:
  - BILIK AIR 3: y 740, di bawah tingkap tinggi;
  - RUANG DAPUR: y 330, di atas tingkap sinki.

## 5. Tersalah masuk bilik (Preview 2 ~1:49–1:50)

**Analisis footage (sumber):**
- 181–182.4 s: Aziz bangun dari tandas BILIK AIR 3 dan berjalan ke arah kamera.
- 182.5–186 s: kamera berundur keluar ke bilik bersebelahan, dan Aziz keluar dari bilik air ke situ.
- 186–187.5 s: dia masuk ke pintu lain.
- 187.6–189.5 s: dia keluar semula sambil melambai, kemudian berpaling ke ruang keluarga (189.6 s).

| Pilihan | Teknik | OUT → IN (sumber) | Hasil |
|---|---|---|---|
| Sebelum | Preview 2 (3× sahaja) | – | 3.43 s, lencongan masih jelas |
| A | Cut on motion | 182.44 → 189.56 | Arah berubah mendadak: Aziz menghadap kamera, kemudian terus belakang badan dalam frame kabur. Terasa melompat |
| **B ✅** | **Match cut ikut arah** | **182.44 → 188.00** | Dalam kedua-dua syot Aziz **berjalan ke arah kamera**, pada kedudukan skrin yang hampir sama. Kemudian dia melambai "jom" dan memimpin masuk ke ruang keluarga. Tempoh 2.12 s |

- **Pilihan B dipilih.** Kesinambungan arah gerakan subjek menyembunyikan potongan tanpa kesan transisi, tanpa frame AI dan tanpa blur tambahan.
- **Laju di sekitar potongan:** ramp 1.2→2.0× sebelum potongan, 2.0× merentasi potongan, kemudian kembali ke 1.2× pada RUANG KELUARGA.
- Pilihan C (ramp laju sahaja) tidak diperlukan.

## 6. Ramp kelajuan
- Ramp adaptif Preview 2 (whip pada 1:16, 1:24–1:26) dikekalkan.
- **Perubahan baharu:**
  - laluan ruang tamu → ruang makan kini 1.2× (bersambung terus);
  - laluan selepas RUANG STOR ke penutup menggunakan ramp adaptif (whip dinding/pintu kayu).
- Showcase kekal pada 1.0–1.2×, laluan pada 2.0–3.0×, maksimum 3.0×.
- Tiada showcase dipendekkan.

## 7. Audio
- Tiada muzik, tiada SFX.
- Presenter: −14.0 LUFS, puncak −1.5 dBFS (sama seperti Preview 2).

## 8. Tempoh
**2:26.3 (146.3 s)**, berbanding Preview 2 2:26.8:

| Perubahan | Kesan pada tempoh |
|---|---|
| Hold RUANG MAKAN baharu | +2.3 s |
| Lencongan bilik dibuang | −1.3 s |
| Laluan dapur/dobi/stor/penutup disusun semula | −1.5 s |
