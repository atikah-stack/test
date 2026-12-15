# SILENT HOUSE TOUR – PN. SITI MADIEHA
## Fasa 1B: Speed Ramp Dinamik Adaptif & Pemetaan Ruang Arkitektur

**Status:** pratonton untuk kelulusan. *Kemas kini: pemetaan ruang disahkan dengan pelan lantai klien (salinan lokal sahaja, tidak di-commit).* Belum ada render produksi akhir, dan label belum dipasang secara kekal.
**Sumber:** `assets/src/raw-original.mov` (baca sahaja, SHA-256 `2bf3d78f…02b1d3`). Semua fail Fasa 1 (`renders/fasa1/`, `data/plan.py`, `LAPORAN-FASA1.md`) tidak diubah.

---

### 1. Ringkasan

| Perkara | Nilai |
|---|---|
| Durasi asal | 4:55.5 (295.52 s) |
| Fasa 1 (maks 3.0x) | 3:42.7 (222.72 s) |
| **v2 adaptif (maks 5.0x)** | **3:20.5 (200.48 s, 5012 bingkai)** |
| Julat kelajuan | 1.0x hingga 5.0x, integer sahaja pada segmen stabil |
| Perubahan kelajuan maksimum | 0.196x sebingkai (ramp licin smootherstep) |
| One-take | Ya. Tiada potongan atau jump cut; setiap bingkai output ialah bingkai sumber asli, mengikut tertib masa |
| Interpolasi / blending / stabilisasi | Tiada |

**Kenapa 3:20 dan bukan 2:30–3:00:** sasaran tidak dipaksa, seperti diarahkan. Ada 15 ruang berlabel dan setiap satu perlu sekurang-kurangnya kira-kira 3 s pada 1.0x supaya label boleh dibaca semasa kamera stabil. Kalau ditambah eksterior hero, detail pintu kaligrafi, pembukaan pintu dan penutup ruang tamu (11 s), jumlah masa 1.0x sahaja sudah kira-kira 110 s. Untuk turun ke 3:00, kawasan pan dalam bilik perlu dinaikkan ke 3–4x, dan itu akan menyebabkan putaran yang tidak selesa (lihat QC).

![Carta](renders/fasa1b/carta-speed-ramp-v2.png)

---

### 2. Garis masa speed ramp adaptif (masa sumber → masa output)

Setiap ramp mengambil masa 0.55 + 0.30 × |Δkelajuan| s pada output, dengan keluk smootherstep. Nyahpecut **tamat** di sempadan segmen supaya kamera sudah berada pada 1.0x apabila masuk ke ruang baharu. Pecutan **bermula** di sempadan.

