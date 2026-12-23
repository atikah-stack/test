# Phase 2 proposal: room re-map, speed ramp, room overlays (Bahasa Melayu), self-contained HTML.
import base64,io,sys,json
from PIL import Image
S=sys.argv[1]; OUT=sys.argv[2]; R=S+'/raw1/'
def img(p,w=200,crop=None):
    im=Image.open(p).convert('RGB')
    if crop: im=im.crop(crop)
    im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=80)
    return f'<img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" width="{w}">'
seg=json.load(open(R+'w/ramp2.json')); SG=seg['segments']; TOT=seg['total']
tm=json.load(open(R+'w/tour_sched.json')); sch=tm['sched']; V=tm['V']
FR={1:38.5,2:49.5,3:56.5,4:63.5,5:75.5,6:89.5,7:100.0,8:108.3,9:119.5,10:130.0,11:142.5,12:149.0,13:154.5}
PRES=29.6; fmt=lambda x:f'{x:.2f}'
P=[]
P.append(f'''<header><div class="kick">MAHLIGAI IDAMAN · STANDARD HOUSE TOUR WITH PRESENTER · FASA 2 — CADANGAN UNTUK KELULUSAN</div>
<h1>Aliran House Tour, Smart Speed Ramp &amp; Room Overlay</h1>
<p class="sub">Footage: raw1 (1 take, 171.38 s, 59.94 fps). Fail asal tidak diubah · <b>tiada render akhir</b> · tiada muzik/SFX. Semua masa “sumber” = saat dalam fail asal; masa “edit” = saat dalam segmen house tour selepas speed ramp (bermula selepas presenter).</p></header>''')
nroom=sum(1 for s in SG if s['kind'] in('room','door','outro')); 
P.append(f'''<section><h2>0. Ringkasan</h2><ul>
<li><b>Susunan bilik dalam footage sepadan 100% dengan susunan yang disahkan</b> (Porch → … → Bilik Air 3 → Penutup). Tiada bilik perlu disusun semula, dinamakan semula atau ditambah.</li>
<li>House tour sumber <b>29.60–169.40 s (139.8 s)</b> → <b>{TOT:.1f} s</b> selepas speed ramp (−{100*(1-TOT/139.8):.0f}%). Kelajuan: bilik 1.0–1.3×, laluan 1.8–2.6×, presenter 1.0×. Setiap perubahan kelajuan = lengkung ease-in-out 0.9 s (tiada lompatan mendadak).</li>
<li><b>Anggaran durasi akhir ≈ {PRES+TOT:.0f} s</b> (presenter clean cut ≈29.6 s + tour {TOT:.1f} s). Jika clean cut presenter membuang jeda tambahan, jangkaan 2:03–2:08. Blueprint Opsyen B (18.55–24.58 s) dan B-roll English Style menggantikan visual sahaja — durasi tidak berubah.</li>
<li>Overlay 13 bilik: nama (Poppins SemiBold 60 px, putih) + dimensi (Montserrat ExtraBold 48 px, <b>#FFC83D</b>), tengah, y = 620 px, tanpa kotak. Masuk ketika deselerasi, tahan 1.9–4.8 s, keluar sebelum pecutan.</li>
<li>Motion preview penuh (98 s) disediakan dalam 2 versi: <b>bersih</b> dan <b>analisis</b> (paparan kelajuan &amp; masa sumber).</li></ul></section>''')
# 1 room table
rows=''
for r in sch:
    rs=[s for s in SG if s.get('room')==r['no']][0]
    ent=rs['src'][0]; 
    nxt=[s for s in SG if s['src'][0]>=rs['src'][1] and s['kind']=='walk']
    ext=nxt[0]['src'][0] if nxt else rs['src'][1]
    dims=r['dim']
    rows+=f"<tr><td>{r['no']}</td><td><b>{r['name']}</b></td><td>{dims}</td><td>{fmt(ent)}</td><td>{fmt(r['src_in'])}–{fmt(r['src_out'])}</td><td>{fmt(ext)}</td><td>{fmt(rs['out'][0])}</td><td>{rs['speed']}×</td><td>{fmt(r['t_in'])}–{fmt(r['t_out'])}<br><small>tahan {r['t_out']-r['t_in']:.2f} s</small></td></tr>"
