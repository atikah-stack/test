# SILENT HOUSE TOUR – PN. SITI MADIEHA · Fasa 1: Analisis Rakaman & Speed Ramp

Status: **CADANGAN + PRATONTON untuk kelulusan**. Render penuh belum dibuat.
Semua cadangan di bawah berdasarkan analisis sebenar rakaman: penjejakan gerakan setiap 7386 bingkai (optical flow + RANSAC) dan semakan visual sesaat demi sesaat.

---

## 1. Spesifikasi rakaman asal

| Perkara | Nilai |
|---|---|
| Fail (Drive) | `copy_763E24F1-D7EC-496E-AE0A-80989815D7E6.mov` (1 fail dalam folder) |
| Salinan tempatan | `assets/src/raw-original.mov`: baca sahaja, SHA-256 `2bf3d78f…02b1d3`, tidak diubah |
| Saiz | 427.3 MB |
| Durasi | **295.52 s (4:55.5)** |
| Resolusi | **1080 × 1920 (9:16 menegak)** |
| Kadar bingkai | **25 fps** (7386 bingkai). Masa bingkai sedikit VFR: 1 daripada setiap 100 bingkai berselang 41.7 ms, purata 24.99 fps. Akan diseragamkan ke 25 fps CFR. |
| Codec video | HEVC (H.265) Main, yuv420p 8-bit, BT.709 (SDR), ≈ 11.6 Mbps |
| Audio | AAC 44.1 kHz stereo, **≈ 2 kbps: praktikalnya senyap**. Sesuai dengan "Silent House Tour"; tiada trek audio dalam output Fasa 1. |
| Metadata | `encoder=Lavf57.71.100`, `te_is_reencode=1`, `DreaminaMetaInfo`. Fail ini **sudah dieksport semula** oleh CapCut/Dreamina, bukan fail kamera asal. |
| Nyahkod | Penuh tanpa ralat |

## 2. Urutan ruang (masa asal)

Rakaman ialah **satu pengambilan berterusan (one-take)**: tiada potongan, tiada transisi buatan. Setiap kemasukan bilik ialah pintu yang dibuka secara fizikal. Contohnya tangan kelihatan menolak pintu pada 42–45 s dan 269 s, dan kamera mengikut daun pintu ke dalam.

| # | Masa asal (s) | Ruang | Masuk / keluar |
|---|---|---|---|
| 1 | 0.0 – 18.0 | **Eksterior**: fasad banglo setingkat, tiang hitam, porch | Pembukaan statik 0–3 s, kemudian tolakan ke hadapan |
| 2 | 18.0 – 35.0 | **Porch & tangga** ke pintu utama | Berjalan naik tangga |
| 3 | 35.0 – 46.0 | **Pintu utama**: panel laser-cut kaligrafi (Allah / Muhammad) | Tolakan ke detail; pintu dibuka dengan tangan 42–45 s |
| 4 | 46.0 – 57.5 | **Ruang tamu**: siling cove LED, kipas, lantai berkilat | Masuk 45.5 s |
| 5 | 57.5 – 72.5 | Laluan ke pintu bilik 1 | Pintu dibuka 69–72.5 s |
| 6 | 74.2 – 89.0 | **Bilik tidur 1** (2 tingkap) → pintu kaca berhias daun | Keluar 89 s |
| 7 | 89.0 – 103.5 | **Bilik air 1**: jubin herringbone beige, mangkuk tandas, sinki, pemanas air | Keluar 103 s |
| 8 | 103.5 – 127.8 | Dinding putih → buka pintu → **koridor panjang** → pintu bilik 2 | Pintu dibuka 126–128.6 s |
| 9 | 127.8 – 140.5 | **Bilik tidur 2**: tingkap, kipas | |
| 10 | 140.5 – 156.8 | **Bilik air 2**: jubin herringbone kelabu | Masuk 141 s, keluar 156 s |
| 11 | 156.8 – 172.5 | Bilik 2 (sudut tingkap) → keluar | Pintu 168–172 s |
| 12 | 172.5 – 192.6 | Pandangan dewan dari pintu → **koridor** → pintu bilik 3 | Pintu dibuka 191–193.5 s |
| 13 | 192.6 – 206.0 | **Bilik tidur 3**: dua tingkap | Keluar 203 s |
| 14 | 206.0 – 216.0 | **Bilik tidur 4**: tingkap, kipas | Pintu dibuka 207–209.6 s |
| 15 | 216.0 – 239.7 | Pintu kaca → **Bilik air 3**: shower hujan, jubin kelabu | Keluar 236–240 s |
| 16 | 239.7 – 254.0 | **Dapur**: kaunter konkrit, 2 sinki, tingkap | |
| 17 | 254.0 – 267.0 | Kawasan belakang / ruang basah → pintu stor | Pintu dibuka 267–269.5 s |
| 18 | 269.3 – 276.0 | **Stor** (tin cat) | |
| 19 | 276.0 – 284.5 | Jalan kembali ke ruang tamu | |
| 20 | 284.5 – 295.5 | **Penutup**: ruang tamu, siling cove, pandangan ke pintu utama, tilt ke kipas | Tamat |

