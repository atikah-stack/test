# Builds the Phase-1 analysis report (Bahasa Melayu), single self-contained HTML with embedded JPEG thumbnails.
import json,base64,io,sys,html
from PIL import Image
S=sys.argv[1]; R=S+'/raw1/'; OUT=sys.argv[2]
def img(path,w=300,crop=None):
    im=Image.open(path).convert('RGB')
    if crop: im=im.crop(crop)
    im=im.resize((w,int(im.height*w/im.width)),Image.LANCZOS); b=io.BytesIO(); im.save(b,'JPEG',quality=80)
    return f'<img src="data:image/jpeg;base64,{base64.b64encode(b.getvalue()).decode()}" width="{w}">'
fr=lambda t,w=200: img(R+f'fr/f_{t}.png',w)
mk=lambda n,w=200: img(R+f'mock/{n}.png',w)
E=html.escape
ramp=json.load(open(R+'w/ramp.json')); seg=ramp['segments']; fast=json.load(open(R+'w/ramp_fast.json'))
tx=json.load(open(R+'w/tx2.json')); segs=tx['segments'] if isinstance(tx,dict) else tx
mmss=lambda t:f'{int(t//60)}:{t%60:05.2f}'
V='<span class="v">✅ Disahkan</span>'; A='<span class="q">⚠️ Perlu pengesahan</span>'
P=[]
P.append(f'''<header><div class="kick">MAHLIGAI IDAMAN · STANDARD HOUSE TOUR WITH PRESENTER</div><h1>Fasa 1 — Analisis Menyeluruh &amp; Hala Tuju Kreatif</h1>
<p class="sub">Fail sumber: Google Drive folder → <b>“raw 1”</b> (satu-satunya fail dalam folder) · Laporan ini <b>tidak</b> mengubah fail asal, <b>tiada</b> render akhir, <b>tiada</b> muzik/SFX, hook <b>belum</b> dimuktamadkan.</p>
<p class="legend">{V} = diukur/diperhatikan terus daripada fail &nbsp;·&nbsp; {A} = andaian / bacaan AI yang perlu tuan sahkan</p></header>''')
P.append('''<section><h2>0. Ringkasan Eksekutif</h2><ul>
<li><b>Satu klip one-take 2:51</b> (171.4 s) — tiada potongan langsung. Presenter bercakap 0:00.28–0:29.14, kemudian berjalan masuk dan tour 4 bilik tidur + 3 bilik air + ruang tamu, ruang keluarga, dapur, berakhir presenter bersorak (≈2:49).</li>
<li><b>Audio hanya wujud pada 0–29.6 s.</b> Selepas itu fail mengandungi <i>digital silence</i> (sunyi mutlak) hingga akhir — bahagian tour tidak mempunyai bunyi asal langsung. Ini perlu keputusan tuan (lihat J/K).</li>
<li>Ucapan bersih &amp; lancar; <b>tiada “aa/ee” yang jelas</b> dikesan oleh 2 pusingan Whisper. Hanya 1 jeda panjang (0.8 s) dan 1 segmen bunyi meragukan (~1.1 s) dicadang untuk dipotong.</li>
<li>Anggaran durasi siap: <b>≈ 2:10</b> (profil standard) atau <b>≈ 2:00</b> (profil padat).</li>
<li>USP visual utama: fasad <b>gable gaya English</b> dengan tingkap arch, <b>chandelier kristal + siling bertingkat berlampu cove</b>, pintu utama hitam berpanel kaligrafi, 3 bilik air dengan jubin ciri berbeza, dapur kabinet putih/krim.</li></ul></section>''')
# ---------- A
P.append(f'''<section><h2>A. Audit Teknikal {V}</h2><table>
<tr><th>Perkara</th><th>Dapatan</th><th>Implikasi</th></tr>
<tr><td>Kontena / codec</td><td>MOV · HEVC (H.265) Main · yuv420p · BT.709 · 17.6 Mbps · tag <code>te_is_reencode</code> + DreaminaMetaInfo (eksport CapCut)</td><td>Sudah dikodkan semula sekali — elakkan generasi tambahan; render akhir dari fail asal sahaja.</td></tr>
<tr><td>Resolusi / nisbah</td><td>1080×1920 (9:16 asli)</td><td>Tiada crop diperlukan. Push-in digital maksimum disyorkan ≤108%.</td></tr>
<tr><td>Kadar bingkai</td><td>59.94 fps, VFR ringan (jitter cap masa); 10,268 bingkai</td><td>Perlu ditukar ke CFR 30 fps (atau 60) semasa render. 60 fps memberi bingkai sebenar untuk slow-mo 0.8× jika dikehendaki.</td></tr>
<tr><td>Durasi</td><td>171.38 s (2:51.4)</td><td>—</td></tr>
<tr><td>Audio</td><td>AAC-LC 44.1 kHz stereo · ≈20 kbps purata · −15.2 LUFS bersepadu · LRA 2.5 LU · lantai bunyi ≈ −45.7 dB · median ucapan −23 dB</td><td>Ucapan jelas, tiada angin/hingar ketara. Cadangan: normalisasi ke −14 LUFS, had −1 dBTP. Tiada noise-reduction diperlukan.</td></tr>
<tr><td>Audio selepas 29.65 s</td><td><b>Sunyi digital mutlak</b> hingga 171.38 s</td><td>Tour tiada bunyi asal. Muzik dilarang pada Fasa 1 — keputusan untuk fasa kemudian.</td></tr>
<tr><td>Potongan</td><td>Tiada (perbezaan histogram maks 0.074). Satu sela cap masa 3.3 ms pada 29.643 s — tepat di hujung ucapan</td><td>Kemungkinan titik sambungan CapCut, tidak kelihatan secara visual. Tiada tindakan.</td></tr>
<tr><td>Kestabilan</td><td>Gimbal/handheld stabil; pergerakan utama: ikut presenter ke hadapan, pan, beberapa <i>whip pan</i></td><td>Tiada stabilisasi tambahan diperlukan.</td></tr>
<tr><td>Pendedahan (exposure)</td><td>Luma stabil 130–165; turun ke ≈120 pada 45–47 s (pintu: luar → dalam)</td><td>Normal (kamera menyesuaikan). Pilihan: ramp +0.2 EV di situ (Fasa 2, jika diluluskan).</td></tr>
<tr><td>Ketajaman / blur</td><td>Luar ≈4,000–4,700 (tajam); dalam ≈300–1,000. Motion blur pada pan laju: 53–55, 66–67, 79–80, 91–92, 102–103, 112–113, 116, 123, 136–137, 161, 169–170 s</td><td>Semua titik blur diletak dalam segmen laju (2.0–2.6×) supaya lalu &lt;0.4 s.</td></tr>
<tr><td>Kanta</td><td>Ultra-wide (herotan tepi jelas pada garisan siling)</td><td>Elak teks/garisan lurus di tepi bingkai; letak grafik di tengah.</td></tr></table></section>''')
# ---------- B
rows=''.join(f'<tr><td class="t">{mmss(s["start"] if i else 0.28)}–{mmss(s["end"])}</td><td>{E(s["text"].strip())}</td></tr>' for i,s in enumerate(segs) if s['start']<29.5)
low=[(w['w'].strip(),w['s']) for s in segs if s['start']<29.5 for w in s['words'] if w['p']<0.6]
P.append(f'''<section><h2>B. Transkripsi Penuh (0:00–0:29.6) {A}</h2>
<p>Whisper large-v3, 2 pusingan (pusingan 2 dengan prompt verbatim/loghat untuk menangkap “aa/ee”). Loghat Kelantan — ejaan mengikut bunyi. Ucapan bermula <b>0.28 s</b> (perkataan pertama tidak terpotong) {V}, ayat terakhir tamat <b>29.14 s</b>, bunyi terakhir <b>29.60 s</b> {V}.</p>
<table><tr><th>Masa sumber</th><th>Dialog</th></tr>{rows}</table>
<p><b>Perkataan keyakinan rendah (&lt;0.6):</b> {", ".join(f"“{E(w)}” @{t:.2f}s" for w,t in low)}.</p>
<p class="warn">⚠️ <b>19.4–21.7 s:</b> Whisper menulis “berkeluar seri 1,700 m2 kaki persegi” — kemungkinan besar sebutan sebenar ialah <b>“berkeluasan seribu tujuh ratus kaki persegi”</b>. “m2” hampir pasti salah dengar. Mohon tuan dengar &amp; sahkan angka keluasan.</p>
<p class="small">Nota: Whisper menghasilkan “Terima kasih kerana menonton!” pada 30 s — ini halusinasi atas kesunyian, diabaikan.</p></section>''')
# ---------- C
P.append(f'''<section><h2>C. Cadangan Clean-Cut Presenter (1.0×, tiada ramp)</h2>
<p>Ucapan ini sudah padat: tiada jeda ≥0.35 s pada aras −45 dB selain yang disenaraikan. Prinsip: kekalkan nafas &amp; ritma loghat, potong hanya ruang mati yang jelas, sembunyikan sambungan dengan <b>Digital Push-In</b> halus (100→104%) supaya tidak jadi jump-cut kasar.</p>
<table><tr><th>#</th><th>Masa asal</th><th>Dialog / bunyi</th><th>Cadangan</th><th>Justifikasi</th></tr>
<tr><td>1</td><td class="t">0.00–0.28</td><td>(bunyi bilik sebelum “Abang”)</td><td>Mula pada <b>0.18 s</b> (buang 0.18 s)</td><td>Hook masuk terus; 0.1 s nafas dikekalkan supaya “Abang” tidak tersentak. {V}</td></tr>
<tr><td>2</td><td class="t">10.32–11.12</td><td>Jeda selepas “…awam je, tuan puan.” sebelum “Design modern…” (purata −41.9 dB = senyap)</td><td><b>Potong 10.45–11.00</b> (0.55 s); tinggal jeda 0.25 s</td><td>Satu-satunya jeda mati sebenar. Push-in 100→104% pada sambungan. {V}</td></tr>
<tr><td>3</td><td class="t">12.38–13.52</td><td>Selepas “traditional.”: senyap 12.40–12.70 + <b>bunyi bersuara tanpa perkataan</b> 12.75–13.50 (−15 hingga −19 dB)</td><td><b>Jika</b> ia “ee/emm”: potong 12.45–13.45 (1.0 s). Jika ia sebahagian “traditional…” yang dipanjangkan: kekalkan.</td><td>Whisper tidak menulis apa-apa perkataan di sini (2 pusingan + transkripsi semula snippet). Perlu disahkan dengan telinga — klip audio di bawah. {A}</td></tr>
<tr><td>4</td><td class="t">6.86–7.60</td><td>“Tak duk, tak duk.”</td><td><b>Kekalkan</b> (pilihan: potong 7.30–7.60 “tak duk” kedua)</td><td>Ulangan ini penegasan gaya loghat, bukan salah sebut — menambah keaslian.</td></tr>
<tr><td>5</td><td class="t">(×10)</td><td>“tuan puan”</td><td><b>Kekalkan</b></td><td>Ciri gaya presenter; membuangnya akan mencipta banyak jump-cut.</td></tr>
<tr><td>6</td><td class="t">17.32–17.48 · 28.02–28.36</td><td>Jeda nafas pendek (0.16 s · 0.34 s)</td><td><b>Kekalkan</b></td><td>Ritma semula jadi; 28.0 s ialah jeda dramatik sebelum “Jom ikut abang.”</td></tr>
<tr><td>7</td><td class="t">29.14–29.60</td><td>Hujung “abang.” + presenter berpaling</td><td>Peralihan ke tour pada <b>29.60</b>; mula ramp selepas itu</td><td>Bunyi terakhir 29.60 — tiada dialog dipotong. Ramp bermula hanya selepas audio tamat. {V}</td></tr></table>
<p><b>Dengar segmen 10.0–14.4 s (item 2 &amp; 3):</b><br><audio controls src="data:audio/mp4;base64,{base64.b64encode(open(R+'w/clip_10_14.m4a','rb').read()).decode()}"></audio></p>
<p>Kesan: presenter <b>29.42 s → ≈28.7 s</b> (item 1+2) atau <b>≈27.7 s</b> (item 1+2+3).</p></section>''')
# ---------- D captions
CAP=[(0.28,1.68,'Abang duk gimari-gimari',''),(1.70,3.08,'kawasan <y>Pasir Putih</y> ni,|tuan puan.',''),(3.10,4.88,'Tak duk nampak lagi,|tuan puan,',''),(4.90,6.84,'rumah <y>English Style</y>|secantik ni, tuan puan.',''),(6.86,7.76,'Tak duk, tak duk.',''),
(7.78,9.04,'Kalau abang duk nampak ni,',''),(9.06,10.30,'dia design-design awam je,|tuan puan.','⚠️ “awam”'),(11.12,13.50,'Design modern,|traditional.',''),(13.52,14.84,'Tak duk lagi <y>English Style</y>',''),(14.86,16.10,'dekat <y>Pasir Putih</y>,|tuan puan.',''),
(16.14,17.46,'Ha, kalau tuan puan|nak tahu,',''),(17.48,18.68,'rumah di belakang abang ni',''),(18.70,22.10,'berkeluasan|<y>1,700 kaki persegi</y>.','⚠️ angka'),(22.12,24.30,'Ada <y>4 bilik tidur</y>,|<y>3 bilik air</y>,',''),(24.32,26.60,'tuan puan, di mana dia|berkonsepkan <y>English Style</y>.',''),(26.66,28.30,'Nak tengok apa|ada kat dalam?',''),(28.36,29.40,'<y>Jom</y> ikut abang!','')]
crow=''.join(f'<tr><td class="t">{a:.2f}–{b:.2f}</td><td class="cap">{t.replace("|","<br>").replace("<y>","<span class=y>").replace("</y>","</span>")}</td><td>{n}</td></tr>' for a,b,t,n in CAP)
P.append(f'''<section><h2>D. Cadangan Kapsyen</h2>
<p><b>Kedudukan presenter</b> (segmentasi orang, bingkai 0.5/3/12/24 s) {V}: badan penuh di tengah, kecil dalam bingkai — x ≈ 355–744, y ≈ 894–1919 (kepala bermula y ≈ 900–984), 7–10% luas bingkai. Fasad rumah y ≈ 560–900, langit di atas, batu kerikil di bawah. Zon selamat konservatif digunakan: x 100–900 (TikTok kanan ≤ 960), y 250–1470.</p>
<div class="grid">
<figure>{fr('3.0')}<figcaption>Asal 3.0 s</figcaption></figure>
<figure>{mk('C1')}<figcaption><b>C1 (disyorkan)</b> — Poppins SemiBold 44 px, putih + kuning, 2 baris, bawah (y 1337–1445) atas kerikil/kaki. Tidak menutup muka/gerak tangan.</figcaption></figure>
<figure>{mk('C2')}<figcaption><b>C2</b> — Montserrat Bold 44 px, tengah (y 1157–1262). Lebih dekat dengan mata, tetapi bertindih dengan badan &amp; gerak tangan.</figcaption></figure>
<figure>{mk('C3')}<figcaption><b>C3</b> — Poppins Bold 50 px, <b>1 baris</b> frasa pendek, kata kunci 108%. Paling dinamik, lebih banyak pertukaran kapsyen.</figcaption></figure></div>
<p><b>Spesifikasi:</b> tengah; tanpa kotak hitam/border; bayang lembut (0 2 4 /60% + 0 4 18 /45%) untuk kebolehbacaan atas kerikil terang. Warna kata kunci: <b>#F2DB6F</b> (Soft Golden Yellow — standard projek Hanif) <i>atau</i> kuning lebih terang #FFD43B — pilihan tuan. <b>Animasi pop-up:</b> skala 92→100% + legap 0→1 dalam 0.18 s (ease-out), keluar 0.12 s; kata kunci kuning “pop” 100→108→100% (0.25 s) bila disebut. Sync berdasarkan masa perkataan Whisper (±0.3 s) — akan ditala halus pada gelombang audio di Fasa 2.</p>
<table><tr><th>Masa</th><th>Kapsyen (pecahan 2 baris, maks ≈26 aksara/baris)</th><th>Nota</th></tr>{crow}</table>
<p class="small">⚠️ Ejaan loghat: “duk” vs “dok”, “gimari-gimari” vs “gi mari-gi mari”, “Pasir Putih” vs ejaan rasmi “Pasir Puteh” — sila pilih (K-2).</p></section>''')
# ---------- E rooms
ROOMS=[('0.00–29.60','Luar — presenter + fasad','5.5','Statik. Fasad gable penuh kelihatan di belakang.',V),
('29.60–35.00','Berjalan ke rumah','33.0','Ikut presenter ke hadapan.',V),
('35.00–43.50','Anjung / porch','38.0','Masuk bawah porch, tilt ke gable &amp; tingkap arch; kipas siling, tingkap tinggi hitam.',V),
('43.50–47.50','Pintu utama','46.5','Pintu kembar hitam berpanel kaligrafi dibuka; exposure turun seketika.',V),
('47.50–55.00','Ruang Tamu','49.5','Chandelier kristal, siling bertingkat + cove LED hangat, langsir emas penuh tinggi. Sofa masih berbalut plastik.',V),
('55.00–61.50','Ruang Keluarga / dewan','56.5','Ruang memanjang, kipas siling, tingkap berlangsir hujung. Tangga lipat &amp; barang.',A+' (fungsi ruang)'),
('61.50–84.50','Bilik Tidur 1 (dinding pink, terbesar)','64.0','Langsir coklat/emas, kipas, almari putih built-in (82 s). Masuk ke bilik air dari dalam bilik.',A+' (Bilik Utama?)'),
('72.50–78.50','Bilik Air 1 (dalam Bilik Tidur 1)','76.0','Jubin putih dengan jalur corak chevron.',A+' (en-suite?)'),
('84.50–96.00','Ruang Keluarga 2 → koridor','88.5','Langsir emas, kipas, koridor berpintu (93–96 s). Ladder &amp; baldi merah kelihatan.',V),
('96.00–102.00','Bilik Tidur 2 (dinding biru)','99.5','Katil bujang, meja.',V),
('105.00–113.00','Bilik Tidur 3 (pink muda)','108.0','Langsir khaki + merah, meja solek ~113 s.',A+' (berbeza daripada Bilik 4?)'),
('117.00–122.50','Bilik Tidur 4 (lilac)','119.0','Permaidani, almari gelangsar bercermin.',A),
('123.00–135.50','Bilik Air 2','130.0','Jubin kelabu + jalur corak, pintu hitam.',V),
('135.50–140.00','Koridor → ruang makan','—','Whip pan; Bilik 3 &amp; Bilik 2 kelihatan sekilas (136.5–137.5 s).',V),
('140.00–146.00','Dapur','142.0','Kabinet atas putih, bawah krim, hob + hud, bidai hitam, peti sejuk hitam.',V),
('146.00–151.50','Ruang servis / pintu belakang','145.5','Pintu belakang hitam, mesin basuh, jubin dinding.',A+' (wet kitchen / ruang basuh?)'),
('151.50–160.00','Bilik Air 3','155.5','Jubin segi tiga hitam-putih (geometrik), shower rain.',V),
('161.00–167.00','Ruang makan → dapur','163.5','Lampu pendant, kaunter, generator &amp; barang (161–162 s).',V),
('167.00–169.40','Penutup','168.6','Presenter bersorak/lompat di ruang dengan kotak DB.',V),
('169.40–171.38','(Ekor)','—','Whip pan ke siling/kotak DB — <b>disyor buang</b>.',V)]
rr=''.join(f'<tr><td class="t">{a}</td><td><b>{b}</b><br><span class="small">{d}</span><br>{f}</td><td>{fr(t,110) if t!="—" else ""}</td></tr>' for a,b,t,d,f in ROOMS)
P.append(f'''<section><h2>E. Urutan Ruang (Masa Sumber)</h2>
<p>Dipetakan daripada lembaran kenalan 1 fps + 0.5 fps di setiap peralihan dan aliran optik (arah gerak). Bilangan diperhatikan: <b>4 bilik tidur + 3 bilik air</b> — konsisten dengan kenyataan presenter {A}. Tiada dimensi bilik dalam footage atau ucapan — <b>tiada dimensi direka</b>.</p>
<table><tr><th>Masa sumber (s)</th><th>Ruang / kandungan</th><th>Bingkai</th></tr>{rr}</table></section>''')
# ---------- F ramp
W,H=1000,230; T=ramp['total']
col={'talk':'#4C6EF5','outro':'#4C6EF5','highlight':'#C9A227','room':'#2F9E44','doorway':'#2F9E44','walk':'#adb5bd'}
import math
pts=[]
for k,s in enumerate(seg):
    pa=seg[k-1]['peak'] if k else s['peak']; pb=seg[k+1]['peak'] if k+1<len(seg) else s['peak']
    t0,t1=s['out']; ri,ro,Pk=s['ramp_in'],s['ramp_out'],s['peak']; n=max(2,int((t1-t0)*10))
    for i in range(n+1):
        t=t0+(t1-t0)*i/n; u=t-t0
        if ri and u<ri: v=pa+(Pk-pa)*(1-math.cos(math.pi*u/ri))/2
        elif ro and u>(t1-t0)-ro: w=(u-((t1-t0)-ro))/ro; v=Pk+(pb-Pk)*(1-math.cos(math.pi*w))/2
        else: v=Pk
        pts.append((40+t/T*(W-50),H-25-v/3.2*(H-40)))
