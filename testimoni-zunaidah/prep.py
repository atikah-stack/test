# Media prep: assets/video/base.mp4 (gambar sahaja, 30 fps, semua potongan + overlay)
#             assets/audio/dialog.wav (dialog dipotong, dibersihkan) dan assets/audio/mix.wav (dialog+muzik+SFX)
# Jalankan: python3 prep.py   (dari folder projek)
import subprocess, os, sys, json
from fractions import Fraction
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from cuts_plan import SCENES, END_CARD, ZOOMS

FPS = 30
RAW = 'assets/src/new/rawfull.mov'
OV = 'assets/src/ov/'
V = 'assets/video'; A = 'assets/audio'; T = 'assets/video/tmp'
for d in (V, A, T): os.makedirs(d, exist_ok=True)

def fr(x): return round(x * FPS) / FPS  # snap ke frame

# 1) segmen audio, tempoh dibundar ke kelipatan frame -> masa filem tepat frame
SEGS = []   # (film0, film1, src0, src1, scene)
t = 0.0
for sid, _, segs in SCENES:
    for a, b in segs:
        d = round((b - a) * FPS) / FPS
        SEGS.append((round(t, 4), round(t + d, 4), a, a + d, sid)); t += d
DIAL_END = round(t, 4)
TOTAL = round(DIAL_END + END_CARD, 4)

def src_at(f0, f1):
    for s0, s1, a, b, _ in SEGS:
        if s0 - 1e-6 <= f0 and f1 <= s1 + 1e-6: return a + (f0 - s0)
    raise SystemExit(f'shot {f0}-{f1} melintasi potongan audio')

def seg_film(sid, i):  # masa filem mula segmen ke-i babak sid
    return [s for s in SEGS if s[4] == sid][i][0]

# Crop (x0,y0,w) pada raw 1080x1920, tinggi = w*16/9  (sama seperti storyboard yang diluluskan)
WIDE = (60, 440, 800); WIDE2 = (120, 560, 700); CLOSE = (190, 470, 760)
HOOK = (210, 337, 700)
ov_start = {  # overlay: (film mula, film tamat, fail, offset dalam klip, vf tambahan)
}
S2b, S2c, S2d = seg_film('S2', 1), seg_film('S2', 2), seg_film('S2', 3)
S3b = seg_film('S3', 1); S4 = seg_film('S4', 0); S5b = seg_film('S5', 1)
S6 = seg_film('S6', 0); S7 = seg_film('S7', 0); S7c = seg_film('S7', 2)
SHOTS = [  # (f0, f1, kind, src/file, offset, crop/vf, push)
    (0.0, seg_film('S2', 0), 'A', RAW, None, HOOK, 0.085),
    (seg_film('S2', 0), fr(3.80), 'A', RAW, None, WIDE, 0),
    (fr(3.80), fr(6.60), 'O', 'copy_94BE.mov', 0.3, '', 0),
    (fr(6.60), S2c, 'A', RAW, None, WIDE, 0),
    (S2c, fr(9.60), 'A', RAW, None, CLOSE, 0),
    (fr(9.60), seg_film('S3', 0), 'O', 'IMG_3772.mov', 0.4, '', 0),
    (seg_film('S3', 0), fr(13.60), 'A', RAW, None, WIDE, 0),
    (fr(13.60), S4, 'O', 'IMG_7098.mov', 0.2, '', 0),
    (S4, seg_film('S5', 0), 'O', 'IMG_7194.mov', 1.0, '', 0),
    (seg_film('S5', 0), S5b, 'A', RAW, None, WIDE, 0),
    (S5b, S6, 'A', RAW, None, WIDE2, 0),
    (S6, S7, 'O', 'IMG_7115b.mov', 2.3, '', 0),
    (S7, fr(35.40), 'O', 'IMG_7124.mov', 2.5, '', 0),
    (fr(35.40), DIAL_END, 'A', RAW, None, WIDE2, 0.05),
    (DIAL_END, TOTAL, 'O', 'copy_BE74.mov', 1.0, 'transpose=2', 0),
]
GRADE = 'colorbalance=rs=0.03:gs=0.01:bs=-0.03:rm=0.02:bm=-0.02,eq=contrast=1.03:saturation=1.04'

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode: print(r.stderr[-2000:]); raise SystemExit(cmd)

