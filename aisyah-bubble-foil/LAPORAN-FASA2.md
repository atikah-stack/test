# AISYAH – ALUMINIUM BUBBLE FOIL · Laporan Fasa 2 (Creative Editing Exploration)

**Status:** pratonton untuk kelulusan. Ini **bukan render akhir**. Tiada muzik atau SFX.
**Master:** `renders/aisyah-clean-cut-preview.mp4`, iaitu clean cut 57.44 s yang diluluskan. Fail ini tidak diubah: komposisi hanya menyalinnya ke `assets/video/master.mp4` (read-only). Susunan dan kandungan dialog kekal sama, dan audio ialah trek dialog master sahaja.

---

## 1. Analisis aset tambahan (Drive)

Folder Drive mengandungi 5 fail. Satu daripadanya, `raw projek aisyah alumunium bubblefoil.mov`, ialah raw asal: SHA-256 sama dengan fail Fasa 1, jadi tidak digunakan semula. Empat klip lain ialah B-roll baharu. Semua dirakam dengan iPhone 16 Pro Max pada 10/09/2026 ~10:34 (+08).

Spesifikasi bersama keempat-empat klip: H.264 High, 3840×2160 dengan rotate −90 (iaitu potret 2160×3840), 25 fps, ~23 Mbps, AAC.

| Fail | Tempoh | Kandungan (disemak bingkai demi bingkai) | Pencahayaan | Kestabilan | Ketajaman* | Segmen terbaik |
|---|---|---|---|---|---|---|
| IMG_6991 | 8.32 s | Close-up permukaan bawah foil (tekstur bubble jelas) dan purlin keluli | Paling cerah (Y 116) | Drift perlahan, tiada gegar | **345** (paling tajam) | 0.4–4.3 s |
| IMG_6992 | 9.56 s | Wide mendongak: genting merah di atas, foil, kekuda keluli. Tangki air kelihatan pada 0–1.6 s | Y 94 | Pan perlahan dan konsisten | 71 | 1.0–7.0 s (tangki dielak) |
| IMG_6993 | 4.56 s | Foil di antara kekuda, sudut bawah | Y 89 | Hampir statik | 185 | 0.3–3.3 s |
| IMG_6994 | 7.28 s | Foil dan purlin, sudut condong (close) | Y 89 | Perlahan | 68 | Simpanan (tidak dipakai) |

\*Varians Laplacian pada 1080p. Sebagai rujukan, penyampai dalam raw = 164.

**Pemprosesan:** semua salinan kerja di-scale ke 1080×1920 (lanczos) pada 25 fps. Warnanya dipadankan dengan master: master lebih tepu (SAT 11.7) berbanding iPhone (SAT 4–6), jadi saturation dinaikkan 1.55–1.9× dan gamma/kecerahan dilaraskan ke Y ~86–91. Tiada grading berat. Fail asal di `assets/src/ov/` kekal read-only.

**Kesimpulan aset:** footage tambahan cukup untuk menutup semua jump cut dan menunjukkan struktur sebenar. Namun tiada satu pun yang menunjukkan matahari, bahagian luar bumbung, proses pemasangan atau gulungan produk. Oleh itu penerangan pantulan haba dibuat sebagai **ilustrasi teknikal yang dilabel jelas**, bukan stok atau AI.

## 2. Asset Selection Report (arah A, disyorkan)

