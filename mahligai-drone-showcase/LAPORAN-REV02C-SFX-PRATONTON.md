# REV02C — Audio SFX Sahaja + Teks Pembukaan Poppins Regular · Laporan Pratonton

**Pratonton:** `renders/MI-RAYA-REV02C-SFX-PRATONTON-720x1280-25fps.mp4`

**Status:** master akhir belum dirender.

Fail baharu:
- `data/audio_02c.py`
- `data/render_02c.py`
- `design/sprites_02c.html`
- `design/shoot_02c.js`

Fail REV02B tidak diubah.

## 1. Audio — tiada muzik latar

- Lagu Raya dibuang sepenuhnya dan **tidak diganti** dengan muzik lain.
- Trek audio kini SFX sahaja, semuanya disintesis asli. Satu bunyi bagi setiap momen, tanpa riser, tik perkataan atau kilauan bunyi tambahan.
- **Imbangan:** setiap SFX diselaraskan ikut kenyaringan (RMS bahagian aktif), bukan puncak. Hierarki kenyaringan momentari:
  - Hentaman pendedahan ±−11 LUFS
  - Whoosh pecutan ±−14 LUFS
  - Pop komedi ±−17 LUFS
  - Notifikasi ±−20 LUFS
  - Swoosh ramp ±−22 hingga −23 LUFS
  - Suasana penutup ±−27 LUFS
  - Pop teks halus
- Gema ruang ringan supaya bunyi kedengaran semula jadi. Puncak keseluruhan −2.4 dBFS dan integrasi −20.2 LUFS; nilai ini dijangka kerana trek ini kebanyakannya senyap tanpa muzik.

| Masa | SFX | Aras RMS |
|---|---|---|
| 0.00 | pop notifikasi — dialog baris 1 | -21 dB |
| 2.30 | pop notifikasi — dialog baris 2 | -21 dB |
| 6.17 | punch-in komedi — "Ada je…" | -17 dB |
| 8.50 | pop teks halus — baris 1 punchline | -21 dB |
| 11.14 | pop teks halus — BESAR SIKIT. | -19 dB |
| 12.30 | whoosh sinematik — pecutan dron | -19 dB |
| 12.88 | hentaman bass dalam — pendedahan rumah | -14 dB |
| 14.52 | swoosh arah — ramp ke syot wira | -23 dB |
| 15.00 | hentaman lembut — pendedahan peringkat 2 | -19 dB |
| 16.95 | swoosh arah — ramp 5x wira | -26 dB |
| 19.32 | swoosh arah — potongan fly-by | -24 dB |
| 22.88 | swoosh arah — potongan fasad | -25 dB |
| 26.25 | suasana atmosfera halus — penutup | -31 dB |

## 2. Teks pembukaan (sahaja yang berubah secara visual)

- Poppins **Regular 400**, putih #FFFFFF, huruf ayat biasa, tanpa tebal atau condong.
- Bayang hitam halus. Tiada kotak dan tiada sempadan.
- Dua baris, setiap baris berpusat bebas pada X = 540. Satu 🗣️ berwarna dikekalkan.
- Pop ringkas dan halus: 88% → 102% → 100% dalam 0.26 s, naik 10 px.
- Saiz kekal 54 px. Tiada teks keluar zon selamat.
- Semua tipografi lain, kesan visual, lengkung kelajuan dan gred sama seperti REV02B. Bingkai 6.17–30.00 diambil terus daripada pratonton REV02B.

## 3. QC (FFprobe pada fail dieksport)

- 720×1280, 25/1 fps, **750 bingkai** (dikira), **30.000000 s**.
- Audio AAC 320k 48 kHz, 30.000 s.
- 0 bingkai hitam. 0 teks keluar zon selamat.

## 4. Unsur dalam brief yang tiada dalam projek ini

Brief audio menyebut tiga unsur yang **tiada dalam REV02B/REV02C**. Saya tidak mereka teks atau imej:

1. **"EH, SIAPA CAKAP?!"** — teks counter yang diluluskan ialah "Ada je…". Bunyi punch-in komedi diletakkan pada counter itu, 6.17 s.
2. **"Ni, Cikgu Sharifah…"** — tiada teks ini. Bunyi pop teks halus diletakkan pada punchline: baris 1 pada 8.50 dan "BESAR SIKIT." pada 11.14.
3. **Foto penyerahan kunci (bunyi pengatup kamera)** — tiada foto penyerahan kunci dibekalkan atau ada dalam garis masa. Bunyi pengatup kamera tidak dimasukkan.
