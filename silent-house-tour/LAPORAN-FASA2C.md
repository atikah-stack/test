# SILENT HOUSE TOUR – PN. SITI MADIEHA
## Fasa 2C: Speed Ramp Dinamik Dipertingkat & Optimum Rentak

**Status:** pratonton untuk kelulusan rentak. Ini bukan render produksi akhir; render akhir menunggu maklumat hartanah dan kelulusan anda.

**Fail:** `SHT-FASA2C-OPSYEN-A-PACING-1080x1920-25fps.mp4` (fail berasingan). Semua fail terdahulu dikekalkan:
- `renders/fasa1b/` (master bersih V2)
- `renders/fasa2/`
- `renders/fasa2b/`
- `data/plan2.py`

Rakaman asal juga tidak diubah.

---

### 1. Ringkasan

| Perkara | Fasa 2B | **Fasa 2C** |
|---|---|---|
| Durasi | 3:20.48 (200.48 s, 5012 bingkai) | **3:00.08 (180.08 s, 4502 bingkai)** |
| Jimat | – | **20.40 s (−10.2%)** |
| Pelan | `data/plan2.py` | `data/plan3.py` (baharu) |
| Julat kelajuan | 1.0–5.0x | 1.0–5.0x, integer pada segmen stabil |
| Segmen dipercepat | – | 21 daripada 53 |
| Label | 15, Opsyen A, x120/y1140 | 15, reka bentuk dan kedudukan sama, masa dijana semula |

**Sasaran 2:45–3:00:** dicapai pada had atas (3:00.08). Saya **tidak** memaksa lebih pendek kerana baki masa 1x diperlukan untuk:
- pendedahan 15 ruang, dengan label boleh dibaca 3–5 s;
- laluan pintu rapat dan whip pan, yang kekal 1x;
- zon rizab hook pembukaan (≈9.5 s) dan penutup (≈5.5 s).

Untuk turun ke 2:45, pan dalam bilik perlu dinaikkan melebihi 3x semasa kamera berpusing 30–40°/s. Ini akan menghasilkan putaran 120–160°/s yang tidak selesa.

![Carta](renders/fasa2c/carta-speed-ramp-2C.png)

---

### 2. Kaedah analisis semula

1. Setiap segmen dianalisis semula menggunakan data gerakan sumber (optical flow): kadar putaran (yaw) purata, p90 dan maksimum, serta pergerakan ke hadapan. Pusingan terperinci dikira bagi setiap tetingkap 1 s.
2. **Peraturan kelajuan:** kelajuan × putaran p90 asal ≤ ~90°/s. Kelajuan dipilih mengikut kategori strategi:
   - hero dan pendedahan ruang: 1x;
   - showcase ruang: 1–2x;
   - pan berulang: 2–3x;
   - pergerakan antara ruang: 3–4x;
   - koridor dan kawasan kurang maklumat: 4–5x.
3. Bingkai sebenar disemak bagi urutan pintu utama (36–46 s) dan penutup (280–295 s).
4. **Dikekalkan 1x:**
   - hero fasad;
   - pandangan penuh pintu kaligrafi;
   - semua pendedahan ruang;
   - laluan pintu rapat bilik utama (putaran sehingga 74°/s);
   - pan pantas bilik air 1 (sehingga 43°/s);
   - whip pan 275–278.5 s (sehingga 52°/s).
5. **Diuji dan ditolak:**
   - Berjalan ke rumah 3x→4x dan koridor bilik 4 4x→5x: segmen terlalu pendek, jadi ramp yang lebih panjang menghapuskan penjimatan (koridor malah 0.3 s lebih perlahan). Kedua-duanya dikekalkan.
   - Bahagian 168–179.6 s (keluar bilik 3 → ruang keluarga) pada 2x↔3x berselang-seli: menghasilkan naik-turun kelajuan empat kali dalam 11 s. Diratakan kepada 2x tetap untuk kelancaran (kos ≈1 s).

---

### 3. Bahagian yang dipercepat: perbandingan kelajuan 2B vs 2C

