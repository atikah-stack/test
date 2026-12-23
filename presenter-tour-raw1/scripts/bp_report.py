# Blueprint Reveal proposal report (Bahasa Melayu), self-contained HTML.
import base64,io,sys,json
from PIL import Image
S=sys.argv[1]; OUT=sys.argv[2]; D=S+'/drone/'
def img(p,w=260,crop=None):
    im=Image.open(p).convert('RGB')
    if crop: im=im.crop(crop)
    im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=82)
    return f'<img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" width="{w}">'
def svgimg(p,w=300): return f'<img src="data:image/svg+xml;base64,{base64.b64encode(open(p,"rb").read()).decode()}" width="{w}" style="background:#22303c;border-radius:8px">'
V='<span class="v">✅ Disahkan</span>'; A='<span class="q">⚠️ Perlu pengesahan</span>'
tr=json.load(open(D+'t/track.json'))['M']
P=[]
P.append(f'''<header><div class="kick">MAHLIGAI IDAMAN · HOUSE TOUR WITH PRESENTER · TAMBAHAN FASA 1</div><h1>Architectural Blueprint Reveal — Analisis &amp; 3 Arah Visual</h1>
<p class="sub">Aset: drone <b>dji_fly_…_d_logm</b> · pelan lantai <b>IMG_4227</b> (rujukan geometri) · <b>IMG_4229</b> (rujukan gaya sahaja). Fail asal tidak diubah · tiada render akhir · tiada muzik/SFX · belum diintegrasi ke timeline utama.</p>
<p class="legend">{V} = diukur terus daripada fail &nbsp;·&nbsp; {A} = andaian / perlu tuan sahkan</p></header>''')
P.append(f'''<section><h2>0. Ringkasan</h2><ul>
<li><b>Klip drone hanya 2.75 s</b> (69 bingkai) {V} — lebih pendek daripada dialog spesifikasi (≈6 s). Penyelesaian preview: <b>slow-motion 0.45× dengan interpolasi gerakan</b> (motion-compensated) → 6.03 s, licin tanpa ghosting ketara. Jika ada klip drone asal yang lebih panjang, ia lebih baik (K-1).</li>
<li><b>D-Log M disahkan</b> — nama fail + profil data rata (tepu median 0.18, puncak cahaya ≈0.80) {V}. Gred pembetulan anggaran (bukan LUT rasmi DJI) digunakan dalam preview.</li>
<li><b>Pelan lantai dibina semula sebagai SVG vektor bersih</b> — geometri diselaraskan terus atas lukisan asal (lihat semakan tindihan).</li>
<li>3 arah visual siap dengan mockup, storyboard dan motion preview 8.15 s. <b>Cadangan: Opsyen B</b>.</li>
<li>Sebutan sebenar presenter: <b>“seribu tujuh ratus sembilan puluh empat kaki persegi”</b> (19.54–21.32 s) — membetulkan bacaan Whisper awal “1,700 m2” dalam laporan Fasa 1.</li></ul></section>''')
# ---- 1 assets
P.append(f'''<section><h2>1. Analisis Aset</h2>
<h3>1a. Footage drone {V}</h3><table>
<tr><th>Perkara</th><th>Dapatan</th></tr>
<tr><td>Fail</td><td>MOV · HEVC Main 10 · 4:2:0 10-bit · <b>1214×2160</b> (9:16 menegak) · 25 fps · 69 bingkai · <b>2.75 s</b> · 10.7 Mbps · DJI Air 3S · tiada audio</td></tr>
<tr><td>Profil warna</td><td><b>D-Log M</b>: nama fail “d_logm”, kontras sangat rendah, tepu median 0.18, highlight maks ≈0.80 sebelum gred. Metadata ditag BT.709 (tag eksport, bukan lengkung sebenar).</td></tr>
<tr><td>Gerakan kamera</td><td>Push-in perlahan + gerak sisi ke kanan (orbit kecil). Penjejakan ciri: rumah membesar <b>1.00→1.28×</b>, putaran −1.0°, pusat rumah bergerak ≈ −24/+17 px sepanjang klip. Stabil, tiada goncangan.</td></tr>
<tr><td>Bingkai rumah (output 1080×1920)</td><td>Bumbung atas y≈750 (awal) → ≈690 (akhir); pagar bawah y≈1320 → ≈1490. Rumah dilihat dari depan-kiri: fasad depan (porch gable) menghadap kamera, sisi kiri kelihatan.</td></tr>
<tr><td>Ruang negatif</td><td>Langit y 0–360 + pokok y 360–700 di atas rumah → <b>zon pelan: y ≈ 190–715</b>. Tanah/pagar di bawah → <b>zon spesifikasi: y ≈ 1378–1535</b>.</td></tr>
<tr><td>Segmen dipilih</td><td><b>Seluruh klip 0.00–2.75 s</b> (tiada pilihan lain — klip terlalu pendek untuk dipotong). Diregang 2.25× → 181 bingkai @30 fps.</td></tr></table>
<div class="grid"><figure>{img(D+"t/grade_before.jpg",230)}<figcaption>Asal D-Log M</figcaption></figure><figure>{img(D+"t/grade_after.jpg",230)}<figcaption>Gred anggaran → Rec.709</figcaption></figure>
<figure style="max-width:520px"><figcaption><b>Gred:</b> lengkung ton monotonik (PCHIP) dari profil log ke paparan, tepu ×1.32 (luma dikekalkan), sedikit kehangatan (+1.2% R/−1.2% B). Warna langit, daun dan cat krim rumah kembali semula jadi tanpa “HDR look”. <br><br>{A} Untuk produksi akhir, disyorkan <b>LUT rasmi DJI D-Log M → Rec.709</b> (jika tuan/editor ada) — kemudian ditala ringan. Gred di sini hanya untuk penilaian.</figcaption></figure></div>
<h3>1b. Pelan lantai IMG_4227 {V}</h3>
<p>Lukisan teknikal 1320×1817 px. Skala diambil daripada dimensi 5′ di Family Area (125 px) → <b>≈25 px = 1 kaki</b>. Ruang yang dikenal pasti: Master Bedroom (+ Bath 1 en-suite), Bedroom 2, 3, 4, Bath 2, Bath 3, Wash, Kitchen, Dining Area, Balcony, Living Area, Family Area, Porch — <b>4 bilik tidur + 3 bilik air</b>, selaras dengan dialog.</p>
<p class="warn">⚠️ Lukisan <b>tidak</b> menyatakan jumlah keluasan. Ukuran kasar dari skala lukisan: ≈1,475 kps (dalam dinding luar) / ≈1,700 kps (termasuk porch). Angka <b>1,794 kps</b> diambil daripada dialog presenter &amp; arahan tuan — perbezaan mungkin kerana asas pengiraan berbeza (cth. termasuk anjung/cucur atap). Mohon sahkan (K-2). Angka tidak diubah.</p>
<p><b>Pelan juga menjawab beberapa soalan K Fasa 1:</b> bilik pink besar = Master Bedroom dengan Bath 1 en-suite ✔ · ruang 146–151 s = Wash ✔ · rumah mempunyai <b>Balcony</b> antara dapur dan ruang tamu (belum dikenal pasti dalam tour).</p>
<h3>1c. Rujukan gaya IMG_4229 (gaya sahaja — susun atur TIDAK digunakan)</h3>
<p>Ciri gaya dikekalkan: garisan dinding putih tebal, perabot/fikstur garisan nipis, label huruf besar berjarak, pelan “terapung” di separuh atas bingkai, latar langit biru-kelabu lembut, rumah sebenar di bawah. Tiada neon, glow berat atau HUD.</p></section>''')
# ---- 2 plan
P.append(f'''<section><h2>2. Pelan Lantai Bersih (SVG Vektor)</h2>
<div class="grid"><figure>{img(D+"dl/plan.jpg",300,(188,172,1148,1582))}<figcaption>Asal IMG_4227 (dipangkas)</figcaption></figure>
<figure>{img(D+"t/ov_check.png",300)}<figcaption>Semakan ketepatan: vektor (merah jambu) ditindih atas lukisan asal</figcaption></figure>
<figure>{img(D+"t/fp_dark.png",300)}<figcaption>Pelan bersih (putih, latar lutsinar — dipapar atas latar gelap)</figcaption></figure></div>
<table><tr><th>Dibuang</th><th>Dikekalkan</th></tr>
<tr><td>Garisan longkang &amp; kecerunan, penanda keratan A/B, kod pintu/tingkap (D1–D4, W1–W8), aras lantai (FL), “TILES”, dimensi pembinaan, paip/tap/gt/ft, kebuk pemeriksaan, garisan grid, simbol luaran</td>
<td>Dinding luar (ketebalan sebenar), dinding dalaman, bukaan pintu + ayunan pintu (garis putus), 15 tingkap (garisan kaca), pintu gelangsar balkoni, tangga masuk, tiang porch, kaunter dapur + sinki + hob, WC &amp; sinki bilik air, label 14 ruang</td></tr></table>
<p class="small">Kaedah: garisan dinding dikesan secara automatik (morfologi garisan panjang), kedudukan tingkap diukur daripada perbezaan ketebalan garisan (dinding = garisan hitam tebal, tingkap = garisan nipis bertetas), kemudian setiap elemen disemak dengan tindihan. Ketepatan ≈ ±3 px (≈ ±1.5 inci). Fikstur dipermudah (bukan simbol asal). Fail: <code>PELAN_LANTAI_BERSIH_putih_transparent.svg</code>.</p></section>''')
# ---- 3 sync
P.append('''<section><h2>3. Penyelarasan Dialog (masa sumber presenter)</h2>
<p>Masa perkataan daripada Whisper large-v3 (pusingan dengan petunjuk ayat spesifikasi; ketepatan ≈ ±0.1–0.2 s) {V}. Video preview bermula pada sumber 17.25 s.</p>
<table><tr><th>Masa sumber</th><th>Masa preview</th><th>Dialog</th><th>Visual</th></tr>
<tr><td class="t">17.25–18.55</td><td class="t">0.00–1.30</td><td>“…rumah di belakang abang ni”</td><td>Presenter (A-roll)</td></tr>
<tr><td class="t">18.55–18.75</td><td class="t">1.30–1.50</td><td>— (sebelum “berkeluasan” 18.68)</td><td>Dissolve 0.2 s → drone. Kapsyen disembunyikan sepanjang drone (spesifikasi menggantikan).</td></tr>
<tr><td class="t">18.60–19.15</td><td class="t">1.35–1.90</td><td>“berkeluasan…”</td><td>Haze langit lembut masuk (0.55 s)</td></tr>
<tr><td class="t">19.54–20.70</td><td class="t">2.29–3.45</td><td>“seribu tujuh ratus…”</td><td>Garis luar bangunan dilukis (A/B 1.2 s, C 1.5 s); C: angka mula mengira 1,000→</td></tr>
<tr><td class="t">20.30–21.30</td><td class="t">3.05–4.05</td><td>“…sembilan puluh empat”</td><td>Dinding dalaman dilukis</td></tr>
<tr><td class="t">20.85–21.25</td><td class="t">3.60–4.00</td><td>“…empat” (21.22–21.32)</td><td><b>1,794 FT²</b> muncul (A/B) · C: kiraan mendarat tepat 1,794 pada 21.32</td></tr>
<tr><td class="t">20.90–21.65</td><td class="t">3.65–4.40</td><td>“kaki persegi”</td><td>Pintu, tingkap, fikstur fade-in; label ruang</td></tr>
<tr><td class="t">22.34–22.95</td><td class="t">5.09–5.70</td><td>“<b>empat bilik tidur</b>”</td><td>Master → Bedroom 2 → 3 → 4 diserlah (selang 0.13 s) + ikon &amp; “4 Bilik Tidur”</td></tr>
<tr><td class="t">23.24–23.85</td><td class="t">5.99–6.60</td><td>“<b>tiga bilik air</b>”</td><td>Bath 1 → 2 → 3 diserlah + ikon &amp; “3 Bilik Air”</td></tr>
<tr><td class="t">24.27–24.58</td><td class="t">7.02–7.33</td><td>“tuan puan”</td><td>Overlay fade keluar + dissolve 0.2 s ke presenter</td></tr>
<tr><td class="t">24.58–25.40</td><td class="t">7.33–8.15</td><td>“di mana dia berkonsepkan…”</td><td>Presenter (A-roll)</td></tr></table></section>'''.replace('{V}',V))
# ---- 4 options
def opt(code,title,mock,rows,storyfile,why,star=''):
    return f'''<div class="opt"><h3>{code} — {title} {star}</h3><div class="pair"><figure>{img(mock,300)}<figcaption>Mockup bingkai drone sebenar (bingkai 170 / sumber drone 2.58 s)</figcaption></figure>
<div><table class="spec">{"".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k,v in rows)}</table><p><b>Justifikasi:</b> {why}</p><p class="small">Motion preview: <code>{storyfile}</code></p></div></div>
<div class="story">{"".join(f'<figure>{img(D+f"t/sb_{code[-1]}_{t}.png",120)}<figcaption>{t} s</figcaption></figure>' for t in ["1.0","2.4","3.3","4.4","5.6","7.0"])}</div></div>'''
common=[('Tipografi','<b>1,794 FT²</b> — Montserrat ExtraBold 84 px, #F2DB6F; “FT²” 50%.<br><b>4 Bilik Tidur | 3 Bilik Air</b> — Poppins SemiBold 40 px putih + ikon Lucide (bed-double, bath) 42 px, pembahagi 2 px. Tengah, tanpa kotak, bayang lembut.'),
 ('Label pelan','Poppins SemiBold, huruf besar, jarak 2; ≈14 px pada skrin (bilik air 11 px)')]
