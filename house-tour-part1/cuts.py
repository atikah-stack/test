#!/usr/bin/env python3
"""Cut list for House Tour Part 1 (source seconds of assets/src/original.mov).
Boundaries come from the word timings, then snap to the quietest 10 ms within +-0.2 s
so no word is clipped. Writes cuts.json (used by build.py and prep.sh)."""
import json, math, subprocess, sys
import numpy as np

KEEP = [  # (start, end, note)
    (0.00, 21.55, "cold-open hujan, 2,928 kps, nampak biasa tapi lengkap, lengkap dengan pagar"),
    (22.55, 37.85, "pagar konkrit, celeng keliling, 4 bilik + solat + mini office"),
    (41.60, 63.00, "saya difahamkan ... bilik kucing, dua pintu, porch 20x20"),
    (63.02, 66.55, "kita house tour dulu dekat bahagian bilik kucing ni"),
    (69.72, 88.15, "kekemasan lantai pebble wash, masuk bilik kucing, stor"),
    (91.35, 106.86, "wash area, laundry, tandas, shower head", "fix_out"),   # source cuts at 106.90
    (114.45, 131.95, "pengudaraan, jaring, courtyard"),
    (132.25, 159.45, "jom kita house tour rumah dia pula, lagu mana; ni kita nak tour rumah ni pula; pintu utama, hujan, Assalamualaikum, mini office"),
    # ^ kept whole: the original take already cuts at 134.70 and 137.90, so any edit point here flashes a frame
    (161.20, 165.30, "boleh view ke courtyard, tempat kucing"),
    (168.12, 174.20, "customize, lengkap belaka", "fix_in"),   # source cuts at 168.07
    (176.90, 184.40, "dining, family area"),
    (186.40, 224.40, "pintu utama, ruang tamu, prayer room, tumpang sembahyang, duduk kumpul, 10-12 orang, tempat wuduk"),
    # ^ kept whole: the source cuts at 207.76, so an edit at 208.2 left a 0.3 s sliver before a jump
    (235.35, 287.00, "bilik air tetamu, kelengkapan pakej, rumusan, Part 2, bye"),
]

def rms_profile(wav):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", wav, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"],
                         capture_output=True, check=True).stdout
    y = np.frombuffer(raw, np.float32)
    hop = 160
    n = len(y) // hop
    return np.sqrt((y[: n * hop].reshape(n, hop) ** 2).mean(1)), 0.01

def snap(t, r, dt, lo=0.0, hi=None):
    a, b = int(max(lo, t - 0.2) / dt), int(min(hi or 1e9, t + 0.2) / dt)
    if b <= a:
        return t
    return round((a + int(np.argmin(r[a:b]))) * dt, 3)

if __name__ == "__main__":
    r, dt = rms_profile(sys.argv[1])
    dur = len(r) * dt
    out = []
    for s, e, note, *fix in KEEP:
        s2 = s if (s == 0 or "fix_in" in fix) else snap(s, r, dt)
        e2 = e if "fix_out" in fix else min(snap(e, r, dt), dur - 0.05)
        out.append({"src_in": s2, "src_out": e2, "note": note})
    t = 0
    for c in out:   # prep.sh encodes each passage to whole 25 fps frames (rounded up)
        c["film_in"] = round(t, 3); t += math.ceil(round((c["src_out"] - c["src_in"]) * 25, 3)) / 25
    json.dump(out, open("cuts.json", "w"), indent=1)
    print("segments", len(out), "film", round(t, 2))
