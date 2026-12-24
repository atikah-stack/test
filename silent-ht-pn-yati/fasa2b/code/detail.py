import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2b")
from view import *
names = sys.argv[1].split(","); ts = [float(x) for x in sys.argv[2].split(",")]; box = [int(v) for v in sys.argv[3].split(",")]; out = sys.argv[4]
Ps = [pickle.load(open(f"{OUT}/{n}_patches.pkl", "rb")) for n in names]
src = Master(); cols = []
x0, y0, x1, y1 = box; sc = 420 / (x1 - x0)
for t in ts:
    i = idx_of(t); f = src.get(i).copy(); g = f.astype(np.float32)
    for P in Ps: g = apply(g, P, i)
    a = cv2.resize(f[y0:y1, x0:x1], None, fx=sc, fy=sc); b = cv2.resize(np.clip(g, 0, 255).astype(np.uint8)[y0:y1, x0:x1], None, fx=sc, fy=sc)
    cv2.putText(a, f"{t:.2f}", (6, 22), 0, 0.7, (255, 255, 0), 2)
    cols.append(np.vstack([a, b]))
cv2.imwrite(out, cv2.cvtColor(np.hstack(cols), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 90])
