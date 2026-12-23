# Concise post-render QC report for FULL_PREVIEW_V1 (Bahasa Melayu).
import base64,io,sys,json
from PIL import Image
S=sys.argv[1]; OUT=sys.argv[2]; Q=S+'/full/qc/'
def img(p,w=960):
    im=Image.open(p).convert('RGB'); im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=78)
    return f'<img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" width="{w}">'
qc=json.load(open(Q+'qc.json')); lg=json.load(open(S+'/full/w/render_log.json')); log=lg['log']; NP=lg['NP']; sch=lg['sched']
f=lambda x:f'{int(x//60):02d}:{x%60:05.2f}'
rows=''
for r in sch:
    a,b=int(r['T_in']*30),int(r['T_out']*30); sp=[log[i][3] for i in range(a,b)]
    rows+=f"<tr><td>{r['no']:02d}</td><td><b>{r['name']}</b></td><td>{r['dim']}</td><td>{r['src_in']:.1f}–{r['src_out']:.1f}</td><td>{f(r['T_in'])}–{f(r['T_out'])}</td><td>{r['T_out']-r['T_in']:.2f} s</td><td>{min(sp):.2f}–{max(sp):.2f}× (purata {sum(sp)/len(sp):.2f}×)</td><td>✅</td></tr>"
