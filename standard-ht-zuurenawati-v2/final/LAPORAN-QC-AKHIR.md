# Laporan QC Akhir — Standard House Tour with Presenter V2
**Mahligai Idaman · Kediaman Pn. Zureenawati · Kok Lanas, Kelantan**

Semua angka di bawah diukur pada **fail MP4 yang diserahkan** (bukan pada pelan), menggunakan ffprobe, ffmpeg ebur128, blackdetect, freezedetect, beza frame demi frame, dan log render frame demi frame.

## 1. Fail akhir

| Fail | Durasi | Saiz |
|---|---|---|
| `MahligaiIdaman_HouseTourV2_PnZureenawati_VersionA_DenganMuzik_1080x1920.mp4` | 2:18.69 (4,161 frame) | 298.6 MB |
| `MahligaiIdaman_HouseTourV2_PnZureenawati_VersionB_TanpaMuzik_1080x1920.mp4` | 2:18.69 (4,161 frame) | 294.7 MB |
| `cover/Cover_9x16_1080x1920.jpg`, `cover/Cover_4x5_tengah_1080x1350.jpg`, `cover/Cover_1x1_dianjak_atas_1080x1080.jpg` | Hook Susunan A, tanpa subtitle | JPEG kualiti 96 |

Kedua-dua versi menggunakan **stream video yang sama** (satu encode, disalin tanpa encode semula), jadi timeline dan visual adalah identik. Durasi bertambah daripada anggaran 2:12.6 kerana:
- outro 4.17 s;
- penghalusan speed ramp (+1.9 s), lihat bahagian 4.

## 2. Tetapan export

| Item | Diminta | Diukur | Status |
|---|---|---|---|
| Format / codec | MP4, H.264 High | MP4, H.264 **High**, level 4.2 | Lulus |
| Resolusi / nisbah | 1080 × 1920, 9:16 | 1080 × 1920, SAR 1:1 | Lulus |
| Frame rate | 30 fps | 30/1 CFR, 4,161 frame | Lulus |
| Ruang warna | BT.709 | primaries / transfer / matrix bt709, julat TV | Lulus |
| Bitrate | 15–20 Mbps | **16.9 Mbps** (2-pass, maks 20 Mbps) | Lulus |
| Audio | AAC 48 kHz | AAC LC 48 kHz stereo, 256 kbps | Lulus |
| Fast start | Ya | moov di hadapan fail | Lulus |

## 3. Audio

| Item | Version A (M2 + SFX) | Version B (dialog sahaja) |
|---|---|---|
| Loudness bersepadu | **−14.1 LUFS** | **−14.6 LUFS** |
| True peak | **−1.8 dBTP** | **−2.1 dBTP** |
| Clipping | Tiada | Tiada |

- Version B 0.6 LU di bawah −14 kerana dialog presenter mempunyai puncak tajam. Menaikkan lagi memerlukan compression pada suara asal, jadi dialog dibiarkan natural.
- Muzik: −22 dB di bawah dialog, naik ke −9 dB pada permulaan house tour (0:21.58), dengan drop M2 tepat pada permulaan tour.
- Fade muzik dibuat sepanjang outro (outro asal tiada audio, diukur −91 dB), jadi tiada pertindihan.
- Version B: tiada muzik dan tiada SFX; outro senyap.
- SFX (Version A sahaja, 11 cue):
  - whoosh halus pada 5 ramp utama sahaja (Ruang Tamu, Bilik Tidur Utama, Mini Office, Bilik Tidur 4, Courtyard), kira-kira 7 dB di bawah muzik;
  - pop lembut pada 5 ikon spesifikasi, kira-kira 12 dB di bawah suara;
  - satu bunyi reveal halus ketika kaunter mendarat pada 2,928.
  - Tiada pop pada label ruang, bunyi kartun atau bunyi kucing.
  - Semua SFX disintesis khas, jadi tiada lesen pihak ketiga.

## 4. Visual dan kelancaran

