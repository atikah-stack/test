import json, base64, html
P=json.load(open('plan_m.json')); segt=json.load(open('sbm/seg_t.json')); C=P['check']
img=lambda p:"data:image/jpeg;base64,"+base64.b64encode(open(p,'rb').read()).decode()
E=html.escape
def fmt(t): m=int(t//60); return f"{m:d}:{t-60*m:05.2f}"
cls=lambda s:"fast" if s>=2.0 else ("slow" if s<=1.0 else "mid")
def gname(g): return 'BANGLO SPLIT-LEVEL / JOM TOUR!' if g['kind']=='hook' else ' '.join(x for x in (g['t1'],g['t2'],g.get('t3','')) if x and x not in ('imprint','landskap','split'))
KIND={'hook':'Opening hook','call':'Callout (motion-tracked)','porch':'Porch','info':'Lokasi + keluasan','info2':'Bilik + ikon','room':'Room pop-up','stairs':'Tangga','feat':'Penutup'}
def note(s):
    c,n=s['client_speed'],s['speed']
    if abs(c-n)<0.15: return 'Dikekalkan'
    return 'Diperlahankan (paparan ruang/grafik)' if n<c else 'Dipercepat (laluan berulang)'
T=P['total_out']
segrows="".join(f"<tr class='{cls(s['speed'])}'><td>{fmt(s['master'][0])} – {fmt(s['master'][1])}</td><td>{E(s['label'])}</td><td>{s['client_speed']:.1f}x</td><td><b>{s['speed']}x</b></td><td>{note(s)}</td><td>{fmt(s['out'][0])} – {fmt(s['out'][1])}</td></tr>" for s in P['segments'])
G=list(enumerate(P['graphics']))
grow="".join(f"<tr><td>{i+1}</td><td>{KIND[g['kind']]}</td><td>{E(gname(g))}</td><td>{fmt(g['master'][0])} – {fmt(g['master'][1])}</td><td>{fmt(g['out'][0])} – {fmt(g['out'][1])}</td><td>{g['out'][1]-g['out'][0]:.1f} s</td></tr>" for i,(k,g) in enumerate(G))
def fig(p,cap,sub=''): return f"<figure><img loading=lazy src='{img(p)}'><figcaption><b>{cap}</b>{('<span>'+sub+'</span>') if sub else ''}</figcaption></figure>"
cards="".join(fig(f'sbm/seg_{i:02d}.jpg',f"{i+1}. {E(s['label'])}",f"Master {fmt(s['master'][0])} · akhir {fmt(segt[i])} · {s['client_speed']:.1f}x → {s['speed']}x") for i,s in enumerate(P['segments']))
gfx="".join(fig(f'sbm/gfx_{k:02d}.jpg',E(gname(g)),f"Akhir {fmt(g['out'][0])}") for k,g in G)
safe="".join(fig(f'sbm/gfx_{k:02d}_g.jpg',E(gname(g))) for k,g in G if g['kind'] in ('hook','call','porch','info','info2','stairs','feat'))
doc=f"""<!doctype html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Preview Azimah Master</title>
<style>:root{{--bg:#f6f5f2;--card:#fff;--ink:#1d1d1f;--mut:#6b6b70;--line:#e4e2dc;--acc:#c79a00;--fast:#e8f1ff;--slow:#fff4d6;--warn:#fdecea;--ok:#e9f7ee}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#141416;--card:#1e1e21;--ink:#f2f2f2;--mut:#a0a0a6;--line:#333338;--acc:#ffd23f;--fast:#1b2a40;--slow:#3a3017;--warn:#3d1f1d;--ok:#16301f}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif}}main{{max-width:1100px;margin:0 auto;padding:24px 16px 60px}}
h1{{font-size:26px;margin:0 0 4px}}h2{{margin:40px 0 12px;font-size:20px;border-bottom:2px solid var(--acc);padding-bottom:6px}}.sub{{color:var(--mut)}}.box{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:12px 0}}.warn{{background:var(--warn)}}.ok{{background:var(--ok)}}
table{{width:100%;border-collapse:collapse;font-size:13.5px;background:var(--card)}}th,td{{padding:7px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}tr.fast td{{background:var(--fast)}}tr.slow td{{background:var(--slow)}}.tw{{overflow-x:auto;border-radius:12px;border:1px solid var(--line)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:12px}}figure{{margin:0;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}}figure img{{width:100%;display:block}}figcaption{{padding:8px 9px;font-size:12.5px;display:flex;flex-direction:column;gap:3px}}figcaption span{{color:var(--mut)}}
ul{{padding-left:20px}}li{{margin:4px 0}}.big{{font-size:30px;font-weight:700}}</style></head><body><main>
<h1>Preview: Speed Ramping + Grafik (Master Baharu)</h1>
<div class="sub">Puan Azimah · Banglo Split-Level · Kemaman, Terengganu · <b>Preview, belum final render</b></div>
<div class="box ok"><div class="big">Durasi akhir: {fmt(T)}</div>Master anda: {fmt(P['master_total'])} ({P['master_frames']:,} frame). 1080×1920 · 9:16 · H.264 · 25 fps · <b>tiada audio track</b>.</div>

<h2>Apa yang dibuat, dan apa yang TIDAK dibuat</h2>
<div class="tw"><table><tr><th>Dibuat (2 perkara sahaja)</th><th>Tidak dibuat</th></tr>
<tr><td>1. Smooth speed ramping (ease-in/out 0.9 s)<br>2. Grafik yang diluluskan (reka bentuk sama dengan storyboard)</td>
<td>Tiada cut / trim · susunan kamera tidak diubah · kabel elektrik tidak dibuang · tiada object removal · tiada zoom-in · tiada transition baharu · tiada footage/gambar luar · colour grading anda tidak diubah · tiada crop / reframe · tiada audio</td></tr></table></div>

<h2>Pengesahan: tiada bahagian master dipotong atau dibuang</h2>
<div class="box ok"><ul>
<li>Frame pertama video akhir = <b>frame pertama master</b> (#{C['first_master_frame']}), frame terakhir = <b>frame terakhir master</b> (#{C['last_master_frame']}).</li>
<li>Urutan frame sentiasa ke hadapan (monotonic: {'ya' if C['monotonic'] else 'TIDAK'}), tiada frame berulang ({C['repeats']}), tiada lompatan melebihi {C['max_step']} frame. Lompatan 2–3 frame hanya berlaku pada bahagian laju (2.2x–3x), iaitu ciri biasa mempercepat video, bukan potongan.</li>
<li>Dissolve dan jump cut yang anda buat dalam master dikekalkan seperti asal. Tiada sambungan baharu ditambah.</li>
<li>Warna: frame output dibandingkan dengan frame master yang sama. Beza purata &lt;1 tahap (0–255), anjakan kecerahan 0.02–0.09, iaitu hanya hingar mampatan. <b>Colour grading anda kekal.</b></li>
<li>Framing: tiada crop/zoom; grafik hanya ditindih di atas video.</li></ul></div>

<h2>Analisis speed ramping anda dan cadangan</h2>
<div class="box">Master anda: 1.2x (0:00–0:06) → 1.6–2.5x (0:06–0:22) → 1.7x malar hingga akhir. Setiap frame master ialah satu frame kamera, jadi kelajuan baharu dikira terus pada frame master: <b>satu lengkung kelajuan sahaja, bukan kelajuan bertindih</b> (tiada double speed ramping). 1.0x = masa sebenar (paling perlahan, tiada frame buatan). Had maksimum 3.0x.
<ul><li><b>Dikekalkan</b> (≈1.7x): laluan pendek, sampai atas, ke walk-in closet, ke bilik air 1, penutup ke ruang keluarga.</li>
<li><b>Diperlahankan ke 1.0x:</b> hook, callouts luar, porch, veranda dan setiap 16 ruang (~3.3 s, grafik dipaparkan 2.7 s).</li>
<li><b>Dipercepat ke 2.2–3.0x:</b> laluan berulang melalui ruang makan dan peralihan pintu.</li></ul></div>
<div class="tw"><table><tr><th>Master</th><th>Bahagian</th><th>Master anda</th><th>Baharu</th><th>Tindakan</th><th>Video akhir</th></tr>{segrows}</table></div>
<p class="sub">“Master anda” ialah kelajuan sebenar yang sudah ada dalam master (berbanding masa sebenar).</p>

<h2>Updated graphic timeline</h2>
<div class="tw"><table><tr><th>#</th><th>Jenis</th><th>Grafik</th><th>Master</th><th>Video akhir</th><th>Tempoh</th></tr>{grow}</table></div>
<div class="box warn">Grafik penutup <b>“Dibina oleh MAHLIGAI IDAMAN”</b> ada dalam storyboard yang anda luluskan, jadi saya masukkan (tanpa harga). Jika anda tidak mahu grafik ini, ia boleh dibuang sebelum final render. Tiada grafik harga.</div>

<h2>Safe zone (video + cover)</h2>
<div class="box">Disemak pada <b>setiap frame</b> yang mempunyai grafik (1,787 frame): semua teks, ikon, titik dan garisan callout berada dalam x 100–900, y 250–1470. Grafik center aligned (paksi x = 540); label callout mengikut objek tetapi kekal dalam safe zone. Tiada dua grafik serentak. Garisan safe zone di bawah hanya untuk semakan dan <b>tidak ada dalam video</b>.</div>
<div class="grid">{fig('sbm/cover_1080x1920.jpg','Cover (frame hook, 1080×1920)','Hook tidak terpotong untuk cover TikTok/Reels')}{safe}</div>

<h2>Full visual storyboard (screenshot daripada preview)</h2>
<div class="grid">{cards}</div>
<h3>Kesemua grafik dalam preview</h3><div class="grid">{gfx}</div>

<h2>Anggaran durasi akhir</h2>
<div class="box ok"><div class="big">{fmt(T)}</div>Daripada master {fmt(P['master_total'])}: bahagian ruang lebih perlahan, laluan berulang lebih laju, jadi durasi hampir sama tetapi masa paparan ruang lebih panjang.</div>

<h2>Final output selepas kelulusan</h2>
<div class="box">MP4 H.264 High, 1080×1920 (9:16), 25 fps, kualiti tinggi (CRF 16, preset slow), tiada audio track. Preview ini menggunakan grafik, kelajuan dan warna yang sama; hanya kualiti mampatan lebih rendah supaya fail lebih kecil.</div>
</main></body></html>"""
open('/home/user/test/azimah-tour/preview_master_baharu.html','w').write(doc); print(len(doc)//1024,'KB')
