# English Style B-roll analysis & proposal (Bahasa Melayu), self-contained HTML.
import base64,io,sys
from PIL import Image
S=sys.argv[1]; OUT=sys.argv[2]; B=S+'/broll/'
def img(p,w=200,crop=None):
    im=Image.open(p).convert('RGB')
    if crop: im=im.crop(crop)
    im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=80)
    return f'<img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" width="{w}">'
fig=lambda p,c,w=180: f'<figure>{img(p,w)}<figcaption>{c}</figcaption></figure>'
P=[]
P.append('''<header><div class="kick">MAHLIGAI IDAMAN · HOUSE TOUR WITH PRESENTER · ARAHAN KREATIF TAMBAHAN</div>
<h1>English Style Architectural B-Roll — Analisis, Ranking &amp; 3 Preview</h1>
<p class="sub">Dialog sasaran: <b>“rumah English Style secantik ni, tuan puan”</b> — 4.90–6.84 s sumber (Whisper, tahap perkataan). Fail asal tidak diubah · belum diintegrasi ke video utama · tiada muzik/SFX.</p></header>''')
P.append('''<section><h2>0. Ringkasan</h2><ul>
<li>Keempat-empat fail berjaya dimuat turun &amp; dianalisis. <b>01 ialah gambar pegun (HEIF), bukan video</b>. 02–04 ialah video iPhone HDR (HLG BT.2020 10-bit, 60 fps) — ditukar ke SDR BT.709 untuk padanan dengan footage presenter.</li>
<li><b>Ranking: 02 (8.5) › 03 (7.5) › 04 (7.0) › 01 (5.0)</b>.</li>
<li>Isu utama: <b>kabel elektrik merentasi langit</b> dalam 02 (0–6.5 s) dan 03 (0–5 s). Segmen yang dipilih dalam 02 mengelak kabel ini.</li>
<li>Tetingkap B-roll: <b>4.86–6.86 s (2.0 s)</b> — potong masuk tepat sebelum “rumah”, kembali kepada presenter tepat sebelum “Tak duk, tak duk” (reaksi presenter kekal di kamera). Suara presenter berterusan, dialog tidak dipanjangkan.</li>
<li><div class="rec"><b>Cadangan: Opsyen B — Architectural Montage</b> (02 hero → 04 detail, cut pada “secantik”), <b>tanpa tajuk</b>, kerana tajuk “ENGLISH STYLE” sudah digunakan dalam hook Text-Behind-Subject (0.15–3.8 s) dan dalam caption.</div></li></ul></section>''')
# 1 per file
P.append(f'''<section><h2>1. Analisis Setiap Footage</h2>
<div class="grid">{fig(B+'f/f01_full.jpg','01 · gambar pegun')}{fig(B+'f/f02_1.5.png','02 · 1.5 s')}{fig(B+'f/f03_1.0.png','03 · 1.0 s')}{fig(B+'f/f04_2.0.png','04 · 2.0 s')}{fig(S+'/raw1/fr/f_5.5.png','Presenter · 5.5 s (rujukan)')}</div>
<h3>Helaian setiap 1 s</h3><p><b>02</b><br>{img(B+'t/sec_02.jpg',900)}</p><p><b>03</b><br>{img(B+'t/sec_03.jpg',900)}</p><p><b>02 (5.5–9.25 s, setiap 0.25 s)</b><br>{img(B+'t/q02.jpg',900)}</p><p><b>04 (setiap 0.5 s)</b><br>{img(B+'t/q04.jpg',900)}</p>
<table><tr><th></th><th>01</th><th>02</th><th>03</th><th>04</th></tr>
<tr><td>Fail</td><td>HEIF 3024×4032, gambar pegun</td><td>HEVC HLG 10-bit, 1080×1920, 60 fps, 9.36 s</td><td>HEVC HLG 10-bit, 1080×1920, 60 fps, 9.54 s</td><td>HEVC HLG 10-bit, 1080×1920, 60 fps, 6.17 s</td></tr>
<tr><td>Komposisi</td><td>Hadapan, simetri, rumah penuh; langit mendung dramatik</td><td>Low-angle, kedua-dua gable, tingkap arch, trim half-timber</td><td>Low-angle 3/4: porch + 2 gable + fasad; separuh kedua dinding sisi kosong</td><td>Close-up gable porch + tingkap arch + siding</td></tr>
<tr><td>Gerakan</td><td>Tiada</td><td>Truck kanan; memecut ke −2.7 px/bingkai (4.5–5 s) kemudian perlahan &amp; hampir statik ≥8 s</td><td>Tracking sisi, puncak −2.9 px/bingkai (4–5 s)</td><td>Statik</td></tr>
<tr><td>Kestabilan (jitter RMS)</td><td>—</td><td>0.11 px</td><td>0.06 px</td><td>0.01 px (seperti tripod)</td></tr>
<tr><td>Ketajaman (Laplacian)</td><td>Tinggi</td><td>600–960 (terbaik 2–3.5 s)</td><td>2200–2700 (paling tajam)</td><td>180–210 (lembut)</td></tr>
<tr><td>Pencahayaan/warna</td><td>Mendung, kontras rendah</td><td>Langit biru, cerah, tiada highlight terpotong</td><td>Cerah, sedikit pudar</td><td>Langit putih mendung, rata</td></tr>
<tr><td>Gangguan</td><td>Kabel kanan atas; sudut sama seperti latar presenter</td><td>Kabel elektrik 0–6.5 s; kabel servis &amp; kotak meter di dinding</td><td>Kabel elektrik 0–5 s; tanah berlumpur/lopak di depan</td><td>Tiada</td></tr>
<tr><td>Ciri English Style</td><td>Semua, tetapi kecil</td><td><b>Sangat jelas</b> (2 gable, arch, half-timber)</td><td>Jelas + konteks porch</td><td>Butiran arch &amp; siding</td></tr></table></section>''')
P.append('''<section><h2>2. Jadual Perbandingan &amp; Ranking</h2><table>
<tr><th>Rank</th><th>Ruj.</th><th>Penerangan</th><th>Timestamp terbaik</th><th>Kekuatan</th><th>Kelemahan</th><th>Skor</th><th>Kegunaan</th><th>Justifikasi</th></tr>
<tr><td>1</td><td><b>02</b></td><td>Low-angle truck sepanjang dua gable</td><td><b>6.80–8.80 s</b> (bersih) · alt. 3.0–5.0 s (lebih dramatik, ada kabel)</td><td>Ciri English Style paling jelas, langit biru, gerakan sinematik yang perlahan ke hujung</td><td>Kabel servis &amp; kotak meter kelihatan di bawah kanan</td><td><b>8.5</b></td><td>Hero — “Rumah English Style”</td><td>Satu-satunya klip dengan langit biru + gable berganda tanpa kabel di langit</td></tr>
<tr><td>2</td><td>03</td><td>Tracking 3/4 fasad + porch</td><td>0.0–2.5 s</td><td>Paling tajam; menunjukkan keseluruhan rumah + porch</td><td>Kabel merentas langit &amp; gable; tanah berlumpur; separuh kedua membosankan</td><td>7.5</td><td>Simpanan (jika kabel boleh dibuang secara digital)</td><td>Paling “establishing”, tetapi kabel ketara pada skrin telefon</td></tr>
<tr><td>3</td><td>04</td><td>Close-up gable + tingkap arch</td><td>1.00–2.20 s (mana-mana — statik)</td><td>Sangat stabil, butiran seni bina, tiada gangguan</td><td>Lembut, langit rata; statik (perlu push-in)</td><td>7.0</td><td>Detail — “secantik ni, tuan puan”</td><td>Melengkapkan 02: dari keseluruhan → butiran</td></tr>
<tr><td>4</td><td>01</td><td>Gambar pegun hadapan</td><td>—</td><td>Rumah penuh, simetri</td><td>Bukan video; sudut sama dengan latar presenter (berulang); mendung</td><td>5.0</td><td>Tidak disyorkan</td><td>Tiada nilai tambah berbanding shot presenter</td></tr></table></section>''')
sh=lambda o,t: B+f'out/shot_{o}_{t}.jpg'
P.append(f'''<section><h2>3. Tiga Opsyen Preview (4.86–6.86 s)</h2>
<p>Semua preview: sumber presenter 3.0–8.4 s, audio presenter asal berterusan, B-roll menggantikan visual sahaja, cut bersih masuk/keluar. Warna B-roll dipadankan 50% ke arah footage presenter (Lab: kecerahan −10~−16, kontras warna +23%).</p>
<div class="opt"><h3>Opsyen A — Single Hero Shot</h3><div class="grid">{fig(sh('A',4.7),'4.70 presenter')}{fig(sh('A',5.2),'5.20 “English Style”')}{fig(sh('A',6.6),'6.60 “tuan puan”')}{fig(sh('A',7.0),'7.00 kembali')}</div>
<p>02 @ 6.80–8.80 s, 1.0×, push-in halus 1.00→1.05. Ringkas &amp; elegan; tetapi 2 s satu sudut terasa statik di hujung.</p></div>
<div class="opt"><h3>Opsyen B — Architectural Montage ⭐ Disyorkan</h3><div class="grid">{fig(sh('B',4.7),'4.70 presenter')}{fig(sh('B',5.2),'5.20 02 hero')}{fig(sh('B',6.2),'6.20 04 detail')}{fig(sh('B',7.0),'7.00 kembali')}</div>
<p>“rumah English Style” (4.86–5.70) → 02 @ 6.80–7.64 s, push-in 1.00→1.02 · <b>cut pada “secantik”</b> (5.70) → “secantik ni, tuan puan” (5.70–6.86) → 04 @ 1.00–2.16 s, push-in 1.04→1.12 + tajam ringan. Irama sepadan dengan struktur ayat: keseluruhan → butiran.</p></div>
<div class="opt"><h3>Opsyen C — Architectural Typography Reveal</h3><div class="grid">{fig(sh('C',5.2),'5.20 tajuk masuk')}{fig(sh('C',6.2),'6.20 tajuk penuh')}{fig(sh('A',6.2),'6.20 tanpa tajuk')}</div>
<p>Opsyen A + tajuk “ENGLISH STYLE” — Montserrat SemiBold 80 px, jarak huruf 0.26em, putih + garis kuning #FFC83D 90×5 px. Di langit (y 360–483, dalam zon selamat), tidak menutup seni bina. Masuk pada “English” (5.06 s) fade+naik 0.45 s, garis kuning terbuka dari tengah, keluar 6.52 s.<br>
<b>Risiko:</b> pertindihan dengan hook Text-Behind-Subject “ENGLISH STYLE” (0.15–3.8 s) dan caption pada ayat yang sama — mesej yang sama 3 kali dalam 7 s. Hanya disyorkan jika hook H2 tidak digunakan.</p>
<p>Mockup tipografi penuh: {img(sh('C',6.2),300)}</p></div></section>''')
P.append('''<section><h2>4. Timeline B-roll (Opsyen B)</h2><table>
<tr><th>Masa sumber</th><th>Dialog</th><th>Visual</th><th>Sumber klip</th><th>Rawatan</th></tr>
<tr><td>3.80–4.86</td><td>“…nampak lagi, tuan puan,”</td><td>Presenter</td><td>raw1</td><td>Clean cut (seperti diluluskan)</td></tr>
<tr><td>4.86–5.70</td><td>“rumah English Style”</td><td>Hero 2 gable</td><td>02 · 6.80–7.64</td><td>1.0×, push-in 1.00→1.02, padanan warna</td></tr>
<tr><td>5.70–6.86</td><td>“secantik ni, tuan puan.”</td><td>Detail tingkap arch</td><td>04 · 1.00–2.16</td><td>Push-in 1.04→1.12, tajam ringan, padanan warna</td></tr>
<tr><td>6.86 →</td><td>“Tak duk, tak duk…”</td><td>Presenter</td><td>raw1</td><td>Cut bersih kembali</td></tr></table>
<h3>Keserasian dengan elemen lain</h3><ul>
<li><b>Blueprint Opsyen B (18.55–24.58 s)</b> guna drone dari udara + tipografi “1,794 FT²”. B-roll ini paras tanah/low-angle, tiada drone, tiada tipografi — tiada pengulangan.</li>
<li><b>Hook H2 (0.15–3.8 s)</b> sudah memaparkan “ENGLISH STYLE” — sebab utama B dicadangkan tanpa tajuk.</li>
<li>Caption tengah kekal di atas B-roll (tidak ditunjukkan dalam preview ini).</li></ul></section>''')
P.append('''<section><h2>5. Perlu Keputusan Tuan</h2><ol class="k">
<li>Pilih opsyen: A, <b>B (disyorkan)</b> atau C.</li>
<li>Tajuk “ENGLISH STYLE”: tanpa tajuk (disyorkan kerana hook H2), atau guna versi C.</li>
<li>Kabel elektrik: jika tuan mahu klip 03 (pandangan keseluruhan + porch), kabel boleh cuba dibuang secara digital — perlu kelulusan kerana ia mengubah rupa footage.</li>
<li>Selepas lulus, B-roll diintegrasi ke timeline utama pada 4.86–6.86 s dalam render akhir.</li></ol></section>''')
css=open(S+'/raw1s/report.py').read().split("css='''")[1].split("'''")[0]
css+='''.grid{display:flex;flex-wrap:wrap;gap:10px}.grid figure{margin:0;max-width:180px}.opt{border:1px solid #e6e3da;border-radius:12px;padding:12px 14px;margin:14px 0}.rec{background:#fff8db;border-left:5px solid #FFC83D;padding:10px 14px;border-radius:8px}'''
open(OUT,'w').write(f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>English Style B-Roll — Analisis</title><style>{css}</style></head><body>{"".join(P)}</body></html>')
print('ok')