| Asal (s) | Kandungan | 2B | 2C | Output 2B (s) | Output 2C (s) | Jimat (s) | Status |
|---|---|---|---|---|---|---|---|
| 0.0–3.5 | Eksterior: hero shot fasad (rizab hook) | 1x | 1x | 3.50 | 3.50 | +0.00 | Kekal |
| 3.5–12.0 | Eksterior: berjalan menghampiri porch (4x diuji: tiada jimat kerana ramp lebih panjang - kekal 3x) | 3x | 3x | 4.01 | 4.01 | +0.00 | Kekal |
| 12.0–17.0 | Porch: tiang hitam & siling (rizab maklumat hartanah 12-14 s) [PORCH] | 1x | 1x | 5.00 | 5.00 | +0.00 | Kekal |
| 17.0–31.0 | Melintasi porch & naik tangga (berjalan berulang) | 1x/5x | 5x | 5.61 | 4.47 | +1.14 | **Dipercepat** |
| 31.0–36.5 | Menghampiri pintu utama (putaran ~1 deg/s) | 2x | 3x | 3.02 | 2.42 | +0.60 | **Dipercepat** |
| 36.5–39.5 | Pintu utama: pandangan penuh panel kaligrafi | 1x | 1x | 3.00 | 3.00 | +0.00 | Kekal |
| 39.5–46.0 | Close-up panel & tangan membuka pintu | 1x | 2x | 6.50 | 3.79 | +2.71 | **Dipercepat** |
| 46.0–50.0 | Ruang tamu: pendedahan siling cove LED [RUANG TAMU] | 1x | 1x | 4.00 | 4.00 | +0.00 | Kekal |
| 50.0–55.5 | Ruang tamu: pan perlahan | 1x/2x | 2x | 3.79 | 3.29 | +0.50 | **Dipercepat** |
| 55.5–58.5 | Ruang makan (Dining Area) [RUANG MAKAN] | 1x | 1x | 3.00 | 3.00 | -0.00 | Kekal |
| 58.5–68.0 | Pan & laluan ke bilik utama (putaran <=10 deg/s) | 2x/3x | 4x | 4.18 | 3.71 | +0.47 | **Dipercepat** |
| 68.0–70.5 | Nyahpecut ke pintu bilik utama | 2x | 2x | 1.52 | 1.52 | -0.00 | Kekal |
| 70.5–74.2 | Laluan pintu rapat bilik utama (kekal 1x) | 1x | 1x | 3.70 | 3.70 | +0.00 | Kekal |
| 74.2–78.5 | Bilik tidur utama: pendedahan, dua tingkap [BILIK TIDUR UTAMA] | 1x | 1x | 4.30 | 4.30 | +0.00 | Kekal |
| 78.5–84.5 | Bilik tidur utama: pan ke pintu bilik air | 1x/2x | 3x | 3.52 | 2.75 | +0.77 | **Dipercepat** |
| 84.5–91.5 | Pintu kaca bilik air & melalui bingkai pintu | 2x/1x | 2x | 5.02 | 3.77 | +1.25 | **Dipercepat** |
| 91.5–101.5 | Bilik air 1: pendedahan & pan sinki/pemanas air (pan pantas - kekal 1x) [BILIK AIR 1] | 1x | 1x | 10.00 | 10.00 | +0.00 | Kekal |
| 101.5–110.5 | Keluar bilik air 1, dinding kosong, buka pintu | 2x/4x | 3x | 4.36 | 3.59 | +0.77 | **Dipercepat** |
| 110.5–120.0 | Koridor panjang (putaran <=10 deg/s) | 2x/4x | 5x | 3.37 | 2.45 | +0.93 | **Dipercepat** |
| 120.0–122.5 | Hujung koridor | 4x | 3x | 0.99 | 0.99 | -0.01 | Kekal |
| 122.5–127.8 | Nyahpecut - pintu bilik tidur 2 dibuka | 2x | 2x | 2.92 | 2.92 | +0.00 | Kekal |
| 127.8–131.5 | Bilik tidur 2: tingkap & kipas [BILIK TIDUR 2] | 1x | 1x | 3.70 | 3.70 | +0.00 | Kekal |
| 131.5–136.5 | Bilik tidur 2: pan (putaran pantas 134-136 s) | 2x | 2x | 2.77 | 2.77 | -0.00 | Kekal |
| 136.5–147.0 | Pan dinding & ke pintu bilik air 2 | 2x | 3x | 5.52 | 4.25 | +1.27 | **Dipercepat** |
| 147.0–151.0 | Bilik air 2: jubin herringbone kelabu [BILIK AIR 2] | 1x | 1x | 4.00 | 4.00 | -0.00 | Kekal |
| 151.0–156.8 | Bilik air 2: pan & keluar ke bilik 3 | 2x | 3x | 3.44 | 3.11 | +0.33 | **Dipercepat** |
| 156.8–160.5 | Bilik tidur 3: tingkap & kipas [BILIK TIDUR 3] | 1x | 1x | 3.70 | 3.70 | -0.00 | Kekal |
| 160.5–168.0 | Bilik tidur 3: pan & pusingan -111 deg | 2x | 2x | 4.02 | 4.02 | +0.00 | Kekal |
| 168.0–179.6 | Keluar bilik 3, pandangan ke ruang tamu & pusingan ke ruang keluarga (pan pantas 172-173 s; 2x tetap - elak naik-turun kelajuan) | 2x | 2x | 6.07 | 6.07 | +0.00 | Kekal |
| 179.6–182.6 | Ruang keluarga (Family Area) [RUANG KELUARGA] | 1x | 1x | 3.00 | 3.00 | -0.00 | Kekal |
| 182.6–189.0 | Koridor ke bilik tidur 4 (5x diuji: lebih perlahan kerana ramp - kekal 4x) | 4x | 4x | 2.93 | 2.93 | -0.00 | Kekal |
| 189.0–192.6 | Nyahpecut - pintu bilik tidur 4 dibuka | 2x | 2x | 2.07 | 2.07 | +0.00 | Kekal |
| 192.6–196.0 | Bilik tidur 4: tingkap [BILIK TIDUR 4] | 1x | 1x | 3.40 | 3.40 | -0.00 | Kekal |
| 196.0–204.0 | Bilik tidur 4: pan (putaran sehingga 42 deg/s) | 2x | 2x | 4.27 | 4.27 | +0.00 | Kekal |
| 204.0–208.6 | Keluar ke pintu bilik tidur 5 | 2x | 3x | 2.57 | 2.28 | +0.29 | **Dipercepat** |
| 208.6–212.6 | Bilik tidur 5: tingkap & kipas [BILIK TIDUR 5] | 1x | 1x | 4.00 | 4.00 | -0.00 | Kekal |
| 212.6–223.2 | Bilik tidur 5: pan keluar & pintu kaca bilik air 3 | 2x | 3x | 5.84 | 4.71 | +1.13 | **Dipercepat** |
| 223.2–227.5 | Bilik air 3: shower hujan, jubin kelabu [BILIK AIR 3] | 1x | 1x | 4.30 | 4.30 | -0.00 | Kekal |
| 227.5–230.0 | Bilik air 3: pan | 2x | 3x | 1.52 | 1.41 | +0.11 | Kekal |
| 230.0–236.0 | Bilik air 3: kamera berundur (putaran <=9 deg/s) | 2x | 4x | 3.00 | 1.73 | +1.27 | **Dipercepat** |
| 236.0–239.7 | Keluar bilik air 3 | 2x | 3x | 2.12 | 1.82 | +0.30 | **Dipercepat** |
| 239.7–244.0 | Dapur: pendedahan ruang & tingkap [RUANG DAPUR] | 1x | 1x | 4.30 | 4.30 | +0.00 | Kekal |
| 244.0–252.0 | Dapur: pan kaunter konkrit & sinki (putaran <=4 deg/s) | 1x/2x | 3x | 4.77 | 3.26 | +1.52 | **Dipercepat** |
| 252.0–259.8 | Laluan belakang (pintu belakang) | 2x/3x | 4x | 3.68 | 3.03 | +0.65 | **Dipercepat** |
| 259.8–264.0 | Ruang dobi [RUANG DOBI] | 1x | 1x | 4.20 | 4.20 | -0.00 | Kekal |
| 264.0–269.3 | Ke pintu stor - pintu dibuka | 2x | 3x | 3.19 | 2.94 | +0.25 | **Dipercepat** |
| 269.3–272.5 | Stor (tin cat) [RUANG STOR] | 1x | 1x | 3.20 | 3.20 | -0.00 | Kekal |
| 272.5–275.0 | Keluar stor | 2x | 2x | 1.79 | 1.79 | +0.00 | Kekal |
| 275.0–278.5 | Whip pan 276-278 s (kekal 1x) | 1x | 1x | 3.50 | 3.50 | +0.00 | Kekal |
| 278.5–280.0 | Keluar ke ruang belakang | 2x | 3x | 1.02 | 0.85 | +0.18 | **Dipercepat** |
| 280.0–284.5 | Berjalan kembali ke ruang tamu | 3x | 4x | 2.25 | 1.36 | +0.89 | **Dipercepat** |
| 284.5–290.0 | Melalui ruang makan ke ruang tamu | 1x | 3x | 5.50 | 2.42 | +3.08 | **Dipercepat** |
| 290.0–295.5 | Penutup: ruang tamu, siling cove, pintu utama (rizab outro) | 1x | 1x | 5.45 | 5.45 | -0.00 | Kekal |

