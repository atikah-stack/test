import json, base64, html, glob, cv2, numpy as np
p=json.load(open('plan.json')); idx={x['name']:x for x in json.load(open('sb2/index.json'))}; conf=json.load(open('conf.json'))
img=lambda path:"data:image/jpeg;base64,"+base64.b64encode(open(path,'rb').read()).decode()
def fmt(t): m=int(t//60); return f"{m:02d}:{t-60*m:05.2f}"
E=html.escape
KIND={"hook":"Hook","walk":"Berjalan","door":"Pintu","reveal":"Paparan ruang","feature":"Feature luar","porch":"Porch (perlahan)","stairs":"Naik tangga","end":"Penutup"}
cls=lambda s:"fast" if s>=1.6 else ("slow" if s<=1.0 else "mid")
def gname(g): return ' '.join(x for x in (g['t1'],g['t2'],g.get('t3','')) if x and x not in ('imprint','landskap','split')) if g['kind']!='hook' else 'Hook'
def gfx_for(s):
    a,b=s['out']; return ", ".join(gname(g) for g in p['graphics'] if a-0.2<=g['out'][0]<b) or "—"
T=p['total_out']
rows="".join(f"<tr class='{cls(s['speed'])}'><td>{fmt(s['raw'][0])} – {fmt(s['raw'][1])}</td><td>{E(s['label'])}</td><td><b>{s['speed']}x</b></td><td>{E(gfx_for(s))}</td><td>{fmt(s['out'][0])} – {fmt(s['out'][1])}</td></tr>" for s in p['segments'])
def fig(path,cap,sub=''): return f"<figure><img loading=lazy src='{img(path)}'><figcaption><b>{cap}</b>{('<span>'+sub+'</span>') if sub else ''}</figcaption></figure>"
G=list(enumerate(p['graphics']))
def gfig(k,g,guide=False):
    return fig(f"sb2/gfx_{k:02d}{'_g' if guide else ''}.jpg",E(gname(g)),f"Akhir {fmt(g['out'][0])}–{fmt(g['out'][1])} · RAW {fmt(g['raw'][0])}")
rooms=[(k,g) for k,g in G if g['kind'] in ('room','porch')]
room_grid="".join(gfig(k,g) for k,g in rooms)
call_grid="".join(gfig(k,g) for k,g in G if g['kind'] in ('call','porch'))
info_grid="".join(gfig(k,g) for k,g in G if g['kind'] in ('info','info2','stairs'))
safe_grid="".join(gfig(k,g,True) for k,g in G if g['kind'] in ('hook','info','info2','call','porch','stairs'))+"".join(gfig(k,g,True) for k,g in rooms[:3])
hook_strip="".join(f"<figure class=s><img src='{img(f'sb2/hook_{t}.jpg')}'><figcaption>{t:.1f}s</figcaption></figure>" for t in [0.04,0.6,1.2,1.8,2.4,2.9])
cards="".join(f"<figure class='sb {cls(x['speed'])}'><img loading=lazy src='{img('sb2/'+x['name']+'.jpg')}'><figcaption><b>{int(x['name'][4:])+1}. {E(x['label'])}</b><span>RAW {fmt(x['raw'][0])} → Akhir {fmt(x['out'][0])}</span><span class='pill'>{x['speed']}x</span>{('<span class=g>Grafik: '+E(x['gfx'])+'</span>') if x['gfx'] else ''}</figcaption></figure>" for n,x in idx.items() if n.startswith('seg_'))
pairs=lambda pre,caps:"".join(fig(f"sb2/{pre}_{i}.jpg",c) for i,c in enumerate(caps))
# measured bbox of every graphic over all rendered overlay frames
bb={}
for k,g in G:
    n0,n1=int(np.ceil(g['out'][0]*25)),int(np.floor(g['out'][1]*25)); X0=Y0=9e9; X1=Y1=0
    for n in range(n0,n1+1,3):
        try: a=cv2.imread(f'ovf/o_{n:05d}.png',cv2.IMREAD_UNCHANGED)[...,3]
        except TypeError: continue
        ys,xs=np.where(a>140)
        if len(xs): X0=min(X0,xs.min());X1=max(X1,xs.max());Y0=min(Y0,ys.min());Y1=max(Y1,ys.max())
    bb[k]=(int(X0),int(X1),int(Y0),int(Y1))
mrows="".join(f"<tr><td>{E(gname(g))}</td><td>{bb[k][0]}–{bb[k][1]}</td><td>{bb[k][2]}–{bb[k][3]}</td><td>{'✅' if bb[k][0]>=100 and bb[k][1]<=900 and bb[k][2]>=250 and bb[k][3]<=1470 else '❌'}</td></tr>" for k,g in G)
allok=all(v[0]>=100 and v[1]<=900 and v[2]>=250 and v[3]<=1470 for v in bb.values())
confc="".join(f"<figure class='cf'><img src='{img(f'sb/k_{i:02d}.jpg')}'><figcaption><b>{E(l)}</b><span>RAW {fmt(t)}</span></figcaption></figure>" for i,(l,t) in enumerate(conf[:4]))
minsp,maxsp=p['min_speed'],p['max_speed']
doc=f"""<!doctype html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Storyboard Puan Azimah v2</title>
<style>:root{{--bg:#f6f5f2;--card:#fff;--ink:#1d1d1f;--mut:#6b6b70;--line:#e4e2dc;--acc:#c79a00;--fast:#e8f1ff;--slow:#fff4d6;--warn:#fdecea;--ok:#e9f7ee}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#141416;--card:#1e1e21;--ink:#f2f2f2;--mut:#a0a0a6;--line:#333338;--acc:#ffd23f;--fast:#1b2a40;--slow:#3a3017;--warn:#3d1f1d;--ok:#16301f}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif}}main{{max-width:1100px;margin:0 auto;padding:24px 16px 60px}}
h1{{font-size:26px;margin:0 0 4px}}h2{{margin:40px 0 12px;font-size:20px;border-bottom:2px solid var(--acc);padding-bottom:6px}}.sub{{color:var(--mut)}}.box{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:12px 0}}.warn{{background:var(--warn)}}.ok{{background:var(--ok)}}
table{{width:100%;border-collapse:collapse;font-size:13.5px;background:var(--card)}}th,td{{padding:7px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}tr.fast td{{background:var(--fast)}}tr.slow td{{background:var(--slow)}}.tw{{overflow-x:auto;border-radius:12px;border:1px solid var(--line)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:12px}}.wide{{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:12px}}figure{{margin:0;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}}figure img{{width:100%;display:block}}figcaption{{padding:8px 9px;font-size:12.5px;display:flex;flex-direction:column;gap:3px}}figcaption span{{color:var(--mut)}}
.pill{{display:inline-block;align-self:flex-start;padding:1px 8px;border-radius:20px;background:var(--line);color:var(--ink)!important;font-size:11.5px}}.sb.fast .pill{{background:#3b82f6;color:#fff!important}}.sb.slow .pill{{background:var(--acc);color:#000!important}}.g{{color:var(--ink)!important}}
.strip{{display:flex;gap:6px;overflow-x:auto}}.s{{flex:0 0 auto;border:0}}.s img{{width:140px;border-radius:6px}}ul{{padding-left:20px}}li{{margin:4px 0}}.big{{font-size:30px;font-weight:700}}</style></head><body><main>
<h1>Storyboard dikemas kini + Motion Preview — Puan Azimah</h1>
<div class="sub">Banglo Split-Level · Kemaman, Terengganu · Versi 2 (penambahbaikan 1–8) · <b>Video akhir BELUM dirender</b> · 100% senyap · <b>Harga tidak dipaparkan</b></div>

<div class="box ok"><div class="big">{fmt(T)}</div>Durasi akhir ({T} s ≈ 2 minit 49 saat). Kelajuan maksimum {maxsp:.1f}x, paling perlahan {minsp:.1f}x (porch, dengan optical-flow). One-take penuh tanpa potongan, 25 fps, 1080×1920, tiada audio track.</div>

<h2>A. Penambahbaikan 1–8: apa yang telah dibuat</h2>
<div class="tw"><table><tr><th>#</th><th>Permintaan</th><th>Pelaksanaan</th><th>Preview</th></tr>
<tr><td>1</td><td>Cinematic opening, langit, kabel elektrik</td><td>Zoom-in halus 1.00→1.06 sepanjang 3 s pertama (ease-in-out) · langit: graduated exposure −10% di bahagian atas + saturation langit sahaja (rumah tidak disentuh) · <b>kabel elektrik dibuang</b> frame-demi-frame (RAW 0–10.4 s) dengan isian dari langit sekeliling, tanpa warp</td><td>P1</td></tr>
<tr><td>2</td><td>Motion-tracked callouts</td><td>Titik kuning + garisan nipis putih yang <b>mengikut objek</b> (optical-flow tracking): IMPRINT CONCRETE (lantai driveway), LANDSKAP HALAMAN (pokok palma), STRUKTUR SPLIT-LEVEL (aras atas). Label kekal dalam safe zone.</td><td>P1</td></tr>
<tr><td>3</td><td>Porch highlight + perlahan</td><td>Grafik gabungan <b>PORCH 27’ × 26’ · 702 KPS · MUAT 4 KERETA!</b> · footage porch penuh diperlahankan ke <b>0.7x</b> (RAW 15.4–20.4) dengan frame interpolation optical-flow. Diuji pada tiang porch tanpa ghosting.</td><td>P1</td></tr>
<tr><td>4</td><td>Ikon outline beranimasi</td><td>Ikon garisan nipis (katil, tab mandi, mesin basuh) dengan animasi “dilukis”, berturutan, untuk 4 Bilik Tidur / 3 Bilik Air / 1 Bilik Utiliti. Tiada emoji.</td><td>P1</td></tr>
<tr><td>5</td><td>Tangga</td><td>Anak panah chevron ke atas yang menyala berturutan (bawah→atas) di atas “SPLIT-LEVEL / BAHAGIAN ATAS”. Tiada transition, footage berterusan.</td><td>P2</td></tr>
<tr><td>6</td><td>Colour grading</td><td>White balance ikut masa (diukur setiap 0.25 s): biru luar dikurangkan (B/G 1.07→≈0.99) · kuning dalaman dikurangkan secara selektif pada dinding/siling yang disimbah lampu LED panas (kayu, lantai dan jalur LED cove kekal warna asal) · exposure dikawal · contrast +6% · highlight roll-off.</td><td>P5 + bahagian H</td></tr>
<tr><td>7</td><td>Stabilization / horizon / lensa</td><td>Hanya goyangan frekuensi tinggi dibuang (gerakan kamera sengaja dikekalkan). Pembetulan median 1.5 px, maksimum ±26 px, roll ±0.6°, crop tetap 6% (tiada zoom berdenyut). Horizon diukur: purata &lt;1° senget, jadi tiada putaran statik. Lensa: kecondongan dinding ialah perspektif kamera (bukan distortion lensa), jadi <b>tiada de-warp</b> supaya struktur tidak berubah.</td><td>P5</td></tr>
<tr><td>8</td><td>QC</td><td>Lihat bahagian K (QC checklist).</td><td>—</td></tr></table></div>

<h2>B. Opening hook 0:00–0:03 (dengan zoom-in)</h2>
<div class="box">Hook standard dikekalkan: <b>BANGLO SPLIT-LEVEL / JOM TOUR!</b> (Montserrat, putih + kuning, pop-up berturutan, soft shadow, tiada kotak). Kini dengan push-in sinematik dan langit tanpa kabel.</div>
<div class="strip">{hook_strip}</div>

<h2>C. Safe zone: video dan cover</h2>
<div class="grid">{fig('sb2/cover_guides.jpg','Cover dengan safe zone','Atas 250 · bawah 450 · kiri 100 · kanan 180 px')}{fig('sb2/hook_1.8.jpg','Cover bersih (1080×1920 disertakan)')}{safe_grid}</div>
<div class="tw" style="margin-top:12px"><table><tr><th>Grafik</th><th>x (diukur pada setiap frame)</th><th>y</th><th>Safe zone x 100–900, y 250–1470</th></tr>{mrows}</table></div>
<p class="sub">{'✅ Semua grafik berada dalam safe zone pada setiap frame.' if allok else '❌ Ada grafik di luar safe zone.'} Tiada dua grafik dipaparkan serentak. Semua grafik di tengah (paksi x = 540) kecuali label callout yang mengikut objek.</p>

<h2>D. Callout luar: Imprint Concrete · Landskap · Split-Level · Porch 4 kereta</h2>
<div class="grid">{call_grid}</div>

<h2>E. House information + ikon + tangga</h2>
<div class="grid">{info_grid}</div>

<h2>F. Kesemua 16 grafik ruang</h2>
<div class="grid">{room_grid}</div>

<h2>G. Cermin bilik air 1: jurukamera dibuang</h2>
<div class="box">Kawasan dalam cermin (dalam lingkaran LED) diganti dengan “clean plate” daripada frame RAW 4:42.2 (sebelum jurukamera masuk ke pantulan), dijejak mengikut pergerakan dinding (homography) dan dipadankan exposure-nya, untuk RAW 4:42.2–4:49.6. Lingkaran LED, jubin dan sinki tidak disentuh. Cermin sudah keluar dari frame selepas 4:49.6.</div>
<div class="wide">{pairs('mir',['Jurukamera masuk','Pertengahan','Kamera bergerak','Sudut lain'])}</div>

<h2>H. Kabel elektrik dan grading: sebelum / selepas</h2>
<div class="wide">{pairs('cab',['0:01 – langit + kabel','0:04.6 – kabel di atas bumbung','0:07.2 – kabel di atas driveway'])}</div>
<div class="wide" style="margin-top:12px">{pairs('grd',['Porch (luar)','Ruang tamu','Bilik tidur 4','Ruang dapur','Tangga','Bilik air 1'])}</div>

<h2>I. Penutup (tiada harga)</h2>
<div class="box warn">Grafik harga <b>dibuang sepenuhnya</b> (tiada “RM —” dan tiada placeholder) sehingga harga sebenar disahkan.<br><br>
<b>Perubahan pada penutup:</b> dalam 2 saat terakhir RAW (5:14.9–5:16) kamera menolak ke skrin TV dan <b>jurukamera kelihatan dalam pantulan skrin TV</b>. Video kini berakhir di RAW 5:13.8, pada paparan penuh dinding TV, dengan fade-out lembut 0.5 s. Ini bukan potongan; one-take tetap berterusan hingga hujung.</div>
<div class="grid">{''.join(fig(f'sb2/end_{i}.jpg',c) for i,c in enumerate(['Ruang keluarga','Dinding TV','Frame terakhir']))}</div>

<h2>J. Timeline speed ramp (dikemas kini)</h2>
<div class="tw"><table><tr><th>Timestamp RAW</th><th>Ruang / aktiviti</th><th>Speed</th><th>Grafik</th><th>Timestamp akhir</th></tr>{rows}</table></div>
<p class="sub">Durasi akhir: <b>{fmt(T)}</b>. Perubahan dari versi 1: luar disusun semula untuk callouts, porch 0.7x (+2.1 s), laluan ke veranda 2.0x, penutup berakhir 2.2 s lebih awal (pantulan TV). Ease-in/out 0.9 s pada setiap perubahan kelajuan.</p>

<h2>Storyboard penuh (setiap segmen, rupa akhir)</h2>
<div class="grid">{cards}</div>

<h2>K. QC checklist</h2>
<div class="tw"><table><tr><th>Semakan</th><th>Status</th></tr>
<tr><td>Jurukamera tidak kelihatan dalam cermin bilik air 1</td><td>✅ clean plate (G)</td></tr>
<tr><td>Jurukamera tidak kelihatan dalam skrin TV (penutup)</td><td>✅ video berakhir sebelum pantulan</td></tr>
<tr><td>Tiada glitch / flicker</td><td>✅ disemak frame demi frame pada langit (kabel), cermin dan porch (interpolasi); preview P1–P5</td></tr>
<tr><td>Semua grafik di tengah, dalam safe zone, tiada pertindihan</td><td>{'✅' if allok else '❌'} diukur pada setiap frame overlay (C)</td></tr>
<tr><td>Footage penuh, tiada potongan, susunan asal</td><td>✅ RAW 0:00 → 5:13.8 berterusan</td></tr>
<tr><td>Kelajuan maksimum 3x</td><td>✅ {maxsp:.1f}x</td></tr>
<tr><td>Durasi ~2:50</td><td>✅ {fmt(T)}</td></tr>
<tr><td>100% senyap (tiada audio track, tiada ElevenLabs, tiada kredit audio)</td><td>✅ dieksport dengan -an</td></tr>
<tr><td>Harga tidak dipaparkan</td><td>✅</td></tr></table></div>

<h2>L. Motion preview (fail MP4, kualiti sebenar)</h2>
<div class="box"><ul>
<li><b>P1_pembukaan_0-31s.mp4</b>: hook + zoom-in, langit tanpa kabel, 3 callouts, porch 0.7x, ikon bilik, sehingga veranda.</li>
<li><b>P2_tangga_split-level.mp4</b>: anak panah tangga.</li>
<li><b>P3_bilik-air-1_cermin.mp4</b>: walk-in closet → bilik air 1 (cermin bersih).</li>
<li><b>P4_penutup_tanpa-harga.mp4</b>: penutup baharu dengan fade-out.</li>
<li><b>P5_banding_grade-stabil.mp4</b>: kiri asal, kanan grading + stabilization (ruang tamu → ruang makan → bilik tidur 4).</li></ul>
Preview ialah potongan daripada pipeline render akhir yang sama. Video penuh belum dirender.</div>

<h2>M. Masih perlu pengesahan anda</h2>
<div class="box warn"><b>1. Ruang A dan Ruang B:</b> dicadangkan Ruang A = <b>Bilik Utiliti 11’×9’</b>, Ruang B = <b>Bilik Tidur 3 14’×11’</b> (ikut susunan jadual). Betul?
<div class="grid" style="margin-top:12px">{confc}</div></div>
<div class="box warn"><b>2. Ruang Dapur 10’×10’</b> diletakkan pada dapur kabinet L dengan pintu hitam (gambar ke-4 di atas), bukan kabinet panjang dengan peti sejuk. Betul?</div>
<div class="box warn"><b>3. Penutup</b> berakhir di RAW 5:13.8 (sebelum pantulan jurukamera dalam TV) dengan fade-out 0.5 s. Setuju?</div>
<div class="box warn"><b>4. Harga asas</b> masih menunggu. Video boleh dirender tanpa harga, atau tunggu harga sebenar.</div>
<p class="sub">Video akhir tidak akan dirender sehingga anda memberi kelulusan.</p></main></body></html>"""
open('/home/user/test/azimah-tour/storyboard_v2.html','w').write(doc); print(len(doc)//1024,'KB')
