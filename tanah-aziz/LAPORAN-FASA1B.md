# LAPORAN FASA 1B — PRA-PRODUKSI: KOMPOSIT HIBRID & GRAFIK GERAK
**Projek:** Video Tanah Aziz — Lot PT 9324, 565 m² / 6,081 KPS, Kuala Semerak, Tok Bali
**Status:** Pra-produksi sahaja. Belum ada suntingan penuh atau render akhir. **Menunggu kelulusan** (Fasa 1A juga belum diluluskan).
**Pratonton:** tiada muzik atau SFX. Pratonton 1 dan 2 hanya membawa audio asal presenter.

---

## 1. Analisis rakaman presenter (`raw-presenter-1.mov`)
- **Spesifikasi:** 1080×1920, 25 fps CFR, 80.08 s, telefon pegang tangan, mik lapel.
- **Pencahayaan:** langit mendung rata dan terang. Tiada bayang keras, jadi pencahayaan konsisten untuk komposit.
- **Latar:**
  - Langit kelabu muda di atas (y 0–~650).
  - Barisan pokok dan rumah jiran di tengah.
  - Padang dan jalan di bawah.
  - **Asap pembakaran jiran kelihatan di latar sekitar 29–34 s** (juga dalam dron 1A84).
- **Kedudukan subjek** (dari matte, setiap bingkai):
  - Presenter di tengah, x ≈ 170–900. Kepala pada y ≈ 600–760.
  - **Ruang langit y 250–650 kosong ~100% masa**, kecuali ketika tangan diangkat (57–69 s, tangan sehingga y ≈ 300).
  - Ruang sisi sempit (~150–250 px), jadi tidak sesuai untuk kad maklumat besar.
- **Gerakan kamera** (aliran optik latar):
  - Purata 3.8 px/bingkai.
  - Stabil pada 0–12 s, 15–60 s dan 70–78 s.
  - **Laju dan goyah pada 61–67 s** (sehingga 15.6 px/bingkai) dan selepas 78 s.
- **Segmentasi (RobustVideoMatting ResNet-50, ONNX, CPU):**
  - Matte 2,002 bingkai.
  - Tepi rambut dan tangan bersih. Tiada kesan potong-tampal jelas.
  - Kabur gerakan tangan pada 64–66 s mengurangkan ketepatan tepi.
- **Ujian gantian latar penuh dengan dron pandangan atas: DITOLAK.** Presenter kelihatan "berdiri di atas peta" dan tidak semula jadi.
  - Teknik yang dipilih ialah **panel terapung di belakang presenter**. Latar asal kekal, panel diletak di zon langit, dan presenter berada di hadapan panel (kesan kedalaman).

