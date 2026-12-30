# MAHLIGAI IDAMAN — Cinematic Drone Showcase · Laporan Pratonton

**Konsep:** Sindiran + Pendedahan Tak Dijangka + Custom Velocity Editing + Seni Bina Sinematik.

**Pratonton:** `renders/MI-DRONE-PRATONTON-720x1280-25fps.mp4` (H.264, 720×1280, 25 fps, AAC 320k). Ia mengandungi semua tipografi, lengkung kelajuan, peralihan, gred warna, muzik dan SFX. Video tidak di-commit.

**Status:** menunggu kelulusan sebelum render akhir 1080×1920.

---

## 1. Analisis sumber

Keenam-enam klip asal dimuat turun dari folder Drive ke `assets/src/` tanpa diubah.

Spesifikasi bersama:
- HEVC 1080×1920, **25 fps**, SDR BT.709.
- Trek audio kosong (±2 kbps, senyap).
- **Output dibuat pada 25 fps** mengikut sumber. Tiada gerak perlahan di bawah 1.0x, kerana sumber 25 fps tidak menyokongnya.

| Klip | Tempoh | Pergerakan | Peranan | Catatan |
|---|---|---|---|---|
| C6A86F1B | 7.12 s | Hampiran rendah dari depan ke porch | Pembukaan (*misdirection*): dari depan rumah nampak kecil dan panjangnya tersembunyi | Stabil |
| 84DCBF4A | 5.44 s | Naik sambil orbit dari depan ke sisi | "Kejap." dan pecutan | Stabil. Sayap sisi mula kelihatan, sesuai untuk saspens |
| 02CAB7C5 | 4.44 s | Atas-bawah, turun perlahan sambil berputar | **Pendedahan utama**: bentuk bumbung panjang | Stabil |
| 88972FAB | 9.08 s | Hampiran pepenjuru ke fasad panjang | Syot wira | Ada kereta diletakkan di laman (objek sebenar, tidak dibuang) |
| EB095D05 | 12.24 s | Sisi ke fasad, porch dan pintu utama | Butiran seni bina | Penamat yang kuat pada porch dan pintu ukiran |
| C8669698 | 14.72 s | Hampiran jauh ke dekat | **Diterbalikkan** untuk tarik-keluar penutup | Disemak dengan analisis gerakan sisa: semua kenderaan diletakkan diam, tiada orang bergerak, jadi pembalikan kelihatan semula jadi (dron terbang ke belakang) |

## 2. Garis masa, klip dan lengkung kelajuan sebenar

Lengkung kelajuan disambung dengan Bezier ease-in/out (smoothstep) antara kunci, lalu lebihan di atas 1.0x diskalakan supaya penggunaan bingkai sumber tepat. Pengiraan ada dalam `data/timeline.py`.

| Output | Babak | Klip · sumber digunakan | Kunci kelajuan sebenar (masa output = kelajuan) |
|---|---|---|---|
| 0.00–5.00 | 01 SINDIRAN | C6A86F1B · 0.00 → 5.75 s | 0.00=1.00x · 2.75=**1.30x** · 5.00=1.00x |
| 5.00–7.00 | 02 KEJAP | 84DCBF4A · 0.00 → 2.00 s | 1.00x malar + punch-in digital 1.08x (lajakan) |
| 7.00–9.00 | 03 COMEBACK | 84DCBF4A · 2.00 → 5.36 s | 7.00=1.00x · 7.48=1.12x · 8.36=1.91x · 9.00=**2.82x** |
| 9.00–13.00 | 04 PENDEDAHAN | 02CAB7C5 · 0.06 → 4.36 s | 9.00=**1.68x** · 9.88=1.00x · 13.00=1.00x |
| 13.00–19.50 | 05a WIRA | 88972FAB · 0.04 → 9.04 s | 13.00=**3.26x** · 13.78=1.75x · 14.69=1.00x · 18.20=1.00x · 19.50=2.51x |
| 19.50–26.00 | 05b FLY-BY | EB095D05 · 1.60 → 12.18 s | 19.50=**3.56x** · 20.54=1.00x · 22.10=1.00x · 23.53=2.92x · 24.96=1.00x · 26.00=1.00x |
| 26.00–30.00 | 06 PENUTUP | C8669698 **terbalik** · 14.68 → 1.48 s | 26.00=1.00x · 26.48=2.00x · 27.20=3.99x · 27.92=**5.98x** · 28.96=2.99x · 30.00=1.00x |

Pelarasan daripada nilai cadangan brief:
- **84DCBF4A:** puncak 2.82x, bukan 4.0x. Klip hanya 5.44 s, dan 2 s pertama dipakai pada 1.0x untuk "Kejap.". Kesan "laju" ke pendedahan dikuatkan dengan kabur zum jejari.
- **Syot wira 88972FAB:** puncak 3.26x dan bukan 4.0x, supaya tidak melebihi 9.08 s sumber.

Peruntukan masa tontonan:
- Masa pada 1.0x: wira ±3.5 s, fly-by ±1.6 s di fasad dan ±1.0 s di porch, pendedahan ±3.1 s.
- Ini memberi cukup masa untuk menghayati rumah.

**Kabur gerakan:** purata bingkai sumber sebenar yang dilangkau (pengatup 180°, maksimum 7 bingkai). Tiada *optical flow* dan tiada bingkai rekaan.

## 3. Peralihan (semua pada ketukan 120 BPM)

