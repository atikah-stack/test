# REVISI 04 — Cikgu Sharifah · Laporan Pratonton (separa)

**Pratonton separa:** `renders/MI-SHARIFAH-REV04-PRATONTON-SEPARA-720x1280-25fps.mp4` — **0.00–25.00 s** (babak 01–05).

**Babak 06 (25.00–30.00):** menunggu foto penyerahan kunci asal. Pautan dalam brief masih `[INSERT GOOGLE DRIVE LINK]`. Tiada pemegang tempat dan tiada foto rekaan digunakan, jadi pratonton penuh 30 s akan dirender sebaik foto diterima.

**Status:** master akhir belum dirender.

Semua fail adalah baharu dan versi sebelumnya tidak diubah:
- `data/timeline_04.py`
- `data/render_04.py`
- `data/audio_04.py`
- `data/photo_04.py` (babak 06, aktif apabila foto ada)
- `design/sprites_04.html`
- `design/shoot_04.js`

## 1. Susunan visual baharu (dianalisis semula; berbeza daripada versi Raya)

| Output | Babak | Klip · sumber (s) | Kelajuan | Kunci kelajuan sebenar |
|---|---|---|---|---|
| 0.00- 5.00 | 01 Sindiran — konteks kampung, rumah kelihatan jauh dan kecil | C8669698 · 0.000-> 5.400 | min 1.00x puncak 1.16x | 0.00=1.00x 2.50=1.16x 5.00=1.00x |
| 5.00- 7.00 | 02 Counter — porch depan + punch-in pantas | C6A86F1B · 5.000-> 7.000 | min 1.00x puncak 1.00x | 5.00=1.00x 7.00=1.00x |
| 7.00-10.00 | 03 Pengenalan — porch dan pintu utama | EB095D05 · 5.400-> 9.200 | min 1.00x puncak 2.78x | 7.00=2.78x 7.90=1.00x 10.00=1.00x |
| 10.00-13.00 | 04 Dron naik dan memecut | 84DCBF4A · 0.000-> 5.400 | min 1.00x puncak 5.38x | 10.00=1.00x 11.35=1.00x 12.40=2.32x 13.00=5.38x |
| 13.00-17.00 | 04 Pendedahan atas-bawah (hentaman 13.00) | 02CAB7C5 · 0.060-> 4.400 | min 1.00x puncak 1.85x | 13.00=1.85x 13.80=1.00x 17.00=1.00x |
| 17.00-20.20 | 05 Syot wira pepenjuru | 88972FAB · 0.040-> 8.840 | min 1.00x puncak 6.00x | 17.00=4.00x 17.64=1.00x 18.60=1.00x 19.56=6.00x 20.20=3.00x |
| 20.20-22.60 | 05 Terjunan ke fasad | C8669698 · 5.600->14.660 | min 1.00x puncak 5.87x | 20.20=2.95x 21.16=5.87x 22.12=2.46x 22.60=1.00x |
| 22.60-25.00 | 05 Fly-by sisi, mendap 1.0x | EB095D05 · 0.000-> 3.600 | min 1.00x puncak 4.33x | 22.60=4.33x 23.32=1.00x 25.00=1.00x |
| 25.00–30.00 | 06 Foto penyerahan kunci | (menunggu foto) | — | zum lembut 1.00→1.05 |

- Kelajuan minimum 1.00x dan puncak maksimum 6.00x. Lengkung Bezier digunakan dengan pecutan ekspresif dan nyahpecutan terkawal.
- Kabur gerakan semula jadi datang daripada bingkai sumber sebenar, dan hanya pada kelajuan tinggi.
- Tiada sumber berulang. C8669698 dan EB095D05 dipakai dua kali, tetapi pada bahagian yang tidak bertindih (0 bingkai berkongsi).
- Peralihan: punch-in pada 5.00; momentum dengan kabur arah pada 7.00 / 10.00 / 17.00 / 20.20 / 22.60; dan **peralihan terkuat dengan kabur zum ke pendedahan pada 13.00**.
- Gred: Bright Natural (REV02B per klip, dengan porch +20%).

