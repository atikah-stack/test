import json, base64, html
p=json.load(open('plan.json')); shots=json.load(open('shots.json')); conf=json.load(open('conf.json'))
def img(path): return "data:image/jpeg;base64,"+base64.b64encode(open(path,'rb').read()).decode()
def fmt(t):
    m=int(t//60); s=t-60*m; return f"{m:02d}:{s:05.2f}"
KIND={"hook":"Hook","walk":"Berjalan / laju","door":"Pintu / peralihan","reveal":"Paparan ruang","end":"Penutup"}
def gfx_for(seg):
    a,b=seg['raw']; return ", ".join((g['t1']+' '+g['t2']).strip() if g['kind']!='hook' else 'Hook' for g in p['graphics'] if a-0.5<=g['raw'][0]<b) or "—"
def spdcls(s): return "fast" if s>=1.6 else ("slow" if s<1.0 else ("norm" if s<1.3 else "mid"))
rows="".join(f"<tr class='{spdcls(s['speed'])}'><td>{fmt(s['raw'][0])} – {fmt(s['raw'][1])}</td><td>{html.escape(s['label'])}</td><td><b>{s['speed']}x</b></td><td>{html.escape(gfx_for(s))}</td><td>{fmt(s['out'][0])} – {fmt(s['out'][1])}</td></tr>" for s in p['segments'])
cards="".join(f"""<figure class='sb {spdcls(s['speed'])}'><img src='{img(f"sb/c_{s['i']:02d}.jpg")}'><figcaption><b>{s['i']+1}. {html.escape(s['label'])}</b><span>RAW {fmt(s['raw'])} → Akhir {fmt(s['out'])}</span><span class='pill'>{s['speed']}x · {KIND[s['kind']]}</span>{('<span class=g>Grafik: '+html.escape(s['gfx'])+'</span>') if s['gfx'] else ''}</figcaption></figure>""" for s in shots)
props={0:"Ruang tamu 22’×17’",1:"Ruang makan 17’×12’",2:"Ruang keluarga 15’×12’",3:"Bilik tidur utama 17’×17’",4:"Bilik tidur 2",5:"Bilik tidur 3",6:"Bilik tidur 4",7:"Bilik tidur 5",8:"Bilik air 1",9:"Bilik air 2",10:"Bilik air 3",11:"Bilik air 4"}
confc="".join(f"<figure class='cf'><img src='{img(f'sb/k_{i:02d}.jpg')}'><figcaption><b>{html.escape(l)}</b><span>RAW {fmt(t)}</span><span class='pill q'>Cadangan: {props[i]}</span></figcaption></figure>" for i,(l,t) in enumerate(conf))
g=lambda i: img(f"sb/c_{i:02d}.jpg")
doc=f"""<!doctype html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Kelulusan Tour Encik Zudi</title>
<style>
:root{{--bg:#f6f5f2;--card:#fff;--ink:#1d1d1f;--mut:#6b6b70;--line:#e4e2dc;--acc:#c79a00;--fast:#e8f1ff;--slow:#fff4d6;--warn:#fdecea}}
@media (prefers-color-scheme:dark){{:root:not([data-theme=light]){{--bg:#141416;--card:#1e1e21;--ink:#f2f2f2;--mut:#a0a0a6;--line:#333338;--acc:#ffd23f;--fast:#1b2a40;--slow:#3a3017;--warn:#3d1f1d}}}}
*{{box-sizing:border-box}} body{{margin:0;background:var(--bg);color:var(--ink);font:15px/1.55 -apple-system,Segoe UI,Roboto,sans-serif}}
main{{max-width:1100px;margin:0 auto;padding:24px 16px 60px}} h1{{font-size:26px;margin:0 0 4px}} h2{{margin:40px 0 12px;font-size:20px;border-bottom:2px solid var(--acc);padding-bottom:6px}}
.sub{{color:var(--mut)}} .box{{background:var(--card);border:1px solid var(--line);border-radius:12px;padding:16px 18px;margin:12px 0}}
.warn{{background:var(--warn)}} table{{width:100%;border-collapse:collapse;font-size:13.5px;background:var(--card)}} th,td{{padding:7px 8px;border-bottom:1px solid var(--line);text-align:left;vertical-align:top}}
th{{position:sticky;top:0;background:var(--card)}} tr.fast td{{background:var(--fast)}} tr.slow td{{background:var(--slow)}} .tw{{overflow-x:auto;border-radius:12px;border:1px solid var(--line)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:12px}} figure{{margin:0;background:var(--card);border:1px solid var(--line);border-radius:10px;overflow:hidden}}
figure img{{width:100%;display:block}} figcaption{{padding:8px 9px;font-size:12.5px;display:flex;flex-direction:column;gap:3px}} figcaption span{{color:var(--mut)}}
.pill{{display:inline-block;align-self:flex-start;padding:1px 8px;border-radius:20px;background:var(--line);color:var(--ink)!important;font-size:11.5px}}
.sb.fast .pill{{background:#3b82f6;color:#fff!important}} .sb.slow .pill,.sb.norm .pill{{background:var(--acc);color:#000!important}}
.q{{background:#e11d48!important;color:#fff!important}} .g{{color:var(--ink)!important}}
.prev{{display:grid;grid-template-columns:repeat(auto-fill,minmax(200px,1fr));gap:12px}} ul{{padding-left:20px}} li{{margin:4px 0}} code{{background:var(--line);padding:1px 5px;border-radius:4px}}
.legend span{{display:inline-block;padding:2px 10px;border-radius:6px;margin-right:6px;font-size:12.5px}}
</style></head><body><main>
<h1>One-Take House Tour — Encik Zudi</h1>
<div class="sub">Kg. Bunut Susu, Pasir Mas, Kelantan · Pakej kelulusan v3 (hook baharu) · Belum ada video akhir dirender</div>

<h2>Perubahan dalam versi 3</h2>
<div class="box"><ul>
<li><b>Hook baharu:</b> “Harga asas bermula” (label kecil) → BAJET BAWAH <span style="background:#FFD23F;color:#111;padding:0 6px;border-radius:4px;font-weight:800">RM400K</span> → BESAR MANA RUMAH → BOLEH BINA?. Kedudukannya di langit, tidak menutup fasad.</li>
<li><b>Maklumat rumah:</b> 📍 Kg. Bunut Susu, Pasir Mas + 2,320 KPS kini 3.3 s (sebelum ini 2.7 s). Approach diperlahankan 3.0x → 2.4x. “5 Bilik Tidur / 4 Bilik Air” 2.6 s.</li>
<li><b>Speed ramping:</b> setiap ruang 0.85x. Ruang pendek (ruang keluarga dan 4 bilik air) 0.75x supaya grafik ≥2 s. Penutup 0.7x. Perpindahan 2.0x–3.0x. Curve kini ease-in/ease-out sebenar (tingkap Hann 0.9 s), dan grafik hanya muncul ≥0.3–0.4 s selepas kelajuan mula perlahan serta hilang sebelum kelajuan naik semula.</li>
<li><b>Room pop-up:</b> nama ruang 56 → 65 px (+16%), ukuran 100 → 108 px kuning Bold. Tiada kotak background, hanya shadow halus.</li>
<li><b>Colour grading:</b> white balance setiap ruang (dari v2), ditambah highlight roll-off halus supaya tingkap tidak terlalu terbakar.</li>
<li><b>Penutup:</b> RM383,000 dibesarkan 124 → 150 px, kuning, Poppins ExtraBold. Dipaparkan 3.1 s.</li>
</ul></div>
<h2>A. Analisis video RAW</h2>
<div class="box"><ul>
<li><b>Fail:</b> “silent tour” daripada folder Google Drive (berjaya diakses dan dimuat turun).</li>
<li><b>Durasi:</b> 1:40.24 (100.24 saat), 4,781 frame.</li>
<li><b>Resolusi:</b> 1080 × 1920 (9:16), HEVC, warna SDR bt709.</li>
<li><b>Frame rate:</b> 48 fps (variable, purata 47.7 fps). Ini membolehkan slow motion sehingga 0.625x pada output 30 fps tanpa sebarang frame berulang.</li>
<li><b>Audio asal:</b> bunyi persekitaran sahaja (silent tour). Akan diganti sepenuhnya dengan muzik.</li>
<li><b>Kualiti:</b> tajam, pergerakan kamera licin (gimbal/stabil), eksposur keseluruhan baik. Stabilization tambahan <b>tidak dicadangkan</b> kerana ia akan crop dan mengubah framing.</li>
</ul></div>
<div class="box"><b>Ruang dikenal pasti (ikut perjalanan kamera sebenar):</b>
<ol><li>Luar rumah / hadapan (0:00–0:10)</li><li>Veranda (0:11–0:15)</li><li>Pintu utama → Ruang tamu, siling cove + partition kayu (0:17–0:22)</li><li>Ruang sebelah dengan kipas &amp; tingkap (0:24–0:26)</li><li>Melalui pintu gelangsar kaca → ruang bersiling cove menghadap jalan (0:28–0:31)</li><li>Dapur kering – kabinet hitam, island, lampu loket (0:32–0:35)</li><li>Dapur basah – sinki, hood, dinding kuning (0:36–0:40)</li><li>Ruang dobi (0:40–0:43)</li><li>Patah balik melalui dapur → ruang tamu → koridor (0:43–0:51)</li><li>Bilik tidur A (pintu corak daun) + bilik air A</li><li>Koridor → Bilik tidur B (dinding hijau) + bilik air B (jubin hijau)</li><li>Bilik tidur C (dinding biru, tiada aircond)</li><li>Bilik tidur D (dinding biru, ada aircond) + bilik air C (jubin gelap)</li><li>Bilik tidur E (dinding merah jambu) + bilik air D (jubin hijau)</li><li>Koridor → kembali ke ruang tamu (penutup, 1:38–1:40)</li></ol>
Jumlah: <b>5 bilik tidur dan 4 bilik air</b>, sepadan dengan maklumat rumah.</div>
<div class="box warn"><b>Bahagian bermasalah / perlu perhatian:</b><ul>
<li><b>Pintu dihayun laju</b> (motion blur kuat): 0:15–0:16, 0:27–0:28, 0:31–0:32, 0:46–0:47, 0:55, 1:03, 1:07, 1:12, 1:16–1:17, 1:22, 1:25–1:26, 1:31–1:32, 1:36. Bahagian ini <b>tidak</b> dipercepatkan melebihi 2x supaya tidak memeningkan.</li>
<li><b>Tangan jurukamera</b> kelihatan memulas tombol pintu: 0:16, 1:03, 1:12, 1:17, 1:22, 1:26, 1:31. Dikekalkan kerana footage tidak boleh dipotong.</li>
<li><b>Eksposur menurun</b> sekejap semasa masuk pintu utama (0:15–0:16, dari luar yang terang ke dalam). Akan diseimbangkan dengan pembetulan exposure yang halus.</li>
<li><b>Tingkap sedikit overexposed</b> di dapur basah/dobi (0:41), bilik tidur A (0:51) dan bilik air D (1:35). Kecil, tidak menjejaskan.</li>
<li><b>Dapur (0:32–0:45)</b>: kamera bergerak berterusan tanpa berhenti. Speed dikekalkan 1.0x supaya tidak laju sangat.</li>
</ul></div>

<h2>B. Speed ramping timeline</h2>
<div class="legend"><span style="background:var(--fast)">Laju (≥1.6x)</span><span style="background:var(--slow)">Perlahan (&lt;1.0x)</span><span style="border:1px solid var(--line)">Normal 1.0–1.5x</span></div>
<p class="sub">Setiap pertukaran kelajuan menggunakan curve licin (cosine ramp ~0.6 s). Paparan ruang 0.85x (ruang pendek 0.75x, penutup 0.7x); perpindahan 2.0x–3.0x; hook 1.0x. Ease-in/out 0.9 s. Laju minimum 0.7x pada sumber 48 fps masih memberi 33.6 frame sumber sesaat untuk output 30 fps, jadi tiada frame berulang dan tiada interpolasi. Jadual meliputi 0:00 hingga 1:40.24 tanpa jurang: setiap segmen bermula tepat di mana segmen sebelumnya tamat.</p>
<div class="tw"><table><thead><tr><th>Timestamp RAW</th><th>Ruang / aktiviti</th><th>Speed</th><th>Grafik</th><th>Timestamp akhir</th></tr></thead><tbody>{rows}</tbody></table></div>
<div class="box"><b>Anggaran durasi akhir: {fmt(p['total_out'])} ({p['total_out']} s)</b>, melebihi sasaran 60–75 s kerana setiap ruang diperlahankan ke 0.85x/0.75x seperti diminta. Semua 16 ruang mendapat ≥2.0 s grafik. Output 30 fps.</div>

<h2>C. Storyboard (screenshot sebenar daripada RAW + grafik cadangan)</h2>
<p class="sub">Setiap kad ialah satu segmen. Biru = bahagian dipercepat, kuning = bahagian paparan ruang (perlahan/normal). Grade warna baharu (white balance setiap ruang) sudah diaplikasikan.</p>
<div class="grid">{cards}</div>

<h2>D. Preview grafik</h2>
<div class="prev">
<figure><img src="{g(0)}"><figcaption><b>Opening hook baharu (0:00–0:03)</b><span>Harga asas bermula: SemiBold 32px, putih · BAJET BAWAH: Bold 62px, putih · RM400K: ExtraBold 66px, teks gelap atas label kuning (pop-up berasingan) · BESAR MANA RUMAH: ExtraBold 76px, kuning · BOLEH BINA?: ExtraBold 100px, kuning. Bermula y=190 px, di langit, tidak menutup fasad.</span></figcaption></figure>
<figure><img src="{g(1)}"><figcaption><b>Maklumat rumah 1 (0:03–0:06.3)</b><span>Ikon lokasi + Kg. Bunut Susu, Pasir Mas: SemiBold 44px, putih · garis kuning · 2,320 KPS: Bold 84px, kuning. Di bahagian atas, tidak bertindih dengan grafik ruang.</span></figcaption></figure>
<figure><img src="{g(16)}"><figcaption><b>Maklumat rumah 2 (patah balik ke koridor)</b><span>5 Bilik Tidur / 4 Bilik Air: Bold 76px, kuning. Dipaparkan sebelum masuk ke bilik-bilik.</span></figcaption></figure>
<figure><img src="{g(5)}"><figcaption><b>Room pop-up</b><span>Nama: Poppins SemiBold 65px, putih · Ukuran: Bold 108px, kuning. Tiada kotak background, hanya shadow halus. Pusat menegak ~y 1150–1330 px (bawah-tengah, di atas zon UI TikTok/Reels). Pop-up minimal 0.42 s, fade-out 0.35 s, bunyi soft pop.</span></figcaption></figure>
<figure><img src="{g(35)}"><figcaption><b>Penutup (1:22.9–1:26)</b><span>Harga asas bermula (44 px, putih) / RM383,000 (150 px, kuning, ExtraBold), pop-up, kekal 3.1 s hingga frame terakhir. Footage diperlahankan ke 0.7x. Tiada CTA atau outro berasingan.</span></figcaption></figure>
</div>
<div class="box"><b>Alignment:</b> semua blok grafik selebar 1080 px dengan <code>text-align:center</code>, jadi setiap baris tepat di tengah secara mendatar. Saiz font dan kedudukan room pop-up sama untuk semua 16 ruang. Shadow hitam halus: <code>0 3px 18px rgba(0,0,0,.55)</code>.</div>

<h2>D2. Colour grading: sebelum (kiri) / selepas (kanan)</h2>
<p class="sub">White balance diukur pada piksel dinding/siling putih setiap 0.25 s dan dilicinkan (~0.75 s) supaya tiada kelipan. Pembetulan dihadkan ±10–14% per saluran. Exposure ditarik perlahan ke tahap seragam (gamma 0.92–1.15). Contrast +5%, saturation +3%, highlight roll-off halus. Tiada filter atau sharpening tambahan.</p>
<div class="prev">
<figure><img src="{img('sb/grade_19.5.jpg')}"><figcaption><b>Ruang tamu</b><span>Kurang kuning pada dinding. Lampu LED cove kekal hangat.</span></figcaption></figure>
<figure><img src="{img('sb/grade_30.0.jpg')}"><figcaption><b>Ruang C</b><span>Green tint dibuang, dinding putih neutral.</span></figcaption></figure>
<figure><img src="{img('sb/grade_41.5.jpg')}"><figcaption><b>Ruang dobi</b><span>Green tint dibuang. Jubin corak kekal.</span></figcaption></figure>
<figure><img src="{img('sb/grade_57.5.jpg')}"><figcaption><b>Bilik air A</b><span>Lebih neutral, jubin gelap kekal.</span></figcaption></figure>
<figure><img src="{img('sb/grade_74.5.jpg')}"><figcaption><b>Bilik tidur C</b><span>Dinding krim → putih. Feature wall biru kekal.</span></figcaption></figure>
<figure><img src="{img('sb/grade_99.0.jpg')}"><figcaption><b>Penutup</b><span>Kurang kuning, kayu siling kekal.</span></figcaption></figure>
</div>
<h2>E. Pengesahan &amp; perkara yang perlu anda putuskan</h2>
<div class="box"><ul>
<li>✅ <b>100% footage dikekalkan.</b> Tiada potongan, tiada susunan diubah, tiada footage luar, tiada ulangan. Jadual B bersambung tanpa jurang. Video berjalan dari frame pertama (0:00) hingga frame terakhir (1:40.24).</li>
<li>✅ <b>Tiada freeze frame dan tiada frame berulang.</b> Laju minimum 0.85x pada sumber 48 fps memberi ≥40 frame sumber sesaat untuk output 30 fps (perlu ≥30), jadi slow motion licin tanpa interpolasi atau ghosting.</li>
<li>ℹ️ Nota teknikal: speed-up memampatkan masa, jadi sebahagian frame tidak dipaparkan (contoh pada 3x, satu daripada tiga frame). Semua bahagian perjalanan tetap kelihatan; ini sifat semula jadi teknik speed ramp.</li>
<li>✅ Ukuran: semua dimensi diambil tepat daripada jadual anda. Hanya nama dan dimensi dipaparkan, tanpa jumlah kps.</li>
<li>✅ Kesemua 16 ruang disemak semula: nama dan dimensi sepadan dengan jadual anda (Veranda 17’×7’, Ruang tamu 22’×17’, Ruang makan 17’×12’, Ruang keluarga 15’×12’, Dapur kering 12’×10’, Dapur basah 12’×12’, Ruang dobi 5’×12’, Bilik tidur utama 17’×17’, Bilik tidur 2–5 12’×12’, Bilik air 1–4 7’×5’).</li>
<li>✅ Semua grafik center aligned dan tidak bertindih: hook dan maklumat di atas, ukuran ruang di bawah-tengah, dan tidak pernah serentak.</li>
<li>✅ Anggaran durasi: <b>{fmt(p['total_out'])}</b>.</li>
</ul></div>
<div class="box warn"><b>1. Sila sahkan nombor bilik.</b> Saya tidak meneka: label di bawah adalah cadangan ikut urutan perjalanan sahaja. Bilik tidur 2–5 semuanya 12’×12’ dan bilik air semuanya 7’×5’, jadi hanya nombor dan bilik utama yang perlu disahkan.
<div class="grid" style="margin-top:12px">{confc}</div>
<p>Sila balas dengan susunan yang betul, contohnya: “A = utama, B = 2, C = 3, D = 4, E = 5; air A = 1 …”.</p></div>
<div class="box warn"><b>2. Ruang tamu / makan / keluarga.</b> Sahkan ruang A, B dan C (tiga gambar pertama di atas). Ruang C dicapai melalui pintu gelangsar kaca dan menghadap jalan. Jika ia sebenarnya ruang tamu, saya tukar labelnya.</div>
<div class="box warn"><b>3. Muzik (masih belum diterima).</b> Tanpa fail lagu, ramp belum boleh diselaraskan dengan beat. Selepas lagu dipilih, saya laraskan titik ramp ±0.2 s ke beat terdekat tanpa mengubah susunan footage. Tiada lagu dalam folder. Pilihan:<br>(a) anda hantar lagu (MP3/WAV) dan saya selaraskan ramp dengan beat; <b>atau</b><br>(b) saya hasilkan muzik instrumental sinematik melalui ElevenLabs yang disambung pada sesi ini (menggunakan kredit akaun ElevenLabs anda).<br>Bunyi whoosh dan soft pop akan saya hasilkan sendiri dan dikekalkan halus.</div>
<div class="box"><b>4. Lain-lain:</b> output MP4 H.264, 1080×1920, 30 fps, high quality. Tiada intro berasingan: hook terus atas footage hadapan rumah yang bergerak.</div>
<p class="sub">Video akhir tidak akan dirender sehingga anda memberi kelulusan.</p>
</main></body></html>"""
open('/home/user/test/zudi-tour/approval.html','w').write(doc)
print(len(doc)//1024,"KB")