pen=SG[-1]
rows+=f"<tr><td>14</td><td><b>Penutup</b></td><td>—</td><td>167.00</td><td>167.00–169.40</td><td>169.40</td><td>{fmt(pen['out'][0])}</td><td>1.0×</td><td>tiada overlay</td></tr>"
P.append(f'''<section><h2>1. Susunan Bilik &amp; Timestamp</h2>
<p>Dikenal pasti dengan semakan bingkai setiap 0.5 s (dan 1 fps untuk keseluruhan). <i>Masuk</i> = kamera melepasi pintu/ambang; <i>showcase</i> = tempoh bilik paling jelas (overlay dipaparkan di sini); <i>keluar</i> = kamera mula meninggalkan bilik.</p>
<table><tr><th>#</th><th>Bilik</th><th>Dimensi disahkan</th><th>Masuk (sumber)</th><th>Showcase (sumber)</th><th>Keluar (sumber)</th><th>Masuk (edit)</th><th>Laju</th><th>Overlay (edit)</th></tr>{rows}</table>
<p class="rec">Nota pengenalpastian: Ruang Keluarga = kawasan terbuka selepas ruang tamu (55–58.5 s, kipas + tingkap berlangsir); Ruang Makan = kawasan langsir emas dengan pintu gelangsar &amp; lampu dinding (88–91.5 s); BT4 = dinding biru, BT3 = pink (langsir khaki+merah), BT2 = lilac (permaidani, almari cermin); BA2 = jubin kelabu; BA3 = jubin segi tiga hitam-putih; Ruang Dobi = pintu belakang hitam + mesin basuh. Mohon tuan sahkan padanan ini (terutama BT2/BT3/BT4 dan Ruang Keluarga/Ruang Makan).</p></section>''')
# 2 full segment plan
rows=''
for s in SG:
    cls='k-walk' if s['kind']=='walk' else ''
    rows+=f"<tr class='{cls}'><td>{fmt(s['src'][0])}–{fmt(s['src'][1])}</td><td>{fmt(s['out'][0])}–{fmt(s['out'][1])}</td><td>{s['dur']:.2f}</td><td><b>{s['speed']}×</b>{'' if abs(s['peak']-s['speed'])<.01 else f'<br><small>puncak sebenar {s[chr(112)+chr(101)+chr(97)+chr(107)]:.2f}×</small>'}</td><td>{s['area']}</td><td>{s['cam']}</td><td>{s['why']}</td></tr>"
