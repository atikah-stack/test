"""Kinetic typography for the storytelling version (Montserrat ExtraBold/Black + Poppins Bold, white / #FFC83D, soft black shadow,
no boxes, upper-middle). Every element is a pre-rendered sprite transformed per frame (no font re-rasterising -> no jitter).
All times are timeline seconds; word times come from the ElevenLabs word timestamps through tl_st.T()."""
import sys, os, math, numpy as np
sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import cv2
from PIL import Image, ImageDraw, ImageFont, ImageFilter
from tl_st import T
S = "/tmp/claude-0/s/472480194831/scratchpad"
WHT, YEL = (255, 255, 255), (255, 200, 61)
MAXW = 930                                                      # text never wider than x 75–1005
def MONT(sz, w=800):
    f = ImageFont.truetype(f"{S}/engR3/Montserrat-VF.ttf", int(sz)); f.set_variation_by_axes([w]); return f
def POP_(sz): return ImageFont.truetype(f"{S}/engS/Poppins-Bold.ttf", int(sz))
def SERIF(sz): return ImageFont.truetype("/usr/share/fonts/truetype/freefont/FreeSerifBoldItalic.ttf", int(sz))
def fit(fontf, text, sz, maxw=MAXW):
    while fontf(sz).getlength(text) > maxw and sz > 20: sz -= 2
    return sz
# ---------------- sprites ----------------
def sprite(text, font, col, track=0, shadow=1.0):
    """RGBA premultiplied float32 sprite with soft shadow; returns (img, w, h) where w,h = ink box size used for layout."""
    asc, desc = font.getmetrics(); w = int(math.ceil(font.getlength(text) + track * max(len(text) - 1, 0))); h = asc + desc
    P = int(0.35 * h) + 14; Wc, Hc = w + 2 * P, h + 2 * P
    txt = Image.new("L", (Wc, Hc), 0); d = ImageDraw.Draw(txt); x = P
    if track:
        for ch in text: d.text((x, P), ch, font=font, fill=255); x += font.getlength(ch) + track
    else: d.text((P, P), text, font=font, fill=255)
    a = np.asarray(txt, np.float32) / 255
    def blur(m, s, dy): return np.roll(cv2.GaussianBlur(m, (0, 0), s), dy, axis=0)
    sh = np.clip(blur(a, 0.11 * h, int(0.07 * h)) * 0.62 + blur(a, 0.03 * h, int(0.03 * h)) * 0.45, 0, 1) * shadow
    alpha = a + sh * (1 - a); rgb = np.zeros((Hc, Wc, 3), np.float32); rgb[:] = np.array(col, np.float32) / 255
    out = np.dstack([rgb * a[..., None], alpha]); return out, w, h
CACHE = {}
def spr(text, font_key, col, track=0):
    k = (text, font_key, col, track)
    if k not in CACHE:
        fam, sz, w = font_key; f = {"M": lambda: MONT(sz, w), "P": lambda: POP_(sz), "S": lambda: SERIF(sz)}[fam]()
        CACHE[k] = sprite(text, f, col, track)
    return CACHE[k]
def blit(canvas, sp, cx, cy, sx=1.0, sy=None, alpha=1.0, rot=0.0):
    img = sp[0]; sy = sx if sy is None else sy
    if alpha <= 0.003 or sx <= 0.01: return
    h, w = img.shape[:2]
    M = cv2.getRotationMatrix2D((w / 2, h / 2), rot, 1.0); M[0] *= sx; M[1] *= sy
    M[0, 2] += cx - w / 2 * sx * 1; M[1, 2] += cy - h / 2 * sy
    # rotation matrix is about the sprite centre; after scaling, translate so that the centre lands on (cx, cy)
    c = np.array([w / 2, h / 2, 1.0]); cur = M @ c; M[0, 2] += cx - cur[0]; M[1, 2] += cy - cur[1]
    x0 = int(max(0, math.floor(cx - (w * sx + h * sy) / 2 - 4))); x1 = int(min(1080, math.ceil(cx + (w * sx + h * sy) / 2 + 4)))
    y0 = int(max(0, math.floor(cy - (h * sy + w * sx * abs(math.sin(math.radians(rot)))) / 2 - 4))); y1 = int(min(1920, math.ceil(cy + (h * sy + w * sx * abs(math.sin(math.radians(rot)))) / 2 + 4)))
    if x1 <= x0 or y1 <= y0: return
    M2 = M.copy(); M2[0, 2] -= x0; M2[1, 2] -= y0
    o = cv2.warpAffine(img, M2, (x1 - x0, y1 - y0), flags=cv2.INTER_LINEAR, borderMode=cv2.BORDER_CONSTANT, borderValue=0) * alpha
    reg = canvas[y0:y1, x0:x1]; reg *= (1 - o[..., 3:4]); reg += o[..., :3]
