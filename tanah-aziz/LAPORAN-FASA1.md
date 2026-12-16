# LAPORAN FASA 1 — Video Tanah Aziz: Hybrid Cinematic Land Showcase

**Status:** ANALISIS & CADANGAN SAHAJA. Tiada suntingan atau render dibuat. Menunggu kelulusan.
**Sumber:** folder Google Drive (10 fail). Semua fail asal disimpan baca sahaja (`chmod 444`); SHA-256 direkodkan dalam `work/sha256.txt`.

---

## ⚠️ Perkara yang perlu disahkan sebelum Fasa 2

| # | Perkara | Butiran |
|---|---|---|
| 1 | **Keluasan yang disebut presenter** | Presenter menyebut keluasan pada **00:30.6–00:33.4**. Whisper tanpa petunjuk mendengar "9,081", "1,081" atau "6,081 kaki persegi". Brief pula menyatakan 565 m² ≈ 6,082 kps (565 × 10.764 = 6,081.6). Kemungkinan besar presenter menyebut **"6,081"** (pembundaran ke bawah), tetapi **sila dengar dan sahkan**. Grafik akan menggunakan angka brief (**565 m² · ±6,082 kps**) dan tidak akan mengubah suara presenter. |
| 2 | **Arah masjid & Petron** | Presenter menyebut "ke sebelah **kanan** → Masjid Kuala Semerak" dan "kalau ke **kanan** → Petron Semerak". Kedua-duanya "kanan"; mungkin salah satunya "kiri". Arah tidak akan dipaparkan pada skrin, hanya nama tempat. |
| 3 | **Harga** | "Pakej bina rumah … bermula **RM388,000**" (konsisten dalam 4 semakan whisper). Ini harga pakej tanah + rumah yang disebut presenter, **bukan** harga tanah sahaja. |
| 4 | **Ejaan nama tempat** | "Pata'" ialah dialek Kelantan untuk **pantai**, merujuk **Pantai Bisikan Bayu**. Masjid Kuala Semerak, Petron Semerak, Semerak, Tok Bali — sila sahkan ejaan untuk label. |
| 5 | **Struktur dalam lot** | Dalam PT 9324 terdapat kawasan berpagar jaring hitam berisi longgokan bahan berbalut plastik (kepingan panjang). Sila sahkan sama ada ia milik/akan dialihkan. Ia tidak akan disembunyikan atau diubah (footage asal). |
| 6 | **Asap pembakaran terbuka** | Klip `copy_1A8470FB` (±3.5–7.2 s) menunjukkan asap dari kawasan rumah jiran berhampiran lot. Cadangan: elakkan bahagian paling tebal asap atau minimumkan tempohnya. |

---

## 1. Inventori aset

| Fail | Jenis | Durasi | Kegunaan |
|---|---|---|---|
| `raw-presenter-1.mov` | Presenter (Aziz) | 80.08 s | Penceritaan utama |
| `rujukan-kedudukan-tanah.png` | Imej rujukan 941×1672 (top-down + label) | — | Sempadan PT 9324 (merah), lot jiran, simpanan jalan, kawasan padang bola |
| `copy_144FC4FD…MOV` | Drone oblique tinggi, laut di ufuk | 6.13 s | Hook / pantai |
| `copy_183605CB…MOV` | Drone oblique ke arah darat (bukit di ufuk) | 4.33 s | Pin lokasi |
| `copy_1A8470FB…MOV` | Drone menghampiri lot (oblique → dekat) | 7.17 s | Reveal lot |
| `copy_4B3ECF52…MOV` | Drone top-down, turun perlahan | 7.82 s | Sempadan & keluasan (terbaik) |
| `copy_4E71482E…MOV` | Drone oblique: padang bola → deretan rumah & lot | 7.45 s | Kemudahan / konteks |
| `dji_fly_…_d_logm.mov` | Drone top-down dekat, **D-Log M** | 9.37 s | Butiran tanah (perlu gred) |
| `jalan-utama-ke-tanah.mov` | Drone sepanjang jalan & terusan ke arah laut | 7.61 s | Akses jalan |
| `IMG_2825.MOV` | iPhone, aras tanah, kamera berputar 37° | 6.31 s | **Tidak disyorkan** (ufuk senget hampir sepanjang klip) |

