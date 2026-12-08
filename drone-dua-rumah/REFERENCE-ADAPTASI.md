# Analisis reference TikTok & adaptasi ke Versi B (v2)

Reference: https://vt.tiktok.com/ZSsKvXqWD/ — video TikTok Mahligai Idaman, 23.2 s, 9:16 (diakses & dimuat turun, disemak frame demi frame pada 30 fps).
Perbandingan: `preview/06_hook_reference_vs_baharu.jpg`, `preview/07_counter_reference_vs_baharu.jpg` · storyboard: `storyboard_B_reference_v2.jpg`.

## Apa yang disemak dalam reference
| Aspek | Reference (diukur) |
|---|---|
| Hook / persepsi | `🗣 : Rumah cikgu mesti tak / ada taste.` — ikon kepala biru di kiri, sentence case, putih, Montserrat SemiBold, outline hitam jelas, 2 baris center, ≈26% dari atas skrin, saiz ≈45–52 px (skala 1080) |
| Animasi hook | Kedua-dua baris + ikon muncul serentak: fade ≈0.1 s (3 frame), tiada gerakan. Keluar: fade ≈0.07–0.1 s |
| Counter / fakta | HURUF BESAR, Montserrat ExtraBold, putih + kata kunci kuning, bayang hitam halus, baris punchline paling besar (≈1.5×) |
| Animasi counter | Baris muncul satu demi satu, jarak ≈0.27–0.35 s, fade ≈0.07–0.12 s dengan sedikit blur; semua baris hilang serentak ≈0.13 s |
| Pacing | Shot drone panjang & perlahan; teks hook ≈3 s, jeda ≈0.5 s, counter ≈4 s; selepas itu visual tanpa teks |
| Peralihan | Shot 1→2: cahaya lembut (≈8.4–9.0 s). Shot 2→3: potong terus. Ke outro: potong ke hitam, outro naik dari hitam |

## Adaptasi dalam Versi B (0161, 0162, 0157, 0156)
| Elemen | Kini |
|---|---|
| Hook | `[ikon kepala biru] : Dah besar panjang pun` / `nak berkepit dengan mak!` — sentence case, putih sepenuhnya, SemiBold 52 px, outline hitam 3 px + bayang lembut, tiada kuning, 2 baris center, y ≈ 480–590. Muncul serentak fade 0.1 s (0.35 s), hilang fade 0.1 s (4.9 s) |
| Counter | `SEKURANG-KURANGNYA,` / `TAK PERLU TUNGGU RAYA` / `UNTUK JENGUK MAK.` — ExtraBold, putih, "JENGUK MAK." kuning, bayang hitam halus; baris 1–2 52 px, punchline 68 px. Baris masuk satu demi satu (8.1 / 8.4 / 8.7 s, fade 0.12 s dari blur halus), hilang serentak 0.13 s (13.9 s) |
| Footage | Clean & natural: grade cerah & jelas (tiada light leak, tiada kilauan pada footage) |
| Peralihan | Dissolve 0.3 s (seperti diluluskan); ke outro potong ke hitam dan outro naik dari hitam (seperti reference) |
| Kekal | Pin "Rumah Mak" + motion tracking, closing "Dua rumah, satu pagar. ❤️", outro khas 2.0 s termasuk animasi keluar, 20.0 s, 1080×1920 30 fps, tanpa audio, safe zone |

Nota: reference ada satu peralihan cahaya lembut antara shot 1 dan 2 (≈8.4–9.0 s). Ia **tidak** dimasukkan kerana diminta visual drone clean tanpa efek — boleh ditambah versi halus jika mahu.

Bina: `python3 build.py BREF` (lalai).
