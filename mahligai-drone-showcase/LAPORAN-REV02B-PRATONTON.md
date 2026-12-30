# REV02B — Creative Polish & Music Sync · Laporan Pratonton

**Pratonton:** `renders/MI-RAYA-REV02B-PRATONTON-720x1280-25fps.mp4`

**Status:** master akhir belum dirender.

Revisi ini dibina di atas REV02A tanpa mengubah fail REV02A. Fail baharu:
- `data/timeline_02b.py`
- `data/grade_02b.py`
- `data/audio_02b.py`
- `data/render_02b.py`
- `design/sprites_02b.html`
- `design/shoot_02b.js`

Rakaman asal, muzik Raya dan teks Melayu yang diluluskan tidak berubah. Tempoh kekal 30.00 s.

## 1. Pengesahan hentaman muzik (analisis semula 10 ms)

| Cadangan | Disahkan | Bukti |
|---|---|---|
| 15.03 | **15.00** | Bass <120 Hz: −47 dB → −22 dB pada 15.00, puncak −18 dB pada 15.02, selepas rehat bass 13.7–14.9 (purata −57 dB). Bacaan 15.03 dalam REV02A datang daripada tetingkap analisis yang lebih kasar |
| 19.50 | **19.48** | Onset bass −36 → −23 dB (bingkai 487) |
| 23.00 | **23.04** | Onset bass pada 23.06. Potongan diletakkan satu bingkai sebelum onset |
| 12.88 / 26.31 | Dikekalkan | Penanda tuan |

## 2. Urutan baharu (pendedahan seni bina dua peringkat)

| Output | Klip · sumber | Kunci kelajuan (Bezier) |
|---|---|---|
| 0.00–6.17 Dialog | C6A86F1B · 0.00→6.60 | 1.00 · 1.14 · 1.00x |
| 6.17–8.50 Ada je… | EB095D05 · 9.90→12.23 | 1.00x + punch-in **1.10x** dengan lantunan |
| 8.50–12.88 Punchline | 84DCBF4A · 0.00→5.40 | 1.00 (sehingga 11.39) → 1.50 → **3.48x** |
| 12.88–15.00 Peringkat 1: atas-bawah | 02CAB7C5 · 0.06→4.40 | 1.00 (13.69) → 2.88 → **5.23x** ke potongan |
| **15.00 potongan keras** → 15.00–19.48 syot wira | 88972FAB · 0.00→9.04 | **1.00x pada hentaman** → 1.00 (16.08) → **5.02x** (17.24) → 1.00 → 2.07x |
| 19.48–23.04 Fly-by sisi | EB095D05 · 0.00→5.10 | 1.84 → 1.00 → 1.00 → 2.57 → 1.10x |
| 23.04–26.31 Fasad & porch | EB095D05 · 5.40→9.86 | 2.49 → 1.00 → 1.00 → 2.19 → 1.00x |
| 26.31–30.00 Tarik-keluar terbalik | C8669698 · 14.68→2.28 | 1.00 → 1.98 → 4.44 → **5.92** → 2.97 → 1.00x |

- **Syot wira dipegang pada 1.0x tepat pada hentaman 15.00.** Komposisi fasad panjang yang terkuat jatuh pada titik muzik paling kuat, disertai tolak masuk 4.5% yang mendap dalam 0.16 s.
- **Kabur gerakan arah** hanya berlaku apabila kelajuan melebihi ±2.2x. Ia datang daripada purata bingkai sumber sebenar dengan pengatup 180°. Pada 1.0x bingkai kekal tajam tanpa sebarang adunan.
- **Tiada lompatan kelajuan mendadak.** Kadar perubahan maksimum ialah 7.6x/s pada pecutan ke potongan 15.00. Tiada sumber berulang (EB095D05: 0–5.10 / 5.40–9.86 / 9.90–12.23, tidak bertindih) dan tiada gerakan kamera tiruan.
- **Had:** fly-by sisi dan bahagian porch hanya mencapai ±2.5x. Klip EB095D05 tidak cukup panjang untuk puncak 3–6x tanpa mengulang sumber. Puncak 5–6x digunakan pada C, D, E dan H.

## 3. Tipografi

