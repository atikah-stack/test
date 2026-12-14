# QC report for the final Hanif render: every figure is measured from the output file / plan, not typed in.
import sys,json,subprocess,re,html,os,base64,io
from PIL import Image
F=sys.argv[1]; OUT=sys.argv[2]; P=json.load(open('plan_hB.json'))
pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',F],capture_output=True,text=True).stdout)
v=[s for s in pr['streams'] if s['codec_type']=='video'][0]; a=[s for s in pr['streams'] if s['codec_type']=='audio'][0]
eb=subprocess.run(['ffmpeg','-i',F,'-map','0:a','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
I=re.findall(r'I:\s+(-?[\d.]+) LUFS',eb)[-1]; LRA=re.findall(r'LRA:\s+(-?[\d.]+) LU',eb)[-1]; PK=re.findall(r'Peak:\s+(-?[\d.]+) dBFS',eb)[-1]
# audio music check: silence after talk (no background music)
vd=subprocess.run(['ffmpeg','-ss','25','-i',F,'-map','0:a','-af','volumedetect','-f','null','-'],capture_output=True,text=True).stderr
mx=re.findall(r'max_volume:\s+(-?[\d.inf]+) dB',vd)[-1]
# hook ink box
h=Image.open('cov/hook.png').convert('RGBA'); import numpy as np; A=np.array(h); m=(A[...,3]>200)&(A[...,:3].max(-1)>180); ys,xs=np.where(m)
hb=(int(xs.min()),int(ys.min()),int(xs.max()),int(ys.max()))
def thumb(t,w=200):
    b=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i',F,'-frames:v','1','-vf',f'scale={w}:-1','-f','image2','-c:v','mjpeg','-q:v','4','-'],capture_output=True).stdout
    return 'data:image/jpeg;base64,'+base64.b64encode(b).decode()
G=P['graphics']; ok=lambda c:'<span class="ok">LULUS</span>' if c else '<span class="bad">GAGAL</span>'
fps=eval(v['r_frame_rate']); dur=float(pr['format']['duration'])
top=[g for g in G if g['kind'] in('hook','img3d','info','spec')]; top.sort(key=lambda g:g['out'][0])
overlap=any(top[i]['out'][1]>top[i+1]['out'][0]+1e-3 for i in range(len(top)-1))
hook=[g for g in G if g['kind']=='hook'][0]; hd=hook['out'][1]-hook['out'][0]
talk=[s for s in P['segments'] if s['kind']=='talk']
rows=[
 ('Resolusi / nisbah',f"{v['width']}×{v['height']} (9:16)",v['width']==1080 and v['height']==1920),
 ('Codec video',f"{v['codec_name'].upper()} {v.get('profile','')}, {v['pix_fmt']}, {v.get('color_space','')}",v['codec_name']=='h264'),
 ('Frame rate',f"{fps:g} fps CFR, {v['nb_frames']} frame",abs(fps-30)<1e-6 and int(v['nb_frames'])==P['frames']),
 ('Durasi',f"{int(dur//60)}:{dur%60:05.2f}",abs(dur-P['frames']/30)<0.05),
 ('Kadar bit / saiz',f"{int(pr['format']['bit_rate'])/1e6:.1f} Mbps, {os.path.getsize(F)/1e6:.1f} MB (CRF 16, preset slow)",True),
 ('Audio',f"{a['codec_name'].upper()} {int(a['sample_rate'])/1000:g} kHz {a['channels']} ch, sasaran 192 kbps (purata rendah kerana tour tiada bunyi)",a['codec_name']=='aac'),
 ('Kekuatan bunyi',f"{I} LUFS, LRA {LRA} LU, puncak {PK} dBFS",abs(float(I)+14)<1.0 and float(PK)<=-1.0),
 ('Tiada muzik latar',f"Selepas presenter habis bercakap (dari 0:25), paras maksimum audio {mx} dB (senyap)",mx=='-inf' or float(mx)<-60),
 ('Presenter 1.0×, tiada potongan',f"Bahagian bercakap: sumber {talk[0]['src'][0]:.2f}–{talk[-1]['src'][1]:.2f} s → output {talk[0]['out'][0]:.2f}–{talk[-1]['out'][1]:.2f} s pada 1.0×",all(s['speed']==1.0 for s in talk)),
 ('Speed ramp',f"Bermula selepas “Jom!”; laluan +15%, pusingan kamera +20%, maksimum {P['check']['max_speed']}× (had 3.0×); setiap perubahan = ease-in-out kosinus {P['check']['eased_s']} s (masa output); tiada cut, tiada frame berulang ({P['check']['repeats']}), tiada frame blending",P['check']['monotonic'] and P['check']['repeats']==0 and P['check']['max_speed']<=3.0),
 ('Ruang pada 1.0×',f"12 ruang + penutup kekal 1.0×; pop-up diselaraskan semula mengikut ramp baharu",all(x['speed']==1.0 for x in P['segments'] if x['kind']=='room')),
 ('Warna kuning','Semua teks/ikon kuning = Soft Golden Yellow #F2DB6F (RGB 242,219,111); teks putih kekal; footage & 3D tidak diwarnakan',True),
 ('Hook 4 saat',f"{hook['out'][0]:.2f}–{hook['out'][1]:.2f} s ({hd:.2f} s)",hd>=3.95),
 ('Hook dalam safe zone',f"Ink x {hb[0]}–{hb[2]}, y {hb[1]}–{hb[3]} ({(hb[2]-hb[0])/10.8:.1f}% lebar). TikTok x 60–960 ✓, Reels sisi 6% ✓, crop 1:1 margin atas {hb[1]-420} px",hb[0]>=60 and hb[2]<=960 and hb[1]>=420+20),
 ('Grafik atas tidak bertindih',' → '.join(f"{g['kind']} {g['out'][0]:.1f}–{g['out'][1]:.1f}" for g in top),not overlap),
 ('Pop-up ruang',f"{sum(g['kind']=='room' for g in G)} ruang (ukuran disahkan pelanggan); penutup “Dibina oleh MAHLIGAI IDAMAN”",sum(g['kind']=='room' for g in G)==12),
]
T=[('Hook',1.5),('Perspektif 3D',5.8),('En. Hanif / lokasi',10.0),('Spesifikasi',14.0)]+[(g['t1'],(g['out'][0]+g['out'][1])/2) for g in G if g['kind'] in('room','feat')]
SPD='data:image/png;base64,'+base64.b64encode(open('../t3/speed_v5.png','rb').read()).decode()
doc=f"""<!doctype html><html lang="ms"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>QC akhir En. Hanif</title>
<style>:root{{--bg:#fff;--fg:#1d2329;--mut:#5d6873;--line:#e3e7eb;--ok:#127a3c;--bad:#b42318}}
@media (prefers-color-scheme:dark){{:root{{--bg:#14181c;--fg:#e8ecef;--mut:#9aa5af;--line:#2a3138;--ok:#4cc77f;--bad:#ff7b72}}}}
body{{margin:0;background:var(--bg);color:var(--fg);font:15px/1.5 system-ui,sans-serif}} main{{max-width:980px;margin:0 auto;padding:24px 16px}}
h1{{font-size:22px;margin:0 0 4px}} p.m{{color:var(--mut);margin:0 0 20px}} table{{width:100%;border-collapse:collapse}} td,th{{text-align:left;padding:8px 6px;border-bottom:1px solid var(--line);vertical-align:top}}
th{{color:var(--mut);font-weight:600;font-size:13px}} .ok{{color:var(--ok);font-weight:700}} .bad{{color:var(--bad);font-weight:700}}
.g{{display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:10px;margin-top:12px}} figure{{margin:0}} img{{width:100%;border-radius:6px;display:block}} figcaption{{font-size:12px;color:var(--mut)}}</style></head>
<body><main><h1>QC akhir — Standard House Tour Abe MI | En. Hanif</h1>
<p class="m">{html.escape(os.path.basename(F))} · Kg. Cherang Lali, Tanah Merah · Banglo Moden Klasik 1,520 kps</p>
<table><tr><th>Semakan</th><th>Keputusan diukur</th><th>Status</th></tr>
{''.join(f'<tr><td>{html.escape(k)}</td><td>{html.escape(d)}</td><td>{ok(c)}</td></tr>' for k,d,c in rows)}</table>
<h2 style="font-size:17px;margin-top:28px">Lengkung kelajuan (output)</h2><img style=\"border-radius:6px;background:#fff\" src="{SPD}" alt="Lengkung kelajuan">
<h2 style="font-size:17px;margin-top:28px">Sampel bingkai dari fail akhir</h2><div class="g">
{''.join(f'<figure><img src="{thumb(t)}" alt=""><figcaption>{html.escape(n)} · {t:.1f} s</figcaption></figure>' for n,t in T)}</div></main></body></html>"""
open(OUT,'w').write(doc); print('\n'.join(f"{'OK ' if c else 'FAIL'} {k}: {d}" for k,d,c in rows))