## 2. Teks — hanya teks yang diluluskan, setiap baris berpusat bebas pada X = 540

| Masa | Teks | Gaya |
|---|---|---|
| 0.15 / 1.40 | 🗣️: “Buat rumah kat Kelate? / Bukan boleh tukar mengajar pun.” | Poppins Regular 400, putih, bayang halus, satu 🗣️ berwarna, dua baris, muncul semula jadi (pudar dan naik). Diletakkan di atas latar pokok yang gelap, bukan awan, supaya mudah dibaca |
| 5.00 | EH, SIAPA CAKAP?! | Montserrat Black #FFC83D, punch-in pantas |
| 7.15 | Ni, **Cikgu Sharifah**… | Poppins SemiBold putih; "Cikgu Sharifah" kuning; dedahan lembut kiri ke kanan |
| 10.15 / 13.00 / 13.70 | RUMAH DAH SIAP, / DAPAT PULA BALIK / MENGAJAR KAT KAMPUNG! | Montserrat ExtraBold; baris 1 putih, baris 2–3 kuning; baris demi baris. Baris 2 muncul tepat pada hentaman pendedahan 13.00 |
| 17.00–25.00 | (tiada teks) | |
| 25.00–30.00 | REZEKI BERGANDA. / Rumah impian siap, / dapat pula berbakti / di kampung sendiri. | Sprite siap: Montserrat Black kuning + Poppins Medium putih. Diletakkan di atas foto, tidak menindih foto, jadi wajah dan kunci tidak dilindungi |

## 3. SFX sahaja (tiada muzik, tiada suara)

| Masa | SFX |
|---|---|
| 0.15 | pop notifikasi halus — dialog sindiran |
| 5.00 | punch-in komedi — EH, SIAPA CAKAP?! |
| 7.15 | pop kemunculan teks — Ni, Cikgu Sharifah… |
| 10.15 | pop kemunculan teks — RUMAH DAH SIAP, |
| 11.55 | riser sinematik ke pendedahan |
| 12.40 | whoosh pecutan dron |
| 13.00 | hentaman pendedahan rumah |
| 13.70 | pop kemunculan teks — MENGAJAR KAT KAMPUNG! |
| 19.10 | whoosh pecutan dron — puncak 6x |
| 20.55 | whoosh pecutan dron — terjunan ke fasad |
| 25.00 | pengatup kamera — foto penyerahan kunci |

Setiap SFX diimbang ikut kenyaringan. Hentaman pendedahan, whoosh dan riser paling kuat (±−11 hingga −13 LUFS); punch-in ±−16; notifikasi ±−21; pop teks dan pengatup lebih halus.

## 4. QC (FFprobe, pratonton separa)

- 720×1280, 25/1 fps, **625 bingkai = 25.000 s** (babak 01–05).
- 0 bingkai berulang, 0 terbalik arah, 0 bingkai hitam.
- 0 teks keluar zon selamat.

## 5. Babak 06 — apa yang berlaku apabila foto diterima

- Orientasi EXIF dibetulkan, dan **nisbah aspek asal dikekalkan** (tiada regangan atau mampatan).
- Foto dimuatkan pada lebar penuh. Ruang selebihnya diisi oleh foto yang sama dalam keadaan kabur, jadi tiada jalur hitam.
- Teks diletakkan dalam blok di atas foto, jadi wajah dan kunci tidak dilindungi.
- Zum sinematik lembut 1.00→1.05. Pengatup kamera berbunyi pada 25.00. Video berakhir dengan foto ini, tanpa skrin akhir tambahan.
- Saya akan semak wajah dan kunci dalam foto sebenar sebelum render penuh 30 s.