## 3. Penilaian kualiti rakaman

| Aspek | Penemuan (diukur) | Penilaian |
|---|---|---|
| **Kestabilan** | Gegaran sisa (frekuensi tinggi) median **0.4 px/bingkai** semasa berjalan; goyangan langkah 1.2–1.4 Hz sangat lemah | Gimbal sangat stabil. **Penstabilan digital tidak diperlukan.** |
| **Pergerakan kamera** | Laju ke hadapan sederhana dan konsisten (≈ 10–20 % skala/s); pan 50–350 px/s | Gaya berjalan perlahan: sesuai untuk speed ramp |
| **Speed ramp sedia ada** | **Tiada.** Masa bingkai berterusan, tiada bingkai digandakan atau dicampur, dan rentak langkah tidak berubah sepanjang video | Semua kelajuan asal = 1.0x |
| **Potongan / transisi sedia ada** | **Tiada.** Lonjakan perubahan imej hanya berlaku semasa melalui pintu (gerakan sebenar), bukan potongan | One-take dikekalkan sepenuhnya |
| **Jeda / gerakan perlahan** | Pembukaan statik 0–3 s; dinding putih kosong 72.6–74, 104–108.5, 131.5–135.5, 163.5–167 dan 196–199.5 s; kamera berundur perlahan 230–236 s | Dipercepatkan atau dikekalkan 1x, ikut kandungan |
| **Gerakan pantas / kabur** | Laluan pintu (kamera rapat dengan daun pintu) pada 70–73, 126–128.6, 191–193.5, 207–209.6 dan 267–269.5 s; whip pan pada 98, 134, 164, 178, 202 dan 276 s | Kabur semula jadi; kelajuan dihadkan (seksyen 6) |
| **Pencahayaan** | Ruang dalaman cerah; tingkap terdedah lebih (pemandangan luar putih) | Tiada pembetulan dalam Fasa 1 (tiada grading diminta) |
| **Pengekodan** | HEVC 11.6 Mbps daripada eksport semula aplikasi | Kualiti baik; render akhir H.264 CRF rendah untuk elak kehilangan generasi |

## 4. Strategi speed ramp

**Prinsip:**
1. **Ruang dan detail seni bina dimainkan pada 1.0x.** Ini termasuk eksterior, pintu utama, ruang tamu, bilik, bilik air dan dapur.
2. **Pergerakan antara ruang dimainkan pada 2.0x.** Koridor panjang dan dinding kosong dimainkan pada **3.0x** (maksimum).
3. **Kelajuan malar hanya integer (1x / 2x / 3x).** Rakaman diubah kelajuan dengan memilih bingkai asal sahaja, tanpa interpolasi. Pada 1.5x atau 2.2x, langkah bingkai berselang-seli (1-2-1-2), dan saya ukur ini menghasilkan sentakan mikro: indeks judder **0.14**. Dengan kelajuan integer, indeks judder turun ke **0.055**, hampir sama dengan rakaman asal (0.04). Nilai pecahan hanya wujud dalam lengkung ramp.
4. **Lengkung ease-in/ease-out 1.2 s** (tetingkap Hann dalam masa output). Perubahan kelajuan maksimum **0.067x setiap bingkai**, jadi tiada lompatan mendadak.
5. **Nyahpecut ke 1.0x selesai sebelum bilik didedahkan.** Setiap titik masuk bilik dianjak kira-kira 0.8 s lebih awal: perlahan bermula semasa pintu dibuka, dan bilik muncul pada kelajuan normal.
6. **Tiada frame blending, optical-flow atau interpolasi AI.** Jadi tiada ghosting dan tiada artifak. Setiap bingkai output ialah bingkai asal yang tepat.
7. **Tiada jump cut.** One-take dikekalkan dari mula hingga akhir.