Jumlah dijimatkan: 20.40 s (200.48 → 180.08 s)

**Penjimatan terbesar:**
- Melalui ruang makan ke ruang tamu sebelum penutup: −3.08 s.
- Close-up pintu dan tangan membuka pintu: −2.71 s.
- Pan kaunter dapur: −1.52 s.
- Pan ke bilik air 2, keluar bilik air 3, dan berundur dalam bilik air 3: ≈ −1.3 s setiap satu.
- Porch dan tangga: −1.14 s.
- Pintu kaca bilik air 1: −1.25 s.
- Koridor panjang (kini 5x): −0.93 s.

---

### 4. Perbandingan durasi

| Versi | Durasi | % asal |
|---|---|---|
| Rakaman asal | 4:55.52 | 100% |
| Fasa 1 (maks 3x) | 3:42.72 | 75% |
| Fasa 2B (maks 5x) | 3:20.48 | 68% |
| **Fasa 2C (maks 5x)** | **3:00.08** | **61%** |

---

### 5. Persediaan garis masa untuk maklumat hartanah (fasa seterusnya)

Tiada teks atau placeholder dimasukkan. Garis masa disusun supaya ada ruang kosong untuk elemen yang akan dibekalkan:

| Zon | Masa output | Kandungan visual | Untuk |
|---|---|---|---|
| **Rizab pembukaan** | **0.00–9.51 s** | Hero fasad 1x (0–3.5 s), berjalan ke rumah 3x (3.5–7.5 s), porch 1x (7.5–9.5 s) | Hook pembukaan, Harga Asas Bermula, lokasi, bilangan bilik tidur dan bilik air |
| Label PORCH | 9.51–13.70 s | Porch 1x (sambungan) | Label ruang pertama selepas maklumat hartanah |
| **Rizab penutup** | **174.59–180.08 s** | Ruang tamu, siling cove, pintu utama (1x, simetri) | Outro / CTA (jika diperlukan) |