Helaian kenalan semua klip: `TA-FASA1-INVENTORI-DRONE.jpg`.

## 2. Analisis teknikal

| Fail | Resolusi | FPS sebenar | Codec | Warna | Pergerakan (median) | Gegaran baki | Nota |
|---|---|---|---|---|---|---|---|
| raw-presenter-1 | 1080×1920 | 25 (CFR, 2002 bingkai) | H.264 | BT.709 | Kamera pegun, presenter bergerak | — | Audio AAC 44.1 kHz stereo, **−15.7 LUFS**, LRA 3.6 LU; mikrofon lapel kelihatan; angin rendah (tenaga <120 Hz hampir sifar kecuali 2 saat) |
| copy_144FC4FD | 1080×1920 | 62.5 | H.264 24 Mbps | BT.709 | 1.3 px/bingkai, zum 1.55× | 0.08 px | Sangat stabil |
| copy_183605CB | 1080×1920 | 55.0 | H.264 23 Mbps | BT.709 | 1.3 px/bingkai | 0.06 px | Stabil |
| copy_1A8470FB | 1080×1920 | 62.5 | H.264 24 Mbps | BT.709 | 4.9 px/bingkai, putaran 132° (orbit) | 0.08 px | Stabil; asap 3.5–7.2 s |
| copy_4B3ECF52 | 1080×1920 | 50.0 | H.264 21 Mbps | BT.709 | Turun menegak + putar 29° | 0.05 px | Terbaik untuk penjejakan |
| copy_4E71482E | 1080×1920 | 50.0 | H.264 21 Mbps | BT.709 | 2.2 px/bingkai, putar 42° | 0.08 px | Stabil |
| dji_…_d_logm | 1214×2160 | 25.0 | H.264 18 Mbps | **D-Log M** (rata) | 5 px/bingkai, putar 50°, zum keluar | 0.08 px | Perlu penukaran log → Rec.709 |
| jalan-utama-ke-tanah | 1080×1920 | 50.0 | H.264 21 Mbps | BT.709 | 8 px/bingkai (laju) | 0.09 px | Stabil, paling tajam |
| IMG_2825 | 1920×1080 (putaran −90° → potret) | 60 | H.264 | BT.709 | Putaran 37° | 0.10 px | iPhone 16 Pro Max; ada audio angin |

- Semua klip drone sudah stabil (gegaran baki ≤ 0.09 px/bingkai), jadi **penstabilan tambahan tidak diperlukan**.
- Klip `copy_` mempunyai kadar bingkai luar biasa (62.5/55 fps). Ini menunjukkan ia sudah dieksport semula atau diubah kelajuan dalam aplikasi lain. Tiada jurang bingkai ditemui.
- Semua klip akan diselaraskan ke 25 fps CFR melalui pemilihan bingkai (tiada interpolasi).

## 3. Transkrip asal bercap masa

Whisper large-v3 dijalankan dua kali (tanpa dan dengan kosa kata tempatan), ditambah semakan silang 4 cara pada segmen nombor. Perkataan dalam [ ] ialah tafsiran atau perlu disahkan.