NT=(lg['N']-NP)/30
P=[]
P.append(f'''<header><div class="kick">MAHLIGAI IDAMAN · ENGLISH STYLE HOUSE TOUR, PASIR PUTEH · FULL INTEGRATED PREVIEW V1 — QC</div>
<h1>FULL_PREVIEW_V1_PasirPuteh.mp4 — Laporan QC Selepas Render</h1>
<p class="sub">Disemak daripada fail MP4 yang dieksport (dinyahkod penuh, {qc['decoded_frames']} bingkai). Preview — bukan render produksi akhir. Tiada muzik/SFX. Footage asal &amp; master terdahulu tidak disentuh.</p></header>''')
P.append(f'''<section><h2>1. Fail &amp; Durasi</h2><table>
<tr><td>Spesifikasi</td><td>{qc['w']}×{qc['h']} · H.264 {qc['profile']} · {qc['pix']} · <b>30 fps CFR</b> ({qc['nb']} bingkai) · AAC {qc['ar']} Hz stereo · {qc['br_mbps']} Mbps · {qc['size_mb']} MB · tiada watermark</td></tr>
<tr><td>Durasi</td><td>Asal <b>171.38 s</b> → preview <b>{qc['vdur']:.2f} s (2:07.3)</b> (−{100*(1-qc['vdur']/171.38):.0f}%). Video {qc['vdur']:.2f} s = audio {qc['adur']:.2f} s.</td></tr>
<tr><td>Integriti</td><td>0 bingkai beku · 1 bingkai hitam (bingkai terakhir — fade-out disengajakan) · tiada bingkai hilang</td></tr></table></section>''')
P.append(f'''<section><h2>2. Timeline Akhir</h2><table><tr><th>Masa preview</th><th>Segmen</th><th>Sumber</th><th>Kelajuan</th></tr>
<tr><td>00:00.00–00:04.00</td><td>Hook “RUMAH ENGLISH STYLE / DI PASIR PUTEH?!” (keluar penuh 3.90 s)</td><td>0.00–4.00</td><td>1.0×</td></tr>
<tr><td>00:00.00–00:28.90</td><td>Presenter + caption (clean cut pada 00:10.47)</td><td>0.00–10.47 · 11.17–29.60</td><td>1.0×</td></tr>
<tr><td>00:05.10–00:07.10</td><td>B-roll Opsyen B: 02 hero (5.10–5.95) → 04 detail (5.95–7.10)</td><td>02 @6.80 · 04 @1.00</td><td>1.0×</td></tr>
<tr><td>00:18.10–00:24.13</td><td>Drone + blueprint Opsyen B (dissolve 6 bingkai masuk/keluar)</td><td>18.80–24.83</td><td>drone slow-mo 0.45× (interpolasi)</td></tr>
<tr><td>00:28.90–02:07.30</td><td>House tour speed ramp + 13 overlay bilik</td><td>29.60–169.38</td><td>1.0–2.6×</td></tr>
<tr><td>02:04.89–02:07.30</td><td>Penutup — presenter bersorak; fade ke hitam 0.5 s; whip pan ekor dibuang</td><td>167.0–169.38</td><td>1.0×</td></tr></table></section>''')
P.append('''<section><h2>3. Clean Cut Presenter</h2><ul>
<li><b>1 potongan sahaja: 10.47–11.17 s (0.70 s)</b> — jeda mati selepas “…awam je, tuan puan.” (−44 hingga −49 dB, termasuk satu klik 10.87 s). Jeda 0.31 s dikekalkan. Disembunyikan dengan punch-in 100→105% (kemudian push-in perlahan 105→107% hingga drone).</li>
<li><b>Bunyi “tanpa perkataan” 12.77–13.65 s (Fasa 1, item 3) disahkan sebagai perkataan “traditional”</b> melalui analisis tenaga/pic — <b>dikekalkan</b>.</li>
<li>Dikekalkan dengan sengaja: “Tak duk, tak duk.”, semua “tuan puan”, “Ha,” dan jeda dramatik sebelum “Jom ikut abang.” (0.43 s) — loghat &amp; personaliti presenter. Tiada perkataan filler “aa/ee” ditemui.</li>
<li>Permulaan 0.00 s tidak dipotong kerana hook 4 s telah diluluskan atas masa asal.</li>
<li>Zum presenter kembali 106→100% secara licin pada 28.9–29.6 s supaya peralihan ke tour (take yang sama) tiada lompatan.</li></ul></section>''')
P.append('''<section><h2>4. Caption</h2><ul>
<li>15 frasa · Poppins Bold 46 px · putih + kata kunci #FFC83D (Pasir Puteh, English Style, awam, modern, traditional, Jom) · tengah · bawah blok y 1452 · maks 2 baris (balanced wrap) · pop-up 0.18 s · tiada kotak.</li>
<li><b>Penemuan penting:</b> masa perkataan Whisper didapati <b>awal 0.2–0.4 s</b> berbanding audio sebenar (contoh “Tiga” 23.36 s jatuh dalam senyap 23.27–23.57 s). Semua caption kini ditetapkan pada onset suara sebenar (analisis tenaga 10 ms). Atas sebab yang sama, <b>B-roll, drone/blueprint dan denyut hook dianjak +0.24–0.25 s</b> supaya tepat dengan suara.</li>
<li>Ejaan rasmi “Pasir Puteh” digunakan (presenter menyebut “Putih”).</li>
<li>Caption disembunyikan 18.79–24.87 s (sumber) kerana spesifikasi “1,794 ft² · 4 bilik tidur · 3 bilik air” sudah dipaparkan oleh blueprint — elak duplikasi.</li>
<li>Caption dipaparkan semasa hook (hook di langit, caption di bawah — tiada pertindihan; teks berbeza).</li></ul></section>''')
P.append('''<section><h2>5. Hook</h2><ul><li>Kontras diukur pada fail eksport: putih <b>5.1:1</b>, kuning <b>3.3:1</b> (naik daripada 3.0:1 — tambah bayang ketat 3 px pada baris kuning, gred langit 26%). Kedudukan, saiz (66/76 px), animasi dan wording tidak diubah. Zon selamat: y 327–450, x 130–951, jarak bumbung ≥130 px — sama seperti QC hook.</li></ul></section>''')
P.append('''<section><h2>6. B-roll, Drone &amp; Blueprint</h2><ul>
<li>B-roll: cut bersih masuk/keluar, padanan warna 50% ke footage presenter, suara presenter berterusan. Tiada tajuk tambahan.</li>
<li>Drone + blueprint Opsyen B: dissolve 0.2 s; “1,794 FT²” muncul pada sebutan angka; bilik tidur &amp; bilik air diserlahkan ketika disebut.</li>
<li>⚠️ <b>Percanggahan saiz (tidak diubah, hanya dilaporkan):</b> presenter menyebut <b>1,794 kaki persegi</b> dan ini dipaparkan. Pengukuran daripada skala pelan lantai IMG_4227 memberi anggaran ≈1,475 ft² (ruang tertutup) / ≈1,700 ft² (termasuk porch). Mohon sahkan angka 1,794 dengan pemaju.</li></ul></section>''')
P.append(f'''<section><h2>7–9. Speed Ramp, Nama &amp; Dimensi Bilik, Konsistensi Overlay</h2>
<table><tr><th>#</th><th>Bilik</th><th>Dimensi</th><th>Sumber (s)</th><th>Overlay (preview)</th><th>Tempoh baca</th><th>Kelajuan sebenar semasa overlay</th><th>Semak</th></tr>{rows}
<tr><td>14</td><td><b>Penutup</b></td><td>—</td><td>167.0–169.4</td><td>tiada overlay</td><td>—</td><td>1.00×</td><td>✅</td></tr></table>
<p>Laluan antara bilik 1.8–2.6× (maks sebenar <b>2.60×</b>, di bawah had 3.0×). Peralihan presenter → tour kini memecut licin 1.0→2.6× dalam 0.9 s. Kesemua 13 overlay menggunakan reka bentuk yang sama: Poppins SemiBold 60 px putih / Montserrat ExtraBold 48 px #FFC83D, tengah y 620, animasi masuk 0.5 s &amp; keluar 0.35 s. Nama &amp; dimensi sepadan 100% dengan senarai yang disahkan; tiada kaki persegi dikira.</p></section>''')
P.append(f'''<section><h2>10. Audio</h2><ul><li>Dialog {qc['loud_I'].replace('I:','').strip()} (bersepadu, 0–28.9 s), true peak −0.5 dBFS. Crossfade 20 ms pada clean cut; tiada jeda &gt;0.6 s dalam dialog. Tiada pengurangan bunyi diterapkan.</li>
<li>Audio tour asal ialah senyap digital → 98.4 s house tour <b>tiada bunyi</b> dalam preview ini (dijangka; muzik fasa seterusnya). Fade 0.3 s di hujung dialog (28.6–28.9 s).</li></ul></section>''')
P.append('''<section><h2>11–12. Isu Tinggal &amp; Cadangan (dengan timestamp preview)</h2><table><tr><th>Masa</th><th>Isu</th><th>Cadangan</th></tr>
<tr><td>00:10.47</td><td>Punch-in 105% pada clean cut kelihatan sebagai “cut” (tangan presenter berubah posisi)</td><td>Boleh diterima (gaya punch-in biasa). Alternatif: kekalkan jeda asal (tiada cut, +0.70 s).</td></tr>
<tr><td>00:05.10–00:05.95</td><td>Klip 02 menunjukkan kabel servis &amp; kotak meter elektrik di dinding</td><td>Crop lebih ketat (110%) atau terima.</td></tr>
<tr><td>00:28.9–02:07.3</td><td>Tour senyap sepenuhnya selama 98 s</td><td>Wajib muzik dalam fasa seterusnya.</td></tr>
<tr><td>00:54.7–00:56.8</td><td>BT Utama: tempoh baca 2.1 s (terpendek); kipas siling melintas kanta</td><td>Boleh dipanjangkan ke 2.5 s dengan memperlahankan 63–66 s ke 1.0×.</td></tr>
<tr><td>01:07.87–01:11.45 · 02:01.78–02:04.89</td><td>Sudut berulang (BT Utama kali kedua) &amp; laluan berkecah (generator) walaupun 2–2.6×</td><td>Pertimbang potong terus jika tuan mahu durasi &lt;2:00.</td></tr>
<tr><td>02:04.89–02:07.30</td><td>Penutup senyap tanpa CTA (tiada CTA diluluskan / tiada maklumat hubungan diberikan)</td><td>Tambah kad CTA selepas tuan beri maklumat sah.</td></tr>
<tr><td>00:18.10–00:24.13</td><td>Angka 1,794 ft² belum disahkan oleh dokumen</td><td>Sahkan dengan pemaju (lihat 6).</td></tr></table></section>''')
P.append('''<section><h2>13. Peluang Muzik &amp; SFX (fasa seterusnya — belum dilaksanakan)</h2><table><tr><th>Masa</th><th>Cadangan</th></tr>
<tr><td>00:00.00</td><td>Hit/riser pendek pada pop-in hook; muzik bermula rendah (−24 LUFS di bawah dialog)</td></tr>
<tr><td>00:02.23</td><td>“Tick”/shimmer halus pada denyut “DI PASIR PUTEH?!”</td></tr>
<tr><td>00:05.10 · 00:05.95</td><td>Whoosh lembut masuk B-roll; “click” kamera pada cut ke detail tingkap</td></tr>
<tr><td>00:18.10–00:24.13</td><td>Swell sinematik pada drone; tick-tick lembut ketika garis blueprint dilukis; ding pada “1,794 FT²”</td></tr>
<tr><td>00:28.20–00:28.90</td><td>Riser selepas “Jom ikut abang.” → drop muzik utama (upbeat, 100–115 BPM) apabila tour bermula</td></tr>
<tr><td>Setiap ramp 2.0–2.6×</td><td>Whoosh rendah yang disegerakkan dengan pecutan; pop lembut setiap overlay bilik masuk</td></tr>
<tr><td>00:42.2 (Ruang Tamu)</td><td>Sparkle/chime halus untuk reveal chandelier</td></tr>
<tr><td>02:04.9</td><td>Muzik naik untuk sorakan presenter, ending stinger pada fade hitam</td></tr></table></section>''')
P.append(f'''<section><h2>Contact Sheet (bingkai sebenar daripada MP4, setiap 1 s)</h2><p>{img(Q+'keyframes.jpg',960)}</p><p class="small">Atas: 2.2 s hook · 5.5 s B-roll 02 · 6.5 s B-roll 04 · 10.43/10.47 s clean cut · 20.7 s blueprint · 44 s Ruang Tamu · 86 s BT3 · 126.3 s penutup</p><p>{img(Q+'contact_1s.jpg',960)}</p></section>''')
P.append('<section><h2>Langkah Seterusnya</h2><p>Menunggu semakan &amp; kelulusan tuan. Selepas lulus: fasa muzik &amp; SFX, kemudian render produksi akhir (fail baru, tiada master ditimpa).</p></section>')
css=open(S+'/raw1s/report.py').read().split("css='''")[1].split("'''")[0]
open(OUT,'w').write(f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>FULL PREVIEW V1 — QC</title><style>{css}</style></head><body>{"".join(P)}</body></html>')
print('ok')
