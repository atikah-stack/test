"""Storytelling version timeline (ElevenLabs DakStone narration). 30 fps, 1422 frames (47.40 s).
VO is split at silences and pauses are inserted: +0.8 s comic pause after the pantun, +0.5 s drum-roll after 'berapa?',
+0.4 s beat before the price, +1.0 s celebration after 'ringgit!', 1.74 s tail. TL = VO time + segment offset."""
import numpy as np, os, json
FPS = 30; DUR = 47.4; NF = int(round(DUR * FPS))
MZ = "/tmp/claude-0/s/472480194831/scratchpad/engR3"            # corrected HLG->709 mezzanines from Revision 03 (reused)
VOSEG = [(0.0, 23.22, 0.0), (23.22, 36.445, 0.8), (36.445, 38.045, 1.3), (38.045, 40.685, 1.7), (40.685, 42.92, 2.7)]
def T(v):                                                       # VO time -> timeline time
    for a, b, o in VOSEG:
        if v < b: return round(v + o, 3)
    return round(v + VOSEG[-1][2], 3)
FPS_SRC = {"EB095D05": 25, "84DCBF4A": 25, "02CAB7C5": 25, "88972FAB_A": 25, "IMG_4173": 25}
HI_MASTER = {"IMG_4193", "IMG_4206", "IMG_4198", "IMG_4202"}
HI = HI_MASTER if os.environ.get("MASTER4K") == "1" else set()  # preview uses 1080p proxies
GAIN = {"EB095D05": 1.60, "84DCBF4A": 1.65, "02CAB7C5": 1.55, "88972FAB_A": None}
GAIN.update(json.load(open(f"{MZ}/gain3.json")))
def gain(c): return GAIN.get(c, 1.0)
def vib(c): return 0.12 if c in FPS_SRC and c != "IMG_4173" else 0.06
def toe(c): return 0.45 if c in ("EB095D05", "84DCBF4A", "02CAB7C5") else 0.34
def eo3(u): u = np.clip(u, 0, 1); return 1 - (1 - u) ** 3
def eio(u): u = np.clip(u, 0, 1); return np.where(u < .5, 4 * u ** 3, 1 - (-2 * u + 2) ** 3 / 2)
def q(t): return np.floor(t * FPS + 0.02) / FPS
L = lambda **k: k
C = dict(loc=4.0, area=q(8.36), liv=q(12.60), ceil=q(16.20), chand=q(17.50), pantun=q(19.05), kit=q(T(23.25)), cab=q(27.0), ctr=q(28.9),
         bed=q(30.3), bath=q(32.13), rain=q(33.55), ask=q(35.58), harga=q(37.745), reveal=q(T(38.06)), close=q(42.96))
