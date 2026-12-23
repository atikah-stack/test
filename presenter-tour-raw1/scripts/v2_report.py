# FULL PREVIEW V2 — brief QC report (Bahasa Melayu).
import base64,io,sys,json
from PIL import Image
S=sys.argv[1]; OUT=sys.argv[2]; V=S+'/v2/'
def img(p,w=960):
    im=Image.open(p).convert('RGB'); im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=80)
    return f'<img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" width="{w}">'
qc=json.load(open(V+'qc/qc.json')); lg=json.load(open(V+'render_log.json')); log=lg['log']
sfx=json.load(open(V+'sfx_log.json')); cs=json.load(open(V+'card_scale.json'))
def p_of(src):  # first preview time whose source >= src (tour)
    for t,s,k,v in log:
        if k=='tour' and s>=src: return t
K8a,K8b=p_of(47.8),p_of(52.8)
P=[]
P.append(f'''<header><div class="kick">MAHLIGAI IDAMAN · ENGLISH STYLE HOUSE TOUR, PASIR PUTEH · FULL PREVIEW V2 — QC</div>
<h1>FULL_PREVIEW_V2_PasirPuteh.mp4 — Laporan QC Ringkas</h1>
<p class="sub">Asas: Full Preview V1 (disimpan sebagai backup, tidak ditimpa). {qc['w']}×{qc['h']} · 30 fps CFR · H.264 · {qc['vdur']:.2f} s · {qc['nb']} bingkai · 0 bingkai beku · dialog {qc['loud_I'].replace('I:','').strip()} · true peak −0.5 dBFS. Tiada muzik latar. Belum render akhir.</p></header>''')
P.append('''<section><h2>Ringkasan Perubahan V1 → V2</h2><ul>
<li><b>“Tak duk, tak duk”</b> — 2 lencana ❌ (bulatan merah + pangkah, latar putih lembut) muncul berturutan, dijejak pada kepala presenter, disegerakkan dengan setiap sebutan + punch-in/punch-out + 2 bunyi “nope” halus.</li>
<li><b>Tipografi 13 bilik +15%</b> (69 / 55.2 px), jarak &amp; bayang diskala sama.</li>
<li><b>8 SFX</b> halus di bahagian presenter (tiada muzik).</li>
<li><b>8 keyframe</b> terpilih (push-in, punch-in/out, motion tracking, scale pada chandelier).</li>
<li>Pembetulan kecil: B-roll kini kembali ke presenter pada <b>6.95 s</b> (dahulu 7.10) supaya “Tak” pertama (6.97 s) kelihatan di kamera; warna kuning angka “1,794 FT²” &amp; serlahan bilik tidur dalam blueprint diselaraskan kepada <b>#FFC83D</b> (sebelum ini #F2DB6F — tidak konsisten dengan identiti).</li></ul></section>''')
P.append(f'''<section><h2>1. Animasi “Tak duk, tak duk”</h2>
<p>Sebutan sebenar (analisis tenaga audio 10 ms): <b>“Tak duk,” 6.97–7.31 s</b> · <b>“tak duk.” 7.35–7.72 s</b>. Presenter mengangkat tapak tangan kiri (isyarat “tidak”) 6.8–7.6 s; ruang kosong terbaik ialah dinding rumah di atas kepala (bukan di sisi tangan).</p>
<table><tr><th>Pilihan dinilai</th><th>Keputusan</th></tr>
<tr><td>❌ emoji / pangkah tebal sahaja</td><td>Terlalu kartun; tenggelam pada dinding krim</td></tr>
<tr><td><b>Pangkah merah + bulatan, berturutan, dijejak kepala</b></td><td><b>Dipilih</b> — kemas, setara dengan identiti premium; 2 lencana = 2 sebutan</td></tr>
<tr><td>Satu pangkah besar di tengah</td><td>Menutup muka/rumah; kehilangan irama dua sebutan</td></tr>
<tr><td>Teks “TAKDOK!”</td><td>Menduplikasi caption</td></tr></table>
<p><b>Spesifikasi:</b> bulatan Ø≈120 px × skala zum, garis 7 px, pangkah 10 px hujung bulat, merah #E5484D, cakera putih 92% + bayang lembut. Animasi: bulatan dilukis 0.16 s → garis pangkah 1 (0.06–0.16 s) → garis 2 (0.12–0.22 s), pop skala 0.70→1.0 (ease-back ringan). Keluar bersama 7.85–8.05 s (fade + skala 0.85). <b>Motion tracking</b>: kedudukan mengikut kepala presenter setiap bingkai (pelicinan 7 bingkai), ±105 px dari tengah kepala, 80 px di atas.</p>
<p>{img(V+'takduk_story.jpg',960)}</p><p>{img(V+'takduk_full.jpg',300)}</p>
<p>Motion preview: <code>PREVIEW_TakDuk_Animasi_V2.mp4</code> (6.30–8.90 s, dengan audio &amp; SFX).</p></section>''')
rows=''.join(f"<tr><td>{c[0]:02d}</td><td>{c[1]}</td><td>{'Nama' if c[2]=='n' else 'Dimensi'}</td><td>{c[4]-c[3]+1} px</td><td>{c[8]-c[7]+1} px</td><td>×{c[11]:.3f}</td><td>x {c[7]}–{c[8]} · y {c[9]}–{c[10]}</td><td>✅</td></tr>" for c in cs)
P.append(f'''<section><h2>2. Tipografi Bilik +15%</h2>
<table><tr><th>Elemen</th><th>V1</th><th>V2</th></tr>
<tr><td>Nama (Poppins SemiBold, putih)</td><td>60 px</td><td><b>69 px</b> (+15%)</td></tr>
<tr><td>Dimensi (Montserrat ExtraBold, #FFC83D)</td><td>48 px</td><td><b>55.2 px</b> (+15%)</td></tr>
<tr><td>Jarak nama → dimensi</td><td>80 px</td><td><b>92 px</b> (+15%)</td></tr>
<tr><td>Bayang</td><td>2/16/40 px</td><td>2.3/18.4/46 px (+15%)</td></tr>
<tr><td>Kedudukan atas / jajaran / animasi</td><td colspan=2>y 620 · tengah · sama (tidak berubah)</td></tr></table>
<p>{img(V+'ba_full_04.jpg',620)}</p><p>{img(V+'ba_full_02.jpg',620)}</p>
<h3>Semua 13 bilik — kiri V1, kanan V2</h3><p>{img(V+'ba_all13.jpg',960)}</p>
<h3>Pengesahan ukuran (lebar dakwat diukur pada PNG sebenar)</h3>
<table><tr><th>#</th><th>Bilik</th><th>Lapisan</th><th>Lebar V1</th><th>Lebar V2</th><th>Nisbah</th><th>Kotak V2</th><th>Zon selamat</th></tr>{rows}</table>
<p>Nisbah lebar 1.146–1.154 (purata 1.150; beza ±0.004 = pembundaran piksel). Tiada baris berbalut; tiada teks terpotong. Teks paling lebar “Bilik Tidur Utama” x 236–842 — dalam zon selamat x 100–900 (margin ≥118 px). Kawasan y 624–759 — dalam zon y 250–1470. Nama, dimensi &amp; susunan tidak berubah.</p></section>''')
srows=''.join(f"<tr><td>{L['sync']:.2f}</td><td>{L['start']:.2f}–{L['start']+L['dur']:.2f}</td><td>{L['fx']}</td><td>{L['peak_dbfs']}</td><td>{L['voice_rms_dbfs'] if L['voice_rms_dbfs']>-50 else '(senyap)'} / {L['sfx_rms_dbfs']}</td><td>{L['note']}</td></tr>" for L in sfx)
P.append(f'''<section><h2>3. Senarai SFX (masa preview)</h2>
<p>Semua SFX disintesis secara prosedur (tiada perpustakaan/servis berbayar). Setiap jenis unik — tiada ulangan bunyi yang sama. Tiada SFX semasa ucapan biasa.</p>
<table><tr><th>Sync (s)</th><th>Julat (s)</th><th>Bunyi</th><th>Puncak dBFS</th><th>RMS suara / SFX (±150 ms)</th><th>Justifikasi</th></tr>{srows}</table>
<p>Suara kekal dominan: SFX 11–35 dB lebih rendah daripada suara dalam setiap tetingkap. “nope” kedua lebih rendah nadanya &amp; lebih panjang daripada yang pertama — memberi kesan komedi “bertambah tegas” tanpa ulangan. Ditolak dengan sengaja: bunyi pada denyut hook 2.23 s, pada setiap caption, dan pada serlahan bilik dalam blueprint (terlalu padat).</p></section>''')
P.append(f'''<section><h2>4. Keyframe (masa preview)</h2><table><tr><th>#</th><th>Masa</th><th>Jenis</th><th>Nilai</th><th>Justifikasi</th></tr>
<tr><td>K1</td><td>3.90–5.10</td><td>Digital push-in</td><td>100→103% (pusat 540,1000), smoothstep</td><td>Tenaga selepas hook keluar, membawa ke B-roll; hook tidak terjejas</td></tr>
<tr><td>—</td><td>5.10–6.95</td><td>Scale (B-roll, dikekalkan dari V1)</td><td>02: 100→102% · 04: 104→112%</td><td>Gerakan halus pada shot statik</td></tr>
<tr><td>K2</td><td>6.95</td><td>Punch-in (pada cut kembali)</td><td>109% (pusat muka 590,980)</td><td>Penekanan “Tak duk,” — cut dari B-roll menyembunyikan lompatan skala</td></tr>
<tr><td>K3</td><td>7.35–7.43</td><td>Punch-in kedua</td><td>109→115%, ease 0.08 s</td><td>Sebutan kedua lebih tegas — irama komedi</td></tr>
<tr><td>K4</td><td>7.85–8.45</td><td>Punch-out</td><td>115→100%, ease 0.6 s</td><td>Kembali ke bingkai asal sebelum “Kalau abang duk nampak ni”</td></tr>
<tr><td>MT</td><td>6.97–8.05</td><td>Motion tracking</td><td>Lencana ❌ dijejak pada kepala (data mask setiap bingkai)</td><td>Grafik “melekat” pada presenter walaupun dia bergerak</td></tr>
<tr><td>K5</td><td>10.47–18.10</td><td>Punch-in + push-in (dikekalkan dari V1)</td><td>105% pada clean cut → 107%</td><td>Sembunyi jump cut</td></tr>
<tr><td>K6</td><td>24.13–27.45</td><td>Digital push-in</td><td>106→110%</td><td>“…berkonsepkan English Style… Nak tengok apa ada kat dalam?” — bina jangkaan</td></tr>
<tr><td>K7</td><td>28.20–28.90</td><td>Scale ease-out</td><td>110→100%</td><td>Peralihan licin ke tour (take yang sama), seiring whoosh &amp; pecutan</td></tr>
<tr><td>K8</td><td>{K8a:.2f}–{K8b:.2f}</td><td>Scale pada ciri seni bina</td><td>100→106→100% (pusat chandelier 540,700)</td><td>Menonjolkan chandelier &amp; siling bertingkat Ruang Tamu (kelajuan 1.0×)</td></tr>
<tr><td>Op</td><td>Sepanjang video</td><td>Opacity</td><td>Hook, caption, overlay bilik, lencana</td><td>Masuk/keluar licin</td></tr></table>
<p>Tidak digunakan dengan sengaja: zum semasa hook (kedudukan hook dikunci kepada bumbung), zum pada bilik lain (kamera sudah bergerak — elak berlebihan), position/reframing (presenter sentiasa di tengah). Skala maksimum 115% hanya 0.5 s — kelembutan imej minimum. Tiada distorsi nisbah (skala seragam).</p></section>''')
P.append('''<section><h2>5. Zon Selamat &amp; Konsistensi</h2><ul>
<li>Overlay bilik: 13/13 reka bentuk sama, x 236–842, y 624–759 ✅. Caption: y 1340–1452 ✅. Hook: tidak berubah ✅.</li>
<li>Lencana ❌: y ≈ 720–860, x ≈ 400–790 — jauh dari muka (muka y ≈ 900+) dan dari UI platform ✅.</li>
<li>Palet: putih #FFFFFF + kuning #FFC83D di semua elemen (termasuk blueprint sekarang). Merah #E5484D hanya untuk lencana ❌ (makna “tidak”).</li></ul></section>''')
P.append('''<section><h2>6. Cadangan Tambahan (kecil)</h2><table><tr><th>Masa</th><th>Cadangan</th></tr>
<tr><td>00:10.47</td><td>Clean cut punch-in masih kelihatan sebagai cut — boleh dikekalkan (gaya punch-in) atau buang potongan (+0.7 s).</td></tr>
<tr><td>00:28.90–02:07.30</td><td>Tour masih senyap — fasa seterusnya: muzik + SFX pada ramp/overlay.</td></tr>
<tr><td>00:18.10–00:24.13</td><td>1,794 ft² masih perlu pengesahan pemaju.</td></tr>
<tr><td>02:04.89</td><td>Penutup tanpa CTA — tambah selepas maklumat sah diberikan.</td></tr></table>
<p>Menunggu kelulusan V2 sebelum render akhir.</p></section>''')
css=open(S+'/raw1s/report.py').read().split("css='''")[1].split("'''")[0]
open(OUT,'w').write(f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>FULL PREVIEW V2 — QC</title><style>{css}</style></head><body>{"".join(P)}</body></html>')
print('ok',K8a,K8b)
