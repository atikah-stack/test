# LAPORAN FASA 1A — PENGENALPASTIAN TANAH & PADANAN RAKAMAN DRON
**Projek:** Video Tanah Aziz — Lot PT 9324, 565 m² / 6,081 KPS
**Status:** Fasa pengenalpastian sahaja. Belum ada suntingan atau render produksi. **Menunggu kelulusan.**

---

## 0. Ringkasan keputusan

| Perkara | Keputusan |
|---|---|
| Lot PT 9324 dikenal pasti dalam rakaman? | **Ya.** Dikenal pasti dengan keyakinan **TINGGI** dalam `copy_4B3ECF52…MOV` (pandangan atas) dan `dji_fly_…_d_logm.mov` (dekat). |
| Rakaman terbaik | **`copy_4B3ECF52-57B4-4209-9601-82608FB106D4.MOV`**: pandangan atas, turun perlahan sambil berputar ~29°, lot di tengah bingkai sepanjang 0.00–7.78 s. |
| Sempadan dikunci pada tanah? | **Ya** (4B3E): goncangan sisa p95 **0.20 px**, beza berbanding padanan terus p95 **1.5 px** (≈ 8 cm di tanah). |
| Klip serong (1A84, 4E71) | Lokasi lot dikenal pasti (**SEDERHANA**), tetapi sempadan **tidak dilukis** kerana titik kawalan tidak cukup untuk penjajaran tepat. |
| Klip ditolak untuk pengenalpastian | `IMG_2825.MOV` (aras tanah, senget). `144FC`, `1836` dan `jalan-utama` hanya untuk konteks; lot tidak dapat dipastikan. |

---

## 1. Analisis rujukan: penanda kekal
Sumber kebenaran ialah imej asal `rujukan-kedudukan-tanah.png` (941×1672, utara ke atas). Tiada imej AI atau imej dipanjangkan digunakan.
Lihat **`TA-1A-01-PENANDA-RUJUKAN.jpg`**.

**Bucu PT 9324 (px rujukan, diekstrak dari titik merah):** V1 (330,925) · V2 (510,927) · V3 (514,1103) · V4 (368,1102) · V5 (332,1067)

- Bentuk 5 bucu dengan bucu serong (V4–V5) di barat daya, menghadap simpang jalan.
- Sisi anggaran: V1–V2 24.2 m · V2–V3 23.7 m · V3–V4 19.6 m · V4–V5 6.8 m (serong) · V5–V1 19.1 m.

| Kod | Penanda kekal | Kedudukan relatif lot | px rujukan |
|---|---|---|---|
| L1 | Simpang-T jalan sisi / jalan utama | Barat daya, dekat bucu serong | (322,1162) |
| L2 | Struktur berjaring hitam (panel berbalut plastik) | Dalam lot, bahagian timur-selatan | (475,1022) |
| L3 | Bumbung rumah Lot 13270 | Bersebelahan di timur | (607,990) |
| L4 | Bumbung rumah Lot 13272 | Timur laut | (615,840) |
| L5 | Lot 13273 (kosong, berumput/berpasir) | Bersebelahan di utara | (420,840) |
| L6 | Jalan sisi ("Simpanan Jalan", utara–selatan) | Bersebelahan di barat | (314,1000) |
| L7 | Jalan utama (timur–barat) | Selatan, dipisahkan jalur pokok/parit | (560,1178) |
| L8 | Padang bola (garisan putih) | Barat, seberang jalan sisi | (200,900) |
| L9 | Selekoh jalan atas (jalan sisi membelok ke timur) | Utara | (350,700) |
| L10 | Jalur pokok / parit | Antara lot dan jalan utama | (470,1125) |
| L11 | Pokok kelapa | Selatan Lot 13270 | (630,1080) |

---

## 2. Kaedah padanan (OpenCV 5.1)
1. **Padanan automatik terus ke rujukan:**
   - SIFT berbilang skala (0.2–0.65), nisbah Lowe 0.8, homografi RANSAC.
   - Label merah/putih pada rujukan ditopeng.
   - Dijalankan pada setiap 0.5 s bagi semua 8 klip.
2. **Sauh 4B3E bingkai 0:**
   - SIFT dengan ROI rujukan (20 inlier, ralat median 5.3 px).
   - Diperhalusi dengan **8 titik kawalan tanah (GCP) manual**: tepi jalan sisi ×2, tepi jalan utama ×2, bucu struktur ×2, bucu bumbung 13270 ×2.
   - Baki GCP 0.2–6.8 px rujukan (**0.03–0.92 m**).
