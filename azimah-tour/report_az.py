import json, base64, html
p=json.load(open('plan.json')); shots=json.load(open('shots.json')); conf=json.load(open('conf.json')); rows_m=json.load(open('meas/rows.json')); gm=json.load(open('hk/gmeta.json'))
img=lambda path:"data:image/jpeg;base64,"+base64.b64encode(open(path,'rb').read()).decode()
def fmt(t): m=int(t//60); return f"{m:02d}:{t-60*m:05.2f}"
KIND={"hook":"Hook","walk":"Berjalan / laju","door":"Pintu / peralihan","reveal":"Paparan ruang","feature":"Feature luar","stairs":"Naik tangga","end":"Penutup"}
cls=lambda s:"fast" if s>=1.6 else ("slow" if s<=1.0 else "mid")
def gfx_for(seg):
    a,b=seg['raw']; return ", ".join(('Hook' if g['kind']=='hook' else ' '.join(x for x in (g['t1'],g['t2'],g.get('t3','')) if x)) for g in p['graphics'] if a<=g['raw'][0]<b) or "—"
rows="".join(f"<tr class='{cls(s['speed'])}'><td>{fmt(s['raw'][0])} – {fmt(s['raw'][1])}</td><td>{html.escape(s['label'])}</td><td><b>{s['speed']}x</b></td><td>{html.escape(gfx_for(s))}</td><td>{fmt(s['out'][0])} – {fmt(s['out'][1])}</td></tr>" for s in p['segments'])
cards="".join(f"<figure class='sb {cls(s['speed'])}'><img src='{img(f'sb/c_{s[chr(105)]:02d}.jpg')}'><figcaption><b>{s['i']+1}. {html.escape(s['label'])}</b><span>RAW {fmt(s['raw'])} → Akhir {fmt(s['out'])}</span><span class='pill'>{s['speed']}x · {KIND[s['kind']]}</span>{('<span class=g>Grafik: '+html.escape(s['gfx'])+'</span>') if s['gfx'] else ''}</figcaption></figure>" for s in shots)
rooms=[g for g in p['graphics'] if g['kind']=='room']
roomrows="".join(f"<tr><td>{i+1}</td><td>{g['t1']}</td><td>{g['t2']}</td><td>{fmt(g['raw'][0])}</td><td>{fmt(g['out'][0])} – {fmt(g['out'][1])}</td><td>{'⚠️ perlu sahkan' if g['t1'] in ('BILIK UTILITI','BILIK TIDUR 3') else '✅'}</td></tr>" for i,g in enumerate(rooms))
mrows="".join(f"<tr><td>{'Hook' if k=='hook' else html.escape(' '.join(x for x in (a if a!='hook' else '',b) if x))}</td><td>{x0}–{x1}</td><td>{y0}–{y1}</td><td>{'✅' if ok else '❌'}</td></tr>" for k,a,b,x0,x1,y0,y1,ok in rows_m)
def pair(i,cap): return f"<figure><img src='{img(f'hk/s_{i:02d}.jpg')}'><figcaption><b>{cap}</b></figcaption></figure>"
names=[" · ".join(x for x in m[1:4] if x) for m in gm]
info_prev="".join(pair(i,names[i]) for i in (0,5))
feat_prev="".join(pair(i,names[i]) for i in (1,2,3,4,6))
room_prev="".join(pair(i,names[i]) for i in (8,9,10))
safe_prev="".join(f"<figure><img src='{img(f'hk/sg_{i:02d}.jpg')}'><figcaption>{names[i]}</figcaption></figure>" for i in (0,4,7,9))
strip="".join(f"<figure class=s><img src='{img(f'hk/x_{i}.jpg')}'><figcaption>{t}s</figcaption></figure>" for i,t in enumerate([0.1,0.3,0.6,1.0,1.5,2.3,2.8,2.92]))
confc="".join(f"<figure class='cf'><img src='{img(f'sb/k_{i:02d}.jpg')}'><figcaption><b>{html.escape(l)}</b><span>RAW {fmt(t)}</span></figcaption></figure>" for i,(l,t) in enumerate(conf))
grades="".join(f"<figure><img src='{img(f'sb/grade_{t}.jpg')}'><figcaption><b>{c}</b></figcaption></figure>" for t,c in [(8,'Fasad + imprint concrete'),(44,'Ruang tamu'),(74,'Bilik tidur 4'),(165,'Ruang dapur'),(228,'Ruang keluarga (atas)'),(258,'Bilik tidur utama')])
T=p['total_out']
doc=f"""<!doctype html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Kelulusan Tour Puan Azimah</title>
<style>:root{{--bg:#f6f5f2;--card:#fff;--ink:#1d1d1f;--mut:#6b6b70;--line:#e4e2dc;--acc:#c79a00;--fast:#e8f1ff;--slow:#fff4d6;--warn:#fdecea}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#141416;--card:#1e1e21;--ink:#f2f2f2;--mut:#a0a0a6;--line:#333338;--acc:#ffd23f;--fast:#1b2a40;--slow:#3a3017;--warn:#3d1f1d}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif}}main{{max-width:1100px;margin:0 auto;padding:24px 16px 60px}}
h1{{font-size:26px;margin:0 0 4px}}h2{{margin:40px 0 12px;font-size:20px;border-bottom:2px solid var(--acc);padding-bottom:6px}}.sub{{color:var(--mut)}}.box{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:12px 0}}.warn{{background:var(--warn)}}
table{{width:100%;border-collapse:collapse;font-size:13.5px;background:var(--card)}}th,td{{padding:7px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}tr.fast td{{background:var(--fast)}}tr.slow td{{background:var(--slow)}}.tw{{overflow-x:auto;border-radius:12px;border:1px solid var(--line)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:12px}}figure{{margin:0;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}}figure img{{width:100%;display:block}}figcaption{{padding:8px 9px;font-size:12.5px;display:flex;flex-direction:column;gap:3px}}figcaption span{{color:var(--mut)}}
.pill{{display:inline-block;align-self:flex-start;padding:1px 8px;border-radius:20px;background:var(--line);color:var(--ink)!important;font-size:11.5px}}.sb.fast .pill{{background:#3b82f6;color:#fff!important}}.sb.slow .pill{{background:var(--acc);color:#000!important}}.g{{color:var(--ink)!important}}
.prev{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}}.strip{{display:flex;gap:6px;overflow-x:auto}}.s{{flex:0 0 auto;border:0}}.s img{{width:130px;border-radius:6px}}ul{{padding-left:20px}}li{{margin:4px 0}}</style></head><body><main>
<h1>One-Take House Tour — Puan Azimah</h1><div class="sub">Banglo Split-Level · Kemaman, Terengganu · Pakej kelulusan pra-render · <b>Video akhir belum dirender</b></div>

<h2>1–2. Analisis video RAW ORIGINAL</h2>
<div class="box"><ul>
<li><b>Fail:</b> IMG_7592.MOV daripada folder Google Drive (berjaya dimuat turun, 896 MB).</li>
<li><b>Durasi:</b> 5:16.04 (316.04 s), 7,898 frame.</li>
<li><b>Resolusi:</b> 3840×2160 dirakam menegak (rotation −90°) → <b>2160×3840 (9:16)</b>. HEVC 10-bit.</li>
<li><b>Frame rate:</b> <b>25 fps</b> (malar).</li>
<li><b>Warna:</b> <b>HDR HLG (BT.2020)</b>, rakaman iPhone. Untuk MP4 H.264 biasa, video perlu ditukar ke SDR (BT.709). Saya gunakan tone-mapping lembut yang mengekalkan warna langit, fasad hitam putih dan landskap (bandingan di bahagian 11).</li>
<li><b>Audio asal:</b> ada, tetapi akan dibuang sepenuhnya (versi bersih, tiada audio track).</li>
<li><b>Pergerakan kamera:</b> licin (gimbal), tiada goyangan ketara, jadi <b>stabilization tidak diperlukan</b> (ia akan crop dan mengubah framing).</li>
</ul></div>
<div class="box"><b>Perjalanan kamera sebenar:</b><ol>
<li>Luar: dari jalan → fasad split-level → imprint concrete → landskap (pokok palma) → porch bawah aras atas (0:00–0:24)</li>
<li>Tangga masuk + veranda dinding batu (0:24–0:36) → pintu utama</li>
<li>Ruang tamu (chandelier, sofa) → laluan gerbang → ruang makan</li>
<li>Bilik tidur 4 (kaligrafi) → bilik air 2</li>
<li>Kembali ke ruang makan → Ruang A (langsir, kosong) → kembali → Ruang B (tilam bersandar)</li>
<li>Ruang makan → kabinet panjang dengan peti sejuk → ruang dapur (kabinet L, pintu hitam)</li>
<li>Patah balik → ruang dobi (mesin basuh) → bilik air 3</li>
<li>Ruang makan → <b>naik tangga split-level</b> (3:34–3:44) → ruang keluarga di atas</li>
<li>Bilik tidur 2 (katil kelabu) → bilik tidur utama → walk-in closet → bilik air 1</li>
<li>Kembali ke ruang keluarga (dinding TV) – penutup (5:07–5:16)</li></ol>
Kesemua 16 ruang dalam senarai anda ditemui mengikut susunan jadual.</div>
<div class="box warn"><b>Perkara teknikal penting:</b><ul>
<li><b>25 fps:</b> slow motion di bawah 1.0x akan menyebabkan frame berulang (stutter) atau memerlukan interpolasi (risiko ghosting). Untuk elak kedua-duanya, <b>output akan dieksport pada 25 fps</b> (dibenarkan dalam brief: “mengikut kesesuaian footage asal”). <b>Kelajuan paling perlahan ialah 1.0x</b> (masa sebenar), bukan 0.85x.</li>
<li><b>Jurukamera kelihatan dalam cermin</b> bilik air 1 (4:43–4:48 RAW). Bahagian ini dipercepat 2.8x dan grafik Bilik Air 1 diletakkan selepasnya (4:51), apabila cermin sudah tidak kelihatan.</li>
<li>Laluan ruang makan dilalui sebanyak 5 kali (kamera patah balik untuk setiap bilik). Semua dikekalkan (one-take) tetapi dipercepat 2.8x–3x.</li></ul></div>

<h2>4. Senarai 16 ruang</h2>
<div class="tw"><table><tr><th>#</th><th>Ruang</th><th>Dimensi</th><th>RAW</th><th>Grafik dalam video akhir</th><th>Status</th></tr>{roomrows}</table></div>

<h2>5–6. Speed ramping timeline (timestamp asal → akhir)</h2>
<p class="sub">FAST → SLOW → FAST → SLOW. Paparan ruang dan feature luar 1.0x · perjalanan 2.0x–3.0x · pintu 2.5x · naik tangga 1.5x lalu perlahan ke 1.0x di atas. Setiap perubahan menggunakan ease-in/ease-out (0.9 s). Jadual meliputi 0:00 hingga 5:16.04 tanpa jurang: tiada potongan, susunan asal dikekalkan.</p>
<div class="tw"><table><tr><th>Timestamp RAW</th><th>Ruang / aktiviti</th><th>Speed</th><th>Grafik</th><th>Timestamp akhir</th></tr>{rows}</table></div>

<h2>13. Anggaran durasi akhir</h2>
<div class="box warn"><b>{fmt(T)} ({T} s)</b>, melebihi cadangan 60–90 s. RAW ini 5:16 dan kamera berulang kali melalui ruang makan. Dengan kelajuan maksimum 3x (seperti brief) dan 2.7 s untuk setiap grafik, ini durasi paling pendek tanpa pergerakan menjadi terlalu laju.<br><br>
<b>Pilihan:</b><br>(A) Kekalkan ~{fmt(T)} – pacing selesa, ikut had 3x.<br>(B) Laluan berulang melalui ruang makan dipercepat ke 4x–5x dan paparan ruang 2.4 s → anggaran ~2:00–2:10. Pergerakan pada bahagian laju akan terasa lebih pantas.<br>Untuk mencapai 90 s, laluan perlu sekitar 6x atau lebih; ini tidak disyorkan.</div>

<h2>3. Full visual storyboard (screenshot sebenar + grafik + grading)</h2>
<p class="sub">Satu kad bagi setiap segmen. Termasuk imprint concrete, landskap, porch dan naik tangga.</p>
<div class="grid">{cards}</div>

<h2>7. Preview opening hook (0:00–0:03)</h2>
<div class="box">BANGLO SPLIT-LEVEL – Montserrat Bold, putih · JOM TOUR! – Montserrat ExtraBold, kuning, lebih besar · uppercase, tepat di tengah, soft shadow, tiada kotak/border · smooth pop-up berturutan · 3 s · upper-middle, tidak menutup fasad. Gaya sama seperti hook Encik Zudi.</div>
<div class="strip">{strip}</div>

<h2>12. Hook dengan safe zone guidelines</h2>
<div class="prev"><figure><img src='{img('hk/s_big_g.jpg')}'><figcaption><b>Dengan safe zone</b><span>Atas 250 · bawah 450 · kiri 100 · kanan 180 px</span></figcaption></figure><figure><img src='{img('hk/s_big.jpg')}'><figcaption><b>Bersih (seperti video akhir)</b><span>Juga selamat sebagai cover media sosial.</span></figcaption></figure>{safe_prev}</div>
<div class="tw" style="margin-top:12px"><table><tr><th>Grafik</th><th>x (termasuk shadow)</th><th>y</th><th>Safe zone</th></tr>{mrows}</table></div>

<h2>8. House Information Graphics</h2>
<div class="prev">{info_prev}</div><p class="sub">Dipaparkan berperingkat: lokasi + keluasan selepas hook, kemudian bilangan bilik ketika berjalan ke pintu masuk. Tidak serentak dengan grafik lain.</p>

<h2>9. Property Feature Pop-up</h2>
<div class="prev">{feat_prev}</div><p class="sub">Muncul hanya apabila visual berkaitan jelas. Lower-middle, sama kedudukan dengan room pop-up tetapi tidak pernah serentak. Single-line feature dalam kuning Bold; dua baris: putih + kuning.</p>

<h2>10. Room Dimension Pop-up</h2>
<div class="prev">{room_prev}</div><p class="sub">Gaya standard projek Encik Zudi: nama putih Poppins SemiBold, dimensi kuning Bold, subtle shadow, pop-up dan fade-out halus, lower-middle, 2.7 s setiap ruang.</p>
<div class="box"><b>Ending:</b> “Harga asas bermula / RM —” – harga <b>tidak dimasukkan</b> sehingga anda beri angka sebenar. Paparan terakhir di ruang keluarga hingga frame terakhir, tiada outro/CTA.</div>

<h2>11. Colour grading: sebelum (kiri) / selepas (kanan)</h2>
<p class="sub">Kedua-dua imej sudah ditukar HDR→SDR. White balance diukur setiap 0.25 s (pembetulan 70% supaya kehangatan lampu cove kekal), exposure diseimbangkan perlahan, contrast +5%, saturation +3%, highlight roll-off halus. Tiada sharpening tambahan.</p>
<div class="prev">{grades}</div>

<h2>14. Perlu pengesahan anda</h2>
<div class="box warn"><b>1. Ruang A dan Ruang B.</b> Ikut susunan jadual, Ruang A dicadangkan <b>Bilik Utiliti 11’×9’</b> dan Ruang B <b>Bilik Tidur 3 14’×11’</b>. Kedua-duanya kosong, jadi saya tidak meneka. Sila sahkan.
<div class="grid" style="margin-top:12px">{confc}</div></div>
<div class="box warn"><b>2. Ruang Dapur 10’×10’.</b> Ada dua kawasan dapur: kabinet panjang dengan peti sejuk di sebelah tangga (gambar 3) dan dapur kabinet L dengan pintu hitam (gambar 4). Grafik kini diletakkan pada gambar 4. Betul?</div>
<div class="box warn"><b>3. Durasi:</b> pilih A (~{fmt(T)}) atau B (~2:00–2:10).</div>
<div class="box warn"><b>4. Harga asas:</b> sila berikan harga sebenar sebelum render.</div>
<div class="box"><b>Output akhir:</b> MP4 H.264 High, 1080×1920 (9:16), 25 fps, kualiti tinggi, tiada audio track, faststart (boleh dimuat turun terus di telefon).</div>
<p class="sub">Video akhir tidak akan dirender sehingga anda memberi kelulusan.</p></main></body></html>"""
open('/home/user/test/azimah-tour/approval.html','w').write(doc); print(len(doc)//1024,'KB')