**Pelarasan berdasarkan ukuran (sebelum pratonton akhir):**
- **Whip pan didarab kelajuan:** contohnya pan 777 px/s pada 276 s menjadi 2600 px/s pada 3x. Zon 72.5, 163.5, 177.5–181 dan 274 s diturunkan ke 2.0x.
- **Lonjakan 2x yang terlalu singkat** (< 2.5 s) semasa melalui pintu bilik air 1, 2 dan 3 dikekalkan pada 1.0x untuk mengelak naik-turun yang tersentak.
- **Pintu utama:** tangga terakhir pada 2x, dan detail kaligrafi dari 35 s pada 1x, supaya bahagian itu tidak berlarutan selama 15 s.

## 5. Garis masa speed ramp

Kelajuan asal semua bahagian ialah **1.0x**. Lengkung ramp 1.2 s berlaku di setiap sempadan.
Zon: **EKS** = eksterior · **DET** = detail seni bina · **BIL** = pameran ruang · **GER** = bergerak · **MATI** = dinding kosong.

| Masa asal (s) | Tempoh asal (s) | Bahagian | Zon | Dicadangkan | Masa output (s) |
|---|---|---|---|---|---|
| 0.0–3.5 | 3.5 | Eksterior: pandangan pembukaan rumah | EKS | **1.0x** | 0.0–3.4 |
| 3.5–12.0 | 8.5 | Eksterior: berjalan menghampiri anjung | GER | **2.0x** | 3.4–7.8 |
| 12.0–18.0 | 6.0 | Anjung: tiang hitam & siling porch | EKS | **1.0x** | 7.8–13.7 |
| 18.0–35.0 | 17.0 | Melalui porch, naik tangga ke pintu | GER | **2.0x** | 13.7–22.3 |
| 35.0–42.0 | 7.0 | Pintu utama: panel laser-cut kaligrafi | DET | **1.0x** | 22.3–29.3 |
| 42.0–46.0 | 4.0 | Pintu utama dibuka dengan tangan | DET | **1.0x** | 29.3–33.3 |
| 46.0–57.5 | 11.5 | Ruang tamu: siling cove LED, pan ke koridor | BIL | **1.0x** | 33.3–44.7 |
| 57.5–72.5 | 15.0 | Berjalan ke pintu bilik 1, buka pintu | GER | **2.0x** | 44.7–52.3 |
| 72.5–74.2 | 1.7 | Dinding putih selepas pintu | MATI | **2.0x** | 52.3–53.2 |
| 74.2–84.5 | 10.3 | Bilik tidur 1: dua tingkap, pan ke bilik air | BIL | **1.0x** | 53.2–63.4 |
| 84.5–91.0 | 6.5 | Pintu kaca bilik air (corak daun), melaluinya | DET | **1.0x** | 63.4–69.9 |
| 91.0–101.5 | 10.5 | Bilik air 1: jubin herringbone beige | BIL | **1.0x** | 69.9–80.4 |
| 101.5–104.0 | 2.5 | Keluar bilik air 1 | GER | **2.0x** | 80.4–81.6 |
| 104.0–108.5 | 4.5 | Dinding putih / pusingan | MATI | **3.0x** | 81.6–83.2 |
| 108.5–113.0 | 4.5 | Buka pintu ke koridor | GER | **2.0x** | 83.2–85.4 |
| 113.0–122.5 | 9.5 | Koridor panjang | GER | **3.0x** | 85.4–88.6 |
| 122.5–127.8 | 5.3 | Nyahpecut, buka pintu bilik 2 | GER | **2.0x → 1.0x** | 88.6–91.3 |
| 127.8–131.5 | 3.7 | Bilik tidur 2: tingkap & kipas | BIL | **1.0x** | 91.3–94.9 |
| 131.5–135.5 | 4.0 | Pan dinding kosong | GER | **2.0x** | 94.9–97.0 |
| 135.5–140.5 | 5.0 | Bilik tidur 2: tingkap besar | BIL | **1.0x** | 97.0–101.9 |
| 140.5–147.0 | 6.5 | Ke pintu bilik air 2 | GER | **2.0x** | 101.9–105.2 |
| 147.0–163.5 | 16.5 | Bilik air 2 (jubin kelabu), keluar, sudut tingkap bilik 2 | BIL | **1.0x** | 105.2–121.6 |
| 163.5–172.5 | 9.0 | Pan dinding, ke pintu keluar bilik 2 | GER | **2.0x** | 121.6–126.2 |
| 172.5–177.5 | 5.0 | Pandangan dewan dari pintu (lampu cove) | BIL | **1.0x** | 126.2–131.1 |
| 177.5–181.0 | 3.5 | Keluar ke koridor (pan) | GER | **2.0x** | 131.1–132.9 |
| 181.0–189.0 | 8.0 | Koridor ke bilik 3 | GER | **3.0x** | 132.9–135.6 |
| 189.0–192.6 | 3.6 | Nyahpecut, buka pintu bilik 3 | GER | **2.0x → 1.0x** | 135.6–137.5 |
| 192.6–196.0 | 3.4 | Bilik tidur 3: tingkap | BIL | **1.0x** | 137.5–140.8 |
| 196.0–199.5 | 3.5 | Pan dinding | GER | **2.0x** | 140.8–142.6 |
| 199.5–202.5 | 3.0 | Bilik tidur 3: tingkap kedua | BIL | **1.0x** | 142.6–145.5 |
| 202.5–208.6 | 6.1 | Keluar, buka pintu bilik 4 | GER | **2.0x → 1.0x** | 145.5–148.7 |
| 208.6–216.0 | 7.4 | Bilik tidur 4: tingkap & kipas | BIL | **1.0x** | 148.7–156.0 |
| 216.0–223.2 | 7.2 | Pintu kaca bilik air 3, melaluinya | DET | **1.0x** | 156.0–163.2 |
| 223.2–236.0 | 12.8 | Bilik air 3: shower hujan, jubin kelabu | BIL | **1.0x** | 163.2–176.0 |
| 236.0–239.7 | 3.7 | Keluar bilik air 3 | GER | **2.0x** | 176.0–177.9 |
| 239.7–254.0 | 14.3 | Dapur: ruang, kaunter konkrit & sinki | BIL | **1.0x** | 177.9–192.1 |
| 254.0–260.0 | 6.0 | Ke kawasan belakang | GER | **2.0x** | 192.1–195.2 |
| 260.0–264.0 | 4.0 | Ruang basah / belakang | BIL | **1.0x** | 195.2–199.1 |
| 264.0–269.3 | 5.3 | Ke pintu stor, buka pintu | GER | **2.0x → 1.0x** | 199.1–201.9 |
| 269.3–274.0 | 4.7 | Stor | BIL | **1.0x** | 201.9–206.4 |
| 274.0–284.5 | 10.5 | Keluar stor, jalan kembali ke ruang tamu | GER | **2.0x** | 206.4–211.8 |
| 284.5–295.5 | 11.0 | Penutup: ruang tamu, siling cove, pintu utama | BIL | **1.0x** | 211.8–222.7 |