## 2. Transkrip clean cut yang dicadangkan (62.56 s daripada 80.08 s)
| Asal (s) | Output (s) | Ucapan dikekalkan | Dibuang sebelum/selepas |
|---|---|---|---|
| 0.00–6.30 | 0.00–6.30 | Ramai orang tanya Abe. Abe, Mahligai ni tak ada kot tanah nak bina rumah kat area Semerak kot, Tok Bali kot? | jeda |
| 6.72–11.10 | 6.30–10.68 | Ni banyak orang tunjuk, alah kot KB, alah kot bandar. Ada tuan puan, ada. | "Ni." (11.24) |
| 11.55–14.42 | 10.68–13.55 | Sekarang ni Abe berada di Semerak, Tok Bali. | jeda |
| 15.00–19.50 | 13.55–18.05 | Daripada sini, kita ada satu lot banglo untuk dijual berserta dengan pakej bina rumah. | jeda |
| 19.98–26.10 | 18.05–24.17 | Bukan jual tanah sahaja. Sekaligus pakej bina rumah tuan puan, yang bermula RM388,000. | "tuan puan" berulang + "Di sini." (26.1–29.35) |
| 29.35–33.45 | 24.17–28.27 | Di mana tanah ni berkeluasan 6,081 kaki persegi. | jeda |
| 34.05–36.45 | 28.27–30.67 | Di mana tuan puan boleh bina rumah dengan kami, bermula | jeda |
| 37.15–39.50 | 30.67–33.02 | keluasan 1,400 kaki persegi dan ke atas. | jeda |
| 40.05–41.65 | 33.02–34.62 | Desain boleh custom, jangan risau tuan puan. | jeda |
| 42.20–44.70 | 34.62–37.12 | Di mana kat sini memang banyak kemudahan tuan puan. | jeda |
| 45.20–48.95 | 37.12–40.87 | Kalau tuan puan minat area pantai, tuan puan boleh ambil kawasan tanah ni. | **"Di mana pantai kat kawasan ni tuan puan" (ulangan, 48.98–51.18)** |
| 51.40–53.02 | 40.87–42.49 | Pantai Bisikan Bayu tuan puan, | jeda |
| 54.30–56.55 | 42.49–44.74 | sejauh **900 meter** sahaja. | jeda |
| 57.35–60.80 | 44.74–48.19 | Dan ke jalan besar hanyalah dalam 500 meter sahaja tuan puan. | jeda |
| 61.15–66.28 | 48.19–53.32 | Bila tuan puan ke sebelah kanan, akan jumpa Masjid Kuala Semerak. | jeda |
| 66.70–69.25 | 53.32–55.87 | Dan kalau ke kanan, akan jumpa Petron Semerak tuan puan. | jeda |
| 69.78–71.95 | 55.87–58.04 | Memang sangat comel tuan puan tanah sini. | **"Rugi tak dapat." (permulaan salah, 72.44)** |
| 73.58–75.05 | 58.04–59.51 | Rugi kat tuan puan tak grab sekarang. | "So," |
| 75.70–78.75 | 59.51–62.56 | Kalau berminat, PM Abe sekarang. | ekor 78.75–80.08 |

- Tiada perkataan diubah atau ditambah, dan tiada suara AI.
- Titik potong muktamad akan diperhalusi pada bentuk gelombang semasa suntingan.
- Audio presenter kekal berterusan di bawah semua tindihan.

## 3. Penilaian kesesuaian teknik (berdasarkan ukuran sebenar)
| Output (s) | Gerak kamera purata / p95 (px/bingkai) | Puncak subjek (y) | Masking/komposit belakang |
|---|---|---|---|
| 0.00–6.30 | 1.3 / 2.3 | 674 | **YA** |
| 6.30–10.68 | 0.6 / 1.2 | 388 (tangan naik) | TIDAK (tangan ke zon langit) |
| 10.68–13.55 | 3.0 / 4.5 | 684 | SEDERHANA |
| 13.55–18.05 | 2.1 / 5.5 | 718 | **YA** (Pratonton 1) |
| 18.05–24.17 | 2.0 / 4.7 | 706 | **YA** |
| 24.17–28.27 | 1.3 / 3.6 | 734 | SEDERHANA (lengan ke tepi kanan) |
| 28.27–30.67 | 1.6 / 3.1 | 716 | **YA** |
| 30.67–33.02 | 3.5 / 4.0 | 686 | SEDERHANA |
| 33.02–34.62 | 0.8 / 1.3 | 704 | **YA** |
| 34.62–37.12 | 1.1 / 1.6 | 674 | **YA** |
| 37.12–40.87 | 0.9 / 1.7 | 674 | **YA** |
| 40.87–42.49 | 4.2 / 4.7 | 572 | TIDAK |
| 42.49–44.74 | 2.4 / 3.2 | 738 | **YA** |
| 44.74–48.19 | 1.7 / 3.0 | 520 | SEDERHANA (subjek di tepi bingkai 93% masa) |
| 48.19–53.32 | **5.7 / 15.6** | **298** | **TIDAK** (kamera laju, tangan diangkat) |
| 53.32–55.87 | 3.6 / 8.6 | 634 | SEDERHANA |
| 55.87–62.56 | 1.6–2.6 | 564–628 | SEDERHANA |