P.append('<section><h2>4. Tiga Arah Visual</h2>')
P.append(opt('Opsyen A','Floating Architectural Blueprint',D+'t/mock_A.png',[
 ('Posisi &amp; skala','Pelan rata, tengah: lebar 330 px, tinggi 485 px; bawah pelan 38 px di atas bumbung (y≈227–712 awal). Mengikut bumbung (X 50%, Y 80% daripada gerakan rumah) supaya kekal terapung &amp; tidak menindih rumah.'),
 ('Spesifikasi','y 1378–1535, tengah, di atas tanah/pagar'),
 ('Latar','Haze biru-kelabu (rgb 22,36,52) 36% di atas → 0 pada y 780; gradien gelap 38% di bawah untuk teks'),
 ('Animasi','Garis luar (1.2 s, ease-in-out) → dinding dalam (1.0 s) → pintu/tingkap/fikstur (0.75 s) → semua label (0.5 s); angka pop 92→100%'),
 ('Highlight','Tiada')]+common,'MOTION_Blueprint_OpsyenA.mp4','Paling hampir dengan rujukan IMG_4229; bersih &amp; mudah dibaca. Kurang “cerita” kerana bilik tidak diserlah ketika disebut.'))
P.append(opt('Opsyen B','Blueprint with Room Highlight',D+'t/mock_B.png',[
 ('Posisi &amp; skala','Sama seperti A'),('Spesifikasi','Sama seperti A'),
 ('Animasi','Seperti A; label ruang lain dimalapkan 55%. Pada “empat bilik tidur”: isi #F2DB6F 26% + garis tepi emas dilukis keliling bilik (0.6 s) + denyut lembut; pada “tiga bilik air”: isi putih-ais 30% + garis tepi putih. Label bilik diserlah naik ke 98%.'),
 ('Highlight','Bilik tidur = emas #F2DB6F · Bilik air = putih/ais #EAF3FA (beza tanpa neon)')]+common,'MOTION_Blueprint_OpsyenB.mp4','Setiap visual mengikut ayat presenter — penonton <i>nampak</i> 4 bilik &amp; 3 bilik air ketika didengar. Kekal bersih, kekal dalam ruang negatif, paling informatif.','⭐ Disyorkan'))