Jadual segmen penuh (57 baris) ada dalam `data/plan.py`. Carta penuh: `renders/fasa1/carta-speed-ramp.png`.

### Titik pecutan dan nyahpecutan utama (masa asal)

- **Pecutan (ease-in):** 3.5, 18, 57.5, 101.5, 108.5→113 (3x), 131.5, 140.5, 163.5, 177.5→181 (3x), 196, 202.5, 236, 254, 264, 274 s.
- **Nyahpecutan (ease-out) ke 1.0x, selesai sebelum ruang didedahkan:** 12 (porch), 35 (pintu utama), 74.2 (bilik 1), 127.8 (bilik 2), 147 (bilik air 2), 172.5 (dewan), 192.6 (bilik 3), 208.6 (bilik 4), 239.7 (dapur), 260, 269.3 (stor), 284.5 (penutup).

## 6. Anggaran durasi akhir

| | Durasi |
|---|---|
| Asal | 295.5 s (4:55.5) |
| **Dicadangkan** | **≈ 222.7 s (3:42.7)**, 5568 bingkai @ 25 fps |
| Penjimatan | 72.8 s (−24.6 %) |

Masa ini ialah untuk menunjukkan setiap ruang pada 1.0x. Jika anda mahukan video yang lebih pendek (contohnya ≈ 2:30 untuk Reels/TikTok), ada dua pilihan tanpa jump cut, untuk diputuskan dalam fasa seterusnya:
- **(a)** Laluan pada 3x dan ruang pada 1x tetapi dengan dwell yang lebih singkat (kurangkan pan berulang dalam bilik). Ini akan memerlukan potongan.
- **(b)** Ruang pada 2x semasa pan panjang. Gerakan akan terasa lebih pantas.

## 7. Isu visual dan penyelesaian