**Kesimpulan:**
- Masking digunakan **hanya** pada 13.55–24.17 dan 33.02–40.87.
- Bahagian Masjid/Petron (48–56 s) tidak sesuai untuk masking. Bahagian ini menggunakan dron skrin penuh dengan grafik maklumat.

## 4. Pelan rawatan visual berasaskan masa (output)
| # | Output (s) | Teknik | Sumber | Grafik |
|---|---|---|---|---|
| 1 | 0.00–2.60 | Dron skrin penuh | 144FC 0.0–2.6 | Hook (pilih dari 5 pilihan Fasa 1) |
| 2 | 2.60–6.30 | Presenter asli | presenter | — |
| 3 | 6.30–7.80 | Dron skrin penuh (tutup jump cut) | 1836 0.0–1.5 | — |
| 4 | 7.80–10.68 | Presenter | presenter | — |
| 5 | 10.68–13.55 | Maklumat terapung | presenter | Cip lokasi: KUALA SEMERAK, TOK BALI |
| 6 | 13.55–18.05 | **Panel dron di belakang presenter** | presenter + 4B3E 2.0–6.5 | Sempadan dijejak, cip PT 9324 |
| 7 | 18.05–24.17 | Maklumat terapung | presenter | Kad: PAKEJ TANAH + RUMAH, BERMULA RM388,000 (kiraan) |
| 8 | 24.17–28.27 | **Dron, sempadan dijejak tanah** | 4B3E 0.0–4.1 | PT 9324 / 6,081 KPS / 565 m² |
| 9 | 28.27–33.02 | Dron skrin penuh (tutup potongan "bermula / keluasan") | DJI (gred D-Log) | Kad: BINA RUMAH BERMULA 1,400 KPS |
| 10 | 33.02–34.62 | Presenter + cip | presenter | DESAIN BOLEH CUSTOM |
| 11 | 34.62–37.12 | **Panel imej rujukan di belakang presenter** | presenter + rujukan asal | Zum perlahan ke PT 9324 |
| 12 | 37.12–44.74 | Dron skrin penuh, laluan ke laut | jalan-utama 0.0–7.6 | Pantai Bisikan Bayu (**jarak perlu disahkan**) |
| 13 | 44.74–48.19 | Dron skrin penuh | 4E71 2.0–5.5 | 500 m ke jalan utama Tok Bali (maklumat, bukan pin) |
| 14 | 48.19–55.87 | Dron skrin penuh + kad senarai | 1A84 0.0–3.5 + 144FC | Masjid Kuala Semerak 1 km, PETRON Semerak 1.5 km |
| 15 | 55.87–58.04 | Dron, sempadan dijejak | 4B3E 5.5–7.7 | PT 9324 |
| 16 | 58.04–62.56 | Presenter + CTA | presenter | PM ABE SEKARANG (zon bawah selamat) |

**Jump cut yang masih kelihatan pada presenter** (10.68, 18.05, 33.02, 59.51): saya cadangkan tolak-masuk halus (skala 100% ↔ 106%) pada titik potong. Tiada interpolasi bingkai.
**Zon selamat:** teks dalam y 260–1500 dan x 96–984. Muka presenter tidak dilitupi (disahkan melalui matte setiap bingkai).

## 5. Grafik lokasi & kemudahan: pin dijejak atau maklumat?
| Item | Boleh disahkan dalam rakaman? | Keputusan |
|---|---|---|
| Kuala Semerak, Tok Bali | Kawasan sahaja | Cip maklumat |
| Pantai Bisikan Bayu | Laut kelihatan (144FC, jalan-utama), tetapi lokasi pantai tidak dapat ditentukan | **Grafik maklumat, bukan pin** |
| Jalan utama Tok Bali (500 m) | Jalan kelihatan, tetapi tidak dapat disahkan sebagai jalan utama Tok Bali | Grafik maklumat |
| Masjid Kuala Semerak (1 km) | Tidak kelihatan | Grafik maklumat |
| PETRON Semerak (1.5 km) | Tidak kelihatan | Grafik maklumat |
| **PT 9324** | **Disahkan (Fasa 1A, TINGGI)** | **Sempadan dijejak tanah** |

