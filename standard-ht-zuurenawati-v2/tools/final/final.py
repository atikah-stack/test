"""FINAL render (approved): Ending A Courtyard + supplied outro, hook A, subtitle S3, drone B-roll, M2 + minimal SFX (Version A) / dialogue only (Version B)."""
import sys; sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/eng2")
import os, json, subprocess, numpy as np
import events; events.HOOK_LAYOUT = "A"
from events import all_events, cards
from build import FPS, seg_pos
import audio as AU, sfx as FX
from plan import OUTRO_XF
S = "/tmp/claude-0/s/472480194831/scratchpad"; FD = S + "/final"; os.makedirs(FD, exist_ok=True)
STYLE = "s3"; END = "A"

def timeline():
    segs, dial, tp, track, dur, ev = all_events(END, False, STYLE)
    return segs, dial, tp, track, dur, ev

def chunk(i, n):
    from preview import render_range
    _, _, _, _, dur, _ = timeline()
    K = int(round(dur * FPS)); a = (K * i // n) / FPS; b = (K * (i + 1) // n) / FPS
    render_range(a, b, f"part{i}", style=STYLE, ending=END, mix=None, broll=True, crf="10", preset="fast", outdir=FD)

def sfx_track(track, dur, ev):
    """Version A only. Pops on spec icons, one reveal shimmer when the counter lands, whooshes on five main ramps only."""
    buf = np.zeros((int(dur * AU.SR), 2), np.float32); cues = []
    for e in ev:
        if e["type"] == "spec":
            for it in e["items"]: cues.append(("pop", round(e["t0"] + it.get("d", 0) + 0.02, 3), it["label"]))
        if e["type"] == "counter": cues.append(("reveal", round(e["t0"] + e["cdelay"] + e["cdur"] - 0.04, 3), "2,928 KPS"))
    MAIN = ("RUANG TAMU", "BILIK TIDUR UTAMA", "MINI OFFICE", "BILIK TIDUR 4", "COURTYARD")
    for a, b, s in track:
        if s.get("kind") == "travel" and s["tag"].split("→ ")[-1] in MAIN:
            vm = max(v for _, v0, v1 in s["pieces"] for v in (v0, v1)); t = a
            while t < b and seg_pos(s, t - a)[1] < 0.85 * vm: t += 1 / FPS
            cues.append(("whoosh", round(t, 3), s["tag"]))
    W = FX.whoosh(); P = FX.pop(); R = FX.shimmer()
    for kind, t, what in cues:
        if kind == "pop": FX.place(buf, P, t, 0.10)
        if kind == "reveal": FX.place(buf, R, t, 0.075)
        if kind == "whoosh": FX.place(buf, W, t - 0.42 * len(W) / AU.SR, 0.32)   # swell peaks as the ramp reaches cruise speed
    return buf, cues

def audio():
    segs, dial, tp, track, dur, ev = timeline()
    d = AU.dialogue(dial, dur); tt = [a for a, b, s in track if s.get("kind") == "travel"][0]
    t_out = [a for a, b, s in track if s.get("kind") == "outro"][0]
    # music: -22 dB under dialogue, -9 dB on the tour; one long, even fade across the (silent) outro, finished at the last frame
    keys = [(0, -22), (tt - 0.3, -22), (tt + 0.4, -9), (t_out - 0.2, -9), (dur - 0.12, -46), (dur, -70)]
    m, start = AU.music("M2", dur, tt, keys)
    fx, cues = sfx_track(track, dur, ev)
    ja = AU.master(FD + "/mix_A_M2_SFX.wav", d, m + fx, dur, tp=-2.2)   # AAC adds ~0.2-0.4 dB of inter-sample overs -> delivered TP stays <= -1.5
    jb = AU.master(FD + "/mix_B_dialog.wav", d, None, dur, tp=-2.2)
    json.dump(dict(dur=dur, tour=tt, outro=t_out, music=AU.INFO["M2"], keys=keys, cues=cues, A=ja, B=jb), open(FD + "/audio.json", "w"), indent=1)
    print("audio done", dur, AU.INFO["M2"], len(cues), "cues")

if __name__ == "__main__":
    if sys.argv[1] == "chunk": chunk(int(sys.argv[2]), int(sys.argv[3]))
    if sys.argv[1] == "audio": audio()