| Fail | Sumber IN–OUT | Output IN–OUT | Kandungan | Dialog berkaitan | Jenis overlay | Animasi | Justifikasi |
|---|---|---|---|---|---|---|---|
| master (hook) + cutout `hook_fg.webm` | 0.00–5.24 | 0.00–5.24 | Penyampai (subjek dipotong dengan `hyperframes remove-background`, 133 bingkai) | "dinding… bata merah… melalui atap" | Text Behind Subject "RUMAH PANAS?" + kad kaca | Digital push-in 1.00→1.06, teks naik berperingkat, cip pada 3.30 s | Hook visual tanpa mengubah dialog; subjek kekal di hadapan teks |
| master (raw) | 5.24–6.72 | 5.24–6.72 | Close-up foil + tangan | "Haa ni, tengok ni, gapo dio ni?" | Metallic light sweep | Push-in 1.00→1.07 | Menonjolkan produk sebenar |
| IMG_6991 | 0.40–4.28 | 6.72–10.60 | Tekstur bubble foil (paling tajam) | "Aluminium Bubble Foil, tuan-puan." | Full-screen B-roll + tajuk produk logam | Topeng diagonal masuk/keluar, sweep kilauan | **Tutup swing kamera kabur** dalam raw (pembetulan kesinambungan) |
| master | 11.37–17.10 | sama | Penyampai | "Hok mano-mano nak bina rumah… belum terlambat eh." | Glassmorphism card | Masuk 11.40, baris 2 pada 14.00 | Mengukuhkan mesej tanpa sari kata penuh |
| master | 17.30–19.60 | sama | Penyampai | "Tips bina rumah hok tak nak rasa panas." | Kinetic typography | Perkataan stagger 0.17 s, flip-X | Tajuk segmen |
| IMG_6992 | 1.00–7.00 | 19.60–25.60 | Genting, foil, kekuda | "Atap ni pun… panas jugak rumah. Boleh letak hok ni, aa kalau ada bajet," | Full-screen B-roll + **label AR tersurih** (ATAP GENTING / KEKUDA KELULI / ALUMINIUM BUBBLE FOIL) | Pin berdenyut, garis pemimpin, label disurih per 2 bingkai (phase correlation) | **Tutup jump cut 19.88**; label dimunculkan ikut sebutan |
| master | 26.10–29.45 | sama | Penyampai | "boleh pasang lah ke seluruh area…" | Cip kaca "IKUT BAJET" | Fade/slide | Ringkasan kata-kata beliau |
| master (PiP) + ilustrasi | 29.55–39.70 | 29.55–39.70 | Keratan rentas 2.5D atap | "panas daripada luar tu, dio boleh pantul ke balik. Sedikit sebanyak boleh kurangkan panas dale rumah tuan-puan, melalui…" | **ILUSTRASI TEKNIKAL** + PiP penyampai + kad langkah 01/02/03 | Topeng bulat masuk, lukisan garis, zum ke lapisan foil, anak panah haba dan pantulan disegerakkan dengan kata "pantul" (33.25 s) | Hero pendidikan; jelas berbeza daripada footage sebenar |
| IMG_6993 | 0.30–3.30 | 39.70–42.70 | Foil di antara kekuda | "…bumbung. Pasang sekali dah, time buat rumah," | Full-screen B-roll + Smart Reminder card | Slow push 1.03→1.10, kad masuk pada 40.60 | **Satu B-roll berterusan menutup 39.96 + 40.60 + 41.72** |
| master | 46.00–49.70 | sama | Penyampai | "Ni tips deh. Sapo nak buat rumah, jangan tinggal pasal benda ni." | Kad semak (✓) | Baris ke-2 pada 48.36 | Ringkasan tips |
| master (demo raw) | 51.35–57.30 | sama | Foil terpasang sebenar | "Haa ni, comel, komplit. Kita pasang sebelum pasang atap deh." | Label AR tersurih + cip "Dipasang SEBELUM ATAP" | Disurih pada kamera bergerak | Bukti visual sebenar di penutup |

## 3. Asset Requirement (footage yang tiada; disyorkan jika boleh dirakam)

| Keutamaan | Jenis | Subjek | Sudut | Tempoh | Tujuan | Output (s) |
|---|---|---|---|---|---|---|
| Tinggi | Exterior | Bumbung genting di bawah matahari tengah hari | Dari bawah/luar, mendongak; langit kelihatan | 4–6 s | Gantikan atau mendahului ilustrasi "panas daripada luar" | 29.6–31.2 |
| Tinggi | Proses | Pekerja memasang foil pada kekuda sebelum genting | Medium, stabil | 4–6 s | Sokong "pasang sebelum pasang atap" | 54.4–57.2 / 40.6–42.6 |
| Sederhana | Produk | Gulungan Aluminium Bubble Foil, close-up lapisan (foil + bubble) | Macro, cahaya sisi | 3–4 s | Tajuk produk / product cutout | 6.7–10.6 |
| Rendah | Interior | Siling rumah siap / ruang dalam | Wide | 3 s | Hasil "dale rumah tuan-puan" | 37.5–39.7 |

Tiada stok atau AI digunakan sementara menunggu footage ini.

## 4. Tiga arah kreatif

| | **A · Smart Site HUD (disyorkan)** | **B · Bold Kinetic Educational** | **C · Blueprint Engineering** |
|---|---|---|---|
| Rasa | Premium, teknikal, AR di tapak bina | Tenaga tinggi, gaya TikTok pendidikan | Kejuruteraan, analitik |
| Warna | Putih / emas #FFC83D / hitam kaca + haba oren #FF6A2B, sian #5FE1FF untuk pin | Kuning #FFC83D padat, hitam, krim | Biru tua #0B2A4A, garis sian #7FD3FF, emas |
| Tipografi | Montserrat Black (tajuk), Inter SemiBold/Bold (label) | Montserrat Black sahaja, kotak kuning berbayang keras | DejaVu Sans Mono Bold |
| Hook | Text Behind Subject "RUMAH / PANAS?" + push-in | Headline Wall: 9 baris teks bergerak di belakang subjek | Teks garis luar + grid blueprint + garis dimensi |
| Hero | Keratan 2.5D berwarna, latar kaca gelap | Infografik rata atas krim | Lukisan garis blueprint |
| Risiko | Rendah | Boleh terasa "sibuk" untuk jenama binaan | Kurang mesra, teks mono lebih sukar dibaca |