def shot(i, f0, f1, kind, src, off, crop, push):
    d = round(f1 - f0, 4); n = round(d * FPS)
    vf = []
    if kind == 'A':
        ss = src_at(f0, f1); x, y, w = crop; h = round(w * 16 / 9)
        vf.append(f'fps={FPS}')
        vf.append(f'crop={w}:{h}:{x}:{y}')
        path = RAW
    else:
        ss = off; path = OV + src
        if crop: vf.append(crop)
        vf.append(f'fps={FPS}')
    if push:
        z = f'(1+{push}*t/{d})'
        vf.append(f"scale=w='trunc(1080*{z}/2)*2':h='trunc(1920*{z}/2)*2':eval=frame:flags=lanczos,crop=1080:1920:(iw-1080)/2:(ih-1920)*0.35")
    else:
        vf.append('scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920')
    vf += [GRADE, 'setsar=1', 'format=yuv420p']
    out = f'{T}/s{i:02d}.mp4'
    run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{ss:.4f}', '-i', path, '-frames:v', str(n), '-vf', ','.join(vf), '-an',
         '-c:v', 'libx264', '-preset', 'slow', '-crf', '10', '-g', '30', '-r', str(FPS),
         '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709', out])
    got = int(subprocess.run(['ffprobe', '-v', 'error', '-count_frames', '-select_streams', 'v', '-show_entries', 'stream=nb_read_frames', '-of', 'csv=p=0', out], capture_output=True, text=True).stdout.strip())
    assert got == n, (i, got, n)
    return out

def video():
    prev = 0.0; files = []
    for i, s in enumerate(SHOTS):
        assert abs(s[0] - prev) < 1e-6, (i, s[0], prev); prev = s[1]
        files.append(shot(i, *s)); print('shot', i, s[0], s[1], s[2], s[3])
    assert abs(prev - TOTAL) < 1e-6
    with open(f'{T}/list.txt', 'w') as f:
        for p in files: f.write(f"file '{os.path.abspath(p)}'\n")
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/list.txt', '-c', 'copy', '-movflags', '+faststart', f'{V}/base.mp4'])

def audio():
    # dialog: setiap segmen 12 ms fade, highpass, denoise ringan
    parts = []
    for i, (f0, f1, a, b, _) in enumerate(SEGS):
        o = f'{T}/a{i:02d}.wav'; d = b - a
        run(['ffmpeg', '-v', 'error', '-y', '-ss', f'{a:.4f}', '-t', f'{d:.4f}', '-i', RAW, '-vn', '-ac', '1', '-ar', '48000',
             '-af', f'highpass=f=80,afftdn=nr=10:nf=-40,afade=t=in:d=0.012,afade=t=out:st={d-0.012:.4f}:d=0.012', o])
        parts.append(o)
    with open(f'{T}/alist.txt', 'w') as f:
        for p in parts: f.write(f"file '{os.path.abspath(p)}'\n")
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'concat', '-safe', '0', '-i', f'{T}/alist.txt', '-af', f'apad=whole_dur={TOTAL}', '-ar', '48000', f'{A}/dialog.wav'])
    # SFX sintetik (deterministik): impak lembut (11/10) dan whoosh halus (After-sales)
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i',
         "aevalsrc='0.9*sin(2*PI*(62+90*exp(-t*30))*t)*exp(-t*9)+0.25*(random(0)-0.5)*exp(-t*45)':s=48000:d=0.6",
         '-af', 'lowpass=f=2500,afade=t=out:st=0.45:d=0.15', f'{A}/impact.wav'])
    run(['ffmpeg', '-v', 'error', '-y', '-f', 'lavfi', '-i', "anoisesrc=d=0.55:c=pink:a=0.5:r=48000",
         '-af', "bandpass=f=1400:w=1800,volume='min(1,t/0.35)*(1-max(0,(t-0.35)/0.2))':eval=frame", f'{A}/whoosh.wav'])
    hit = fr(seg_film('S1', 0) + (181.15 - 178.84)); wh = fr(9.60) - 0.15
    end = DIAL_END
    # muzik: -9 dB di bawah dialog, naik pada kad penutup, fade-out akhir
    music_vol = f"volume='if(lt(t,{end-0.3}),0.34,0.34+0.4*min(1,(t-{end-0.3})/0.6))':eval=frame"
    fc = (f"[0]aformat=channel_layouts=stereo[d];"
          f"[1]atrim=0:{TOTAL},{music_vol},afade=t=out:st={TOTAL-1.6}:d=1.6[m];"
          f"[2]adelay={int(hit*1000)}|{int(hit*1000)},volume=0.45,aformat=channel_layouts=stereo[x];"
          f"[3]adelay={int(wh*1000)}|{int(wh*1000)},volume=0.18,aformat=channel_layouts=stereo[w];"
          f"[d][m][x][w]amix=inputs=4:duration=first:normalize=0,atrim=0:{TOTAL},"
          f"loudnorm=I=-14:TP=-1.5:LRA=9,aresample=48000")
    run(['ffmpeg', '-v', 'error', '-y', '-i', f'{A}/dialog.wav', '-i', 'assets/bgm/bed.wav', '-i', f'{A}/impact.wav', '-i', f'{A}/whoosh.wav',
         '-filter_complex', fc, '-ac', '2', '-ar', '48000', f'{A}/mix.wav'])

if __name__ == '__main__':
    json.dump({'segs': SEGS, 'dial_end': DIAL_END, 'total': TOTAL, 'shots': [s[:4] for s in SHOTS]}, open('timeline.json', 'w'), indent=1)
    what = sys.argv[1:] or ['video', 'audio']
    if 'audio' in what: audio()
    if 'video' in what: video()
    print('TOTAL', TOTAL)
