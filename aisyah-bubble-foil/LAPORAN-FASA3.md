# AISYAH – ALUMINIUM BUBBLE FOIL · Fasa 3: Reka Bunyi Premium (PRATONTON)

Status: **PRATONTON untuk kelulusan**. Render final belum dibuat.
Asas visual: revisi A2 terkini (`renders/fasa2c/A2-rev-PRATONTON-tanpa-kad-tanpa-latar.mp4`). Kad "Tips Bina Rumah" kekal dibuang, dan sari kata kekal tanpa latar hitam.

## 1. Fail pratonton (`renders/fasa3/`)

| # | Fail | Keterangan |
|---|------|-----------|
| 1 | `A2-SFX-PRATONTON-1080x1920-25fps.mp4` | Video penuh dengan SFX, 57.44 s |
| 2 | `AB-perbandingan-tanpa-vs-dengan-SFX.mp4` | 7 momen. Setiap momen dimainkan dua kali: **A** tanpa SFX, kemudian **B** dengan SFX (47.2 s) |
| 3 | `SFX-decision-list.csv` | Senarai keputusan SFX (jadual di seksyen 3) |
| 4 | `LAPORAN-FASA3.md` | Laporan ini |
| + | `stem-SFX-sahaja-48k.wav` | Stem SFX sahaja (untuk semakan / DAW) |
| + | `gelombang-dialog-vs-SFX.png` | Bentuk gelombang: dialog (atas) vs bas SFX (bawah, dipaparkan +6 dB) |

## 2. Sumber dan lesen SFX

**Semua 14 fail SFX ialah ciptaan asal yang disintesis secara prosedural dalam projek ini** (`data/sfx/synth.py`: numpy/scipy, seed tetap, boleh dijana semula). Tiada pustaka, rakaman atau aset luar yang digunakan, dan tiada penjanaan AI.

- Hak cipta: milik projek / pelanggan. Tiada royalti, atribusi atau had platform.
- Selamat untuk kegunaan komersial dan iklan (Meta, TikTok, YouTube). Tiada risiko tuntutan Content ID daripada pustaka pihak ketiga.
- Tiada aset luaran, jadi tiada maklumat lesen pihak ketiga yang perlu dilampirkan.

Teknik yang digunakan:
- **Whoosh:** hingar dengan penapis jalur yang bergerak (STFT).
- **Kilauan logam:** 26 separa harmonik 3–11 kHz, masuk berperingkat kiri ke kanan.
- **Ping UI:** nada sinus E6 / G6 / A6 dengan gema pendek.
- **Hentakan:** sub-bass 58 → 36 Hz.
- **Ruang (reverb):** respons impuls sintetik.

## 3. Senarai keputusan SFX (17 peristiwa, 14 fail)

Masa ialah saat dalam video. LUFS ialah sasaran kenyaringan klip (tetingkap aktif 0.8 s, sebelum ducking). Dialog berada pada ≈ −14 LUFS, jadi SFX berada **17–24 LU di bawah suara**.

| Masa (s) | Fail | Jenis bunyi | LUFS | Puncak dBFS | Duck maks / purata | Pencetus visual | Tujuan |
|---|---|---|---|---|---|---|---|
| 0.00 | sfx02_hook_air_whoosh | Whoosh udara pendek | −32 | −22.2 | 6 / 4.8 dB | Hook baris 1 naik (0.15) | Tarik perhatian saat pertama |
| 0.42 | sfx01_hook_soft_impact | Hentakan sinematik lembut | −31 | −22.2 | 3 / 2.6 dB | Hook baris 2 emas mendarat (0.42) | Beri berat pada hook |
| 7.70 | sfx03_product_metal_shimmer | Kilauan logam halus | −34 | −26.2 | 6 / 4.3 dB | Teks metalik + sapuan kilau (7.55–9.90) | Sifat reflektif produk |
| 17.50 | sfx04a_type_soft_pop | Pop tipografi lembut | −36 | −20.5 | 4 / 4.0 dB | "TIPS" kelihatan | Rentak tipografi |
| 17.66 | sfx04b_type_soft_pop | Pop tipografi lembut | −36 | −20.8 | 4 / 3.9 dB | "BINA RUMAH" kelihatan | Rentak tipografi |
| 19.38 | sfx11_transition_soft_whoosh | Whoosh peralihan | −34 | −23.2 | 6 / 4.1 dB | Lap ke B-roll 6992 (19.48–19.93) | Lancarkan peralihan |
| 20.16 | sfx05a_ar_ui_ping_E6 | Ping UI digital | −34 | −23.1 | 5 / 4.5 dB | Pin AR "Atap genting" | Isyarat label AR |
| 21.06 | sfx05b_ar_ui_ping_G6 | Ping UI digital | −34 | −22.7 | 5 / 4.8 dB | Pin AR "Kekuda" | Isyarat label AR |
| 23.36 | sfx05c_ar_ui_ping_A6 | Ping UI digital | −34 | −22.3 | 5 / 4.5 dB | Pin AR "Aluminium Bubble Foil" | Nada menaik = urutan |
| 29.60 | sfx06_hero_tech_whoosh | Whoosh teknologi | −32 | −21.2 | 5 / 3.6 dB | Ilustrasi masuk + lapisan (29.55–30.40) | Tanda segmen penjelasan |
| 30.78 | sfx07_sun_soft_rising_tone | Nada naik lembut | −35 | −25.9 | 5 / 4.2 dB | Matahari muncul (30.80) | Sumber haba |
| 30.95 | sfx08_heat_airflow | Aliran udara atmosfera | −38 | −20.7 | 6 / 5.3 dB | Sinaran haba mengalir (30.95 →) | Haba bergerak |
| 32.06 | sfx09_foil_digital_zoom | Whoosh zum digital | −34 | −20.4 | 6 / 5.6 dB | Zum ×1.9 ke foil (32.10–32.75) | Iringi zum |
| 33.30 | sfx10_heat_reflection_energy | Tenaga memantul | −32 | −26.1 | 5 / 4.4 dB | Anak panah pantulan, stagger 0.1 (33.30–33.75) | Mesej utama: haba dipantul |
| 39.60 | sfx11_transition_soft_whoosh | Whoosh peralihan | −34 | −23.2 | 6 / 4.1 dB | Lap keluar ilustrasi ke B-roll 6993 | Kembali ke rakaman sebenar |
| 52.11 | sfx05a_ar_ui_ping_E6 | Ping UI digital | −34 | −23.1 | 5 / 2.5 dB | Pin AR demo "Aluminium Bubble Foil" | AR demonstrasi akhir |
| 52.51 | sfx05b_ar_ui_ping_G6 | Ping UI digital | −34 | −22.7 | 5 / 2.9 dB | Pin AR demo "Atap genting" | AR demonstrasi akhir |