| Sumber (s) | Kelajuan | Output (s) | Kandungan |
|---|---|---|---|
| 0.0–3.5 | 1x | 0.00–3.50 | Eksterior: hero shot fasad |
| 3.5–12.0 | 3x | 3.50–7.51 | Berjalan menghampiri porch |
| 12.0–18.0 | 1x | 7.51–13.51 | **PORCH**: tiang hitam & siling |
| 18.0–31.0 | **5x** | 13.51–18.12 | Melintasi porch & naik tangga (berjalan berulang, putaran rendah) |
| 31.0–36.5 | 2x | 18.12–21.14 | Nyahpecut ke pintu utama |
| 36.5–46.0 | 1x | 21.14–30.64 | Detail pintu kaligrafi laser-cut, pintu dibuka dengan tangan |
| 46.0–51.0 | 1x | 30.64–35.64 | **RUANG TAMU**: pendedahan siling cove LED |
| 51.0–55.5 | 2x | 35.64–38.44 | Pan perlahan ruang tamu |
| 55.5–58.5 | 1x | 38.44–41.44 | **RUANG MAKAN** |
| 58.5–70.5 | 2x → 3x → 2x | 41.44–47.14 | Laluan ke bilik utama |
| 70.5–74.2 | 1x | 47.14–50.84 | Laluan pintu rapat (kekal 1x) |
| 74.2–79.0 | 1x | 50.84–55.64 | **BILIK TIDUR UTAMA** |
| 79.0–89.0 | 2x | 55.64–61.18 | Pan ke pintu kaca bilik air |
| 89.0–101.5 | 1x | 61.18–73.68 | **BILIK AIR 1**: jubin, sinki, pemanas air (pan pantas, kekal 1x) |
| 101.5–104.0 | 2x | 73.68–75.20 | Keluar bilik air |
| 104.0–108.5 | 4x | 75.20–77.04 | Dinding putih kosong (segmen pendek; kelajuan sebenar memuncak kira-kira 3.5x) |
| 108.5–113.0 | 2x | 77.04–79.29 | Pintu ke koridor |
| 113.0–122.5 | **4x** | 79.29–82.40 | Koridor panjang |
| 122.5–127.8 | 2x | 82.40–85.32 | Nyahpecut; pintu bilik 2 dibuka |
| 127.8–131.5 | 1x | 85.32–89.02 | **BILIK TIDUR 2** |
| 131.5–147.0 | 2x | 89.02–97.31 | Pan & ke pintu bilik air 2 |
| 147.0–151.0 | 1x | 97.31–101.31 | **BILIK AIR 2** |
| 151.0–156.8 | 2x | 101.31–104.75 | Pan & keluar |
| 156.8–160.5 | 1x | 104.75–108.45 | **BILIK TIDUR 3** |
| 160.5–179.6 | 2x | 108.45–118.55 | Pan, pusingan −111°, pandangan ke ruang tamu, pusingan +97° (dihadkan 2x) |
| 179.6–182.6 | 1x | 118.55–121.55 | **RUANG KELUARGA** |
| 182.6–189.0 | **4x** | 121.55–124.48 | Koridor ke bilik 4 |
| 189.0–192.6 | 2x | 124.48–126.55 | Nyahpecut; pintu bilik 4 dibuka |
| 192.6–196.0 | 1x | 126.55–129.95 | **BILIK TIDUR 4** |
| 196.0–208.6 | 2x | 129.95–136.79 | Pan & ke bilik 5 |
| 208.6–212.6 | 1x | 136.79–140.79 | **BILIK TIDUR 5** |
| 212.6–223.2 | 2x | 140.79–146.63 | Pan keluar, pintu kaca bilik air 3 |
| 223.2–227.5 | 1x | 146.63–150.93 | **BILIK AIR 3**: shower hujan |
| 227.5–239.7 | 2x | 150.93–157.58 | Pan, berundur, keluar |
| 239.7–245.0 | 1x | 157.58–162.88 | **RUANG DAPUR** |
| 245.0–254.0 | 2x | 162.88–167.65 | Kaunter konkrit & sinki |
| 254.0–259.8 | 3x | 167.65–170.33 | Laluan belakang |
| 259.8–264.0 | 1x | 170.33–174.53 | **RUANG DOBI** |
| 264.0–269.3 | 2x | 174.53–177.72 | Ke pintu stor |
| 269.3–272.5 | 1x | 177.72–180.92 | **RUANG STOR** |
| 272.5–275.0 | 2x | 180.92–182.72 | Keluar stor |
| 275.0–278.5 | 1x | 182.72–186.22 | Whip pan (kekal 1x) |
| 278.5–284.5 | 2x → 3x | 186.22–189.49 | Kembali ke ruang tamu |
| 284.5–295.5 | 1x | 189.49–200.44 | Penutup: ruang tamu, siling cove, pintu utama |

Jadual penuh semua segmen ada dalam `work/plan2.txt` / `data/plan2.py`.

**Penyimpangan daripada garis panduan (sengaja):**
- Bilik tidur menggunakan **2x** untuk pan dalam bilik, bukan 1.5x. Kelajuan pecahan menghasilkan judder yang ketara (indeks 0.14 berbanding 0.055 untuk integer), jadi integer terdekat dipilih. Pendedahan setiap bilik tetap pada 1.0x.
- Laluan pintu rapat, whip pan dan pan pantas di bilik air 1 dikekalkan pada 1.0x atas sebab keselesaan putaran.

---

### 3. Jadual pemetaan ruang

