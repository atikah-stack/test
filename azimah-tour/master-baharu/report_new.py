import json, base64, html
P=json.load(open('plan_new.json')); idx={x['name']:x for x in json.load(open('sbn/index.json'))}
img=lambda p:"data:image/jpeg;base64,"+base64.b64encode(open(p,'rb').read()).decode()
E=html.escape
def fmt(t): m=int(t//60); return f"{m:d}:{t-60*m:05.2f}"
cls=lambda s:"fast" if s>=2.0 else ("slow" if s<=1.0 else "mid")
def gname(g): return 'Hook' if g['kind']=='hook' else ' '.join(x for x in (g['t1'],g['t2'],g.get('t3','')) if x and x not in ('imprint','landskap','split'))
def gfx_for(s):
    a,b=s['out']; return ", ".join(gname(g) for g in P['graphics'] if a-0.2<=g['out'][0]<b) or "—"
T=P['total_out']
segrows="".join(f"<tr class='{cls(s['speed'])}'><td>{fmt(s['master'][0])} – {fmt(s['master'][1])}</td><td>{E(s['label'])}</td><td>{s['client_speed']}x</td><td><b>{s['speed']}x</b></td><td>{E(gfx_for(s))}</td><td>{fmt(s['out'][0])} – {fmt(s['out'][1])}</td></tr>" for s in P['segments'])
rooms=[g for g in P['graphics'] if g['kind'] in ('room','porch')]
roomrows="".join(f"<tr><td>{i+1}</td><td>{E(g['t1'].replace(' 27’ × 26’',''))}</td><td>{E(g['t2'] if g['kind']=='room' else '27’ × 26’ · 702 KPS')}</td><td>{fmt(g['master'][0])} – {fmt(g['master'][1])}</td><td>{fmt(g['out'][0])} – {fmt(g['out'][1])}</td><td>{g['out'][1]-g['out'][0]:.1f} s</td></tr>" for i,g in enumerate(rooms))
def fig(p,cap,sub=''): return f"<figure><img loading=lazy src='{img(p)}'><figcaption><b>{cap}</b>{('<span>'+sub+'</span>') if sub else ''}</figcaption></figure>"
G=list(enumerate(P['graphics']))
gfxgrid="".join(fig(f'sbn/gfx_{k:02d}.jpg',E(gname(g)),f"Master {fmt(g['master'][0])} · akhir {fmt(g['out'][0])}") for k,g in G)
safegrid="".join(fig(f'sbn/gfx_{k:02d}_g.jpg',E(gname(g))) for k,g in G if g['kind'] in ('hook','call','porch','info','info2','stairs','feat'))
cards="".join(f"<figure class='sb {cls(P['segments'][int(n[4:])]['speed'])}'><img loading=lazy src='{img('sbn/'+n+'.jpg')}'><figcaption><b>{int(n[4:])+1}. {E(P['segments'][int(n[4:])]['label'])}</b><span>Master {fmt(x['master'])} → akhir {fmt(x['t'])}</span><span class='pill'>{P['segments'][int(n[4:])]['client_speed']}x → {P['segments'][int(n[4:])]['speed']}x</span></figcaption></figure>" for n,x in idx.items() if n.startswith('seg_'))
pairs=lambda pre,n,caps:"".join(fig(f"sbn/{pre}_{i}.jpg",c) for i,c in zip(range(n),caps))
doc=f"""<!doctype html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Analisis Master Baharu Azimah</title>
<style>:root{{--bg:#f6f5f2;--card:#fff;--ink:#1d1d1f;--mut:#6b6b70;--line:#e4e2dc;--acc:#c79a00;--fast:#e8f1ff;--slow:#fff4d6;--warn:#fdecea;--ok:#e9f7ee}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#141416;--card:#1e1e21;--ink:#f2f2f2;--mut:#a0a0a6;--line:#333338;--acc:#ffd23f;--fast:#1b2a40;--slow:#3a3017;--warn:#3d1f1d;--ok:#16301f}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif}}main{{max-width:1100px;margin:0 auto;padding:24px 16px 60px}}
h1{{font-size:26px;margin:0 0 4px}}h2{{margin:40px 0 12px;font-size:20px;border-bottom:2px solid var(--acc);padding-bottom:6px}}.sub{{color:var(--mut)}}.box{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:12px 0}}.warn{{background:var(--warn)}}.ok{{background:var(--ok)}}
table{{width:100%;border-collapse:collapse;font-size:13.5px;background:var(--card)}}th,td{{padding:7px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}tr.fast td{{background:var(--fast)}}tr.slow td{{background:var(--slow)}}.tw{{overflow-x:auto;border-radius:12px;border:1px solid var(--line)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:12px}}.wide{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}}figure{{margin:0;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}}figure img{{width:100%;display:block}}figcaption{{padding:8px 9px;font-size:12.5px;display:flex;flex-direction:column;gap:3px}}figcaption span{{color:var(--mut)}}
.pill{{display:inline-block;align-self:flex-start;padding:1px 8px;border-radius:20px;background:var(--line);color:var(--ink)!important;font-size:11.5px}}.sb.fast .pill{{background:#3b82f6;color:#fff!important}}.sb.slow .pill{{background:var(--acc);color:#000!important}}
ul{{padding-left:20px}}li{{margin:4px 0}}.big{{font-size:30px;font-weight:700}}td.y{{color:#1a7f37;font-weight:600}}td.n{{color:#b42318;font-weight:600}}</style></head><body><main>
<h1>Analisis Master Footage Baharu — Puan Azimah</h1>
<div class="sub">Banglo Split-Level · Kemaman, Terengganu · Dibina oleh Mahligai Idaman · Laporan & cadangan sebelum editing · <b>Tiada editing / render dilakukan lagi</b></div>
<div class="box ok"><div class="big">Anggaran durasi akhir: {fmt(T)}</div>Master anda: {fmt(P['master_total'])}. Tiada bahagian master dibuang. Durasi ditentukan oleh masa bacaan grafik (≈2.7 s setiap ruang), bukan dipaksa ke 2:50.</div>

<h2>1. Analisis keseluruhan video baharu</h2>
<div class="tw"><table><tr><th>Perkara</th><th>Dapatan</th></tr>
<tr><td>Fail</td><td>copy_E4C23BDF-42B2-4286-9794-155BFDBBD764.mov (246 MB), satu-satunya fail dalam folder Drive (video lama sudah tiada di folder).</td></tr>
<tr><td>Durasi</td><td><b>2:48.85</b> (168.85 s)</td></tr>
<tr><td>Resolusi</td><td><b>1080×1920 (9:16)</b>, HEVC 8-bit, SDR BT.709 (sudah ditukar dari HDR)</td></tr>
<tr><td>Frame rate</td><td><b>Variable (VFR)</b>: 7,272 frame, purata 43 fps. 0:00–0:06 → 30 fps · 0:06–0:21 → 48–60 fps · 0:21–2:48 → 42.5 fps. Metadata menulis 29.97 fps. Akan ditukar ke frame rate malar (25 fps) semasa render.</td></tr>
<tr><td>Audio</td><td>Ada track AAC yang hampir kosong (2 kbps). Akan dibuang sepenuhnya.</td></tr>
<tr><td>Grafik / teks</td><td>Tiada.</td></tr>
<tr><td>Framing</td><td>Sama 100% dengan rakaman asal (diukur: skala 1.000, putaran 0.0°). Tiada crop, zoom atau stabilization.</td></tr>
<tr><td>Kesinambungan frame</td><td>Setiap frame master ialah satu frame kamera asal (tiada frame hilang atau berulang). Jadi footage boleh diperlahankan hingga kelajuan sebenar (1.0x) <b>tanpa interpolasi</b>.</td></tr></table></div>
<div class="box"><b>Perubahan editing yang anda lakukan (dikesan dengan memadankan setiap frame):</b><ul>
<li><b>Permulaan dipendekkan:</b> video bermula terus di hadapan rumah dengan pokok palma (7.5 s pertama rakaman asal, iaitu pendekatan dari jalan, tidak digunakan).</li>
<li><b>Speed ramping:</b> 1.2x (0:00–0:06) → 1.6–2.5x (0:06–0:22: porch, tangga, veranda, pintu, ruang tamu) → <b>1.7x malar</b> (0:22 hingga akhir).</li>
<li><b>Bahagian 1 dibuang:</b> 8.8 s cermin bilik air 1 (jurukamera dalam cermin), disambung dengan <b>cross-dissolve 0.4 s</b> di master 2:39.4–2:39.8.</li>
<li><b>Bahagian 2 dibuang:</b> 6.3 s keluar dari bilik air 1 ke pintu bilik utama, disambung dengan <b>potongan terus (jump cut)</b> di master 2:42.6.</li>
<li><b>Penutup:</b> berakhir sebelum kamera menolak ke skrin TV, jadi tiada pantulan jurukamera dalam TV.</li>
<li><b>Grading:</b> contrast lebih tinggi, langit lebih dalam, warna lebih neutral daripada rakaman asal.</li></ul></div>
<div class="tw"><table><tr><th>Semakan</th><th>Dapatan</th></tr>
<tr><td>Kelancaran kamera</td><td>Licin (gimbal). Goyangan kecil: median 1.5 px, p95 ≈ 8 px. Tidak ketara pada 1.7x.</td></tr>
<tr><td>Speed ramping sedia ada</td><td>Licin dan natural, tetapi hampir tiada perlahan pada ruang: setiap ruang dilihat ~2 s sahaja (pada 1.7x). Laluan berulang melalui ruang makan juga pada 1.7x, jadi bahagian ini terasa panjang (≈47 s).</td></tr>
<tr><td>Pencahayaan</td><td>Dalaman ≈15–20% lebih gelap daripada sepatutnya. Dinding putih memuncak ~205–225 (bukan ~235), jadi kelihatan kelabu. Tiada highlight terbakar.</td></tr>
<tr><td>White balance</td><td>Luar: sedikit kebiruan (B/G 1.03–1.06, master 0:00–0:16). Dalaman: sedikit hangat (R/G 1.01–1.04). Jauh lebih baik daripada rakaman asal (R/G 1.05).</td></tr>
<tr><td>Susunan ruang</td><td>Sama seperti rakaman asal, kesemua 16 ruang ada. Bilik air 1 kini dilihat dari sudut pancuran/tandas (selepas dissolve).</td></tr>
<tr><td>Kabel elektrik</td><td>Masih kelihatan di langit, master 0:00–0:02.3.</td></tr>
<tr><td>Pantulan</td><td>Cermin bilik air 1: <b>bersih</b> (disemak frame demi frame termasuk semasa dissolve). Skrin TV di penutup: bersih. Kaca walk-in closet, ketuhar, pintu hitam berkilat: tiada pantulan jurukamera yang boleh dikenal pasti. Pintu hitam bilik air 3 (master 1:47.5–1:48.3) memenuhi skrin dengan pantulan cahaya kabur sahaja, jadi dibiarkan.</td></tr></table></div>

<h2>2. Perbandingan video lama dan video baharu</h2>
<div class="tw"><table><tr><th></th><th>RAW asal (lama)</th><th>Master baharu</th></tr>
<tr><td>Durasi</td><td>5:16.04</td><td>2:48.85</td></tr>
<tr><td>Format</td><td>2160×3840 · HEVC 10-bit HDR HLG · 25 fps malar</td><td>1080×1920 · HEVC 8-bit SDR · VFR (purata 43 fps)</td></tr>
<tr><td>Permulaan</td><td>Dari jalan, kabel panjang di langit</td><td>Terus di hadapan rumah, kabel 2.3 s</td></tr>
<tr><td>Cermin bilik air 1</td><td>Jurukamera kelihatan 7 s</td><td>Dibuang (dissolve)</td></tr>
<tr><td>Penutup</td><td>Jurukamera dalam skrin TV</td><td>Berakhir sebelum pantulan</td></tr>
<tr><td>Kelajuan</td><td>1.0x (tiada ramping)</td><td>1.2x → 2.5x → 1.7x malar</td></tr>
<tr><td>Warna</td><td>HDR, perlu tone-mapping, cast kuning dalaman</td><td>SDR sudah digrade, contrast baik, sedikit gelap</td></tr></table></div>
<div class="box">{fig('sbn/oldnew.jpg','Frame sama: kiri RAW lama (tone-mapped), kanan master baharu','Luar · ruang tamu · bilik utiliti · laluan ruang makan')}</div>

<h2>3. Kelebihan video baharu</h2><div class="box"><ul>
<li>Pantulan jurukamera dalam cermin bilik air 1 dan skrin TV sudah tiada. <b>Object removal tidak diperlukan</b>, jadi tiada risiko artifak.</li>
<li>Bermula terus dengan fasad + landskap, sesuai untuk hook.</li>
<li>Grading asas lebih premium (contrast dan langit) daripada rakaman asal.</li>
<li>Kelajuan 1.7x pada laluan pendek terasa natural dan licin.</li>
<li>Semua frame kamera dikekalkan, jadi footage boleh diperlahankan dengan bersih tanpa frame berulang.</li></ul></div>

<h2>4. Kelemahan yang masih ada</h2><div class="box warn"><ul>
<li><b>Kabel elektrik</b> di langit: master 0:00–0:02.3 (betul-betul di bawah hook).</li>
<li><b>Ruang terlalu cepat</b> untuk membaca ukuran: ~2 s setiap ruang pada 1.7x, dan porch/veranda/ruang tamu pada 1.8–2.5x (master 0:06.4–0:24.0).</li>
<li><b>Laluan berulang</b> melalui ruang makan pada 1.7x (master 0:46.6–1:42.2, ≈47 s) terasa panjang.</li>
<li><b>Jump cut</b> di master 2:42.6 (bilik air 1 → pintu bilik utama) memecahkan rasa one-take. Dissolve pertama (2:39.4) pula licin.</li>
<li>Dalaman sedikit gelap; dinding putih kelihatan kelabu.</li>
<li>Fail VFR: perlu ditukar ke frame rate malar untuk upload yang stabil.</li></ul></div>

<h2>5. Bahagian yang dikekalkan</h2><div class="box ok"><ul>
<li>Titik mula, titik akhir, dan kedua-dua bahagian yang anda buang (cermin + laluan keluar bilik air 1). Tiada bahagian lain akan dibuang.</li>
<li>Cross-dissolve di bilik air 1 (2:39.4).</li>
<li>Framing asal (tiada crop/stabilization) dan grading anda sebagai asas.</li>
<li>Kelajuan 1.7x pada laluan pendek, dan naik tangga (1.5x, hampir sama).</li></ul></div>

<h2>6. Bahagian yang perlu ditambah baik (dengan timestamp master)</h2>
<div class="tw"><table><tr><th>Master</th><th>Isu</th><th>Cadangan</th></tr>
<tr><td>0:00–0:02.3</td><td>Kabel elektrik di langit</td><td>Object removal (diuji di bawah, bersih, tiada flicker)</td></tr>
<tr><td>0:00–0:08.9</td><td>Luar 1.2–2.5x, terlalu cepat untuk callout/porch</td><td>1.0x masa sebenar: hook, landskap, split-level, porch</td></tr>
<tr><td>0:13.3–0:24.0</td><td>Veranda dan ruang tamu ~1 s sahaja</td><td>Perlahan ke 1.0x semasa paparan ruang</td></tr>
<tr><td>Setiap ruang (16)</td><td>~2 s, grafik sukar dibaca</td><td>1.0x selama ~3.3 s, grafik 2.7 s</td></tr>
<tr><td>0:46.6–1:42.2</td><td>Laluan berulang 1.7x</td><td>2.5x–3.0x (had maksimum 3x)</td></tr>
<tr><td>2:42.6</td><td>Jump cut</td><td><b>Pilihan:</b> cross-dissolve 0.4 s (sama gaya dengan 2:39.4), tanpa membuang footage. Perlu kelulusan anda.</td></tr>
<tr><td>Dalaman</td><td>Sedikit gelap, putih kelabu</td><td>Exposure +6–10% dan WB ringan sahaja</td></tr>
<tr><td>0:00–0:16</td><td>Langit/fasad sedikit kebiruan</td><td>WB ringan (biru −2.5%)</td></tr></table></div>

<h2>Penilaian semula visual enhancement (hanya yang benar-benar perlu)</h2>
<div class="tw"><table><tr><th>Effect</th><th>Guna?</th><th>Sebab</th></tr>
<tr><td>Natural cinematic grading</td><td class=y>Ringan</td><td>Grading anda sudah baik. Hanya exposure dan WB ringan, tiada “look” tambahan.</td></tr>
<tr><td>Exposure correction</td><td class=y>Ya</td><td>Dalaman ≈15–20% gelap.</td></tr>
<tr><td>White balance correction</td><td class=y>Ringan</td><td>Baki biru di luar dan hangat di dalam, kecil.</td></tr>
<tr><td>Camera stabilization</td><td class=n>Tidak</td><td>Goyangan hanya ~1.5 px. Stabilization akan crop ~6% dan boleh menyebabkan warp.</td></tr>
<tr><td>Zoom-in opening</td><td class=n>Tidak</td><td>Kamera sudah bergerak ke hadapan; zoom tambahan akan crop dan nampak over-edited.</td></tr>
<tr><td>Object removal kabel</td><td class=y>Ya</td><td>Kabel di bawah hook (2.3 s), hasil bersih.</td></tr>
<tr><td>Object removal cermin</td><td class=n>Tidak perlu</td><td>Sudah diselesaikan dengan potongan anda.</td></tr>
<tr><td>Motion-tracked callouts</td><td class=y>Ya, 3 sahaja</td><td>Landskap, Struktur Split-Level, Imprint Concrete: titik + garisan nipis, minimal.</td></tr>
<tr><td>Room Dimension Pop-up</td><td class=y>Ya</td><td>16 ruang, gaya standard yang dipersetujui.</td></tr>
<tr><td>Minimal animated icons</td><td class=y>Ya, sekali</td><td>Hanya pada 4 Bilik Tidur / 3 Bilik Air / 1 Bilik Utiliti. Anak panah tangga: halus, pilihan.</td></tr>
<tr><td>Slow-motion interpolasi</td><td class=n>Tidak</td><td>Paling perlahan 1.0x (masa sebenar), jadi tiada frame buatan.</td></tr></table></div>

<h2>7. Updated Room Dimension Timeline (berdasarkan master baharu)</h2>
<div class="tw"><table><tr><th>#</th><th>Ruang</th><th>Ukuran</th><th>Timestamp master</th><th>Timestamp video akhir</th><th>Masa bacaan</th></tr>{roomrows}</table></div>

<h2>8. Cadangan speed ramping baharu</h2>
<p class="sub">Satu lengkung kelajuan dikira terus daripada frame kamera asal dalam master (bukan kelajuan ditambah di atas kelajuan anda), jadi <b>tiada double speed ramping</b>. “1.0x” = masa sebenar. Ease-in/out 0.9 s pada setiap perubahan. Kuning = perlahan, biru = laju.</p>
<div class="tw"><table><tr><th>Master</th><th>Ruang / aktiviti</th><th>Master anda</th><th>Cadangan</th><th>Grafik</th><th>Video akhir</th></tr>{segrows}</table></div>

<h2>Hook dan safe zone (video + cover)</h2>
<div class="box">Hook standard dikekalkan: BANGLO SPLIT-LEVEL (putih) / JOM TOUR! (kuning), center aligned, lebar 660 px, dalam safe zone atas 250 · bawah 450 · kiri 100 · kanan 180.</div>
<div class="grid">{safegrid}</div>

<h2>Contoh cadangan: kabel, grading, sambungan</h2>
<div class="wide">{pairs('cab',3,['Master 0:00.3','Master 0:01.2','Master 0:02.2'])}</div>
<div class="wide" style="margin-top:12px">{pairs('grd',6,['Fasad','Veranda / pintu','Bilik tidur 4','Ruang dapur','Ruang keluarga','Bilik tidur utama'])}</div>
<div class="box"><b>Sambungan dalam master anda</b> (dikekalkan):{fig('sbn/cut_0.jpg','Dissolve 0.4 s di 2:39.4: licin')}<br>{fig('sbn/cut_1.jpg','Jump cut di 2:42.6: dicadang dissolve 0.4 s')}</div>

<h2>9. Full visual storyboard (screenshot master baharu + grafik dicadangkan)</h2>
<div class="grid">{cards}</div>
<h3>Semua grafik</h3><div class="grid">{gfxgrid}</div>

<h2>10. Anggaran durasi akhir</h2>
<div class="box ok"><div class="big">{fmt(T)}</div>Dikira daripada lengkung kelajuan di atas: had 3x, ruang pada masa sebenar, tiada footage dibuang. Output: MP4 H.264, 1080×1920, 25 fps malar, tanpa audio track.</div>

<h2>Perlu keputusan anda</h2>
<div class="box warn"><ol>
<li>Lulus cadangan speed ramping dan durasi ~{fmt(T)}?</li>
<li>Jump cut 2:42.6: tambah cross-dissolve 0.4 s, atau kekalkan potongan terus?</li>
<li>Callouts (3) dan anak panah tangga: kekalkan atau buang untuk rupa lebih bersih?</li>
<li>Grafik penutup “Dibina oleh MAHLIGAI IDAMAN” (tanpa harga): setuju?</li>
<li>Ukuran 16 ruang mengikut senarai sebelum ini. Ruang A = Bilik Utiliti 11’×9’, Ruang B = Bilik Tidur 3 14’×11’, Ruang Dapur = dapur kabinet L berpintu hitam (seperti cadangan terdahulu).</li></ol>
Harga asas tidak dipaparkan. Tiada audio, tiada ElevenLabs. Editing dan render akan bermula hanya selepas kelulusan anda.</div>
</main></body></html>"""
open('/home/user/test/azimah-tour/analisis_master_baharu.html','w').write(doc); print(len(doc)//1024,'KB')
