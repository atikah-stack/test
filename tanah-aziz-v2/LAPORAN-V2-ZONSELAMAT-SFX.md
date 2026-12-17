# Tanah Aziz V2 — Zon Selamat & Kesan Bunyi

Permintaan klien: "pastikan dalam safe zon, masukkan sound effect mengikut kesesuaian". Permintaan ini menggantikan larangan SFX yang ditetapkan sebelum ini. Muzik latar masih tidak digunakan.

## 1. Zon selamat (Reels / TikTok / Shorts, 1080×1920)

Zon yang digunakan (gabungan konservatif semua platform):

| Sisi | Had |
|---|---|
| Kiri | ≥ 60 px |
| Kanan | ≤ 960 px (ruang untuk butang suka, komen dan kongsi) |
| Atas | ≥ 220 px |
| Bawah | ≤ 1470 px (ruang untuk kapsyen dan nama akaun) |

### Audit
Kotak dakwat setiap sprite dan sari kata direkodkan bagi setiap bingkai ke-3 (506 bingkai), dengan alfa > 0.5.
- **Sebelum:** 20 kumpulan pelanggaran.
- **Selepas:** 0 pelanggaran.

| Elemen | Masalah | Pembaikan |
|---|---|---|
| Sari kata | Bawah hingga 1499, kanan hingga 970 | Pusat dipindah ke (510, 1392), lebar 820 px. Kini y ~1340–1450, x 100–920. |
| Hook | Kanan hingga 1006 | Lebar baris 800 px, berpusat pada x 510 |
| RM388,000, PADANG BOLA, teks lebar 840 px | Kanan 962–980 | Had lebar diturunkan (888 → 840, 880 → 830) dan baris dipusatkan pada 510 |
| APA TUNGGU LAGI? | Kanan 965 | Had lebar 820, pusat 510 |
| Pil CTA | Kiri 60 / kanan 1020 | Skala ×0.84, pusat 510. Kini x 110–910. |
| 500 M | Kiri 28 | Titik tanah (340, 1220), lebar 0.90. Kiri min 94 px. Semakan matte: 0% bertindih dengan presenter. |
| Panel Masjid | Atas 178–210 | Panel ×0.92. Atas ≥ 232. Diapit x 64–956. PETRON kini y 444–651, jauh dari tangan (~690+). |

## 2. Kesan bunyi (48 peristiwa)

**Sumber:** disintesis sendiri secara prosedural (`data/v2_sfx.py`, numpy/scipy). Tiada fail stok, tiada AI dan tiada muzik.

**Penyegerakan:** setiap peristiwa menggunakan sauh masa yang sama dengan animasi (`s2o`).

**Jenis bunyi:**
- **Whoosh** (hingar berjalur dengan sapuan frekuensi): whip-pan, potongan ke dron, skrin pisah.
- **Pop** (sinus dengan nada menurun dan klik): teks *pop*.
- **Hentakan rendah**: maklumat utama.
- **Tick**: teks sapuan kecil.
- **Shimmer**: dinding cahaya sempadan lot.
- **Chime lembut**: panel wayfinding dan CTA.

**Tahap bunyi:** SFX dikekalkan di bawah dialog.
- Trek SFX sahaja: −36 LUFS, puncak −12.4 dBFS.
- Campuran akhir: −14.4 LUFS, puncak −1.4 dBFS, melalui penghad.
- Dialog kekal jelas. Tiada *ducking* diperlukan.

**Peristiwa utama:**
- Hook: sapuan masuk, pop setiap perkataan, dan hentakan pada "PANTAI PUN DEKAT!" (0.73 s).
- Whip-pan: 10.44 s (ke lot) dan 37.32 s (ke pantai).
- 6,081 KPS (11.34 s), 1,400 KPS (15.47 s), hentakan RM388,000 (21.68 s).
- Pisah pepenjuru jalan tar (32.6 s), hentakan 600 (40.26 s).
- 500 M bangkit dan mendarat (44.53 s).
- Chime panel Masjid (49.09 s) dan PETRON (52.85 s).
- COMEL! (56.04 s), dan pop serta chime CTA (58.86 s).

Senarai penuh ada dalam `work/sfx_v2_peristiwa.txt`, dan dijana semula oleh skrip.

## Fail
- `renders/TA-V2-PRATONTON-ZONSELAMAT-SFX-720x1280-25fps.mp4`: pratonton penuh 720p, untuk kelulusan.
- Versi akhir `TA-V2-AKHIR-1080x1920-25fps.mp4` tidak ditimpa. Versi baharu akan menggunakan nama lain selepas kelulusan.