# ---------------- easing ----------------
def cl(u): return min(max(u, 0.0), 1.0)
def eo3(u): u = cl(u); return 1 - (1 - u) ** 3
def backout(u, s=2.2): u = cl(u); u -= 1; return u * u * ((s + 1) * u + s) + 1
def eio(u): u = cl(u); return 4 * u ** 3 if u < .5 else 1 - (-2 * u + 2) ** 3 / 2
# ---------------- elements ----------------
EL = []
class Line:
    """one centred line of words; each word appears at its own time with an animation; whole line leaves at tout."""
    def __init__(s, words, fk, y, tout, anim="pop", track=0, out="up"):
        s.fk, s.y, s.tout, s.anim, s.out = fk, y, tout, anim, out
        f = {"M": lambda: MONT(fk[1], fk[2]), "P": lambda: POP_(fk[1]), "S": lambda: SERIF(fk[1])}[fk[0]](); sp = f.getlength(" ")
        widths = [f.getlength(w) + track * max(len(w) - 1, 0) for w, c, t in words]; tot = sum(widths) + sp * (len(words) - 1); x = 540 - tot / 2
        s.items = []
        for (w, c, t), ww in zip(words, widths): s.items.append((w, c, t, x + ww / 2, x)); x += ww + sp
        s.track = track; s.t0 = min(t for _, _, t in words)
        EL.append(s)
    def outk(s, t):
        u = cl((t - s.tout) / 0.12); return 1 - u, (-26 * eo3(u) if s.out == "up" else 0)
    def draw(s, cv, t):
        if t < s.t0 or t >= s.tout + 0.12: return
        oa, oy = s.outk(t)
        for w, c, tw, cx, xl in s.items:
            if t < tw: continue
            u = t - tw; a = cl(u / 0.07) * oa; sx = 1.0; dy = 0; rot = 0
            if s.anim == "pop": sx = 0.55 + 0.45 * backout(u / 0.24)
            elif s.anim == "punch": sx = 1 + 0.5 * (1 - eo3(u / 0.18))
            elif s.anim == "rise": dy = 14 * (1 - eo3(u / 0.35)); a = cl(u / 0.3) * oa
            elif s.anim == "type":                       # letters appear one by one (left-aligned at final position)
                n = len(w); k = max(1, min(n, int(u / s.type_dur * n) + 1)); sub = w[:k]
                sp_ = spr(sub, s.fk, c, s.track); blit(cv, sp_, xl + sp_[1] / 2, s.y + oy, 1, 1, cl(u / 0.03) * oa); continue
            sp_ = spr(w, s.fk, c, s.track); fx = getattr(s, "fx", None)
            if fx: sx, sy_, rot, dy2 = fx(t, tw); blit(cv, sp_, cx, s.y + oy + dy + dy2, sx, sx * sy_, a, rot); continue
            blit(cv, sp_, cx, s.y + oy + dy, sx, sx, a, rot)
def W(text, t, col=WHT): return (text, col, t)
def M(sz, w=800): return ("M", int(sz), w)
SM = M(58, 800); SMB = M(62, 800)
def big(word, sz, col=YEL): return ("M", fit(lambda z: MONT(z, 900), word, sz), 900)
# --- custom effects -------------------------------------------------------
def fx_expand(t0):                                   # LUAS: horizontal kinetic expansion after the pop
    def f(t, tw):
        p = 0.55 + 0.45 * backout((t - tw) / 0.24); e = eio((t - t0) / 0.38); return p, 1.0, 0.0, 0.0
    return f
def fx_wiggle(t, tw):
    u = t - tw; p = 0.55 + 0.45 * backout(u / 0.24); r = 7 * math.sin(u * 22) * math.exp(-u * 4.5); return p, 1.0, r, 0.0