| Masa | Peralihan |
|---|---|
| 5.00 | Potongan keras + punch-in "Kejap." serentak dengan henti piring hitam |
| 8.72–9.36 | **Peralihan terkuat:** pecutan 2.8x → kabur zum jejari dan tolak masuk → pendedahan atas-bawah bermula pada 1.22x, kemudian mendap ke 1.0x, dengan denyut dedahan halus pada hentaman bass (bukan kilat) |
| 13.00 | Speed-ramp: kabur arah keluar (atas-bawah) → masuk 3.26x (wira) |
| 19.50 | Padanan momentum: 2.5x keluar → 3.56x masuk dengan kabur arah |
| 26.00 | Potongan padanan keras: porch dekat → fasad dekat (C8669698 terbalik) → tarik-keluar |

## 4. Tipografi

| Teks | Masa | Gaya |
|---|---|---|
| "Ingatkan besar sangat / rumah dia…" | 0.30–4.90 | Kad komen media sosial: Poppins SemiBold, putih, kad lutsinar dengan ikon komen (Lucide), pop halus. Tiada nama pengguna rekaan |
| "Kejap." | 5.06–6.95 | Montserrat Black 150 px, tengah, punch-in |
| "DRONE BELUM / NAIK LAGI." | 7.00–8.86 | Baris 1 Montserrat ExtraBold putih. Baris 2 Montserrat Black **#FFC83D, 21% lebih besar**. Masuk pada ketukan 7.0 dan 7.5 dengan lajakan skala, keluar sebelum 9.0 |
| (tiada teks) | 9.00–26.90 | Seni bina yang bercakap |
| "Jangan nilai rumah / dari **depan.**" | 26.90– | Montserrat ExtraBold |
| "Mahligai Idaman" | 27.60– | Poppins SemiBold berjarak, dengan garis emas. **Logo tidak dibekalkan, jadi jenama dalam bentuk teks sahaja (tiada logo direka)** |

Semua teks diukur pada dakwat sebenar: margin mendatar ≥10% (x 106–974), y 220–1500, dan **0 pelanggaran** sepanjang 750 bingkai.

## 5. Gred warna: Bright Natural Cinematic, per klip

Gred dibuat dengan LUT nada per klip (`data/grade.py`):
- Angkat tona tengah dan bayang porch.
- Bahu sorotan lembut, untuk mengekalkan tekstur awan.
- Kontras S sederhana, tepuan 1.04–1.08 dan penajaman halus.
- Median luma diseragamkan daripada 61–92 kepada 94–107.
- Dinding putih kekal semula jadi dan kemasan coklat kekal.
- Tiada HDR melampau dan tiada penapis berat.

## 6. Muzik & SFX

**Muzik:** instrumental **asli**, disintesis sendiri dengan numpy/scipy tanpa sampel dan tanpa muzik berhak cipta, pada 120 BPM. Struktur:
- **0–5 s:** intro main-main: pluck pizzicato, petikan jari dan bass staccato.
- **5.0 s:** henti piring hitam (tape-stop), kemudian senyap penuh 5–7 s sebagai jeda komedi.
- **7–9 s:** riser dan gulungan snare yang memecut.
- **9.0 s:** hentaman bass dan beat drop.
- **9–26 s:** rentak sinematik bertenaga, Am–F–C–G, dengan crash pada 9.0, 13.0 dan 19.5.
- **26–30 s:** pad dan arpeggio menurun bersama udara.

Ini muzik sementara untuk pratonton. Ia boleh diganti dengan muzik berlesen pilihan tuan.

| Masa | SFX |
|---|---|
| 0.32 / 0.42 | Pop notifikasi + pop teks komen |
| 4.95 | Henti piring hitam |
| 5.08 | Pop "Kejap." |
| 6.98 / 7.48 | Whoosh "DRONE BELUM" / pop "NAIK LAGI." |
| 8.00 / 8.32 | Reverse riser / whoosh pecutan |
| 9.00 | Hentaman bass (pendedahan) |
| 12.78 / 19.30 / 23.15 | Whoosh speed ramp |
| 26.05 | Udara sinematik (tarik-keluar) |
| 27.60 | Hentaman jenama halus |

**Kenyaringan:** −14.3 LUFS, puncak −1.3 dB, tanpa keratan.

## 7. QC

| Semakan | Keputusan |
|---|---|
| Tempoh | **30.00 s tepat**, 750 bingkai, 25 fps, 1080×1920 nisbah 9:16 (pratonton 720×1280) |
| Pemetaan sumber | 0 bingkai berulang (tiada bekuan), 0 bingkai terbalik arah. Kelajuan minimum 1.00x pada setiap segmen. Tiada segmen melebihi tempoh sumber |
| Bingkai hitam | 0 (blackdetect) |
| Sempadan hitam | Tiada. Semua syot penuh bingkai, dengan zum digital maksimum 1.14x (kecuali sekejap semasa peralihan) |
| Ejaan | "Ingatkan besar sangat rumah dia…", "Kejap.", "DRONE BELUM NAIK LAGI.", "Jangan nilai rumah dari depan.", "Mahligai Idaman" ✓ |
| Zon selamat teks | 0 pelanggaran |
| Seni bina | Tidak diubah. Tiada objek dibuang dan tiada pergerakan kamera tiruan |

## 8. Had

1. **84DCBF4A** tidak dapat mencapai 4.0x (maksimum 2.82x) tanpa melebihi sumber 5.44 s.
2. **Logo syarikat tidak dibekalkan**, jadi jenama hanya dalam bentuk teks "Mahligai Idaman". Jika tuan menghantar logo asal, saya akan masukkan.
3. **Muzik** ialah instrumental asli sementara yang disintesis. Jika tuan mempunyai muzik berlesen, saya boleh menyelaraskan potongan dengan ketukannya.
4. Puncak 6x pada tarik-keluar menghasilkan kabur gerakan yang ketara di latar depan (rumput) selama ±0.4 s. Rumah kekal jelas.
5. Syot lebar penutup turut menunjukkan rumah jiran dan kenderaan yang diletakkan, kerana itulah rakaman asal.
