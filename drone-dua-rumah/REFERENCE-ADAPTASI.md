# Analisis reference TikTok & adaptasi ke Versi B

Reference: video TikTok Mahligai Idaman ("Haa, siapa cakap rumah cikgu tak ada taste?"), 23.2 s, 9:16.
Perbandingan visual: `preview/05_reference_vs_adaptasi.jpg` · storyboard terkini: `storyboard_B_gaya_reference.jpg`.

## Analisis reference
| Aspek | Apa yang dilihat |
|---|---|
| Storytelling | Persepsi orang ("Rumah cikgu mesti tak ada taste.") → jawapan/fakta ("INI RUMAH ENGLISH STYLE, … GUNA LPPSA.") → visual rumah tanpa teks → outro CTA |
| Pacing | 3 shot drone panjang (≈8.5 s, 6 s, 4 s) + outro ≈4 s; gerakan drone perlahan, tiada fast cut |
| Typography | Montserrat. Persepsi: sentence case, putih, dengan ikon "orang bercakap" sebagai petikan. Jawapan: HURUF BESAR bold, putih + kata kunci kuning, baris akhir lebih besar (punchline). Tiada kotak — hanya bayang lembut gelap di sekeliling huruf. Teks di 1/3 atas skrin, di tengah |
| Animasi teks | Setiap baris muncul satu demi satu (~0.15–0.2 s jarak), naik sedikit dari blur ke tajam; keluar dengan pantas |
| Peralihan | Shot 1→2: light leak / cahaya hangat keemasan di tengah (~0.7 s). Shot 2→3: potongan biasa. Ke outro: potong ke hitam, gambar outro naik dari hitam |
| Warna | Cerah, bersih, langit kebiruan, putih rumah terang, jelas (sharp) — tidak gelap/kusam |

## Adaptasi ke Versi B (4 footage: 0161, 0162, 0157, 0156)
| Elemen | Revisi 3 | Kini (gaya reference) |
|---|---|---|
| Grade | natural warm | lebih cerah & jelas, langit lebih biru, putih rumah bersih (saturasi tetap sederhana) — `tools/prep_clips.sh GRADE=ref` |
| Hook | 2 baris pop-up bersama | ikon "orang kata" 🗣️ kuning + baris muncul satu demi satu dari blur (0.25 s / 0.6 s); Bold 800, bayang glow lembut |
| Counter | fade lembut 3 baris | baris muncul satu demi satu dari blur (jarak 0.4 s); baris akhir "untuk **jenguk mak.**" lebih besar (64 px) sebagai punchline |
| Peralihan reveal 0162 → 0157 | dissolve 0.3 s | dissolve 0.3 s + light leak hangat putih-keemasan (6.8–7.8 s, puncak ≈7.12 s) — menandakan plot twist |
| Peralihan lain | dissolve 0.3 s | kekal dissolve 0.3 s (0161→0162, 0157→0156) |
| Closing | fade | fade dari blur ke tajam, hati pop |
| Masuk outro | crossfade atas shot wide | potong ke hitam, gambar outro naik dari hitam (0.3 s) + zoom halus — tepat 2.0 s termasuk animasi keluar |

Kekal tanpa perubahan: 4 footage Versi B, semua wording, pin "Rumah Mak" bersama motion tracking, safe zone, 20.0 s, outro khas 2 s, 1080×1920, tiada audio.
Tidak diambil dari reference: potongan biasa (hard cut) antara shot — dissolve 0.3 s yang telah dipersetujui dikekalkan; teks hook kekal HURUF BESAR (brief asal).

Bina: `python3 build.py BREF` (lalai).
