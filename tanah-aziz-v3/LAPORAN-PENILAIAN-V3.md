# Tanah Aziz V3 — Penilaian Kreatif & Teknikal

**Konsep:** Interactive Documentary — Architectural Visual Storytelling.

**Status:** penilaian sahaja. Tiada transkripsi, suntingan atau render dibuat. Tiada muzik atau kesan bunyi.

V1 (`tanah-aziz/`) dan V2 (`tanah-aziz-v2/`) tidak diubah. V3 ialah projek berasingan dalam `tanah-aziz-v3/`.

---

## 1. Rakaman presenter baharu (`raw aziz v3`)

| Perkara | Dapatan |
|---|---|
| Format | 1080×1920, H.264 8-bit, SDR BT.709, 25 fps, ~13.9 Mb/s, 94.8 s |
| Struktur | Satu *take* berterusan. Tiada potongan tersembunyi (semakan pengesanan babak pada ambang 0.08). Dirakam secara pegang tangan sambil berjalan dan bercakap. |
| Bahagian | **0–51 s** jalan tar, langit berawan gelap. **~38–40 s** kamera berpusing ke arah padang, presenter keluar bingkai. **54–72 s** berhampiran deretan rumah dan kawasan lapang; banyak isyarat tunjuk yang jelas. **72–95 s** kembali ke jalan dan padang. |
| Audio | AAC 44.1 kHz stereo, mikrofon klip (lav) kelihatan pada baju. −16.8 LUFS, LRA 4.1 LU. Puncak 0.0 dBFS, tetapi hanya 2 sampel; tiada klip berterusan. 9 jeda semula jadi (0.5–0.85 s) pada 18.9, 38.1, 44.4, 54.1, 68.1, 81.9, 83.9, 87.3 dan 91.9 s. |
| Metadata | `DreaminaMetaInfo` dan `te_is_reencode=1`. Fail ini telah dieksport semula melalui Dreamina/CapCut. |
| Pemeriksaan visual | Wajah, logo dan latar kelihatan seperti rakaman kamera sebenar, dengan penajaman atau nyahhingar ringan. Tiada artifak AI dalam bingkai sampel. |

### ⚠️ Perlu pengesahan klien
1. **Fail asal.** Metadata Dreamina menunjukkan fail telah diproses. Mohon sahkan tiada penjanaan atau peningkatan AI pada wajah atau suara. Jika ada fail asal iPhone (4K HEVC seperti V2), mohon kongsikan. Fail asal memberi ruang zum digital ~2× untuk *punch-in*, berbanding ≤1.2× pada 1080p.
2. **Lokasi.** Perlu disahkan bahawa bahagian 54–72 s dirakam di PT 9324. Ini akan disemak dengan peta rujukan pada fasa seterusnya, bukan diandaikan.

---

## 2. Aset boleh guna semula (sedia ada, disahkan)

| Aset | Kegunaan V3 |
|---|---|
| `rujukan-kedudukan-tanah.png` (peta rujukan klien) | Sempadan PT 9324 (565 m²), lot jiran 13270/13272/13273, simpanan jalan di dua sisi, Kawasan Padang Bola. Ini **sumber kebenaran geografi** untuk peta. |
| `anchor_gcp_4B3E_0.json` (V1) | Homografi titik kawalan darat dari peta rujukan ke bingkai dron 4B3E. Penjajaran peta ke dunia sebenar sudah wujud, jadi tidak perlu dijejak semula. |
| `VF_copy_4B3E.npy` (V1, 390 bingkai) | Sempadan lot yang dijejak dalam dron atas-bawah 4B3E. Boleh digunakan untuk peta interaktif dan blueprint. |
| Dron 144, 1836, 1A84, 4B3E, 4E71, DJI, JU | B-roll kontekstual. Utamakan julat yang belum digunakan dalam V1 atau V2, dan pilih rakaman yang berbeza. |
| `IMG_2825.MOV` | 1920×1080 landskap, 6.3 s. Perlu dipangkas untuk 9:16. Keutamaan rendah. |
| Model RVM (resnet50/mobilenet ONNX) | Matte presenter pada 1080p untuk *freeze frame*, teks di belakang presenter dan potongan grafik. |
| Montserrat 600/800/900, enjin sprite + kompositor V2 | Tipografi kinetik, keyframe dan zon selamat. Audit zon selamat V2 boleh diguna semula. |

**Alat:** OpenCV, SciPy, ONNX Runtime, FFmpeg dan Playwright tersedia. MediaPipe dan Torch **tiada**, jadi tiada penjejak tangan automatik. Gerak isyarat akan dijejak secara separa manual, iaitu keyframe pada titik utama dan aliran optik KLT pada kawasan tangan.

---

## 3. Penilaian teknik

