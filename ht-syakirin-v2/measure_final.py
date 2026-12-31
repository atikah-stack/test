#!/usr/bin/env python3
"""Reopen the final MP4 and measure what the V2 brief asks for -> work/final_meas.json (+ crop previews)."""
import json, subprocess, sys, re
sys.path.insert(0, '/tmp/claude-0/s/224897827119/scratchpad/pylib')
import numpy as np
from PIL import Image
F = sys.argv[1]
run = lambda c: subprocess.run(c, capture_output=True, text=True)
p = json.loads(run(['ffprobe', '-v', 'error', '-show_streams', '-show_format', '-of', 'json', F]).stdout)
v = [s for s in p['streams'] if s['codec_type'] == 'video'][0]; a = [s for s in p['streams'] if s['codec_type'] == 'audio'][0]
dur = float(p['format']['duration']); vb = int(v.get('bit_rate', 0))
summ = run(['ffmpeg', '-nostdin', '-i', F, '-af', 'ebur128=peak=true', '-f', 'null', '-']).stderr
summ = summ[summ.rfind('Summary'):]
I = float(re.search(r'I:\s+(-?[\d.]+) LUFS', summ).group(1)); TP = float(re.search(r'Peak:\s+(-?[\d.]+) dBFS', summ).group(1))
probe = {'Video': f"{v['codec_name']} {v['profile']} {v['width']}x{v['height']} {v['r_frame_rate']} (avg {v['avg_frame_rate']}) {v['pix_fmt']} {v.get('color_primaries','')}",
         'Bitrate video': f'{vb/1e6:.1f} Mbps', 'Audio': f"{a['codec_name']} {a['sample_rate']} Hz {a['channels']} ch {int(a.get('bit_rate',0))//1000} kbps",
         'Tempoh': f'{dur:.3f} s ({int(dur//60)}:{dur%60:05.2f}), {v.get("nb_frames")} frame', 'Kenyaringan': f'{I} LUFS bersepadu, true peak {TP} dBTP',
         'Saiz': f"{int(p['format']['size'])/1e6:.1f} MB"}
h = json.loads(run(['python3', '-I', 'hook_check.py', F]).stdout.strip().splitlines()[-1])
hm = json.loads(run(['python3', '-I', 'hook_check.py', 'renders/hf_master.mp4']).stdout.strip().splitlines()[-1]); h['static'] = hm['static']; h['bbox_jitter_px'] = hm['bbox_jitter_px']
x0, x1, y0, y1 = h['bbox']
checks = [
 ['Hook frame 0–119 kelihatan, hilang pada 120', h['frames_visible'] == 120 and not h['frame120_visible'], f"{h['frames_visible']}/120 frame ada tajuk; frame 120: {'ada' if h['frame120_visible'] else 'tiada'}"],
 ['Hook kedudukan tetap', h['static'], f"kotak teks+bayang tetap pada semua frame 0–119 (diukur pada master tanpa mampatan, variasi {h['bbox_jitter_px']} px)"],
 ['Hook pusat x=540, y=520', abs(h['center'][0] - 540) <= 6 and abs(h['center'][1] - 520) <= 10, f"pusat ({h['center'][0]:.0f}, {h['center'][1]:.0f}); huruf+bayang x {x0}–{x1}, y {y0}–{y1}"],
 ['Hook dalam zon x 135–945, y 425–615', x0 >= 135 and x1 <= 945 and y0 >= 425 and y1 <= 615, f'x {x0}–{x1}, y {y0}–{y1}'],
 ['Jarak ≥60 px ke puncak bumbung (120 frame)', h['min_gap_to_roof'] >= 60, f"jarak minimum {h['min_gap_to_roof']} px; puncak (termasuk hiasan) y {h['roof_y_range'][0]}–{h['roof_y_range'][1]}"],
 ['Spesifikasi eksport', v['codec_name'] == 'h264' and v['width'] == 1080 and v['height'] == 1920 and v['r_frame_rate'] == '30/1' and v['avg_frame_rate'] == '30/1' and 15e6 <= vb <= 22e6 and a['sample_rate'] == '48000' and a['codec_name'] == 'aac', f'H.264 1080×1920 CFR 30, {vb/1e6:.1f} Mbps, AAC 48 kHz'],
 ['Kenyaringan', -16 <= I <= -14 and TP <= -1.0, f'{I} LUFS, TP {TP} dBTP (sasaran ~-15 / ≤ -1)'],
 ['Crop tengah 4:5 & 3:4', y0 > 285 and y1 < 1635, 'blok hook kekal penuh dalam crop 4:5 (y 285–1635) dan 3:4 (y 240–1680)'],
]
raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-i', F, '-vf', 'select=eq(n\\,60)', '-vframes', '1', '-f', 'rawvideo', '-pix_fmt', 'rgb24', '-'], capture_output=True).stdout
im = Image.fromarray(np.frombuffer(raw, np.uint8).reshape(1920, 1080, 3))
for name, hh in (('4x5', 1350), ('3x4', 1440)):
    t = (1920 - hh) // 2; im.crop((0, t, 1080, t + hh)).resize((540, hh // 2)).save(f'work/crop_{name}.jpg', quality=90)
json.dump({'probe': probe, 'checks': checks, 'hook': h, 'I': I, 'TP': TP, 'dur': dur}, open('work/final_meas.json', 'w'), indent=1)
print(json.dumps(probe, indent=1)); [print(c) for c in checks]
