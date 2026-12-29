"""Revision 02 timeline. Times in seconds; output 30 fps; 1320 frames (44.00 s)."""
import numpy as np, json
FPS = 30; DUR = 44.0; NF = int(DUR * FPS)
FPS_SRC = {"EB095D05": 25, "84DCBF4A": 25, "02CAB7C5": 25, "88972FAB_A": 25}
GAIN = {"EB095D05": 1.60, "84DCBF4A": 1.65, "02CAB7C5": 1.55, "88972FAB_A": None,  # 88972FAB arrives pre-graded (Revision 01 'A')
        "IMG_4164": 1.00, "IMG_4167": 1.50, "IMG_4195": 1.40, "IMG_4163": 1.18, "IMG_4165": 1.05}
def gain(c): return GAIN.get(c, 1.0)
def toe(c): return 0.45 if c in FPS_SRC else 0.34
def ease3(u): u = np.clip(u, 0, 1); return u * u * (3 - 2 * u)
def eo3(u): u = np.clip(u, 0, 1); return 1 - (1 - u) ** 3
def eio(u): u = np.clip(u, 0, 1); return np.where(u < .5, 4 * u ** 3, 1 - (-2 * u + 2) ** 3 / 2)
# layer: clip, t0, t1, s0, s1 (source seconds; for 88972FAB_A source = frame index/25 inside the graded plate), curve = relative speed knots
L = lambda **k: k
LAYERS = [
 L(id="01", clip="88972FAB_A", t0=0.00, t1=4.00, s0=0.00, s1=4.76, curve=[1, 1], ref=(1.12, 1080, 0), name="Hook – 88972FAB (src 4.24–9.00)"),
 L(id="02", clip="EB095D05", t0=4.00, t1=7.00, s0=2.50, s1=9.00, curve=[2.5, 2.25, 1.6], name="Pendekatan + lokasi"),
 L(id="03", clip="IMG_4165", t0=7.00, t1=10.82, s0=0.30, s1=5.60, curve=[2.4, 1.3, 1.0], name="Ruang tamu A (reveal + harga)"),
 L(id="C1a", clip="IMG_4164", t0=10.00, t1=12.95, s0=0.10, s1=1.87, curve=[1, 1], panel=(0, 640, 1080), focus=1080, pan="L", tin=10.00, tout=12.55, outdir="R", push=(1.0, 1.06), name="Kolaj 01 – candelier (0.6× slow-mo)"),
 L(id="C1b", clip="IMG_4167", t0=10.22, t1=12.95, s0=0.40, s1=5.10, curve=[1, 1], panel=(640, 640, 1080), focus=800, pan="R", push=(1.15, 1.25), tin=10.22, tout=12.61, outdir="L", name="Kolaj 01 – siling berputar"),
 L(id="C1c", clip="IMG_4163", t0=10.44, t1=12.95, s0=0.40, s1=4.30, curve=[1, 1], panel=(1280, 640, 1080), focus=520, pan="L", tin=10.44, tout=12.67, outdir="R", name="Kolaj 01 – langsir"),
 L(id="05", clip="IMG_4165", t0=12.55, t1=15.40, s0=5.60, s1=9.45, curve=[1, 1], name="Ruang tamu B (sambungan pan + KPS)"),
 L(id="06", clip="IMG_4195", t0=15.40, t1=17.60, s0=0.10, s1=3.90, curve=[2.0, 1.5], name="Dapur – reveal pulau"),
 L(id="07", clip="IMG_4189", t0=17.60, t1=21.50, s0=3.60, s1=10.80, curve=[1.6, 2.5, 1.7], name="Dapur – jalan kering→basah"),
 L(id="C2a", clip="IMG_4187", t0=21.00, t1=23.95, s0=0.10, s1=1.81, curve=[1, 1], panel=(0, 960, 1080), focus=860, pan="T", tin=21.00, tout=23.40, outdir="U", push=(1.0, 1.05), name="Kolaj 02 – lampu loket (0.58× slow-mo)"),
 L(id="C2b", clip="IMG_4206", t0=21.12, t1=23.95, s0=0.10, s1=2.10, curve=[1, 1], panel=(960, 960, 1080), focus=1000, pan="B", tin=21.12, tout=23.40, outdir="D", push=(1.0, 1.04), name="Kolaj 02 – unit sarapan LED (0.71× slow-mo)"),
 L(id="09", clip="IMG_4194", t0=23.40, t1=26.40, s0=2.00, s1=7.40, curve=[2.0, 1.6], name="Dapur – reveal penuh (split-open)"),
 L(id="10", clip="IMG_4221", t0=26.40, t1=28.60, s0=0.00, s1=4.40, curve=[2.4, 1.6], name="Bilik tidur 1 – masuk pintu"),
 L(id="11", clip="IMG_4223", t0=28.60, t1=30.80, s0=0.50, s1=4.70, curve=[1, 1], name="Bilik tidur 2 – pan"),
 L(id="12", clip="IMG_4198", t0=30.80, t1=33.00, s0=0.20, s1=4.20, curve=[1, 1], name="Bilik air – push-in"),
 L(id="13", clip="IMG_4202", t0=33.00, t1=34.30, s0=0.50, s1=1.80, curve=[1, 1], push=(1.0, 1.05), name="Bilik air – rain shower"),
 L(id="14", clip="IMG_4210", t0=34.30, t1=35.40, s0=0.00, s1=1.06, curve=[1, 1], push=(1.0, 1.04), name="Bilik air – herringbone"),
 L(id="15", clip="84DCBF4A", t0=35.40, t1=38.20, s0=0.50, s1=4.70, curve=[1, 1], name="Eksterior hadapan (kad ringkasan)"),
 L(id="16", clip="02CAB7C5", t0=38.20, t1=41.00, s0=0.30, s1=4.10, curve=[1, 1], name="Drone top-down"),
 L(id="17", clip="88972FAB_A", t0=41.00, t1=44.00, s0=4.76, s1=0.04, curve=[1, 1], ref=(1.12, 1080, 0), name="Penutup – 88972FAB terbalik → loop"),
]
def srcmap(l):
    """per output frame of the layer: source time, using a smooth (cosine-interpolated) velocity curve scaled to hit s0->s1 exactly."""
    n = int(round((l["t1"] - l["t0"]) * FPS)); u = (np.arange(n) + 0.5) / n; k = np.array(l["curve"], float)
    x = np.linspace(0, 1, len(k)); seg = np.minimum((u * (len(k) - 1)).astype(int), len(k) - 2); f = (u * (len(k) - 1)) - seg
    v = k[seg] + (k[seg + 1] - k[seg]) * (1 - np.cos(np.pi * f)) / 2
    pos = np.concatenate([[0], np.cumsum(v)])[:-1] + v / 2; pos = pos / (np.sum(v)) 
    span = l["s1"] - l["s0"]; st = l["s0"] + span * (pos - pos[0]) / (pos[-1] - pos[0])
    speed = np.abs(np.gradient(st)) * FPS
    return st, speed
if __name__ == "__main__":
    for l in LAYERS:
        st, sp = srcmap(l); print(f'{l["id"]:4s} {l["clip"]:11s} TL {l["t0"]:5.2f}-{l["t1"]:5.2f} src {st[0]:5.2f}->{st[-1]:5.2f} speed {sp.min():.2f}-{sp.max():.2f} avg {abs(l["s1"]-l["s0"])/(l["t1"]-l["t0"]):.2f}')