bands=''.join(f'<rect x="{40+s["out"][0]/T*(W-50):.1f}" y="15" width="{(s["out"][1]-s["out"][0])/T*(W-50):.1f}" height="{H-40}" fill="{col[s["kind"]]}" opacity=".18"/>' for s in seg)
grid=''.join(f'<line x1="40" x2="{W-10}" y1="{H-25-y/3.2*(H-40):.1f}" y2="{H-25-y/3.2*(H-40):.1f}" stroke="#ced4da" stroke-dasharray="3 3"/><text x="34" y="{H-21-y/3.2*(H-40):.1f}" font-size="11" text-anchor="end" fill="#495057">{y}×</text>' for y in [1,2,3])
xt=''.join(f'<text x="{40+t/T*(W-50):.1f}" y="{H-8}" font-size="11" text-anchor="middle" fill="#495057">{t//60}:{t%60:02d}</text>' for t in range(0,int(T)+1,15))
svg=f'<svg viewBox="0 0 {W} {H}" width="100%">{bands}{grid}{xt}<polyline points="{" ".join(f"{x:.1f},{y:.1f}" for x,y in pts)}" fill="none" stroke="#212529" stroke-width="2"/></svg>'
leg=' '.join(f'<span class="sw" style="background:{c};opacity:.5"></span>{l}' for c,l in [('#4C6EF5','Presenter 1.0×'),('#C9A227','Highlight 1.0×'),('#2F9E44','Ruang/reveal 1.2–1.6×'),('#adb5bd','Laluan 1.5–2.6×')])
tr=''.join(f'''<tr class="k-{s["kind"]}"><td class="t">{s["src"][0]:.1f}–{s["src"][1]:.1f}</td><td>{E(s["area"])}</td><td class="small">{E(s["cam"])}</td><td><b>{s["speed"]:.1f}×</b>{f'<br><span class="small">puncak sebenar {s["peak"]:.2f}×</span>' if abs(s["peak"]-s["speed"])>.01 else ''}</td><td class="small">{f'naik {s["ramp_in"]:.2f} s' if s["ramp_in"] else '—'} · tahan {s["hold"]:.2f} s · {f'turun {s["ramp_out"]:.2f} s' if s["ramp_out"] else '—'}</td><td class="t">{s["dur"]:.2f} s<br><span class="small">{mmss(s["out"][0])}–{mmss(s["out"][1])}</span></td><td class="small">{E(s["why"])}</td></tr>''' for s in seg)
P.append(f'''<section><h2>F. Pelan Speed Ramp &amp; Jadual Timeline</h2>
<p><b>Kaedah (sama seperti projek Hanif yang diluluskan):</b> setiap perubahan kelajuan ialah lengkung <i>raised-cosine ease-in-out</i> 0.9 s (masa output), diletak <b>di dalam segmen yang lebih laju</b> — jadi bilik/highlight kekal pada kelajuan tepat, pecutan berlaku hanya semasa berjalan. Maks <b>3.0×</b> (dicapai hanya dalam profil padat). Tiada ramp semasa dialog. Satu take, tiada potongan dalam tour; titik blur sentiasa berada dalam segmen laju. Pintu &amp; sudut: perlahan ke 1.2×.</p>
<div class="chart">{svg}<div class="small">{leg}</div></div>
<p class="small">“Masa siap” di bawah belum ditolak clean-cut presenter (−0.7 hingga −1.7 s). Easing: “naik” = pecutan di awal segmen, “turun” = nyahpecutan di hujung; puncak dikurangkan automatik jika segmen terlalu pendek.</p>
<table class="tl"><tr><th>Masa sumber (s)</th><th>Ruang</th><th>Gerak kamera</th><th>Kelajuan</th><th>Ramp in / out</th><th>Durasi siap (masa siap)</th><th>Justifikasi</th></tr>{tr}</table>
<p><b>Pilihan slow-mo 0.8×</b> (footage 59.94 fps menyokongnya dengan bingkai sebenar): chandelier ruang tamu 49.0–51.0 s — presenter menunjuk ke atas. Disyorkan sebagai <i>pilihan</i> sahaja, kerana presenter sedang beraksi (gerak perlahan boleh nampak janggal).</p></section>''')
# ---------- G
P.append(f'''<section><h2>G. Highlight Seni Bina (yang kelihatan dalam footage)</h2><table>
<tr><th>Masa</th><th>Highlight</th><th>Status</th></tr>
<tr><td class="t">0–29, 35–38</td><td>Fasad <b>gable berganda</b> dengan trim putih bersilang (gaya half-timber) &amp; <b>tingkap arch</b> — asas dakwaan “English Style”</td><td>{V} visual · {A} label “English Style”</td></tr>
<tr><td class="t">35–43</td><td>Anjung luas berbumbung, tiang putih, tingkap tinggi bingkai hitam, kipas siling</td><td>{V}</td></tr>
<tr><td class="t">43–46</td><td>Pintu utama kembar hitam, panel kisi putih dengan kaligrafi</td><td>{V}</td></tr>
<tr><td class="t">47–53</td><td><b>Chandelier kristal</b> + <b>siling bertingkat (tray) dengan lampu cove hangat</b> + langsir emas penuh tinggi</td><td>{V}</td></tr>
<tr><td class="t">Semua dalaman</td><td>Jubin lantai berkilat bercorak marmar (kelihatan), lampu downlight, kipas siling setiap ruang</td><td>{V} visual · {A} jenis bahan</td></tr>
<tr><td class="t">72–78 · 126–135 · 151–160</td><td>3 bilik air dengan jubin ciri berbeza: chevron · jalur kelabu · segi tiga hitam-putih</td><td>{V}</td></tr>
<tr><td class="t">82</td><td>Almari pakaian putih built-in (Bilik Tidur 1)</td><td>{V}</td></tr>
<tr><td class="t">119</td><td>Almari gelangsar bercermin (Bilik Tidur 4)</td><td>{V}</td></tr>
<tr><td class="t">140–146</td><td>Dapur: kabinet atas putih penuh tinggi, kabinet bawah krim, hob + hud</td><td>{V}</td></tr>
<tr><td class="t">161–165</td><td>Lampu pendant di ruang makan</td><td>{V}</td></tr></table></section>''')
# ---------- H
def card(code,title,t,orig,mock,spec):
    return f'''<div class="card"><h3>{code} — {title}</h3><div class="pair"><figure>{fr(orig,190)}<figcaption>Asal · {t}</figcaption></figure><figure>{mk(mock,190)}<figcaption>Mockup</figcaption></figure></div><table class="spec">{"".join(f"<tr><th>{k}</th><td>{v}</td></tr>" for k,v in spec)}</table></div>'''