**Cadangan: A.** Footage sebenar kekal dominan (anggaran ~50% visualisasi smart construction: label AR dan keratan; ~30% suntingan retensi: hook, kinetic, kad; ~20% pengalaman AR: label tersurih). Ilustrasi teknikal dibezakan dengan jelas (latar gelap + tag "ILUSTRASI TEKNIKAL"). Warnanya sepadan dengan jenama Mahligai (putih/emas/hitam) yang diluluskan pada projek terdahulu. Saiz grafik sederhana dan tidak menutup wajah penyampai.

## 5. Spesifikasi tipografi dan animasi (A)

- **Hook:** Montserrat 900, 236 px, `letter-spacing −4 px`; baris 1 putih, baris 2 emas; y 560 / 770; di belakang cutout subjek. Masuk y+60→0, 0.45 s `power3.out`, stagger 0.22 s.
- **Kad kaca:** Inter 600 44 px + Montserrat 900 untuk kata kunci emas; latar `rgba(14,20,30,.42)` dengan backdrop blur 14 px, sempadan putih 38%, radius 18–26 px.
- **Tajuk produk:** Montserrat 900, 112/124 px; "ALUMINIUM" isian gradien logam, "BUBBLE FOIL" emas; sweep cahaya skew −16°.
- **Kinetic tips:** Montserrat 900 84 px; perkataan stagger 0.17 s, `back.out(1.8)`, flip-X −70°→0.
- **Label AR:** pin sian 16 px + gelang berdenyut (1.1 s), garis pemimpin 70 px, cip Inter 700 32 px; disurih setiap 2 bingkai.
- **Hero:** SVG 1080×800 pada y 236–1036. Lapisan: genting → reng → ruang udara → foil (titik bubble) → kekuda → siling → ruang rumah. Haba = anak panah gelombang oren, pantulan = anak panah emas. Masa: matahari 30.75 s, haba 31.05 s, zum ×1.75 pada 32.10 s, pantulan 33.30 s, sisa haba nipis putus-putus 35.10 s, ruang rumah menyejuk 35.90 s, atap berdenyut pada "melalui" 38.80 s.
- **Peralihan:** topeng diagonal (6991), tolak dari bawah (6992), bulatan (hero), sapu sisi (hero keluar, 6993 keluar); semuanya 0.32–0.42 s.
- **Safe zone:** semua teks berada pada y 236–1470. Tiada elemen pada x > 960 untuk y 1000–1650. Hook pada y 560–1000 masih dalam crop cover 1:1 (y 420–1500) dan 4:5.

## 6. Ketepatan teknikal

- Prinsipnya sejajar dengan dialog: foil memantulkan **haba sinaran**, dan sedikit haba masih masuk ("sedikit sebanyak"). Tiada peratus, nilai R, suhu atau dakwaan "menghalang 100%".
- Ruang udara antara genting dan foil ditunjukkan kerana ia memang syarat pantulan sinaran berfungsi.
- Label "KEKUDA KELULI" dan "ATAP GENTING" berdasarkan apa yang kelihatan dalam footage sebenar.

## 7. Pembetulan kesinambungan

| Output (s) | Masalah dalam clean cut | Penyelesaian |
|---|---|---|
| 6.72–~9.5 | Swing kamera kabur dari foil ke penyampai | IMG_6991 bermula pada 6.72 s (sebelum kabur), keluar pada 10.60 s apabila kamera sudah stabil |
| 19.88 | Jump cut (tangan) | IMG_6992 19.60–25.60 |
| 39.96 / 40.60 / 41.72 | 3 jump cut berturut | Satu B-roll berterusan IMG_6993 39.70–42.70 (hero keluar terus ke B-roll, jadi tiada potongan baharu) |

## 8. Fail pratonton (semua render HyperFrames bergerak, 1080×1920 25 fps, audio dialog master)

| Fail | Isi |
|---|---|
| `01-A-smart-site-hud-penuh-pratonton.mp4` | Arah A, panjang penuh 57.44 s |
| `02a/02b/02c-arah-*-hook-dan-hero.mp4` | Perbandingan 3 arah: hook 0–8 s + hero 29.4–40 s (tag nama arah hanya untuk pratonton) |
| `03-storyboard-arah-A.jpg` | Storyboard bingkai sebenar (16 titik masa) |
| `04-animasi-pantulan-haba-A.mp4` | Animasi pantulan haba (29.4–40.0 s) |
| `05-pembetulan-kesinambungan-sebelum-selepas.mp4` | Sebelah-menyebelah: clean cut berbanding arah A pada swing, 19.88 dan 39.96–41.72 |

**QC (A penuh):** 1436 bingkai / 57.44 s (sama dengan master). Audio −14.0 LUFS, puncak −1.9 dBFS, LRA 4.0, sama sampel demi sampel dengan master (lag 0). `hyperframes check`: 0 ralat, kontras 11/11 lulus WCAG AA.

Nota: pratonton hook arah B dirender sebelum IMG_6991 dimajukan ke 6.72 s, jadi swing masih kelihatan di hujungnya. Ini hanya untuk perbandingan gaya.
