"""Revision 03 timeline (music-driven). Output 30 fps, 1200 frames (40.00 s).
Music: reference audio, section 1 src 0.19-20.30 (TL 0.00-20.11), section 2 src 40.30-60.19 (TL 20.11-40.00).
TL <- src: TL = src - 0.19 (section 1), TL = src - 20.19 (section 2). All cut points are snapped to output frames (<= 1 frame early)."""
import numpy as np, os
FPS = 30; DUR = 40.0; NF = int(DUR * FPS)
def q(t): return np.floor(t * FPS + 0.02) / FPS                      # snap to the frame at/just before the musical event
FPS_SRC = {"EB095D05": 25, "84DCBF4A": 25, "02CAB7C5": 25, "88972FAB_A": 25, "IMG_4173": 25}
HI_MASTER = {"IMG_4195", "IMG_4193", "IMG_4187", "IMG_4206", "IMG_4198", "IMG_4202"}   # 4K sources used for crops / push-ins / collage
HI = HI_MASTER if os.environ.get("MASTER4K") == "1" else set()   # preview: 1080p proxies; 4K reserved for the final master
import json, os
GAIN = {"EB095D05": 1.60, "84DCBF4A": 1.65, "02CAB7C5": 1.55, "88972FAB_A": None,
        "IMG_4164": 1.00, "IMG_4167": 1.50, "IMG_4195": 1.40, "IMG_4163": 1.18, "IMG_4165": 1.05,
        "IMG_4169": 1.30, "IMG_4173": 1.18, "IMG_4193": 1.0, "IMG_4190": 1.0}
_gp = os.path.join(os.path.dirname(os.path.abspath(__file__)), "gain3.json")
if os.path.exists(_gp): GAIN.update(json.load(open(_gp)))          # calibrated against the approved Revision 02 brightness
def gain(c): return GAIN.get(c, 1.0)
def vib(c): return 0.12 if c in FPS_SRC and c != "IMG_4173" else 0.06   # correct HLG->709 conversion already restores BT.2020 saturation
def toe(c): return 0.45 if c in ("EB095D05", "84DCBF4A", "02CAB7C5") else 0.34
def ease3(u): u = np.clip(u, 0, 1); return u * u * (3 - 2 * u)
def eo3(u): u = np.clip(u, 0, 1); return 1 - (1 - u) ** 3
def eio(u): u = np.clip(u, 0, 1); return np.where(u < .5, 4 * u ** 3, 1 - (-2 * u + 2) ** 3 / 2)
L = lambda **k: k
T = dict(drop=q(7.115), col1=q(10.133), col1b=q(10.367), col1c=q(10.633), b16=q(15.633), b17=q(17.133), m1=q(18.133), m2=q(18.633),
         m3=q(19.133), m4=q(19.633), m5=q(19.875), chorus=q(20.133), k2=q(22.633), col2=q(24.133), col2b=q(24.633), exp0=q(25.633), exp1=q(26.133),
         bed=q(27.875), bed2=q(29.633), stop=q(30.467), back=q(31.375), ext=q(33.633), top=q(36.133), close=q(37.375))
