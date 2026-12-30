#!/usr/bin/env python3
"""Reopen the final MP4 and measure everything the brief asks for; writes work/final_meas.json + QC images."""
import json, subprocess, sys, re
sys.path.insert(0, '/tmp/claude-0/s/224897827119/scratchpad/pylib')
import numpy as np
F = sys.argv[1]
def run(c): return subprocess.run(c, capture_output=True, text=True).stdout + subprocess.run(c, capture_output=True, text=True).stderr if False else subprocess.run(c, capture_output=True, text=True)
p = json.loads(run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', F]).stdout)
v = [s for s in p['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in p['streams'] if s['codec_type'] == 'audio'][0]
dur = float(p['format']['duration']); vb = int(v.get('bit_rate', 0))
eb = run(['ffmpeg', '-nostdin', '-i', F, '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
summ = eb[eb.rfind('Summary'):]
I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', summ).group(1)); TP = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', summ).group(1))
probe = {'Video': f"{v['codec_name']} {v['profile']} {v['width']}x{v['height']} {v['r_frame_rate']} (avg {v['avg_frame_rate']}) {v['pix_fmt']} {v.get('color_primaries','')}",
         'Bitrate video': f'{vb/1e6:.1f} Mbps', 'Audio': f"{a['codec_name']} {a['sample_rate']} Hz {a['channels']} ch {int(a.get('bit_rate',0))//1000} kbps",
         'Tempoh': f'{dur:.3f} s ({int(dur//60)}:{dur%60:05.2f}), {v.get("nb_frames")} frame', 'Kenyaringan': f'{I} LUFS bersepadu, true peak {TP} dBTP',
         'Saiz': f"{int(p['format']['size'])/1e6:.1f} MB"}
# frames for hook check + crops
def frame(n):
    raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', F, '-vf', f'select=eq(n\\,{n})', '-vframes', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3)
fr = {n: frame(n) for n in (0, 60, 119, 120)}
def yellow(img):  # #FFC83D pixels
    r, g, b = [img[..., i].astype(int) for i in range(3)]
    return (r > 235) & (abs(g - 200) < 22) & (b < 110)
def white(img): return (img.min(axis=2) > 245)
res = {}
for n, img in fr.items():
    ym = yellow(img); ys, xs = np.nonzero(ym[700:1250]); res[n] = int(ym[700:1250].sum())
    if n == 0:
        ys = ys + 700; cy = (ys.min() + ys.max()) / 2; cx = (xs.min() + xs.max()) / 2; ybox = (int(ys.min()), int(ys.max()), int(xs.min()), int(xs.max()))
# line-1 (white) bbox on frame 0 minus frame 120 difference
d = np.abs(fr[0].astype(int) - fr[120].astype(int)).sum(2) > 0  # not meaningful (picture reframed) -> use white text rows
wm = white(fr[0])[850:960]; wy, wx = np.nonzero(wm)
blk_top = 850 + wy.min() if len(wy) else None; blk_bot = ybox[1]
cy_block = (blk_top + blk_bot) / 2 if blk_top else cy
x0 = min(wx.min(), ybox[2]); x1 = max(wx.max(), ybox[3]); cx_block = (x0 + x1) / 2
checks = []
checks.append(('Hook frame 0/60/119 kelihatan, frame 120 hilang', res[0] > 2000 and res[60] > 2000 and res[119] > 2000 and res[120] < 50,
               f'piksel kuning baris 2: f0={res[0]} f60={res[60]} f119={res[119]} f120={res[120]}'))
checks.append(('Hook di tengah (540, 960)', abs(cx_block - 540) <= 6 and abs(cy_block - 960) <= 10,
               f'blok glif x {x0}–{x1} (tengah {cx_block:.0f}), y {blk_top}–{blk_bot} (tengah {cy_block:.0f}); lebar {x1-x0+1} px ≤ 864'))
checks.append(('Spesifikasi eksport', v['codec_name'] == 'h264' and v['width'] == 1080 and v['height'] == 1920 and v['r_frame_rate'] == '30/1' and v['avg_frame_rate'] == '30/1' and 15e6 <= vb <= 22e6 and a['sample_rate'] == '48000' and a['codec_name'] == 'aac',
               f"H.264 1080×1920 CFR 30, {vb/1e6:.1f} Mbps, AAC 48 kHz"))
checks.append(('Kenyaringan', -16 <= I <= -14 and TP <= -1.0, f'{I} LUFS, TP {TP} dBTP (sasaran ~-15 / ≤ -1)'))
# 4:5 and 3:4 crops of frame 0
from PIL import Image
im = Image.fromarray(fr[0])
for name, h in (('4x5', 1350), ('3x4', 1440)):
    t = (1920 - h) // 2; im.crop((0, t, 1080, t + h)).resize((540, h // 2)).save(f'work/crop_{name}.jpg', quality=90)
checks.append(('Ujian crop 4:5 & 3:4', blk_top > (1920 - 1350) // 2 and blk_bot < (1920 + 1350) // 2, 'blok hook kekal penuh dalam crop tengah 4:5 (y 285–1635) dan 3:4 (y 240–1680)'))
Image.fromarray(fr[60]).resize((540, 960)).save('work/hook_f60.jpg', quality=90)
json.dump({'probe': probe, 'checks': checks, 'hook': {'x': [int(x0), int(x1)], 'y': [int(blk_top), int(blk_bot)]}, 'I': I, 'TP': TP, 'dur': dur}, open('work/final_meas.json', 'w'), indent=1, default=str)
print(json.dumps(probe, indent=1)); [print(c) for c in checks]
