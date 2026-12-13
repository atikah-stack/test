"""Master edit plan. Every preview is an excerpt of this same timeline (so the EDL == what the previews show)."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng")
from build import seg_dur, build_track, FPS
from src import PTS, R_of_E
from rooms import ROOMS

HOLD_V = 1.2          # 1.2x real = exactly 30 original frames per output second (no duplicates, no interpolation)
RAMP = 0.45           # seconds of output time per ease ramp

def gradeR(R):
    """0 = exterior grade, 1 = interior grade (smooth crossfades at doorways)"""
    def ss(a, b, x):
        x = min(1, max(0, (x - a) / (b - a))); return x * x * (3 - 2 * x)
    w = ss(46.0, 50.0, R)                       # porch -> cat room
    w -= 0.5 * ss(96.0, 99.0, R) * (1 - ss(116.5, 119.0, R))   # covered veranda: half-way
    return max(0.0, min(1.0, w))

def travel(D, vin, vout, vmax=None, lo=2.0, hi=6.0, target=1.8):
    if vmax is None: vmax = max(lo, min(hi, D / target))
    La = RAMP * (vin + vmax) / 2; Ld = RAMP * (vmax + vout) / 2
    while La + Ld > D * 0.9 and vmax > max(vin, vout) + 0.05:
        vmax -= 0.1; La = RAMP * (vin + vmax) / 2; Ld = RAMP * (vmax + vout) / 2
    if La + Ld > D:  # too short for a ramp: constant blend
        return [(D, vin, vout)]
    return [(La, vin, vmax), (D - La - Ld, vmax, vmax), (Ld, vmax, vout)]

# ---------------- presenter section ----------------
# V1 minor correction (Dec 2026): the first cut used to be at 3.54 s, which clipped the last syllable "-ri" of "sendiri"
# (pitch/formant check: /i/ vowel 3.55-3.78 s, falling intonation). It now ends at 3.785 s, at the dip before the "aa" that
# leads straight into "layout" (no pause there, so nothing is removed: the cut only switches the punch-in framing).
KEEP = [(0.00, 3.785), (3.785, 7.37), (7.56, 19.24), (19.40, 20.68), (22.84, 27.80), (27.96, 30.66)]
SHIFT = 0.26   # everything after the first sentence now plays 0.26 s later than in the approved V1 (absolute timings + 0.26)
REMOVED = [(3.785, 3.785, "(tiada lagi: dahulu 3.54-3.80 dipotong dan memotong '-ri' dalam 'sendiri')"), (7.37, 7.56, "“Okey”"), (19.24, 19.40, "jeda dipendekkan"),
           (20.68, 22.84, "“Okey, dan dikatakan dan …” (frasa tergantung + jeda)"), (27.80, 27.96, "jeda dipendekkan")]
PZ = [1.0, 1.07, 1.0, 1.0, 1.035, 1.08]       # alternate framing on every jump cut (punch-in)
PC = (0.55, 0.56)

def presenter_section():
    segs = []; dial = []; t = 0.0
    for k, (a, b) in enumerate(KEEP):
        dial.append((t, a, b))
        segs.append(dict(R0=a, pieces=[(b - a, 1.0, 1.0)], grade=0.0, zoom=[(0, (PZ[k],) + PC)], blur=False, tag=f"A-roll {k+1}", kind="presenter"))
        t += b - a
    return segs, dial, t

def out_of_src(src_t):
    """dialogue source time -> output time"""
    t = 0.0
    for (a, b) in KEEP:
        if a <= src_t <= b: return t + src_t - a
        t += b - a
    raise ValueError(src_t)

def insert_broll(segs, t0, t1, R0, v=HOLD_V, tag="B-roll"):
    """replace video between output t0..t1 by B-roll starting at R0 (audio untouched)"""
    track, _ = build_track(segs); out = []; done = False
    for (a, b, s) in track:
        if b <= t0 or a >= t1:
            if a >= t1 and not done:
                out.append(dict(R0=R0, pieces=[((t1 - t0) * v, v, v)], grade=1.0, zoom=[], blur=False, tag=tag, kind="broll")); done = True
            out.append(s); continue
        assert s["kind"] == "presenter"
        if a < t0: out.append(dict(s, pieces=[(t0 - a, 1.0, 1.0)]))
        if not done:
            out.append(dict(R0=R0, pieces=[((t1 - t0) * v, v, v)], grade=1.0, zoom=[], blur=False, tag=tag, kind="broll")); done = True
        if b > t1: out.append(dict(s, R0=s["R0"] + (t1 - a), pieces=[(b - t1, 1.0, 1.0)]))
    return out

# ---------------- tour ----------------
HERO = {1: (35.0, 3.0), 2: (54.8, 3.0), 3: (61.2, 2.4), 4: (68.5, 2.4), 5: (78.9, 2.6), 6: (90.7, 2.6), 7: (121.0, 3.0),
        8: (134.6, 2.8), 9: (151.9, 2.4), 10: (170.0, 2.6), 11: (178.2, 2.6), 12: (187.2, 2.6), 13: (201.5, 2.4), 14: (213.0, 2.6),
        15: (225.3, 3.0), 16: (235.6, 2.8), 17: (244.6, 2.4), 18: (250.1, 2.2), 19: (266.2, 3.0), 20: (288.4, 3.2), 21: (361.6, 3.6)}
LABEL_Y = {1: 1350}
CUTS = {(314.0, 344.0): "match-cut bingkai pintu (buang dinding kosong bilik kecil + laluan berulang)"}

# V1 minor adjustment (Dec 2026): the Wardrobe alcove (source R 271.2-277.9) is only passed through on the way to Bilik Air 1.
# At 6x its label was readable for ~1.1 s; the travel now settles at 3x while the camera is inside the wardrobe, then eases
# up to the normal cruise and down into the Bilik Air 1 reveal (all ramps smoothstep-eased, no hard speed change).
SLOW_PASS = {20: dict(R0=271.2, R1=278.2, v=3.0, ramp_up=0.6)}

def travel_slow_pass(Rs, Re, vin, vout, sp, hi=6.0):
    v = sp["v"]
    L1 = RAMP * (vin + v) / 2                     # 1.2x -> 3x
    assert Rs + L1 <= sp["R0"], "must already be at the slow speed when the wardrobe starts"
    L2 = sp["R1"] - (Rs + L1)                     # constant 3x through the wardrobe
    L3 = sp["ramp_up"] * (v + hi) / 2             # 3x -> cruise, a little longer than a normal ramp for a softer pick-up
    L5 = RAMP * (hi + vout) / 2                   # cruise -> hold speed into the reveal (unchanged)
    L4 = Re - sp["R1"] - L3 - L5
    assert L4 > 0
    return [(L1, vin, v), (L2, v, v), (L3, v, hi), (L4, hi, hi), (L5, hi, vout)]

def tour(t_start):
    segs = []; labels = []; R = 30.66
    # transition: presenter turns at 1.0x, then ramp up to porch
    segs.append(dict(R0=R, pieces=[(0.5, 1.0, 1.0)], gradeR=gradeR, tag="Pusing ke porch (1.0x)", kind="trans", blur=True)); R += 0.5
    for no, name, dim, e0, e1, conf in ROOMS:
        Rh, Lh = HERO[no]
        # travel (may contain a cut)
        cut = [c for c in CUTS if R <= c[0] < Rh]
        if cut:
            (ca, cb) = cut[0]
            segs.append(dict(R0=R, pieces=travel(ca - R, HOLD_V if no > 1 else 1.0, 3.2, hi=4.0), gradeR=gradeR, tag=f"Laluan → cut", kind="travel"))
            segs.append(dict(R0=cb, pieces=travel(Rh - cb, 3.2, HOLD_V, hi=3.0, lo=1.5, target=6.0), gradeR=gradeR, tag=f"Laluan → {name}", kind="travel", cut_in=CUTS[cut[0]]))
        else:
            vin = 1.0 if no == 1 else HOLD_V
            hi = 3.5 if no == 1 else (7.0 if Rh - R > 20 else 6.0)
            pieces = travel_slow_pass(R, Rh, vin, HOLD_V, SLOW_PASS[no], hi=hi) if no in SLOW_PASS else travel(Rh - R, vin, HOLD_V, hi=hi)
            segs.append(dict(R0=R, pieces=pieces, gradeR=gradeR, tag=f"Laluan → {name}", kind="travel"))
        segs.append(dict(R0=Rh, pieces=[(Lh, HOLD_V, HOLD_V)], gradeR=gradeR, tag=f"REVEAL {no}. {name}", kind="hold", room=no, blur=False))
        R = Rh + Lh
    return segs

def ending(variant="B"):
    if variant == "A":   # stay in the Mini Office, settle to 1.0x with a slow push-in; summary + price; fade
        return [dict(R0=HERO[21][0] + HERO[21][1], pieces=[(0.6, HOLD_V, 1.0), (5.4, 1.0, 1.0)], gradeR=gradeR,
                     zoom=[(0, (1.0, .5, .45)), (6.4, (1.07, .5, .45))], tag="Penutup A: Mini Office + ringkasan + harga", kind="end", fade_out=0.9, blur=False, dim=[(0, 1.0), (0.9, 1.0), (2.2, 0.62)])]
    else:                # bookend: back to the exterior (house facade, presenter walking in)
        return [dict(R0=31.6, pieces=[(6.0, 1.0, 1.0)], grade=0.0, zoom=[(0, (1.0, .5, .42)), (6.0, (1.08, .5, .42))],
                     tag="Penutup B: kembali ke luar rumah (bookend, crossfade 0.7 s)", kind="end", xfade=0.7, fade_out=0.9, blur=False, dim=[(0, 1.0), (0.9, 1.0), (2.2, 0.62)])]

def full(variant="B"):
    segs, dial, tp = presenter_section()
    segs = insert_broll(segs, out_of_src(16.40), out_of_src(18.22) - 0.02, 361.6, tag="B-roll Mini Office")
    segs = insert_broll(segs, out_of_src(18.22) - 0.02, out_of_src(23.67), 134.3, tag="B-roll Ruang Solat")
    tsegs = tour(tp)
    segs = segs + tsegs + ending(variant)
    return segs, dial, tp

if __name__ == "__main__":
    segs, dial, tp = full("B")
    track, dur = build_track(segs)
    for a, b, s in track:
        print(f"{a:7.2f}-{b:7.2f} ({b-a:5.2f}s) R0={s['R0']:7.2f} {s['tag']}  " + " ".join(f"[{L:.2f}R {v0:.1f}->{v1:.1f}]" for L, v0, v1 in s["pieces"]))
    print("TOTAL", dur, "presenter", tp)
