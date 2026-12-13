"""V2 master edit plan (Smooth Speed Ramp - Fast Movement, Slow Reveal). Every preview is an excerpt of this one timeline."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2")
from build import seg_dur, build_track, gradeE, seg_end

RAMP = 0.5            # output seconds per ease (acceleration / deceleration)

ROOMS = [  # (no, name on label, dimension, E in, E out) -- approved names/sizes, timestamps re-verified on the new master
    (1, "PORCH", "20’ × 20’", 23.0, 29.5), (2, "RUANG TAMU", "17’ × 16’", 40.0, 48.5), (3, "RUANG SOLAT", "14’ × 8’", 55.0, 60.5),
    (4, "BILIK AIR 3", "8’ × 5’", 62.0, 70.5), (5, "RUANG KELUARGA", "12’ × 14’", 76.5, 82.5), (6, "RUANG MAKAN", "12’ × 21’", 83.0, 89.5),
    (7, "DAPUR KERING", "12’ × 14’", 90.0, 95.5), (8, "DAPUR BASAH", "9’ × 8’", 96.0, 99.6), (9, "RUANG DOBI", "5’ × 8’", 100.0, 103.5),
    (10, "PANTRY", "7’ × 7’", 108.0, 114.5), (11, "BILIK TIDUR 3", "14’ × 12’", 124.0, 131.0), (12, "BILIK TIDUR 2", "14’ × 12’", 135.5, 145.5),
    (13, "BILIK AIR 2", "7’ × 5’", 146.0, 150.5), (14, "BILIK TIDUR UTAMA", "16’ × 15’", 163.5, 169.5), (15, "WALK-IN CLOSET", "12’ × 8’", 170.0, 175.5),
    (16, "BILIK AIR 1", "12’ × 7’", 176.0, 199.5), (17, "MINI OFFICE", "10’ × 10’", 213.0, 219.5), (18, "BILIK TIDUR 4", "12’ × 11’", 237.5, 244.5),
    (19, "TANDAS 4", "5’ × 5’", 245.0, 259.5), (20, "COURTYARD", "12’ × 5’", 263.5, 272.6)]

# reveal (slow) section per room: E start, output length (s), speed
HERO = {1: (24.6, 2.6, 0.8), 2: (41.8, 3.0, 0.75), 3: (55.6, 2.6, 0.8), 4: (66.8, 2.4, 0.8), 5: (78.8, 2.6, 0.8),
        6: (84.4, 2.8, 0.75), 7: (91.4, 2.6, 0.8), 8: (96.2, 2.4, 0.85), 9: (100.9, 2.2, 1.0), 10: (110.2, 2.4, 0.9),
        11: (126.0, 2.6, 0.8), 12: (140.8, 2.6, 0.8), 13: (147.6, 2.4, 0.85), 14: (164.9, 2.8, 0.75), 15: (170.6, 2.4, 0.85),
        16: (182.0, 3.0, 0.7), 17: (215.6, 3.0, 1.0), 18: (238.8, 5.0, 0.6), 19: (253.6, 2.4, 0.85), 20: (265.8, None, 0.8)}
# travel speed cap: 3-5x normally, up to 6x on long / repeated passages
VMAX = {1: 2.0, 2: 4.0, 3: 4.5, 4: 4.5, 5: 5.0, 6: 3.0, 7: 3.5, 8: 3.0, 9: 2.5, 10: 4.0, 11: 6.0, 12: 5.0, 13: 3.0, 14: 6.0,
        15: 3.0, 16: 4.5, 17: 6.0, 18: 6.0, 19: 5.0, 20: 4.5}

def travel(D, vin, vout, vmax):
    """smooth accelerate -> cruise -> decelerate covering D source seconds"""
    La = RAMP * (vin + vmax) / 2; Ld = RAMP * (vmax + vout) / 2
    while La + Ld > D * 0.92 and vmax > max(vin, vout) + 0.05:
        vmax -= 0.05; La = RAMP * (vin + vmax) / 2; Ld = RAMP * (vmax + vout) / 2
    if La + Ld > D: return [(D, vin, vout)]
    return [(La, vin, vmax), (D - La - Ld, vmax, vmax), (Ld, vmax, vout)]

# ---------------- final refinement: motion-aware cruise ----------------
# Fast pans inside a cruise are slowed so that on-screen motion never exceeds MCAP px per output frame
# (measured with optical flow on the whole master, motion_src.npy). Long straight walks keep their speed.
ADAPT = True
MCAP = 55.0      # px / output frame (~ the busiest 4-5x passages of the approved preview)
AMAX = 9.0       # max speed change per output second (x/s), same feel as the 0.5 s ramps
_MAG = None
def _mag():
    global _MAG
    if _MAG is None:
        import numpy as np
        _MAG = np.load("/tmp/claude-0/s/472480194831/scratchpad/motion_src.npy")
    return _MAG

def travel_adaptive(E0, D, vin, vout, vmax):
    import numpy as np
    from src import idx_of_E
    base = travel(D, vin, vout, vmax)
    dE = 1 / 60.0; n = max(2, int(round(D / dE))); dE = D / n
    Es = E0 + np.arange(n + 1) * dE
    # base profile v(E) from the standard accelerate/cruise/decelerate pieces (speed is smoothstep in time; sample it)
    from build import seg_pos, seg_dur
    seg = dict(E0=E0, pieces=base); T = seg_dur(seg)
    tt = np.linspace(0, T, 4000); ee = []; vv = []
    for t in tt:
        e, v = seg_pos(seg, t); ee.append(e); vv.append(v)
    vb = np.interp(Es, ee, vv)
    m = _mag(); mi = np.array([m[idx_of_E(e)] for e in Es])
    k = 19; mi = np.convolve(np.pad(mi, k // 2, mode="edge"), np.ones(k) / k, mode="valid")   # ~0.3 s source window
    va = MCAP / (2.0 * np.maximum(mi, 1e-3))
    v = np.minimum(vb, np.maximum(va, min(vb.min(), 1.0)))
    v[0], v[-1] = vin, vout
    for i in range(1, n + 1):          # acceleration limit (dv/dE <= a / v)
        v[i] = min(v[i], v[i - 1] + AMAX * dE / max(v[i - 1], 0.3))
    for i in range(n - 1, -1, -1):     # deceleration limit
        v[i] = min(v[i], v[i + 1] + AMAX * dE / max(v[i + 1], 0.3))
    # pieces of ~6 source frames
    step = 6; pieces = []
    for i in range(0, n, step):
        j = min(n, i + step); pieces.append((Es[j] - Es[i], float(v[i]), float(v[j])))
    if abs(sum(p[0] for p in pieces) - D) > 1e-6: raise SystemExit("adaptive length mismatch")
    return pieces

# ---------------- presenter (dialogue 1.0x) ----------------
KEEP = [(0.00, 15.70), (16.24, 22.12)]
REMOVED = [(15.70, 16.24, "filler “Haa” sebelum “4 bilik air” + jeda")]
PZ = [1.0, 1.06]               # alternate framing hides the jump cut
PC = (0.5, 0.56)
TEASER = (239.35, 1.4, 0.7)    # optional cold open: Bilik Kucing (E start, output s, speed)

def presenter_section(teaser=False):
    segs = []; dial = []; t = 0.0
    if teaser:
        e0, L, v = TEASER
        segs.append(dict(E0=e0, pieces=[(L * v, v, v)], grade=1.0, zoom=[(0, (1.04, .5, .5)), (L, (1.0, .5, .5))], blur=False, tag="Teaser bilik kucing", kind="teaser"))
        t += L
    for k, (a, b) in enumerate(KEEP):
        dial.append((t, a, b))
        segs.append(dict(E0=a, pieces=[(b - a, 1.0, 1.0)], grade=0.0, zoom=[(0, (PZ[k],) + PC)], blur=False, tag=f"Presenter {k+1}", kind="presenter"))
        t += b - a
    return segs, dial, t

def out_of_src(src_t, teaser=False):
    t = TEASER[1] if teaser else 0.0
    for (a, b) in KEEP:
        if a <= src_t <= b: return t + src_t - a
        t += b - a
    if src_t > KEEP[-1][1]: return t
    raise ValueError(src_t)

# ---------------- drone B-roll over the presenter (presenter audio continues) ----------------
DRONE = "/tmp/claude-0/s/472480194831/scratchpad/drive_drone/copy_61E62782-3227-4298-8829-8249C0AEF32C.mov"
DRONE_LEN = 7.967          # whole clip, 1.0x, 1080x1920 as delivered (16:9 shot on blurred 9:16 fill) - no stretch / crop / zoom
BROLL_SRC0 = 7.73          # enters on "Sebab | rumah belakang saya ni" ...
BROLL_DISSOLVE = 0.30      # subtle dissolve in; clean cut out on the sentence boundary at the existing edit (src 15.70 -> 16.24)
def broll_window(teaser=False):
    t0 = out_of_src(BROLL_SRC0, teaser)
    return t0, t0 + DRONE_LEN

# ---------------- outro (supplied video, used as delivered: 1080x1920, 24 fps, 100 frames, silent audio) ----------------
OUTRO = "/tmp/claude-0/s/472480194831/scratchpad/outro/outro.mov"
OUTRO_FRAMES, OUTRO_FPS = 100, 24
OUTRO_LEN = OUTRO_FRAMES / OUTRO_FPS     # 4.1667 s -> 125 output frames, each shows the source frame due at that time (no blending, no resize)
OUTRO_XF = 0.7                          # courtyard -> outro dissolve (courtyard keeps playing underneath)
END_DIM = 0.82                          # closing overlay darkening 18 % (was 30 %)

# ---------------- tour ----------------
def tour(ending="A"):
    segs = []; E = KEEP[-1][1]; vprev = 1.0
    for no, name, dim, e0, e1 in ROOMS:
        Eh, Lh, vh = HERO[no]
        segs.append(dict(E0=E, pieces=(travel_adaptive(E, Eh - E, vprev, vh, VMAX[no]) if ADAPT else travel(Eh - E, vprev, vh, VMAX[no])), gradeE=gradeE, tag=f"Laluan → {name}", kind="travel"))
        if no == 20: break
        segs.append(dict(E0=Eh, pieces=[(Lh * vh, vh, vh)], gradeE=gradeE, tag=f"REVEAL {no}. {name}", kind="hold", room=no, blur=False))
        E = Eh + Lh * vh; vprev = vh
    segs += end_segs(ending)
    return segs

def end_segs(ending):
    Eh, _, vh = HERO[20]
    if ending == "A":   # Courtyard: presenter waves -> label -> house info + price (no wordmark) -> smooth dissolve into the supplied outro
        return [dict(E0=Eh, pieces=[(6.4, vh, vh)], gradeE=gradeE, tag="REVEAL 20. COURTYARD + Penutup A (lambaian)", kind="hold", room=20, blur=False,
                     zoom=[(0, (1.0, .5, .5)), (8.0 + OUTRO_XF, (1.05, .5, .45))], dim=[(0, 1.0), (3.0, 1.0), (4.0, END_DIM)], ending="A"),
                dict(E0=0.0, pieces=[(OUTRO_LEN, 1.0, 1.0)], kind="outro", xfade=OUTRO_XF, tag="Outro Mahligai Idaman (video asal)")]
    else:               # Courtyard label -> crossfade back to the exterior facade (bookend)
        return [dict(E0=Eh, pieces=[(3.2, vh, vh)], gradeE=gradeE, tag="REVEAL 20. COURTYARD", kind="hold", room=20, blur=False),
                dict(E0=22.3, pieces=[(4.6, 0.75, 0.75)], grade=0.0, zoom=[(0, (1.0, .5, .42)), (6.1, (1.06, .5, .42))], xfade=0.7,
                     dim=[(0, 1.0), (0.9, 1.0), (2.0, 0.72)], fade_out=0.9, blur=False, tag="Penutup B: kembali ke eksterior", kind="end", ending="B")]

def full(ending="A", teaser=False):
    segs, dial, tp = presenter_section(teaser)
    return segs + tour(ending), dial, tp

if __name__ == "__main__":
    for end in ("A", "B"):
        segs, dial, tp = full(end)
        track, dur = build_track(segs)
        if end == "A":
            for a, b, s in track:
                print(f"{a:7.2f}-{b:7.2f} ({b-a:5.2f}s) E0={s['E0']:7.2f}->{seg_end(s):7.2f} {s['tag']}  " + " ".join(f"[{L:.2f}E {v0:.2f}->{v1:.2f}]" for L, v0, v1 in s["pieces"]))
        print("ENDING", end, "TOTAL", round(dur, 2), "presenter", round(tp, 2))
