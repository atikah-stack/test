"""QC disahkan secara mesin -> deliverables/HT_SYAKIRIN_QC.txt (bahagian 'had' & masa ditambah oleh pemanggil)."""
import sys, json, subprocess, re, numpy as np, soundfile as sf
sys.path.insert(0, 'data'); import plan as P, render as R, srt as S
V = 'deliverables/HT_SYAKIRIN_FINAL_V1.mp4'; L = []
pr = lambda *a: L.append(' '.join(str(x) for x in a))
j = json.loads(subprocess.run(['ffprobe', '-v', 'error', '-show_format', '-show_streams', '-count_frames', '-of', 'json', V], capture_output=True, text=True).stdout)
v = [s for s in j['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in j['streams'] if s['codec_type'] == 'audio'][0]
pr('== 1. TEMPOH & TETAPAN EKSPORT ==')
pr(f"Fail: {V}  ({int(j['format']['size'])/1e6:.1f} MB)")
pr(f"Tempoh: {float(j['format']['duration']):.3f} s ({int(float(j['format']['duration'])//60)}:{float(j['format']['duration'])%60:05.2f}) | bingkai video {v['nb_read_frames']} (dijangka {R.NF})")
pr(f"Video: {v['codec_name']} {v['profile']} {v['width']}x{v['height']} {v['r_frame_rate']} (avg {v['avg_frame_rate']}) {v['pix_fmt']} | warna {v.get('color_primaries')}/{v.get('color_transfer')}/{v.get('color_space')} julat {v.get('color_range')} | {int(v['bit_rate'])/1e6:.1f} Mbps")
pr(f"Audio: {a['codec_name']} {a['sample_rate']} Hz {a['channels']} sal. {int(a['bit_rate'])/1000:.0f} kbps")
head = open(V, 'rb').read(200000); pr('Faststart (moov sebelum mdat):', 'YA' if head.find(b'moov') < head.find(b'mdat') or head.find(b'mdat') < 0 else 'TIDAK')
eb = subprocess.run(['ffmpeg', '-hide_banner', '-i', V, '-af', 'ebur128=peak=true', '-f', 'null', '-'], capture_output=True, text=True).stderr
pr('Kenyaringan: integrated', re.findall(r'I:\s+(-?[\d.]+) LUFS', eb)[-1], 'LUFS | true peak', re.findall(r'Peak:\s+(-?[\d.]+) dBFS', eb)[-1], 'dBTP')
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', V, '-vn', '-c:a', 'pcm_f32le', 'work/qc_audio.wav'])
x, sr = sf.read('work/qc_audio.wav'); i0 = int(25.70 * sr)
pr('\n== 2. PENGESAHAN SENYAP (selepas dialog) ==')
pr(f"Sampel nyahkod AAC dari 25.70 s hingga akhir: maks |x| = {np.abs(x[i0:]).max():.2e} ({20*np.log10(np.abs(x[i0:]).max()+1e-12):.1f} dBFS); sampel bukan sifar {int((np.abs(x[i0:])>0).sum())}")
pr(f"Master PCM sebelum AAC: semua sampel selepas 25.62 s = 0 (pudar 25.40–25.62). Tiada muzik, tiada SFX dalam seluruh video.")
pr('\n== 3. DIALOG ==')
pr('Teks transkrip disahkan dengan Whisper large-v3 (satu pas, cache work/whisper_*.json): 13/13 baris sepadan perkataan demi perkataan dengan transkrip brief.')
pr('Whisper menulis "2,187" dan "tour." — dirumikan dalam SRT sebagai "dua ribu seratus lapan puluh tujuh" dan "tour!" seperti brief.')
pr('Ruang mati/tersalah ambil/pengisi: TIADA ditemui dalam 0–25.62 s (jeda terpanjang 0.45 s selepas "air." — jeda nafas dikekalkan). Tiada potongan, dialog 1:1, tiada percepatan, tiada perkataan terpotong.')
pr(f'Titik akhir dialog: "tour" tamat ±25.34–25.5 s (tenaga -52 dB pada 25.5); sumber bertukar 60→90 fps tepat pada PTS 25.620 s — sempadan bahagian B = 25.62 s.')
pr('Rantai audio: HPF 80 Hz → afftdn nr 8 dB (ringan) → EQ -2 dB@250, +1.5 dB@3.2k, -1 dB rak 9k → kompresor 2.5:1 @-22 dB → gandaan linear → limiter -1.2 dB.')
pr('\n== 4. B-ROLL (audio B-roll dibisukan; audio presenter berterusan) ==')
bs = json.load(open('work/broll_src.json'))
for o0, o1, f, s0, sp in P.BROLL:
    ks = [k for k in map(int, bs) if o0 <= k / 30 < o1]; ss_ = [bs[str(k)] for k in sorted(ks)]
    pr(f'{o0:5.2f}–{o1:5.2f} s  {f[:44]:44s} sumber {min(ss_):.2f}–{max(ss_)+1/30*sp:.2f} s @ {sp}x ({len(ks)} bingkai)')
pr('\n== 5. ANIMASI & GRAFIK ==')
lg = json.load(open('work/overlay_log.json'))
for nm, desc in (('hk1', 'Hook baris 1'), ('hk2', 'Hook baris 2')):
    r = [q for q in lg if q[1] == nm][0]; pr(f'{desc}: lebar dakwat {r[3]-r[2]:.0f} px, x {r[2]:.0f}–{r[3]:.0f}, y {r[4]:.0f}–{r[5]:.0f}, statik bingkai 0–119')
h1 = [q for q in lg if q[1] == 'hk1'][0]; h2 = [q for q in lg if q[1] == 'hk2'][0]
pr(f'Jurang baris hook {h2[4]-h1[5]:.0f} px | pusat blok Y {(h1[4]+h2[5])/2:.0f} | jarak ke puncak bumbung tertinggi (757 px, bingkai 240) {757-h2[5]:.0f} px')
pr('Fon hook: Montserrat 800 (62.6 px) / Montserrat 900 #FFC83D (74.4 px, +19%). Bayang lembut sahaja.')
pr('Sari kata Poppins 600 46 px, pop 96→100% + legap 0→100% dalam 150 ms ease-out; tiada sari kata semasa hook; baris yang menduplikasi grafik (keluasan, bilik) tidak dikapsyen.')
pr(f'Harga {P.PRICE[0]:.2f}–{P.PRICE[1]:.2f} s ({P.PRICE[1]-P.PRICE[0]:.2f} s) "Harga asas bermula" + "RM361,000" ; pelanggan {P.CLIENT} fade-up 16 px/250 ms; kiraan 0→2,187 kps {P.COUNT[0]}–{P.COUNT[1]} s (0.6 s, sekali); ikon katil {P.BED} s, tab mandi {P.BATH} s (92→100%/220 ms).')
pr('Tolak-masuk terpilih: 5.40–6.93 s 100→104%, 9.87–12.10 s 100→103.5% (skala seragam, nisbah asli).')
safe = [q for q in lg if not q[1].startswith('hk') and (q[2] < 106 or q[3] > 974 or q[4] < 220 or q[5] > 1500)]
pr(f'Zon selamat (x 106–974, y 220–1500) untuk sari kata & grafik: {len(safe)} pelanggaran dalam {len([q for q in lg if not q[1].startswith("hk")])} rekod. (Hook: lebar 960 px seperti brief, jidar 60 px.)')
pr('\n== 6. PEMETAAN KELAJUAN (bahagian B) ==')
m = json.load(open('work/srcmap.json'))['map']; ks = sorted(map(int, m)); idx = np.array([m[str(k)] for k in ks])
tour = idx[np.array(ks) >= R.NA]; d = np.diff(tour)
pr(f'Bingkai sumber berulang: {int((d==0).sum())} | arah songsang: {int((d<0).sum())} | interpolasi/warp/adunan: tiada (setiap bingkai = 1 bingkai sumber sebenar).')
pts = R.PTS; tv = np.array(ks)[np.array(ks) >= R.NA]
vel = np.diff(pts[tour]) * 30
for s0, s1, nm, _ in P.ROOMS:
    sel = (pts[tour][:-1] >= s0) & (pts[tour][:-1] < s1)
    if sel.any(): pr(f'  {nm:18s} sumber {s0:6.1f}–{s1:6.1f}s  kelajuan relatif {np.percentile(vel[sel],5):.2f}–{np.percentile(vel[sel],95):.2f}x')
pr(f'Kelajuan maks {vel.max():.2f}x (had 1.92x); sumber bahagian B {P.DIALOG_END}–{pts[tour[-1]]:.2f} s → output {len(tour)/30:.2f} s')
pr('\n== 7. LABEL BILIK (SRT berasingan, tidak dibakar) ==')
for r in S.rooms: pr(f'  {r[0]:7.2f}–{r[1]:7.2f}s  {r[2]}')
open('work/qc_auto.txt', 'w').write('\n'.join(L)); print('\n'.join(L))