### Momen yang sengaja **tidak** diberi SFX

| Momen | Sebab |
|---|---|
| Lap masuk B-roll foil (6.72) | Bertindih dengan suara padat; kilauan pada 7.70 sudah cukup |
| Lap keluar foil (10.15), B-roll 6992 keluar (25.15), B-roll 6993 keluar (42.25) | Tidak semua peralihan perlu bunyi; elak bunyi berulang |
| Pop ketiga "TAK RASA PANAS" (17.74) | Jatuh tepat pada permulaan suara "Tips…" |
| Label ilustrasi (30.35, 32.80) dan haba baki (35.20) | Terlalu kerap selepas zum dan pantulan |
| Bilik menyejuk (36.45), denyut genting (39.15) | Suara sedang menyampaikan mesej "kurangkan panas" |
| Kad PERINGATAN (40.64) | Kad teks; suara sudah membawa mesej |

### Penyegerakan

Masa setiap SFX diambil terus daripada garis masa GSAP komposisi, bukan anggaran. Kemudian disemak dengan bingkai sebenar pada t − 0.08, t dan t + 0.12 s.

- Satu pembetulan dibuat: pop tipografi dianjak +0.06 s supaya jatuh pada bingkai pertama teks kelihatan.
- Untuk whoosh, puncak bunyi diletakkan pada titik tengah gerakan visual.

## 4. Campuran audio

- **Dialog:** `assets/audio/master.wav` (suara Aisyah yang sudah dibersihkan) **tidak diubah langsung**. Tiada EQ, tiada gain dan tiada pemampatan.
- **Ducking sidechain:** bas SFX dikawal oleh aktiviti suara (RMS 10 ms, serangan 20 ms, lepas 220 ms).
  - Ducking 3–6 dB semasa suara aktif.
  - Hentakan hook hanya di-duck 3 dB kerana kandungannya frekuensi rendah dan tidak menutup suku kata.
- Ping AR dan kilauan berada dalam jalur 1.3–11 kHz, di atas formant utama suara. Ini mengurangkan risiko menutup suku kata.
- **Tiada:** muzik latar, suara AI, bunyi kartun atau agresif.

## 5. QC audio dan video (diukur)

| Perkara | Sasaran | Diukur | Status |
|---|---|---|---|
| Kenyaringan bersepadu | ≈ −14 LUFS | **−14.0 LUFS** (sama dengan tanpa SFX) | ✅ |
| True peak | < −1 dBTP | **−1.9 dBTP** | ✅ |
| Puncak bas SFX | – | −21.7 dBFS | ✅ |
| LRA | – | 3.9 LU (asal 4.0) | ✅ |
| Klipping | Tiada | Tiada (puncak sampel campuran = puncak dialog asal, −1.86 dBFS) | ✅ |
| Peralihan audio mendadak | Tiada | Semua SFX ada fade masuk/keluar; ekor dipotong lembut pada 57.44 s | ✅ |
| Durasi | 57.44 s | Video 57.440 s, audio 57.440 s | ✅ |
| Visual tidak berubah | – | Aliran video **MD5 identik** dengan pratonton revisi (stream copy) | ✅ |
| Audio pratonton | AAC 256 kbps 48 kHz | AAC-LC 48 kHz, ≈ 243 kbps purata | ✅ |

## 6. Pemeliharaan fail

- Final master sebelum ini (`renders/final/`) tidak disentuh.
- Fasa 2, 2B dan 2C dikekalkan. Output Fasa 3 berada dalam folder baharu `renders/fasa3/`.
- Dialog `assets/audio/master.wav` tidak diubah.

## 7. Selepas kelulusan (render final)

1. Render video 1080×1920 25 fps CRF 14 daripada `index.html` semasa (revisi A2).
2. Mux dengan `work/p3/mix.wav` dikodkan AAC 256 kbps 48 kHz.
3. Simpan ke folder baharu `renders/final-v2/`, berserta cover, SRT dan laporan QC final.

Arahan untuk menjana semula:

```
python3 data/sfx/synth.py      # jana 14 SFX -> assets/sfx/
python3 data/sfx/mix.py        # campuran + ducking -> work/p3/mix.wav + SFX-decision-list.csv
```
