"""Track a point on the mother's red roof through clip d0157 (used for S2) and write pin keyframes.

Frame-to-frame similarity transform (LK optical flow + RANSAC) on features around the anchor,
chained from the first used frame. Output: tools/pin_track.json  [[clip_time, x, y], ...] (1080x1920 px).
usage: python3 tools/track_pin.py assets/clips/d0157.mp4 T0 T1 X0 Y0
"""
import sys, json
import numpy as np, cv2

src, t0, t1, x0, y0 = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5])
cap = cv2.VideoCapture(src)
fps = cap.get(cv2.CAP_PROP_FPS)
f0, f1 = round(t0 * fps), round(t1 * fps)
cap.set(cv2.CAP_PROP_POS_FRAMES, f0)
ok, frame = cap.read()
prev = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
pt = np.array([x0, y0])
out = [[round(f0 / fps, 4), float(pt[0]), float(pt[1])]]
R = 260
for f in range(f0 + 1, f1 + 1):
    ok, frame = cap.read()
    if not ok:
        break
    cur = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    mask = np.zeros_like(prev)
    cx, cy = int(pt[0]), int(pt[1])
    mask[max(0, cy - R):cy + R, max(0, cx - R):cx + R] = 255
    p0 = cv2.goodFeaturesToTrack(prev, 400, 0.01, 8, mask=mask)
    p1, st, _ = cv2.calcOpticalFlowPyrLK(prev, cur, p0, None, winSize=(31, 31), maxLevel=4)
    g0, g1 = p0[st == 1], p1[st == 1]
    M, inl = cv2.estimateAffinePartial2D(g0, g1, method=cv2.RANSAC, ransacReprojThreshold=2.0)
    pt = M @ np.array([pt[0], pt[1], 1.0])
    out.append([round(f / fps, 4), float(pt[0]), float(pt[1])])
    prev = cur
# light smoothing (centred 5-frame moving average) to remove sub-pixel jitter
a = np.array(out)
for c in (1, 2):
    s = a[:, c].copy()
    k = np.convolve(np.pad(s, 2, mode="edge"), np.ones(5) / 5, mode="valid")
    a[:, c] = k
json.dump([[round(t, 4), round(x, 1), round(y, 1)] for t, x, y in a.tolist()], open("tools/pin_track.json", "w"))
print("frames", len(a), "start", a[0].round(1).tolist(), "end", a[-1].round(1).tolist(),
      "xrange", a[:, 1].min().round(), a[:, 1].max().round(), "yrange", a[:, 2].min().round(), a[:, 2].max().round())
