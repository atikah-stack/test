"""Part 2 V3 — built straight from the ORIGINAL raw video and audio (client revision, Dec 2026).

Source: assets/src/house.mov + assets/audio/voice-clean.wav (same timing as the raw video),
Part 2 = source 2:41 to the end. Words: assets/audio/transcript-raw-part2.json (Whisper large-v3
on the raw audio, offset +159 s).

Removed ONLY: fillers that stand alone (a pause on both sides; otherwise the word stays), exact
repeats, a memory slip, a false start, and long pauses (shortened to 0.35 s). Every room
explanation, future plan, preference and the testimonial stays.

Run `python3 build_part2v3.py` -> parts/part2v3.html, compositions/p3*.html, PART2-V3.md.
"""
import io, contextlib, json, runpy, wave
import numpy as np

with contextlib.redirect_stdout(io.StringIO()):
    B = runpy.run_path("build.py", run_name="build")
write_scene, SHADOW, SRC, VOICE, segs1 = B["write_scene"], B["SHADOW"], B["SRC"], B["VOICE"], B["segs"]
W, Y = "#FFFFFF", "#FFD43B"
HOOK = 3.0
BR2 = "assets/broll2/"

# ---------------------------------------------------------------- raw words and audio
raw = json.load(open("assets/audio/transcript-raw-part2.json"))
raw = raw["words"] if isinstance(raw, dict) else raw
WORDS = [dict(t=x["text"].strip(), s=round(x["start"] + 159, 2), e=round(x["end"] + 159, 2)) for x in raw]
WORDS = [w for w in WORDS if w["s"] >= 161.0]
for w in WORDS:                    # two earlier transcriptions of the same audio both heard "dia" here
    if w["t"] == "you" and 187 < w["s"] < 189:
        w["t"] = "dia"

with wave.open(VOICE) as wf:
    sr = wf.getframerate()
    a = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16).astype(np.float32)
