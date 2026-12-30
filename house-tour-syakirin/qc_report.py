#!/usr/bin/env python3
"""Build the Phase 1 HTML QC report (self-contained, thumbnails inlined)."""
import base64, json, html

E = html.escape
def img(name):
    b = base64.b64encode(open(f'work/thumbs/{name}.jpg', 'rb').read()).decode()
    return f'data:image/jpeg;base64,{b}'
def tc(s):
    return f"{int(s//60):02d}:{s%60:04.1f}"

edl = json.load(open('cleancut-edl.json'))

ROOMS = {  # id: (room, highlight, issue)
 'S01': ('Luar — fasad', 'Talent intro, pantun + spesifikasi; fasad gable berfinial penuh dalam frame', 'Talent kecil dalam frame 3.7–6.0 s (masih berjalan ke tanda)'),
 'S02': ('Luar — fasad', 'Gerak tangan menunjuk rumah; sudut 3/4 fasad', 'Whip pan 43–46 s dibuang'),
 'S03': ('Anjung + pintu utama', 'Pintu sekuriti kerawang berkaligrafi, kanopi rangka hitam', 'Goyang sederhana semasa naik tangga'),
 'S04': ('Ruang tamu', 'Pintu kaca penuh tinggi, siling plaster berbingkai, kipas 8 bilah', 'Exposure terlebih 58.5–61.5 s dibuang'),
 'S05': ('Ruang makan', 'Chandelier kristal dalam siling terbenam', 'Tilt kipas 70–74.5 s dibuang (calon speed ramp)'),
 'S06': ('Ruang keluarga', 'Ruang terbuka, pintu hitam beralur ke bilik', 'Siling terang, kontras rendah'),
 'S07': ('Dapur kering', 'Lantai mozek hitam-putih, lampu pendant 3 glob, kabinet konkrit + sinki', 'Whip 97 s dibuang'),
 'S08': ('Dapur basah / dobi', 'Tingkap tinggi, mozek bersambung', '—'),
 'S09': ('Bilik stor / utiliti', 'Lantai jubin kelabu', 'Nilai visual rendah; bunyi hentakan 104–112 s'),
 'S10': ('Koridor → bilik', 'Pandangan panjang ke pintu bilik', 'Whip 112–113 s dibuang'),
 'S11': ('Bilik tidur utama', 'Lantai rupa kayu, lampu dinding, tingkap dua sisi', '—'),
 'S12': ('Bilik air utama', 'Jubin dinding rupa marmar, sinki pedestal, rain shower, tingkap tinggi', 'Ruang sempit, kamera ultra-wide herot di tepi'),
 'S13': ('Bilik tidur 2', 'Dinding feature lilac, kipas siling', 'Jalan koridor 145–151 s dibuang'),
 'S14': ('Bilik air 2 (en-suite)', 'Jubin kelabu gelap + jubin feature bercorak, sekatan kaca, rain shower', 'Whip 158–160 s dibuang'),
 'S15': ('Bilik tidur 3', 'Dinding lilac, tingkap dua sisi', 'Whip 173–177 s dibuang'),
 'S16': ('Bilik tidur 4', 'Dinding putih, tingkap sudut', '—'),
 'S17': ('Bilik air 3 (umum)', 'Jubin kelabu, rain shower', 'Puncak audio -3.7 dBFS 203–208 s'),
 'S18': ('Penutup — ruang tamu', 'Wide penuh: chandelier + kipas + pintu kaca', 'Pan laju 224–226 s'),
}