| # | Teknik | Penilaian | Cara pelaksanaan / had |
|---|---|---|---|
| 1 | **Map-to-Reality Transition** | ✅ Sangat sesuai | Peta rujukan dilukis semula sebagai peta vektor gaya Mahligai Idaman (garis putih, lot kuning, label Montserrat). Sempadan dilukis beranimasi, kemudian peta "menjadi" dron 4B3E sebenar melalui homografi GCP V1. Sempadan lot terus bersambung sebagai garis yang dijejak, jadi peralihan kekal tepat dari segi geografi. Sesuai sebagai hook atau pembuka. |
| 2 | **Gesture-Driven Motion Graphics** | 🟡 Bersyarat | Isyarat tunjuk jelas pada ~54–75 s dan 84–86 s. Grafik keluar dari hujung jari atau menyapu mengikut arah lengan. Hadkan kepada 3–4 momen yang isyaratnya jelas. Isyarat ke arah luar bingkai tidak akan dijadikan penunjuk lokasi melainkan arahnya disahkan. |
| 3 | **Editorial Freeze Frame** | ✅ Sesuai | Bingkai dibekukan ≤0.8 s pada jeda semula jadi supaya bibir kekal segerak. Presenter dipotong dengan matte RVM, diberi garis tepi putih, latar dinyahtepukan, dan kad label editorial ditambah. Disyorkan 2–3 kali sahaja. |
| 4 | **Interactive Land Map** | ✅ Sangat sesuai | Dron atas-bawah dengan *hotspot* animasi gaya UI: PT 9324 565 m² (6,081 kps), simpanan jalan, Padang Bola bersebelahan dan lot jiran (nombor sahaja). Jarak (pantai 600 m, jalan utama 500 m, masjid 1 km, PETRON 1.5 km) dipaparkan sebagai **kad maklumat, bukan pin peta**, kerana arahnya belum disahkan. Pin hanya boleh ditambah jika klien memberikan arah yang disahkan. |
| 5 | **Architectural Blueprint Reveal** | 🟡 Bersyarat | Lukisan garis konsep generik, iaitu jejak rumah ~130 m² (≈1,400 kps) dalam sempadan 565 m², dipaparkan pada lot yang dijejak di dron. Ia "naik" sebagai wireframe 2.5D. Label kekal sepanjang ia dipaparkan: **"ILUSTRASI KONSEP SAHAJA — BUKAN PELAN BINAAN YANG DILULUSKAN"**. Tiada bilangan bilik, ukuran atau anjakan sempadan yang direka. Tiada pelan lantai pelanggan atau rumah lain digunakan. |
| 6 | **Editorial Multi-Panel Animation** | ✅ Sesuai | Grid 2–3 panel (presenter, dron, tipografi) dengan bingkai nipis putih atau kuning dan susun atur berubah dengan keyframe. Sesuai untuk ringkasan maklumat. |
| 7 | **Seamless Zoom Transition** | 🟡 Bersyarat | Paling semula jadi di antara media yang sama skala, iaitu peta ↔ dron atas-bawah ↔ dron serong. Dari presenter, zum masuk ke elemen gelap (baju atau langit) untuk dipadankan dengan syot seterusnya. Sumber 1080p menghadkan zum digital presenter kepada ≤1.2×, kecuali fail asal 4K diberikan. Dron tidak akan diterbalikkan. |
| 8 | **Dynamic Keyframe Editing** | ✅ Sesuai | *Punch-in* dan *punch-out*, kedudukan/skala dan *easing* menggunakan enjin V2. Penstabilan ringan diperlukan kerana rakaman pegang tangan sambil berjalan. |
| 9 | **Kinetic Typography** | ✅ Sesuai | Montserrat Black/ExtraBold, #FFFFFF dan #FFC83D. Teks di belakang presenter melalui matte. |
| 10 | **Contextual B-Roll Integration** | ✅ Sesuai | B-roll dipadankan dengan apa yang disebut: lot → 4B3E, kawasan → 1A84/1836, pantai → 144, jalan → JU/DJI. Prioriti diberi kepada julat dron yang belum digunakan. |
| 11 | **Intentional Flow, Pacing & Framing** | ✅ Sesuai | Anggaran tempoh akhir 65–75 s daripada 94.8 s mentah, selepas jeda dan pengulangan dibuang. Angka ini akan dimuktamadkan selepas transkripsi. |

**Tidak dipaksa:** kesan yang memerlukan gerakan kamera yang tiada dalam rakaman (contohnya *match-move* 3D pada rakaman berjalan) tidak akan digunakan. Jika sesuatu momen tidak menyokong teknik yang dirancang, teknik itu akan digugurkan atau dialihkan ke B-roll.

---

## 4. Cadangan aliran naratif (draf, tertakluk kepada transkrip)

1. **Hook — Map-to-Reality:** peta vektor melukis lot PT 9324, kemudian bertukar menjadi dron sebenar. Teks hook ditentukan selepas transkrip dan memerlukan kelulusan.
2. **Pengenalan presenter** (jalan, 0–20 s mentah). *Punch-in* dinamik dan tipografi kinetik.
3. **Peta interaktif:** *hotspot* untuk lot, simpanan jalan dan Padang Bola.
4. **Gesture-driven di lot** (54–72 s mentah): grafik mengikut isyarat tangan, dengan *freeze frame* editorial pada satu jeda.
5. **Blueprint Reveal (konsep):** wireframe naik pada lot yang dijejak, bersama label penafian.
6. **Multi-panel:** maklumat yang disahkan dan disebut dalam V3 sahaja.
7. **B-roll kontekstual:** jarak kemudahan sebagai kad maklumat.
8. **CTA.**

**Peraturan maklumat:** hanya maklumat yang **disebut dalam V3 dan sepadan dengan senarai yang disahkan** akan dipaparkan. Jika ada percanggahan, ia akan dilaporkan dahulu.

---

## 5. Keputusan yang diperlukan sebelum fasa seterusnya
1. Sahkan status fail (Dreamina), atau berikan fail asal iPhone.
2. Blueprint: ilustrasi konsep **generik**? Atau adakah klien mempunyai reka bentuk rasmi Mahligai Idaman yang dibenarkan untuk dipaparkan?
3. Sasaran tempoh: 60 s atau 70–75 s.
4. Kelulusan untuk mula: penukaran *mezzanine*, transkripsi **sekali sahaja**, kenal pasti jeda dan pengisi, papan cerita dan pilihan hook.
