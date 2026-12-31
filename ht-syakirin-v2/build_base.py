#!/usr/bin/env python3
"""Build the retimed base picture (no graphics, no audio) from the stabilised 60p mezzanine + EDL.
Writes work/map.json (per output frame: clip, source time) and work/base.mp4 (1080x1920, 30 fps CFR)."""
import sys, json, math, bisect, subprocess
sys.path.insert(0, '/tmp/claude-0/s/224897827119/scratchpad/pylib')
import numpy as np
from edl import CLIPS, FPS, RAMP_OUT, EXT

W, H = 1080, 1920; FS = W * H * 3 // 2
MEZZ = 'assets/video/stab60.mov'

def clip_frames(segs):
    """Eased speed curve over source time, sampled per output frame."""
    a0, b1 = segs[0][0], segs[-1][1]
    bnds = []
    for p, n in zip(segs, segs[1:]):
        R = RAMP_OUT * (p[2] + n[2]) / 2                       # source seconds for ~0.35 s output
        R = min(R, (p[1]-p[0]) * 0.8, (n[1]-n[0]) * 0.8)
        bnds.append((p[1], p[2], n[2], R))
    def v(s):
        for b, a, c, R in bnds:
            if b - R/2 <= s <= b + R/2:
                x = (s - (b - R/2)) / R
                return a + (c - a) * (1 - math.cos(math.pi * x)) / 2
        return next((g[2] for g in segs if g[0] <= s < g[1]), segs[-1][2])
    # integrate T(s)
    step = 0.0005; s, t = a0, 0.0; ss, ts = [a0], [0.0]
    while s < b1 - 1e-9:
        st = min(step, b1 - s); t += st / v(s + st/2); s += st; ss.append(s); ts.append(t)
    n = int(round(ts[-1] * FPS))
    out = []
    for k in range(n):
        i = min(bisect.bisect_left(ts, k / FPS), len(ss)-1); out.append(ss[i])
    return out

def build_map():
    frames, clips, t = [], [], 0
    for cid, purpose, segs, ext in CLIPS:
        f = clip_frames(segs)
        clips.append({'id': cid, 'purpose': purpose, 'out_in': t / FPS, 'out_out': (t + len(f)) / FPS,
                      'src_in': segs[0][0], 'src_out': segs[-1][1], 'segs': segs, 'f0': t, 'n': len(f), 'ext': ext})
        frames += [(cid, round(x, 4)) for x in f]; t += len(f)
    return frames, clips

def out_time(clips, frames, cid, src):
    c = next(c for c in clips if c['id'] == cid)
    srcs = [frames[c['f0'] + k][1] for k in range(c['n'])]
    return (c['f0'] + bisect.bisect_left(srcs, src)) / FPS

# exposure surge correction (standard1 56.6-60.0 s)
prof = json.load(open('work/expo_profile.json')); pt = [p[0] for p in prof]; py = [p[1] for p in prof]
TARGET = 156.0
def gain(s):
    if s < 56.5 or s > 60.2: return 1.0
    y = float(np.interp(s, pt, py)); return 1.0 if y <= TARGET else (TARGET - 16) / (y - 16)
def sgain(s): return float(np.mean([gain(s + d) for d in np.linspace(-0.15, 0.15, 7)]))

def render(frames):
    # random access via ffmpeg seeking per clip run (sources are not monotonic across clips)
    enc = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-y', '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-s', f'{W}x{H}',
                            '-r', str(FPS), '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '12', '-pix_fmt', 'yuv420p',
                            '-color_primaries', 'bt709', '-color_trc', 'bt709', '-colorspace', 'bt709', 'work/base.mp4'], stdin=subprocess.PIPE)
    runs, cur = [], None
    for cid, s in frames:
        if cur is None or cur[0] != cid: cur = [cid, []]; runs.append(cur)
        cur[1].append(s)
    extmap = {c[0]: c[3] for c in CLIPS}
    for cid, srcs in runs:
        if extmap[cid]:
            path, kind = EXT[extmap[cid]]
            sp = next(c[2][0][2] for c in CLIPS if c[0] == cid)
            vf = (f"setpts=(PTS-STARTPTS)/{sp},fps=30," +
                  ("scale=1080:-2:flags=lanczos,crop=1080:1920,eq=contrast=1.06:saturation=1.22:gamma=0.98,colorbalance=rm=0.02:bm=-0.03"
                   if kind == 'drone' else "scale=1080:1920:flags=lanczos") + ",format=yuv420p")
            raw = subprocess.run(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{srcs[0]:.4f}', '-i', path, '-an', '-vf', vf,
                                  '-frames:v', str(len(srcs)), '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'], capture_output=True).stdout
            got = len(raw) // FS
            for k in range(len(srcs)):
                kk = min(k, got - 1); enc.stdin.write(raw[kk * FS:(kk + 1) * FS])
            print(cid, 'ext frames', got, '/', len(srcs)); continue
        j0 = int(round(srcs[0] * 60)) - 2; j0 = max(j0, 0)
        dec = subprocess.Popen(['ffmpeg', '-nostdin', '-v', 'error', '-ss', f'{j0/60:.4f}', '-i', MEZZ, '-f', 'rawvideo', '-pix_fmt', 'yuv420p', '-'],
                               stdout=subprocess.PIPE, bufsize=FS * 4)
        # accurate seek lands on frame j0 (output ts restarts at 0)
        idx, buf = j0 - 1, None
        for s in srcs:
            j = int(round(s * 60))
            while idx < j:
                b = dec.stdout.read(FS)
                if len(b) < FS: break
                buf, idx = b, idx + 1
            g = sgain(s)
            if g < 0.999:
                a = np.frombuffer(buf, np.uint8).astype(np.float32)
                y = 16 + (a[:W*H] - 16) * g; c = 128 + (a[W*H:] - 128) * (0.5 + 0.5 * g)
                enc.stdin.write(np.concatenate([y, c]).clip(0, 255).astype(np.uint8).tobytes())
            else:
                enc.stdin.write(buf)
        dec.stdout.close(); dec.kill(); dec.wait()
    enc.stdin.close(); enc.wait()

if __name__ == '__main__':
    frames, clips = build_map()
    json.dump({'fps': FPS, 'frames': frames, 'clips': clips, 'total': len(frames) / FPS}, open('work/map.json', 'w'))
    for c in clips: print(f"{c['id']:9s} out {c['out_in']:7.2f}-{c['out_out']:7.2f}  src {c['src_in']:7.2f}-{c['src_out']:7.2f}")
    print('total', round(len(frames) / FPS, 2))
    if '--render' in sys.argv: render(frames); print('base done')