AUDIT = [
 ('Fail', 'IMG_original.mov · 587,303,588 bait · SHA-256 28c01e81…6026cd', 'ok', 'Fail asal disimpan tanpa diubah di assets/src/'),
 ('Sumber', 'Google Drive usercontent, HTTP 200, application/octet-stream', 'ok', 'Bukan halaman HTML. Ini fail QuickTime sebenar, bukan preview streaming'),
 ('Peranti', 'Apple iPhone 16 Pro Max · dirakam 30 Dis 2026', 'ok', ''),
 ('Tempoh', '229.015 s (3:49.0)', 'ok', ''),
 ('Resolusi', '1920×1080 dengan putaran -90°, jadi paparan 1080×1920 (9:16 menegak)', 'ok', 'Sesuai terus untuk Reels/TikTok'),
 ('Frame rate', '59.94 nominal · purata 59.91 (VFR) · 13,721 frame', 'warn', 'VFR ringan. Conform ke CFR 60/30 sebelum edit (sudah dibuat dalam mezzanine)'),
 ('Codec video', 'HEVC Main 10 · 10-bit 4:2:0 · 20.4 Mbps', 'ok', 'Bitrate tinggi, kualiti asal baik'),
 ('Warna', 'HDR HLG (arib-std-b67) · BT.2020', 'warn', 'Perlu tonemap ke SDR BT.709 untuk media sosial. Sudah dibuat (hable)'),
 ('Audio', 'AAC-LC · 48 kHz · stereo · 98.6 kbps', 'warn', 'Bitrate audio rendah (biasa untuk iPhone) tapi cukup untuk suara'),
 ('Loudness', 'Integrated -27.2 LUFS · LRA 24.4 LU · True peak -1.7 dBTP', 'warn', 'Terlalu perlahan untuk sosial (sasaran -14 LUFS) dan julat terlalu lebar'),
 ('Noise floor', '-50.8 dB', 'ok', 'Bersih. Bunyi angin di luar minimum'),
 ('Exposure', 'Terlebih 58.5–61.5 s (masuk dari luar ke dalam)', 'warn', 'Dibuang dalam clean cut'),
 ('Gerakan kamera', 'Whip/pan laju: 43–46, 70–74, 97, 105, 112–113, 145–151, 158–160, 173–177, 189, 224–226 s', 'warn', 'Dibuang, atau dicadang sebagai transisi speed ramp'),
 ('Lensa', 'Ultra-wide (0.5×), garis menegak menumpu di bucu', 'warn', 'Cadang pembetulan lensa ringan + crop 3–5% dalam Phase 2'),
]

PERF = [
 ('Penyampaian intro', 9, 'Yakin, senyum, pantun berirama dan mudah diingati. Rentak 119 patah perkataan seminit, selesa.'),
 ('Kejelasan sebutan', 7, '"kaki" kedengaran seperti "hagi" dan "house tour" seperti "haus tuak". Caption perlu ejaan betul.'),
 ('Eye contact', 8, 'Melihat kamera sepanjang intro. Semasa tour lebih banyak melihat ruang, dan itu wajar.'),
 ('Bahasa badan', 9, 'Gerak tangan "present" terbuka di setiap ruang, sesuai untuk titik potong dan punch-in.'),
 ('Tenaga semasa tour', 6, 'Hampir senyap selepas 0:30. Hanya sebutan perlahan di luar mic, jadi tiada audio talent yang boleh digunakan.'),
 ('Kesinambungan', 8, 'Laluan logik: luar → anjung → ruang tamu → makan → keluarga → dapur → bilik → bilik air → kembali ke ruang tamu.'),
]

DIM = [
 ('Keluasan binaan', '2,187 kaki persegi', 'Disebut 00:20.1', 'Tidak boleh disahkan dari video', 'warn', 'Perlukan pelan lantai atau dokumen jualan untuk pengesahan'),
 ('Bilik tidur', '4', 'Disebut 00:24.0', '4 dikenal pasti: utama (2:03), bilik 2 (2:31), bilik 3 (2:57), bilik 4 (3:10)', 'ok', 'Sepadan'),
 ('Bilik air', '3', 'Disebut 00:25.7', '3 dikenal pasti: utama (2:15), en-suite bilik 2 (2:40), umum (3:22)', 'ok', 'Sepadan'),
 ('Konsep', 'Moden tradisional', 'Disebut 00:18.7', 'Atap gable berfinial, kanopi rangka, pintu kerawang. Konsisten', 'ok', 'Sepadan'),
 ('Lokasi', 'Wakaf Tapai', 'Brief sahaja', 'Tidak disebut dalam video', 'warn', 'Paparkan sebagai teks dan sahkan ejaan'),
]