| No. | Ruang | Dimensi | Masuk asal | Keluar asal | Masuk output | Keluar output | Label muncul | Label hilang | Keyakinan |
|---|---|---|---|---|---|---|---|---|---|
| 01 | PORCH | 15′ × 11′ | 19.5* | 45.5 | 14.8 | 30.1 | 7.86 | 12.86 | Tinggi – disahkan pelan |
| 02 | RUANG TAMU | 16′ × 15′ | 45.5 | 55.5 | 30.1 | 38.4 | 30.99 | 35.68 | Tinggi – disahkan pelan |
| 03 | RUANG MAKAN | 15′ × 11′ | 55.5 | 61.5 | 38.4 | 43.2 | 38.79 | 41.48 | Tinggi – disahkan pelan |
| 04 | BILIK TIDUR UTAMA | 17′ × 14′ | 72.6 | 112.5 | 49.2 | 79.0 | 51.19 | 55.68 | Tinggi – disahkan pelan |
| 05 | BILIK AIR 1 | 9′ × 6′ | 89.5 | 103.5 | 61.7 | 75.0 | 61.53 | 66.53 | Tinggi – disahkan pelan |
| 06 | BILIK TIDUR 2 | 12′ × 12′ | 128.0 | 140.6 | 85.5 | 93.8 | 86.23 | 89.08 | Tinggi – disahkan pelan |
| 07 | BILIK AIR 2 | 8′ × 5′ | 145.5 | 155.5 | 96.3 | 103.8 | 97.66 | 101.36 | Tinggi – disahkan pelan |
| 08 | BILIK TIDUR 3 | 12′ × 12′ | 156.8 | 172.0 | 104.8 | 114.5 | 105.10 | 108.52 | Tinggi – disahkan pelan |
| 09 | RUANG KELUARGA | 13′ × 12′ | 177.5 | 183.0 | 117.2 | 121.9 | 118.90 | 121.96 | Tinggi – disahkan pelan |
| 10 | BILIK TIDUR 4 | 12′ × 11′ | 192.8 | 203.5 | 126.8 | 134.0 | 126.90 | 130.00 | Tinggi – disahkan pelan |
| 11 | BILIK TIDUR 5 | 12′ × 11′ | 209.0 | 216.5 | 137.2 | 143.0 | 138.02 | 140.84 | Tinggi – disahkan pelan |
| 12 | BILIK AIR 3 | 7′ × 5′ | 222.5 | 238.0 | 146.0 | 156.5 | 147.30 | 151.00 | Tinggi – disahkan pelan |
| 13 | RUANG DAPUR | 13′ × 12′ | 239.5 | 255.0 | 157.4 | 168.1 | 158.37 | 162.92 | Tinggi – disahkan pelan |
| 14 | RUANG DOBI | 8′ × 5′ | 259.5 | 268.5 | 170.0 | 177.1 | 170.68 | 174.60 | Tinggi – disahkan pelan |
| 15 | RUANG STOR | 9′ × 6′ | 268.8 | 274.5 | 177.3 | 182.3 | 178.07 | 180.96 | Tinggi – disahkan pelan |

Masa dalam saat. \* Porch kelihatan penuh dari 12 s sumber (bingkai paling stabil), dan kamera melangkah masuk pada 19.5 s. Label dipaparkan semasa pandangan stabil 12–18 s.

**Pengesahan dengan pelan lantai (Ground Floor Plan, skala 1/8″ = 1′):** laluan kamera dipadankan dengan susun atur pelan menggunakan bingkai sebenar dan arah pusingan kamera (pusingan positif = ke kanan, disahkan pada 186→190 s).

| Ruang (label) | Nama dalam pelan | Bukti padanan |
|---|---|---|
| PORCH | Porch | Di hadapan pintu utama D1 |
| RUANG TAMU | Living Area | Ruang pertama selepas D1. Penutup video kembali ke sini |
| RUANG MAKAN | Dining Area | Terus di belakang Living Area dalam ruang terbuka yang sama. Kamera bergerak ke utara (zon kipas kedua), kemudian belok kanan ke bukaan 6′ menuju bilik utama |
| BILIK TIDUR UTAMA | Master Bedroom | Dimasuki dari Dining melalui laluan sisi. 2 tingkap W1. Satu-satunya bilik dengan en-suite |
| BILIK AIR 1 | Bath 1 | En-suite bilik utama (pintu D4) |
| BILIK TIDUR 2 | Bedroom 2 | Dari bilik utama, koridor menghala ke utara dengan pintu kaca Bath 3 di hujungnya (116 s). Kamera belok **kanan** ke pintu pertama, kemudian belok **kiri** (dinding utara) ke bilik air. Hanya Bedroom 2 mempunyai pintu bilik air di sebelah utara |
| BILIK AIR 2 | Bath 2 | Bilik air **berkongsi** (dua pintu D5) antara Bedroom 2 & 3. Kamera masuk dari Bilik 2 dan keluar terus ke Bilik 3 (145–157 s) |
| BILIK TIDUR 3 | Bedroom 3 | Dimasuki dari Bath 2. Keluar melalui D3 ke Family Area dengan pandangan ke Dining/Living (172–177 s) |
| RUANG KELUARGA | Family Area | Ruang tengah antara Bilik 3, Dapur dan koridor pendek ke Bilik 4/5 & Bath 3 |
| BILIK TIDUR 4 | Bedroom 4 | Pada 186 s koridor pendek menghadap pintu kaca Bath 3 dengan pintu kiri & kanan. Kamera masuk pintu **kanan** (timur) = Bedroom 4 |
| BILIK TIDUR 5 | Bedroom 5 | Pintu bertentangan (kiri/barat). Semasa keluar dari Bilik 4 (205 s), dapur kelihatan di sebelah kiri dan Bath 3 di kanan, sepadan dengan pelan |
| BILIK AIR 3 | Bath 3 | Hujung koridor antara Bedroom 5 & 4, pintu kaca D4 |
| RUANG DAPUR | Kitchen | Barat Family Area |
| RUANG DOBI | Wash | Utara dapur, melalui pintu D2 |
| RUANG STOR | Store | Dimasuki dari Wash melalui pintu D3 |