| Masa | Ucapan |
|---|---|
| 00:00.0–00:06.3 | Ramai orang tanya Abe. Abe, Mahligai ni tak ada kot tanah nak bina rumah kat area Semerak kot, Tok Bali kot? |
| 00:06.8–00:11.0 | Ni banyak orang tunjuk alah kot [jauh], KB alah kot, bandar alah kot. Ada tuan puan, ada. |
| 00:11.3–00:14.4 | Ni. Sekarang ni Abe berada di Semerak, Tok Bali. |
| 00:15.0–00:19.4 | Daripada sini, kita ada satu lot banglo untuk dijual berserta dengan pakej bina rumah. |
| 00:20.0–00:27.7 | Bukan jual tanah sahaja. Sekaligus pakej bina rumah tuan puan, yang bermula RM388,000 tuan puan. [Haa.] |
| 00:28.7–00:33.4 | Di sini. Di mana tanah ni berkeluasan **[6,081]** kaki persegi. |
| 00:34.1–00:36.4 | Di mana tuan puan boleh bina rumah dengan kami, bermula — |
| 00:37.2–00:39.5 | keluasan 1,400 kaki persegi dan ke atas. |
| 00:40.1–00:41.6 | Desain boleh custom, jangan risau tuan puan. |
| 00:42.2–00:44.7 | Di mana kat sini memang banyak kemudahan tuan puan. |
| 00:45.2–00:48.9 | Kalau tuan puan minat area pata' [pantai], tuan puan boleh ambil kawasan tanah ni. |
| 00:49.0–00:50.9 | Di mana pata' kat kawasan ni tuan puan. |
| 00:51.4–00:53.0 | Pata' Bisikan Bayu tuan puan, |
| 00:54.3–00:56.5 | sejauh 900 meter sahaja. |
| 00:57.4–00:60.8 | Dan ke jalan besar hanyalah dalam 500 meter sahaja tuan puan. |
| 01:01.2–01:06.2 | Bila tuan puan ke sebelah kanan, akan jumpa Masjid Kuala Semerak. |
| 01:06.7–01:09.2 | Dan kalau ke kanan [kiri?], akan jumpa Petron Semerak tuan puan. |
| 01:09.8–01:11.9 | Memang sangat comel tuan puan tanah sini. |
| 01:12.4–01:13.4 | Rugi tak dapat. |
| 01:13.6–01:15.0 | Rugi kat tuan puan tak grab sekarang. |
| 01:15.6–01:18.7 | So, kalau berminat, PM Abe sekarang. |

Presenter merujuk dirinya sebagai "Abe" (panggilan Kelantan untuk abang).

## 4. Cadangan transkrip clean cut

| Asal | Output | Ucapan dikekalkan |
|---|---|---|
| 0.00–6.30 | 0.00–6.30 | Ramai orang tanya Abe. Abe, Mahligai ni tak ada kot tanah nak bina rumah kat area Semerak kot, Tok Bali kot? |
| 6.72–11.10 | 6.30–10.68 | Ni banyak orang tunjuk alah kot KB, alah kot bandar. Ada tuan puan, ada. |
| 11.55–14.42 | 10.68–13.55 | Sekarang ni Abe berada di Semerak, Tok Bali. |
| 15.00–19.50 | 13.55–18.05 | Daripada sini, kita ada satu lot banglo untuk dijual berserta dengan pakej bina rumah. |
| 19.98–26.10 | 18.05–24.17 | Bukan jual tanah sahaja. Sekaligus pakej bina rumah tuan puan, yang bermula RM388,000. |
| 29.35–33.45 | 24.17–28.27 | Di mana tanah ni berkeluasan [6,081] kaki persegi. |
| 34.05–36.45 | 28.27–30.67 | Di mana tuan puan boleh bina rumah dengan kami, bermula |
| 37.15–39.50 | 30.67–33.02 | keluasan 1,400 kaki persegi dan ke atas. |
| 40.05–41.65 | 33.02–34.62 | Desain boleh custom, jangan risau tuan puan. |
| 42.20–44.70 | 34.62–37.12 | Di mana kat sini memang banyak kemudahan tuan puan. |
| 45.20–48.95 | 37.12–40.87 | Kalau tuan puan minat area pata', tuan puan boleh ambil kawasan tanah ni. |
| 51.40–53.02 | 40.87–42.49 | Pata' Bisikan Bayu tuan puan, |
| 54.30–56.55 | 42.49–44.74 | sejauh 900 meter sahaja. |
| 57.35–60.80 | 44.74–48.19 | Dan ke jalan besar hanyalah dalam 500 meter sahaja tuan puan. |
| 61.15–66.28 | 48.19–53.32 | Bila tuan puan ke sebelah kanan, akan jumpa Masjid Kuala Semerak. |
| 66.70–69.25 | 53.32–55.87 | Dan kalau ke kanan, akan jumpa Petron Semerak tuan puan. |
| 69.78–71.95 | 55.87–58.04 | Memang sangat comel tuan puan tanah sini. |
| 73.58–75.05 | 58.04–59.51 | Rugi kat tuan puan tak grab sekarang. |
| 75.70–78.75 | 59.51–62.56 | Kalau berminat, PM Abe sekarang. |