# speed chart svg
Wc,Hc=900,170; n=len(V); pts=' '.join(f'{i*Wc/n:.1f},{Hc-10-(v/3)*(Hc-20):.1f}' for i,v in enumerate(V[::3]) for i in [i*3]) 
pts=' '.join(f'{(i/n)*Wc:.1f},{Hc-10-(V[i]/3)*(Hc-20):.1f}' for i in range(0,n,3))
bands=''.join(f'<rect x="{r["t_in"]/TOT*Wc:.1f}" y="0" width="{(r["t_out"]-r["t_in"])/TOT*Wc:.1f}" height="{Hc}" fill="#FFC83D" opacity=".22"/><text x="{r["t_in"]/TOT*Wc+2:.1f}" y="12" font-size="9" fill="#7a5c00">{r["no"]}</text>' for r in sch)
grid=''.join(f'<line x1="0" x2="{Wc}" y1="{Hc-10-(g/3)*(Hc-20):.1f}" y2="{Hc-10-(g/3)*(Hc-20):.1f}" stroke="#ccc" stroke-dasharray="3 3"/><text x="{Wc-24}" y="{Hc-13-(g/3)*(Hc-20):.1f}" font-size="10" fill="#666">{g}×</text>' for g in (1,2,3))
ticks=''.join(f'<text x="{t/TOT*Wc:.1f}" y="{Hc+12}" font-size="10" fill="#666">{t}s</text>' for t in range(0,int(TOT),10))
svg=f'<svg viewBox="0 -2 {Wc} {Hc+16}" width="100%" style="background:#fff;border-radius:8px">{bands}{grid}<polyline points="{pts}" fill="none" stroke="#1f2328" stroke-width="2"/>{ticks}</svg>'
P.append(f'''<section><h2>2. Pelan Smart Speed Ramp</h2>
<p>Graf kelajuan sebenar setiap bingkai (paksi-x = masa edit house tour; jalur kuning = overlay bilik #1–13 dipaparkan). Perhatikan setiap overlay terletak di “lembah” kelajuan — bilik dipaparkan pada ~1×, kemudian baru memecut.</p>{svg}
<table><tr><th>Sumber (s)</th><th>Edit (s)</th><th>Durasi</th><th>Laju</th><th>Kawasan</th><th>Kamera</th><th>Sebab</th></tr>{rows}<tr><td colspan=2><b>Jumlah</b></td><td><b>{TOT:.2f}</b></td><td colspan=4>Sumber 139.80 s → {TOT:.2f} s</td></tr></table>
<h3>Prinsip</h3><ul><li><b>Masuk/keluar ramp</b>: setiap peralihan kelajuan ialah lengkung kosinus 0.9 s di dalam segmen yang lebih laju — kamera “meluncur” masuk ke bilik dan perlahan tepat ketika bilik terbuka.</li>
<li>Segmen laluan pendek (&lt;2 s) tidak sempat mencapai laju sasaran; puncak sebenar ditunjukkan (cth. 1.20–2.00×) — ini disengajakan supaya tiada sentakan.</li>
<li>Bilik air &amp; dobi 1.2–1.3× (ruang kecil, kamera hampir statik — lebih perlahan akan terasa kosong). Ruang Tamu 1.0× (highlight chandelier + reaksi presenter).</li>
<li>Tiada frame blending/optical flow dalam preview (pilih bingkai terdekat daripada 59.94 fps) — pada ≤2.6× ia kekal tajam tanpa ghosting.</li></ul></section>''')
# 3 dead space
P.append('''<section><h2>3. Pergerakan Tidak Perlu, Sudut Berulang &amp; Ruang Mati</h2><table>
<tr><th>Sumber (s)</th><th>Isu</th><th>Tindakan dicadangkan</th></tr>
<tr><td>29.6–35.5</td><td>Berjalan lurus ke porch atas kerikil (sudut sama dengan latar presenter)</td><td>2.6×</td></tr>
<tr><td>52.5–55.0</td><td>Pan laju ke kanan — kabur 53–55 s</td><td>2.2× (kabur jadi ringkas, ~1.8 s)</td></tr>
<tr><td>65.0–68.0</td><td>Pan dalam BT Utama, kipas siling melintas depan kanta (kabur)</td><td>1.9×</td></tr>
<tr><td>78.5–80.5</td><td>Whip pan keluar Bilik Air 1 (kabur 79–80 s)</td><td>2.6× (≈1.1 s)</td></tr>
<tr><td>80.5–88.0</td><td><b>Sudut berulang</b>: merentas BT Utama sekali lagi + kembali melalui Ruang Keluarga</td><td>2.0–2.6× (7.5 s → 3.6 s). Alternatif: potong terus (jump cut) — tidak disyorkan, ia memecahkan aliran satu-take.</td></tr>
<tr><td>91.5–92.5, 102.5–103.5, 123, 136–137, 161</td><td>Whip pan / kabur gerakan antara bilik</td><td>2.2–2.6×</td></tr>
<tr><td>122.5–127.5</td><td>Presenter berdiri lama di pintu hitam BA2 (masa mati)</td><td>2.6×</td></tr>
<tr><td>132.0–135.5 · 156.5–160.0</td><td>Sudut statik berulang dalam BA2 &amp; BA3</td><td>1.8–2.0×</td></tr>
<tr><td>160.0–167.0</td><td>Laluan keluar melalui kawasan berkecah (generator, barang)</td><td>2.6× (7 s → 3.1 s)</td></tr>
<tr><td>169.4–171.4</td><td>Whip pan ekor selepas presenter bersorak</td><td>Dibuang</td></tr></table></section>''')
# 4 overlay spec
P.append(f'''<section><h2>4. Spesifikasi Room Overlay</h2><table>
<tr><th>Elemen</th><th>Spesifikasi</th></tr>
<tr><td>Nama bilik</td><td>Poppins SemiBold 600 · 60 px · huruf besar-kecil seperti disahkan · putih #FFFFFF · jarak huruf +0.02em</td></tr>
<tr><td>Dimensi</td><td>Montserrat ExtraBold 800 · 48 px · <b>#FFC83D</b> · jarak huruf +0.05em · format tepat seperti disahkan (cth. 18’ × 14’) · <b>tiada kaki persegi dikira</b></td></tr>
<tr><td>Kedudukan</td><td>Tengah (x = 540). Garis atas nama y = 620 px, dimensi y = 700 px (zon selamat TikTok/Reels/FB: atas 250, bawah 1470, tepi 100/960)</td></tr>
<tr><td>Kebolehbacaan</td><td>Tanpa kotak/latar/sempadan. Bayang lembut berlapis (2 px + 16 px + 40 px, legap 30–60%) — tidak kelihatan sebagai bentuk, cuma memisahkan teks daripada siling cerah</td></tr>
<tr><td>Animasi</td><td>Masuk: fade + naik 14 px, 0.5 s ease-out; dimensi menyusul 0.12 s kemudian. Keluar: fade + naik 6 px, 0.35 s — selesai sebelum kamera memecut.</td></tr>
<tr><td>Penyegerakan</td><td>Masuk 0.10 s selepas showcase bilik bermula (ketika deselerasi selesai), keluar 0.25 s sebelum showcase tamat. Masa tahan 1.9–4.8 s (min. ≥1.9 s supaya 2 baris boleh dibaca).</td></tr></table>
<h3>Kenapa y = 620 px? (diuji pada 52 bingkai, 4 setiap bilik)</h3>
<table><tr><th>Kedudukan atas</th><th>Bertindih presenter (purata)</th><th>Bingkai bertindih</th><th>Kepadatan butiran (tepi)</th><th>Ulasan</th></tr>
<tr><td>300 (atas)</td><td>3.3%</td><td>10/52</td><td>0.9%</td><td>Menutup chandelier, kipas &amp; siling bertingkat (ciri seni bina)</td></tr>
<tr><td><b>560–700 (tengah-atas) ✔</b></td><td><b>2.0–2.5%</b></td><td><b>3–6/52</b></td><td>1.4–1.6%</td><td>Kawasan dinding/siling kosong; di atas kepala presenter dalam hampir semua bilik</td></tr>
<tr><td>1120–1290 (bawah)</td><td>9.5–11.6%</td><td>24–28/52</td><td>2.1–2.8%</td><td>Bertindih badan presenter, perabot &amp; caption sedia ada</td></tr></table>
<p>Kedudukan bawah juga akan bertembung dengan caption tengah yang telah diluluskan. Pilihan tengah-atas memastikan caption dan overlay tidak pernah bertindih.</p></section>''')
# 5 screenshots
figs=''
for r in sch:
    figs+=f"<figure>{img(R+f'mock_rooms/R{r[chr(110)+chr(111)]:02d}_mid.jpg',200)}<figcaption>#{r['no']} {r['name']} · sumber {FR[r['no']]} s</figcaption></figure>"