Label PORCH sengaja dimulakan pada 14 s asal (bukan 12.35 s) supaya 0–9.5 s pertama bebas daripada label ruang. Jika maklumat hartanah memerlukan lebih masa, saya boleh:
- melanjutkan segmen eksterior pada 1x–2x; atau
- meletakkan maklumat di atas laluan porch.

Keputusan ini dibuat selepas teks dibekalkan.

---

### 6. Jadual masa overlay (dijana semula daripada pemetaan baharu)

Masa label dikira semula daripada pemetaan sumber→output plan3, bukan disalin daripada 2B. Peraturan sama seperti 2B:
- muncul 0.35 s selepas segmen 1x bermula (ditunda jika kamera berpusing);
- fade-out tamat sebelum kelajuan > 1.5x, kamera keluar ruang, atau had 5.0 s.

| No. | Ruang | Dimensi | Masuk asal | Keluar asal | Masuk output | Keluar output | Label muncul | Label hilang | Tempoh | Penentu tamat | Keyakinan |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01 | PORCH | 15′ × 11′ | 12.0 | 45.5 | 7.5 | 25.7 | 9.51 | 13.70 | 4.19 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 02 | RUANG TAMU | 16′ × 15′ | 45.5 | 55.5 | 25.7 | 33.5 | 26.55 | 30.66 | 4.11 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 03 | RUANG MAKAN | 15′ × 11′ | 55.5 | 61.5 | 33.5 | 38.2 | 33.84 | 37.38 | 3.54 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 04 | BILIK TIDUR UTAMA | 17′ × 14′ | 72.6 | 112.5 | 43.8 | 70.5 | 45.77 | 50.38 | 4.61 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 05 | BILIK AIR 1 | 9′ × 6′ | 89.0 | 103.5 | 54.7 | 67.5 | 56.94 | 61.94 | 5.00 s | had 5.0 s | Tinggi – disahkan pelan |
| 06 | BILIK TIDUR 2 | 12′ × 12′ | 128.0 | 140.6 | 76.4 | 84.2 | 77.10 | 80.38 | 3.28 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 07 | BILIK AIR 2 | 8′ × 5′ | 145.5 | 155.5 | 85.8 | 93.0 | 87.26 | 91.58 | 4.32 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 08 | BILIK TIDUR 3 | 12′ × 12′ | 156.8 | 172.0 | 94.0 | 103.7 | 94.37 | 98.22 | 3.85 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 09 | RUANG KELUARGA | 13′ × 12′ | 177.5 | 183.0 | 106.5 | 111.2 | 108.16 | 111.21 | 3.05 s | keluar ruang | Tinggi – disahkan pelan |
| 10 | BILIK TIDUR 4 | 12′ × 11′ | 192.8 | 203.5 | 116.0 | 123.2 | 116.17 | 119.70 | 3.53 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 11 | BILIK TIDUR 5 | 12′ × 11′ | 209.0 | 216.5 | 126.2 | 131.7 | 127.00 | 130.42 | 3.42 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 12 | BILIK AIR 3 | 7′ × 5′ | 222.5 | 238.0 | 133.8 | 142.6 | 135.15 | 139.42 | 4.27 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 13 | RUANG DAPUR | 13′ × 12′ | 239.5 | 255.0 | 143.5 | 152.2 | 144.53 | 148.70 | 4.17 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 14 | RUANG DOBI | 8′ × 5′ | 259.5 | 268.5 | 154.0 | 160.8 | 154.68 | 159.18 | 4.50 s | kelajuan >1.5x | Tinggi – disahkan pelan |
| 15 | RUANG STOR | 9′ × 6′ | 268.8 | 274.5 | 161.0 | 166.0 | 161.82 | 165.14 | 3.32 s | kelajuan >1.5x | Tinggi – disahkan pelan |