Titik potong ini anggaran dari cap masa perkataan. Dalam Fasa 2, setiap potongan akan diperhalusi pada bentuk gelombang (sempadan suku kata dan nafas). Lintas-pudar audio 10–20 ms akan digunakan supaya tiada klik.

## 5. Dialog yang dibuang

| Asal | Dibuang | Sebab |
|---|---|---|
| 6.30–6.72 | jeda | Ruang mati 0.4 s |
| 11.10–11.55 | "Ni." | Kata pengisi + jeda |
| 14.42–15.00 | jeda | Ruang mati |
| 19.50–19.98 | jeda | Ruang mati |
| 26.10–29.35 | "tuan puan. Haa. … Di sini." | "Tuan puan" berulang, kata pengisi "Haa", jeda 1.3 s, dan "Di sini" lewah (ayat seterusnya bermula "Di mana…") |
| 33.45–34.05 | jeda | Ruang mati |
| 36.45–37.15 | jeda tengah ayat | Ayat "bermula … keluasan 1,400" disambung |
| 39.50–40.05 / 41.65–42.20 / 44.70–45.20 | jeda | Ruang mati |
| 48.95–51.40 | "Di mana pata' kat kawasan ni tuan puan." | Pengulangan maksud ayat sebelumnya |
| 53.02–54.30 | jeda 1.3 s | Ruang mati sebelum "sejauh 900 meter" |
| 56.55–57.35 / 60.80–61.15 / 66.28–66.70 / 69.25–69.78 | jeda | Ruang mati |
| 71.95–73.58 | "Rugi tak dapat." | Permulaan palsu (dibetulkan serta-merta kepada "Rugi kat tuan puan tak grab sekarang") |
| 75.05–75.70 | "So," + jeda | Kata pengisi |
| 78.75–80.08 | ekor | Ruang mati penutup |

Tiada fakta (harga, keluasan, jarak, nama tempat) dibuang. Maksud dan rentak semula jadi dikekalkan.

## 6. Anggaran durasi

| Versi | Durasi |
|---|---|
| Asal | 80.1 s |
| Clean cut (cadangan) | **±62.6 s** (julat sebenar 62–65 s selepas pelarasan nafas) |
| Video akhir | Sama dengan clean cut. Overlay drone menutup visual presenter dengan audio presenter berterusan (J/L-cut), jadi tiada masa tambahan. |

## 7. Lima cadangan hook (berdasarkan dialog sebenar)

Spesifikasi: Montserrat Black/ExtraBold, putih + #FFC83D, 2 baris, ±3.5 s, tengah.