HOOKS = [
 ('h_facade', 'A · Spek padat', '"BANGLO 2,187 KAKI PERSEGI — 4 BILIK, 3 BILIK AIR"', 'Fasad 3/4 dengan gerak tangan talent (0:40) + kiraan nombor naik. Terus ke intinya, sesuai untuk pembeli.', 'Disyorkan'),
 ('h_door', 'B · Buka pintu', '"TENGOK APA DI SEBALIK PINTU NI…"', 'Pintu kerawang dibuka (0:55) pada 0.5× slow-mo 60p, kemudian whip ke chandelier. Visual paling kuat dalam footage.', 'Disyorkan'),
 ('h_chand', 'C · Pantun cold open', '"Kayu cengal ukiran lama…" (audio asal 0:04–0:08)', 'Pantun dimainkan di atas montaj pantas: chandelier, pendant dapur, kipas. Unik dan bercirikan tempatan.', 'Alternatif'),
 ('h_final', 'D · Hasil dulu', '"INI RUMAH STANDARD?!"', 'Mula dengan wide ruang tamu penutup (3:44), kemudian potong ke intro. Pastikan dakwaan "standard" tepat.', 'Alternatif'),
 ('h_kitchen', 'E · Lokasi', '"BANGLO MODEN TRADISIONAL DI WAKAF TAPAI"', 'Dapur mozek + pendant (1:33) atau fasad. Sesuai untuk iklan bertarget lokasi.', 'Alternatif'),
]

ARCH = [
 ('00:00–00:48', 'Fasad moden tradisional', 'Atap gable dengan finial, kanopi/awning rangka hitam, kemasan putih-kelabu, tiang bertekstur batu', 'Push-in perlahan 1.00→1.08'),
 ('00:48–00:57', 'Pintu sekuriti kerawang', 'Panel kerawang geometri dengan kaligrafi, bingkai hitam, anjung berjubin kelabu', 'Hook / slow-mo 0.5×'),
 ('01:02–01:10', 'Ruang tamu', 'Pintu kaca penuh tinggi berbingkai hitam, siling plaster bertingkat, downlight, kipas 8 bilah', 'Tilt ke siling'),
 ('01:14–01:20', 'Ruang makan', 'Chandelier kristal dalam siling terbenam', 'Hero shot'),
 ('01:28–01:37', 'Dapur kering', 'Lantai mozek hitam-putih, pendant 3 glob, kabinet konkrit + sinki', 'Hero shot'),
 ('02:03–02:15', 'Bilik tidur utama', 'Lantai rupa kayu, lampu dinding, tingkap dua sisi', 'Wide'),
 ('02:15–02:25', 'Bilik air utama', 'Jubin rupa marmar, sinki pedestal, rain shower, tingkap tinggi', 'Detail'),
 ('02:31–02:52', 'Bilik 2 + en-suite', 'Dinding lilac. En-suite berjubin gelap + feature bercorak, sekatan kaca', 'Detail'),
 ('03:34–03:49', 'Ruang tamu penutup', 'Wide keseluruhan: chandelier, kipas, pintu kaca, lantai berkilat', 'Outro / hook D'),
]

RAMPS = [
 ('0:00', 'Hook B', '54.0–57.0', '1.0× → 0.5× (55.0–56.2) → 1.0×', 'Scale 1.00→1.10 pada pintu, motion blur pada whip keluar'),
 ('0:03', 'Intro talent', '8.4–26.5', '1.0× (audio asal)', 'Punch-in 1.00/1.12 berselang pada "2,187", "empat", "tiga"; caption + kiraan nombor'),
 ('0:21', 'Ke anjung', '43.0–48.0', '1.0 → 4.0× → 1.0 (whip 44–46 sebagai transisi)', 'Ikut arah pan ke kiri, blur 8–12 px pada puncak'),
 ('0:23', 'Masuk rumah', '57.5–64.0', '3.0× melalui blowout 58.5–61.5', 'Menyembunyikan exposure terlebih, kemudian ease-out ke 1.0×'),
 ('0:26', 'Siling ruang tamu', '70.0–74.5', '2.0×', 'Tilt kipas sebagai transisi ke chandelier'),
 ('0:28', 'Chandelier', '74.5–78.5', '1.0× → 0.7×', 'Push-in 1.00→1.10'),
 ('0:32', 'Dapur', '88.5–95.0', '1.5× jalan, 1.0× semasa gerak tangan (~91)', 'Tilt kecil ke pendant'),
 ('0:37', 'Koridor', '113.0–123.0', '3.5× hyperlapse', 'Stabilkan, crop 4%'),
 ('0:40', 'Bilik utama + bilik air', '123.0–145.0', '1.0× gerak tangan / 2.0× jalan', 'Push-in pada sinki & rain shower'),
 ('0:50', 'Bilik 2–4', '151.0–201.0', '2.0× setiap bilik, 1.0× pada gerak tangan "present"', 'Label bilik slide-in, potong ikut beat'),
 ('1:02', 'Bilik air 3', '202.5–213.0', '2.0×', 'Detail jubin'),
 ('1:06', 'Penutup', '214.0–229.0', '1.5× → 1.0× pada 222', 'Pull-out 1.10→1.00 + logo + CTA'),
]