hop = sr // 100
db = 20 * np.log10(np.sqrt((a[: len(a) // hop * hop].reshape(-1, hop) ** 2).mean(1)) / 32768 + 1e-9)
db = np.convolve(db, np.ones(3) / 3, mode="same")
QUIET = -24.0                      # speech ~ -16 dB, pauses -28 dB and below


def lvl(t0, t1):
    return float(db[max(int(t0 * 100), 0): max(int(t1 * 100), int(t0 * 100) + 1)].min())


def quietest(t0, t1):
    i0, i1 = int(t0 * 100), max(int(t1 * 100), int(t0 * 100) + 1)
    return (i0 + int(np.argmin(db[i0:i1]))) / 100


def idx(word, near):
    """Index of the word `word` nearest to source time `near`."""
    c = [(abs(w["s"] - near), i) for i, w in enumerate(WORDS) if w["t"].lower().strip(",.?!") == word.lower().strip(",.?!")]
    if not c:
        raise KeyError(f"word {word!r} near {near} not in transcript")
    return min(c)[1]


def boundary(i):
    """Cut point just before word i: the quietest moment between word i-1 and word i."""
    lo = WORDS[i - 1]["e"] - 0.25 if i > 0 else WORDS[i]["s"] - 0.3
    lo = max(lo, WORDS[i - 1]["s"] + 0.05) if i > 0 else lo
    return quietest(lo, WORDS[i]["s"] + 0.06)


def after(i):
    """Cut point just after word i."""
    hi = WORDS[i + 1]["s"] + 0.06 if i + 1 < len(WORDS) else WORDS[i]["e"] + 0.4
    return quietest(max(WORDS[i]["e"] - 0.25, WORDS[i]["s"] + 0.05), hi)


# ---------------------------------------------------------------- cuts (SOURCE times, set from the sound islands)
# Whisper's word timings drift up to ~3 s in this recording, so cut points were read off the audio level:
# each cut starts and ends in a gap between two speech islands. Fillers joined to the next word with no gap
# (most "So" here) are kept: cutting them clipped the next word in testing.
CUTS_EXPLICIT = [
    (178.45, 182.70, "teragak-agak: jeda 4.5 s + bunyi “emm” antara “So” dan “kita konsep memang” (tiada perkataan; dulu 3 lompatan)"),
    (225.02, 226.80, "tersasul: “dryer dengan apa” → “Ada washing machine dengan dryer lah.”"),
    (266.42, 267.40, "filler: “Okey” sebelum “so kita akan tour”"),
    (273.25, 279.25, "ulangan: “Okay. So, okay. So ni bilik saya.” (sama dengan “This is my room”)"),
    (289.75, 291.55, "ayat tergantung: “Okey so ni ruang.”"),
    (295.95, 306.17, "terlupa: “Ha tengok dia dah lupa. Dia dah lupa dah apa nak cakap.”"),
]
P0 = 160.90                                          # after the "So" island (160.60–160.69), before "next kita"
P1 = 337.80                                          # after "Bye." (island ends 337.67)
cuts = list(CUTS_EXPLICIT)


def _islands(t0, t1, thr=-22, gap=6, minlen=4):
    seg = db[int(t0 * 100): int(t1 * 100)] > thr
    out, i = [], 0
    while i < len(seg):
        if seg[i]:
            j = last = i
            while j < len(seg) and (seg[j] or j - last < gap):
                if seg[j]:
                    last = j
                j += 1
            if last - i + 1 >= minlen:
                out.append((t0 + i / 100, t0 + (last + 1) / 100))
            i = last + 1
        else:
            i += 1
    return out


ISL = _islands(P0, P1)
# long pauses: any gap between two speech islands longer than 0.6 s becomes 0.35 s (never inside an island)
KEEP_PAUSE = 0.35
for (a1, b1), (a2, b2) in zip(ISL, ISL[1:]):
    g = a2 - b1
    if g > 0.6 and not any(ca <= b1 + 0.05 and a2 - 0.05 <= cb for ca, cb, _ in CUTS_EXPLICIT):
        cuts.append((round(b1 + KEEP_PAUSE / 2, 2), round(a2 - KEEP_PAUSE / 2, 2), f"jeda {g:.1f} s → {KEEP_PAUSE} s"))
removed_idx, decisions = {}, []

cuts = [(max(a_, P0), min(b_, P1), why) for a_, b_, why in cuts if b_ > a_ + 0.02]
cuts.sort()
merged = []
for a_, b_, why in cuts:
    if merged and a_ <= merged[-1][1] + 0.03:
        pa, pb, pw = merged[-1]
        merged[-1] = (pa, max(pb, b_), pw if why.startswith("jeda") else (why if pw.startswith("jeda") else pw + " + " + why))
    else:
        merged.append((a_, b_, why))

KEEP, t = [], P0
for a_, b_, _ in merged:
    if a_ - t > 0.05:
        KEEP.append((round(t, 3), round(a_, 3)))
    t = max(t, b_)
KEEP.append((round(t, 3), P1))
SEGS, n = [], HOOK
for s, e in KEEP:
    SEGS.append((s, e, round(n, 3)))
    n += e - s
PT = round(n + 0.3, 2)                               # "Bye" runs to the end of the source take

# ---------------------------------------------------------------- the V3 voice, and what is actually heard in it
import hashlib, os, sys
SIG = hashlib.md5(json.dumps(SEGS).encode()).hexdigest()[:12]
VOICE3, TR3 = "assets/audio/part2v3-voice.wav", "assets/audio/transcript-part2v3.json"
F_ = int(0.03 * sr)
LIFT = {}   # measured: speech level across every cut stays within ±6 dB (natural variation) — no clip-gain needed
FADE_IN = {306.17: 0.05}                                                 # sustained sound right at the cut: softer onset
_parts = [np.zeros(int(HOOK * sr), np.float32)]
for s_, e_, o_ in SEGS:
    c_ = a[int(s_ * sr):int(e_ * sr)].copy()
    if s_ in LIFT:
        g_db, th, tz = LIFT[s_]; tt = s_ + np.arange(len(c_)) / sr
        env = np.where(tt <= th, g_db, np.where(tt >= tz, 0.0, g_db * (tz - tt) / (tz - th)))
        c_ *= (10 ** (env / 20)).astype(np.float32)
    fi = int(FADE_IN.get(s_, 0.03) * sr)
    c_[:fi] *= np.linspace(0, 1, fi, dtype=np.float32); c_[-F_:] *= np.linspace(1, 0, F_, dtype=np.float32); _parts.append(c_)
with wave.open(VOICE3, "wb") as wo:
    wo.setnchannels(1); wo.setsampwidth(2); wo.setframerate(sr)
    wo.writeframes(np.concatenate(_parts).clip(-32768, 32767).astype(np.int16).tobytes())
_tr = json.load(open(TR3)) if os.path.exists(TR3) else {}
if _tr.get("sig") != SIG:
    print(f"NEED_TRANSCRIPT {SIG}: transcribe {VOICE3} (large-v3, ms) and save as {TR3} with this sig"); sys.exit(3)
HW = [dict(t=x["text"].strip(), s=round(x["start"], 2), e=round(x["end"], 2)) for x in _tr["words"] if x["start"] >= HOOK - 0.1]
# the V3 transcript has no punctuation: copy it (and the spelling) from the raw transcript, word by word
import difflib as _dl, re as _re
_EQ = {"3": "tiga", "1": "satu", "malikai": "malika", "daman": "idamal", "beratberat": "berakberak", "aesthetik": "estetik",
       "ok": "okey", "okay": "okey", "ini": "ni"}
def _k(t):
    t = _re.sub(r"[^a-z0-9]", "", t.lower().replace("enam", "6"))
    return _EQ.get(t, t)
# whisper sometimes repeats a phrase it heard once ("Belum siap lagi" x3): keep at most two in a row
_i = 0
while _i + 9 <= len(HW):
    tri = [_k(h["t"]) for h in HW[_i:_i + 3]]
    if tri == [_k(h["t"]) for h in HW[_i + 3:_i + 6]] == [_k(h["t"]) for h in HW[_i + 6:_i + 9]]:
        del HW[_i + 6:_i + 9]
    _i += 1
_sm = _dl.SequenceMatcher(a=[_k(h["t"]) for h in HW], b=[_k(w["t"]) for w in WORDS], autojunk=False)
for _op, _a1, _a2, _b1, _b2 in _sm.get_opcodes():
    if _op == "equal":
        for _d in range(_a2 - _a1):
            HW[_a1 + _d]["t"] = WORDS[_b1 + _d]["t"].replace("enam", "6")
    elif _op == "replace" and (_a2 - _a1) == (_b2 - _b1):
        for _d in range(_a2 - _a1):                  # same length: take the raw word's punctuation only
            p_ = WORDS[_b1 + _d]["t"][-1:]
            if p_ in ".,?!" and HW[_a1 + _d]["t"][-1:] not in ".,?!":
                HW[_a1 + _d]["t"] += p_


def s2n(t):
    """Source time -> V3 time (inside a cut: the next kept moment)."""
    for s, e, o in SEGS:
        if t < s:
            return o
        if t < e:
            return round(o + t - s, 3)
    return round(n, 3)


# ---------------------------------------------------------------- overlays, labels (anchored to SOURCE words)
GR = json.dumps({"preset": "warm-daylight", "intensity": 0.25})


def _n(t):
    return t.lower().strip(",.?!")


def at(word, near, off=0.0):
    """Start of `word` as HEARD in the V3 audio, near where the raw transcript puts it."""
    guess = s2n(WORDS[idx(word, near)]["s"])
    c = [(abs(h["s"] - guess), h["s"]) for h in HW if _n(h["t"]) == _n(word) and abs(h["s"] - guess) < 4.0]
    return round((min(c)[1] if c else guess) + off, 2)


HOOK_SHOTS = [(0.0, 1.0, "IMG_3576.mov", 1.4), (1.0, 1.0, "IMG_3793.mov", 2.0), (2.0, 1.0, "karaoke-ilustrasi.png", 0.0)]
OVER = [  # (start, duration, file, media start, note)
    (at("Coffee", 163.79), 2.0, "IMG_3577.mov", 0.3, "coffee bar — kaunter kopi"),
    (at("sambil", 166.22), 2.3, "IMG_3569.mov", 0.2, "coffee bar — bar dari sisi"),
    (at("Kami", 170.19), 2.4, "IMG_3574.mov", 0.3, "coffee bar — 'kami letak kat sini tiga, kat sana tiga'"),
    (at("mungkin", 173.26), 2.6, "IMG_3576.mov", 1.0, "coffee bar — kerusi tinggi, 'boleh duduk kat atas'"),
    (at("dia", 187.82), 3.2, "IMG_3790.MOV", 1.0, "island — 'dia suka island… lama dah memang mimpi'"),
    (at("kita", 201.96), 2.4, "IMG_3787.MOV", 0.5, "dapur — 'minta interior designer untuk buat kabinet'"),
    (at("Yang", 207.90), 2.0, "IMG_3849.mov", 0.8, "dapur — 'yang ni custom made'"),
    (at("Daripada", 210.12), 2.2, "IMG_3848.mov", 0.6, "dapur — kabinet kaca berlampu, 'Sri Dekor'"),
    (at("buat", 212.36), 2.4, "IMG_3794.mov", 0.0, "dapur — 'buat custom made kabinet ni semualah'"),
    (at("Kita", 215.96), 3.0, "IMG_3571.MOV", 2.0, "bar & island — 'termasuk bar, island dengan kabinet'"),
    (at("ada", 222.08), 2.6, "IMG_3628.mov", 0.1, "laundry — ruang laundry"),
    (at("washing", 227.06), 2.0, "IMG_3633.mov", 1.0, "laundry — mesin basuh & dryer"),
    (at("kenapa", 279.34), 2.6, "IMG_3626.mov", 0.5, "bilik — 'kenapa saya pilih tema warna coklat'"),
    (at("macam", 284.56), 2.4, "IMG_3625.mov", 0.8, "bilik — 'style muji sikit'"),
    (at("Saya", 292.02), 2.2, "IMG_3621.mov", 0.3, "bilik — 'saya suka keluasan bilik'"),
    (at("Saya", 292.02, 2.2), 2.0, "IMG_3623.mov", 0.6, "bilik — almari & meja solek"),
    (at("enam", 308.42), 2.3, "IMG_3661.MOV", 1.0, "bilik tidur lain — '6 bilik tidur'"),
    (at("yang", 316.78), 2.6, "IMG_3665.MOV", 1.0, "bilik air — 'yang lain tu satu bilik satu bilik air'"),
]
k0 = at("Sebelah", 247.64)
k1 = s2n(WORDS[idx("lagi.", 255.79)]["e"]) + 0.15
OVER.append((k0, round(k1 - k0, 2), "karaoke-ilustrasi.png", 0.0, "karaoke — ILUSTRASI CADANGAN"))
shots = sorted([(st, d, f, ms, "hook") for st, d, f, ms in HOOK_SHOTS] + [(round(s, 2), d, f, ms, nt) for s, d, f, ms, nt in OVER])
shots = [(st, round(min(d_, shots[k + 1][0] - st) if k + 1 < len(shots) else d_, 2), f, ms, nt)
         for k, (st, d_, f, ms, nt) in enumerate(shots)]     # pauses got shorter: an overlay ends where the next begins
for (a1, d1, *_), (a2, _, f2, _, n2) in zip(shots, shots[1:]):
    assert a1 + d1 <= a2 + 0.02, f"overlay overlap before {n2}: {a1}+{d1} > {a2}"

LABELS = [
    (3.15, "COFFEE BAR", ""),
    (at("kita", 178.82), "DREAM KITCHEN ISLAND", ""),
    (at("kita", 201.96), "CUSTOM-MADE KITCHEN", "oleh Sri Dekor"),
    (at("Termasuk", 220.39), "LAUNDRY AREA", ""),
    (at("Main", 236.51), "PANTRY AREA", "dalam proses"),
    (at("Sebelah", 247.64, 0.1), "PRIVATE KARAOKE ROOM", ""),
    (at("this", 271.16), "MUJI-INSPIRED BEDROOM", ""),
]
SPEC0, SPEC2 = at("Rumah", 306.88), at("enam", 309.78)
SPEC1 = s2n(WORDS[idx("air.", 310.67)]["e"]) + 1.6

# ---------------------------------------------------------------- root rows
rows, js, scenes = [], [], []
for i, (s, e, o) in enumerate(SEGS):
    d = round(e - s, 3)
    z = 1.0 if i % 2 == 0 else 1.06            # alternate framing so the remaining jump cuts read as deliberate
    dv = round(PT - o, 3) if i == len(SEGS) - 1 else d   # last shot holds to the final frame (no black)
    rows.append(f'      <video id="p{i:03d}" class="shot clip" src="{SRC}" muted playsinline data-start="{o}" data-duration="{dv}" '
                f'data-media-start="{s}" data-track-index="{i % 2}" style="z-index:{1 + i % 2};transform-origin:50% 40%;transform:scale({z})"></video>')
# the whole edited voice as ONE file: the same audio as the audio preview the client approved
rows.append(f'      <audio id="voice" class="clip" src="{VOICE3}" data-start="0" data-duration="{round(n, 2)}" data-volume="0.7" data-track-index="10"></audio>')
for k, (st, d, f, ms, note) in enumerate(shots):
    sid = f"b{k:02d}"
    if f.endswith(".png"):
        rows.append(f'      <!-- {note} -->\n      <img id="{sid}" class="shot clip" src="{BR2}{f}" alt="Ilustrasi cadangan bilik karaoke" '
                    f'data-start="{st}" data-duration="{d}" data-track-index="3" style="z-index:20" />')
        js.append(f'      tl.fromTo("#{sid}", {{ scale: 1.0, y: 0 }}, {{ scale: 1.12, y: -24, duration: {d}, ease: "sine.inOut" }}, {st});')
    else:
        rows.append(f'      <!-- {note} -->\n      <video id="{sid}" class="shot clip" src="{BR2}{f}" muted playsinline data-start="{st}" '
                    f'data-duration="{d}" data-media-start="{ms}" data-track-index="3" data-color-grading=\'{GR}\' style="z-index:20"></video>')
        js.append(f'      tl.fromTo("#{sid}", {{ scale: 1.0 }}, {{ scale: 1.05, duration: {d}, ease: "none" }}, {st});')


def host(cid, s, d, z, kind="graphics"):
    rows.append(f'      <div id="{cid}" data-composition-id="{cid}" data-composition-src="compositions/{cid}.html" data-start="{round(s, 2)}" '
                f'data-duration="{round(d, 2)}" data-track-index="{5 + len(scenes) % 3}" data-track-kind="{kind}" data-width="1080" '
                f'data-height="1920" style="z-index:{z}"></div>')
    scenes.append((cid, round(s, 2), round(d, 2)))


hl = [("BAKAL ADA", "w", 66), ("COFFEE BAR &", "y", 84), ("BILIK KARAOKE", "y", 84), ("DALAM RUMAH!", "w", 66)]
write_scene("p3hook", HOOK, f"""
    #p3h {{ position:absolute; left:0; right:0; top:250px; padding:70px 162px 80px 162px; display:flex; flex-direction:column; align-items:center;
      text-align:center; background:radial-gradient(ellipse 64% 50% at 50% 50%, rgba(0,0,0,.46) 0%, rgba(0,0,0,.22) 50%, rgba(0,0,0,0) 80%); }}
    .hl {{ font-weight:900; text-transform:uppercase; white-space:nowrap; line-height:1.04; text-shadow:{SHADOW}; }}""",
            f'    <div id="p3h" class="clip" data-start="0" data-duration="{HOOK}" data-track-index="0">\n' +
            "\n".join(f'      <div id="p3h-{k}" class="hl" style="color:{W if c == "w" else Y};font-size:{z}px">{t}</div>' for k, (t, c, z) in enumerate(hl)) +
            "\n    </div>",
            "\n".join(f'    tl.fromTo("#p3h-{k}", {{ opacity:0, y:26, scale:0.9 }}, {{ opacity:1, y:0, scale:1, duration:0.42, ease:"back.out(1.7)" }}, {0.05 + 0.12 * k});'
                      for k in range(len(hl))) + f'\n    tl.to("#p3h", {{ opacity:0, duration:0.25, ease:"sine.in" }}, {HOOK - 0.28});')
host("p3hook", 0.0, HOOK, 60)

for k, (s, title, sub) in enumerate(LABELS):
    d, cid = 2.8, f"p3lbl{k}"
    size = 58 if len(title) <= 15 else (44 if len(title) <= 19 else 41)
    subhtml = f'<div id="{cid}-s" class="ls">{sub}</div>' if sub else ""
    write_scene(cid, d, f"""
    #{cid}-w {{ position:absolute; left:162px; right:162px; top:320px; display:flex; justify-content:center; }}
    #{cid}-p {{ display:flex; align-items:center; gap:22px; padding:20px 46px 20px 46px; text-align:center; border-radius:60px; background:rgba(12,12,12,.66);
      box-shadow:0 10px 30px rgba(0,0,0,.25); }}
    #{cid}-bar {{ width:12px; height:56px; border-radius:6px; background:{Y}; }}
    #{cid}-t {{ color:#FFFFFF; font-weight:800; font-size:{size}px; letter-spacing:0.04em; white-space:nowrap; line-height:1.05; }}
    .ls {{ color:{Y}; font-weight:600; font-size:30px; letter-spacing:0.02em; white-space:nowrap; margin-top:2px; }}""",
                f'    <div id="{cid}-w" class="clip" data-start="0" data-duration="{d}" data-track-index="0"><div id="{cid}-p">'
                f'<div id="{cid}-bar"></div><div><div id="{cid}-t">{title}</div>{subhtml}</div></div></div>',
                f'    tl.fromTo("#{cid}-p", {{ opacity:0, scale:0.9 }}, {{ opacity:1, scale:1, duration:0.4, ease:"back.out(1.6)" }}, 0);\n'
                f'    tl.to("#{cid}-p", {{ opacity:0, duration:0.3, ease:"sine.in" }}, {d - 0.35});')
    host(cid, s, d, 62)

BED = '<svg viewBox="0 0 48 48" width="64" height="64" fill="none" stroke="#FFD43B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M5 36V12M5 28h38v8M43 28v-6a5 5 0 0 0-5-5H22v11"/><circle cx="13" cy="22" r="4"/></svg>'
BATH = '<svg viewBox="0 0 48 48" width="64" height="64" fill="none" stroke="#FFD43B" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"><path d="M4 24h40v4a10 10 0 0 1-10 10H14A10 10 0 0 1 4 28z"/><path d="M10 24V11a4 4 0 0 1 8 0M14 38l-2 5M34 38l2 5"/></svg>'
d = round(SPEC1 - SPEC0, 2)
write_scene("p3spec", d, f"""
    #sp {{ position:absolute; left:162px; right:162px; top:470px; text-align:center; display:flex; flex-direction:column; align-items:center; gap:18px;
      padding:34px 30px; border-radius:30px; background:rgba(12,12,12,.62); }}
    .row {{ display:flex; align-items:center; justify-content:center; gap:22px; }}
    .st {{ color:#FFFFFF; font-weight:800; font-size:60px; text-transform:uppercase; white-space:nowrap; text-shadow:{SHADOW}; }}
    .st b {{ color:{Y}; }}""",
            f'    <div id="sp" class="clip" data-start="0" data-duration="{d}" data-track-index="0">\n'
            f'      <div id="sp1" class="row">{BED}<div class="st"><b>6</b> BILIK TIDUR</div></div>\n'
            f'      <div id="sp2" class="row">{BATH}<div class="st"><b>6</b> BILIK AIR</div></div>\n    </div>',
            '    tl.fromTo("#sp", { opacity:0, scale:0.94 }, { opacity:1, scale:1, duration:0.4, ease:"back.out(1.6)" }, 0);\n'
            '    tl.fromTo("#sp1", { opacity:0, y:18 }, { opacity:1, y:0, duration:0.35, ease:"power2.out" }, 0.1);\n'
            f'    tl.fromTo("#sp2", {{ opacity:0, y:18 }}, {{ opacity:1, y:0, duration:0.35, ease:"power2.out" }}, 0.1);\n'
            f'    tl.to("#sp", {{ opacity:0, duration:0.3, ease:"sine.in" }}, {d - 0.35});')
host("p3spec", SPEC0, d, 64)

PEN = '<svg viewBox="0 0 24 24" width="38" height="38" fill="none" stroke="#141414" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M4 20h4L19 9l-4-4L4 16z"/><path d="M13.5 6.5l4 4"/></svg>'
for k, (st, d, f, *_r) in enumerate([x for x in shots if x[2].endswith(".png")]):
    cid = f"p3ill{k}"
    write_scene(cid, d, f"""
    #{cid}-t {{ position:absolute; left:162px; right:162px; top:1090px; display:flex; justify-content:center; }}
    #{cid}-tp {{ display:flex; align-items:center; gap:14px; padding:14px 30px; border-radius:40px; background:{Y}; color:#141414;
      font-weight:800; font-size:40px; letter-spacing:0.06em; text-transform:uppercase; white-space:nowrap; box-shadow:0 8px 26px rgba(0,0,0,.45); }}
    #{cid}-tp svg {{ flex:none; }}""",
                f'    <div id="{cid}-t" class="clip" data-start="0" data-duration="{d}" data-track-index="0"><div id="{cid}-tp">{PEN}Ilustrasi Cadangan</div></div>',
                f'    tl.set("#{cid}-tp", {{ opacity:1 }}, 0);')
    host(cid, st, d, 66)

# ---------------------------------------------------------------- subtitles (from the raw audio's words)
FIX = {"berak-berak": "berborak", "berat-berat": "berborak", "3": "tiga", "1": "satu", "ok": "okay", "deko": "Dekor", "malika": "Mahligai", "idamal.": "Idaman.", "idamal": "Idaman",
       "okey": "okay", "okey,": "okay,", "enam": "6", "so": "so,", "so,": "so,"}
PHRASE = {"estetik menyebab.": "aesthetic punya vibe.", "aesthetik menyebab.": "aesthetic punya vibe.",
          "tercapailah mimpi": "tercapailah impian", "like follow": "like, follow", "Okay terima": "Okay, terima",
          "okay terima": "okay, terima", "Tapi ini masih semua": "Tapi ni masih… semua", "tapi ini masih semua": "tapi ni masih… semua",
          "dengan apa dapur": "dengan… apa, dapur", "lagi saya pun": "lagi. Kita pun", "lagi. Dia pun": "lagi. Kita pun", "Kita masuk bar,": "Termasuk bar,", "kita masuk bar,": "termasuk bar,",
          "Tapi ni masih semua": "Tapi ni masih… semua"}
KEYS = {"coffee", "bar", "bar,", "island", "island.", "island,", "kabinet", "kabinet.", "custom", "made", "made.", "sri", "dekor",
        "laundry", "washing", "machine", "dryer", "pantry", "pantry.", "karaoke.", "karaoke", "coklat", "muji", "6", "store.",
        "gosok", "baju", "mahligai", "idaman", "idaman.", "alhamdulillah."}
PROPER = {"Mahligai", "Idaman", "Idaman.", "Sri", "Dekor", "Alhamdulillah.", "TV"}
kept = []
for w in HW:
    if w["t"].lower().strip(",.?!") in ("aa", "ha", "haa", "hmm", "err"):
        continue                                   # filler sounds are not written in the subtitles
    kept.append((w["s"], min(w["e"], w["s"] + 1.2), FIX.get(w["t"].lower(), w["t"])))
for i, w in enumerate([]):
    if i in removed_idx:
        continue
    mid = min((w["s"] + w["e"]) / 2, w["s"] + 0.2)
    if not any(s <= mid < e for s, e, _ in SEGS):
        continue
    if w["t"].lower().strip(",.?!") in ("aa", "ha", "haa"):
        continue                                   # filler sounds are not written in the subtitles
    t = FIX.get(w["t"].lower(), w["t"])
    kept.append((s2n(w["s"]), s2n(min(w["e"], w["s"] + 1.2)), t))
WOV = [(s2n(236.14), "Main", "Min"), (s2n(237.72), "pantry", "pantry,"), (s2n(239.06), "lagi.", "lagi"), (s2n(239.36), "Dalaman", "dalaman"),
       (s2n(257.59), "Saya", "Kita")]                      # client: owner calls herself "Min"; "Kita pun ada sediakan…"
for ts_, old, new in WOV:
    hit = [i for i, w in enumerate(kept) if abs(w[0] - ts_) < 0.3 and _n(w[2]) == _n(old)]
    if not hit and any(abs(w[0] - ts_) < 0.3 and _n(w[2]) == _n(new) for w in kept):
        continue                                   # already heard that way
    assert len(hit) == 1, (ts_, old, hit)
    kept[hit[0]] = (kept[hit[0]][0], kept[hit[0]][1], new)
PROPER.add("Min")
sents, cur = [], []
for w in kept:
    if cur and w[0] - cur[-1][1] > 0.6 and _n(cur[-1][2]) != "so":
        sents.append(cur); cur = []
    cur.append(w)
    if w[2][-1:] in ".?!":
        sents.append(cur); cur = []
if cur:
    sents.append(cur)
MAXC = 34
groups = []
for sn in sents:
    total = sum(len(x[2]) + 1 for x in sn)
    parts = max(1, -(-total // MAXC))
    while sn:
        if parts == 1:
            groups.append(sn); break
        target, acc, best, score_b = total / parts, 0, 1, 1e9
        for i, x in enumerate(sn[:-1]):
            acc += len(x[2]) + 1
            score = abs(acc - target) - (12 if x[2][-1:] == "," else 0)
            if acc <= MAXC + 4 and score < score_b:
                best, score_b = i + 1, score
        groups.append(sn[:best]); sn = sn[best:]
        total = sum(len(x[2]) + 1 for x in sn); parts -= 1
srows, sjs, captxt = [], [], []
for k, g in enumerate(groups):
    s, e = g[0][0], g[-1][1]
    nxt = groups[k + 1][0][0] if k + 1 < len(groups) else PT
    e = min(nxt, e + 0.6)
    toks, prev = [], (groups[k - 1][-1][2] if k else ".")
    for _, _, t in g:
        if prev[-1:] in ".?!":
            t = t[:1].upper() + t[1:]
        elif t.strip(",.?!") not in PROPER:
            t = t[:1].lower() + t[1:]
        toks.append(t); prev = t
    plain = " ".join(toks)
    for a_, b_ in PHRASE.items():
        plain = plain.replace(a_, b_)
    plain = plain.replace(",,", ",").replace(", .", ".")
    if plain.endswith(","):
        plain = plain[:-1]
    toks = plain.split(" ")
    html = " ".join(f'<span class="k">{t}</span>' if t.lower().strip(",.?!") in KEYS else t for t in toks)
    srows.append(f'    <div id="c{k:03d}" class="cap clip" data-start="{round(s, 2)}" data-duration="{round(max(0.4, e - s), 2)}" '
                 f'data-track-index="0"><div class="ln">{html}</div></div>')
    sjs.append(f'    tl.fromTo("#c{k:03d} .ln", {{ opacity:0, y:14, scale:0.97 }}, {{ opacity:1, y:0, scale:1, duration:0.2, ease:"back.out(1.6)" }}, {round(s, 2)});')
    captxt.append((round(s, 2), plain))
write_scene("p3subs", PT, f"""
    /* 56 px (V2 44 px, V3 50 px), centred on x=540; text bottom at 1440 px, above the 20% band the apps cover */
    .cap {{ position:absolute; left:162px; right:162px; top:1230px; height:210px; display:flex; align-items:flex-end; justify-content:center; }}
    .ln {{ max-width:756px; text-align:center; color:#FFFFFF; font-weight:600; font-size:56px; line-height:1.2; padding:12px 26px;
      border-radius:40px; background:radial-gradient(ellipse 70% 80% at 50% 50%, rgba(0,0,0,.5) 0%, rgba(0,0,0,.28) 55%, rgba(0,0,0,0) 100%);
      text-shadow:0 2px 3px rgba(0,0,0,.95), 0 0 14px rgba(0,0,0,.7); -webkit-text-stroke:1.2px rgba(0,0,0,.5); }}
    .k {{ color:{Y}; }}""", "\n".join(srows), "\n".join(sjs))
host("p3subs", 0.0, PT, 80, "captions")

SFX = [(0.05, "impact-bass-1.mp3", 2.0, 0.22), (2.95, "whoosh-short.mp3", 0.6, 0.12)]
SFX += [(round(s + 0.02, 2), "pop.mp3", 0.6, 0.12) for cid, s, d in scenes if cid.startswith("p3lbl") or cid == "p3spec"]
for k, (st, f, d, v) in enumerate(sorted(SFX)):
    rows.append(f'      <audio id="x{k:02d}" class="clip" src="assets/sfx/{f}" data-start="{st}" data-duration="{d}" data-volume="{v}" '
                f'data-fade-out="0.2" data-track-index="{13 + k % 2}"></audio>')
open("parts/part2v3.html", "w").write(f"""<!doctype html>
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
    </style>
  </head>
  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{PT}" data-fps="30" data-width="1080" data-height="1920">
{chr(10).join(rows)}
    </div>
    <script>
      const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
      window.__timelines["main"] = tl;
    </script>
  </body>
</html>
""")

# ---------------------------------------------------------------- report: comparison, EDL, transcript
def mmss(t):
    return f"{int(t // 60)}:{t % 60:04.1f}"


import difflib, re
_nn = lambda t: re.sub(r"[^a-z0-9]", "", t.lower().replace("enam", "6"))
# raw words vs words heard in V3: which original words are gone?
A = [_nn(w["t"]) for w in WORDS]
Bh = [_nn(h["t"]) for h in HW]
gone = set()
for op, a1, a2, b1, b2 in difflib.SequenceMatcher(a=A, b=Bh, autojunk=False).get_opcodes():
    if op in ("delete", "replace") and (op == "delete" or (a2 - a1) > (b2 - b1) + 1):
        gone.update(range(a1, a2))


# a word counts as removed only if it sits inside one of the explicit cuts (raw timings drift ~1 s)
gone = {i for i in gone if any(ca - 0.8 <= WORDS[i]["s"] <= cb + 0.3 for ca, cb, _ in CUTS_EXPLICIT)}


def reason_for(i):
    t = WORDS[i]["s"]
    for ca, cb, why in sorted(merged, key=lambda m: min(abs(t - m[0]), abs(t - m[1])) if not (m[0] <= t <= m[1]) else -1):
        if not why.startswith("jeda") and ca - 4 <= t <= cb + 4:
            return why
    return "variasi ejaan transkrip / perkataan bersambung"


def corr(t):
    for a_, b_ in (("Main nak", "Min nak"), ("Dia pun ada sediakan", "Kita pun ada sediakan"), ("you pun ada sediakan", "Kita pun ada sediakan"),
                   ("Saya pun ada sediakan", "Kita pun ada sediakan")):
        t = t.replace(a_, b_)
    return t


raw_sents, cur = [], []
for i, w in enumerate(WORDS):
    cur.append(i)
    if w["t"][-1:] in ".?!":
        raw_sents.append(cur); cur = []
if cur:
    raw_sents.append(cur)
P2_0 = 160.06                        # where Part 2 started in the earlier 2:32 version (source time)
removed_lines = [(i, j, why) for i, j, why in CUTS_EXPLICIT]
with open("PART2-V3.md", "w") as f:
    f.write(f"# Part 2 V3 — perbandingan dialog, EDL, transkrip\n\n"
            f"Sumber: video & audio **asal (raw)**, masa sumber {mmss(P0)}–{mmss(P1)}. Masa 'asal' = Part 2 lama (2:32).\n\n"
            f"**Anggaran tempoh V3: {mmss(PT)}** (hook {HOOK:.0f} s + percakapan). V2: 1:47.5. Part 2 lama: 2:31.8.\n\n"
            "Sari kata dan jadual ini dibina daripada **transkrip semula audio V3 sendiri**, jadi ia sepadan dengan apa yang benar-benar kedengaran.\n\n")
    f.write("## 1. Bahagian yang dibuang (semua)\n\n| Masa asal | Dialog asal | Sebab |\n|---|---|---|\n")
    for ca, cb, why in CUTS_EXPLICIT:
        txt = " ".join(WORDS[i]["t"] for i in sorted(gone) if ca - 3.5 <= WORDS[i]["s"] <= cb + 0.5) or "—"
        f.write(f"| {mmss(ca - P2_0)} | {why.split(': ', 1)[-1] if '“' in why else txt} | {why.split(':')[0]} |\n")
    f.write(f"\nSelain itu: {sum(1 for m in merged if m[2].startswith('jeda'))} jeda panjang dipendekkan kepada {KEEP_PAUSE} s "
            "(hanya di antara pulau suara — tiada perkataan disentuh).\n\n")
    f.write("## 2. Perbandingan ayat demi ayat (asal → V3)\n\nLajur 'asal' memakai ejaan mentah transkrip mesin "
            "(cth. 'berak-berak', 'Malika Idamal'); ejaan betul ada dalam sari kata (bahagian 8).\n\n| Masa asal | Dialog asal (audio raw) | Dialog V3 (didengar) | Status | Sebab |\n|---|---|---|---|---|\n")
    for sn in raw_sents:
        orig = corr(" ".join(WORDS[i]["t"] for i in sn))
        g = [i for i in sn if i in gone]
        kept_t = corr(" ".join(WORDS[i]["t"] for i in sn if i not in gone))
        st_ = "Dikekalkan" if not g else ("Dibuang" if len(g) == len(sn) else "Dipendekkan")
        why = "; ".join(sorted({reason_for(i) for i in g})) if g else "—"
        fil = [WORDS[i]["t"] for i in sn if i not in gone and _nn(WORDS[i]["t"]) in ("ha", "aa")]
        if fil and not g:
            why = f"bunyi filler “{fil[0].strip(',.')}” dikekalkan dalam audio, tidak ditulis dalam sari kata"
        f.write(f"| {mmss(max(0, WORDS[sn[0]]['s'] - P2_0))} | {orig} | {kept_t or '—'} | {st_} | {why} |\n")
    f.write("\n## 3. Dialog yang dipulihkan (dibuang dalam V2, ada semula dalam V3)\n\n")
    for line in ["“So, mungkin semua boleh duduk kat atas lah, tak perlu duduk kat bawah.”", "“So, dia suka island.”",
                 "“Yang ni custom made.” — ayat custom-made + Sri Dekor penuh", "“Sampai kat sini lah.”",
                 "“Tak perlu tambah apa-apa lagi lah. Betul. Apa-apa simpan boleh simpan dalam store.” (stor)",
                 "“So, nanti akan siapkan pantry.”",
                 "“Kita pun ada sediakan satu tempat untuk gosok baju lah area sini. So tapi ni masih, semua masih dalam proses lagi lah. Masih tak siap lagi.” (gosok baju)",
                 "“Alhamdulillah.” kedua (momen emosi island)", "“So, setakat inilah untuk house tour hari ni.”",
                 "“Kita pun” dan “lagi” — terpotong dalam suntingan pertama (Part 2 lama), kini dibetulkan"]:
        f.write(f"- {line}\n")
    f.write("\n## 4. Perkataan 'so' / 'okay' yang DIKEKALKAN\n\nKebanyakan 'So' dalam rakaman ini bersambung terus dengan perkataan seterusnya "
            "('So sebab', 'So next', 'So kita'). Ujian membuangnya memotong perkataan seterusnya, jadi ikut arahan "
            "*\"if removing a filler word causes an unnatural audio cut, retain the original word\"*, ia dikekalkan. "
            "Yang dibuang hanya yang berdiri sendiri dengan jeda: 'So' sebelum 'next kita pergi ke coffee bar' dan 'Okey' sebelum 'so kita akan tour'.\n\n")
    f.write("## 5. EDL — potongan (masa sumber)\n\n")
    for a_, b_, why in merged:
        f.write(f"- {mmss(a_)}–{mmss(b_)} ({b_ - a_:.2f} s) {why}\n")
    f.write("\n## 6. Overlay (masa V3)\n\n")
    for st, d_, fl, ms, note in shots:
        f.write(f"- {mmss(st)}–{mmss(st + d_)}  {fl}  ({note})\n")
    f.write("\nTiada overlay untuk stor dan tempat gosok baju — footage asal sahaja.\n\n## 7. Label & kad (masa V3)\n\n")
    names = {f"p3lbl{k}": t for k, (_, t, _) in enumerate(LABELS)} | {"p3hook": "HOOK — BAKAL ADA COFFEE BAR & BILIK KARAOKE DALAM RUMAH! (3 s)", "p3spec": "6 BILIK TIDUR / 6 BILIK AIR", "p3ill0": "Ilustrasi Cadangan (hook)", "p3ill1": "Ilustrasi Cadangan (karaoke)"}
    for cid, s_, d_ in scenes:
        if cid != "p3subs":
            f.write(f"- {mmss(s_)} ({d_:.1f} s)  {names.get(cid, cid)}\n")
    f.write("\n## 8. Transkrip penuh V3 = sari kata (masa V3)\n\n")
    for s_, t_ in captxt:
        f.write(f"- {mmss(s_)}  {t_}\n")
    f.write("\n## 9. Titik potongan untuk didengar dalam audio preview (masa V3)\n\n"
            "Fail: export/MI_ZUNAIDA_PART2_V3_AUDIO_PREVIEW.m4a / .mp3 — suara asal owner, tiada muzik, tiada AI voice. "
            "Hook 0:00–0:03 hanya bunyi impak + whoosh (tiada suara).\n\n| Masa V3 | Apa yang dibuang di sini | Panjang |\n|---|---|---|\n")
    for (s1, e1, o1), (s2, e2, o2) in zip(SEGS, SEGS[1:]):
        why = [w for a_, b_, w in merged if a_ < s2 and b_ > e1]
        f.write(f"| {mmss(o2)} | {'; '.join(why) or 'jeda'} | {s2 - e1:.2f} s |\n")
    f.write("\nNota semakan V3 rev. 3: (1) 0:20 — tiga lompatan kecil dalam jeda 'So … kita konsep memang' diganti satu potongan bersih; "
            "(2) selepas potongan 'dia dah lupa', titik masuk dialih dari 306.10 s ke 306.17 s (celah bunyi paling rendah tepat sebelum 'Rumah'); "
            "(3) penutup: footage berjalan hingga frame terakhir, tiada skrin hitam / fade hitam selepas 'Bye'.\n")
json.dump({"PT": PT, "scenes": scenes, "shots": shots, "SEGS": SEGS, "captions": captxt}, open("parts/part2v3.json", "w"), indent=1)
print("V3:", PT, "s;", len(SEGS), "segments;", len(shots), "overlays;", len(groups), "captions;",
      len(merged), "cuts")
