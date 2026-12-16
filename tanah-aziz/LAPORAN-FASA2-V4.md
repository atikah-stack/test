# VIDEO TANAH AZIZ — V4 PENAMBAHBAIKAN KECIL (pratonton segmen)

Rujukan induk: V3. Hanya 4 bahagian diubah. Pratonton 720×1280 @ 25 fps (x264 fast). Render penuh belum dibuat.

## Perubahan
| # | Masa (V4) | Perubahan | Bukti |
|---|---|---|---|
| 1 | 4.70–7.30 | Tipografi kinetik **SEMERAK KO?** / **TOK BALI KO?**. Montserrat Black; nama tempat putih, "KO?" kuning #FFC83D; pop-up skala. Masa setiap perkataan dari onset suara pada bentuk gelombang: SEMERAK 4.76 · KO? 5.28 · TOK BALI 5.84 · KO? 6.36. Punch-in keyframe 100 % → 101.5 % → 104 % (pada "Semerak") → 108 % (pada "Tok Bali"), ease in-out. Teks di ruang langit atas kepala (y ≈ 330–530), tidak menutup muka, tidak bertindih dengan hook (tamat 4.00) atau subtitle. Teks kekal merentasi potongan ke dron 1836 dan pudar keluar pada 7.30. | `TA-V4-BANDING-1-KINETIK.mp4`, `TA-V4-KINETIK-SKRIN.jpg` |
| 2 | 9.46–11.48 | **"Ada tuan puan, ada ni."** Sumber asal menunjukkan: Ada 10.12 · tuan puan 10.40 · ada 10.80–11.15 · **ni** 11.20–11.55. Titik keluar V3 (11.17) memotong "ada-ni", jadi bunyinya terpotong. Titik keluar baharu ialah 11.61 (dalam senyap, −66 dB). Masih guna fade 8 ms. Ruang nafas semula jadi kira-kira 0.25 s sebelum "Sekarang ni". Tiada suara dijana. Semakan Whisper audio baharu: "Ador tuan puan. Ador. Ni. Sekarang ni…". | `TA-V4-BANDING-2-AUDIO-ADA.mp4` (V3 dahulu, kemudian V4, setiap satu dengan audio sendiri) |
| 3 | 14.48–19.36 | Panel dron di belakang presenter (grafik sempadan) **dikunci pada pusat mendatar x = 540**. Dalam V3, parallax mendatar mengikut gerakan kamera dan panel hanyut sehingga x ≈ 687 (147 px ke kanan). Kini hanya ada parallax menegak halus (±10 px). Reka bentuk, saiz dan animasi tidak berubah. Kad harga (21.04–24.92) diukur dan memang sudah berpusat (pusat 539.5 px). | `TA-V4-BANDING-3-PANEL-PUSAT.mp4`, `TA-V4-PANEL-PUSAT-SEBELUM-SELEPAS.jpg` (garis merah = pusat) |
| 4 | 34.84 | "DESAIN BOLEH CUSTOM" ditukar kepada **"DESIGN BOLEH CUSTOM"** (fon, saiz, warna, animasi dan kedudukan kekal). Subtitle diselaraskan kepada "Design boleh custom,". | `TA-V4-BANDING-4-DESIGN.mp4`, `TA-V4-DESIGN-SEBELUM-SELEPAS.jpg` |

Subtitle cue "kat area Semerak kot, Tok Bali kot?" juga ditukar kepada "…Semerak ko, Tok Bali ko?" supaya sepadan dengan tipografi kinetik.

## Kesan pada garis masa
- Pembetulan audio menambah **+0.44 s (11 bingkai)**. Tempoh baharu ialah **64.08 s (1602 bingkai)**.
- Semua elemen selepas 11.04 s dianjak tepat +0.44 s: syot, kad, sempadan, landmark, kemudahan, CTA dan 30 cue subtitle. Masa relatif terhadap ucapan tidak berubah.
- Syot 2 (presenter) kini 2.60–6.60. Dron 1836 bermula pada potongan 6.60 (tempoh sama, 1.68 s) supaya potongan dalam audio itu tersembunyi. Syot presenter seterusnya bermula 8.28.
- Audio baharu: −14.3 LUFS, TP −1.4 dBFS, LRA 1.8. Tiada muzik dan tiada SFX.

## Tidak diubah
Hook, pemilihan dron, jejak sempadan, label landmark, komposit latar, kad maklumat lain, gred warna, gaya subtitle dan CTA.

## Aliran pratonton
- Matte presenter dan data jejak diguna semula.
- Overlay di-cache mengikut hash. Hanya 4 segmen dirender, masing-masing dengan 1–2 s di kiri dan kanan.
- Masa render: 4 segmen (562 bingkai) dalam kira-kira 3.5 minit.
- Render penuh 1080×1920 hanya selepas kelulusan.