| # | Baris 1 (putih) | Baris 2 (kuning #FFC83D) | Asas dialog |
|---|---|---|---|
| **1 (disyorkan)** | ADA TANAH DI SEMERAK? | **ADA, TUAN PUAN!** | Soalan "tak ada kot tanah… Semerak?" dan jawapan "Ada tuan puan, ada." Menjawab soalan penonton sendiri. |
| 2 | TANAH + PAKEJ BINA RUMAH | **BERMULA RM388K** | "Sekaligus pakej bina rumah… bermula RM388,000" |
| 3 | LOT BANGLO TOK BALI | **900M KE PANTAI!** | "Pata' Bisikan Bayu… sejauh 900 meter sahaja" |
| 4 | BUKAN JUAL TANAH SAHAJA! | **SIAP PAKEJ BINA RUMAH** | Petikan terus presenter |
| 5 | LOT BANGLO 565 M² | **DEKAT PANTAI BISIKAN BAYU** | Keluasan (brief) + lokasi |

Hook 1 paling kuat untuk retensi kerana ia meniru soalan penonton dan dijawab terus oleh presenter dalam 10 s pertama. Hook 2 paling kuat untuk niat beli tetapi mendedahkan harga lebih awal.

## 8. Konsep suntingan

**"Soalan → Jawapan → Bukti dari udara."** Presenter menjawab soalan biasa ("ada tak tanah di Semerak?"). Setiap fakta yang disebut terus disokong dengan footage drone dan grafik yang dijejak pada tanah sebenar.

| Teknik | Aplikasi |
|---|---|
| Clean cut | Buang pengisi, jeda dan pengulangan (bahagian 5). Potong pada sempadan suku kata. |
| J-cut | Audio "Ramai orang tanya Abe…" bermula di atas drone hook. Visual presenter masuk pada "Abe, Mahligai ni…". |
| L-cut | "Pata' Bisikan Bayu…" diteruskan di atas drone laut. Audio presenter tidak terputus di bawah semua overlay drone. |
| Punch-in digital halus | 100% ↔ 108% pada potongan lompat presenter untuk menyembunyikan jump cut (had 110% kerana sumber 1080p). |
| Overlay drone | Hanya di mana dialog menyebut tempat atau fakta (bahagian 9), bukan secara rawak. |
| Speed ramp | Pemilihan bingkai sahaja: klip 50–62.5 fps boleh diperlahankan hingga 0.5× dengan lancar tanpa interpolasi; ramp lancar di tepi overlay. |
| Grafik dijejak | Sempadan PT 9324 dijejak homografi bingkai demi bingkai (bahagian 10). |
| Sorotan kata kunci | Kata kunci kuning #FFC83D pada sari kata/label: RM388,000, 565 m², 1,400 KPS, 900 M, 500 M. |
| Kurangkan bunyi angin | Hanya penapis lulus-tinggi ringan (80 Hz) dan penyamaan kenyaringan ke −14 LUFS. Audio sudah bersih. |
| Gred warna | Semula jadi: penukaran D-Log M → Rec.709 untuk klip DJI. Klip lain hanya padanan dedahan/imbangan putih ringan supaya seragam. |
| Penstabilan | Tidak diperlukan (gegaran baki ≤ 0.09 px). |

Tiada muzik dan tiada SFX pada peringkat ini. Tiada peralihan buatan; potongan terus sahaja, dengan pudar silang ringkas hanya dari drone ke presenter jika perlu.

## 9. Pelan overlay drone (masa output clean cut)

