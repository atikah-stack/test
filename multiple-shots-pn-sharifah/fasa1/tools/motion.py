"""Per-clip camera motion (similarity transform via LK+RANSAC), shake, exposure. Proxies 540x960 SDR."""
import sys, json, glob, os; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
import cv2, numpy as np, av
P = "/tmp/claude-0/s/472480194831/scratchpad/shf/proxy"
out = {}
for p in sorted(glob.glob(P + "/*.mp4")):
    n = os.path.basename(p)[:-4]; c = av.open(p); st = c.streams.video[0]
    prev = None; rows = []
    for fr in c.decode(st):
        t = float(fr.pts * st.time_base); img = fr.to_ndarray(format="rgb24"); g = cv2.cvtColor(cv2.resize(img, (270, 480)), cv2.COLOR_RGB2GRAY)
        y = cv2.cvtColor(img, cv2.COLOR_RGB2GRAY); hi = float((y > 250).mean()); lo = float((y < 8).mean()); mean = float(y.mean())
        dx = dy = rot = sc = 0.0; ok = 0
        if prev is not None:
            pts = cv2.goodFeaturesToTrack(prev, 400, 0.01, 6)
            if pts is not None and len(pts) > 20:
                nx, stt, _ = cv2.calcOpticalFlowPyrLK(prev, g, pts, None, winSize=(21, 21), maxLevel=3)
                a, b = pts[stt[:, 0] == 1], nx[stt[:, 0] == 1]
                if len(a) > 15:
                    M, inl = cv2.estimateAffinePartial2D(a, b, method=cv2.RANSAC, ransacReprojThreshold=1.5)
                    if M is not None:
                        sc = float(np.hypot(M[0, 0], M[1, 0])); rot = float(np.degrees(np.arctan2(M[1, 0], M[0, 0]))); dx, dy = float(M[0, 2]), float(M[1, 2]); ok = int(inl.sum())
        rows.append([t, dx, dy, rot, sc, ok, mean, hi, lo]); prev = g
    R = np.array(rows); fps = (len(R) - 1) / (R[-1, 0] - R[0, 0])
    sp = np.hypot(R[1:, 1], R[1:, 2]) / 270 * fps          # frame widths per second
    # shake: deviation of per-frame translation from a 0.3 s moving average
    k = max(3, int(0.3 * fps) | 1); ker = np.ones(k) / k
    sm = np.stack([np.convolve(R[1:, i], ker, "same") for i in (1, 2)], 1); jit = np.hypot(*(R[1:, 1:3] - sm).T)
    rr = np.cumsum(R[1:, 3]); zz = np.cumprod(np.where(R[1:, 4] > 0, R[1:, 4], 1))
    out[n] = dict(fps=round(fps, 2), dur=round(R[-1, 0], 2), speed_med=round(float(np.median(sp)), 3), speed_max=round(float(np.percentile(sp, 98)), 3),
                  jitter_px=round(float(np.median(jit)), 3), jitter_p95=round(float(np.percentile(jit, 95)), 3), roll_total=round(float(rr[-1]), 2), roll_range=round(float(rr.max() - rr.min()), 2),
                  zoom_total=round(float(zz[-1]), 3), luma=round(float(R[:, 6].mean()), 1), clip_hi=round(float(R[:, 7].mean() * 100), 2), clip_lo=round(float(R[:, 8].mean() * 100), 2),
                  series=dict(t=R[1:, 0].round(3).tolist(), sp=sp.round(3).tolist(), jit=jit.round(3).tolist(), roll=rr.round(2).tolist(), zoom=zz.round(4).tolist(), dx=R[1:, 1].round(2).tolist(), dy=R[1:, 2].round(2).tolist()))
    o = out[n]; print(f"{n:10s} fps {o['fps']:6.2f} dur {o['dur']:5.2f} speed med {o['speed_med']:.3f} p98 {o['speed_max']:.3f} W/s  jit {o['jitter_px']:.2f}/{o['jitter_p95']:.2f}px  roll {o['roll_total']:+.2f} (range {o['roll_range']:.2f})  zoom {o['zoom_total']:.3f}  luma {o['luma']:.0f} hi {o['clip_hi']:.2f}% lo {o['clip_lo']:.2f}%", flush=True)
json.dump(out, open("/tmp/claude-0/s/472480194831/scratchpad/shf/motion.json", "w"))