Catatan:
- Penomboran bilik dalam video **sama** dengan penomboran pelan. Tiada label perlu ditukar.
- Ruang Makan **bukan** kawasan kaunter dapur (calon alternatif sebelum ini telah ditolak).
- Veranda (dalam pelan) tidak dimasuki kamera dan tidak tersenarai dalam senarai klien, jadi tiada label.
- Dimensi label kekal **tepat seperti senarai klien**. Pelan menunjukkan porch dengan ukuran 13′-9″ (kedalaman, mungkin termasuk tangga) berbanding 15′ × 11′ dalam senarai. Ini dicatat sahaja dan tidak diubah.
- Pelan ada jadual keluasan (ft²/m²). Angka ini **tidak** digunakan atau dipaparkan, mengikut arahan (tiada kaki persegi). Lokasi dan gaya rumah masih menunggu maklumat.
- Keluasan kaki persegi tidak dikira dan tidak dipaparkan.

---

### 4. Pelan masa overlay

Peraturan (`data/overlay.py` → `work/overlay.json`):
1. Label muncul **0.35 s selepas** segmen 1.0x ruang bermula. Jika kamera masih berputar (putaran × kelajuan ≥ 30°/s), kemunculan ditangguhkan sehingga +1.2 s.
2. Label hilang **0.4 s sebelum** kelajuan melebihi 1.25x, jadi tiada label semasa pecutan.
3. Tempoh 2.6–5.0 s. Fade-out 0.35 s.
4. Satu label pada satu masa. Kedudukan tetap untuk semua ruang.

Masa muncul dan hilang ada dalam jadual §3. Semua 15 label jatuh dalam segmen 1.0x.

---

### 5. Tiga opsyen reka bentuk label (pada bingkai footage sebenar)

Fon: **Montserrat** (nama ruang, SemiBold/Bold) dan **Poppins** (dimensi, Medium), kedua-duanya lesen SIL OFL. Animasi: naik 18–22 px + fade-in 0.55–0.6 s, ease-out kubik, **tiada lantunan atau overshoot**. Fade-out 0.35 s.

| Opsyen | Gaya | Kedudukan | Ciri |
|---|---|---|---|
| **A – Garis Arkitek** | Garis menegak emas lembut 4 px, nama Montserrat Bold 52 px, dimensi Poppins 38 px warna krim | Kiri bawah (y ≈ 1196–1320) | Garis tumbuh dari bawah, kemudian teks naik berperingkat. Paling bersih dan "premium hartanah". |
| **B – Kad Kaca Minimal** | Kad kaca berkabut (blur 16, tint gelap 34%, sempadan 1.5 px, bucu 22 px), nama Montserrat SemiBold 44 px, garis pemisah, dimensi Poppins 34 px | Tengah atas (y ≈ 452), di dalam potongan cover 1:1 | Paling mudah dibaca pada latar terang (siling putih). Lebih menonjol. |
| **C – Garis Dimensi** | Nama Montserrat Bold 50 px, dimensi di antara garis ukuran gaya lukisan arkitek ⊢—— 17′ × 14′ ——⊣ | Kiri bawah | Garis ukuran "dilukis" keluar dari tengah. Paling bertema arkitektur. |

**Zon selamat** (lihat panel ke-4 setiap pratonton): semua label berada dalam kotak x 64–930, y 420–1440. Kotak ini mengelakkan UI atas TikTok/Reels (≈150 px), butang kanan (≈150 px) dan kapsyen/nama akaun bawah (≈480 px), dan berada dalam potongan cover 1:1 (y 420–1500) dan 4:5 (y 285–1635).

