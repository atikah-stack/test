# Tanah Aziz V2 — Laporan Penghalusan Kecil

Status: **pratonton bahagian terjejas sahaja (720×1280, 25 fps)**. Video penuh dan versi akhir 1080×1920 belum dirender. Kedua-duanya menunggu kelulusan.

## Ringkasan perubahan

| # | Bahagian | Sebelum | Selepas |
|---|---|---|---|
| 1 | Audio "Pantai Bisikan Bayu" | Terdapat sisa suku kata "da-" (sumber 47.85–48.00 s) daripada ayat jarak yang dibuang. Akibatnya sebutan kedengaran terpotong. | Potongan dianjak ke 47.60 s. Kini dipotong dalam senyap (−46 dB). "Bayu" berakhir dan reput secara semula jadi pada 47.42 s, diikuti jeda ~0.18 s. Sisa "da" telah dibuang. Tiada audio dijana. |
| 1b | Grafik "PANTAI BISIKAN BAYU / 600 M" | Sapuan dedah meninggalkan 18 px terakhir separa lutsinar, jadi huruf "U" terpotong. | Pepijat sapuan dibaiki (paksi x dan y, `place` dan `placeH`). Teks didedahkan lebih awal dan dipaparkan penuh sebelum keluar. |
| 2 | Masjid & PETRON | Papan tanda fizikal bertiang. | Panel *floating wayfinding*: latar gelap lut sinar, ikon Lucide garis luar (landmark dan fuel), Montserrat putih/#FFC83D. Panel berada di kawasan langit, di belakang presenter, dan disegerakkan dengan gerak isyarat. |
| 3 | Akses jalan tar (pisah pepenjuru) | Drone JU yang menunjukkan kawasan berpasir. | Drone V1 4B3E 4.0–6.3 s (kelajuan asal). Rakaman ini menunjukkan jalan tar yang bersempadan dengan lot. Pisah pepenjuru dan teks "DAH ADA / AKSES JALAN TAR" dikekalkan. |
| 4 | 500 M | Decal 2.5D di atas tanah, condong mengikut arah jalan, jadi kelihatan seperti terbalik atau cermin dan terlalu leper. | Tipografi 2.5D berdiri tegak menghadap kamera di atas tanah, dengan condong ke belakang 8°. Ia bangkit dari tanah. Ada ekstrusi halus (7 lapisan) dan bayang sentuhan. "JALAN UTAMA TOK BALI" kekal sebagai tajuk 2D. |

## Butiran teknikal

### Garis masa
- Potongan baharu ialah `(47.60, 50.74)` dalam `data/v2_edl.py`. Tempoh berubah daripada 58.56 s kepada **58.12 s** (−0.44 s).
- Semua sari kata, syot dan grafik selepas titik ini diselaraskan semula secara automatik melalui `s2o()`.
- Audio dijana semula dengan rantaian yang sama: −14 LUFS, puncak −1.4 dBFS.
- Audio lama disimpan sebagai `work/audio_v2_sebelum.wav` dan tidak ditimpa.

### Tenaga di titik potongan baharu (output 39.14–39.41 s)
- −18 → −38 dB: reputan "Bayu" ke senyap.
- Ayat "Jalan Utama…" bermula pada 39.38 s.

### 500 M
- Hanya titik sentuhan tanah dijejak melalui homografi jalan yang sedia ada (`track_road.json`).
- Geometri tegak dibina semula dalam setiap bingkai menggunakan model kamera aras. Ini mengelakkan ricih yang berlaku apabila homografi tanah dikenakan pada satah menegak.
- Kedudukannya di kawasan padang kiri, iaitu (310, 1220) dalam rujukan. Titik ini dipilih melalui semakan pertindihan matte presenter bagi setiap bingkai, dan didapati 0% bertindih semasa ia dipaparkan.
- Teks keluar pada sumber 55.75 s, sebelum presenter melangkah ke kiri.

### Panel wayfinding
- **Kedudukan:**
  - Masjid di kiri atas, iaitu arah isyarat tangan kirinya pada skrin.
  - PETRON di kanan, di bawah panel Masjid, iaitu arah isyarat tangan kanan.
  - Paksi y bermula pada 200 px, minimum 180 px.
- **Ruang bebas:** bahagian atas tangan terangkat berada pada ~y 690–735. Bahagian bawah panel PETRON berada pada ~y 630, jadi tiada pertindihan dengan muka, kepala atau tangan.
- **Masa:**
  - Masjid masuk pada sumber 59.25 s ("Masjid Kuala Semerak").
  - PETRON masuk pada 63.20 s (tangan diangkat pada 63.3–64.3 s).
- **Animasi:** kelegapan, anjakan y 46→0 px, skala 0.90→1.0 dan kabur 5→0. Ada apungan ±3 px.
- **Kedalaman:** panel mengikut gerak kamera dengan paralaks 0.5 dan diapit dalam zon selamat.
- **Tiada penunjuk geografi:** tiada anak panah atau arah peta. Hanya nama dan jarak yang telah disahkan.

### Lain-lain
- Cache sprite, matte dan jejak digunakan semula. Whisper tidak dijalankan semula. Tiada muzik atau SFX.
- **Kesan sampingan pembaikan sapuan:** semua teks yang menggunakan sapuan dedah, termasuk di luar bahagian yang disunting, kini dipaparkan penuh di penghujung sapuan. Ini hanya membaiki pepijat yang sama. Reka bentuk lain tidak berubah.

## Fail pratonton (tidak di-commit)

**Pratonton bahagian:**
- `renders/TA-V2-HALUS-A-JALANTAR-720x1280-25fps.mp4` (output 30.60–34.92)
- `renders/TA-V2-HALUS-B-PANTAI-720x1280-25fps.mp4` (36.32–40.32)
- `renders/TA-V2-HALUS-C-500M-WAYFINDING-720x1280-25fps.mp4` (39.32–52.72)

**Video banding:**
- `renders/banding/BANDING-A-AKSES-JALAN-TAR.mp4`
- `renders/banding/BANDING-B-PANTAI-VISUAL.mp4`
- `renders/banding/BANDING-B-PANTAI-AUDIO-BERTURUTAN.mp4` (sebelum, kemudian selepas, untuk mendengar audio)
- `renders/banding/BANDING-C-500M-WAYFINDING.mp4`

Pratonton penuh lama `TA-V2-PRATONTON-GERAKAN-720x1280-25fps.mp4` tidak ditimpa.

## Masih dirancang untuk render akhir
- Pembaikan sempadan cermin semasa *whip-pan* pertama (~10.5 s).
