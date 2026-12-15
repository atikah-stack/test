import subprocess, numpy as np, sys
src, a, b, out = sys.argv[1], float(sys.argv[2]), float(sys.argv[3]), sys.argv[4]
w, h = 108, 192
p = subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",src,"-vf",f"scale={w}:{h},format=gray","-f","rawvideo","-"],capture_output=True).stdout
F = np.frombuffer(p, np.uint8).reshape(-1, h, w).astype(np.float32)
win = np.outer(np.hanning(h), np.hanning(w))
res = []
for i in range(1, len(F)):
    A = np.fft.fft2((F[i-1]-F[i-1].mean())*win); B = np.fft.fft2((F[i]-F[i].mean())*win)
    R = A*np.conj(B); R /= np.abs(R)+1e-9; c = np.fft.ifft2(R).real
    y, x = np.unravel_index(np.argmax(c), c.shape)
    if y > h//2: y -= h
    if x > w//2: x -= w
    d = float(np.hypot(x, y)) * 10   # in full-res px (1080/108)
    diff = float(np.abs(F[i]-F[i-1]).mean())
    res.append((a + i/25, d, diff))
np.save(out, np.array(res))