Fail:
- `LABEL-OPSYEN-{A,B,C}-pratonton.jpg`: Ruang Tamu, Bilik Tidur Utama, Bilik Air 1 dan panduan zon selamat.
- `LABEL-OPSYEN-{A,B,C}-animasi-BilikTidurUtama.mp4`: klip 8 s daripada pratonton bersih (output 49.4–57.4 s) dengan animasi masuk/keluar pada masa sebenar (51.19–55.68 s).

---

### 6. Pratonton bersih penuh

`SHT-v2-PRATONTON-BERSIH-1080x1920-25fps.mp4`: tiada hook, label, dimensi, maklumat hartanah, grafik, logo, outro, muzik, SFX, trek audio, transisi buatan atau grading.

---

### 7. Laporan QC teknikal

| Semakan | Keputusan | Status |
|---|---|---|
| Format | H.264 High, 1080×1920, yuv420p, BT.709, 25/1 fps CFR (0 selang tidak sekata), 5012 bingkai, 200.48 s, ~16.3 Mbps (CRF 14) | Lulus |
| Trek audio | Tiada (video sahaja) | Lulus |
| Nyahkod penuh | Tiada ralat | Lulus |
| Duplikasi bingkai | 0 bingkai berulang. Langkah sumber setiap bingkai: min 1, maks 5 | Lulus |
| Interpolasi / blending | Tiada. Setiap bingkai output ialah bingkai sumber asli | Lulus |
| One-take / kesinambungan | Indeks sumber sentiasa menaik. Bingkai pertama (0.0 s) dan terakhir (295.45 s) sumber digunakan (PSNR vs sumber 47.7 / 48.0 dB). Jurang maksimum 5 bingkai sumber (0.2 s) pada 5x | Lulus |
| Tiada bahagian hilang | Semua 15 ruang hadir. Tiada potongan | Lulus |
| Pecutan licin | Perubahan kelajuan maks 0.196x sebingkai. Ramp smootherstep 0.85–1.75 s | Lulus |
| Judder (indeks keseragaman gerakan) | 0.070 (sumber 0.04; Fasa 1 0.055–0.069) | Lulus |
| Putaran (yaw) pada output | >60°/s: 4.5 s · >90°/s: 0.16 s · >120°/s: 0 s. Puncak 95°/s (pusingan keluar Bilik 3 pada 2x) dan 94°/s (pintu bilik utama pada 1x, iaitu gerakan asal kamera) | Lulus (dipantau) |
| Pendedahan semula jadi | Semua pendedahan ruang pada 1.0x. Nyahpecut tamat sebelum ambang pintu | Lulus |
| Kabur berlebihan | Tiada kabur ditambah. Kabur gerakan sama dengan rakaman asal | Lulus |
| Crop / herotan | Tiada. cropdetect = 1080:1920:0:0 pada 5010/5012 bingkai (2 bingkai pertama ialah tetingkap pemanasan penapis). Tiada skala, tiada stabilisasi | Lulus |
| Ketepatan nama & dimensi | Nama dan dimensi disalin tepat daripada senarai klien. Tiada kaki persegi | Lulus |
| Pengenalpastian ruang | Semua 15 ruang dipadankan dengan pelan lantai klien (§3), termasuk penomboran Bilik 2–5 dan Bilik Air 1–3 | Lulus |

Nota analisis: 1.4% bingkai output (dinding putih kosong tanpa tekstur) gagal dijejak aliran optik. Bingkai ini dikecualikan daripada statistik putaran (satu puncak palsu 357°/s pada 75.5 s ialah kegagalan penjejakan pada dinding kosong, bukan putaran sebenar).

---

### 8. Perlu keputusan sebelum produksi akhir

1. **Arah suntingan v2** (maks 5x, 3:20.5) diluluskan?
2. **Opsyen label** pilihan: A, B atau C.
3. (Pilihan) Maklumat hartanah: lokasi dan gaya. Tidak akan dipaparkan sehingga dibekalkan.

Pemetaan ruang tidak lagi memerlukan pengesahan; semuanya sepadan dengan pelan lantai.

---

### Fail
- Skrip: `data/plan2.py` (pelan), `data/render.py` (render, `--plan plan2`), `data/overlay.py` (pemetaan & masa label), `data/chart2.py` (carta), `design/label.html` + `design/shoot.js` (label).
- Output: `renders/fasa1b/` (tidak di-commit; video diserahkan terus).
