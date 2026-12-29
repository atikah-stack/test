# PN SHARIFAH — MULTIPLE SHOTS HOUSE TOUR · FASA 1
## Analisis footage & cadangan kreatif (untuk kelulusan — belum ada suntingan)

**Projek:** Rumah Pn Sharifah, Selising, Pasir Puteh, Kelantan · Harga asas bermula RM384,000 · 2,324 KPS · 4 bilik tidur · 4 bilik air · 1 bilik solat
**Output dicadang:** 44.00 s · 9:16 · 1080×1920 · 30 fps · H.264 · muzik + SFX (selepas lulus)
**Status:** Analisis + cadangan sahaja. Tiada rough cut, tiada render. Fail asal tidak diubah: semua 31 klip disimpan baca sahaja, dan kerja dibuat pada proksi.

---

## 10. Pengesahan footage bilik solat — **TIDAK DITEMUI**
- Tiada folder bilik solat. Semua 31 klip ditonton penuh, satu per satu.
- Tiga bilik dalam folder *Bilik tidur* ialah bilik kosong biasa:
  - 4208: pintu bilik air kaca mozek + alas kaki.
  - 4221: langsir coklat.
  - 4223: pintu kayu + pintu jeriji.
- Ketiga-tiga bilik tidak menunjukkan sejadah, rak al-Quran, penanda kiblat atau ruang solat khusus.
- **Tiada bilik akan dilabel "Bilik Solat".** Kiraan *1 Bilik Solat* dipaparkan dalam **kad ringkasan umum** (4 Bilik Tidur · 4 Bilik Air · 1 Bilik Solat) di atas syot neutral langsir ruang tamu (IMG_4163, #16). Ini mengikut arahan brief untuk situasi tiada footage.
- Jika ada klip bilik solat yang belum dimuat naik, saya boleh masukkan semula slot 3 s untuknya.

## 1. Analisis teknikal footage mentah (31 klip, 498 MB)
| Sumber | Format | Catatan |
|---|---|---|
| iPhone 16 Pro Max (25 klip) | HEVC 10-bit **HDR HLG** (BT.2020), potret | Ruang tamu 1920×1080; lain-lain 3840×2160. 60/59.94 fps, kecuali IMG_4173 (25 fps). |
| Drone (6 klip) | HEVC 1080×1920 menegak, **SDR BT.709** | 25 fps. |

**Kaedah pengukuran:**
- Setiap bingkai dianalisis dengan aliran optik LK + RANSAC pada proksi 540×960.
- *Laju kamera* diukur dalam lebar bingkai sesaat.
- *Gegaran* ialah sisihan gerakan berbanding purata 0.3 s, dalam piksel pada lebar 270.
- *Roll* ialah jumlah putaran.
- *Hitam %* ialah piksel luma < 8.

Semua klip sangat stabil (gegaran median ≤ 0.12 px). Putaran besar pada EB095D05, 84DCBF4A, 4167, 4172, 4191 dan 4173 datang daripada gerakan orbit atau putaran yang disengajakan, bukan gegaran.

| Folder | Klip | Format | fps | Tempoh | Laju kamera (lebar/s) | Gegaran p95 (px) | Roll (°) | Luma | Hitam % | Keputusan |
|---|---|---|---|---|---|---|---|---|---|---|
| Drone | 02CAB7C5 | 1080×1920 SDR | 25.00 | 4.40 s | 0.14 | 0.22 | +20.3 | 89 | 0.0 | PILIH – top-down penutup. Putaran perlahan 20°, sangat stabil. |
| Drone | 84DCBF4A | 1080×1920 SDR | 25.00 | 5.40 s | 0.11 | 0.19 | -31.7 | 78 | 0.5 | TOLAK – orbit hadapan bergolek −31°, lebih gelap (luma 78); peranan aerial sudah diisi 02CAB7C5. |
| Drone | 88972FAB | 1080×1920 SDR | 25.00 | 9.04 s | 0.07 | 0.04 | +0.1 | 69 | 3.4 | SIMPANAN – push 3/4 stabil, tetapi kereta di kiri bawah & kurang simetri berbanding C6A86F1B. |
| Drone | C6A86F1B | 1080×1920 SDR | 25.00 | 7.08 s | 0.06 | 0.12 | -0.0 | 96 | 0.4 | PILIH – hook + penutup loop. Push-in frontal simetri, roll 0.3°, ruang langit untuk teks. |
| Drone | C8669698 | 1080×1920 SDR | 25.00 | 14.68 s | 0.13 | 0.13 | -3.6 | 73 | 12.9 | TOLAK – reveal jauh 14.7 s menunjukkan rumah jiran + kereta (boleh mengelirukan rumah mana dijual); bayang hitam 12.9%. Simpanan untuk konteks lokasi. |
| Drone | EB095D05 | 1080×1920 SDR | 25.00 | 12.20 s | 0.11 | 1.04 | +52.3 | 78 | 3.1 | PILIH – pendekatan + lokasi. Dolly sisi ke porch & pintu utama; orbit disengajakan (roll 52°), gegaran rendah. |
| Ruang tamu | IMG_4163 | 1920×1080 HLG | 60.00 | 5.20 s | 0.05 | 0.08 | -0.1 | 135 | 3.0 | PILIH – syot neutral (langsir ruang tamu) untuk kad ringkasan Bilik Solat. |
| Ruang tamu | IMG_4164 | 1920×1080 HLG | 60.00 | 2.02 s | 0.02 | 0.14 | +0.5 | 69 | 38.4 | PILIH – detail candelier, statik & tajam (gelap sekeliling = kontras premium). |
| Ruang tamu | IMG_4165 | 1920×1080 HLG | 59.94 | 9.51 s | 0.09 | 0.08 | +2.8 | 145 | 3.0 | PILIH – reveal ruang tamu luas, pan kanan ke candelier & siling kayu. |
| Ruang tamu | IMG_4167 | 1920×1080 HLG | 59.94 | 5.57 s | 0.13 | 0.13 | -30.9 | 108 | 30.3 | PILIH – siling dongak berputar −31° (disengajakan), candelier + kipas di tengah. |
| Ruang tamu | IMG_4169 | 1920×1080 HLG | 60.00 | 5.00 s | 0.15 | 0.27 | -3.7 | 123 | 5.5 | TOLAK – siling kayu bertindih dengan 4165/4167; gegaran p95 tertinggi di ruang tamu. |
| Ruang tamu | IMG_4172 | 1920×1080 HLG | 59.94 | 4.94 s | 0.15 | 0.11 | -33.7 | 149 | 4.2 | TOLAK – sudut rendah dengan horizon berputar −34°, garis menegak condong (herot seni bina). |
| Ruang tamu | IMG_4173 | 1920×1080 HLG | 25.00 | 4.12 s | 0.16 | 0.18 | -16.0 | 133 | 4.5 | TOLAK – 25 fps (tidak sepadan 60 fps), bertindih dengan 4167. |
| Dapur | IMG_4187 | 3840×2160 HLG | 60.00 | 1.83 s | 0.02 | 0.13 | +0.7 | 147 | 4.1 | PILIH – detail lampu loket (1.8 s, statik). |
| Dapur | IMG_4188 | 3840×2160 HLG | 60.00 | 4.30 s | 0.04 | 0.07 | +2.7 | 146 | 6.0 | TOLAK – botol pencuci di kaunter (mengganggu), gerakan perlahan berulang. |
| Dapur | IMG_4189 | 3840×2160 HLG | 59.94 | 14.75 s | 0.22 | 0.16 | +6.4 | 155 | 4.5 | PILIH – jalan 14.8 s dari dapur kering ke basah; dipendekkan dengan ramp. |
| Dapur | IMG_4190 | 3840×2160 HLG | 59.94 | 4.92 s | 0.05 | 0.10 | +3.0 | 162 | 5.1 | PILIH – kabinet bentuk L + tingkap, cahaya semula jadi. |
| Dapur | IMG_4191 | 3840×2160 HLG | 59.94 | 4.34 s | 0.12 | 0.09 | -21.3 | 155 | 4.6 | TOLAK – dongak kabinet atas dengan putaran −21°, garis condong. |
| Dapur | IMG_4193 | 3840×2160 HLG | 60.00 | 4.70 s | 0.06 | 0.10 | +1.8 | 174 | 0.9 | TOLAK – bilah kipas menguasai separuh atas bingkai, statik. |
| Dapur | IMG_4194 | 3840×2160 HLG | 59.94 | 8.78 s | 0.11 | 0.10 | -3.5 | 124 | 18.3 | SIMPANAN – pan pintu→pulau, tetapi bertindih dengan 4195; ekor statik panjang; 18% bayang hitam. |
| Dapur | IMG_4195 | 3840×2160 HLG | 59.94 | 3.99 s | 0.08 | 0.08 | -2.5 | 128 | 6.2 | PILIH – reveal dapur: pulau gelap, lampu loket, LED. |
| Dapur | IMG_4204 | 3840×2160 HLG | 59.94 | 1.94 s | 0.01 | 0.04 | +0.1 | 137 | 1.8 | TOLAK – sinki dengan botol sabun & pencuci di hadapan (kekacauan). |
| Dapur | IMG_4206 | 3840×2160 HLG | 60.00 | 2.18 s | 0.01 | 0.06 | -0.3 | 140 | 0.3 | PILIH – unit tinggi dengan LED kuning, detail premium. |
| Bilik tidur | IMG_4208 | 3840×2160 HLG | 59.94 | 6.21 s | 0.14 | 0.20 | -2.3 | 176 | 1.9 | SIMPANAN – bilik ketiga dengan pintu bilik air; tiga bilik kosong serupa terlalu berulang. |
| Bilik tidur | IMG_4221 | 3840×2160 HLG | 59.94 | 8.26 s | 0.10 | 0.27 | -2.8 | 165 | 1.3 | PILIH – masuk melalui pintu ke bilik dengan langsir; peralihan semula jadi. |
| Bilik tidur | IMG_4223 | 3840×2160 HLG | 59.94 | 6.11 s | 0.17 | 0.35 | -2.8 | 168 | 3.2 | PILIH – bilik kedua, pan ke langsir. |
| Bilik air | IMG_4197 | 3840×2160 HLG | 60.00 | 1.43 s | 0.01 | 0.10 | -0.1 | 104 | 0.2 | TOLAK – skrin kaca heksagon statik 1.4 s; tekstur sama dengan 4198. |
| Bilik air | IMG_4198 | 3840×2160 HLG | 59.94 | 4.67 s | 0.06 | 0.07 | +0.1 | 145 | 3.6 | PILIH – push-in bilik air: jubin heksagon hitam + putih. |
| Bilik air | IMG_4202 | 3840×2160 HLG | 60.00 | 5.05 s | 0.02 | 0.14 | -2.7 | 185 | 0.1 | PILIH – rain shower, detail premium, statik. |
| Bilik air | IMG_4203 | 3840×2160 HLG | 59.94 | 2.47 s | 0.01 | 0.08 | -0.0 | 173 | 0.3 | TOLAK – statik dan biasa (pintu + tandas), kurang premium. |
| Bilik air | IMG_4210 | 3840×2160 HLG | 59.94 | 1.08 s | 0.00 | 0.10 | -0.1 | 156 | 3.4 | PILIH – dinding herringbone + mangkuk tandas, 1.1 s. |

Contact sheet setiap klip (8 bingkai, dengan cap masa) ada dalam `media/SEMUA_*.jpg`.

## 2. Pilihan: 17 klip / 18 segmen. Tolak: 11. Simpanan: 3.
**Perubahan berbanding senarai awal:**

*Gantian:*
- **Hook:** C6A86F1B menggantikan 88972FAB. Komposisinya simetri, tiada kereta dalam bingkai, dan ada ruang langit untuk teks.
- **Pendekatan:** EB095D05 dikekalkan.
- **Tidak digunakan:** C8669698, kerana bingkainya memperlihatkan rumah jiran.

*Ditambah:*
- 4167 (putaran siling)
- 4189 (perjalanan dapur)
- 4206 (unit LED)
- 4223 (bilik kedua)
- 4210 (herringbone)
- 4163 (syot neutral untuk kad solat)

*Ditolak:*
- 84DCBF4A (orbit, gelap)
- 4172 (horizon condong −34°)

*Dijadikan simpanan:*
- 4194 dan 4208

## 3 & 5. Timeline cadangan dengan in/out sumber tepat (44.00 s, grid 110 BPM, 1 ketukan = 0.545 s)
| # | Masa (TL) | Klip | Sumber masuk–keluar | Kelajuan | Bahagian | Overlay |
|---|---|---|---|---|---|---|
| 01 | 0.00–4.00 s | C6A86F1B | 0.00–4.80 s | 1.20× tetap (25→30 fps, 1:1 bingkai) | HOOK – eksterior hero | HOOK 2 baris |
| 02 | 4.00–7.09 s | EB095D05 | 2.50–9.00 s | ramp 2.5×→1.6× (purata 2.10×) | Pendekatan + lokasi | Lokasi |
| 03 | 7.09–10.91 s | IMG_4165 | 1.00–8.20 s | ramp 2.5×→1.4× pada drop (purata 1.89×) | Ruang tamu reveal | Harga RM384,000 |
| 04 | 10.91–12.54 s | IMG_4164 | 0.10–1.74 s | 1.00× + push-in 5% | Candelier – detail | 2,324 KPS |
| 05 | 12.54–15.27 s | IMG_4167 | 0.40–5.40 s | 1.83× tetap | Siling – putaran | 2,324 KPS (mula di #04) |
| 06 | 15.27–17.45 s | IMG_4195 | 0.10–3.90 s | 1.74× ease-out | Dapur – pembukaan | – |
| 07 | 17.45–21.27 s | IMG_4189 | 3.00–11.40 s | ramp 1.6×→2.5×→1.6× (purata 2.20×) | Dapur – jalan kering→basah | – |
| 08 | 21.27–23.45 s | IMG_4190 | 1.10–4.90 s | 1.74× | Dapur – L-kaunter + tingkap | – |
| 09 | 23.45–24.55 s | IMG_4187 | 0.20–1.29 s | 1.00× | Dapur – lampu loket | – |
| 10 | 24.55–26.18 s | IMG_4206 | 0.30–1.94 s | 1.00× + push-in 4% | Dapur – unit tinggi LED | – |
| 11 | 26.18–28.36 s | IMG_4221 | 0.00–4.40 s | 2.02× | Bilik tidur 1 – masuk pintu | 4 BILIK TIDUR |
| 12 | 28.36–30.55 s | IMG_4223 | 0.50–4.70 s | 1.93× | Bilik tidur 2 – pan | (sambungan) |
| 13 | 30.55–32.73 s | IMG_4198 | 0.20–4.20 s | 1.83× | Bilik air – push-in | 4 BILIK AIR |
| 14 | 32.73–34.36 s | IMG_4202 | 0.50–2.14 s | 1.00× + push-in 4% | Bilik air – rain shower | – |
| 15 | 34.36–35.45 s | IMG_4210 | 0.00–1.08 s | 1.00× | Bilik air – jubin herringbone | – |
| 16 | 35.45–38.18 s | IMG_4163 | 0.40–5.00 s | 1.69× | Syot neutral – ruang tamu | Ringkasan 4/4/1 (Bilik Solat) |
| 17 | 38.18–40.36 s | 02CAB7C5 | 0.30–3.60 s | 1.51× | Drone top-down | – |
| 18 | 40.36–44.00 s | C6A86F1B | 0.00–7.00 s (terbalik) | terbalik 1.93× → bingkai akhir = bingkai pertama video | Penutup hero (loop) | – |

**Perbandingan dengan timeline brief** (disesuaikan dengan footage):

| Brief | Cadangan |
|---|---|
| 00–04 Hook | 00.00–04.00 ✔ |
| 04–07 Pendekatan + lokasi | 04.00–07.09 ✔ (drop muzik tepat 7.09 = ketukan 13) |
| 07–11 Ruang tamu + harga | 07.09–10.91 ✔ |
| 11–15 Candelier + KPS | 10.91–15.27 ✔ |
| 15–26 Dapur | 15.27–26.18 ✔ (5 syot) |
| 26–30 Bilik tidur + kiraan | 26.18–30.55 ✔ |
| 30–33 Bilik solat | *tiada footage* → dipindah ke kad ringkasan 35.45–38.18 |
| 33–38 Bilik air | 30.55–35.45 (dianjak awal) |
| 38–44 Drone + penutup | 38.18–44.00 ✔ |

Contact sheet syot terpilih (masuk | tengah | keluar): `CONTACT_SHEET_TERPILIH.jpg`.

## 6. Speed ramp & peralihan
**Kadar bingkai:**
- **iPhone 60 fps → output 30 fps.** Ramp 1.0–2.5× mengambil bingkai sebenar sahaja. Tidak perlu interpolasi optical flow.
- Slow-mo sebenar sehingga 0.5× boleh dibuat. Dicadangkan **secara selektif**:
  - ekor ramp #03: 2.5× → turun ke ~0.8× ketika candelier masuk bingkai;
  - #11: menolak pintu bilik pada ~0.8× sebelum naik semula.
  - Lengkung tepat ditetapkan dalam rough cut, tetapi in/out kekal seperti jadual.
- **Drone 25 fps:** tidak boleh slow-mo tanpa optical flow. Laju minimum ialah **1.20×**, kerana pada kadar itu 25 → 30 fps memetakan tepat 1 bingkai sumber kepada 1 bingkai output, jadi tiada judder.

**Peralihan:**

| Masa | Peralihan |
|---|---|
| 04.00 | Cut berarah: drone hook → dolly sisi; gerakan ke kiri disambung. Whoosh lembut. |
| 07.09 | **Drop**: pendekatan berakhir di pintu utama → potong terus ke dalam ruang tamu (match cut "masuk rumah"), dengan riser 5.6–7.09 s. |
| 10.91 / 12.55 | Match cut pada candelier (luas → detail → putaran siling, candelier kekal di tengah). |
| 15.27 | Whoosh berarah ke dapur. Dalam dapur, potongan mengikut ketukan (17.45, 21.27, 23.45, 24.55). |
| 26.18 | Wipe semula jadi: tepi pintu dalam 4221 menyapu bingkai. |
| 30.55 | Wipe bingkai pintu (4198 bermula di sebalik pintu). |
| 35.45 | Dissolve lembut 6 bingkai: rehat sebelum penutup. |
| 38.18 | Cut + whoosh naik ke drone top-down. |
| 40.36 | Penutup: C6A86F1B dimainkan **terbalik** (pull-back) dan berakhir pada **bingkai pertama video**. **Loop lancar** ke hook. |

**Push-in halus** (≤5%, ease) hanya pada syot statik: #04, #10, #14. Tiada zum berlebihan; nisbah seni bina dikekalkan, tiada regangan.

## 4. Gred warna (HDR → SDR Rec.709)
**iPhone HLG:**
- Rantai: zscale HLG → linear (npl 203) → primari BT.709 → tonemap Hable (desat 0) → BT.709 TV range.
- Ini rantai yang sama digunakan untuk proksi dan contact sheet, jadi gambar dalam dokumen ini ialah titik permulaan gred.

**Padanan per klip:**
- dedahan disamakan (sasaran luma ~150 untuk bilik);
- WB neutral dengan dinding krim dan kabinet putih/hitam dikekalkan;
- lengkung S ringan; saturasi +0–5%;
- highlight tingkap dipulihkan daripada ruang HDR (4190, 4198, 4208).

**Drone SDR:**
- angkat bayang (EB095D05 3.1% hitam, C6A86F1B 0.4%);
- tambah kehangatan sedikit supaya sepadan dengan dalaman yang warm-neutral.

Elak warna pudar atau terlalu tepu. Tiada LUT kreatif berat.

## 7. Muzik latar (Luxury Deep House ~110 BPM, tanpa vokal, berlesen)
Muzik mesti berlesen komersial; saya tidak memuat turun atau menggunakan mana-mana trek tanpa kelulusan dan lesen tuan.

**Calon untuk didengar:**

| Trek | Sumber | Ciri | Lesen |
|---|---|---|---|
| **"Depth"** | PremiumBeat | 110 BPM, piano lembut + synth | Lesen beli per trek |
| **"Fashion Deep House Music"** | Motion Array | 110 BPM, piano stab | Langganan |
| **"Deep House"** | Motion Array | 110 BPM, keyboard + pad + bass | Langganan |
| **"Luxury"** | Motion Array | Kord piano dalam + bass, untuk hartanah | Langganan; semak BPM |

Alternatif: Epidemic Sound genre *deep house*, ditapis 105–115 BPM, tanpa vokal, mood *elegant*.

**Pilihan asli:** komposisi muzik dijana (contohnya ElevenLabs Music) mengikut spesifikasi. Ia menggunakan kredit akaun tuan, jadi hanya dibuat jika tuan lulus.

**Peta muzik:**
- 0–7.09: intro piano + pad;
- **7.09 drop** (bass + kick minimum);
- 15.27 frasa baharu (dapur);
- 26.18 frasa (bilik);
- 35.45 breakdown;
- 38.18 bangkit semula;
- **40.36 impak penutup**;
- ekor piano pudar hingga 44.00 supaya loop lancar.

Trek akan dipotong supaya drop jatuh tepat pada 7.09 s.

## Reka bunyi (SFX) — jelas dan seimbang
| Masa | Bunyi |
|---|---|
| 0.10 / 0.28 | Impak dalam + sub lembut (baris 1), pop ringan (baris 2) |
| 3.6–4.0 | Whoosh lembut |
| 4.35 | Klik ringan (pin lokasi) |
| 5.6–7.09 | Riser → impak lembut pada drop |
| 7.45 | Klik + tik halus semasa count-up harga |
| 10.91 | Kilauan halus (candelier) |
| 11.15 | Klik KPS |
| 15.27 | Whoosh berarah |
| 17.45 / 21.27 | Aksen peralihan halus |
| 26.18 | Swoosh pintu |
| 26.45–28.1 | 4 klik ikut ketukan (kiraan 1→4) |
| 30.55 | Swoosh |
| 30.85 | Klik |
| 32.73 | Titisan air halus |
| 35.45 | Swell lembut |
| 36.6 | Klik serlahan "1 BILIK SOLAT" |
| 38.18 | Whoosh udara naik |
| 40.36 | **Impak sinematik penutup** + ekor reverb |

**Aras sasaran:**
- Muzik −14 LUFS bersepadu.
- SFX puncak ≈ −6 dBFS, true peak ≤ −1 dBTP.
- Muzik dikecilkan 2 dB semasa impak.

## 8. Reka bentuk hook — mockup (`HOOK_MOCKUP.jpg`, `HOOK_ZON_SELAMAT.jpg`)
**Teks** (tepat, tidak diubah), tepat 2 baris:

| Baris | Teks | Fon | Warna | Saiz |
|---|---|---|---|---|
| 1 | "4 BILIK TIDUR, 4 BILIK AIR" | Montserrat ExtraBold 800 | #FFFFFF | **62 px** |
| 2 | "SIAP ADA BILIK SOLAT!" | Montserrat Black 900 | #FFC83D | **74.4 px (= 1.20×)** |

**Saiz dan kedudukan:**
- Saiz dimaksimumkan secara automatik: baris 2 mencapai had lebar zon selamat 940 px.
- Tiada mampatan mendatar; jarak huruf asal (0).
- Ukuran sebenar Chromium:
  - baris 1: x 108–972, y 300–362;
  - baris 2: x 70–1010, y 378–452.
- Kedua-dua baris berada dalam zon hook x 60–1020 dan dalam crop kulit 3:4 (y 240–1680), di bawah UI atas (0–220).
- Fasad rumah kelihatan penuh.

**Gaya:** bayang lembut (0 3 12 px 46% + 0 1 3 px 38%) dan gradien langit 30% di bahagian atas. **Tiada kotak.**

**Animasi:**
- Pop sinematik: skala 0.62 → 1.038 → 1 (back-out).
- Baris 1 bermula 0.10 s; baris 2 bermula 0.28 s bersama impak dalam.
- Kekal hingga 3.55 s, kemudian pudar + naik 12 px; tamat 4.00 s.
- Latar: drone push-in perlahan pada 1.20×.

**Nota fakta:** porch dalam syot hook mempunyai tin cat/beg kecil (rumah baru siap). Ia dikekalkan; tiada pembuangan objek.

## 9. Penempatan motion graphics (`MG_PENEMPATAN.jpg`)
**Gaya umum:**
- Fon Poppins SemiBold (label 34 px) dan Bold (angka 84–118 px).
- Ikon Lucide outline (stroke 1.8): map-pin, tag, scaling, bed-double, bath, moon-star.
- Warna putih / #FFC83D.

**Kedudukan:**
- Semua elemen di jalur kiri **x 84–770, y 1010–1330**: dalam crop kulit, jauh dari UI bawah (1500+) dan butang kanan (x 900+).
- Gradien bawah 34% untuk keterbacaan. Tiada kotak.

| Masa | Elemen | Animasi |
|---|---|---|
| 04.35–06.85 | 📍 SELISING / PASIR PUTEH, KELANTAN | Ikon draw-on 0.3 s, teks naik 12 px + pudar |
| 07.45–10.65 | 🏷 HARGA ASAS BERMULA / **RM384,000** (kuning) | Count-up 0 → 384,000 dalam 1.0 s (ease-out) + garis kuning |
| 11.15–15.05 | **2,324 KPS** / KELUASAN BINAAN | Count-up 0.8 s. Bermula pada candelier gelap (#04) untuk kontras; keterbacaan atas siling putih #05 disemak dalam rough cut. |
| 26.45–30.35 | 🛏 **4** BILIK TIDUR | Angka 1→2→3→4 **ikut ketukan** (setiap 0.545 s) |
| 30.85–34.15 | 🛁 **4** BILIK AIR | Sama, ikut ketukan |
| 35.75–38.00 | Kad ringkasan: 4 BILIK TIDUR · 4 BILIK AIR · **1 BILIK SOLAT** | Baris masuk berperingkat 0.18 s. Baris solat terakhir + serlahan (payoff hook). |

**Motion tracking:** tidak dicadangkan. Overlay dikunci pada skrin untuk keterbacaan maksimum. Syot paling sesuai untuk tracking (jika tuan mahu) ialah 4198 (push-in) dan 4167 (putaran stabil). Syot orbit drone tidak sesuai.

---
## Selepas kelulusan
1. Rough cut (gambar + ramp + muzik sementara).
2. Full motion preview (gred + MG + SFX + muzik) untuk QC.
3. Master akhir **hanya** selepas tuan lulus.

Fail asal tidak akan diubah atau ditulis ganti.

## Fail
- `CONTACT_SHEET_TERPILIH.jpg`
- `HOOK_MOCKUP.jpg`
- `HOOK_ZON_SELAMAT.jpg`
- `MG_PENEMPATAN.jpg`
- `media/SEMUA_*.jpg`: 6 contact sheet, 31 klip
- `analisis_klip.json`: metrik setiap klip + keputusan
- `edl_cadangan.json`
- `tools/`: skrip proksi, analisis gerakan, mockup, contact sheet
