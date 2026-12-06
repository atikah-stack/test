"""Part 2 v2 — 'Premium lifestyle' re-edit (client brief, Dec 2026).

Builds on build.py (first clean-up: repeats, slips, long pauses). Run `python3 build_part2.py`:
it runs build.py first, then writes parts/part2v2.html, compositions/p2*.html and PART2-EDL.md.

Times below marked E are on build.py's edit timeline (the 4:50.9 edit; Part 2 there starts at
139.11). New cuts are snapped to the quietest 10 ms in the edited voice, so no word is clipped.
"""
import json, runpy, wave
import numpy as np

B = runpy.run_path("build.py", run_name="build")
segs, SPLIT, TOTAL, SRC, VOICE = B["segs"], B["SPLIT"], B["TOTAL"], B["SRC"], B["VOICE"]
write_scene, SHADOW = B["write_scene"], B["SHADOW"]
W, Y = "#FFFFFF", "#FFD43B"
HOOK = 3.0                      # seconds of hook before the owner speaks
BR2 = "assets/broll2/"

# ---------------------------------------------------------------- extra dialogue cuts (E times)
CUTS2 = [
    (139.11, 139.80, "“So,” before “next kita pergi ke coffee bar”"),
    (146.88, 147.24, "“So,”"),
    (151.86, 160.08, "“So, mungkin semua boleh duduk kat atas lah, tak perlu duduk kat bawah.” + “So,”"),
    (164.16, 166.10, "“So, dia suka island. So,” (repeats the line before)"),
    (169.84, 170.62, "“So,”"),
    (173.62, 175.50, "second “Alhamdulillah.” + “So,”"),
    (178.92, 179.35, "“So,”"),
    (184.00, 185.66, "“Ini custom made” (said twice)"),
    (195.02, 196.58, "“Sampai kat sini lah.”"),
    (200.69, 201.72, "“Ada apa” (filler)"),
    (203.68, 204.13, "“So,”"),
    (205.64, 210.18, "“Tak perlu tambah apa-apa lagi lah. Apa-apa simpan boleh simpan dalam store.” (storage)"),
    (214.69, 218.52, "“So, nanti akan siapkan pantry.” ('belum siap lagi' already said)"),
    (225.45, 233.13, "ironing area: “Ada sediakan satu tempat untuk gosok baju… Masih tak siap. So,”"),
    (236.66, 236.93, "“So,”"),
    (238.38, 243.78, "“Okay. So, okay. So, ni bilik saya. So,” (repeat)"),
    (253.52, 256.04, "“Okay. So, ni ruang.”"),
    (262.30, 262.66, "“So,”"),
    (264.90, 265.14, "“So,”"),
    (268.35, 269.00, "“apa?” (filler)"),
    (273.12, 277.13, "“So, setakat inilah untuk house tour hari ni. So,”"),
    (284.42, 284.81, "“Okay.”"),
    (289.45, TOTAL, "silence after “Bye.”"),
]

with wave.open("assets/audio/edit-voice.wav") as wf:
    sr = wf.getframerate()
    ev = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32)
