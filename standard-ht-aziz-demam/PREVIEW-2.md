# STANDARD HOUSE TOUR – AZIZ DEMAM · Preview 2

Status: **PREVIEW SAHAJA — belum final render.** Tiada muzik, tiada SFX.

**Tidak diubah:** footage asal, clean cut presenter, audio presenter, colour grading, B-roll dan subtitle.

Semua fail ada dalam `preview2/`. Preview 1 kekal dalam `preview/`.

---

## Fail Preview 2

| Fail | Isi |
|---|---|
| `PREVIEW_2_LENGKAP_AZIZ_DEMAM.mp4` | **Video penuh Preview 2** (2:26.8, 1080×1920, 30 fps, dengan audio presenter) |
| `P2_hook_DEMAM_PON_GAGAH.mp4` · `P2b_hook_zon_selamat.mp4` | Hook baharu |
| `P3_spesifikasi_individu.mp4` · `P3b_spesifikasi_zon_selamat.mp4` | Kaunter 2,289 KPS + spesifikasi individu |
| `P4_ramp_banding_A_075s.mp4` · `…B_083s_085s.mp4` · `…C_130s_132s.mp4` | Perbandingan ramp: Preview 1 (kiri) dan Preview 2 (kanan) |
| `P5b_ruang_stor_zon_selamat.mp4` | Label RUANG STOR + momen Aziz lap hidung |
| `P6_penutup_MISI_SELESAI.mp4` · `P6b_penutup_zon_selamat.mp4` | Penutup komedi |
| `cover/` | Cover 9:16 · 4:5 · 3:4 · 1:1 (frame 1.10 s) |
| `cover/alternatif_senyum_4.3s/` | Cover alternatif (Aziz senyum) |
| `ruang_belum_disahkan/` | Screenshot dan klip 1.0× bagi 2 ruang yang belum dinamakan |

## 1. Hook

| Baris | Teks | Font | Saiz | Warna |
|---|---|---|---|---|
| 1 (sekunder) | DEMAM PON GAGAH | Montserrat Medium 500 | 48 px | Putih |
| 2 (dominan) | NAK HOUSE TOUR! | Montserrat Black 900 | **84 px**, auto-fit daripada sasaran 86 px supaya muat zon selamat | Kuning asal #FFD54A |

- **Jarak baris:** jarak visual antara baris ialah **10 px**, diukur pada piksel huruf.
- **Kedudukan dan susun atur:** teks berada di tengah. Pusat blok kekal pada y ≈ 381, sama seperti Preview 1, iaitu di atas gable dan kepala Aziz. Piksel huruf berada dalam x 128–954, di dalam zon selamat x 120–960.
- **Tiada regangan atau mampatan.** Saiz fon dikecilkan secara automatik sahaja.
- **Kekal sama:** animasi (mask rise + blur reveal, baris 2 lewat 0.22 s), masa (0.15–4.10 s) dan bayang halus.

## 2. Spesifikasi
- **Kaunter 2,289 KPS:** kekal tanpa perubahan.
- **5 BILIK TIDUR** (ikon bed-double):
  - muncul ketika Aziz sebut "5" (15.47 s) atas B-roll bilik tidur;
  - **hilang sebelum potongan** ke bilik air (fade 0.2 s, tamat 16.46 s).
- **3 BILIK AIR** (ikon bath): muncul ketika Aziz sebut "3" (16.53 s) atas B-roll bilik air, sehingga kembali kepada Aziz (18.11 s).
- **Susun atur:** kedudukan, saiz ikon (76 px), saiz nombor (92 px) dan label (38 px) sama untuk kedua-dua grafik, di tengah. Tiada anjakan ke kiri. Latar telus.

## 3. Presenter dan subtitle
- **Clean cut:** tidak berubah. Tiada potongan audio baharu. Suara asal dan loghat Kelantan dikekalkan.
- **Subtitle disahkan:**
  - "Hari ni abang kena demam, tuan puan."
  - "Maklumlah, musim-musim hujan ni kan."
- **Transkripsi yang masih belum pasti:** tiada. Perkataan dialek selepas "kena" sengaja tidak ditulis, seperti yang dipersetujui.

## 4. Ramp kelajuan (semakan whip)

| Titik Preview 1 | Penilaian | Tindakan Preview 2 |
|---|---|---|
| 75.8 s | Pusingan kamera laju dari bilik air ke pintu. Pada 3× frame melompat jauh, jadi terasa tersentak | Ramp adaptif: laju turun dengan lembut ke **2.0×** semasa whip. Segmen 3.30 → 4.18 s |
| 83.5 s · 85.6 s | Kamera berpusing melepasi dinding putih dan pintu | Ramp adaptif 2.0–3.0×. Segmen 6.10 → 6.83 s |
| 130.4–132.4 s | Whip paling kasar: dinding putih, tingkap dan pintu kayu | Ramp adaptif ke 2.0×. Segmen 4.10 → 6.48 s (termasuk momen lap hidung, lihat bawah) |

