# Semakan Akhir — Testimoni Suami Pn. Zunaidah

**Fail:** `renders/mahligai-testimoni-zunaidah-final-v2.mp4` (93 MB). v2 ialah pembetulan penjajaran mendatar sahaja.

| Perkara | Hasil |
|---|---|
| Resolusi / nisbah | 1080 × 1920, 9:16 |
| Frame rate | 30 fps (1230 frame) |
| Durasi | 41.0 s |
| Video | H.264 High 4.2, 2-pass, purata 17.9 Mbps (maks 20 Mbps), faststart |
| Audio | AAC-LC 48 kHz stereo, sasaran 320 kbps (encoder AAC ffmpeg menghasilkan purata ±240 kbps untuk audio ini) |
| Loudness | −14.1 LUFS, true peak −1.4 dBFS |
| Black frame (blackdetect) | Tiada |
| Frame beku (freezedetect ≥0.5 s) | Tiada |
| Flash / corrupted frame | Tiada. Diff piksel diperiksa pada setiap frame; lompatan bukan-potongan hanya pergerakan sebenar kipas siling (IMG_7098) dan balutan tilam (IMG_7115b). |
| Audio terputus (senyap ≥0.4 s) | Tiada |
| Potongan dialog | 16 segmen, crossfade 12 ms, diklip ke kelipatan frame. Transkripsi semula: ayat lengkap, tiada perkataan terputus. |
| Caption | 18 caption, putih dalam kotak hitam 83%, maks 2 baris, dalam zon selamat |
| Grafik | Hook 3 baris + pop-up 11/10 pada "saya bagi 11"; After-sales service; Tindakan pantas; Lapor → Tindakan → Selesai ✓; tag "Hadiah tilam rumah baharu" serentak "something"; penutup tanpa logo |
| Watermark | Tiada |

## v2 — Penjajaran mendatar (X = 540 px)

- Semua tajuk, caption, kotak caption, jalur Lapor → Tindakan → Selesai, tag dan penutup kini berpusat pada X = 540 px (tengah sebenar canvas), bukan X = 500 (tengah zon selamat).
- Anchor animasi (scale/pop-up) di tengah setiap elemen (`transform-origin: 50% 50%`), jadi grafik tidak berganjak semasa animasi.
- **Cara semakan:** render QC berlatar hijau rata (tanpa footage), bounding box sebenar setiap teks dan kotak diukur pada **setiap frame (1230 frame)**.
- Pembetulan optik ikut bounding box sebenar: TINDAKAN +4 px, PANTAS −2 px, 11/10! +2 px, AFTER-SALES +2 px, kandungan jalur Lapor +4 px, padding tag diseimbangkan.
- **Hasil (keadaan settle):** tajuk, kotak caption, jalur dan penutup ±0.5 px; SERVICE ±1.5 px; teks caption dan tag ±2 px (beza bentuk huruf).
- Garis panduan merah X = 540 hanya dalam imej semakan `semakan-tengah-540.jpg`, tiada dalam video.
- Semakan semula selepas render: black frame 0, freeze 0, flash frame 0, audio −14.1 LUFS, tiada senyap ≥0.4 s.