hop = sr // 100
env = np.sqrt((ev[: len(ev) // hop * hop].reshape(-1, hop) ** 2).mean(1))


def snap(t, lo, hi):
    """Quietest 10 ms in [t+lo, t+hi]. Cut starts may only move later (into the cut), cut ends only earlier."""
    i0, i1 = max(int((t + lo) * 100), 0), min(int((t + hi) * 100), len(env) - 1)
    return (i0 + int(np.argmin(env[i0:i1]))) / 100 if i1 > i0 else t


cuts = sorted((snap(a, -0.02, 0.12) if a > SPLIT + 0.01 else a, snap(b, -0.12, 0.02) if b < TOTAL - 0.01 else b, why)
              for a, b, why in CUTS2)
keepE, t = [], SPLIT
for a, b, _ in cuts:
    if a - t > 0.05:
        keepE.append((t, a))
    t = max(t, b)
if TOTAL - t > 0.05:
    keepE.append((t, TOTAL))


def e2src(a, b):
    """Split an edit-time interval into source intervals (it may span several build.py segments)."""
    out = []
    for s, e, o in segs:
        x, y = max(a, o), min(b, o + e - s)
        if y - x > 0.01:
            out.append((s + x - o, s + y - o))
    return out


NSEG = []            # (src start, src end, new start, E start)
n = HOOK
for a, b in keepE:
    for s, e in e2src(a, b):
        NSEG.append((round(s, 3), round(e, 3), round(n, 3), a + (n - n)))
        n += e - s
PT = round(n + 0.5, 2)   # half a second of picture after "Bye."


def e2n(t):
    """Edit time → Part 2 v2 time (a time inside a cut snaps to the next kept moment)."""
    acc = HOOK
    for a, b in keepE:
        if t < a:
            return round(acc, 3)
        if t < b:
            return round(acc + t - a, 3)
        acc += b - a
    return round(acc, 3)


# ---------------------------------------------------------------- overlays (anchored to E times)
GR = json.dumps({"preset": "warm-daylight", "intensity": 0.25})
HOOK_SHOTS = [  # (start, duration, file, media start) — hook only
    (0.0, 1.0, "IMG_3576.mov", 1.4),
    (1.0, 1.0, "IMG_3793.mov", 2.0),
    (2.0, 1.0, "karaoke-ilustrasi.png", 0.0),
]
BROLL = [  # (E anchor, duration, file, media start, note)
    (142.86, 2.0, "IMG_3577.mov", 0.3, "coffee bar — kaunter kopi"),
    (144.90, 2.3, "IMG_3576.mov", 0.4, "coffee bar — kerusi & kaunter"),
    (149.40, 2.4, "IMG_3574.mov", 0.3, "coffee bar — 'kami letak kat sini tiga, kat sana tiga'"),
    (164.52, 3.2, "IMG_3790.MOV", 1.0, "island — 'dia suka island… lama dah memang mimpi'"),
    (179.35, 2.4, "IMG_3787.MOV", 0.5, "dapur — 'minta interior designer untuk buat kabinet'"),
    (185.70, 2.2, "IMG_3848.mov", 0.6, "dapur — kabinet kaca berlampu, 'Sri Dekor'"),
    (188.60, 2.5, "IMG_3794.mov", 0.0, "dapur — 'buat custom made kabinet ni semualah'"),
    (191.25, 3.2, "IMG_3571.MOV", 2.0, "bar & island — 'termasuk bar, island dengan kabinet'"),
    (197.87, 2.6, "IMG_3628.mov", 0.1, "laundry — ruang laundry"),
    (201.72, 2.0, "IMG_3633.mov", 1.0, "laundry — mesin basuh & dryer"),
    (218.53, 6.9, "karaoke-ilustrasi.png", 0.0, "karaoke — ILUSTRASI CADANGAN"),
    (243.78, 2.6, "IMG_3626.mov", 0.5, "bilik — 'kenapa saya pilih tema warna coklat'"),
    (248.13, 2.4, "IMG_3625.mov", 0.8, "bilik — 'style muji sikit'"),
    (256.04, 2.2, "IMG_3621.mov", 0.3, "bilik — 'saya suka keluasan bilik'"),
    (258.29, 2.0, "IMG_3623.mov", 0.6, "bilik — almari & meja solek"),
    (262.66, 2.3, "IMG_3661.MOV", 1.0, "bilik tidur lain — '6 bilik tidur'"),
    (270.03, 2.6, "IMG_3665.MOV", 1.0, "bilik air — 'yang lain tu satu bilik satu bilik air'"),
]
LABELS = [  # (E anchor or None for a fixed new time, new-time offset, title, sub)
    (None, 3.15, "COFFEE BAR", ""),
    (160.08, 0.0, "DREAM KITCHEN ISLAND", ""),
    (179.35, 0.0, "CUSTOM-MADE KITCHEN", "oleh Sri Dekor"),
    (196.58, 0.0, "LAUNDRY AREA", ""),
    (210.18, 0.0, "PANTRY AREA", "dalam proses"),
    (218.53, 0.1, "PRIVATE KARAOKE ROOM", ""),
    (236.93, 0.0, "MUJI-INSPIRED BEDROOM", ""),
]
SPEC_AT = 260.31           # "Rumah ni ada 6 bilik…"
KEYS = {"coffee", "bar", "bar,", "island", "island.", "island,", "kabinet", "kabinet.", "custom", "made", "sri", "dekor",
        "laundry", "washing", "machine", "dryer", "pantry", "pantry.", "karaoke.", "karaoke", "coklat", "muji", "6",
        "mahligai", "idaman", "idaman.", "alhamdulillah."}
FIX = {"berak-berak": "berborak", "deko": "Dekor", "malika": "Mahligai", "so,": "", "okay.": ""}
PHRASE = {"estetik menyebab.": "aesthetic punya vibe.", "Kita masuk bar,": "Termasuk bar,"}

rows, js = [], []
for i, (s, e, o, _) in enumerate(NSEG):
    d = round(e - s, 3)
    z = 1.0 if i % 2 == 0 else 1.06
    rows.append(f'      <video id="p{i:03d}" class="shot clip" src="{SRC}" muted playsinline data-start="{o}" data-duration="{d}" '
                f'data-media-start="{s}" data-track-index="{i % 2}" style="z-index:{1 + i % 2};transform-origin:50% 40%;transform:scale({z})"></video>')
    fi = "0.03"
    rows.append(f'      <audio id="a{i:03d}" class="clip" src="{VOICE}" data-start="{o}" data-duration="{d}" data-media-start="{s}" '
                f'data-volume="0.7" data-fade-in="{fi}" data-fade-out="0.03" data-track-index="{10 + i % 2}"></audio>')

shots = [(st, d, f, ms, "hook") for st, d, f, ms in HOOK_SHOTS] + \
        [(e2n(a), d, f, ms, note) for a, d, f, ms, note in BROLL]
shots.sort()
for (a1, d1, *_), (a2, _, f2, _, n2) in zip(shots, shots[1:]):
    assert a1 + d1 <= a2 + 0.02, f"overlap before {n2} ({a1}+{d1} > {a2})"
for k, (st, d, f, ms, note) in enumerate(shots):
    sid = f"b{k:02d}"
    if f.endswith(".png"):
        rows.append(f'      <!-- {note} -->\n      <img id="{sid}" class="shot clip" src="{BR2}{f}" alt="Ilustrasi cadangan bilik karaoke" '
                    f'data-start="{st}" data-duration="{d}" data-track-index="3" style="z-index:20" />')
        js.append(f'      tl.fromTo("#{sid}", {{ scale: 1.0, y: 0 }}, {{ scale: 1.08, y: -20, duration: {d}, ease: "none" }}, {st});')
    else:
        rows.append(f'      <!-- {note} -->\n      <video id="{sid}" class="shot clip" src="{BR2}{f}" muted playsinline data-start="{st}" '
                    f'data-duration="{d}" data-media-start="{ms}" data-track-index="3" data-color-grading=\'{GR}\' style="z-index:20"></video>')
        js.append(f'      tl.fromTo("#{sid}", {{ scale: 1.0 }}, {{ scale: 1.05, duration: {d}, ease: "none" }}, {st});')

# ilustrasi tag: every second the karaoke picture is on screen
ill = [(st, d) for st, d, f, *_ in shots if f.endswith(".png")]

# ---------------------------------------------------------------- graphics scenes
scenes = []   # (id, start, duration)


def host(cid, s, d, z, kind="graphics"):
    rows.append(f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{round(s, 2)}" '
                f'data-duration="{round(d, 2)}" data-track-index="{5 + len(scenes) % 3}" data-track-kind="{kind}" data-width="1080" '
                f'data-height="1920" style="z-index:{z}"></div>')
    scenes.append((cid, s, d))


# hook
hl = [("SIAP ADA", "w", 66), ("COFFEE BAR &", "y", 84), ("BILIK KARAOKE", "y", 84), ("DALAM RUMAH!", "w", 66)]
write_scene("p2hook", HOOK, f"""
    /* safe zone: below the top 15%, clear of the right-hand buttons; leaves the lower half of the shot visible */
    #p2h {{ position:absolute; left:0; right:0; top:250px; padding:70px 162px 80px 60px; display:flex; flex-direction:column; align-items:center;
      gap:0; text-align:center; background:radial-gradient(ellipse 64% 50% at 46% 50%, rgba(0,0,0,.46) 0%, rgba(0,0,0,.22) 50%, rgba(0,0,0,0) 80%); }}
    .hl {{ font-weight:900; text-transform:uppercase; white-space:nowrap; line-height:1.04; text-shadow:{SHADOW}; }}""",
            f'    <div id="p2h" class="clip" data-start="0" data-duration="{HOOK}" data-track-index="0">\n' +
            "\n".join(f'      <div id="p2h-{k}" class="hl" style="color:{W if c == "w" else Y};font-size:{z}px">{t}</div>' for k, (t, c, z) in enumerate(hl)) +
            "\n    </div>",
            "\n".join(f'    tl.fromTo("#p2h-{k}", {{ opacity:0, y:26, scale:0.9 }}, {{ opacity:1, y:0, scale:1, duration:0.42, ease:"back.out(1.7)" }}, {0.05 + 0.12 * k});'
                      for k in range(len(hl))) + f'\n    tl.to("#p2h", {{ opacity:0, duration:0.25, ease:"sine.in" }}, {HOOK - 0.28});')
host("p2hook", 0.0, HOOK, 60)

# room labels (same design as Part 1: pill with a yellow bar, top of the safe zone)
for k, (a, off, title, sub) in enumerate(LABELS):
    s = (e2n(a) if a is not None else 0.0) + off
    d = 2.8
    cid = f"p2lbl{k}"
    size = 58 if len(title) <= 15 else 48
    subhtml = f'<div id="{cid}-s" class="ls">{sub}</div>' if sub else ""
    write_scene(cid, d, f"""
    #{cid}-w {{ position:absolute; left:60px; right:162px; top:320px; display:flex; justify-content:center; }}
    #{cid}-p {{ display:flex; align-items:center; gap:22px; padding:20px 40px 20px 30px; border-radius:60px; background:rgba(12,12,12,.66);
      box-shadow:0 10px 30px rgba(0,0,0,.25); }}
    #{cid}-bar {{ width:12px; height:56px; border-radius:6px; background:{Y}; }}
    #{cid}-t {{ color:#FFFFFF; font-weight:800; font-size:{size}px; letter-spacing:0.04em; white-space:nowrap; line-height:1.05; }}
    .ls {{ color:{Y}; font-weight:600; font-size:30px; letter-spacing:0.02em; white-space:nowrap; margin-top:2px; }}""",
                f'    <div id="{cid}-w" class="clip" data-start="0" data-duration="{d}" data-track-index="0"><div id="{cid}-p">'
                f'<div id="{cid}-bar"></div><div><div id="{cid}-t">{title}</div>{subhtml}</div></div></div>',
                f'    tl.fromTo("#{cid}-p", {{ opacity:0, x:-40 }}, {{ opacity:1, x:0, duration:0.45, ease:"power3.out" }}, 0);\n'
                f'    tl.to("#{cid}-p", {{ opacity:0, duration:0.3, ease:"sine.in" }}, {d - 0.35});')
    host(cid, s, d, 62)

# 6 bilik spec card with two minimal line icons
s = e2n(SPEC_AT)
d = round(e2n(264.90) - s + 0.4, 2)
BED = '<svg viewBox="0 0 48 48" width="64" height="64" fill="none" stroke="#FFD43B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 36V12M5 28h38v8M43 28v-6a5 5 0 0 0-5-5H22v11"/><circle cx="13" cy="22" r="4"/></svg>'
BATH = '<svg viewBox="0 0 48 48" width="64" height="64" fill="none" stroke="#FFD43B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 24h40v4a10 10 0 0 1-10 10H14A10 10 0 0 1 4 28z"/><path d="M10 24V11a4 4 0 0 1 8 0M14 38l-2 5M34 38l2 5"/></svg>'
write_scene("p2spec", d, f"""
    #sp {{ position:absolute; left:60px; right:162px; top:470px; display:flex; flex-direction:column; align-items:center; gap:18px;
      padding:34px 30px; border-radius:30px; background:rgba(12,12,12,.62); }}
    .row {{ display:flex; align-items:center; gap:22px; }}
    .st {{ color:#FFFFFF; font-weight:800; font-size:64px; text-transform:uppercase; white-space:nowrap; text-shadow:{SHADOW}; }}
    .st b {{ color:{Y}; }}""",
            f'    <div id="sp" class="clip" data-start="0" data-duration="{d}" data-track-index="0">\n'
            f'      <div id="sp1" class="row">{BED}<div class="st"><b>6</b> BILIK TIDUR</div></div>\n'
            f'      <div id="sp2" class="row">{BATH}<div class="st"><b>6</b> BILIK AIR</div></div>\n    </div>',
            '    tl.fromTo("#sp", { opacity:0, scale:0.94 }, { opacity:1, scale:1, duration:0.4, ease:"back.out(1.6)" }, 0);\n'
            '    tl.fromTo("#sp1", { opacity:0, y:18 }, { opacity:1, y:0, duration:0.35, ease:"power2.out" }, 0.1);\n'
            f'    tl.fromTo("#sp2", {{ opacity:0, y:18 }}, {{ opacity:1, y:0, duration:0.35, ease:"power2.out" }}, {round(e2n(262.86) - s, 2)});\n'
            f'    tl.to("#sp", {{ opacity:0, duration:0.3, ease:"sine.in" }}, {d - 0.35});')
host("p2spec", s, d, 64)

# "Ilustrasi Cadangan" tag
for k, (st, d) in enumerate(ill):
    cid = f"p2ill{k}"
    write_scene(cid, d, """
    #t { position:absolute; left:60px; right:162px; top:1160px; display:flex; justify-content:center; }
    #tp { padding:10px 22px; border-radius:30px; background:rgba(12,12,12,.7); color:#FFFFFF; font-weight:600; font-size:30px;
      letter-spacing:0.03em; white-space:nowrap; border:1.5px solid rgba(255,212,59,.8); }""".replace("#t ", f"#{cid}-t ").replace("#tp", f"#{cid}-tp"),
                f'    <div id="{cid}-t" class="clip" data-start="0" data-duration="{d}" data-track-index="0"><div id="{cid}-tp">Ilustrasi Cadangan</div></div>',
                f'    tl.fromTo("#{cid}-tp", {{ opacity:0 }}, {{ opacity:1, duration:0.25 }}, 0);')
    host(cid, st, d, 66)

# ---------------------------------------------------------------- subtitles (sentence case, white + yellow keywords)
words = json.load(open("assets/audio/transcript-edit.json"))["words"]
kept = []
for w_ in words:
    mid = (w_["start"] + w_["end"]) / 2
    if not (SPLIT <= mid < TOTAL) or not any(a <= mid < b for a, b in keepE):
        continue
    t = w_["text"].strip()
    t = FIX.get(t.lower(), t)
    if t:
        kept.append((e2n(w_["start"]), e2n(w_["end"]), t))
# subtitles: one sentence at a time; a long sentence is split into even pieces, preferring a comma
sents, cur = [], []
for w_ in kept:
    if cur and w_[0] - cur[-1][1] > 0.5:
        sents.append(cur); cur = []
    cur.append(w_)
    if w_[2][-1:] in ".?!":
        sents.append(cur); cur = []
if cur:
    sents.append(cur)
MAXC = 46
groups = []
for sn in sents:
    total = sum(len(x[2]) + 1 for x in sn)
    parts = max(1, -(-total // MAXC))
    while sn:
        if parts == 1:
            groups.append(sn); break
        target = total / parts
        acc, best, best_score = 0, 1, 1e9
        for i, x in enumerate(sn[:-1]):
            acc += len(x[2]) + 1
            score = abs(acc - target) - (12 if x[2][-1:] == "," else 0)
            if acc <= MAXC + 4 and score < best_score:
                best, best_score = i + 1, score
        groups.append(sn[:best]); sn = sn[best:]
        total = sum(len(x[2]) + 1 for x in sn); parts -= 1
PROPER = {"Mahligai", "Idaman", "Idaman.", "Sri", "Dekor", "Alhamdulillah", "TV"}
srows, sjs, captxt = [], [], []
for k, g in enumerate(groups):
    s, e = g[0][0], g[-1][1]
    nxt = groups[k + 1][0][0] if k + 1 < len(groups) else PT
    e = min(nxt, e + 0.6)
    toks = []
    prev = groups[k - 1][-1][2] if k else "."
    for _, _, t in g:                                      # sentence case: capital only after . ? ! (or a name)
        if prev[-1:] in ".?!":
            t = t[:1].upper() + t[1:]
        elif t.strip(",.?!") not in PROPER:
            t = t[:1].lower() + t[1:]
        toks.append(t); prev = t
    plain = " ".join(toks)
    for a_, b_ in PHRASE.items():
        plain = plain.replace(a_, b_)
    toks = plain.split(" ")
    html = " ".join(f'<span class="k">{t}</span>' if t.lower().strip(",.?!") in KEYS else t for t in toks)
    srows.append(f'    <div id="c{k:03d}" class="cap clip" data-start="{round(s, 2)}" data-duration="{round(max(0.4, e - s), 2)}" '
                 f'data-track-index="0"><div class="ln">{html}</div></div>')
    sjs.append(f'    tl.fromTo("#c{k:03d} .ln", {{ opacity:0, y:14, scale:0.97 }}, {{ opacity:1, y:0, scale:1, duration:0.2, ease:"back.out(1.6)" }}, {round(s, 2)});')
    captxt.append((s, plain))
write_scene("p2subs", PT, f"""
    /* bottom of the text sits at 1430 px — above the 20% band the apps cover */
    .cap {{ position:absolute; left:60px; right:162px; top:1250px; height:180px; display:flex; align-items:flex-end; justify-content:center; }}
    .ln {{ max-width:858px; text-align:center; color:#FFFFFF; font-weight:600; font-size:44px; line-height:1.24; padding:14px 34px;
      border-radius:40px; background:radial-gradient(ellipse 70% 80% at 50% 50%, rgba(0,0,0,.5) 0%, rgba(0,0,0,.28) 55%, rgba(0,0,0,0) 100%);
      text-shadow:0 2px 3px rgba(0,0,0,.95), 0 0 14px rgba(0,0,0,.7); -webkit-text-stroke:1.2px rgba(0,0,0,.5); }}
    .k {{ color:{Y}; }}""", "\n".join(srows), "\n".join(sjs))
host("p2subs", 0.0, PT, 80, "captions")

# ---------------------------------------------------------------- sound
SFX = [(0.05, "impact-bass-1.mp3", 2.0, 0.22), (2.95, "whoosh-short.mp3", 0.6, 0.12)]
SFX += [(round(s + 0.02, 2), "pop.mp3", 0.6, 0.12) for cid, s, d in scenes if cid.startswith("p2lbl") and s > 1]
SFX += [(round(e2n(SPEC_AT) + 0.02, 2), "pop.mp3", 0.6, 0.12)]
for k, (st, f, d, v) in enumerate(sorted(SFX)):
    rows.append(f'      <audio id="x{k:02d}" class="clip" src="assets/sfx/{f}" data-start="{st}" data-duration="{d}" data-volume="{v}" '
                f'data-fade-out="0.2" data-track-index="{13 + k % 2}"></audio>')
rows.append(f'      <div id="fade" class="clip" data-start="0" data-duration="{PT}" data-track-index="9" data-layout-ignore></div>')

open("parts/part2v2.html", "w").write(f"""<!doctype html>
<html lang="ms" data-resolution="portrait">
  <head>
    <meta charset="UTF-8" />
    <meta name="viewport" content="width=1080, height=1920" />
    <script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
    <style>
      * {{ margin: 0; padding: 0; box-sizing: border-box; }}
      html, body {{ margin: 0; width: 1080px; height: 1920px; overflow: hidden; background: #0b0b0b; }}
      #root {{ width: 100%; height: 100%; background: #0b0b0b; font-family: "Montserrat", sans-serif; }}
      .shot {{ position: absolute; left: 0; top: 0; width: 1080px; height: 1920px; object-fit: cover; }}
      #fade {{ position: absolute; inset: 0; z-index: 95; background: #0b0b0b; opacity: 0; pointer-events: none; }}
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{PT}" data-fps="30" data-width="1080" data-height="1920">
{chr(10).join(rows)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
      tl.fromTo("#fade", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.45, ease: "sine.in" }}, {round(PT - 0.45, 2)});
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""")

# ---------------------------------------------------------------- EDL for the storyboard
with open("PART2-EDL.md", "w") as f:
    f.write(f"# Part 2 v2 — EDL\n\nNew length {int(PT // 60)}:{PT % 60:04.1f} (was 2:31.8). Hook {HOOK:.0f} s, then the owner's speech.\n\n")
    f.write("## Removed speech (Part 2 time before → reason)\n\n")
    for a, b, why in cuts:
        f.write(f"- {int((a - SPLIT) // 60)}:{(a - SPLIT) % 60:04.1f}–{int((b - SPLIT) // 60)}:{(b - SPLIT) % 60:04.1f} ({b - a:.1f} s) {why}\n")
    f.write("\n## Overlays (new time)\n\n")
    for st, d, fl, ms, note in shots:
        f.write(f"- {int(st // 60)}:{st % 60:04.1f}–{int((st + d) // 60)}:{(st + d) % 60:04.1f}  {fl}  ({note})\n")
    f.write("\n## Labels and cards (new time)\n\n")
    for cid, s, d in scenes:
        if cid != "p2subs":
            f.write(f"- {int(s // 60)}:{s % 60:04.1f}  {cid}\n")
    f.write("\n## Subtitles\n\n")
    for s, t in captxt:
        f.write(f"- {int(s // 60)}:{s % 60:04.1f}  {t}\n")
json.dump({"PT": PT, "label_times": [(c, s) for c, s, d in scenes], "shots": shots}, open("parts/part2v2.json", "w"), indent=1)
print("Part 2 v2:", PT, "s; segments", len(NSEG), "; overlays", len(shots), "; captions", len(groups))