def fx_pulse(tp):
    def f(t, tw):
        p = 0.55 + 0.45 * backout((t - tw) / 0.24); q_ = 1 + 0.12 * math.sin(math.pi * cl((t - tp) / 0.22)); return p * q_, 1.0, 0.0, 0.0
    return f
class Expand(Line):                                  # stretch the word horizontally ("text expansion") with a soft yellow glow
    def __init__(s, word, fk, y, t, te, tout):
        super().__init__([W(word, t, YEL)], fk, y, tout); s.te = te
    def draw(s, cv, t):
        if t < s.t0 or t >= s.tout + 0.12: return
        oa, oy = s.outk(t); w, c, tw, cx, xl = s.items[0]; u = t - tw
        p = 0.55 + 0.45 * backout(u / 0.24); e = eio((t - s.te) / 0.40)
        sp_ = spr(w, s.fk, c, int(round(28 * e)))       # tracking opens up = the word physically widens
        blit(cv, sp_, cx, s.y + oy, p * (1 + 0.06 * e), p * (1 + 0.06 * e), cl(u / 0.07) * oa)
class Count:
    def __init__(s, y, t0, t1, tout, val=2324, unit="KPS", tunit=None):
        s.y, s.t0, s.t1, s.tout, s.val, s.unit, s.tunit = y, t0, t1, tout, val, unit, tunit or t1; EL.append(s)
        s.fk = big("2,324", 168); s.fu = M(70, 900)
    def draw(s, cv, t):
        if t < s.t0 or t >= s.tout + 0.12: return
        oa = 1 - cl((t - s.tout) / 0.12); oy = -26 * eo3(cl((t - s.tout) / 0.12))
        v = int(round(s.val * eo3((t - s.t0) / (s.t1 - s.t0)))); txt = f"{v:,}"
        full = spr(f"{s.val:,}", s.fk, YEL); unit = spr(s.unit, s.fu, WHT)
        gap = 18; tot = full[1] + gap + unit[1]; xl = 540 - tot / 2
        sp_ = spr(txt, s.fk, YEL); pulse = 1 + 0.10 * math.sin(math.pi * cl((t - s.t1) / 0.22))
        a = cl((t - s.t0) / 0.08) * oa
        blit(cv, sp_, xl + full[1] - sp_[1] / 2, s.y + oy, pulse, pulse, a)   # right-aligned digits: no jitter while counting
        if t >= s.tunit:
            u = t - s.tunit; blit(cv, unit, xl + full[1] + gap + unit[1] / 2, s.y + 18 + oy, 0.55 + 0.45 * backout(u / 0.24), None, cl(u / 0.07) * oa)
class Pin:
    """red map pin drops in with a bounce, white dot, expanding ripple; sits left of the location text."""
    def __init__(s, x, y, t0, tout): s.x, s.y, s.t0, s.tout = x, y, t0, tout; EL.append(s)
    def draw(s, cv, t):
        if t < s.t0 or t >= s.tout + 0.12: return
        u = t - s.t0; oa = 1 - cl((t - s.tout) / 0.12)
        drop = (1 - backout(u / 0.34, 1.9)) * -160; sz = 56
        img = Image.new("RGBA", (140, 170), (0, 0, 0, 0)); d = ImageDraw.Draw(img); cx, cy = 70, 62
        d.ellipse([cx - sz / 2, cy - sz / 2, cx + sz / 2, cy + sz / 2], fill=(232, 52, 44, 255))
        d.polygon([(cx - sz * 0.40, cy + sz * 0.25), (cx + sz * 0.40, cy + sz * 0.25), (cx, cy + sz * 1.05)], fill=(232, 52, 44, 255))
        d.ellipse([cx - sz * 0.18, cy - sz * 0.18, cx + sz * 0.18, cy + sz * 0.18], fill=(255, 255, 255, 255))
        sh = img.split()[3].filter(ImageFilter.GaussianBlur(5)); a = np.asarray(img, np.float32) / 255; sa = np.roll(np.asarray(sh, np.float32) / 255, 5, 0) * 0.55
        al = a[..., 3] + sa * (1 - a[..., 3]); sp_ = (np.dstack([a[..., :3] * a[..., 3:4], al]).astype(np.float32), 140, 170)
        if u > 0.30:                                   # ripple on landing
            r = 20 + 70 * eo3((u - 0.30) / 0.6); ra = (1 - cl((u - 0.30) / 0.6)) * 0.7 * oa
            y0 = int(s.y - 100); ring = np.zeros((260, 1080), np.float32); cv2.ellipse(ring, (int(s.x), 100 + 46), (int(r), int(r * 0.35)), 0, 0, 360, 1.0, 4, cv2.LINE_AA)
            m = ring[..., None] * ra; cv[y0:y0 + 260] = cv[y0:y0 + 260] * (1 - m) + m * np.array([0.91, 0.2, 0.17], np.float32)
        blit(cv, sp_, s.x, s.y + drop, 1, 1, cl(u / 0.06) * oa)
