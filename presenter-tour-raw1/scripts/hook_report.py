# Hook QC report (Bahasa Melayu).
import base64,io,sys,json
from PIL import Image
S=sys.argv[1]; OUT=sys.argv[2]; H=S+'/hook/'
def img(p,w=260,crop=None):
    im=Image.open(p).convert('RGB')
    if crop: im=im.crop(crop)
    im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=84)
    return f'<img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" width="{w}">'
fig=lambda p,c,w=240: f'<figure>{img(p,w)}<figcaption>{c}</figcaption></figure>'
fr=json.load(open(H+'frame.json')); ok='✅'
P=[]
P.append('''<header><div class="kick">MAHLIGAI IDAMAN · HOUSE TOUR WITH PRESENTER · OPENING HOOK — QC</div>
<h1>Hook “RUMAH ENGLISH STYLE / DI PASIR PUTEH?!” — Mockup, Preview &amp; Laporan QC</h1>
<p class="sub">Segmen 00:00–00:04 (tepat 4.00 s, 120 bingkai @30 fps), kelajuan 1.0×, audio presenter asal. Wording tidak diubah. Tiada muzik/SFX · tiada render akhir.</p></header>''')
P.append(f'''<section><h2>0. Ringkasan</h2><ul>
<li>Hook diletakkan dalam <b>ruang langit di atas bumbung</b> (y 327–450 px), tengah, Montserrat Black 66 px / 76 px (+15%).</li>
<li>Jarak minimum ke bumbung: <b>130 px</b> (bumbung naik dari y≈688 → 580 kerana kamera bergerak sepanjang 4 s). Jarak ke kepala presenter: ≥444 px. Tiada pertindihan dengan caption (1330–1460).</li>
<li>Kebolehbacaan: langit sangat cerah (awan putih, luminans ≈0.64), jadi bayang lembut diperlukan. Ditambah juga <b>penggelapan langit bergradien yang halus (−24% maks., tanpa tepi/kotak)</b> hanya semasa hook dipaparkan. Kontras sisi huruf: putih <b>5.0:1</b>, kuning <b>3.0:1</b> (≥3:1 untuk teks besar).</li>
<li>Animasi: pop-in halus (baris 1 pada 0.00 s, baris 2 pada 0.10 s), denyut kecil +4.5% pada baris kuning ketika presenter menyebut “Pasir Putih” (1.98 s), keluar bersih 3.46–3.90 s. <b>Hook boleh dibaca penuh 0.40–3.46 s (≈77% durasi).</b></li></ul></section>''')
P.append(f'''<section><h2>1. Mockup pada Bingkai Sebenar</h2><div class="grid">{fig(H+'mock_0.00.jpg','0.50 s · selepas pop-in')}{fig(H+'mock_final.jpg','2.07 s · rupa akhir dalam preview')}{fig(H+'mock_4.00.jpg','3.33 s · bumbung paling tinggi sebelum keluar')}</div>
<h3>Butiran 100%</h3><p>{img(H+'mock_final_crop.jpg',900)}</p></section>''')
P.append(f'''<section><h2>2. Saiz Fon, Kedudukan &amp; Zon Selamat</h2><div class="pair">{fig(H+'safezone_final.jpg','Semakan zon selamat',320)}<div><table>
<tr><th>Perkara</th><th>Nilai</th><th>Status</th></tr>
<tr><td>Fon</td><td>Montserrat Black (900), letter-spacing −0.005em, line-height 1.02</td><td>{ok}</td></tr>
<tr><td>Baris 1</td><td>RUMAH ENGLISH STYLE · 66 px · #FFFFFF · tinggi huruf 47 px · lebar 821 px (x 130–951)</td><td>{ok}</td></tr>
<tr><td>Baris 2</td><td>DI PASIR PUTEH?! · 76 px (+15.2%) · #FFC83D · tinggi huruf 54 px · lebar 714 px (x 184–898)</td><td>{ok}</td></tr>
<tr><td>Jarak baris</td><td>22 px antara baris (padat, seimbang)</td><td>{ok}</td></tr>
<tr><td>Saiz maksimum</td><td>Dihadkan oleh lebar baris 1: margin kiri 130 px / kanan 129 px. Lebih besar akan melepasi x 960 (ikon kanan TikTok)</td><td>{ok}</td></tr>
<tr><td>Zon atas UI (0–250)</td><td>Teks bermula y 327 — margin 77 px</td><td>{ok}</td></tr>
<tr><td>Cover thumbnail 3:4 (y 240–1680) &amp; 1:1 (y 420–1500)</td><td>Selamat untuk 3:4 / grid profil 9:16. <b>Grid 1:1 (FB/IG lama) memotong baris atas</b> — cadangkan cover berasingan jika perlu</td><td>⚠️</td></tr>
<tr><td>Bumbung</td><td>Bawah teks y 450 · bumbung tertinggi y 580 → jarak 130 px</td><td>{ok}</td></tr>
<tr><td>Presenter</td><td>Kepala tertinggi y 894 · jarak 444 px</td><td>{ok}</td></tr>
<tr><td>Caption presenter</td><td>Zon caption 1330–1460 · tiada pertindihan</td><td>{ok}</td></tr>
<tr><td>Kotak / sempadan</td><td>Tiada</td><td>{ok}</td></tr></table></div></div></section>''')
P.append(f'''<section><h2>3. Animasi (4.00 s)</h2><p>{img(H+'story_final.jpg',960)}</p><table>
<tr><th>Masa</th><th>Baris 1 (putih)</th><th>Baris 2 (kuning)</th><th>Dialog</th></tr>
<tr><td>0.00–0.34</td><td>Pop-in: skala 0.86→1.0 (ease-out-back, lajak 1.2), fade-in, naik 10 px</td><td>—</td><td>“Abang duk…”</td></tr>
<tr><td>0.10–0.50</td><td>Penuh</td><td>Pop-in lebih kuat: skala 0.78→1.0 (lajak 1.7) — hierarki</td><td>“…gimari-gimari”</td></tr>
<tr><td>0.50–3.46</td><td>Statik, boleh dibaca</td><td>Statik; denyut +4.5% pada 1.98–2.34 s</td><td>“kawasan <b>Pasir Putih</b> ni, tuan puan. Tak duk…”</td></tr>
<tr><td>3.46–3.90</td><td>Keluar: fade, skala →0.96, naik 14 px</td><td>Sama, mula 3.54 (stagger)</td><td>“…nampak”</td></tr>
<tr><td>3.90–4.00</td><td colspan=2>Bersih — bingkai sedia untuk segmen seterusnya</td><td></td></tr></table>
<p>Gred langit (penggelapan gradien) fade-in/out bersama teks supaya tiada perubahan pendedahan mendadak.</p></section>''')
P.append(f'''<section><h2>4. Laporan QC Kreatif &amp; Teknikal</h2><table>
<tr><th>Semakan</th><th>Keputusan</th><th>Status</th></tr>
<tr><td>Wording</td><td>RUMAH ENGLISH STYLE / DI PASIR PUTEH?! — tepat seperti diluluskan</td><td>{ok}</td></tr>
<tr><td>Durasi</td><td>4.000 s video · 4.000 s audio · 120 bingkai · 30 fps</td><td>{ok}</td></tr>
<tr><td>Speed ramp</td><td>Tiada (1.0×) — bingkai sumber 0–4 s</td><td>{ok}</td></tr>
<tr><td>Audio</td><td>Suara presenter asal, tidak diubah (preview: fade 0.1 s di hujung kerana fail berhenti pada 4.0 s; dalam video penuh audio berterusan)</td><td>{ok}</td></tr>
<tr><td>Kontras</td><td>Putih 4.9–5.2:1 · kuning 3.0:1 (sisi huruf, bingkai 0.5–3.5 s)</td><td>{ok}</td></tr>
<tr><td>Resolusi / codec preview</td><td>1080×1920 · H.264 CRF 16 · AAC 192k</td><td>{ok}</td></tr>
<tr><td>Muzik / SFX</td><td>Tiada</td><td>{ok}</td></tr>
<tr><td>Ejaan vs sebutan</td><td>Presenter menyebut “Pasir Putih”; hook guna ejaan rasmi “PUTEH” (diluluskan). Caption pada 1.98–2.62 s perlu konsisten — cadangan: caption juga “Pasir Puteh”</td><td>⚠️</td></tr>
<tr><td>Bingkai 0.00 s</td><td>Teks baru mula muncul (legap ≈0). Untuk thumbnail/cover, guna bingkai ≥0.5 s atau cover statik</td><td>ℹ️</td></tr>
<tr><td>Hook lama H2 (Text-Behind-Subject)</td><td>Digantikan oleh hook ini</td><td>ℹ️</td></tr></table></section>''')
P.append('''<section><h2>5. Kesinambungan dengan Arah yang Telah Ditetapkan</h2><ul>
<li>Presenter clean cut, caption tengah, B-roll English Style (4.86–6.86 s), drone + blueprint Opsyen B (18.55–24.58 s), speed ramp 13 ruang, nama &amp; dimensi bilik yang disahkan — semuanya dikekalkan.</li>
<li>Identiti tipografi konsisten: putih + kuning #FFC83D. Hook guna Montserrat Black; overlay bilik guna Poppins/Montserrat ExtraBold.</li>
<li>B-roll bermula 4.86 s — 0.96 s selepas hook tamat sepenuhnya (3.90 s). Tiada pertindihan.</li>
<li>Kerana tajuk hook sudah menyebut “ENGLISH STYLE”, cadangan B-roll Opsyen B <b>tanpa tajuk</b> masih yang terbaik.</li></ul></section>''')
P.append('''<section><h2>6. Perlu Kelulusan Tuan</h2><ol class="k"><li>Kedudukan &amp; saiz hook (langit, 66/76 px).</li><li>Penggelapan langit gradien yang halus — kekal, atau bayang sahaja (kontras kuning turun ke ≈1.5:1)?</li><li>Denyut kecil pada “DI PASIR PUTEH?!” ketika disebut — kekal atau buang?</li><li>Ejaan caption “Pasir Puteh”.</li></ol></section>''')
css=open(S+'/raw1s/report.py').read().split("css='''")[1].split("'''")[0]
css+='''.grid{display:flex;flex-wrap:wrap;gap:12px}.grid figure,.pair figure{margin:0}.pair{display:flex;gap:16px;align-items:flex-start}.pair>figure{flex:0 0 320px;max-width:320px}.pair>div{flex:1;min-width:0}'''
open(OUT,'w').write(f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Hook — QC</title><style>{css}</style></head><body>{"".join(P)}</body></html>')
print('ok')
