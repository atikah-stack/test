"""V2 master source: frame-exact decoding of copy_FA002C5A-...mov (59.94 fps, 16,355 frames). Times are source seconds E."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
import json, subprocess, bisect, numpy as np
S = "/tmp/claude-0/s/472480194831/scratchpad"
SRC = S + "/v2b/src.mov"
PTS = json.load(open(S + "/v2b/pts.json")); N = len(PTS); W, H = 1080, 1920
SFPS = 60000 / 1001

def idx_of_E(E):
    """nearest source frame to time E"""
    i = bisect.bisect_left(PTS, E)
    if i <= 0: return 0
    if i >= N: return N - 1
    return i if PTS[i] - E < E - PTS[i - 1] else i - 1

class Source:
    def __init__(s, path=SRC, w=W, h=H): s.path = path; s.p = None; s.pos = None; s.w = w; s.h = h; s.cache = {}
    def _start(s, i):
        if s.p: s.p.kill()
        ss = max(0.0, PTS[i] - 0.004)
        vf = f"scale={s.w}:{s.h}:in_color_matrix=bt709:in_range=tv:out_range=pc:flags=bicubic,format=rgb24"
        s.p = subprocess.Popen(["ffmpeg", "-v", "error", "-ss", f"{ss:.6f}", "-i", s.path, "-an", "-fps_mode", "passthrough", "-enc_time_base", "demux",
                                "-vf", vf, "-f", "rawvideo", "-"], stdout=subprocess.PIPE, stderr=subprocess.DEVNULL, bufsize=10 ** 8)
        s.pos = i
    def get(s, i):
        if i in s.cache: return s.cache[i]
        if s.p is None or i < s.pos or i - s.pos > 400: s._start(i)
        fr = None
        while s.pos <= i:
            b = s.p.stdout.read(s.w * s.h * 3)
            if len(b) < s.w * s.h * 3: raise RuntimeError(f"EOF at {s.pos}")
            fr = np.frombuffer(b, np.uint8).reshape(s.h, s.w, 3); s.cache[s.pos] = fr; s.pos += 1
        if len(s.cache) > 48:
            for k in list(s.cache)[:-48]: del s.cache[k]
        return s.cache[i]
