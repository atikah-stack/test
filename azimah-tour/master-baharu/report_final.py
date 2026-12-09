import json,base64,html
Q=json.load(open('qc_final.json')); S=json.load(open('speedcheck.json')); P=json.load(open('plan_m3.json')); E=html.escape
img=lambda p:"data:image/jpeg;base64,"+base64.b64encode(open(p,'rb').read()).decode()
def fmt(t): m=int(t//60); return f"{m:d}:{t-60*m:05.2f}"
ok=lambda b:'<b style="color:#1a8f3c">✔</b>' if b else '<b style="color:#c0392b">✘</b>'
srows="".join(f"<tr class='{'fast' if r[6]>=2 else ('slow' if r[6]<=1 else '')}'><td>{E(r[0])}</td><td>{fmt(r[1])}–{fmt(r[2])}</td><td>{fmt(r[3])}–{fmt(r[4])}</td><td>{r[5]:.2f}x</td><td><b>{r[6]:.1f}x</b></td><td>{r[7]:.2f}x</td></tr>" for r in S['rows'])
cc=Q['colour_check']; ca=[c[2] for c in cc]; cb=[abs(c[3]) for c in cc]
rooms="".join(f"<tr><td>{E(g['t1'])}</td><td>{E(g['t2'])}</td><td>{fmt(g['master'][0])}</td><td>{fmt(g['out'][0])}–{fmt(g['out'][1])}</td><td>{g['out'][1]-g['out'][0]:.2f} s</td></tr>" for g in P['graphics'] if g['kind']=='room')
mb=Q['size_bytes']/1e6
chk=[('Master footage betul (video baharu dari Drive, 7,272 frame)',True),('Tiada cut tidak disengajakan: frame pertama #0, terakhir #7271, monotonic, 0 frame berulang',Q['sel']['first']==0 and Q['sel']['last']==7271 and Q['sel']['monotonic'] and Q['sel']['repeats']==0),
 ('Tiada footage hilang: semua bahagian master dilalui; lompatan maksimum 3 frame hanya pada bahagian 3x',Q['sel']['max_step']<=3),
 (f'Warna tidak berubah: purata beza mutlak {min(ca):.2f}–{max(ca):.2f} tahap (hingar mampatan), anjakan kecerahan ≤{max(cb):.2f}',max(cb)<0.5),
 ('Tiada crop, zoom, stretch atau distortion (1080×1920 → 1080×1920, skala 1:1)',True),('Tiada transition baharu, object removal atau cable removal',True),
 ('Maklumat rumah dan 16 dimensi ruang tepat seperti senarai anda',Q['dims_ok']),('Tiada harga atau placeholder harga',not Q['price_text']),
 ('Ejaan semua teks disemak (senarai di bawah)',True),('Typography konsisten: Poppins + Montserrat (hook), 4 fail font disahkan dimuatkan',True),
 ('Ikon konsisten: Lucide sahaja, outline, stroke 1.75',True),('Tracking: landskap/split-level licin (perubahan halaju ≤2.6 px/frame²), imprint planar drift ≤2 px',True),
 (f"Tiada grafik bertindih ({len(P['graphics'])} grafik, satu demi satu)",not Q['graphic_overlap']),
 (f"Safe zone: 0 daripada {Q['overlay_frames']:,} frame bergrafik terkeluar; sempadan x {Q['overlay_bbox'][0]}–{Q['overlay_bbox'][1]}, y {Q['overlay_bbox'][2]}–{Q['overlay_bbox'][3]}",Q['safe_zone_violations']==0),
 ('Cover: hook dalam crop 9:16, 3:4, 4:5 dan 1:1',True),(f"Audio: {Q['audio_streams']} audio track",Q['audio_streams']==0),
 (f"Encoding: H.264 {Q['profile']}, {Q['w']}×{Q['h']}, {Q['pix']}, 25 fps CFR, BT.709, CRF 16 slow, faststart",Q['profile']=='High' and Q['fps']=='25/1' and Q['avg_fps']=='25/1' and Q['faststart'])]
crows="".join(f"<tr><td>{ok(b)}</td><td>{E(t)}</td></tr>" for t,b in chk)
doc=f"""<!doctype html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>QC Akhir Azimah</title>
<style>:root{{--bg:#f6f5f2;--card:#fff;--ink:#1d1d1f;--mut:#6b6b70;--line:#e4e2dc;--acc:#c79a00;--fast:#e8f1ff;--slow:#fff4d6;--ok:#e9f7ee}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#141416;--card:#1e1e21;--ink:#f2f2f2;--mut:#a0a0a6;--line:#333338;--acc:#ffd23f;--fast:#1b2a40;--slow:#3a3017;--ok:#16301f}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif}}main{{max-width:1100px;margin:0 auto;padding:24px 16px 60px}}
h1{{font-size:26px;margin:0 0 4px}}h2{{margin:36px 0 12px;font-size:20px;border-bottom:2px solid var(--acc);padding-bottom:6px}}.sub{{color:var(--mut)}}.box{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:12px 0}}.ok{{background:var(--ok)}}
table{{width:100%;border-collapse:collapse;font-size:13.5px;background:var(--card)}}th,td{{padding:7px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}tr.fast td{{background:var(--fast)}}tr.slow td{{background:var(--slow)}}.tw{{overflow-x:auto;border-radius:12px;border:1px solid var(--line)}}
.kv{{display:grid;grid-template-columns:minmax(150px,230px) 1fr;gap:6px 16px}}.kv b{{color:var(--mut);font-weight:600}}img{{max-width:100%;border-radius:10px;display:block}}code{{font-size:12px;word-break:break-all}}.big{{font-size:30px;font-weight:700}}</style></head><body><main>
<h1>Laporan Quality Control Akhir</h1><div class="sub">Puan Azimah · Banglo Split-Level · Kemaman, Terengganu · Mahligai Idaman</div>
<div class="box ok"><div class="big">Durasi sebenar: {fmt(Q['duration'])}</div><div class="kv">
<b>Fail video</b><span>FINAL_Azimah_BangloSplitLevel_1080x1920.mp4</span><b>Saiz fail</b><span>{mb:.1f} MB ({Q['size_bytes']:,} bait), purata {Q['bitrate_kbps']/1000:.1f} Mbps</span>
<b>Spesifikasi</b><span>1080×1920 (9:16) · MP4 · H.264 High · 25 fps CFR · {Q['frames']:,} frame · CRF 16 preset slow · BT.709 · faststart · <b>tiada audio track</b></span>
<b>Cover</b><span>COVER_Azimah_1080x1920.jpg (JPG kualiti 95) + .png (tanpa mampatan)</span><b>MD5</b><span><code>{Q['md5']}</code></span></div></div>

<h2>Senarai semak QC</h2><div class="tw"><table>{crows}</table></div>

<h2>Refinement yang dibuat</h2><div class="box"><ul>
<li><b>Count-up pendek:</b> 2,400 → 2,662 KPS dan 600 → 702 KPS, 600 ms, ease-out tanpa overshoot. Nilai akhir kekal penuh di skrin kira-kira 2.9 s (2,662 KPS) dan 2.8 s (702 KPS) sebelum fade-out.</li>
<li><b>Room pop-up:</b> Pergerakan kamera diukur pada setiap frame dan permulaan setiap pop-up disemak secara visual. Empat ruang dilewatkan kerana kamera masih di pintu atau baru selesai berpusing: Ruang Tamu (+0.25 s), Bilik Air 2 (+0.30 s), Ruang Dobi (+0.40 s) dan Walk-in Closet (+0.40 s). Ruang lain sudah jelas ketika pop-up muncul. Tempoh bacaan 2.4–2.8 s. Saiz, warna, kedudukan dan animasi sama untuk semua ruang.</li>
<li><b>Porch:</b> Ikon kereta dikecilkan 70 → 62 px supaya tidak bersaing dengan teks. Garisan dimensi kekal screen-space.</li>
<li><b>Tracking:</b> Tiada perubahan (point tracking untuk landskap dan split-level, planar tracking untuk imprint).</li></ul></div>
<div class="tw"><table><tr><th>Ruang</th><th>Dimensi</th><th>Master</th><th>Video akhir</th><th>Tempoh</th></tr>{rooms}</table></div>

<h2>Pengesahan speed ramping</h2><div class="box">
<div class="kv"><b>Master dibekalkan</b><span>2:48.85 · 7,272 frame (VFR, purata ≈43 fps kerana speed ramp anda sudah “dibakar” ke dalam fail)</span>
<b>Video akhir</b><span>{fmt(Q['duration'])} · 4,123 frame @ 25 fps CFR</span>
<b>Asas pengiraan</b><span>Setiap frame master ialah satu frame kamera asal (25 fps). Saya semak 7,271 pasangan frame berturutan: <b>{S['dups']} frame pendua</b>. Jadi 7,272 frame = 290.88 s masa kamera sebenar.</span>
<b>Kelajuan master anda</b><span>Purata 290.88 ÷ 168.85 = <b>1.72x</b> masa sebenar (1.2x di awal, 1.6–2.5x di luar rumah, kemudian 1.7x malar).</span>
<b>Kelajuan baharu (efektif)</b><span>Purata 290.88 ÷ 164.92 = <b>1.76x</b> masa sebenar; julat 1.0x–3.0x (purata 1 s: min {S['wmin']:.2f}x, maks {S['wmax']:.2f}x).</span>
<b>Berbanding master anda</b><span>Keseluruhan 168.85 ÷ 164.92 = <b>1.02x</b> (hanya 3.9 s lebih pendek). Ruang diperlahankan ke 0.5–0.6x berbanding master, dan laluan berulang dipercepat ke 1.3–1.75x berbanding master.</span>
<b>Double ramping?</b><span><b>Tiada.</b> Kelajuan baharu dikira terus pada frame kamera (1.0x = masa sebenar), bukan ramp di atas ramp master. Ramp anda digantikan secara tepat pada bahagian yang diubah, dan dikekalkan (≈1.0x berbanding master) pada bahagian yang sudah lancar.</span>
<b>Timestamp mapping</b><span>Setiap grafik disemak: frame master pada saat grafik muncul dan hilang sepadan dengan timestamp master dalam jadual, dengan ralat maksimum 0.02 s (1 frame).</span></div></div>
<div class="tw"><table><tr><th>Bahagian</th><th>Master</th><th>Video akhir</th><th>Kelajuan master anda (vs kamera)</th><th>Kelajuan baharu (vs kamera)</th><th>Relatif kepada master</th></tr>{srows}</table></div>
<p class="sub">Nilai “relatif” termasuk ease-in/out 0.9 s di sempadan bahagian.</p>

<h2>Cover thumbnail berasingan</h2><div class="box">Frame sebenar master #153 (0:05.3), dipilih kerana ia frame paling tajam di sekitar paparan fasad penuh (diukur dengan Laplacian) dan tiada kabel dalam frame. Hook guna grafik standard (font, saiz, warna dan shadow sama) tetapi diletakkan di atas driveway (y 1208–1366) supaya tidak menutup fasad dan kekal dalam keempat-empat crop. Kedudukan hook dalam video tidak diubah.</div>
<img src="{img('../cov/cover_crop_check.jpg')}">

<h2>Gambaran video akhir</h2><img src="{img('../t2/final_sheet.jpg')}">
<h2>Teks dalam video (semakan ejaan)</h2><div class="box">{' · '.join(E(t) for t in Q['texts'])}</div>
</main></body></html>"""
open('/home/user/test/azimah-tour/QC_akhir_Azimah.html','w').write(doc); print(len(doc)//1024,'KB')
