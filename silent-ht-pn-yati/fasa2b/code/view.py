import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2b")
from clean import *
import pickle
def apply(f, P, i):
    if i not in P: return f
    y0, x0, comp, a = P[i]; f = f.astype(np.float32).copy(); h, w = a.shape; al = a[..., None].astype(np.float32) / 255
    f[y0:y0 + h, x0:x0 + w] = f[y0:y0 + h, x0:x0 + w] * (1 - al) + comp * al
    return f
if __name__ == "__main__":
    names = sys.argv[1].split(","); ts = [float(x) for x in sys.argv[2].split(",")]; out = sys.argv[3]
    Ps = [pickle.load(open(f"{OUT}/{n}_patches.pkl", "rb")) for n in names]
    src = Master(); cols = []
    for t in sorted(ts):
        i = idx_of(t); f = src.get(i).copy(); g = f.astype(np.float32)
        for P in Ps: g = apply(g, P, i)
        a = cv2.resize(f, (360, 640), interpolation=cv2.INTER_AREA); b = cv2.resize(np.clip(g, 0, 255).astype(np.uint8), (360, 640), interpolation=cv2.INTER_AREA)
        cv2.putText(a, f"{t:.2f} SEBELUM", (6, 22), 0, 0.6, (255, 255, 0), 2); cv2.putText(b, "SELEPAS", (6, 22), 0, 0.6, (255, 255, 0), 2)
        cols.append(np.vstack([a, b]))
    cv2.imwrite(out, cv2.cvtColor(np.hstack(cols), cv2.COLOR_RGB2BGR), [cv2.IMWRITE_JPEG_QUALITY, 88])
