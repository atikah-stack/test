import json,base64,html
P=json.load(open('plan_h.json')); TX=json.load(open('../tx.json')); SB=json.load(open('sb.json')); E=html.escape
img=lambda p,w=None:"data:image/jpeg;base64,"+base64.b64encode(open(p,'rb').read()).decode()
def f(t): m=int(t//60); return f"{m:d}:{t-60*m:05.2f}"
# 2 transcript (source timestamps, corrected words), with decision
TR=[(0.00,0.30,'Bawah','BUANG','Bercanggah dengan harga rasmi “bermula”'),
 (0.30,3.62,'RM280,000, anda boleh bina sebuah banglo','KEKAL',''),
 (3.70,6.12,'berkonsepkan moden tradisional yang macam ni.','BUANG','Bercanggah dengan konsep rasmi “moden klasik”'),
 (6.12,7.97,'(senyap 1.8 s + kamera ditarik ke belakang)','BUANG','Senyap / pergerakan kamera'),
 (7.97,9.64,'Dari Kampung Cherang Lali, Tanah Merah.','KEKAL','Cut asal CapCut di 7.97 s'),
 (9.64,15.22,'Abang MI nak persembahkan sebuah banglo berkonsepkan moden klasik untuk anda semua.','KEKAL','ASR dengar “Abang Min”; dibetulkan kepada “Abang MI”'),
 (14.72,17.34,'Tengok hasil binaan Mahligai Idaman.','KEKAL',''),
 (17.56,20.06,'Jom kita masuk tour dalam rumah banglo ni. Jom!','KEKAL','Cut asal CapCut di 19.00 s (antara “dalam” dan “rumah”, tidak memotong perkataan)'),
 (21.48,174.75,'(tiada audio: senyap digital 0 dB penuh)','—','Audio tour telah dimatikan dalam fail sumber')]
trows="".join(f"<tr class='{ 'rm' if d=='BUANG' else ''}'><td>{f(a)}–{f(b)}</td><td>{E(t)}</td><td><b>{d}</b></td><td>{E(n)}</td></tr>" for a,b,t,d,n in TR)
# 5 EDL
ev=[(1,0.32,3.64,1.0,'Hook + harga'),(2,7.971,174.75,None,'Satu take berterusan: presenter → tour (speed ramp, lihat item 6)')]
o2=P['segments'][1]['out'][0]
edl=f"<tr><td>001</td><td>V+A</td><td>{f(0.32)}</td><td>{f(3.64)}</td><td>{f(0)}</td><td>{f(3.32)}</td><td>1.0x</td><td>Clip A: “RM280,000, anda boleh bina sebuah banglo”</td></tr>"
edl+=f"<tr><td>—</td><td>CUT</td><td>{f(3.64)}</td><td>{f(7.971)}</td><td colspan=2>dibuang (4.33 s)</td><td></td><td>“berkonsepkan moden tradisional yang macam ni” + senyap. Peralihan medium → medium-dekat, jadi tiada jump cut ketara</td></tr>"
for k,s in enumerate(P['segments'][1:],2):
    edl+=f"<tr><td>{k:03d}</td><td>{'V+A' if s['kind']=='talk' else 'V'}</td><td>{f(s['src'][0])}</td><td>{f(min(s['src'][1],174.75))}</td><td>{f(s['out'][0])}</td><td>{f(s['out'][1])}</td><td>{s['speed']}x</td><td>{E(s['label'])}</td></tr>"
# 3 rooms
rooms=[g for g in P['graphics'] if g['kind']=='room']
seg_for=lambda g: next(s for s in P['segments'] if s['src'][0]<=g['src'][0]<s['src'][1])
rrows="".join(f"<tr><td>{i+1}</td><td><b>{E(g['t1'])}</b></td><td>{E(g['t2'])}</td><td>{f(seg_for(g)['src'][0])}–{f(seg_for(g)['src'][1])}</td><td>{f(g['src'][0])}–{f(g['src'][1])}</td><td>{f(g['out'][0])}–{f(g['out'][1])}</td></tr>" for i,g in enumerate(rooms))
srows="".join(f"<tr class='{'fast' if s['speed']>=2 else ('slow' if s['speed']<=1 else '')}'><td>{f(s['src'][0])}–{f(min(s['src'][1],174.75))}</td><td>{E(s['label'])}</td><td><b>{s['speed']}x</b></td><td>{f(s['out'][0])}–{f(s['out'][1])}</td><td>{(s['out'][1]-s['out'][0]):.1f} s</td></tr>" for s in P['segments'])
def card(p,cap,sub): return f"<figure><img loading=lazy src='{img(p)}'><figcaption><b>{cap}</b><span>{sub}</span></figcaption></figure>"
seg_cards="".join(card(p,f"{i+1}. {E(P['segments'][i]['label'])}",f"Sumber {f(P['segments'][i]['src'][0])} · akhir {f(t)} · {P['segments'][i]['speed']}x") for k,i,t,p in SB if k=='seg')
gfx_cards="".join(card(p,E(P['graphics'][i]['t1']),f"Akhir {f(t)}") for k,i,t,p in SB if k=='gfx')
subs=[g for g in P['graphics'] if g['kind']=='sub']
subrows="".join(f"<tr><td>{f(g['out'][0])}–{f(g['out'][1])}</td><td>{''.join(('<b style=color:#c79a00>'+E(w)+'</b> ') if w in g['hl'] else E(w)+' ' for w in g['t1'].split())}</td></tr>" for g in subs)
gt="".join(f"<tr><td>{E(g['kind'])}</td><td>{E(' / '.join(x for x in (g.get('t1'),g.get('t2'),g.get('t3')) if x))}</td><td>{f(g['src'][0])}–{f(g['src'][1])}</td><td>{f(g['out'][0])}–{f(g['out'][1])}</td></tr>" for g in P['graphics'] if g['kind']!='sub')
CL=[('01_hook_intro','Hook + subtitle + pop-up lokasi (0:00–0:08), dengan audio'),('02_lokasi_spesifikasi_jom','“Moden klasik… Jom!” + spesifikasi semasa berjalan ke rumah (2x)'),
 ('03_entrance_ruang_tamu','Entrance → pintu utama → Ruang Tamu → pusingan siling'),('04_speed_ramp_bilik_air1_laluan_bilik2','Contoh speed ramp: Bilik Air 1 (1x) → laluan 2.5x → Bilik Tidur 2 (1x)'),
 ('05_dapur_wash_tiles_bilik_air3','Ruang Dapur → Wash Tiles → Bilik Air 3'),('06_penutup','Laluan kembali (2.5x) → penutup + “Dibina oleh MAHLIGAI IDAMAN”')]
cl="".join(f"<tr><td><code>{k}.mp4</code></td><td>{v}</td></tr>" for k,v in CL)
doc=f"""<!doctype html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Pra-Render Abe MI Hanif</title>
<style>:root{{--bg:#f6f5f2;--card:#fff;--ink:#1d1d1f;--mut:#6b6b70;--line:#e4e2dc;--acc:#c79a00;--fast:#e8f1ff;--slow:#fff4d6;--warn:#fdecea;--ok:#e9f7ee;--rm:#fbe3e1}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#141416;--card:#1e1e21;--ink:#f2f2f2;--mut:#a0a0a6;--line:#333338;--acc:#ffd23f;--fast:#1b2a40;--slow:#3a3017;--warn:#3d1f1d;--ok:#16301f;--rm:#3a1d1b}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif}}main{{max-width:1150px;margin:0 auto;padding:24px 16px 60px}}
h1{{font-size:26px;margin:0 0 4px}}h2{{margin:40px 0 12px;font-size:20px;border-bottom:2px solid var(--acc);padding-bottom:6px}}.sub{{color:var(--mut)}}.box{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:12px 0}}.warn{{background:var(--warn)}}.ok{{background:var(--ok)}}
table{{width:100%;border-collapse:collapse;font-size:13.5px;background:var(--card)}}th,td{{padding:7px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}tr.fast td{{background:var(--fast)}}tr.slow td{{background:var(--slow)}}tr.rm td{{background:var(--rm);text-decoration:line-through;text-decoration-thickness:1px}}tr.rm td:nth-child(3),tr.rm td:nth-child(4){{text-decoration:none}}.tw{{overflow-x:auto;border-radius:12px;border:1px solid var(--line)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}}figure{{margin:0;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}}figure img{{width:100%;display:block}}figcaption{{padding:7px 9px;font-size:12px;display:flex;flex-direction:column;gap:2px}}figcaption span{{color:var(--mut)}}
.kv{{display:grid;grid-template-columns:minmax(140px,230px) 1fr;gap:6px 16px}}.kv b{{color:var(--mut);font-weight:600}}img.w{{max-width:100%;border-radius:10px;display:block}}ul{{padding-left:20px}}li{{margin:4px 0}}.big{{font-size:30px;font-weight:700}}code{{font-size:12px}}</style></head><body><main>
<h1>Pakej Kelulusan Pra-Render</h1><div class="sub">Standard House Tour · Abe MI · En. Hanif · Kg. Cherang Lali, Tanah Merah, Kelantan · <b>belum final render</b></div>
<div class="box ok"><div class="big">Anggaran durasi akhir: {f(P['total_out'])}</div>Raw 2:54.75 → cadangan {f(P['total_out'])} (1080×1920, 30 fps). Preview penuh dan 6 motion preview disediakan daripada footage sebenar.</div>

<h2>1. Metadata raw video</h2><div class="box"><div class="kv">
<b>Fail</b><span>copy_585666EF-677D-4CDD-8346-C7B1595390AA.mov (satu-satunya fail dalam folder Drive), 386 MB</span>
<b>Durasi</b><span>2:54.75 (174.75 s), 10,471 frame</span>
<b>Video</b><span>HEVC Main 8-bit, 1080×1920 (9:16 asli, tiada rotasi), 59.94 fps (sedikit VFR: 140 frame 18.3 ms), 17.6 Mbps, BT.709 SDR</span>
<b>Audio</b><span>AAC-LC stereo 44.1 kHz. Ucapan 0:00–0:21.5 sahaja; <b>0:21.5–2:54.75 senyap digital penuh</b></span>
<b>Asal fail</b><span>Bukan rakaman kamera asal: tag menunjukkan export semula (Lavf/CapCut, “te_is_reencode”). Fail ini sudah ada <b>2 cut</b>: 7.97 s (tukar framing) dan 19.00 s (jump kecil). Dari 19.00 s hingga akhir ialah satu take berterusan.</span>
<b>Keputusan frame rate</b><span><b>30 fps CFR</b>. Sumber ~60 fps, jadi 1x mengambil setiap frame ke-2 dan 2x/2.5x mengambil frame yang ada tanpa blending, ghosting atau frame berulang. 30 fps juga sesuai untuk TikTok/Reels.</span></div></div>

<h2>2. Transkrip lengkap (audio sebenar, timestamp raw)</h2>
<div class="tw"><table><tr><th>Sumber</th><th>Dialog</th><th>Keputusan</th><th>Nota</th></tr>{trows}</table></div>
<div class="box">Transkrip menggunakan Whisper large-v3 dengan timestamp perkataan. Titik cut disahkan dengan mentranskrip semula audio yang telah dipotong: preview berbunyi <i>“RM280,000, anda boleh bina sebuah banglo. Dari Kampung Cherang Lali, Tanah Merah, Abang MI nak persembahkan sebuah banglo berkonsepkan moden klasik untuk anda semua. Tengok hasil binaan Mahligai Idaman. Jom kita masuk tour dalam rumah banglo ni. Jom!”</i>. Tiada perkataan terpotong dan tiada dialog baharu.</div>

<h2>3. Timestamp setiap ruang (perjalanan kamera)</h2>
<div class="tw"><table><tr><th>#</th><th>Ruang</th><th>Ukuran</th><th>Ruang dalam raw</th><th>Pop-up (raw)</th><th>Pop-up (video akhir)</th></tr>{rrows}</table></div>
<div class="box warn"><b>Perlu pengesahan anda:</b> (a) Kedua-dua Bilik Tidur 3 dan 4 berwarna pink; saya ikut susunan senarai (pink pertama = BT3). (b) “Wash Tiles” dikenal pasti sebagai ruang dengan kaunter marmar gelap sebelum Bilik Air 3 (2:29–2:33). (c) “Entrance” = anjung + pintu utama (0:30–0:36).</div>

<h2>4. Bahagian yang dibuang / dikekalkan</h2><div class="box"><ul>
<li><b>Buang “Bawah”</b> (0:00.00–0:00.32): video bermula terus dengan “RM280,000, anda boleh bina sebuah banglo”. Maksud dikekalkan dan selari dengan hook “Bermula RM280,000”.</li>
<li><b>Buang “berkonsepkan moden tradisional yang macam ni”</b> + senyap (0:03.64–0:07.97): selepas “sebuah banglo”, video terus ke “Dari Kampung Cherang Lali…”, di mana presenter sendiri menyebut “moden klasik”. Cut ini jatuh pada perubahan framing yang sedia ada, jadi tidak kelihatan seperti jump cut.</li>
<li><b>Tiada filler</b> (umm/aaa) atau percakapan berulang dikesan dalam bahagian ucapan. Satu-satunya senyap panjang (1.8 s) telah dibuang.</li>
<li><b>Tour dikekalkan penuh</b> dalam satu take berterusan. Laluan dipercepat, tetapi tiada bahagian dipotong, supaya susun atur rumah mudah difahami.</li>
<li><b>Alternatif</b> jika anda mahu ayat pertama penuh: kekalkan 0:00–0:06.12 tanpa perubahan, dan subtitle tulis apa yang disebut (“Bawah RM280,000… moden tradisional”). Ini tidak disyorkan kerana bercanggah dengan hook dan maklumat rasmi.</li></ul></div>

<h2>5. Edit Decision List (EDL)</h2>
<div class="tw"><table><tr><th>Event</th><th>Trek</th><th>Src In</th><th>Src Out</th><th>Rec In</th><th>Rec Out</th><th>Speed</th><th>Nota</th></tr>{edl}</table></div>

<h2>6. Speed ramp</h2>
<div class="box">1x untuk presenter dan setiap ruang. Laluan dipercepat 1.5–2.5x (maksimum 2.5x, tidak agresif). Setiap perubahan kelajuan ease-in/out 0.8 s dan berlaku di dalam bahagian laluan, jadi ucapan dan ruang kekal tepat 1x dan audio kekal sync. Pemilihan kelajuan berdasarkan pergerakan kamera yang diukur (optical flow). Whip pan dan kipas siling (0:45, 0:53, 1:05, 1:35, 1:47, 1:57, 2:08–2:11, 2:26–2:28, 2:39–2:42) diletakkan dalam bahagian laju.</div>
<div class="tw"><table><tr><th>Sumber</th><th>Bahagian</th><th>Kelajuan</th><th>Video akhir</th><th>Tempoh</th></tr>{srows}</table></div>

<h2>7. Storyboard lengkap (daripada preview sebenar)</h2><div class="grid">{seg_cards}</div>

<h2>8. Visual hook</h2><div class="box"><ul>
<li><b>BANGLO MODEN KLASIK</b> (putih, Montserrat Bold) / <b>BERMULA <span style="color:#c79a00">RM280,000!</span></b> (Montserrat ExtraBold, harga kuning emas). Dua baris, center, tiada kotak latar; hanya gradient gelap lembut di bahagian atas dan text shadow halus.</li>
<li>Saiz sederhana (lebar 600/640 px), diletakkan di atas bumbung/langit (y 446–552), tidak menutup presenter.</li>
<li>Animasi: baris 1 naik + scale 94→100 % (400 ms). Baris harga masuk 130 ms kemudian dengan scale 90→100 % dan settle 1.5 % (tanpa bounce). Keluar dengan fade 300 ms pada 0:03.3, iaitu sebaik presenter habis menyebut “sebuah banglo”. Harga muncul serentak dengan sebutan “RM280,000” (0:00.0–0:00.9).</li>
<li>Cover: frame sumber #39 (paling tajam, presenter bercakap menghadap kamera) + hook. Hook berada dalam crop 9:16, 3:4, 4:5 dan 1:1 (dalam 1:1, jaraknya dari tepi atas hanya 26 px). <b>Pilihan:</b> hook boleh dibesarkan ±15 % untuk cover sahaja supaya lebih jelas sebagai thumbnail.</li></ul></div>
<img class="w" src="{img('cov/cover_crop_check.jpg')}">

<h2>9. Subtitle dan pop-up</h2><div class="box"><ul>
<li><b>Subtitle:</b> Poppins SemiBold 48 px (auto-kecil hingga 40 px jika perlu), sentence case, putih dengan shadow lembut, center pada y ≈1300 (bawah-tengah, di atas UI platform). Kata kunci (RM280,000, moden klasik, Mahligai Idaman, Jom!) berwarna kuning. Animasi per frasa: fade + naik 8 px, 160 ms. Satu baris sahaja.</li>
<li><b>Pop-up maklumat (atas, y 265):</b> ikon user + “En. Hanif” dan map-pin + “Tanah Merah, Kelantan”, ketika presenter menyebut lokasi (0:03.4–0:07.9). Spesifikasi (ikon scan + 1,520 KPS dengan count-up ringkas, bed-double + 4 Bilik Tidur, bath + 3 Bilik Air) dipaparkan semasa berjalan ke rumah (0:16.1–0:19.4), ketika tiada subtitle. Ikon dilukis secara stroke-draw dan muncul berperingkat 120 ms.</li>
<li><b>Ikon:</b> Lucide v0.460.0 sahaja, outline, stroke 1.75.</li>
<li><b>Pop-up ruang:</b> nama ruang putih (Poppins SemiBold 62) + ukuran kuning (Poppins Bold 104), bawah-tengah (y 1150), scale 95→100 % + naik 16 px (350 ms), ukuran muncul 100 ms kemudian, fade-out 300 ms. Tiada pengiraan kps. Grafik muncul selepas ruang kelihatan jelas dan hilang sebelum kamera keluar.</li>
<li><b>Penutup (cadangan):</b> “Dibina oleh MAHLIGAI IDAMAN” pada babak akhir (presenter mendepang tangan + thumbs up). Boleh dibuang jika tidak mahu.</li></ul></div>
<div class="tw"><table><tr><th>Video akhir</th><th>Subtitle</th></tr>{subrows}</table></div>
<h3>Garis masa grafik</h3><div class="tw"><table><tr><th>Jenis</th><th>Teks</th><th>Raw</th><th>Video akhir</th></tr>{gt}</table></div>
<div class="grid" style="margin-top:12px">{gfx_cards}</div>

<h2>10. Audio</h2><div class="box"><ul>
<li><b>Analisis ucapan (0:00–0:20):</b> −15.8 LUFS integrated, LRA 2.9 LU, puncak −1.1 dBFS (tiada clipping), noise floor ≈ −50 dBFS semasa jeda. Suara jelas, tiada angin atau dengung ketara.</li>
<li><b>Proses:</b> high-pass 80 Hz, normalisasi ke −14 LUFS (true peak −1.5 dB), fade 8–12 ms pada setiap cut supaya tiada bunyi klik. Selepas “Jom!”, audio fade out dalam 0.3 s.</li>
<li><b>Background music: DIPERLUKAN.</b> Kira-kira 1:58 tour tiada bunyi langsung kerana audio dalam fail sumber telah dimatikan. Presenter masih kelihatan bercakap dan menunjuk. Cadangan: muzik instrumental lembut, kira-kira 18 dB di bawah suara semasa presenter bercakap, kemudian naik ke ±−16 LUFS semasa tour.</li>
<li>Saya tidak akan menjana muzik menggunakan perkhidmatan berbayar. Pilihan: (a) anda bekalkan trek berlesen dan saya mix serta duck di bawah suara; atau (b) saya render dengan suara sahaja dan anda tambah muzik dalam TikTok/CapCut.</li></ul></div>

<h2>11. Anggaran durasi akhir</h2><div class="box"><b>{f(P['total_out'])}</b> (4,016 frame @ 30 fps): presenter 15.5 s + tour 1:58.4.</div>

<h2>12. Motion preview (MP4, footage sebenar)</h2><div class="tw"><table><tr><th>Fail</th><th>Kandungan</th></tr>{cl}<tr><td><code>PREVIEW_Hanif_1080x1920.mp4</code></td><td>Preview penuh {f(P['total_out'])} dengan audio (kualiti mampatan preview)</td></tr></table></div>

<h2>13. Safe zone</h2><div class="box ok">Margin: atas 250, bawah 450, kiri 100, kanan 180 px. Disemak pada <b>setiap frame</b> yang mempunyai grafik (2,298 frame): <b>0 terkeluar</b>. Sempadan keseluruhan x 182–896, y 280–1404. Garisan safe zone tidak dipaparkan dalam video. Cover OK dalam 9:16, 3:4, 4:5 dan 1:1.</div>

<h2>14. Masalah footage</h2><div class="tw"><table><tr><th>Masalah</th><th>Lokasi (raw)</th><th>Penyelesaian</th></tr>
<tr><td>Sebutan “Bawah RM280,000” bercanggah dengan harga rasmi</td><td>0:00.0–0:00.3</td><td>Buang perkataan (item 4)</td></tr>
<tr><td>Sebutan “moden tradisional” bercanggah dengan “moden klasik”</td><td>0:03.7–0:06.1</td><td>Buang klausa; presenter sendiri menyebut “moden klasik” kemudian</td></tr>
<tr><td>Audio tour senyap sepenuhnya</td><td>0:21.5–2:54.75</td><td>Perlukan muzik (item 10). <b>Jika anda ada fail raw asal dengan audio tour, sila kongsikan.</b></td></tr>
<tr><td>Fail ialah export semula, bukan rakaman kamera asal</td><td>Keseluruhan</td><td>Kualiti masih baik (17.6 Mbps). Raw asal kamera lebih baik untuk kualiti maksimum jika ada.</td></tr>
<tr><td>Pull-back kamera yang pantas</td><td>0:07.2–0:07.97</td><td>Terbuang bersama klausa “moden tradisional”</td></tr>
<tr><td>Whip pan / kamera ke siling (kipas kabur)</td><td>0:45, 0:53, 1:05, 1:35, 1:47, 1:57, 2:08–2:11, 2:39–2:42</td><td>Dalam bahagian laju 1.6–2.5x. Tiada cut.</td></tr>
<tr><td>Presenter terlalu dekat dengan kamera</td><td>0:52–0:54, 2:25–2:28</td><td>Dalam bahagian laju 2x</td></tr>
<tr><td>Dinding pink kosong semasa pusingan</td><td>2:08–2:11</td><td>Dalam bahagian laju 2.5x</td></tr>
<tr><td>Tingkap terlebih dedah (luar putih)</td><td>1:33–1:34, 2:50–2:54</td><td>Biasa untuk telefon. Tiada colour grading dicadangkan melainkan anda minta.</td></tr>
<tr><td>Nama presenter oleh ASR (“Abang Min”)</td><td>0:09.7</td><td>Subtitle ditulis “Abang MI”</td></tr>
<tr><td>Pop-up Entrance menutup sedikit bahagian bawah pintu</td><td>0:31–0:35</td><td>Alternatif: Entrance diletakkan di bahagian atas (y 265) untuk ruang ini sahaja</td></tr></table></div>

<h2>Output selepas kelulusan</h2><div class="box">1080×1920 (9:16), MP4 H.264 High, 30 fps CFR, CRF 16 preset slow, AAC 48 kHz 192 kbps (suara −14 LUFS), tanpa stretch atau crop. Cover JPG berasingan disertakan.</div>
</main></body></html>"""
open('/home/user/test/hanif-tour/prarender_Hanif.html','w').write(doc); print(len(doc)//1024,'KB')