3. **Penjejakan 4B3E (390 bingkai):**
   - (a) KLT bingkai-ke-bingkai dalam kawasan 1.9× sekeliling lot, dengan semakan aliran ke depan dan ke belakang (< 1 px). Licin, tetapi hanyut sehingga ~15 px di hujung klip.
   - (b) Homografi **terus** sauh→bingkai k (SIFT, 212–392 inlier setiap bingkai). Tiada hanyut, tetapi bergoncang.
   - (c) **Gabungan:** KLT + pembetulan frekuensi rendah dari (b) (Gaussian σ = 12 bingkai). Hasilnya licin dan tiada hanyut.
4. **DJI:** sauh tidak langsung rujukan → 4B3E(389) → DJI (SIFT + CLAHE, **535–1,275 inlier**).
5. **Klip serong:** padanan SIFT ke rujukan, ke 4B3E dan ke DJI semuanya gagal (≤ 16 inlier, poligon runtuh). Lokasi dikenal pasti secara visual melalui penanda kekal sahaja.

> Nama fail **tidak** digunakan sebagai bukti lokasi.

---

## 3. Keputusan setiap klip & tahap keyakinan

| Klip | Segmen | Keyakinan | Bukti |
|---|---|---|---|
| **copy_4B3ECF52…MOV** (50 fps) | 0.00–7.78 s (f0–389) | **TINGGI** | Penjajaran papan dam: jalan utama, jalan sisi, struktur dan bumbung 13270/13272 bersambung dengan rujukan. 8 GCP berbaki ≤ 0.92 m. Susunan jiran betul selepas putaran 180°: 13270 di timur, 13273 di utara, simpang di barat daya. |
| **dji_fly_…_d_logm.mov** (25 fps, D-Log M) | 0.00–9.32 s (f0–233) | **TINGGI** (sebahagian sempadan di luar bingkai) | 535–1,275 inlier ke 4B3E. Sisi barat lot selari tepi jalan sisi, struktur di dalam lot. Lot lebih besar daripada bingkai, jadi V3/V4 sering di luar bingkai. |
| **copy_4E71482E…MOV** (50 fps) | 0.00–7.40 s | **SEDERHANA** (lokasi) / **RENDAH** (sempadan) | Menghadap timur dari atas padang bola. Jalan sisi melintang, simpang-T di kanan, jalan utama menjauh, selekoh jalan atas (L9) di kiri pada 7.4 s, struktur dan rumah jiran di belakang lot. Semuanya konsisten dengan rujukan. |
| **copy_1A8470FB…MOV** (62.5 fps) | 4.99–7.17 s (lot jelas) | **SEDERHANA** (lokasi) / **RENDAH** (sempadan) | Struktur berjaring, simpang jalan, parit dan rumah jiran berdinding hijau dikenal pasti. **Asap pembakaran jiran pada 3.5–7.2 s.** |
| **jalan-utama-ke-tanah.mov** (50 fps) | 0.00–7.61 s | **RENDAH** (lot) / **SEDERHANA** (laluan) | Terbang sepanjang jalan dan parit, berakhir di padang yang berkemungkinan padang bola L8. Lot di luar bingkai atau terlindung. |
| **copy_144FC4FD…MOV** (62.5 fps) | 0.00–6.13 s | **RENDAH** | Kawasan kejiranan dengan laut di ufuk. Lot tidak dapat dipastikan pada skala ini. |
| **copy_183605CB…MOV** (55 fps) | 0.00–4.33 s | **RENDAH** | Pandangan ke darat dan bukit. Tiada penanda lot yang pasti. |
| **IMG_2825.MOV** (telefon, 59.94 fps) | — | **DITOLAK** | Aras tanah, kamera senget ~37°, tiada pandangan atas lot. |

Bingkai beranotasi (awal/tengah/akhir) berada dalam `renders/fasa1a/bingkai/`. Setiap satu memaparkan nama fail, nombor bingkai dan masa sumber yang tepat.
Perbandingan sebelah-menyebelah: `TA-1A-SBS-<klip>-<awal|tengah|akhir>.jpg`. Untuk 4B3E dan DJI ada 3 panel: rujukan asal, rujukan diwarp ke perspektif bingkai, dan bingkai sebenar.

---

## 4. Pemilihan rakaman mengikut kegunaan (disusun mengikut kedudukan)