LAYERS = [
 L(id="01", clip="88972FAB_A", t0=0.0, t1=C["loc"], s0=0.0, s1=4.76, curve=[1, 1], cad=1.2, ref=(1.12, 1080, 0), name="Hook – drone 88972FAB"),
 L(id="02", clip="EB095D05", t0=C["loc"], t1=C["area"], s0=1.0, s1=7.2, curve=[1.6, 1.35, 1.15], name="Lokasi – drone mendekati rumah"),
 L(id="03", clip="84DCBF4A", t0=C["area"], t1=C["liv"], s0=0.30, s1=4.5, curve=[1, 1], cad=1.2, name="Keluasan – eksterior hadapan (drone)"),
 L(id="04", clip="IMG_4165", t0=C["liv"], t1=C["ceil"], s0=0.30, s1=5.60, curve=[2.4, 1.3, 1.0, 1.0], pushin=0.05, name="Ruang tamu – reveal"),
 L(id="05", clip="IMG_4169", t0=C["ceil"], t1=C["chand"], s0=2.00, s1=3.30, curve=[1, 1], name="Siling kayu + chandelier"),
 L(id="06", clip="IMG_4164", t0=C["chand"], t1=C["pantun"], s0=0.10, s1=1.65, curve=[1, 1], push=(1.0, 1.06), name="Chandelier dekat (kilauan)"),
 L(id="07", clip="IMG_4163", t0=C["pantun"], t1=C["kit"], s0=0.10, s1=5.06, curve=[1, 1], push=(1.0, 1.05), name="Pantun + jeda lucu – langsir"),
 L(id="08", clip="IMG_4194", t0=C["kit"], t1=C["cab"], s0=1.60, s1=6.00, curve=[0.9, 2.2, 1.6], name="Reveal dapur"),
 L(id="09", clip="IMG_4193", t0=C["cab"], t1=C["ctr"], s0=0.80, s1=3.00, curve=[1, 1], push=(1.0, 1.04), name="Kabinet dapur penuh"),
 L(id="10", clip="IMG_4206", t0=C["ctr"], t1=C["bed"], s0=0.10, s1=1.60, curve=[1, 1], push=(1.0, 1.04), name="Kaunter sarapan"),
 L(id="11", clip="IMG_4221", t0=C["bed"], t1=C["bath"], s0=0.00, s1=4.00, curve=[2.4, 2.0], name="Bilik tidur"),
 L(id="12", clip="IMG_4198", t0=C["bath"], t1=C["rain"], s0=0.20, s1=2.60, curve=[1.8, 1.6], push=(1.0, 1.03), name="Bilik air – luas"),
 L(id="13", clip="IMG_4202", t0=C["rain"], t1=C["ask"], s0=0.40, s1=1.40, curve=[1, 1], push=(1.0, 1.06), name="Rain shower (slow-mo 0.5×)"),
 L(id="14", clip="EB095D05", t0=C["ask"], t1=C["harga"], s0=8.80, s1=11.4, curve=[1, 1], cad=1.2, name="Tanya harga – hadapan rumah"),
 L(id="15", clip="02CAB7C5", t0=C["harga"], t1=C["reveal"], s0=0.30, s1=2.80, curve=[1, 1], cad=1.2, name="Harga asas bermula… – top-down"),
 L(id="16", clip="88972FAB_A", t0=C["reveal"], t1=q(43.74), s0=0.0, s1=4.76, curve=[1, 1], cad=1.2, ref=(1.12, 1080, 0), name="Dedah harga – drone (bookend hook)"),
 L(id="P1", clip="IMG_4165", t0=C["close"], t1=DUR, s0=5.30, s1=9.40, curve=[1, 1], panel=(0, 480, 1080), focus=900, pan="L", tin=C["close"], tout=99, outdir="R", name="Penutup – ruang tamu"),
 L(id="P2", clip="IMG_4189", t0=q(43.10), t1=DUR, s0=1.0, s1=4.97, curve=[1, 1], panel=(480, 480, 1080), focus=1000, pan="R", tin=q(43.10), tout=99, outdir="L", name="Penutup – dapur"),
 L(id="P3", clip="IMG_4223", t0=q(43.23), t1=DUR, s0=2.0, s1=5.83, curve=[1, 1], panel=(960, 480, 1080), focus=900, pan="L", tin=q(43.23), tout=99, outdir="R", name="Penutup – bilik tidur"),
 L(id="P4", clip="IMG_4202", t0=q(43.36), t1=DUR, s0=1.2, s1=4.90, curve=[1, 1], panel=(1440, 480, 1080), focus=820, pan="R", tin=q(43.36), tout=99, outdir="L", name="Penutup – bilik air"),
]
def fix_cadence(l):
    if "cad" in l:
        n = int(round((l["t1"] - l["t0"]) * FPS)); span = l["cad"] * (n - 1) / FPS
        if l["s1"] >= l["s0"]: l["s1"] = l["s0"] + span
        else: l["s0"] = l["s1"] + span
def srcmap(l):
    fix_cadence(l)
    n = int(round((l["t1"] - l["t0"]) * FPS)); u = (np.arange(n) + 0.5) / n; k = np.array(l["curve"], float)
    seg = np.minimum((u * (len(k) - 1)).astype(int), len(k) - 2); f = (u * (len(k) - 1)) - seg
    v = k[seg] + (k[seg + 1] - k[seg]) * (1 - np.cos(np.pi * f)) / 2
    pos = np.concatenate([[0], np.cumsum(v)])[:-1] + v / 2; pos = pos / (np.sum(v))
    span = l["s1"] - l["s0"]; st = l["s0"] + span * (pos - pos[0]) / (pos[-1] - pos[0])
    return st, np.abs(np.gradient(st)) * FPS
if __name__ == "__main__":
    print({k: round(float(v), 3) for k, v in C.items()})
    for l in LAYERS:
        st, sp = srcmap(l); print(f'{l["id"]:3s} {l["clip"]:11s} TL {l["t0"]:6.3f}-{l["t1"]:6.3f} ({l["t1"]-l["t0"]:.2f}s) src {st[0]:5.2f}->{st[-1]:5.2f} speed {sp.min():.2f}-{sp.max():.2f}')