class Sparkle:
    """small four-point star twinkles around the chandelier (deterministic positions)."""
    def __init__(s, t0, t1, pts): s.t0, s.t1, s.pts = t0, t1, pts; EL.append(s)
    def draw(s, cv, t):
        if t < s.t0 or t >= s.t1: return
        for i, (x, y, ph, sz) in enumerate(s.pts):
            u = (t - s.t0 - ph) / 0.55
            if u < 0 or u > 1: continue
            a = math.sin(math.pi * u) * (1 - cl((t - s.t1 + 0.2) / 0.2)); r = sz * (0.6 + 0.4 * math.sin(math.pi * u))
            m = np.zeros((int(4 * r) + 9, int(4 * r) + 9), np.float32); c = m.shape[0] // 2
            pts = np.array([[c, c - 2 * r], [c + 0.28 * r, c - 0.28 * r], [c + 2 * r, c], [c + 0.28 * r, c + 0.28 * r], [c, c + 2 * r], [c - 0.28 * r, c + 0.28 * r], [c - 2 * r, c], [c - 0.28 * r, c - 0.28 * r]], np.int32)
            cv2.fillPoly(m, [pts], 1.0, cv2.LINE_AA); g = cv2.GaussianBlur(m, (0, 0), r * 0.5); m = np.clip(m + g * 0.8, 0, 1) * a
            y0, x0 = int(y - c), int(x - c); y1, x1 = y0 + m.shape[0], x0 + m.shape[1]
            if y0 < 0 or x0 < 0 or y1 > 1920 or x1 > 1080: continue
            reg = cv[y0:y1, x0:x1]; reg += (1 - reg) * m[..., None] * np.array([1.0, 0.97, 0.85], np.float32)
class Confetti:
    def __init__(s, t0, dur=1.9, n=70, seed=4):
        s.t0, s.dur = t0, dur; r = np.random.default_rng(seed); EL.append(s)
        s.p = [dict(x=540 + r.normal(0, 60), y=640 + r.normal(0, 30), vx=r.normal(0, 520), vy=-r.uniform(500, 1250), w=r.uniform(10, 20), h=r.uniform(18, 34),
                    rot=r.uniform(0, 360), vr=r.normal(0, 540), col=[(255, 200, 61), (255, 255, 255), (255, 226, 140), (245, 170, 40)][i % 4]) for i in range(n)]
    def draw(s, cv, t):
        u = t - s.t0
        if u < 0 or u > s.dur: return
        a = 1 - cl((u - s.dur + 0.5) / 0.5)
        for p in s.p:
            x = p["x"] + p["vx"] * u * math.exp(-0.9 * u); y = p["y"] + p["vy"] * u + 0.5 * 1500 * u * u
            if not (0 < x < 1080 and 0 < y < 1920): continue
            ang = p["rot"] + p["vr"] * u; flip = abs(math.cos(math.radians(ang * 1.7)))
            box = cv2.boxPoints(((x, y), (p["w"], p["h"] * max(flip, 0.15)), ang)).astype(np.int32)
            x0, y0 = box.min(0); x1, y1 = box.max(0) + 1
            if x0 < 0 or y0 < 0 or x1 > 1080 or y1 > 1920: continue
            m = np.zeros((y1 - y0, x1 - x0), np.float32); cv2.fillPoly(m, [box - [x0, y0]], 1.0, cv2.LINE_AA)
            reg = cv[y0:y1, x0:x1]; reg *= 1 - m[..., None] * a; reg += m[..., None] * a * np.array(p["col"], np.float32) / 255