P.append('<section><h2>H. Cadangan Hook &amp; Overlay (Visual)</h2><p>Semua mockup di atas bingkai sebenar, saiz 1080×1920, fon Poppins/Montserrat, warna kuning #F2DB6F. <b>Hook belum dimuktamadkan</b> — 3 variasi untuk dipilih. Overlay tidak dipaksa: setiap satu ada justifikasi; cadangan <i>tidak</i> disyorkan juga disenaraikan.</p>')
P.append('<h3 class="grp">Hook (0.0–3.5 s, atas dialog pembukaan)</h3><div class="cards">')
P.append(card('H1','Headline atas','0.0–3.2 s','0.5','H1',[('Teks','RUMAH <y>ENGLISH STYLE</y> / DI PASIR PUTEH'),('Fon','Montserrat ExtraBold 64 / Black 88, huruf besar'),('Warna/posisi','Putih + #F2DB6F, tengah, y 330–500 atas langit; gradien gelap 30% di atas'),('Animasi','Baris 1 masuk slide-up 40 px + fade 0.35 s; baris 2 0.15 s kemudian; keluar fade 0.3 s'),('Justifikasi','Paling selamat &amp; jelas; terus nyatakan USP + lokasi dari ucapan presenter')]).replace('<y>','<span class=y>').replace('</y>','</span>'))
P.append(card('H2','Text Behind Subject ⭐','0.15–3.8 s','0.5','H2',[('Teks','RUMAH BERKONSEP / ENGLISH (di belakang presenter) / <span class=y>STYLE</span> (di hadapan)'),('Fon','Montserrat Black 178 px (ENGLISH), Black 96 (STYLE), SemiBold 38 spasi lebar'),('Warna/posisi','Putih + #F2DB6F; y 821–1104, menindih fasad — kepala presenter menutup sebahagian huruf'),('Animasi','ENGLISH naik 90 px + fade (0.6 s ease-out) dari belakang presenter; STYLE 0.4 s kemudian; keluar fade 0.5 s. Topeng orang dikira setiap bingkai'),('Justifikasi','Paling premium &amp; “stop-scroll”; footage sesuai (presenter di tengah, latar fasad). Lihat motion preview.')]))
P.append(card('H3','Soalan + spesifikasi','0.0–3.2 s','0.5','H3',[('Teks','BELUM ADA DI PASIR PUTEH? / <span class=y>ENGLISH STYLE</span> / 4 BILIK • 3 BILIK AIR'),('Fon','Montserrat ExtraBold 58 / Black 86 / Bold 44'),('Warna/posisi','Atas langit, y 330–550'),('Animasi','Soalan taip/fade, ENGLISH STYLE pop 92→100%, baris spek fade 0.2 s kemudian'),('Justifikasi','Gaya “curiosity” — selari dengan ayat presenter “Tak duk nampak lagi…”. Lebih padat maklumat.')]))
P.append('</div><h3 class="grp">Maklumat &amp; spesifikasi</h3><div class="cards">')
P.append(card('L1','Lokasi','4.0–7.5 s','5.5','L1',[('Teks','📍 Pasir Puteh, Kelantan ⚠️'),('Fon','Poppins SemiBold 52 + ikon map-pin Lucide #F2DB6F'),('Posisi','Tengah, y 303–359'),('Animasi','Pin jatuh + bounce kecil 0.3 s, teks fade 0.25 s'),('Justifikasi','Presenter sebut lokasi pada 1.7–2.3 s; dipapar selepas hook tamat. Negeri “Kelantan” ialah andaian — sahkan.')]))
P.append(card('S1','Spek menegak','18.7–26.6 s','20.0','S1',[('Teks','1,700 KPS ⚠️ · 4 Bilik Tidur · 3 Bilik Air'),('Fon','Poppins Bold 62 + ikon Lucide (scan, bed-double, bath)'),('Posisi','Tengah-kiri, y 284–537 atas langit'),('Animasi','Setiap baris masuk tepat bila disebut: 20.3 / 22.3 / 23.3 s (slide-left 30 px + fade 0.25 s)'),('Justifikasi','Sync dengan ucapan — bacaan mudah; tiada harga (tidak disebut).')]))
P.append(card('S2','Spek “chip” UI','18.7–26.6 s','20.0','S2',[('Teks','Sama seperti S1, satu baris'),('Fon','Poppins Bold 36 dalam kad kaca gelap 42% + border 1.5 px putih 22%'),('Posisi','y 300–388'),('Animasi','Chip pop satu per satu 0.2 s, stagger ikut ucapan'),('Justifikasi','Lebih “modern UI”; kecil &amp; kemas — tetapi ada latar kad (bukan kapsyen, jadi dibenarkan).')]))
P.append('</div><h3 class="grp">Label ruang &amp; callout seni bina</h3><div class="cards">')
P.append(card('R1','Label ruang + dimensi','47.5–52 s','49.5','R1',[('Teks','Ruang Tamu / XX’ × XX’'),('Fon','Poppins SemiBold 62 + Bold 104 #F2DB6F'),('Posisi','Tengah, y 1159–1314'),('Animasi','Fade + skala 96→100% 0.3 s, tahan ≥2.0 s'),('Justifikasi','<b>Hanya jika klien beri dimensi sebenar.</b> Tiada dimensi dalam footage — “XX” ialah tempat letak, bukan data.')]))
P.append(card('R2','Label ruang + ciri ⭐','47.5–52 s','49.5','R2',[('Teks','Ruang Tamu / — / Chandelier &amp; siling bertingkat'),('Fon','Poppins Bold 72 + garis #F2DB6F 90×4 + SemiBold 38'),('Posisi','Tengah, y 1191–1350 (atas lantai)'),('Animasi','Garis melebar 0→90 px 0.25 s, teks fade-up'),('Justifikasi','Disyorkan untuk semua ruang utama (bilik tidur 1–4, bilik air 1–3, dapur) tanpa dimensi; ciri yang kelihatan sahaja.')]))
P.append(card('A1','Callout seni bina','48.5–51.5 s','49.5','A1',[('Teks','Chandelier kristal · Siling bertingkat + lampu cove'),('Fon','Poppins SemiBold 38, titik #F2DB6F berdenyut, garis putih 3 px'),('Posisi','Titik pada chandelier (470,580) &amp; cove (160,640)'),('Animasi','Titik pop → garis dilukis 0.3 s → teks fade; <b>dijejak (motion-tracked)</b> ikut pan kamera'),('Justifikasi','Presenter sendiri menunjuk ke siling di sini — callout menguatkan aksinya. Hadkan kepada 2–3 callout sepanjang video.')]))
P.append(card('A2','Callout fasad','36.5–38.5 s','38.0','A2',[('Teks','Tingkap arch &amp; gable gaya English'),('Fon','Poppins SemiBold 38'),('Posisi','Titik pada tingkap arch (730,260)'),('Animasi','Seperti A1, dijejak'),('Justifikasi','Mengikat dakwaan “English Style” kepada bukti visual.')]))
P.append('</div><h3 class="grp">Penutup / CTA (167–169.4 s)</h3><div class="cards">')
P.append(card('E1','Penutup jenama','167.0–169.4 s','168.6','E1',[('Teks','Bina rumah impian anda / MAHLIGAI IDAMAN'),('Fon','Poppins SemiBold 54 + ExtraBold 80 #F2DB6F'),('Posisi','Atas, y 337–504 — presenter bersorak di bawah tidak terlindung'),('Animasi','Garis melebar, jenama pop 92→100% 0.3 s'),('Justifikasi','Selari dengan aksi sorakan; tiada maklumat hubungan direka.')]))
P.append(card('E2','CTA butang','167.0–169.4 s','168.6','E2',[('Teks','Nak rumah English Style macam ni? / → Hubungi Mahligai Idaman'),('Fon','Poppins SemiBold 44 + pil #F2DB6F Bold 40'),('Posisi','Atas, y 336–502'),('Animasi','Pil slide-up + kilauan (shine) sekali'),('Justifikasi','CTA jelas. Nombor telefon/handle hanya jika tuan beri (K-9).')]))
P.append('</div>')
P.append('''<h3 class="grp">Elemen lain yang dinilai</h3><table>
<tr><th>Elemen</th><th>Cadangan</th><th>Sebab</th></tr>
<tr><td>Digital Push-In</td><td>✔ Ya — 100→104% pada sambungan clean-cut; 100→106% perlahan sepanjang dialog 16–26 s</td><td>Sembunyi jump-cut; presenter kecil dalam bingkai. Had 108% (footage 1080 asli).</td></tr>
<tr><td>Headline Wall</td><td>✘ Tidak disyorkan</td><td>Fasad kecil &amp; bertekstur — dinding teks akan menyembunyikan rumah (USP utama).</td></tr>
<tr><td>Motion-tracked text</td><td>✔ Terhad — untuk callout A1/A2 sahaja</td><td>Pan kamera perlahan di situ; tracking boleh dipercayai.</td></tr>
<tr><td>Dimensi / grafik ukuran</td><td>✘ Ditangguh</td><td>Tiada data dimensi. Tidak akan direka.</td></tr>
<tr><td>Ikon minimalis</td><td>✔ Dalam S1/S2/L1 sahaja (Lucide garis 1.75)</td><td>Konsisten dengan gaya projek terdahulu.</td></tr>
<tr><td>Label ruang setiap bilik</td><td>✔ Gaya R2, 1.5–2.0 s selepas masuk bilik, tahan ≥2 s</td><td>Membantu orientasi dalam one-take panjang.</td></tr></table></section>''')
P.append(f'''<section><h2>Motion Preview (penilaian sahaja)</h2><p>Fail berasingan: <b>MOTION_TextBehindSubject_hook.mp4</b> — 4.0 s, sumber 0.0–4.0 s, 30 fps, audio asal. Topeng presenter dikira setiap bingkai (u2net human-seg). Hanya untuk menilai konsep H2; bukan render akhir.</p><div class="pair">{img(R+"t/mp_strip.jpg",760)}</div></section>''')
# ---------- I
pres_a,pres_b=29.42-0.73,29.42-1.73
tour=ramp['total']-29.6
P.append(f'''<section><h2>I. Anggaran Durasi</h2><table>
<tr><th>Bahagian</th><th>Sumber</th><th>Profil Standard</th><th>Profil Padat</th></tr>
<tr><td>Presenter (clean-cut 1.0×)</td><td>29.60 s</td><td>{pres_a:.1f} s (item C1+C2)</td><td>{pres_b:.1f} s (+C3 jika filler)</td></tr>
<tr><td>Tour (29.6–169.4)</td><td>139.8 s</td><td>{tour:.1f} s (bilik 1.2–1.6×, laluan 1.5–2.6×)</td><td>{fast["total"]-29.6:.1f} s (bilik +0.2×, laluan +15%, maks 3.0×)</td></tr>
<tr><td>Ekor dibuang (169.4–171.4)</td><td>2.0 s</td><td>0</td><td>0</td></tr>
<tr><th>Jumlah</th><th>171.4 s (2:51)</th><th>≈ {pres_a+tour:.0f} s ({mmss(pres_a+tour)[:4]})</th><th>≈ {pres_b+fast["total"]-29.6:.0f} s ({mmss(pres_b+fast["total"]-29.6)[:4]})</th></tr></table></section>''')
# ---------- J
P.append('''<section><h2>J. Isu Teknikal &amp; Penyelesaian</h2><table>
<tr><th>#</th><th>Isu</th><th>Penyelesaian dicadang</th></tr>
<tr><td>1</td><td><b>Tour tanpa audio</b> (sunyi digital 29.65 s → akhir)</td><td>Fasa 1: tiada muzik (arahan). Untuk tontonan media sosial, video ~1:40 tanpa bunyi berisiko retention rendah — keputusan muzik/ambien ditangguh ke fasa kemudian (K-11).</td></tr>
<tr><td>2</td><td>VFR 59.94 fps</td><td>Peta cap masa sebenar (pts) → output CFR 30 fps; pilih bingkai terdekat (tiada blending/ghosting).</td></tr>
<tr><td>3</td><td>Motion blur pada whip pan (11 titik)</td><td>Diletak dalam segmen 2.0–2.6× (lalu &lt;0.4 s); tiada overlay/label pada bingkai blur.</td></tr>
<tr><td>4</td><td>Exposure turun di pintu (45–47 s)</td><td>Kekalkan 1.2× supaya mata menyesuaikan; pilihan ramp kecerahan +0.2 EV (jika diluluskan).</td></tr>
<tr><td>5</td><td>Ketajaman dalaman lebih rendah</td><td>Tiada zoom &gt;104% dalam rumah; tiada slow-mo pada pan.</td></tr>
<tr><td>6</td><td>Kekacauan visual: sofa berbalut plastik, tangga lipat, baldi merah, kotak, generator</td><td>Tidak boleh dibuang tanpa mengubah footage. Ramp lebih laju melepasi kawasan ini (161–162 s); label/callout tidak diletak di atasnya.</td></tr>
<tr><td>7</td><td>Herotan kanta ultra-wide di tepi</td><td>Grafik di tengah; tiada garis lurus panjang di tepi bingkai.</td></tr>
<tr><td>8</td><td>Presenter kecil dalam bingkai (7–10%)</td><td>Kapsyen gaya C1 di bawah; push-in perlahan 100→106%.</td></tr>
<tr><td>9</td><td>Ekor 169.4–171.4 s (whip pan ke siling)</td><td>Tamat pada 169.4 s selepas sorakan — memotong ekor sahaja, bukan potongan dalam one-take.</td></tr>
<tr><td>10</td><td>Masa perkataan Whisper ±0.3 s</td><td>Sync kapsyen ditala pada gelombang audio di Fasa 2.</td></tr>
<tr><td>11</td><td>Loudness −15.2 LUFS</td><td>Normalisasi ke −14 LUFS, had −1 dBTP (tiada pemprosesan lain).</td></tr></table></section>''')
# ---------- K
P.append('''<section><h2>K. Perkara Untuk Pengesahan Tuan</h2><ol class="k">
<li><b>Transkrip:</b> sahkan perkataan meragukan — “gimari-gimari”, “awam je”, dan terutamanya <b>“berkeluasan 1,700 kaki persegi”</b> (Whisper: “berkeluar seri 1,700 m2”).</li>
<li><b>Gaya kapsyen:</b> loghat verbatim (“duk”, “Tak duk”) atau Bahasa Melayu standard? Ejaan “Pasir Putih” (sebutan) atau “Pasir Puteh” (rasmi)?</li>
<li><b>Bunyi 12.75–13.50 s:</b> “ee/emm” (potong) atau sebahagian “traditional” (kekal)? — dengar klip dalam bahagian C.</li>
<li><b>Lokasi:</b> “Pasir Puteh, Kelantan” betul? Boleh dipaparkan?</li>
<li><b>Spesifikasi:</b> 1,700 kps · 4 bilik tidur · 3 bilik air · konsep “English Style” — betul? Ada maklumat lain (harga, jenis lot, nama klien) yang <i>boleh</i> dipaparkan? (Tiada yang akan direka.)</li>
<li><b>Identiti ruang:</b> (a) Bilik pink besar = Bilik Utama? (b) Bilik Air 1 = en-suite? (c) Bilik pink muda (105–113 s) &amp; bilik lilac (117–122 s) dua bilik berbeza? (d) 146–151 s = ruang basuh / wet kitchen? (e) 55–61 &amp; 84–92 s = ruang keluarga?</li>
<li><b>Dimensi bilik:</b> ada pelan/ukuran? Jika tiada, label gaya R2 (tanpa dimensi).</li>
<li><b>Hook:</b> pilih H1 / H2 (Text Behind Subject) / H3 — atau gabungan.</li>
<li><b>CTA:</b> E1 atau E2? Nombor telefon / handle media sosial yang hendak dipaparkan (jika ada).</li>
<li><b>Nama presenter:</b> perlu dipaparkan (lower-third)? Nama pada baju kelihatan seperti “ABDUL AZIZ” — sila sahkan; tidak akan digunakan tanpa izin.</li>
<li><b>Audio tour:</b> biar senyap, atau rancang muzik/ambien pada fasa kemudian?</li>
<li><b>Warna aksen:</b> #F2DB6F (standard projek Hanif) atau kuning lain?</li>
<li><b>Profil kelajuan:</b> Standard (≈2:10) atau Padat (≈2:00)? Slow-mo 0.8× chandelier — ya/tidak?</li>
<li><b>Output:</b> 1080×1920, 30 fps CFR, H.264 (seperti sebelum) — atau 60 fps?</li></ol>
<p class="next">Selepas pengesahan, Fasa 2 — <b>Presenter Clean Cut &amp; House Tour Speed Ramp Preview</b> — akan dihasilkan sebagai preview sahaja.</p></section>''')
css='''body{font-family:Poppins,system-ui,sans-serif;margin:0;background:#f4f2ec;color:#1f2328;font-size:14px;line-height:1.5}
header{background:#14181d;color:#fff;padding:28px 34px}h1{margin:.2em 0;font-size:26px}.kick{color:#F2DB6F;font-weight:700;letter-spacing:.08em;font-size:12px}.sub{opacity:.85}
section{background:#fff;margin:18px auto;max-width:1120px;padding:20px 28px;border-radius:12px;box-shadow:0 1px 3px rgba(0,0,0,.08)}h2{border-left:5px solid #F2DB6F;padding-left:10px;font-size:20px}
table{border-collapse:collapse;width:100%;margin:10px 0}th,td{border-bottom:1px solid #e6e3da;padding:6px 8px;text-align:left;vertical-align:top}th{background:#faf8f2;font-size:13px}
.t{white-space:nowrap;font-family:ui-monospace,monospace;font-size:12.5px}.small{font-size:12px;color:#555}.v{color:#2b8a3e;font-weight:600;font-size:12px;white-space:nowrap}.q{color:#b35c00;font-weight:600;font-size:12px;white-space:nowrap}
.legend{background:rgba(255,255,255,.08);padding:6px 10px;border-radius:8px;display:inline-block}.legend .v{color:#8ce99a}.legend .q{color:#ffc078}
.warn{background:#fff4e6;padding:8px 12px;border-radius:8px}.y{color:#c99a00;font-weight:700}.cap{font-weight:600}
.grid{display:flex;gap:12px;flex-wrap:wrap}figure{margin:0;max-width:200px}figcaption{font-size:12px;color:#444;margin-top:4px}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(520px,1fr));gap:14px}.card{border:1px solid #e6e3da;border-radius:10px;padding:10px 12px}.card h3{margin:.2em 0 .5em;font-size:15px}
.pair{display:flex;gap:8px}.spec th{width:92px;background:none;font-size:12px;color:#666}.spec td{font-size:12.5px}h3.grp{margin-top:22px}
.chart{border:1px solid #e6e3da;border-radius:10px;padding:8px}.sw{display:inline-block;width:12px;height:12px;border-radius:3px;margin:0 4px 0 12px;vertical-align:-1px}
tr.k-walk td{color:#666}ol.k li{margin:6px 0}.next{background:#14181d;color:#fff;padding:10px 14px;border-radius:8px}code{background:#f1f3f5;padding:0 4px;border-radius:4px}'''
open(OUT,'w').write(f'<!DOCTYPE html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Fasa 1 — Analisis House Tour dengan Presenter</title><style>{css}</style></head><body>{"".join(P)}</body></html>')
print('ok')
