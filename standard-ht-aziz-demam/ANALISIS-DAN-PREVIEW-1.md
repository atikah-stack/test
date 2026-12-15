# STANDARD HOUSE TOUR – AZIZ DEMAM · Analisis & Preview 1

Status: **PREVIEW SAHAJA — belum final render.** Tiada muzik, tiada SFX (seperti brief).
Format: 9:16 · 1080×1920 · 30 fps · Montserrat · Ikon Lucide.
Fakta rumah yang digunakan: **2,289 KPS · 5 bilik tidur · 3 bilik air · kontraktor Mahligai Idaman**. Tiada dimensi atau fakta lain direka.

Fail preview: `preview/` · Cover: `preview/cover/` · EDL mentah: `EDL_PREVIEW_1.txt` · Enjin: `tools/`

---

## 1. Analisis aset

| Fail | Isi | Teknikal | Catatan |
|---|---|---|---|
| `copy_4E1415B1-…mov` (UTAMA) | Presenter 0–21.3 s → terus berjalan masuk house tour → Aziz baring "pengsan" di ruang tamu (236–246 s) | HEVC 1080×1920, 25 fps (CFR), 6,180 frame, 247.2 s, AAC 44.1 kHz ~11.7 kbps | **Audio senyap sepenuhnya selepas ~22 s** (bahagian tour tiada bunyi). Bitrate audio sangat rendah → noise reduction ringan sahaja. Gegaran/whip besar sekitar src 120–125 s, 135–140 s, 230–235 s |
| `IMG_1384.mov` | Eksterior depan-kiri 3/4 (anjung + sisi) | 3832×2156, 25 fps, 2.2 s | Landskap → di-crop 9:16 (x=690). Neutral, median luma 143 |
| `IMG_1402.MOV` | Elevasi sisi, pintu sisi dekoratif + tangga | 3840×2160, 25 fps, 6.6 s | Banyak langit, tiang di tepi kiri → crop x=1100 elak tiang. Paling cerah (164) → gain −3.5 % |
| `IMG_1324.mov` | Bilik tidur (3 tingkap, kipas) | 1920×1080 rot −90 → 1080×1920, 60 fps, 1.85 s | Agak flat/gelap berbanding interior utama → gain +11 % |
| `IMG_1327.mov` | Bilik air (jubin beige hangat) — sama bilik air dengan utama ~78–89 s | 60 fps, 3.79 s | Hangat → imbangan sedikit ke biru |

**Exposure/WB:** presenter eksterior B/G 1.037, median luma 153 — hari mendung dikekalkan (tidak dijadikan "cerah"). Grade semula jadi: lengkung lembut, saturasi +4 %, gain per-klip untuk padankan eksterior↔presenter dan interior↔tour.

**Raw footage tidak diubah** — SHA256 disemak sebelum & selepas:

```
IMG_1324  67413398adef1ad103a161033f891e3b0359739a4eb433805db8f50de63944cc
IMG_1327  493fa5848eb5f63776fdab3400354eb7e2f24487de21e87ae80ffb3834468e60
IMG_1384  4a6672b7a8e346394d0dda4cbd682293f93ba654cb71d8f2e3daf0047d64fde2
IMG_1402  c8ccee68ba81118dc2d0c046a79653afdee8b9030fc73c93bcb732aaabf8f696
UTAMA     e87859cf8dfec12b7a40d6f60deb104f027d09f39f72cb9197d15b53671482fc
```

## 2. Transkrip dibetulkan (disemak dengan audio sebenar)

| Src (s) | Ucapan sebenar | Subtitle |
|---|---|---|
| 0.00–2.30 | "Hari ni abe kena *teko(d)* demam, tuan puan." | Hari ni abang kena demam, tuan puan. |
| 2.66–4.24 | "Maklumlah, musim-musim hujan ni *ke*." | Maklumlah, musim-musim hujan ni kan. |
| 4.28–6.34 | "Tapi tak apalah, hari ni abang gagoh ke jua" | Tapi tak apalah, hari ni abang gagahkan jua |
| 6.34–9.05 | "untuk house tour rumah di belakang abang ni." | untuk house tour rumah di belakang abang ni. |
| ~~9.17–10.44~~ | ~~(jeda) "aa… di mana,"~~ | — dibuang |
| 10.46–14.12 | "Keluasan rumah ni, ~~berkeluasan~~ 2,289 kaki persegi." | Keluasan rumah ni, 2,289 kaki persegi. |
| 14.20–15.74 | "Hok bestnya rumah ni, tuan puan." | Hok bestnya rumah ni, tuan puan. |
| 15.76–16.86 | "Dengan keluasan macam ni," | Dengan keluasan macam ni, |
| 16.88–19.36 | "ada 5 bilik tidur, 3 bilik air." | ada 5 bilik tidur, 3 bilik air. |
| 19.48–21.36 | "Jom tengok abang review rumah ni, jom!" | Jom tengok abang review rumah ni, jom! |

