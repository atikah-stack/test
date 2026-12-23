import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/engY")
from core import *
from plan import *
from PIL import Image
ts = [float(x) for x in sys.argv[2].split(",")]; out = sys.argv[1]; sc = 0.25
src = Master(); rows = []
for m in ts:
    i = int(np.searchsorted(PTS, m)); f = src.get(i).astype(np.float32)
    gr, gb, ex = wb_gain(m)
    a = grade(f.copy(), wb=False); b = grade(f.copy(), gr, gb, True, ex)
    rows.append((f, a, b, gr, gb))
w, h = int(W * sc), int(H * sc)
im = Image.new("RGB", (w * len(ts), h * 3))
for j, (f, a, b, gr, gb) in enumerate(rows):
    for r, x in enumerate((f, a, b)):
        im.paste(Image.fromarray(np.clip(x, 0, 255).astype(np.uint8)).resize((w, h), Image.LANCZOS), (w * j, h * r))
    print(ts[j], "gain R", round(gr, 3), "B", round(gb, 3))
im.save(out, quality=88)