LAYERS = [
 L(id="01", clip="88972FAB_A", t0=0.00, t1=4.00, s0=0.00, s1=4.76, curve=[1, 1], cad=1.2, ref=(1.12, 1080, 0), name="Hook – 88972FAB (src 4.24–9.00)"),
 L(id="02", clip="EB095D05", t0=4.00, t1=T["drop"], s0=2.50, s1=9.00, curve=[2.5, 2.25, 1.6], name="Pendekatan + lokasi dijejak"),
 L(id="03", clip="IMG_4165", t0=T["drop"], t1=11.10, s0=0.30, s1=5.60, curve=[2.4, 1.3, 1.0, 1.0], name="Reveal ruang tamu (band masuk) + harga"),
 L(id="C1a", clip="IMG_4164", t0=T["col1"], t1=12.32, s0=0.10, s1=1.49, curve=[1, 1], panel=(0, 640, 1080), focus=1080, pan="L", tin=T["col1"], tout=12.00, outdir="R", push=(1.0, 1.06), name="Kolaj 01 – candelier"),
 L(id="C1b", clip="IMG_4169", t0=T["col1b"], t1=12.39, s0=2.20, s1=4.22, curve=[1, 1], panel=(640, 640, 1080), focus=860, pan="R", tin=T["col1b"], tout=12.067, outdir="L", name="Kolaj 01 – siling kayu + candelier (4169)"),
 L(id="C1c", clip="IMG_4163", t0=T["col1c"], t1=12.46, s0=0.40, s1=2.60, curve=[1, 1], panel=(1280, 640, 1080), focus=520, pan="L", tin=T["col1c"], tout=12.133, outdir="R", name="Kolaj 01 – langsir"),
 L(id="05", clip="IMG_4165", t0=11.90, t1=T["b16"], s0=5.60, s1=9.40, curve=[1, 1], name="Ruang tamu – pan bersambung + KPS"),
 L(id="06", clip="IMG_4173", t0=T["b16"], t1=T["b17"], s0=0.20, s1=2.00, curve=[1, 1], cad=1.2, name="Bina tenaga – siling kayu berputar"),
 L(id="07", clip="IMG_4167", t0=T["b17"], t1=T["m1"], s0=0.40, s1=2.12, curve=[1, 1], name="Bina tenaga – siling (putaran sama arah)"),
 L(id="M1", clip="IMG_4164", t0=T["m1"], t1=T["m2"], s0=1.50, s1=1.98, curve=[1, 1], push=(1.06, 1.10), name="Montaj – candelier"),
 L(id="M2", clip="IMG_4195", t0=T["m2"], t1=T["m3"], s0=1.00, s1=1.60, curve=[1, 1], push=(1.80, 1.86), zc=(760, 560), name="Montaj – lampu loket (crop 4K)"),
 L(id="M3", clip="IMG_4193", t0=T["m3"], t1=T["m4"], s0=2.00, s1=2.60, curve=[1, 1], push=(1.50, 1.55), zc=(560, 980), name="Montaj – kabinet kaca (crop 4K)"),
 L(id="M4", clip="IMG_4190", t0=T["m4"], t1=T["m5"], s0=3.00, s1=3.28, curve=[1, 1], name="Montaj – kabinet L + tingkap"),
 L(id="M5", clip="IMG_4194", t0=T["m5"], t1=T["chorus"], s0=7.40, s1=7.72, curve=[1, 1], name="Montaj – kaunter sarapan LED"),
 L(id="09", clip="IMG_4194", t0=T["chorus"], t1=T["k2"], s0=1.60, s1=6.00, curve=[0.9, 2.2, 1.6], name="KORUS – reveal dapur penuh"),
 L(id="10", clip="IMG_4189", t0=T["k2"], t1=25.10, s0=5.00, s1=10.60, curve=[2.4, 2.4, 2.0], name="Dapur – jalan kering→basah"),
 L(id="C2a", clip="IMG_4187", t0=T["col2"], t1=T["exp1"], s0=0.10, s1=1.20, curve=[1, 1], panel=(0, 960, 1080), focus=860, pan="T", tin=T["col2"], tout=T["exp0"], outdir="U", push=(1.0, 1.05), name="Kolaj 02 – lampu loket (slow-mo)"),
 L(id="C2b", clip="IMG_4206", t0=T["col2b"], t1=T["bed"], s0=0.10, s1=2.10, curve=[1, 1], panel=(960, 960, 1080), focus=1000, pan="B", tin=T["col2b"], tout=99, outdir="D", expand=(T["exp0"], T["exp1"]), push=(1.0, 1.04), name="Kolaj 02 – kaunter sarapan → kembang skrin penuh"),
 L(id="11", clip="IMG_4221", t0=T["bed"], t1=T["bed2"], s0=0.00, s1=4.00, curve=[2.4, 2.0], name="Bilik tidur 1 – masuk pintu"),
 L(id="12", clip="IMG_4223", t0=T["bed2"], t1=T["stop"], s0=0.50, s1=2.30, curve=[1, 1], name="Bilik tidur 2 – pan"),
 L(id="13", clip="IMG_4202", t0=T["stop"], t1=T["back"], s0=0.50, s1=0.95, curve=[1, 1], push=(1.0, 1.06), name="Band berhenti – rain shower (slow-mo 0.5×)"),
 L(id="14", clip="IMG_4198", t0=T["back"], t1=T["ext"], s0=0.20, s1=3.60, curve=[1.8, 1.3], push=(1.0, 1.04), name="Band masuk semula – bilik air luas"),
 L(id="15", clip="84DCBF4A", t0=T["ext"], t1=T["top"], s0=0.50, s1=3.50, curve=[1, 1], cad=1.2, name="Eksterior hadapan + kad ringkasan"),
 L(id="16", clip="02CAB7C5", t0=T["top"], t1=T["close"], s0=0.30, s1=3.26, curve=[1, 1], cad=2.4, name="Drone top-down"),
 L(id="17", clip="88972FAB_A", t0=T["close"], t1=40.00, s0=3.20, s1=0.04, curve=[1, 1], cad=1.2, ref=(1.12, 1080, 0), name="Penutup – 88972FAB terbalik → loop"),
]
def fix_cadence(l):
    """drone / 25 fps clips: make the source step exactly cad x (1.2x -> 1 source frame per output frame, 2.4x -> 2), so no judder."""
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
    for l in LAYERS:
        st, sp = srcmap(l); print(f'{l["id"]:4s} {l["clip"]:11s} TL {l["t0"]:6.3f}-{l["t1"]:6.3f} ({l["t1"]-l["t0"]:.2f}s) src {st[0]:5.2f}->{st[-1]:5.2f} speed {sp.min():.2f}-{sp.max():.2f} avg {abs(l["s1"]-l["s0"])/(l["t1"]-l["t0"]):.2f}')
