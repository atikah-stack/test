import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
import subprocess, numpy as np, cv2
src, out = sys.argv[1], sys.argv[2]
W, H = 180, 320
p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", src, "-vf", f"scale={W}:{H}:flags=area,format=gray", "-f", "rawvideo", "-"], stdout=subprocess.PIPE)
prev = None; rows = []
yy, xx = np.mgrid[0:H, 0:W]; cx, cy = (W - 1) / 2, (H - 1) / 2; rx, ry = xx - cx, yy - cy; rn = np.sqrt(rx**2 + ry**2) + 1e-6
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    g = np.frombuffer(b, np.uint8).reshape(H, W)
    sharp = cv2.Laplacian(g, cv2.CV_32F).var()
    if prev is None: rows.append((0, 0, 0, 0, sharp)); prev = g; continue
    diff = np.abs(g.astype(np.int16) - prev).mean()
    f = cv2.calcOpticalFlowFarneback(prev, g, None, 0.5, 3, 15, 3, 5, 1.2, 0)
    dx, dy = np.median(f[..., 0]), np.median(f[..., 1])
    radial = ((f[..., 0] * rx + f[..., 1] * ry) / rn).mean()   # >0 = moving forward (expansion)
    rows.append((diff, dx, dy, radial, sharp)); prev = g
np.save(out, np.array(rows, np.float32)); print("frames", len(rows))