| # | Kegunaan | Fail | Masuk–Keluar (s sumber) | Tempoh | Kedudukan lot | Sesuai jejak? | Keyakinan | Teknik | Sebab |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Pendedahan sempadan | **4B3E** | 0.00–4.00 | 4.00 s | Tengah, ~405–470 px lebar | Ya (sangat sesuai) | TINGGI | Lukis garis progresif V1→V5 + isian lutsinar | Pandangan atas stabil, gerakan perlahan, seluruh lot dalam bingkai |
| 1b | (alternatif) | DJI | 4.00–9.32 | 5.32 s | Dekat, sebahagian luar bingkai | Separa | TINGGI | Sisi barat + bucu serong sahaja | Tekstur tanah terperinci; perlu gred D-Log |
| 2 | Garis bercahaya dikunci tanah | **4B3E** | 2.00–6.00 (dipratonton) / 0.00–7.78 | 4.00–7.78 s | Tengah | **Ya, disahkan** | TINGGI | Jejak gabungan KLT + homografi terus | Goncangan p95 0.20 px; tiada hanyut |
| 3 | Paparan keluasan (565 m² / 6,081 KPS) | **4B3E** | 4.00–7.78 | 3.78 s | Tengah, membesar 472→724 px | Ya | TINGGI | Isian kuning lutsinar + teks di zon selamat | Lot paling besar dan jelas di hujung turunan |
| 4 | Akses jalan | **4E71** | 2.00–6.00 | 4.00 s | Tengah-belakang | Tidak (sempadan) | SEDERHANA | Penanda/anak panah jalan (bukan sempadan) | Jalan sisi, simpang-T dan jalan utama kelihatan serentak |
| 4b | (laluan luas) | jalan-utama | 0.00–7.61 | 7.61 s | Tiada | Tidak | SEDERHANA (laluan) | Syot laluan tanpa grafik lot | Menunjukkan laluan ke kawasan; tidak membuktikan lot |
| 5 | Kejiranan | **4E71** | 0.00–7.40 | 7.40 s | Belakang padang | Tidak | SEDERHANA | Syot konteks | Padang, rumah jiran dan jalan dalam satu pandangan |
| 5b | (alternatif) | 1A84 | 0.00–3.50 | 3.50 s | Jauh | Tidak | SEDERHANA | Syot hampiran | Sebelum asap muncul |
| 6 | Tindihan semasa presenter | DJI (selepas gred) / 4B3E | DJI 0.00–9.32; 4B3E 0.00–7.78 | — | — | 4B3E ya | TINGGI | B-roll dengan sempadan halus | Rakaman tanah sebenar yang disahkan |
| 7 | Pembukaan sinematik | **144FC** | 0.00–6.13 | 6.13 s | Tidak dipastikan | Tidak | RENDAH (lot) | Syot penetapan tanpa grafik lot | Laut di ufuk; sesuai untuk konteks lokasi pantai |
| 8 | Penutup sinematik | **1836** | 0.00–4.33 | 4.33 s | Tidak dipastikan | Tidak | RENDAH (lot) | Syot penetapan tanpa grafik lot | Panorama darat dan bukit |

**Ditolak untuk grafik sempadan:** 1A84, 4E71, 144FC, 1836, jalan-utama, IMG_2825. Sebabnya: sudut serong atau jarak jauh tanpa titik kawalan yang cukup, lot tidak dapat dipastikan, atau rakaman aras tanah.
**Tidak disyorkan:** 1A84 pada 3.5–7.2 s kerana asap pembakaran jiran melitupi kawasan.

---

## 5. Pratonton teknikal penjejakan
- **`TA-1A-PRATONTON-JEJAK-4B3E-1080x1920-25fps.mp4`** (bersih)
  - Sumber 4B3E bingkai 100–298 (2.00–5.96 s), setiap bingkai kedua diambil. Tiada interpolasi.
  - 1080×1920, 25 fps, 4.00 s, 100 bingkai. H.264 High CRF 14. **Tanpa audio, muzik atau SFX.**
  - Garis #FFC83D 7 px, cahaya halus (kabur 14 px) dan isian lutsinar 20%.
  - Bentuk 5 bucu tepat dari rujukan. Tiada perubahan pada imej tanah.