def status(s):
    return {'ok': '<b class=ok>Lulus</b>', 'warn': '<b class=warn>Perhatian</b>', 'bad': '<b class=bad>Gagal</b>'}[s]

total = edl[-1]['rec_out']
seg_rows = ''.join(
    f"<tr><td class=name><img src='{img(s['id'])}' alt=''><b>{s['id']}</b></td><td>{E(ROOMS[s['id']][0])}</td>"
    f"<td>{tc(s['src_in'])}–{tc(s['src_out'])}</td><td>{tc(s['rec_in'])}</td><td>{s['dur']:.1f}s</td>"
    f"<td>{E(ROOMS[s['id']][1])}</td><td>{E(ROOMS[s['id']][2])}</td></tr>" for s in edl)
bars = ''.join(
    f"<div class=seg style='flex:{s['dur']}' title='{E(s['id']+' '+ROOMS[s['id']][0])}'><span>{s['id'][1:]}</span></div>" for s in edl)
audit_rows = ''.join(f"<tr><td>{E(a)}</td><td>{E(b)}</td><td>{status(c)}</td><td>{E(d)}</td></tr>" for a, b, c, d in AUDIT)
perf_rows = ''.join(
    f"<div class=perf><div><b>{E(a)}</b><span>{n}/10</span></div><i><u style='width:{n*10}%'></u></i><p>{E(t)}</p></div>" for a, n, t in PERF)
dim_rows = ''.join(f"<tr><td>{E(a)}</td><td><b>{E(b)}</b></td><td>{E(c)}</td><td>{E(d)}</td><td>{status(s)}</td><td>{E(n)}</td></tr>" for a, b, c, d, s, n in DIM)
hook_cards = ''.join(
    f"<figure class=hook><img src='{img(k)}' alt=''><figcaption><small>{E(t)} · {E(r)}</small><b>{E(h)}</b><p>{E(d)}</p></figcaption></figure>" for k, t, h, d, r in HOOKS)
arch_rows = ''.join(f"<tr><td>{a}</td><td><b>{E(b)}</b></td><td>{E(c)}</td><td>{E(d)}</td></tr>" for a, b, c, d in ARCH)
ramp_rows = ''.join(f"<tr><td>{a}</td><td><b>{E(b)}</b></td><td>{b2}</td><td>{E(c)}</td><td>{E(d)}</td></tr>" for a, b, b2, c, d in RAMPS)
transcript = open('transkrip.md').read()
intro = [("00:04.0", "Kayu cengal ukiran lama, dipadan kaca, nampak bergaya. Usahlah segan, marilah bersama, kita meninjau segenap ruangnya."),
         ("00:13.7", "Tuan-tuan, di belakang saya* ini, tersergam indah banglo yang berkonsepkan moden tradisional"),
         ("00:20.0", "yang berkeluasan 2,187 kaki persegi, ada empat bilik tidur dan juga tiga bilik air."),
         ("00:26.7", "Apa tunggu lagi? Jom kita house tour.")]
intro_rows = ''.join(f"<tr><td>{a}</td><td>{E(b)}</td></tr>" for a, b in intro)