- **Cara laju dikira:** laju mengikut perubahan sebenar antara frame dalam footage asal.
  - Berjalan biasa kekal 3.0×.
  - Whip menurun ke 2.0×.
  - Had pecutan sama dengan ramp standard (1.2→3.0× dalam 0.5 s), jadi tiada perubahan laju mendadak.
- **Kekal sama:**
  - Maksimum 3.0×.
  - Showcase bilik 1.2×.
  - **Tiada frame dibuang.** Motion blur kekal minimum, iaitu campuran 2 frame sebenar pada 3× dan tiada blur pada 2×.
  - Tiada stabilisasi.
- **Segmen lain:** kekal seperti Preview 1 kerana sudah licin.
- **Momen lap hidung (cadangan baharu):** pada output **130.1–133.2 s**, selepas label RUANG STOR, Aziz lap hidung dengan tisu. Dalam Preview 1, momen ini berlalu pada 3× dan tidak kelihatan. Dalam Preview 2 ia dimainkan pada 1.2× kerana ia menyambung humor "demam" (+~1.8 s). Boleh dikembalikan ke 3× jika tidak mahu.

## 5. Label ruang
- **Jarak huruf:** dikurangkan daripada 0.10em kepada **0.06em**.
- **RUANG STOR:** ditambah pada 126.95–130.08 s (sumber 217–221 s).
- **Dua ruang masih tanpa label** (lihat `ruang_belum_disahkan/`):
  - **Ruang A**, kini pada **1:51.5–1:55.4**: ruang terbuka besar dengan kaunter dan sinki di belakang, tingkap dan pintu gelangsar. Sumber 190–194.6 s; klip 186–196.5 s.
  - **Ruang B**, kini pada **2:16.6–2:19.6**: ruang kecil dengan kaunter L, sinki, kipas ekzos dan pintu belakang hitam. Sumber 232.4–236 s; klip 228.5–237 s.

## 6. Penutup komedi
- **Footage:** footage asal Aziz terbaring di lantai ruang tamu.
  - Dipendekkan daripada 8.4 s kepada **5.7 s** (sumber 238.6–244.3 s).
  - Bermula pada kali pertama Aziz jelas kelihatan melalui pintu, dan tamat sebelum kamera melintasinya.
  - Zoom dikurangkan kepada 1.00→1.03.
- **Teks:**
  - **MISI HOUSE TOUR**: Montserrat Medium 500, 54 px, putih.
  - **SELESAI! 😅**: Montserrat Black 900, 100 px, kuning. Emoji daripada Noto Color Emoji.
  - Jarak baris 12 px, di tengah, dalam zon selamat (x 230–850, y 478–630).
- **Masa dan animasi:**
  - Penonton melihat Aziz terbaring dahulu selama ~1.4 s.
  - Kemudian teks muncul dengan pop-up lembut: skala 70%→100% dengan sedikit overshoot. Baris 2 lewat 0.28 s dan emoji bergoyang sekali.
  - Teks pudar bersama gambar (fade 1 s).

## 7. Audio
- Tiada muzik dan tiada SFX.
- Pemprosesan presenter sama seperti Preview 1.
- Video penuh: **−14.0 LUFS · LRA 2.9 LU · puncak −1.5 dBFS**.

## 8. QC

**Hook berakhir 4.10 s vs cover frame 4.30 s.** Ini disahkan sebagai tidak konsisten.
- Dalam video, hook kelihatan penuh antara 0.97–3.65 s dan pudar habis pada 4.10 s. Frame 4.30 s dalam video **tiada hook**.
- Cover Preview 1 ialah gambar komposit, bukan frame sebenar video. Ini menjadi masalah di TikTok, kerana cover dipilih daripada frame video.
- **Pembetulan:** cover utama kini menggunakan **frame 1.10 s**, iaitu frame sebenar dengan hook penuh, jadi konsisten dengan video.
- Versi senyum (4.30 s) disimpan sebagai **cover alternatif**. Ia hanya untuk platform yang membenarkan muat naik gambar cover (IG/FB).

**Zon selamat:**
- Semua teks berada dalam x 120–960 / y 288–1536.
- Subtitle maksimum 2 baris, bawah y 1400.
- Lint: 0 amaran.
- Disemak pada P2b, P3b, P5b dan P6b.

**Cover:** hook dan muka Aziz kekal dalam crop 9:16, 4:5, 3:4 dan 1:1.

## 9. Tempoh
**2:26.8 (146.8 s)**, berbanding Preview 1 2:24.9.

| Perubahan | Kesan pada tempoh |
|---|---|
| Ramp adaptif, termasuk momen lap hidung | +4.0 s |
| Penutup dipendekkan | −2.7 s |
| Laluan ke penutup | +0.6 s |

**EDL penuh:** `EDL_PREVIEW_2.txt`. Bahagian presenter (0–19.77 s) sama seperti Preview 1.