class Flash:
    def __init__(s, t0, d=0.22, k=0.22): s.t0, s.d, s.k = t0, d, k; EL.append(s)
    def draw(s, cv, t):
        u = (t - s.t0) / s.d
        if 0 <= u < 1: cv += (1 - cv) * s.k * (1 - u) ** 2
class QMarks:
    def __init__(s, y, t0, tout): s.y, s.t0, s.tout = y, t0, tout; EL.append(s)
    def draw(s, cv, t):
        if t < s.t0 or t >= s.tout + 0.1: return
        oa = 1 - cl((t - s.tout) / 0.1); sp_ = spr("?", ("M", 120, 900), YEL)
        for i, x in enumerate([420, 540, 660]):
            u = t - s.t0 - 0.12 * i
            if u < 0: continue
            b = abs(math.sin(u * 7.5)) * math.exp(-u * 1.2) * 34
            blit(cv, sp_, x, s.y - b, 0.55 + 0.45 * backout(u / 0.24), None, cl(u / 0.06) * oa, 8 * math.sin(u * 6 + i))
# =================== the script ===================
Y1, Y2, Y3 = 470, 590, 720
# 1 HOOK (0–4.0): small – large hierarchy, BILIK SOLAT! largest
Line([W("4", .206), W("BILIK", .32), W("TIDUR,", .64), W("4", 1.40), W("BILIK", 1.60), W("AIR", 1.84)], M(60, 800), 455, 3.88)
Line([W("SIAP", 2.62), W("ADA", 2.88)], M(92, 900), 562, 3.88)
hs = big("BILIK SOLAT!", 150); l = Line([W("BILIK", 3.00, YEL), W("SOLAT!", 3.28, YEL)], hs, 700, 3.88, anim="punch")
# 2 LOCATION (4.0–8.33)
Line([W("KALI", T(4.72)), W("NI", T(5.04)), W("KITA", T(5.28)), W("SINGGAH", T(5.52)), W("DI…", T(5.92))], SM, 540, 6.06)
lx = Line([W("Selising,", 6.16), W("Pasir", 6.80), W("Puteh", 7.20)], ("P", 70, 0), 540, 8.20)
lx.items = [(w, c, t, cx + 34, xl + 34) for w, c, t, cx, xl in lx.items]
Pin(lx.items[0][4] - 46, 552, 6.04, 8.20)
Line([W("KELANTAN", 7.60, YEL)], ("P", 44, 0), 625, 8.20, track=10)
# 3 KELUASAN (8.33–12.6): count-up lands on the spoken 'empat'
Line([W("RUMAH", 8.48), W("NI", 8.80), W("BERKELUASAN", 9.04)], SM, Y1, 12.48)
Count(612, 9.76, 11.60, 12.48, tunit=11.68)
# 4 RUANG TAMU (12.6–16.2)
Line([W("MASUK-MASUK", 12.64), W("JE…", 13.68)], SMB, 560, 14.02)
Line([W("BUKAN", 14.133), W("MAIN", 14.52)], SM, 450, 16.08)
Expand("LUAS", big("LUAS", 170), 588, 14.72, 14.95, 16.08)
Line([W("RUANG", 15.20), W("TAMU", 15.40), W("DIA!", 15.68)], SM, 728, 16.08)
# 5 SILING / CHANDELIER (16.2–19.03)
Line([W("CUBA", 16.307), W("TENGOK", 16.533), W("SILING", 16.76), W("TU…", 17.24)], SM, 520, 17.42)
Line([W("SIAP", 17.52)], SM, 300, 18.92)
Line([W("CHANDELIER", 17.80, YEL)], big("CHANDELIER", 130), 410, 18.92, anim="punch")
Line([W("LAGI!", 18.40)], SM, 520, 18.92)
Sparkle(17.80, 19.03, [(300, 760, 0.00, 13), (760, 820, 0.12, 10), (470, 1060, 0.25, 15), (640, 700, 0.36, 9), (380, 930, 0.48, 11), (720, 1030, 0.58, 13), (540, 880, 0.70, 10), (300, 1150, 0.82, 9)])
# 6 PANTUN (19.03–24.03): elegant italic serif, word fade-rise; comic pause with bouncing question marks
Line([W(w, t) for w, t in [("Nasi", 19.11), ("kerabu", 19.36), ("lauk", 19.84), ("solok", 20.08), ("lada,", 20.36)]], ("S", 66, 0), 470, 23.92, anim="rise")
Line([W(w, t) for w, t in [("rumah", 21.12), ("lagu", 21.44), ("ni", 21.76), ("berapa", 22.12), ("agaknya?", 22.40)]], ("S", 66, 0), 556, 23.92, anim="rise")
QMarks(690, 23.24, 23.92)
# 7 KITCHEN REVEAL (24.03–27.0)
Line([W("HAA…", T(23.28), YEL), W("YANG", T(24.08)), W("NI", T(24.24)), W("MESTI", T(24.52))], SM, 450, 26.90)
Line([W("ORANG", T(25.04)), W("RUMAH", T(25.28))], SM, 545, 26.90)
lk = Line([W("SUKA!", T(25.48), YEL)], big("SUKA!", 170), 680, 26.90); lk.fx = fx_wiggle
# 8 CABINETS / COUNTER (27.0–30.3)
Line([W("KABINET", T(26.23)), W("DAPUR", T(26.56))], SM, Y1, T(27.62))
Line([W("PENUH", T(26.96), YEL)], big("PENUH", 160), 600, T(27.62), anim="punch")
Line([W("SIAP", T(27.68)), W("ADA", T(27.92))], SM, Y1, 30.20)
Line([W("KAUNTER", T(28.12), YEL), W("SARAPAN", T(28.48), YEL)], big("KAUNTER SARAPAN", 120), 590, 30.20)
# 9 BILIK TIDUR (30.3–32.1): oversized EMPAT
Line([W("BILIK", T(29.52)), W("TIDUR", T(29.76)), W("ADA", T(30.24))], SM, 440, 32.0)
Line([W("EMPAT", T(30.56), YEL)], big("EMPAT", 250), 620, 32.0, anim="punch")
# 10 BILIK AIR (32.1–35.57): typewriter EMPAT!, then rain shower
Line([W("BILIK", T(31.352)), W("AIR", T(31.68)), W("PUN", T(32.0))], SM, 440, T(32.74))
le = Line([W("EMPAT!", T(32.2), YEL)], big("EMPAT!", 220), 610, T(32.74), anim="type"); le.type_dur = 0.36
Line([W("YANG", T(32.8)), W("NI", T(33.12)), W("SIAP", T(33.36))], SM, Y1, 35.47)
Line([W("RAIN", T(33.72), YEL), W("SHOWER", T(33.92), YEL)], big("RAIN SHOWER", 130), 595, 35.47)
# 11 TEASE (35.57–37.73)
Line([W("DAH", T(34.784)), W("BOLEH", T(34.88)), W("AGAK", T(35.12))], SM, 440, 37.62)
Line([W("HARGA", T(35.48)), W("DIA", T(35.68))], SM, 530, 37.62)
lq = Line([W("BERAPA?", T(36.08), YEL)], big("BERAPA?", 170), 665, 37.62); lq.fx = fx_wiggle
# 12 PRICE REVEAL (37.73–43.3): readable 3.4 s
Line([W("HARGA", T(36.48)), W("ASAS", T(36.88)), W("BERMULA", T(37.28))], ("P", 62, 0), 520, 42.86)
Line([W("RM384,000", T(38.08), YEL)], big("RM384,000", 200), 668, 42.86, anim="punch")
Flash(T(38.08)); Confetti(T(38.08))
# 13 CLOSING QUESTION (43.3–47.4)
Line([W("KORANG", T(40.72)), W("PALING", T(40.96)), W("SUKA", T(41.24))], M(64, 800), 648, 99)
lr = Line([W("RUANG", T(41.60), YEL), W("MANA?", T(41.84), YEL)], big("RUANG MANA?", 150), 776, 99); lr.fx = fx_pulse(46.4)
YG = np.arange(1920, dtype=np.float32)
BUMP = (np.exp(-0.5 * ((YG - 570) / 260) ** 2))[:, None, None]        # soft vertical gradient around the caption zone (no box)
def draw(canvas, t):
    if t < 46.9:                                                       # legibility: darken only as much as a bright background needs
        lum = float(canvas[300:850:8, 60:1020:8].mean())
        k = 0.30 * cl((lum - 0.50) / 0.35)
        if k > 0.005: canvas *= (1 - k * BUMP)
    for e in EL: e.draw(canvas, t)
    return np.clip(canvas, 0, 1)