page = f"""<!DOCTYPE html><html lang=ms><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<title>QC Phase 1 — House Tour En. Syakirin</title>
<meta name="claude:search" content="Laporan QC Phase 1 untuk video house tour banglo moden tradisional di Wakaf Tapai: audit teknikal footage, transkrip bertanda masa, analisis talent, pengesahan bilik, pelan clean cut, cadangan hook dan speed ramp. Halaman laporan berjadual dengan gambar kecil setiap babak.">
<link rel=preconnect href=https://fonts.googleapis.com><link href="https://fonts.googleapis.com/css2?family=Schibsted+Grotesk:wght@400;600;700&display=swap" rel=stylesheet>
<style>
:root{{color-scheme:light dark;--bg:light-dark(#e7e4df,#171513);--pan:light-dark(#fff,#211e1b);--ink:light-dark(#151311,#ece8e2);--mut:light-dark(#5e5850,#a8a097);--ln:light-dark(#cfc9c0,#38332e);--acc:#c8371e;--ok:light-dark(#1d7a3a,#5cc27c);--warn:light-dark(#a35b00,#f0a640)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 'Schibsted Grotesk',system-ui,sans-serif;overflow-x:clip}}
main{{max-width:1240px;margin:auto;padding:0 20px 80px}}
header{{display:grid;grid-template-columns:minmax(0,1.3fr) minmax(0,1fr);gap:28px;padding:36px 0 28px;align-items:end}}
h1{{font-size:clamp(32px,5vw,52px);line-height:1.05;margin:0 0 14px}}
h2{{font-size:26px;line-height:1.15;margin:52px 0 6px}}
h2+p{{color:var(--mut);margin:0 0 16px;max-width:70ch}}
.lead{{font-size:18px;max-width:60ch}}
.kpis{{display:grid;grid-template-columns:repeat(2,minmax(0,1fr));gap:1px;background:var(--ln);border:1px solid var(--ln)}}
.kpis div{{background:var(--pan);padding:14px 16px}}.kpis b{{display:block;font-size:30px;line-height:1.1}}.kpis span{{color:var(--mut);font-size:14px}}
.verdict{{background:var(--acc);color:#fff;padding:18px 20px;margin-top:6px}}.verdict b{{font-size:18px}}
nav{{display:flex;gap:18px;overflow-x:auto;padding:12px 0;border-block:1px solid var(--ln);position:sticky;top:0;background:var(--bg);z-index:2}}
nav a{{color:var(--ink);text-decoration:none;white-space:nowrap;font-weight:600;font-size:15px}}nav a:hover{{color:var(--acc)}}
table{{width:100%;border-collapse:collapse;background:var(--pan);font-size:15px}}
th{{text-align:left;font-weight:600;color:var(--mut);border-bottom:2px solid var(--ink);padding:10px}}
td{{border-bottom:1px solid var(--ln);padding:10px;vertical-align:top}}
td.name{{white-space:nowrap}}td.name img{{width:54px;height:96px;object-fit:cover;display:block;margin-bottom:4px}}
.ok{{color:var(--ok)}}.warn{{color:var(--warn)}}.bad{{color:var(--acc)}}
.bar{{display:flex;gap:2px;height:42px;margin:6px 0 4px}}.seg{{background:var(--ink);color:var(--bg);font-size:12px;display:flex;align-items:center;justify-content:center;overflow:hidden}}
.seg:nth-child(1){{background:var(--acc);color:#fff}}
.scale{{display:flex;justify-content:space-between;color:var(--mut);font-size:13px}}
.perfs{{display:grid;grid-template-columns:repeat(auto-fit,minmax(260px,1fr));gap:14px}}
.perf{{background:var(--pan);padding:16px}}.perf div{{display:flex;justify-content:space-between}}.perf span{{font-weight:700;font-size:20px}}
.perf i{{display:block;height:6px;background:var(--ln);margin:8px 0}}.perf u{{display:block;height:6px;background:var(--acc)}}.perf p{{margin:0;color:var(--mut);font-size:15px}}
.hooks{{display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:14px}}
.hook{{margin:0;background:var(--pan);display:grid;grid-template-columns:96px minmax(0,1fr);gap:12px;padding:12px}}
.hook img{{width:96px;height:170px;object-fit:cover}}.hook small{{color:var(--acc);font-weight:600}}.hook b{{display:block;margin:4px 0;line-height:1.25}}.hook p{{margin:0;font-size:14px;color:var(--mut)}}
.issues{{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:14px}}
.issues figure{{margin:0;background:var(--pan);padding:12px;display:flex;gap:12px}}.issues img{{width:80px;height:142px;object-fit:cover}}.issues figcaption{{font-size:14px}}
.next{{background:var(--pan);border-left:6px solid var(--acc);padding:18px 22px}}.next li{{margin:6px 0}}
.scroll{{overflow-x:auto}}code{{font-size:14px}}
@media(max-width:800px){{header{{grid-template-columns:minmax(0,1fr)}}}}
@media(max-width:600px){{table{{font-size:13px}}.scroll .name{{position:sticky;inset-inline-start:0;background:var(--pan)}}}}
</style></head><body><main>
<header><div>
<h1>Footage lulus QC. Clean cut 3:01 sedia untuk disemak.</h1>
<p class=lead>Standard House Tour, En. Syakirin (Wakaf Tapai). Fail asal iPhone dimuat turun dari Google Drive dan diaudit. Fail itu dipotong kepada 18 babak bersih, daripada 3:49 kepada 3:01, tanpa mengubah kelajuan.</p>
<div class=verdict><b>Dua perkara perlu keputusan anda sebelum Phase 2:</b><br>(1) Audio tour 0:30–3:49 tiada dialog yang boleh digunakan. Pilih muzik + label, atau VO baharu. (2) Sahkan "di belakang <u>saya</u> ini" dan angka 2,187 kaki persegi.</div>
</div><div class=kpis>
<div><b>3:49.0</b><span>Tempoh sumber</span></div><div><b>3:01.0</b><span>Clean cut (-21%)</span></div>
<div><b>1080×1920</b><span>9:16 · HEVC 10-bit HDR</span></div><div><b>59.94p</b><span>VFR ringan, 20.4 Mbps</span></div>
<div><b>-27.2 LUFS</b><span>Sumber → -16.8 dalam preview</span></div><div><b>4 + 3</b><span>Bilik tidur + bilik air disahkan</span></div>
</div></header>
<nav><a href=#audit>Audit teknikal</a><a href=#transkrip>Transkrip</a><a href=#talent>Talent</a><a href=#ruang>Ruang & dimensi</a><a href=#cut>Clean cut</a><a href=#seni>Highlight seni bina</a><a href=#hook>Hook</a><a href=#ramp>Speed ramp</a><a href=#isu>Isu</a><a href=#seterusnya>Seterusnya</a></nav>

<h2 id=audit>Fail asal sah dan berkualiti tinggi. Ia perlu tonemap HDR dan normalisasi audio.</h2>
<p>Dimuat turun terus dari Drive (fail asal, bukan preview streaming), disahkan dengan <code>file</code> dan <code>ffprobe</code>. Fail asal tidak diubah.</p>
<div class=scroll><table><tr><th>Item</th><th>Nilai</th><th>Status</th><th>Nota</th></tr>{audit_rows}</table></div>

<h2 id=transkrip>Hanya intro 0:04–0:30 ada ucapan yang jelas.</h2>
<p>Whisper medium (bahasa Melayu), ditranskrip semula per kawasan suara dan disahkan semula selepas dipotong. Bahagian tour diuji dengan audio dikuatkan dan large-v3. Hasilnya hanya halusinasi ("Terima kasih kerana menonton"), jadi tidak dimasukkan. * Perlu pengesahan.</p>
<table><tr><th>Masa</th><th>Ucapan</th></tr>{intro_rows}
<tr><td>00:30–03:49</td><td class=warn>Tiada dialog yang boleh ditranskrip dengan yakin. Hanya sebutan perlahan di luar mic yang padan dengan visual ("Dapur" 1:27, "Tandas" 2:39, "Tiga" 2:53, "Empat… tandas" 3:07). Keyakinan rendah. Lihat transkrip.md.</td></tr></table>

<h2 id=talent>Intro talent kuat. Tour hampir senyap tetapi gerak tangannya cantik.</h2>
<p>Penilaian berdasarkan intro (audio + visual) dan bahasa badan sepanjang tour.</p>
<div class=perfs>{perf_rows}</div>

<h2 id=ruang>4 bilik tidur dan 3 bilik air sepadan dengan video. Keluasan 2,187 kaki persegi belum boleh disahkan.</h2>
<p>Setiap ruang dikenal pasti dari frame (contact sheet setiap 2 s). Dimensi bilik tidak disebut, dan tiada skala dalam frame, jadi ukuran tidak dianggar.</p>
<div class=scroll><table><tr><th>Item</th><th>Dakwaan</th><th>Sumber</th><th>Bukti visual</th><th>Status</th><th>Tindakan</th></tr>{dim_rows}</table></div>

<h2 id=cut>18 babak, 3:01, pada kelajuan asal.</h2>
<p>Dibuang: masa mati 0–3.7 s, whip pan, exposure terlebih semasa masuk, dan jalan koridor yang panjang. Intro talent dikekalkan sepenuhnya, dan disahkan dengan transkrip semula selepas dipotong. Preview ada label babak dan timecode sumber di bahagian atas (untuk semakan sahaja).</p>
<div class=bar>{bars}</div><div class=scale><span>0:00</span><span>1:00</span><span>2:00</span><span>{tc(total)}</span></div>
<div class=scroll><table><tr><th>Babak</th><th>Ruang</th><th>Sumber</th><th>Masuk</th><th>Tempoh</th><th>Highlight</th><th>Nota potongan</th></tr>{seg_rows}</table></div>

<h2 id=seni>Sembilan highlight seni bina untuk ditonjolkan</h2>
<p>Bahan dinilai secara visual sahaja ("rupa kayu" / "rupa marmar"). Sahkan spesifikasi sebenar sebelum dijadikan teks.</p>
<div class=scroll><table><tr><th>Sumber</th><th>Ciri</th><th>Butiran</th><th>Cadangan shot</th></tr>{arch_rows}</table></div>

<h2 id=hook>Hook B (buka pintu) dan A (spek) paling kuat untuk 3 saat pertama.</h2>
<p>Semua teks hook dalam gaya jenama: putih + kuning #FFD230, tanpa kotak.</p>
<div class=hooks>{hook_cards}</div>

<h2 id=ramp>Cadangan reel 60–75 s dengan speed ramp dan keyframe</h2>
<p>Sumber 60p membolehkan slow-mo 0.5× yang bersih. Whip pan sedia ada digunakan semula sebagai transisi. Lajur pertama ialah masa dalam reel.</p>
<div class=scroll><table><tr><th>Reel</th><th>Babak</th><th>Sumber (s)</th><th>Kelajuan</th><th>Keyframe</th></tr>{ramp_rows}</table></div>

<h2 id=isu>Isu yang perlu ditangani</h2>
<div class=issues>
<figure><img src='{img('x_blow')}' alt=''><figcaption><b class=warn>Exposure terlebih</b><br>58.5–61.5 s semasa melangkah masuk. Dibuang, atau disembunyikan dengan ramp 3×.</figcaption></figure>
<figure><img src='{img('x_whip')}' alt=''><figcaption><b class=warn>Whip pan / goyang</b><br>173–177 s (paling teruk). Dibuang dalam clean cut, boleh jadi transisi.</figcaption></figure>
<figure><img src='{img('S09')}' alt=''><figcaption><b class=warn>Hentakan audio</b><br>104–112 s, puncak -1.7 dBFS. Babak stor cadang digugurkan dalam reel.</figcaption></figure>
<figure><img src='{img('S01')}' alt=''><figcaption><b class=warn>Sebutan</b><br>"hagi" → KAKI, "haus tuak" → HOUSE TOUR. Caption perlu betulkan.</figcaption></figure>
</div>

<h2 id=seterusnya>Berhenti di sini. Menunggu kelulusan untuk Phase 2.</h2>
<div class=next><ol>
<li>Pilih hook: <b>B</b>, <b>A</b>, <b>C</b>, <b>D</b> atau <b>E</b>.</li>
<li>Audio tour: muzik + label ruang di skrin, <i>atau</i> VO baharu (rakam sendiri / AI).</li>
<li>Sahkan: "di belakang saya ini", 2,187 kaki persegi, ejaan Wakaf Tapai, harga/CTA jika ada.</li>
<li>Sasaran tempoh reel (cadangan 60–75 s) dan sama ada babak stor (S09) dibuang.</li>
</ol></div>
<p style="color:var(--mut);font-size:13px;margin-top:28px">Fail: assets/src/IMG_original.mov (asal) · renders/cleancut-preview.mp4 · cleancut-edl.json · transkrip.md · cleancut.py · make-master.sh</p>
</main></body></html>"""
open('qc-report-phase1.html', 'w').write(page)
print('ok', len(page))