- **`TA-1A-PRATONTON-JEJAK-4B3E-TEKNIKAL-1080x1920-25fps.mp4`**: sama, dengan bucu jejak (merah) dan kod masa untuk semakan.
- **`TA-1A-SEMAKAN-KUNCI-TANAH-4B3E.jpg`**: potongan zum pada bucu V1, V2 dan V5 pada 0/1/2/3/4 s. Tekstur tanah di bawah bucu kekal sama, jadi tiada gelinciran.

| Metrik (seluruh 0–7.78 s) | Nilai |
|---|---|
| Goncangan bucu (pecutan), median / p95 / maks | 0.07 / 0.20 / 0.43 px |
| Beza berbanding homografi terus, median / p95 / maks | 0.27 / 1.54 / 6.09 px |
| Inlier homografi terus setiap bingkai | 212–392 |

---

## 6. Ketidakpastian (mesti dimaklumkan)
1. **Rujukan bukan pelan ukur.**
   - Sempadan merah ialah lukisan atas imej. Geometri rujukan dan rakaman sebenar berbeza sehingga **~0.9 m** pada GCP.
   - Sauh SIFT asal meletakkan sisi barat ~1.5–2 m ke dalam bahu jalan. Selepas GCP, sisi barat diletakkan di tepi jalan sisi seperti dalam rujukan.
   - Grafik ialah **ilustrasi kedudukan**, bukan sempadan ukur sah.
2. **Imej rujukan kelihatan diperhalus atau berbeza tarikh.** Padanan automatik terus hanya mencapai 10–29 inlier, jadi GCP manual diperlukan.
3. **Klip serong 1A84 dan 4E71:**
   - Sempadan tepat tidak dapat dilukis tanpa tetapan bucu manual (penjejakan satah 4 bucu).
   - Jika mahu, saya boleh cuba, tetapi keyakinannya paling tinggi SEDERHANA.
   - Dalam 1A84, peranan setiap jalan (utama atau sisi) tidak dapat disahkan sepenuhnya kerana sudut rendah, jadi penanda dilabel umum.
4. **Struktur berjaring dalam lot:**
   - Kelihatan dalam semua rakaman.
   - Statusnya (milik siapa, sementara atau kekal) tidak diketahui.
   - Tidak diubah.
5. **DJI dirakam dalam D-Log M.** Perlu gred warna sebelum digunakan supaya sepadan dengan klip lain.
6. **Laluan `jalan-utama-ke-tanah`:** imej sahaja tidak membuktikan ini laluan sebenar ke lot. Ia berakhir di padang yang berkemungkinan L8.
7. **144FC dan 1836:** lot tidak dapat dipastikan. Arah dan jarak laut atau bukit relatif kepada lot tidak disahkan dari imej. Jarak 900 m ke pantai hanya dari ucapan presenter.
8. **Keluasan:** 565 m² = 6,081.6 kaki persegi, jadi 6,081 KPS konsisten. Skala dalam laporan diterbitkan daripada keluasan ini, jadi ia bukan pengesahan keluasan secara bebas.
9. **Asap** dalam 1A84 (3.5–7.2 s) datang dari pembakaran di kawasan jiran. Ia rakaman sebenar dan tidak dibuang atau diubah.

---

## 7. Fail (`renders/fasa1a/`)
- `TA-1A-01-PENANDA-RUJUKAN.jpg`: analisis penanda kekal.
- `TA-1A-02-RINGKASAN-KLIP.jpg`: satu bingkai beranotasi bagi setiap 8 klip.
- `TA-1A-SBS-{4B3E,DJI,1A84,4E71}-{awal,tengah,akhir}.jpg`: 12 perbandingan sebelah-menyebelah.
- `bingkai/`: 16 bingkai beranotasi resolusi penuh.
- `TA-1A-PRATONTON-JEJAK-4B3E-*.mp4`: pratonton penjejakan 4 s (bersih + teknikal).
- `TA-1A-SEMAKAN-KUNCI-TANAH-4B3E.jpg`: bukti kunci tanah.

Skrip: `data/f1a_*.py`. Data: `data/pt9324_ref.json`.

---

## 8. Kelulusan diperlukan sebelum produksi
1. Lokasi PT 9324 seperti dikenal pasti dalam 4B3E dan DJI betul?
2. Penjajaran sempadan, dengan sisi barat di tepi jalan sisi, diluluskan?
3. Pemilihan rakaman dalam Seksyen 4 diluluskan, termasuk tiada sempadan pada klip serong?
4. Perlu cubaan penjejakan sempadan manual pada 4E71 atau 1A84 (keyakinan SEDERHANA)?
