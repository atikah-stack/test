import json, base64, html, os
P=json.load(open('plan_m2.json')); C=P['check']; E=html.escape
def fmt(t): m=int(t//60); return f"{m:d}:{t-60*m:05.2f}"
img=lambda p:"data:image/jpeg;base64,"+base64.b64encode(open(p,'rb').read()).decode()
SPEC={
 'hook':('Opening hook (standard Mahligai Idaman)','Tiada (screen-space)','Scale reveal 94→100 % / 90→100 %, stagger 120 ms, cubic-bezier(.22,1,.36,1), JOM TOUR! settle 1.5 %, fade-out 300 ms','Tarik perhatian 2 s pertama + cover','Statik tanpa animasi'),
 'callL':('Motion-tracked callout + leader line','Point tracking (Lucas-Kanade, semakan ke depan/ke belakang)','Anchor dot 300 ms → leader line draw 400 ms → teks 2 baris stagger 100 ms','Tunjuk landskap sebenar','Label screen-space tanpa garisan'),
 'callS':('Architectural callout + leader line','Point tracking pada blok rumah yang ditinggikan','Sama seperti di atas','Tunjuk struktur split-level','Label screen-space'),
 'callI':('Cincin rata di lantai + pointer line','Planar tracking (homography lantai, RANSAC)','Cincin dilukis 450 ms mengikut perspektif lantai, pointer line, label reveal','Tunjuk permukaan imprint concrete','Point tracking dot biasa'),
 'porch':('Dimension line + count-up + 4 ikon kereta','Tiada (screen-space; lihat nota porch)','Teks reveal → garisan dimensi dilukis ke luar 500 ms → 0→702 count-up 900 ms → ikon kereta stagger 120 ms','Jual porch 4 kereta','Teks sahaja (versi storyboard)'),
 'info':('Pin lokasi + count-up keluasan','Tiada (screen-space)','Pin turun 400 ms → teks slide-up → garisan kuning dilukis → 0→2,662 count-up 1.0 s; nilai akhir kekal ±2.6 s','Lokasi dan keluasan rumah','Tanpa count-up'),
 'info2':('Ikon spesifikasi (Lucide)','Tiada (screen-space)','Ikon dilukis (stroke draw 600 ms) stagger 120 ms + teks slide dari kiri','Bilangan bilik','Ikon statik'),
 'room':('Room Dimension Pop-up (standard)','Tiada (screen-space, bawah-tengah)','Nama: scale 95→100 % + slide-up 16 px, 350 ms; dimensi +100 ms; fade-out 300 ms','Nama dan saiz ruang','—'),
 'stairs':('Anak panah arah + teks','Tiada (screen-space)','Teks reveal 350 ms; 3 chevron menyala bawah→atas, kitaran 1.1 s','Tunjuk naik ke bahagian atas','Anak panah statik'),
 'feat':('Penutup branding','Tiada (screen-space)','“Dibina oleh” fade+slide 450 ms → garisan kuning dilukis → MAHLIGAI IDAMAN 500 ms','Branding akhir tanpa memutuskan footage','Teks statik'),
}
def key(g):
    if g['kind']=='call': return {'landskap':'callL','split':'callS','imprint':'callI'}[g['t3']]
    return g['kind']
def gname(g): return 'BANGLO SPLIT-LEVEL / JOM TOUR!' if g['kind']=='hook' else ' '.join(x for x in (g['t1'],g['t2'],g.get('t3','')) if x and x not in ('imprint','landskap','split'))
rows=""
for g in P['graphics']:
    s=SPEC[key(g)]; d=g['out'][1]-g['out'][0]
    rows+=f"<tr><td>{fmt(g['master'][0])}–{fmt(g['master'][1])}</td><td>{fmt(g['out'][0])}–{fmt(g['out'][1])}</td><td><b>{E(gname(g))}</b></td><td>{s[0]}</td><td>{s[1]}</td><td>{s[2]}</td><td>{s[3]}</td><td>{d:.1f} s</td><td>{s[4]}</td></tr>"
srows="".join(f"<tr class='{'fast' if s['speed']>=2 else ('slow' if s['speed']<=1 else '')}'><td>{fmt(s['master'][0])}–{fmt(s['master'][1])}</td><td>{fmt(s['out'][0])}–{fmt(s['out'][1])}</td><td>{E(s['label'])}</td><td>{s['client_speed']:.1f}x</td><td><b>{s['speed']}x</b></td></tr>" for s in P['segments'])
CL=[('01_opening_hook','Opening Hook'),('02_lokasi','Location Graphic'),('03_count_up_slowmo_crop','Number Count-Up (dipotong + 0.5x untuk semakan sahaja)'),
 ('04_landskap_point_tracking','Landskap Motion Tracking'),('05_split_level_callout','Split-Level Architectural Callout'),('06_imprint_planar_tracking','Imprint Concrete Planar Tracking'),
 ('07_porch_dimension','Porch Dimension Animation'),('08_ikon_spesifikasi','Property Specification Icons'),('09_room_popup','Room Dimension Pop-up'),
 ('10_tangga_arah','Staircase Directional Animation'),('11_penutup_branding','Ending Branding'),('12a_speed_ramp_ruang_tamu_makan','Speed Ramping: ruang tamu → laluan → ruang makan'),('12b_speed_ramp_laluan_3x','Speed Ramping: laluan berulang 3x → bilik utiliti')]
cl="".join(f"<tr><td>{i+1 if not k.startswith('12') else '12'+k[2]}</td><td>{n}</td><td><code>{k}.mp4</code></td></tr>" for i,(k,n) in enumerate(CL))
th="".join(f"<figure><img src='{img(p)}'><figcaption>{c}</figcaption></figure>" for p,c in json.load(open('thumbs.json')))
doc=f"""<!doctype html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Motion Preview Azimah</title>
<style>:root{{--bg:#f6f5f2;--card:#fff;--ink:#1d1d1f;--mut:#6b6b70;--line:#e4e2dc;--acc:#c79a00;--fast:#e8f1ff;--slow:#fff4d6;--warn:#fdecea;--ok:#e9f7ee}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#141416;--card:#1e1e21;--ink:#f2f2f2;--mut:#a0a0a6;--line:#333338;--acc:#ffd23f;--fast:#1b2a40;--slow:#3a3017;--warn:#3d1f1d;--ok:#16301f}}}}
*{{box-sizing:border-box}}body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif}}main{{max-width:1200px;margin:0 auto;padding:24px 16px 60px}}
h1{{font-size:26px;margin:0 0 4px}}h2{{margin:40px 0 12px;font-size:20px;border-bottom:2px solid var(--acc);padding-bottom:6px}}.sub{{color:var(--mut)}}.box{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:12px 0}}.warn{{background:var(--warn)}}.ok{{background:var(--ok)}}
table{{width:100%;border-collapse:collapse;font-size:13px;background:var(--card)}}th,td{{padding:7px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}th{{position:sticky;top:0;background:var(--card)}}tr.fast td{{background:var(--fast)}}tr.slow td{{background:var(--slow)}}.tw{{overflow-x:auto;border-radius:12px;border:1px solid var(--line)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:12px}}figure{{margin:0;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}}figure img{{width:100%;display:block}}figcaption{{padding:7px 9px;font-size:12px}}
.kv{{display:grid;grid-template-columns:minmax(140px,220px) 1fr;gap:6px 16px}}.kv b{{color:var(--mut);font-weight:600}}ul{{padding-left:20px}}li{{margin:4px 0}}.big{{font-size:30px;font-weight:700}}code{{font-size:12px}}</style></head><body><main>
<h1>Motion Preview & Pakej Kelulusan Pra-Render</h1>
<div class="sub">Puan Azimah · Banglo Split-Level · Kemaman, Terengganu · Master: video baharu yang anda edit separuh · <b>belum final render</b></div>
<div class="box ok"><div class="kv"><b>Durasi master</b><span>{fmt(P['master_total'])} ({P['master_frames']:,} frame, 1080×1920, HEVC, kamera 25 fps)</span>
<b>Anggaran durasi akhir</b><span><b>{fmt(P['total_out'])}</b> (preview v2 sebenar: {P['frames']:,} frame @ 25 fps)</span>
<b>Font</b><span>Poppins (SemiBold/Bold/ExtraBold) + Montserrat (hook sahaja): 2 family, sama seperti storyboard. Keempat-empat fail font dimuatkan dan disahkan dalam enjin render (document.fonts.check = true).</span>
<b>Ikon</b><span>Satu library sahaja: <b>Lucide</b> v0.460.0 (ISC, percuma): map-pin, bed-double, bath, door-closed (bilik utiliti), car. Outline, stroke 1.75 seragam. Tiada emoji/sticker.</span>
<b>Audio</b><span>Tiada audio track langsung.</span></div></div>

<h2>Motion previews (MP4)</h2>
<div class="box">Semua klip dirender daripada <b>frame dan pergerakan sebenar master baharu</b>, dengan speed ramp dan grafik yang sama seperti video akhir. Klip 03 dipotong dan diperlahankan 0.5x supaya angka mudah disemak, dan klip 12a/12b ada paparan kelajuan. Kedua-duanya <b>untuk preview sahaja</b> dan tidak akan ada dalam video akhir. Preview penuh v2 juga disediakan.</div>
<div class="tw"><table><tr><th>#</th><th>Preview</th><th>Fail</th></tr>{cl}</table></div>

<h2>Jadual efek (timestamp master baharu)</h2>
<div class="tw"><table><tr><th>Source Timestamp</th><th>Final Timestamp</th><th>Scene</th><th>Selected Effect</th><th>Tracking Method</th><th>Animation</th><th>Purpose</th><th>Duration</th><th>Alternative</th></tr>{rows}</table></div>

<h2>Speed ramping (visual interest)</h2>
<div class="box">Satu lengkung kelajuan sahaja dikira terus pada frame master (bukan ramp di atas ramp). Peralihan kelajuan menggunakan ease-in/out kira-kira 0.9 s. Kelajuan paling tinggi ialah 3.0x dan paling rendah 1.0x. <b>Kenapa minimum 1.0x, bukan 0.85x?</b> Bawah 1.0x memerlukan frame diulang (menyebabkan stutter) atau frame dijana dengan optical flow (boleh menyebabkan ghosting/artifak pada garisan seni bina). Kedua-duanya bercanggah dengan arahan anda, jadi 1.0x (masa sebenar kamera) digunakan untuk ruang, ciri seni bina dan penutup.</div>
<div class="tw"><table><tr><th>Master</th><th>Video akhir</th><th>Bahagian</th><th>Master anda</th><th>Baharu</th></tr>{srows}</table></div>

<h2>Teknik tracking dipilih dan kualiti diukur</h2>
<div class="box"><ul>
<li><b>Landskap Halaman:</b> point tracking dengan semakan ke depan/ke belakang. Gerakan titik licin: perubahan halaju ≤2.6 px/frame², tiada lompatan.</li>
<li><b>Struktur Split-Level:</b> point tracking pada blok atas yang ditinggikan. Perubahan halaju ≤1.3 px/frame².</li>
<li><b>Imprint Concrete:</b> <b>planar tracking</b> (homography lantai dikira setiap frame, ≥479 titik ciri, ralat reprojeksi median ≤0.2 px). Drift berbanding padanan terus ORB: <b>≤2 px</b> dalam 73 frame. Cincin ini sebuah bulatan yang berada rata di lantai dan mengikut perspektif lantai.</li>
<li><b>Porch, tangga, room pop-up, lokasi, ikon, penutup:</b> screen-space, seperti yang anda minta.</li>
<li><b>Tidak digunakan:</b> 3D camera tracking (tiada solver 3D dalam persekitaran ini dan tidak diperlukan), occlusion masking (tiada grafik melintasi objek di hadapan), motion blur grafik (grafik hampir statik atau bergerak perlahan, jadi blur tidak menambah nilai).</li></ul></div>
<div class="box warn"><b>Nota porch:</b> Sempadan porch 27’ × 26’ tidak kelihatan sepenuhnya dalam satu frame. Kamera dekat dengan tiang, dan lantai imprint bersambung dengan kawasan bawah rumah. Garisan ukuran yang ditrack di atas lantai berisiko memberi gambaran saiz fizikal yang salah. Jadi garisan dimensi dipaparkan sebagai elemen grafik <b>screen-space</b> di bawah tajuk “PORCH 27’ × 26’”, bukan dilukis atas lantai.</div>

<h2>Safe zone dan cover</h2>
<div class="box"><ul><li>Margin kerja: atas 250, bawah 450, kiri 100, kanan 180 px. Disemak pada <b>setiap</b> frame grafik (1,787 frame): <b>0 frame terkeluar</b>; kotak sempadan keseluruhan x 104–897, y 260–1451.</li>
<li>Hook (y 338–496) <b>kekal penuh</b> dalam crop 9:16, 3:4 (grid TikTok/Instagram) dan 4:5 (feed Instagram).</li>
<li><b>Crop 1:1 (tengah): hook terpotong di bahagian atas</b>, kerana 1:1 hanya mengambil y 420–1500. Jika anda guna cover 1:1 (contohnya grid Facebook Page), saya cadangkan fail cover berasingan dengan hook diletakkan lebih rendah. Video tidak perlu diubah. Kedudukan hook tidak diubah kerana ia sebahagian daripada reka bentuk yang diluluskan.</li>
<li>Garisan safe zone tidak ada dalam video.</li></ul></div>

<h2>Gambaran grafik v2 (daripada preview v2)</h2><div class="grid">{th}</div>

<h2>Had teknikal dan risiko render</h2>
<div class="box"><ul>
<li>Master ialah HEVC VFR. Ia dinyahkod dengan passthrough supaya setiap frame dikira tepat (7,272/7,272 frame), dan output ialah 25 fps CFR, sama dengan kadar kamera asal.</li>
<li>Pada bahagian 2.2x–3x, satu frame output melangkau 2–3 frame master. Ini kesan biasa mempercepat video, bukan potongan. Tiada frame berulang dan tiada interpolasi.</li>
<li>Tracking imprint mengikut setiap frame master yang dipilih. Pada peralihan 2.4x→1.2x, langkah cincin kadang-kadang dua kali ganda kerana footage juga bergerak dua kali ganda, jadi cincin kekal melekat pada lantai.</li>
<li>Render tempatan percuma (ffmpeg + Chromium). Tiada perkhidmatan berbayar dan tiada ElevenLabs.</li></ul></div>

<h2>Pengesahan footage</h2>
<div class="box ok"><ul><li>Frame pertama = frame master #{C['first_master_frame']}, frame terakhir = frame master #{C['last_master_frame']}. Urutan monotonic, {C['repeats']} frame berulang, langkah maksimum {C['max_step']} frame.</li>
<li>Dissolve dan jump cut anda kekal. Tiada cut, trim, crop, zoom, transition, object removal, cable removal atau perubahan warna. Beza warna output berbanding master: &lt;1 tahap (0–255).</li>
<li>Maklumat dan dimensi sama dengan senarai anda. Tiada harga atau placeholder harga.</li></ul></div>

<h2>Final export (selepas kelulusan)</h2>
<div class="box">9:16, 1080×1920, MP4 H.264 High, 25 fps, CRF 16 preset slow, tiada audio. Selepas final render, saya akan sahkan durasi sebenar dan sediakan laporan QC akhir.</div>
</main></body></html>"""
open('/home/user/test/azimah-tour/motion_preview_kelulusan.html','w').write(doc); print(len(doc)//1024,'KB')