cmp=''.join(f"<figure>{img(R+f'mock_rooms/R{n:02d}_{p}.jpg',170)}<figcaption>{['','',''][0]}{ {'high':'Atas (300)','mid':'Tengah-atas (620) ✔','low':'Bawah (1290)'}[p]}</figcaption></figure>" for n in (2,4) for p in ('high','mid','low'))
P.append(f'''<section><h2>5. Screenshot Sebenar Setiap Bilik (dengan overlay)</h2><div class="grid">{figs}</div>
<h3>Perbandingan kedudukan</h3><div class="grid">{cmp}</div>
<h3>Butiran (100%)</h3><p>{img(S+'/raw1/t/legib.jpg',820)}</p></section>''')
P.append(f'''<section><h2>6. Motion Preview</h2><ul>
<li><code>PREVIEW_SpeedRamp_RoomOverlay_bersih.mp4</code> — 720×1280, {TOT:.1f} s, house tour penuh dengan speed ramp + overlay (tanpa audio: audio tour asal ialah senyap digital).</li>
<li><code>PREVIEW_SpeedRamp_RoomOverlay_analisis.mp4</code> — sama, dengan paparan kecil di bawah: kelajuan semasa (kuning = &gt;1.5×), masa sumber, masa edit dan nama segmen.</li></ul>
<p>Preview ini resolusi rendah untuk semakan; render akhir 1080×1920 hanya selepas kelulusan.</p></section>''')
P.append('''<section><h2>7. Perlu Kelulusan / Pengesahan Tuan</h2><ol class="k">
<li>Padanan bilik ↔ footage (Jadual 1), terutamanya BT2/BT3/BT4 dan Ruang Keluarga vs Ruang Makan.</li>
<li>Pelan kelajuan (Jadual 2) — atau mahu versi lebih pantas (sasaran ~90 s) dengan memotong terus segmen sudut berulang 80.5–88.0 s?</li>
<li>Overlay: kedudukan tengah-atas y 620, saiz 60/48 px, animasi fade-naik.</li>
<li>Penutup: kekalkan 167.0–169.4 s pada 1.0× (whip pan ekor dibuang).</li>
<li>Selepas lulus → render akhir 1080×1920 menggabungkan: presenter clean cut, caption tengah, B-roll English Style (pilihan tuan), Blueprint Opsyen B (18.55–24.58 s), speed ramp &amp; overlay. Tiada muzik/SFX sehingga diarahkan.</li></ol></section>''')
css=open(S+'/raw1s/report.py').read().split("css='''")[1].split("'''")[0]
css+='''.grid{display:flex;flex-wrap:wrap;gap:10px}.grid figure{margin:0;max-width:200px}.rec{background:#fff8db;border-left:5px solid #FFC83D;padding:10px 14px;border-radius:8px}'''
open(OUT,'w').write(f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Fasa 2 — Speed Ramp &amp; Room Overlay</title><style>{css}</style></head><body>{"".join(P)}</body></html>')
print('ok')