P.append(opt('Opsyen C','Cinematic Architectural Reveal',D+'t/mock_C.png',[
 ('Posisi &amp; skala','Pelan 3D perspektif: lebar 640 px, rotateX 46° + rotateZ 12° (tepi depan selari arah pagar/fasad), pusat (540,430). Parallax lebih kuat: X 60%, Y 80%, skala 45% daripada push-in drone; pelan “turun” 50 px ke kedudukan.'),
 ('Spesifikasi','“KELUASAN BINAAN” (Poppins SemiBold 20, jarak .42em) + angka <b>mengira 1,000 → 1,794</b> selari dengan sebutan (19.54–21.32 s); y 1352–1535'),
 ('Animasi','Garis luar 1.5 s → dalam 1.0 s → butiran; bilik tidur/air diserlah dengan garis tepi dilukis (isi 14%)'),
 ('Highlight','Garis tepi sahaja (lebih halus)')]+common,'MOTION_Blueprint_OpsyenC.mp4','Paling sinematik &amp; terasa “bersatu” dengan rumah. Tetapi label condong lebih sukar dibaca pada skrin telefon, dan kiraan nombor lebih “iklan”.'))
P.append('''<p class="rec"><b>Cadangan: Opsyen B.</b> Berdasarkan footage sebenar: ruang negatif di atas rumah sempit (≈525 px) — pelan rata B memberi bacaan paling jelas dalam ruang itu, highlight bilik mengikut dialog dengan tepat, dan gaya paling hampir dengan rujukan. Pilihan tambahan: ambil <i>kiraan nombor</i> dari C untuk B (K-5).</p></section>''')
# ---- 5 issues & K
P.append('''<section><h2>5. Isu Teknikal &amp; Penyelesaian</h2><table>
<tr><th>Isu</th><th>Penyelesaian</th></tr>
<tr><td>Klip drone 2.75 s vs dialog ≈6 s</td><td>Slow-motion 0.45× dengan interpolasi gerakan (ffmpeg minterpolate MCI/AOBMC). Bingkai interpolasi disemak — tiada koyakan pada pagar/bumbung; wayar elektrik nipis mungkin sedikit lembut. Alternatif: klip asal lebih panjang.</td></tr>
<tr><td>25 fps drone vs 30 fps output</td><td>Diselesaikan oleh interpolasi yang sama (tiada judder).</td></tr>
<tr><td>Log footage</td><td>Gred anggaran; LUT rasmi DJI disyorkan untuk akhir.</td></tr>
<tr><td>Ruang negatif terhad (pokok di belakang)</td><td>Haze biru-kelabu lembut 36% untuk kontras garisan putih; pelan dijejak mengikut bumbung supaya tidak menindih rumah.</td></tr>
<tr><td>Teks spesifikasi y 1378–1535</td><td>Sedikit di bawah zon konservatif 1470 tetapi dalam zon selamat TikTok/Reels biasa; jika mahu lebih selamat, kecilkan ke 1 baris (y 1378–1470).</td></tr>
<tr><td>Kapsyen dialog</td><td>Disembunyikan sepanjang drone (18.55–24.58 s) — tipografi spesifikasi menggantikannya; elak bertindih.</td></tr></table></section>''')
P.append('''<section><h2>6. Untuk Pengesahan Tuan</h2><ol class="k">
<li>Ada klip drone asal yang lebih panjang (sebelum dipotong)? Jika ya, slow-mo boleh dikurangkan/dielakkan.</li>
<li>Angka <b>1,794 kps</b> betul (lukisan tidak nyatakan jumlah; ukuran kasar ≈1,475–1,700)?</li>
<li>Pilihan opsyen: A / <b>B (disyorkan)</b> / C.</li>
<li>Paparan “FT²” (seperti arahan) atau “KPS / kaki persegi”?</li>
<li>Kiraan nombor 1,000→1,794 (dari C) — mahu dalam B?</li>
<li>Warna highlight: bilik tidur emas + bilik air putih-ais — setuju?</li>
<li>Gred warna: guna anggaran ini atau ada LUT rasmi DJI?</li>
<li>Selepas lulus: integrasi ke timeline utama pada 18.55–24.58 s sumber (menggantikan visual presenter, audio presenter dikekalkan).</li></ol></section>''')
css=open(S+'/raw1s/report.py').read().split("css='''")[1].split("'''")[0]
css+='''.opt{border:1px solid #e6e3da;border-radius:12px;padding:12px 14px;margin:14px 0}.opt .pair{display:flex;gap:16px;align-items:flex-start}.opt .pair>figure{max-width:300px;flex:0 0 300px}.grid figure{max-width:300px}.story{display:flex;gap:6px;margin-top:10px}.story figure{max-width:120px}
.rec{background:#fff8db;border-left:5px solid #F2DB6F;padding:10px 14px;border-radius:8px}'''
open(OUT,'w').write(f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Blueprint Reveal — Cadangan</title><style>{css}</style></head><body>{"".join(P)}</body></html>')
print('ok')
