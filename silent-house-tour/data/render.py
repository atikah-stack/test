#!/usr/bin/env python3
"""Render speed ramp dengan PEMILIHAN BINGKAI ASAL (tiada interpolasi, tiada frame blending,
tiada ghosting). Setiap bingkai output = bingkai sumber terdekat dengan masa asal T(u).
Guna: python3 data/render.py OUT.mp4 [u0 u1] [--hud] [--crf N]
  u0/u1 = julat masa OUTPUT (s). --hud = tindanan pratonton (kelajuan + masa asal)."""
import sys, os, subprocess, numpy as np
sys.path.insert(0, os.path.dirname(__file__))
from plan import frame_map, FPS

SRC = os.path.join(os.path.dirname(__file__), '..', 'assets', 'src', 'raw-original.mov')
W, H = 1080, 1920; FB = W * H * 3 // 2
args = [a for a in sys.argv[1:] if not a.startswith('--')]
out = args[0]
hud = '--hud' in sys.argv
crf = sys.argv[sys.argv.index('--crf') + 1] if '--crf' in sys.argv else '16'
if '--crf' in sys.argv: args = [a for a in args if a != crf]
uo, To, so = frame_map()
pts = np.load(os.path.join(os.path.dirname(__file__), '..', 'work', 'motion.npz'))['t']
if len(args) >= 3:
    m = (uo >= float(args[1])) & (uo < float(args[2])); uo, To, so = uo[m], To[m], so[m]
idx = np.clip(np.searchsorted(pts, To - 0.02), 0, len(pts) - 1)    # bingkai sumber terdekat
i0 = int(idx[0])
seek = max(0, i0 - 1)
# nyahkod dari bingkai 'seek' (carian tepat), bingkai asal tanpa penukaran kadar
dec = subprocess.Popen(['ffmpeg', '-v', 'error', '-ss', f'{pts[seek]:.4f}', '-i', SRC, '-map', '0:v:0',
                        '-fps_mode', 'passthrough', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'],
                       stdout=subprocess.PIPE)
vf = ['-vf', 'null']
if hud:
    ass = out + '.ass'
    with open(ass, 'w') as f:
        f.write('[Script Info]\nPlayResX: 1080\nPlayResY: 1920\n\n[V4+ Styles]\nFormat: Name, Fontname, Fontsize, '
                'PrimaryColour, OutlineColour, BackColour, Bold, Alignment, MarginL, MarginR, MarginV, BorderStyle, '
                'Outline, Shadow\nStyle: H,DejaVu Sans Mono,34,&H00FFFFFF,&H00000000,&H80000000,1,7,24,24,24,3,6,0\n\n'
                '[Events]\nFormat: Layer, Start, End, Style, Text\n')
        def ts(x): return f'{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}'
        for k in range(len(uo)):
            a = uo[k] - uo[0]; b = a + 1 / FPS
            bar = '█' * int(round(so[k] / 3 * 12)) + '·' * (12 - int(round(so[k] / 3 * 12)))
            f.write(f'Dialogue: 0,{ts(a)},{ts(b)},H,PRATONTON  out {uo[k]:6.2f}s  asal {To[k]:6.2f}s\\N'
                    f'{{\\c&H3DC8FF&}}{so[k]:.2f}x {bar}\n')
    vf = ['-vf', f'subtitles={ass}']
enc = subprocess.Popen(['ffmpeg', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}',
                        '-r', str(FPS), '-i', '-', *vf, '-c:v', 'libx264', '-preset', 'slow', '-crf', crf,
                        '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-colorspace', 'bt709', '-color_primaries',
                        'bt709', '-color_trc', 'bt709', '-movflags', '+faststart', '-an', out], stdin=subprocess.PIPE)
cur = seek - 1; buf = None; used = []; eof = False
for k, want in enumerate(idx):
    while cur < want:
        b = dec.stdout.read(FB)
        if len(b) < FB: eof = True; break
        buf = b; cur += 1
    if eof and used and cur == used[-1]: break      # hujung sumber: jangan ulang bingkai terakhir
    enc.stdin.write(buf); used.append(cur)
enc.stdin.close(); enc.wait(); dec.kill()
used = np.array(used); st = np.diff(used)
print(f'{out}: {len(used)} bingkai, {len(used)/FPS:.2f} s; langkah sumber/bingkai min {st.min()} maks {st.max()}; '
      f'bingkai berulang {int((st == 0).sum())}')
