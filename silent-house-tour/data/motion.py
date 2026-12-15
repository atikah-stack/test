#!/usr/bin/env python3
"""Analisis gerakan kamera per bingkai (270x480 kelabu).
Output work/motion.npz: t, dx, dy (px @1080 lebar), rot (deg), zoom (skala/bingkai, >1 = maju),
inl (inlier), diff (beza min 0-255), luma.
Guna: python3 data/motion.py SRC"""
import sys, subprocess, numpy as np, cv2, json
src = sys.argv[1]
W, H = 270, 480
pts = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'frame=pts_time',
                      '-of', 'csv=p=0', src], capture_output=True, text=True).stdout.split()
t = np.array([float(x.strip(',')) for x in pts if x.strip(',')])
p = subprocess.Popen(['ffmpeg', '-v', 'error', '-i', src, '-vf', f'scale={W}:{H},format=gray', '-f', 'rawvideo',
                      '-'], stdout=subprocess.PIPE)
prev = None; rows = []
lk = dict(winSize=(21, 21), maxLevel=3, criteria=(cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 20, 0.03))
while True:
    b = p.stdout.read(W * H)
    if len(b) < W * H: break
    g = np.frombuffer(b, np.uint8).reshape(H, W)
    if prev is None:
        rows.append((0, 0, 0, 1, 0, 0, g.mean())); prev = g; continue
    diff = np.abs(g.astype(np.int16) - prev).mean()
    p0 = cv2.goodFeaturesToTrack(prev, 300, 0.01, 8)
    dx = dy = rot = 0.0; sc = 1.0; inl = 0
    if p0 is not None and len(p0) >= 8:
        p1, st, _ = cv2.calcOpticalFlowPyrLK(prev, g, p0, None, **lk)
        ok = st.ravel() == 1
        if ok.sum() >= 8:
            M, mask = cv2.estimateAffinePartial2D(p0[ok], p1[ok], method=cv2.RANSAC, ransacReprojThreshold=1.5)
            if M is not None:
                sc = float(np.hypot(M[0, 0], M[1, 0])); rot = float(np.degrees(np.arctan2(M[1, 0], M[0, 0])))
                # anjakan pada pusat imej
                c = np.array([W / 2, H / 2]); cc = M[:, :2] @ c + M[:, 2]
                dx, dy = (cc - c) * (1080 / W); inl = int(mask.sum())
    rows.append((dx, dy, rot, sc, inl, diff, g.mean())); prev = g
a = np.array(rows)
n = min(len(a), len(t))
np.savez('work/motion.npz', t=t[:n], dx=a[:n, 0], dy=a[:n, 1], rot=a[:n, 2], zoom=a[:n, 3], inl=a[:n, 4],
         diff=a[:n, 5], luma=a[:n, 6])
print('bingkai', n, 'pts', len(t))
