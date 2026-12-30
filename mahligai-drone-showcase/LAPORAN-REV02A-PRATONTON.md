# Revisi 02A — Penceritaan & Tipografi Raya · Laporan Pratonton

**Pratonton:** `renders/MI-RAYA-REV02A-PRATONTON-720x1280-25fps.mp4` (30.00 s, 750 bingkai, H.264 + AAC 320k).

**Status:** master akhir belum dirender dan menunggu kelulusan.

Revisi ini menggunakan fail baharu, jadi versi sebelumnya (`render.py`, `timeline.py`, `audio.py` dan pratonton asal) kekal tanpa diubah. Fail baharu:
- `data/timeline_02a.py`
- `data/audio_02a.py`
- `data/render_02a.py`
- `design/sprites_02a.html`
- `design/shoot_02a.js`

## 1. Muzik yang dibekalkan

- **Fail Drive:** sebuah video TikTok 576×1024 berdurasi 36.25 s yang mengandungi lagu Raya. **Hanya audionya yang digunakan.** Tiada imej atau rakaman daripadanya dimasukkan ke dalam garis masa.
- **Bahagian yang dipakai:** 0.00–30.00 s tanpa sebarang ubahan tempo atau pic. Skrin penutup TikTok selepas 32 s (dengan bunyi logo) tidak digunakan. Lagu dipudarkan pada 29.35–30.00 s.
- **Analisis lagu:** tempo ±136 BPM. Penanda pengguna (3.93 / 6.17 / 12.88 / 26.31) jatuh ±0.08 s selepas ketukan lagu, jadi semuanya sah.
  - Pada 13.7–14.9 s lagu mempunyai rehat bass, diikuti **hentaman bass terkuat pada 15.03 s**.
  - Pendedahan atas-bawah bermula pada 12.88 s seperti diminta. Hentaman 15.03 s diberi aksen zum ringan dan lonjakan kelajuan pada syot yang sama.
- **Kenyaringan:** gandaan linear +7.1 dB dengan penghad puncak telus, tanpa mampatan dinamik pada lagu. Hasilnya −14.0 LUFS dan puncak −1.5 dB.

## 2. Garis masa, klip dan kunci kelajuan sebenar

| Output | Babak | Klip · sumber | Kunci kelajuan |
|---|---|---|---|
| 0.00–6.17 | 01 Dialog sindiran | C6A86F1B · 0.00→6.60 | 0.00=1.00x · 3.08=1.14x · 6.17=1.00x |
| 6.17–8.50 | 02 "Ada je…" | EB095D05 · 9.90→12.23 (porch dari depan) | 1.00x + punch-in digital 1.06x |
| 8.50–12.88 | 03 Punchline | 84DCBF4A · 0.00→5.38 | 8.50=1.00 · 10.47=1.00 · 11.57=1.19 · 12.44=1.76 · 12.88=**2.43x** |
| 12.88–16.83 | 04 Pendedahan atas-bawah | 02CAB7C5 · 0.06→4.36 | 12.88=1.00 · 14.86=1.00 · 15.09=1.74 (aksen 15.03) · 15.64=1.00 · 16.83=1.37x |
| 16.83–21.76 | 04 Montaj: syot utama pepenjuru | 88972FAB · 0.04→9.04 | 3.56 · 1.73 · 1.00 · 1.00 · **3.92** · 2.46x |
| 21.76–26.31 | 04 Montaj: fasad dan porch | EB095D05 · 1.60→9.88 | 3.39 · 1.00 · 1.00 · **3.99** · 1.00 · 1.00x |
| 26.31–30.00 | 05 Penutup: tarik-keluar terbalik | C8669698 · 14.68→2.28 | 1.00 · 1.98 · 4.44 · **5.92** · 2.97 · 1.00x |

Potongan dalam montaj jatuh pada onset bass sebenar lagu, iaitu 16.83 dan 21.76.

**Mengapa babak 02 menggunakan EB095D05:** babak 01 hingga 03 kini mengambil 12.88 s pada kelajuan ≥1.0x. Gabungan C6A86F1B dan 84DCBF4A hanya ada 12.56 s, jadi tidak cukup. Bahagian hujung EB095D05, iaitu porch dan pintu dari depan, sesuai untuk "Ada je…" dan tidak bertindih dengan bahagian EB095D05 dalam montaj (0 bingkai berkongsi).