**Semakan 00:01 (perkataan selepas "kena"):** CapCut tulis "test ke". Analisis spektrum 1.03–1.51 s: bunyi letupan → vokal → /k/ → vokal pendek → /d/ bersuara. **Tiada tenaga frikatif /s/**, jadi "test" tidak disokong audio. Whisper (16 sampel) dengar "tekod / teko / teka". Kemungkinan perkataan dialek (≈ "teko(d)"). Dalam subtitle kami **tidak tulis** perkataan ini → "Hari ni abang kena demam, tuan puan." Perlu pengesahan anda.

Lain-lain: "Hok" = "yang" (Kelantan), dikekalkan sebagai warna loghat. "ni ke" ditulis "ni kan" (ikut CapCut) — sila sahkan. Aziz sebut "abe" di awal, "abang" kemudian; subtitle seragam "abang".

## 3. EDL (masa output ↔ sumber)

### Presenter (audio sentiasa dari fail UTAMA, 1.0×)

| Output | Audio sumber | Visual | Nota |
|---|---|---|---|
| 0.00–6.70 | UTAMA 0.00–6.70 | Presenter + push-in halus 1.00→1.06 | Hook 0.15–4.10 |
| 6.70–8.30 | UTAMA 6.70–8.30 | **IMG_1384** 0.25–1.85 (zoom 1.00→1.04) | "…house tour rumah di belakang abang ni" (L-cut) |
| 8.30–12.95 | UTAMA 8.30–9.17 ‖ 10.44–11.19 ‖ 11.60–14.63 | **IMG_1402** 0.80–5.45 (zoom 1.00→1.05) | Kaunter KELUASAN RUMAH 2,289 KPS; B-roll ini **menutup kedua-dua potongan audio** (O 9.17 & 9.92) → tiada jump cut |
| 12.95–15.05 | UTAMA 14.63–16.73 | Presenter (penuh, tiada zoom) | "Hok bestnya rumah ni…" |
| 15.05–16.48 | UTAMA 16.73–18.16 | **IMG_1324** 0.30–1.73 | 5 BILIK TIDUR |
| 16.48–18.15 | UTAMA 18.16–19.83 | **IMG_1327** 1.20–2.87 | 3 BILIK AIR (di sebelah 5 BILIK TIDUR) |
| 18.15–19.77 | UTAMA 19.83–21.45 | Presenter | "Jom…jom!" → Aziz pusing & jalan (syot berterusan masuk tour) |

### House tour (fail UTAMA, tiada audio asal)

| Output | Sumber UTAMA | Kelajuan | Bahagian |
|---|---|---|---|
| 19.77–25.72 | 21.45–34.00 | 1.0→2.2× | Laluan ke anjung |
| 25.72–29.06 | 34.00–38.00 | 1.2× | **ANJUNG** |
| 29.06–30.96 | 38.00–41.40 | 2.0× | laluan |
| 30.96–34.29 | 41.40–45.40 | 1.2× | **PINTU UTAMA** |
| 34.29–35.49 | 45.40–47.40 | 2.0× | laluan |
| 35.49–41.32 | 47.40–54.40 | 1.2× | **RUANG TAMU** |
| 41.32–46.16 | 54.40–68.00 | 3.0× | laluan |
| 46.16–51.16 | 68.00–74.00 | 1.2× | **BILIK TIDUR 1** |
| 51.16–53.79 | 74.00–81.00 | 3.0× | laluan |
| 53.79–58.46 | 81.00–86.60 | 1.2× | **BILIK AIR 1** |
| 58.46–63.56 | 86.60–101.00 | 3.0× | laluan |
| 63.56–67.72 | 101.00–106.00 | 1.2× | **BILIK TIDUR 2** |
| 67.72–70.69 | 106.00–114.00 | 3.0× | laluan |
| 70.69–74.86 | 114.00–119.00 | 1.2× | **BILIK AIR 2** |
| 74.86–78.16 | 119.00–128.00 | 3.0× | laluan (whip ~75.8) |
| 78.16–82.32 | 128.00–133.00 | 1.2× | **BILIK TIDUR 3** |
| 82.32–88.42 | 133.00–150.40 | 3.0× | laluan (whip ~83.5, ~85.6) |
| 88.42–92.59 | 150.40–155.40 | 1.2× | **BILIK TIDUR 4** |
| 92.59–95.09 | 155.40–162.00 | 3.0× | laluan |
| 95.09–98.92 | 162.00–166.60 | 1.2× | **BILIK TIDUR 5** |
| 98.92–102.16 | 166.60–175.40 | 3.0× | laluan |
| 102.16–106.49 | 175.40–180.60 | 1.2× | **BILIK AIR 3** |
| 106.49–109.92 | 180.60–190.00 | 3.0× | laluan |
| 109.92–113.76 | 190.00–194.60 | 1.2× | ruang makan/dapur terbuka — *tiada label (tunggu nama)* |
| 113.76–116.21 | 194.60–200.00 | 2.5× | laluan |
| 116.21–121.21 | 200.00–206.00 | 1.2× | **DAPUR** |
| 121.21–125.18 | 206.00–217.00 | 3.0× | laluan |
| 125.18–128.51 | 217.00–221.00 | 1.2× | ruang berjubin (tin cat) — *tiada label (tunggu nama)* |
| 128.51–132.61 | 221.00–232.40 | 3.0× | laluan (whip ~130.4–132.4) |
| 132.61–135.61 | 232.40–236.00 | 1.2× | kaunter dapur kedua — *tiada label (tunggu nama)* |
| 135.61–136.52 | 236.00–237.00 | 1.2→1.0× | laluan |
| 136.52–144.92 | 237.00–245.40 | 1.0× | **PENUTUP: Aziz "pengsan" di lantai ruang tamu** (zoom 1.00→1.06, fade 1 s) |

Semua perubahan kelajuan menggunakan ramp lembut 0.5 s (smoothstep) + motion blur dari frame sebenar (shutter 180°).

## 4. Senarai bahagian dibuang

1. **Src 9.17–10.44 (1.27 s):** jeda + "aa… di mana," — filler/penyambung. Potongan di dalam senyap selepas "ni" → terus ke "Keluasan".
2. **Src 11.19–11.60 (0.41 s):** "berkeluasan" (ulangan). Potongan dalam penutupan /b/ → terus ke "dua ribu…". Diuji 11.62/11.65/11.66 → ada artifak "ada"; 11.60 paling bersih.
3. Tour: bahagian laluan dipercepat (bukan dibuang). Tiada babak bilik dibuang.

**Dikekalkan dengan sengaja:** jeda semula jadi 0.42 s selepas ayat pertama (elak jump cut, kekalkan rentak "demam"); "Jom … jom!" kedua — Aziz pusing & berjalan atas "jom!" ini, syot berterusan masuk tour (kalau dibuang, peralihan jadi kasar). Intro tidak dipendekkan berlebihan.

Hasil sambungan ditranskrip semula oleh Whisper: *"…di belakang abang ni. Keluasan rumah ni, 2289 kaki persegi…"* — kedengaran semula jadi.

## 5. Preview clean cut
`preview/P1_presenter_clean_cut.mp4` (0–20.5 s, dengan hook, kaunter, spesifikasi, subtitle, audio dibersihkan).

## 6–7. B-roll terpilih & rasional

| Fail | Masa digunakan | Kenapa |
|---|---|---|
| IMG_1384 (2.2 s) | 0.25–1.85 → O 6.70–8.30 | Tepat pada "rumah di belakang abang ni" — tunjuk fasad 3/4 + anjung yang sama dengan latar presenter. Klip pendek → sesuai untuk satu frasa |
| IMG_1402 (6.6 s) | 0.80–5.45 → O 8.30–12.95 | Klip panjang & stabil, langit/dinding putih di atas memberi ruang bersih untuk kaunter 2,289 KPS. Ia menutup **dua** potongan audio sekaligus (J/L-cut) |
| IMG_1324 (1.85 s) | 0.30–1.73 → O 15.05–16.48 | Tepat pada "5 bilik tidur" — bilik terang 3 tingkap |
| IMG_1327 (3.79 s) | 1.20–2.87 → O 16.48–18.15 | Tepat pada "3 bilik air" |

**Individu vs gabungan:** dipilih **gabungan berperingkat** — B-roll bilik tidur & bilik air dipotong individu (setiap satu tepat pada sebutan), manakala grafik spesifikasi muncul "5 BILIK TIDUR" dahulu di tengah, kemudian bergeser ke kiri apabila "3 BILIK AIR" masuk → kedua-dua fakta kelihatan bersama pada akhir (lebih mudah diingat, satu pandangan).

## 8. Hook — `P2_hook_DEMAM_PUN_GAGAH.mp4` / `P2b_hook_zon_selamat.mp4`
- "DEMAM PUN GAGAH" (putih) / "NAK HOUSE TOUR!" (kuning), Montserrat Black, 2 baris, tengah, di atas kepala (atas gable rumah), shadow halus, tiada kotak, tiada stretch.
- **Animasi dipilih:** *mask rise + blur reveal* lembut (baris 2 lewat 0.22 s) + push-in digital halus pada presenter. Alasan: langit/gable mendung yang bersih di atas kepala sesuai untuk teks terus; teks-di-belakang-subjek tidak sesuai kerana kepala Aziz tidak bertindih kawasan teks dan latar bergerak sedikit (akan nampak gimik).
- Tempoh 0.15–4.10 s (habis sebelum "Tapi tak apalah").

## 9. Grafik spesifikasi — `P3_spesifikasi_keluasan_bilik.mp4` / `P3b_…zon_selamat.mp4`
- **KELUASAN RUMAH** + ikon Lucide *ruler* → kaunter 0 → 2,289 **KPS** disegerakkan dengan sebutan "dua ribu dua ratus lapan puluh sembilan" (mula ~O 9.96, tamat ~O 11.40), garis kuning di bawah.
- **5 BILIK TIDUR** (ikon *bed-double*) → **3 BILIK AIR** (ikon *bath*) mengikut sebutan.

## 10. Preview tour — `P4_house_tour_preview.mp4`
Output 19.0–144.9 s (tanpa audio — audio asal memang senyap). Termasuk label ruang, ramp kelajuan dan penutup "pengsan".

## 11. Overlay dicadangkan (belum dimasukkan — perlukan keputusan anda)
1. **Label 3 ruang tanpa nama** (O 109.9, 125.2, 132.6): cadangan "RUANG MAKAN", "RUANG BASAH / DOBI", "DAPUR KERING / DAPUR BASAH" — **hanya jika anda sahkan**.
2. **Teks penutup callback humor** pada Aziz "pengsan" (O ~138–144): contoh "Demam tadi tu… betul-betul gagah 😅" atau "Misi house tour: SELESAI." — pilih satu atau tiada.
3. **Buang frame whip/blur** (O ~75.8, 83.5, 85.6, 130.4–132.4): boleh potong-atas-gerakan (jimat ~1–2 s). Pada 3× ia tidak ketara; pilihan anda.
4. Tracking seni bina/callout dimensi: **tidak digunakan** (tiada data dimensi; elak fakta rekaan).

## 12. Zon selamat & cover
- Semua teks dalam x 120–960 / y 288–1536 (TikTok/IG/FB UI); subtitle bawah y 1400, maks 2 baris; lint: **0 amaran**. Rujuk `P2b`, `P3b`, `P5_label_ruang_zon_selamat.mp4` (garis panduan cyan/hijau/merah jambu).
- Cover (frame O 4.3 — Aziz senyum, hook penuh, tanpa subtitle): `cover/COVER_9x16_1080x1920.jpg`, `COVER_4x5_1080x1350.jpg`, `COVER_3x4_1080x1440.jpg`, `COVER_1x1_1080x1080.jpg` — hook & muka kekal dalam semua crop.

## 13. QC tipografi
| Elemen | Font | Saiz | Kedudukan |
|---|---|---|---|
| Hook baris 1 | Montserrat Black 900 | 72 px (auto-fit) | x 147–933, y 300–373 |
| Hook baris 2 | Montserrat Black 900 | 79 px | x 148–932, y 381–462 |
| Kaunter keluasan | ExtraBold 800 (label SemiBold 600, 34 px) | 118 px + "KPS" 52 px | y 360 |
| Spesifikasi | nilai ExtraBold 800, label Bold 700 | nilai 92 px, label 38 px, ikon 76 px | y 400 |
| Label ruang | Montserrat **Bold 700** ⚠️, jarak huruf 0.10em | 58 px | y 640 |
| Subtitle | Montserrat SemiBold 600, putih, sentence case | 46 px, maks 2 baris, tiada kotak | bawah y 1400 |

⚠️ **Penyimpangan kecil:** brief minta label Medium/SemiBold; preview guna Bold 700 supaya jelas atas dinding putih terang. Boleh tukar ke SemiBold 600 dalam final jika anda mahu.

Perkataan bersempang (cth. "musim-musim") tidak dipecah baris. Tiada stretch. Inter tidak diperlukan.

## 14. QC audio
- Rantai: high-pass 80 Hz → noise reduction ringan (afftdn 10 dB) → EQ kejelasan +2 dB @3.2 kHz, −1.5 dB @250 Hz → kompresor lembut → normalisasi.
- **−14.0 LUFS · LRA 2.7 LU · puncak −1.5 dBFS** (P1).
- Sambungan audio: crossfade 12 ms; lompatan sampel maks 0.0012 / 0.0335 vs 0.215 (persentil 99.99 ucapan) → **tiada klik**.
- Hujung "jom!" tidak terpotong (ditambah 0.35 s room tone + fade).
- Suara asal 1.0×, tiada AI voice, tiada muzik/SFX.

## 15. Anggaran tempoh
**≈ 2:25 (144.9 s)** — presenter 19.8 s · tour ~116.7 s · penutup 8.4 s.
Pilihan pendekkan: buang frame whip (−1–2 s); laluan 3.5× (−~6 s); BILIK TIDUR 4/5 hold 1.4× (−~3 s); penutup 6 s (−2.4 s) → boleh capai ~2:10.