| Isu | Lokasi (masa asal) | Penyelesaian |
|---|---|---|
| Sentakan mikro (judder) pada kelajuan pecahan tanpa interpolasi | Seluruh pelan | Kelajuan malar integer sahaja (judder 0.14 → 0.055). Disahkan pada output P2. |
| Kabur gerakan pada laluan pintu (kamera rapat dengan daun pintu) | 70–73, 126–128.6, 191–193.5, 207–209.6, 267–269.5 | Dihadkan pada ≤ 2x dan nyahpecut ke 1x sebaik pintu terbuka. Kabur ini semula jadi dan sesuai sebagai "pendedahan pintu". |
| Whip pan menjadi terlalu laju apabila dicepatkan | 164, 178, 276 | Zon diturunkan dari 3x ke 2x. Selepas pelarasan, hanya ≈ 4 s output melebihi 1000 px/s, semuanya laluan pintu. |
| Dinding putih tanpa maklumat | 72.6–74, 104–108.5, 131.5–135.5, 163.5–167, 196–199.5 | 2–3x untuk melalui dengan cepat, tanpa memotong (one-take dikekalkan) |
| Lonjakan kelajuan singkat (naik-turun < 2.5 s) | 89–91, 154.5–156.8, 221.5–223.2 | Dikekalkan pada 1x |
| Masa bingkai VFR ringan (24.99 fps) | Setiap 4 s | Pemetaan masa guna cap masa bingkai sebenar (pts); output 25 fps CFR |
| Bingkai terakhir berulang di hujung sumber | 295.5 | Dibetulkan: render berhenti pada bingkai sumber terakhir |
| Tingkap terdedah lebih | Bilik 1–4, dapur | Tidak disentuh dalam Fasa 1 (tiada grading diminta). Boleh dibincang dalam fasa seterusnya. |
| Penstabilan | Tiada lokasi kritikal | **Tidak digunakan.** Gimbal sudah stabil, dan penstabilan akan memotong bingkai (crop) serta boleh menghasilkan warp. |

## 8. Pratonton gerakan (rakaman sebenar, `renders/fasa1/`)

Semua pratonton dirender daripada rakaman asal dengan pelan di atas: 1080×1920, 25 fps, H.264 CRF 16, tanpa audio.
Tindanan kecil di sudut atas (masa output, masa asal dan bar kelajuan) hanya untuk semakan. Ia **tidak akan ada dalam render akhir**.

| Fail | Masa output | Kandungan / ramp yang diuji |
|---|---|---|
| `P1-eksterior-anjung-pintu-utama-ruang-tamu.mp4` | 6–40 s (34 s) | 1x → 2x tangga → nyahpecut ke detail pintu → pintu dibuka → ruang tamu |
| `P2-ruang-tamu-koridor-bilik1.mp4` | 38–60 s (22 s) | Ruang tamu 1x → 2x ke pintu → laluan pintu → nyahpecut ke bilik 1 |
| `P3-bilik-air1-dinding-koridor-bilik2.mp4` | 78–98 s (20 s) | Bilik air 1 → 3x dinding kosong → 2x → **3x koridor** → nyahpecut ke bilik 2 |
| `P4-bilik2-dewan-koridor-bilik3.mp4` | 120–144 s (24 s) | Bilik 2 → pandangan dewan 1x → 2x pan → **3x koridor** → pintu → bilik 3 |
| `P5-bilik-air3-dapur-belakang-stor.mp4` | 174–204 s (30 s) | Keluar bilik air 3 → nyahpecut ke dapur → 2x belakang → pintu stor |
| `P6-kembali-penutup-ruang-tamu.mp4` | 204–223 s (18.7 s) | Stor → 2x jalan kembali → nyahpecut ke penutup ruang tamu |
| `carta-speed-ramp.png` | – | Aktiviti kamera asal vs lengkung kelajuan dicadangkan |

Semakan teknikal semua pratonton:
- 0 bingkai berulang.
- Langkah bingkai sumber 1–3 setiap bingkai output, sepadan dengan 1x–3x.
- Tiada bingkai sintetik.

## 9. Pemeliharaan fail dan langkah seterusnya

- Rakaman asal tidak diubah (baca sahaja, SHA-256 direkod).
- Selepas kelulusan: render penuh ≈ 3:42.7 tanpa tindanan, H.264 High, CRF rendah, 25 fps, tanpa audio. Semua elemen tambahan (hook, label, maklumat rumah, muzik dan lain-lain) menunggu Fasa 2.

```
python3 data/motion.py assets/src/raw-original.mov   # analisis gerakan -> work/motion.npz
python3 data/plan.py                                 # pelan & anggaran durasi
python3 data/render.py OUT.mp4 [u0 u1] [--hud]       # render (pemilihan bingkai asal)
python3 data/chart.py                                # carta
```