| Perkara | Perubahan |
|---|---|
| Dialog pembukaan | **Poppins Bold.** Saiz naik ±12% (54 px; tinggi dakwat sebenar 49 → 54 px). Bayang tiga lapis lebih kuat tanpa kotak atau gelembung. **Kedua-dua baris berpusat bebas pada X = 540**, dengan emoji dan titik bertindih dikira dalam lebar baris 1. Tiada inden dan tiada anjakan mendatar apabila baris 2 muncul. Baris 2 kini pada **2.30 s**. Pop lebih bertenaga (70% → 105.5% → 100% dalam 0.22 s). Satu 🗣️ berwarna |
| Ada je… | Teks melantun main-main (pop + lantunan kedua yang mereda). Latar punch-in 1.10x |
| Punchline | Baris 1 lebih tebal (lejang 1.4 px pada ExtraBold). Warna putih/kuning dikekalkan. **BESAR SIKIT.: 100% → 110% → 100%** (11.90–12.34) dengan pangsi di tepi kiri "BESAR", supaya ia membesar ke kanan tanpa menghimpit "KALI NI" |
| Penutup | Jenama "Mahligai Idaman" **+15%**. Jarak huruf dikurangkan daripada 0.32 em kepada 0.16 em. **Kilauan emas halus:** 6 bintang kecil berkelip bergilir pada 27.75–29.90 di ruang kosong sekitar teks, tanpa menutup huruf |

## 4. Gred (Bright Natural dipertingkat, per klip)

Pelarasan dibuat di atas gred REV02A, pada luma supaya warna dinding kekal semula jadi:

| Klip | Pendedahan | Bayang | Sorotan | Vibrance |
|---|---|---|---|---|
| C6A86F1B | +0.15 EV | +15% | −10% | +8% |
| 84DCBF4A | +0.20 EV | +15% | −10% | +8% |
| 02CAB7C5 | +0.18 EV | +12% | −10% | +8% |
| 88972FAB | +0.22 EV | +15% | −10% | +8% |
| **EB095D05** (porch dan pintu masuk) | +0.22 EV | **+20%** | −10% | +8% |
| C8669698 | +0.25 EV | +15% | −12% | +8% |

- Tambahan tona hangat perayaan: R +3%, B −3.5%.
- Median luma naik ±7–10 unit dan p5 (bayang) naik ±6.
- Sorotan p99.5 turun ke ±228 berbanding 233–239 dalam REV02A, dan **0% piksel terkeratan**.

## 5. Bunyi

- **Muzik Raya kekal dominan.** SFX hanya menambah ±1.5 hingga 5.5 dB pada titik aksen. Muzik menggunakan gandaan linear dengan penghad puncak telus, menghasilkan −14.0 LUFS dan puncak −1.2 dB.
- SFX diberi penapis lulus tinggi 120–400 Hz supaya jelas di atas muzik tanpa menjadi keruh.
- SFX keutamaan: pop dialog (0.02 / 2.30), **pop komedi "boing" pada punch-in 6.17**, whoosh pecutan (12.36 / 14.52), hentaman pendedahan 12.88, **hentaman syot wira 15.00** (bass dan "crack" atas, seiring hentaman lagu), serta cymbal terbalik 25.32 dan udara tarik-keluar 26.31.

## 6. QC — disahkan dengan FFprobe pada fail yang dieksport

| Semakan | Keputusan |
|---|---|
| Resolusi | **720×1280** H.264 (yuv420p, BT.709) |
| Kadar bingkai | **25/1** (r_frame_rate dan avg_frame_rate) |
| Bilangan bingkai | **750** (dikira dengan `-count_frames`) |
| Tempoh | **30.000000 s** (format, video dan audio) |
| Pemetaan sumber | 0 bingkai berulang, 0 bingkai terbalik arah, 0 pertindihan sumber EB095D05 |
| Bingkai hitam | 0 |
| Zon selamat teks | 0 pelanggaran (x 106–974, y 220–1500), termasuk lajakan pop dan skala 110% |
| Audio | −14.1 LUFS, puncak −1.1 dB, AAC 320k 48 kHz |

## 7. Had

1. Fly-by sisi dan bahagian porch (EB095D05) memuncak pada ±2.5x sahaja, kerana sumbernya terhad tanpa mengulang rakaman.
2. Muzik diambil daripada video TikTok. Gunakan versi berlesen atau lagu yang sama dalam pustaka bunyi aplikasi semasa siaran.
3. Logo tidak dibekalkan, jadi jenama dalam bentuk teks sahaja.