## 6. Pratonton (renders/fasa1b/)
1. **`TA-1B-PRATONTON-1-PANEL-BELAKANG-PRESENTER.mp4`** (4.48 s, asal 15.00–19.50)
   - Panel dron 4B3E dengan sempadan dijejak, sudut bulat 32 px, bayang lembut.
   - Paralaks 0.6× gerakan kamera, masuk dengan skala 0.94→1.
   - Presenter dimatte di hadapan panel. Nisbah sumber dikekalkan (potongan 1000×800 → 860×688).
2. **`TA-1B-PRATONTON-2-MAKLUMAT-TERAPUNG.mp4`** (4.12 s, asal 29.35–33.45)
   - Kad kaca gelap di ruang langit.
   - Kiraan 0 → 6,081 KPS, ikon Lucide map-pin dan land-plot, 565 m² · LOT PT 9324.
   - Presenter dikomposit di hadapan kad.
3. **`TA-1B-PRATONTON-3-SEMPADAN-DIJEJAK.mp4`** (5.00 s, 4B3E 0–4.96 s)
   - Garis #FFC83D dilukis progresif, kemudian isian 20% dan cahaya halus.
   - Label PT 9324 / 6,081 KPS (kiraan) / 565 m² dijejak pada pusat lot.
   - Penjejakan dari Fasa 1A (goncangan p95 0.20 px).

Juga disediakan:
- `TA-1B-PAPAN-CERITA-GRAFIK.jpg`: papan cerita 14 babak.
- `TA-1B-SAMPEL-LOKASI-KEMUDAHAN.jpg`: sampel kad kemudahan.
- Pratonton pengenalpastian tanah dari Fasa 1A (`renders/fasa1a/`).

Spesifikasi: 1080×1920, 25 fps, H.264 High CRF 14, AAC 192k (audio presenter sahaja).

## 7. Isu yang perlu disahkan
1. **Jarak ke Pantai Bisikan Bayu:** presenter menyebut **"sejauh 900 meter"** (disahkan dengan 3 larian whisper: ms, id dan en), tetapi arahan menyatakan **600 m**. Grafik tidak boleh bercanggah dengan audio. Mana satu yang betul? (Sampel kad sekarang memaparkan 600 m mengikut arahan.)
2. **Masjid 1 km dan PETRON 1.5 km:** presenter hanya menyebut "ke sebelah kanan" tanpa jarak. Jarak dari arahan anda akan dipaparkan sebagai maklumat.
3. **Harga "bermula RM388,000"** disebut dalam audio tetapi tiada dalam senarai grafik arahan. Mahu dipaparkan (babak 7)?
4. **Teks hook** belum dipilih (5 pilihan dalam Fasa 1).
5. **Asap pembakaran jiran** kelihatan di latar presenter (~29–34 s) dan dalam 1A84. Ia rakaman sebenar, tidak diubah.
6. **Fasa 1A belum diluluskan.** Pratonton 1 dan 3 menggunakan penjajaran sempadan Fasa 1A.

## 8. Fail kod
- `data/matte_rvm.py`: matte RVM ONNX.
- `data/f1b_analyse.py`: analisis subjek, kamera dan ruang.
- `data/f1b_previews.py`: tiga pratonton.
- `data/f1b_storyboard.py`
- `design/f1b_overlay.html` + `design/shoot.js`: grafik Montserrat dan Lucide.
- Model RVM (GPL-3.0, alat pemprosesan sahaja) disimpan di `work/models/` dan tidak di-commit.