| Output (s) | Dialog | Visual | Sumber (s) | Kelajuan |
|---|---|---|---|---|
| 0.0–3.5 | "Ramai orang tanya Abe…" | Drone pantai + kampung + **hook** | 144FC 0.0–3.5 | 1× |
| 3.5–10.7 | "…tak ada kot tanah… Ada tuan puan, ada." | Presenter | — | — |
| 10.7–13.6 | "Sekarang ni Abe berada di Semerak, Tok Bali." | Drone darat + **pin lokasi** | 1836 0.0–2.9 | 1× |
| 13.6–18.0 | "…satu lot banglo untuk dijual berserta pakej bina rumah" | Drone menghampiri lot; **sempadan dilukis** apabila lot penuh dalam bingkai | 1A84 0.0–5.4 | 1.2× → 1× |
| 18.0–24.2 | "Bukan jual tanah sahaja… bermula RM388,000" | Presenter + **kad harga** | — | — |
| 24.2–28.3 | "…tanah ni berkeluasan [6,081] kaki persegi" | Top-down + sempadan + isian + **kaunter 565 m²** | 4B3E 0.0–4.1 | 1× |
| 28.3–34.6 | "…bermula keluasan 1,400 kps… Desain boleh custom" | Presenter + kata kunci | — | — |
| 34.6–37.1 | "…banyak kemudahan" | Oblique padang bola → lot (dijejak) + label **KAWASAN PADANG BOLA** | 4E71 1.0–3.5 | 1× |
| 37.1–40.9 | "Kalau minat area pata'…" | Presenter | — | — |
| 40.9–44.7 | "Pata' Bisikan Bayu… 900 meter" | Ufuk laut + label **PANTAI BISIKAN BAYU ±900 M** | 144FC 3.5–6.1 | 0.7× |
| 44.7–48.2 | "…jalan besar dalam 500 meter" | Penerbangan sepanjang jalan + **±500 M KE JALAN BESAR** | jalan-utama 0.0–3.5 | 1× |
| 48.2–55.9 | "…Masjid Kuala Semerak… Petron Semerak" | Presenter + cip ikon (tiada arah) | — | — |
| 55.9–58.0 | "Memang sangat comel tanah sini." | Top-down dekat (D-Log M digred) + sempadan bercahaya | DJI 1.5–3.6 | 1× |
| 58.0–62.6 | "Rugi… grab sekarang. PM Abe sekarang." | Presenter + **CTA "PM SEKARANG"** | — | — |

Nisbah: ±48% drone, ±52% presenter. Tiada bingkai drone digunakan dua kali. `IMG_2825` tidak digunakan.

## 10. Grafik gerakan sempadan

**Pengenalpastian lot:** imej rujukan sepadan dengan footage. PT 9324 berada di simpang "simpanan jalan" (bucu barat daya dipotong serong), bersebelahan rumah lot 13270 di timur dan lot 13273 di utara. Struktur berpagar jaring di dalam lot menjadi penanda yang jelas dalam semua klip drone.

**Bucu sempadan diekstrak dari titik merah rujukan** (piksel rujukan): (330,925) · (510,927) · (514,1103) · (368,1102) · (332,1067), iaitu 5 bucu. Tiada bucu dianggar atau ditambah.

**Ujian kebolehlaksanaan** (`TA-FASA1-MOCKUP-SEMPADAN-PT9324.jpg`):

- Homografi automatik SIFT + RANSAC (17 inlier) dari rujukan ke bingkai 0 klip `4B3ECF52` meletakkan sempadan tepat di tempatnya:
  - sisi barat rata dengan tepi jalan;
  - bucu serong menghadap simpang;
  - sisi timur di pagar rumah 13270;
  - jalur pokok/parit antara lot dan jalan selatan dikekalkan seperti rujukan.
- Semakan skala: dengan 565 m², sisi lot ≈ 24 × 24 m. Ini konsisten dengan rujukan dan hanya digunakan sebagai semakan dalaman, tidak dipaparkan.

| Grafik | Cadangan | Klip |
|---|---|---|
| Garis sempadan kuning bercahaya | Garis #FFC83D 6–7 px + cahaya kabur; dilukis mengikut perimeter dalam 0.8 s | 1A84, 4B3E, 4E71, DJI |
| Isian lutsinar | #FFC83D legap 20–25%, pudar masuk selepas garis lengkap | 4B3E |
| Penjejakan tanah | Homografi rujukan → bingkai kunci (SIFT + titik kawalan manual), kemudian homografi bingkai-ke-bingkai (aliran optik pada satah tanah). Semakan hanyutan setiap 1 s terhadap penanda (bucu struktur, tepi jalan, simpang). | Semua klip sempadan |
| Info terapung | "PT 9324" + "565 m² · ±6,082 KPS", dilekatkan pada pusat lot (dijejak), Montserrat Black/Inter | 4B3E, 1A84 |
| Pin lokasi | Pin + "SEMERAK, TOK BALI" | 1836 |
| Kaunter keluasan | 0 → 565 m² dalam 1.2 s, kemudian "±6,082 KPS" | 4B3E |
| Label akses jalan | **Hanya label yang ada dalam rujukan**: "SIMPANAN JALAN" (2 sisi) dan "KAWASAN PADANG BOLA". "Jalan besar ±500 m" dan "pantai ±900 m" adalah teks jarak dari dialog, tanpa garis laluan rekaan. | 4B3E, 4E71 |