**Semakan:**
- 15/15 label hadir, dan setiap label padan dengan ruangnya (lihat lembaran).
- Tiada tindihan: jurang minimum 2.6 s.
- Setiap label dalam julat masuk/keluar ruangnya.
- Tempoh 3.05–5.00 s.
- Kelajuan semasa label 1.00–1.39x. Tiada label pada 2x ke atas.
- Putaran semasa label: maksimum 46°/s (Bilik Tidur 4, pan perlahan asal 1x).

---

### 7. Pengesahan zon selamat

Reka bentuk dan kedudukan sama dengan 2B (x 120, y 1140, Montserrat Bold 52 / Poppins Medium 38, garis emas 4 px, bayang sedia ada). Kotak piksel dikira pada **setiap bingkai** label, termasuk animasi masuk dan keluar.

| No. | Ruang | Masa label (s) | Bingkai | Kotak piksel sebenar | Status |
|---|---|---|---|---|---|
| 01 | PORCH | 9.51–13.70 | 105 | x 112–366, y 1137–1269 | Lulus |
| 02 | RUANG TAMU | 26.55–30.66 | 103 | x 112–555, y 1137–1269 | Lulus |
| 03 | RUANG MAKAN | 33.84–37.38 | 88 | x 112–604, y 1137–1268 | Lulus |
| 04 | BILIK TIDUR UTAMA | 45.77–50.38 | 115 | x 112–742, y 1137–1268 | Lulus |
| 05 | BILIK AIR 1 | 56.94–61.94 | 125 | x 112–470, y 1137–1268 | Lulus |
| 06 | BILIK TIDUR 2 | 77.10–80.38 | 82 | x 112–562, y 1137–1270 | Lulus |
| 07 | BILIK AIR 2 | 87.26–91.58 | 108 | x 112–480, y 1137–1270 | Lulus |
| 08 | BILIK TIDUR 3 | 94.37–98.22 | 96 | x 112–562, y 1137–1270 | Lulus |
| 09 | RUANG KELUARGA | 108.16–111.21 | 77 | x 112–707, y 1137–1270 | Lulus |
| 10 | BILIK TIDUR 4 | 116.17–119.70 | 88 | x 112–568, y 1137–1270 | Lulus |
| 11 | BILIK TIDUR 5 | 127.00–130.42 | 86 | x 112–563, y 1137–1270 | Lulus |
| 12 | BILIK AIR 3 | 135.15–139.42 | 107 | x 112–481, y 1137–1269 | Lulus |
| 13 | RUANG DAPUR | 144.53–148.70 | 104 | x 112–596, y 1137–1270 | Lulus |
| 14 | RUANG DOBI | 154.68–159.18 | 113 | x 112–537, y 1137–1269 | Lulus |
| 15 | RUANG STOR | 161.82–165.14 | 83 | x 112–541, y 1137–1268 | Lulus |

