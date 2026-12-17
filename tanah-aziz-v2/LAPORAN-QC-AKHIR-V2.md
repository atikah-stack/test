# Tanah Aziz V2 — Laporan QC Render Akhir

Fail: `renders/TA-V2-AKHIR-1080x1920-25fps.mp4` (tidak di-commit)

Render dibuat selepas kelulusan klien ("iye lulus versi terkini, render").

## Spesifikasi

| Perkara | Nilai |
|---|---|
| Resolusi / kadar bingkai | 1080×1920, 25 fps (1517 bingkai) |
| Tempoh | 60.68 s (video = audio) |
| Video | H.264 High, CRF 14, preset slow, yuv420p, ~21.8 Mb/s |
| Audio | AAC 256k, 48 kHz, dialog asal presenter sahaja |
| Kelantangan | −14.4 LUFS bersepadu, puncak −1.4 dBFS |
| Saiz | ~167 MB |

## Semakan automatik
- **blackdetect** (≥0.1 s): tiada.
- **freezedetect** (≥1.0 s): tiada.
- **silencedetect** (−45 dB, ≥1.2 s): tiada.

## Kandungan yang disahkan
- **Hook:** "TANAH SEBELAH PADANG BOLA / PANTAI PUN DEKAT!". Bermula terus pada "Hari ni Abe nak tunjuk…" (Option A).
- **Maklumat hartanah:**
  - 6,081 KPS
  - RM388,000
  - Pantai Bisikan Bayu **600 M**, dengan dialog asal penuh "dalam 600 meter je"
  - Jalan Utama Tok Bali 500 M
  - Masjid Kuala Semerak 1 KM
  - PETRON Semerak 1.5 KM
- **Penghalusan yang diluluskan:**
  - Drone jalan tar 4B3E dalam skrin pisah.
  - Tipografi 2.5D "500 M" yang tegak.
  - Panel wayfinding Masjid dan PETRON, disegerakkan dengan gerak isyarat.
  - Pembaikan sapuan dedah, supaya huruf terakhir tidak terpotong.
- **Whip-pan:** kedua-dua peralihan (~10.4 s dan ~37.3 s) kini menolak syot sebenar masuk. Pantulan cermin pada sempadan sudah dibuang.
- **CTA:** "JOM, PM ABE SEKARANG!".
- **Tiada:** muzik, kesan bunyi, suara AI atau rakaman stok/AI.

## Pemeliharaan
- Projek V1 (`tanah-aziz/`) tidak disentuh.
- Fail pratonton lama dan audio versi sebelumnya tidak ditimpa:
  - `work/audio_v2_sebelum.wav`
  - `work/audio_v2_tanpa600.wav`
