# Surih titik secara setempat (phase correlation patch), ke depan & ke belakang dari bingkai rujukan.
# python3 data/ltrack.py SRC T0 NFRAMES REF_INDEX OUT.json x1,y1 x2,y2 ...   (koordinat @1080x1920)
import numpy as np, subprocess, json, sys
src, t0, n, ri, out = sys.argv[1], float(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), sys.argv[5]
pts = [tuple(map(float, a.split(','))) for a in sys.argv[6:]]
W, H, S = 540, 960, 2.0
raw = subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-i',src,'-frames:v',str(n),'-vf',f'scale={W}:{H}','-f','rawvideo','-pix_fmt','gray','-'],capture_output=True).stdout
fr = np.frombuffer(raw, np.uint8).reshape(-1, H, W).astype(np.float32)
P = 96; win = np.outer(np.hanning(P), np.hanning(P))
def patch(f, x, y):
    x0 = int(round(x - P/2)); y0 = int(round(y - P/2))
    x0 = min(max(x0, 0), W - P); y0 = min(max(y0, 0), H - P)
    return f[y0:y0+P, x0:x0+P]
def sh(a, b):
    A = np.fft.fft2((a-a.mean())*win); B = np.fft.fft2((b-b.mean())*win)
    R = A*np.conj(B); R /= np.abs(R)+1e-9; r = np.real(np.fft.ifft2(R))
    y, x = np.unravel_index(np.argmax(r), r.shape)
    def sp(c,m,p): d=(m-2*c+p); return 0 if d==0 else 0.5*(m-p)/d
    dy = sp(r[y,x], r[(y-1)%P,x], r[(y+1)%P,x]); dx = sp(r[y,x], r[y,(x-1)%P], r[y,(x+1)%P])
    y += dy; x += dx
    if y > P/2: y -= P
    if x > P/2: x -= P
    return x, y, r.max()
res = []
for (X, Y) in pts:
    tr = [None]*len(fr); tr[ri] = (X/S, Y/S)
    for rng in (range(ri+1, len(fr)), range(ri-1, -1, -1)):
        for i in rng:
            j = i-1 if rng.step == 1 else i+1
            x, y = tr[j]
            dx, dy, _ = sh(patch(fr[i], x, y), patch(fr[j], x, y))
            tr[i] = (x+dx, y+dy)
    res.append([[round(a*S,1), round(b*S,1)] for a, b in tr])
json.dump(res, open(out, 'w'))
for k, r in enumerate(res): print(k, r[0], r[ri], r[-1])