**Keseluruhan:** x 112–742, y 1137–1270, di dalam kotak selamat gabungan (x 60–930, y 220–1440).
- Jarak ke sempadan kotak: kiri 52 px, kanan 188 px, bawah 170 px.
- Label berada dalam cover 1:1 (y 420–1500) dan 4:5 (y 285–1635).

Lembaran: `LEMBARAN-PENGESAHAN-ZON-SELAMAT-15-RUANG-2C.jpg`.

---

### 8. QC teknikal & visual

| Semakan | Keputusan | Status |
|---|---|---|
| Format | H.264 High, 1080×1920 (9:16), yuv420p, BT.709, 25/1 fps CFR (0 selang tidak sekata), 4502 bingkai, 180.08 s, ~16.5 Mbps (CRF 14, preset slow) | Lulus |
| Audio | Tiada trek audio (1 aliran video) | Lulus |
| Nyahkod penuh | Tiada ralat | Lulus |
| Bingkai berulang | 0. Langkah sumber min 1, maks 5 | Lulus |
| Interpolasi / blending / stabilisasi / crop | Tiada. Setiap bingkai ialah bingkai sumber asli, 1080×1920 tanpa skala | Lulus |
| One-take | Indeks sumber sentiasa menaik, dari bingkai pertama hingga akhir. Tiada potongan | Lulus |
| Ramp | Smootherstep, perubahan maksimum 0.238x sebingkai (2B: 0.196) | Lulus |
| Putaran output | >60°/s: 5.8 s · >90°/s: 0.32 s · >120°/s: 0 s. Puncak terukur 107°/s pada 69.0 s (dinding putih kosong, 3x) ialah bacaan tidak boleh dipercayai (titik jejak 5–12). Putaran sumber di situ p90 27°/s × 3 = 81°/s | Lulus |
| Judder (indeks keseragaman gerakan) | 0.095 (2B: 0.070). Pada segmen stabil: 1x 0.064, 2x 0.078, 3x 0.095. Peningkatan datang daripada masa ramp yang lebih banyak (50 s vs 39.5 s), kerana kelajuan pecahan semasa ramp menghasilkan langkah bingkai bergilir. Ini tidak dapat dielakkan tanpa interpolasi, yang tidak dibenarkan. Masih di bawah tahap kelajuan pecahan tetap (0.14) yang ditolak dalam Fasa 1 | Lulus (dipantau) |
| Pendedahan ruang | Semua 15 pendedahan pada 1x. Nyahpecut tamat sebelum ambang pintu | Lulus |
| Nama, dimensi & padanan ruang | 15 tangkapan disemak: setiap label pada ruang yang betul. Nama dan dimensi tepat. Tiada kaki persegi, tiada Veranda | Lulus |
| Elemen terlarang | Tiada hook, placeholder, harga, lokasi, keluasan, logo, outro, muzik, SFX atau audio | Lulus |

**Cadangan semakan visual:** tonton bahagian 52–56 s (pintu kaca bilik air 1), 66–73 s (keluar bilik air 1 dan koridor 5x), 139–144 s (bilik air 3 berundur 4x), 148–154 s (kaunter dapur 3x dan laluan belakang 4x) serta 172–175 s (kembali ke ruang tamu sebelum penutup). Bahagian ini paling banyak dipercepat berbanding 2B.

---

### 9. Fail

- `SHT-FASA2C-OPSYEN-A-PACING-1080x1920-25fps.mp4`: pratonton penuh 3:00.08 dengan 15 label.
- `carta-speed-ramp-2C.png`: carta kelajuan 2B vs 2C dan perbandingan durasi.
- `LEMBARAN-PENGESAHAN-ZON-SELAMAT-15-RUANG-2C.jpg`: lembaran zon selamat 15 ruang.
- `tangkapan/01–15-*.png`: tangkapan skrin bersih 1080×1920.
- Skrip:
  - `data/plan3.py`: pelan kelajuan baharu.
  - `data/overlay.py`: `PLAN=plan3` untuk masa label.
  - `data/chart3.py`: carta.
  - `data/render.py --plan plan3 --overlay`: render.

### 10. Langkah seterusnya

1. Kelulusan rentak 2C.
2. Bekalkan teks hook, Harga Asas Bermula, lokasi, bilangan bilik tidur dan bilik air untuk zon rizab 0–9.5 s.
3. Selepas itu: reka bentuk grafik maklumat hartanah (pratonton dahulu), kemudian render produksi akhir selepas kelulusan.