**Kelajuan maksimum:** 5.92x, di bawah had 6x. Tiada bahagian di bawah 1.0x, tiada bingkai beku dan tiada rakaman berulang.

## 3. Tipografi

| Masa | Teks | Gaya |
|---|---|---|
| 0.00 / 3.93 | 🗣️: “Senyap je tahun ni… / Tak buat persiapan raya ke?” | Poppins SemiBold, putih, bayang gelap halus. **Satu emoji sahaja** (Noto Color Emoji, berwarna). Baris 2 sejajar dengan teks baris 1 sebagai satu dialog. Tiada latar hitam dan tiada gelembung. Kedua-dua baris muncul dengan pop lembut; baris 1 kekal selepas baris 2 muncul |
| 6.17 | Ada je… | Montserrat Bold, putih, punch-in, bunyi pop main-main |
| 8.50 → 11.60 | CUMA · PERSIAPAN · RAYA / KALI NI · **BESAR** · **SIKIT.** | Baris 1 Montserrat ExtraBold putih. Baris 2 Montserrat Black #FFC83D, 20% lebih besar. Setiap perkataan muncul pada onset lagu (8.50, 8.84, 9.35, 10.25, 11.14, 11.60). "BESAR SIKIT." ditekankan dengan lajakan lebih besar dan denyut pada ketukan 12.04, kemudian keluar pantas sebelum 12.88 |
| 12.88–26.31 | (tiada teks) | Seni bina sahaja |
| 26.40 / 26.88 | RAYA PERTAMA / DI RUMAH SENDIRI. | Montserrat ExtraBold putih / Black emas |
| 27.59 | Mahligai Idaman | Poppins SemiBold berjarak dengan garis emas, jenama halus. Tiada logo direka |

## 4. Gred

Gred Bright Natural per klip daripada versi sebelumnya dikekalkan, dengan tambahan **tona perayaan hangat**: merah dinaikkan sedikit pada tona tengah dan biru dikurangkan sedikit pada sorotan. Dinding putih kekal semula jadi.

## 5. SFX (asli, disintesis)

| Masa | SFX |
|---|---|
| 0.02 / 3.93 | Pop baris dialog |
| 6.17 | Pop main-main "Ada je…" |
| 8.50 / 8.84 / 9.35 / 10.25 | Tik perkataan |
| 11.14 / 11.60 | Pop berat "BESAR" / "SIKIT." |
| 11.58 | Riser |
| 12.38 | Whoosh pecutan |
| 12.88 | Hentaman bass pendedahan |
| 15.03 | Sokongan hentaman lagu |
| 16.63 / 21.56 | Whoosh speed ramp |
| 26.35 | Udara tarik-keluar |
| 27.59 | Hentaman jenama |

## 6. QC

| Semakan | Keputusan |
|---|---|
| Tempoh | 30.00 s, 750 bingkai, 25 fps |
| Pemetaan | 0 bingkai berulang, 0 bingkai terbalik arah, kelajuan minimum 1.00x, tiada segmen melebihi tempoh sumber |
| Bingkai hitam | 0 |
| Zon selamat teks | 0 pelanggaran (x 106–974, y 220–1500), termasuk semasa lajakan pop |
| Emoji | Satu 🗣️ berwarna |
| Ejaan | Teks sama tepat seperti brief |
| Audio | −14.0 LUFS, puncak −1.5 dB |

## 7. Had dan catatan

1. **Hak cipta muzik:** audio diambil daripada video TikTok milik pencipta lain (ada tera air TikTok dan nama pengguna). Ia sesuai untuk pratonton. Untuk siaran, gunakan versi berlesen atau tambah lagu yang sama melalui pustaka bunyi dalam aplikasi TikTok/Instagram.
2. **Kualiti audio** terhad kepada sumber TikTok (AAC 44.1 kHz).
3. **Saiz teks pembukaan** (±49 px) dihadkan oleh panjang baris 2 dalam margin 10% dan susunan satu emoji dengan baris 2 sejajar.
4. Logo syarikat tidak dibekalkan, jadi jenama dalam bentuk teks sahaja.