**Tidak akan dibuat:** sempadan lot jiran, laluan ke pantai/masjid/Petron, atau sebarang perubahan bentuk tanah, jalan dan persekitaran.

## 11. Papan cerita & aliran visual

Lihat `TA-FASA1-PAPAN-CERITA.jpg` (14 babak, bingkai sebenar dari footage):

Hook (drone pantai) → Presenter (soalan/jawapan) → Pin lokasi → Reveal lot + sempadan → Presenter + harga → Top-down + keluasan → Presenter (rumah 1,400 kps, custom) → Konteks padang bola → Presenter (pantai) → Laut ±900 m → Jalan ±500 m → Presenter (masjid/Petron) → Top-down dekat → CTA.

Pola selang-seli presenter ↔ drone setiap 3–7 s mengekalkan retensi tanpa peralihan buatan.

## 12. Had teknikal & isu berpotensi

1. **Keluasan yang disebut** tidak pasti dari audio (perkara #1 di atas).
2. **Ketepatan sempadan** bergantung pada imej rujukan (bukan pelan ukur). Jangkaan ralat penjajaran ±0.5–1 m di tanah. Pada klip oblique (1A84, 4E71), kanopi pokok di tepi selatan lot akan menutup sebahagian garis. Garis akan dilukis di belakang/dipudarkan di kawasan tertutup, bukan diteka.
3. **DJI D-Log M** memerlukan penukaran warna. Tiada LUT rasmi DJI dalam sesi ini, jadi penukaran akan dibuat dengan lengkung manual dan dipadankan secara visual dengan klip Rec.709. Pratonton akan disediakan untuk kelulusan.
4. **Klip `copy_`** sudah diproses semula (62.5/55 fps); kualiti mampatan baik (21–24 Mbps), tiada jurang bingkai.
5. **Punch-in presenter** terhad ±110% kerana sumber 1080p.
6. **Asap pembakaran** dalam klip 1A84 dan longgokan sampah/sisa binaan di sekitar lot kelihatan dalam footage asal. Footage tidak akan diubah, tetapi pemilihan bingkai boleh mengurangkan tumpuan padanya.
7. **Tiada footage** masjid, Petron atau pantai dari aras tanah. Label hanya teks; tiada footage stok atau AI.
8. **IMG_2825** tidak disyorkan (putaran kamera 37°).
9. **Audio presenter:** −15.7 LUFS dengan angin minimum. Hanya pembersihan ringan diperlukan; suara tidak diganti atau dijana.

---

### Fail Fasa 1 (`renders/fasa1/`)

| Fail | Kandungan |
|---|---|
| `LAPORAN-FASA1.md` | Laporan ini |
| `TA-FASA1-PAPAN-CERITA.jpg` | Papan cerita 14 babak |
| `TA-FASA1-MOCKUP-SEMPADAN-PT9324.jpg` | Ujian kebolehlaksanaan sempadan pada footage sebenar |
| `TA-FASA1-INVENTORI-DRONE.jpg` | Helaian kenalan setiap klip |

**Menunggu kelulusan:**

- hook pilihan;
- clean cut;
- pelan overlay;
- grafik sempadan;
- pengesahan perkara #1–#6.

Tiada suntingan atau render dibuat sebelum kelulusan.