| Semakan | Hasil |
|---|---|
| Black frame (blackdetect, ambang 0.02 s) | **Tiada** |
| Frame tersangkut (freezedetect, ≥ 0.6 s) | **Tiada** |
| Lompatan frame / glitch | Beza frame median 4.6. Lonjakan terbesar (69.8) pada 0:15.70 ialah clean cut drone → presenter yang dirancang. Lonjakan seterusnya (≈ 40) ialah pusingan kamera semasa laluan pantas, dan log mengesahkan masa sumber maju secara normal |
| Masa sumber sentiasa ke hadapan | Ya: 0 langkah ke belakang |
| Perubahan kelajuan maksimum | 0.42× per frame (tiada perubahan mendadak) |
| Kelajuan maksimum | 6.0×, hanya pada laluan panjang ke Bilik Tidur 3, Bilik Tidur Utama, Mini Office dan Bilik Tidur 4 |
| Pergerakan skrin maksimum | **67 px/frame** (sebelum penghalusan: 174 px/frame) |
| Aksi spontan presenter | Ruang Dobi dan Mini Office kekal 1.00×; Bilik Kucing 0.60× selama 5.0 s |
| Drone B-roll | 0:07.73–0:15.70. Frame drone 0–238 digunakan berturutan, tanpa skip atau ulangan, tanpa crop, stretch atau zoom |
| Outro | 2:14.52–2:18.69. Dissolve 0.7 s dari courtyard, kemudian video asal 1080 × 1920 tanpa diubah. Kesemua 100 frame outro digunakan |
| Watermark / debug overlay / garis safe zone | Tiada (HUD dan garis panduan hanya dalam preview) |

**Isu yang ditemui dan dibaiki semasa QC:**
- **Frame hitam pada cut drone.** Frame terakhir (ke-240) dalam fail drone asal adalah hitam sepenuhnya (luma 0). Render pertama memaparkan frame itu selama satu frame (0.03 s) pada 0:15.67. Frame itu kini dikecualikan dan bahagian tersebut telah dirender semula. QC semula: tiada black frame.
- **True peak.** Selepas encode AAC, true peak naik ke −1.3 dBTP. Mix dimaster semula dengan ruang kepala tambahan; kini −1.8 / −2.1 dBTP.
- **Frame terakhir outro.** Mux pertama memotong 4 frame terakhir outro. Mux semula menyimpan kesemua 4,161 frame.

## 5. Kandungan dan ketepatan

| Semakan | Hasil |
|---|---|
| Hook Susunan A | Tidak berubah. Montserrat SemiBold 54 / ExtraBold 82 kuning #FFD54A scaleX 108 % / Bold 55. Sempadan setiap frame x 146–934, y 296–512 (dalam x 140–940) |
| Pembetulan keluasan | Dialog asal "2,829" dikekalkan. Kaunter "KELUASAN SEBENAR RUMAH" mendarat tepat pada **2,928 KPS**, dengan nota "Pembetulan keluasan: 2,928 KPS" |
| Harga | **RM483,120** ("Harga asas bermula") |
| Klien / lokasi | KEDIAMAN PN. ZUREENAWATI · Kok Lanas, Kelantan |
| Label ruang | **20/20.** Nama putih, ukuran kuning, PJS, mask reveal, tanpa KPS per ruang. Setiap label hanya muncul semasa reveal ruangnya |
| Bilik kucing | Ikon kucing Lucide outline + "BILIK KHAS KUCING" (y 300) dan label "BILIK TIDUR 4 / 12’ × 11’" (y 640), tidak bertindih. Tiada cincin, tapak kaki atau goyang kartun |
| Subtitle | S3 Smooth Pop-up: PJS Bold 46 px, scale 94→100 % + blur-in, sentence case, maksimum 2 baris, tiada panel. Loghat "hok" dan "bela kucing" dikekalkan. 10 baris, disegerakkan dengan masa perkataan audio asal |
| Ending | Courtyard dan lambaian → label Courtyard → "Banglo Setingkat · 2,928 KPS / Kok Lanas, Kelantan" + "Harga asas bermula RM483,120" (overlay gelap 18 %) → outro. Wordmark teks dibuang |
| Safe zone | Pemeriksa susun atur: tiada pelanggaran dalam ketiga-tiga bahagian render. Hook x 140–940; elemen x 90–990, y 288–1536; subtitle x 180–900, bawah ≤ y 1395 |
| Colour grade | Natural Architectural (sama seperti preview yang diluluskan); outro tidak digrade |
| AI voice / suara tiruan | Tiada |

## 6. Fail sokongan
- `TIMELINE-AKHIR.md`: susunan 43 segmen, masa label, grafik, subtitle dan cue SFX.
- `KREDIT-MUZIK-DAN-LESEN.txt`: kredit "Chill Wave" (CC BY 4.0) untuk kapsyen.
- `../tools/final/`: enjin render yang digunakan.
