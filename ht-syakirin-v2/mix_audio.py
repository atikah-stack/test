#!/usr/bin/env python3
"""Final audio for HT_Syakirin_Final.
Dialogue: main.mov audio (1x). Tour: main.mov is silent after 0:27, so clean room sound comes from the original iPhone
recording of the same take (correlation 0.9999 at +3.880 s), used only where picture runs at natural speed. 48 kHz stereo.
- Intro dialogue: continuous, 1x, cleaned (HPF, light denoise, gentle comp).
- Tour: original sound only where picture runs at exactly 1x (no pitch change, no sped footsteps),
  80 ms crossfades, over a continuous clean room-tone bed taken from the same house.
- SFX (Pixabay licence, HyperFrames bundle): soft whoosh on main tour transitions, one pop on price.
Writes work/mix_pre.wav; loudness is set afterwards (two-pass loudnorm -> -15 LUFS, TP -1)."""
import sys, json, subprocess
sys.path.insert(0, '/tmp/claude-0/s/224897827119/scratchpad/pylib')
import numpy as np, wave
from edl import CLIPS

SR = 48000; OFF = 3.880
SFX = '/root/.claude/plugins/cache/hyperframes/hyperframes/0.10.82/media-use/audio/assets/sfx/'

def dec(path, af=None, ss=None):
    cmd = ['ffmpeg', '-nostdin', '-v', 'error']
    if ss is not None: cmd += ['-ss', str(ss)]
    cmd += ['-i', path, '-ac', '2', '-ar', str(SR)] + (['-af', af] if af else []) + ['-f', 'f32le', '-']
    return np.frombuffer(subprocess.run(cmd, capture_output=True, check=True).stdout, np.float32).reshape(-1, 2).copy()

m = json.load(open('work/map.json')); clips = {c['id']: c for c in m['clips']}
N = int(round(m['total'] * SR)) + SR
out = np.zeros((N, 2), np.float32)

orig = dec('../house-tour-syakirin/assets/src/IMG_original.mov',
           'highpass=f=80,afftdn=nf=-30:nt=w,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=200')
tour = dec('../house-tour-syakirin/assets/src/IMG_original.mov',
           'highpass=f=150,adeclick,afftdn=nf=-25:nt=w,lowpass=f=12000')
def srct(a, b): return tour[int(round((a + OFF) * SR)):int(round((b + OFF) * SR))]
def src(a, b):  # standard1 time -> original audio samples
    return orig[int(round((a + OFF) * SR)):int(round((b + OFF) * SR))]
def fade(x, fi=0.08, fo=0.08):
    x = x.copy(); n1, n2 = int(fi * SR), int(fo * SR)
    if n1: x[:n1] *= np.linspace(0, 1, n1)[:, None]
    if n2: x[-n2:] *= np.linspace(1, 0, n2)[:, None]
    return x
def put(x, t, g=1.0, dst=None):
    dst = out if dst is None else dst
    i = int(round(t * SR)); j = min(i + len(x), N); dst[i:j] += x[:j - i] * g

# 1) intro dialogue: one continuous piece (picture inserts don't touch audio)
intro_end = clips['intro_b']['out_out']
dlg = dec('assets/src/main.mov', 'highpass=f=80,afftdn=nf=-30:nt=w,acompressor=threshold=-20dB:ratio=2.2:attack=8:release=200')
x = dlg[int(0.05 * SR):int((0.05 + intro_end + 0.04) * SR)]
put(fade(x, 0.01, 0.12), 0.0)

# 2) tour: room-tone bed + 1x original
TOUR0 = clips['price']['out_in']
quiet = srct(103.2, 107.0)                       # stor, nobody speaking
rms = np.sqrt((quiet ** 2).mean()); quiet = quiet / (rms + 1e-9) * 10 ** (-52 / 20)
bed = np.zeros((N, 2), np.float32); L, X = len(quiet), int(0.5 * SR); pos = int(TOUR0 * SR)
while pos < N:
    seg = quiet.copy(); seg[:X] *= np.linspace(0, 1, X)[:, None]; seg[-X:] *= np.linspace(1, 0, X)[:, None]
    j = min(pos + L, N); bed[pos:j] += seg[:j - pos]; pos += L - X
bed[int(TOUR0 * SR):int(TOUR0 * SR) + SR] *= np.linspace(0, 1, SR)[:, None]

FR = m['fps']; frames = m['frames']
runs = []  # contiguous output frame runs at exactly 1x
for c in m['clips']:
    if c['id'] in ('intro_a', 'ins_A', 'ins_C', 'intro_b', 'price', 'ins_B'): continue
    f0, n = c['f0'], c['n']; st = None
    for k in range(n - 1):
        d = frames[f0 + k + 1][1] - frames[f0 + k][1]
        one = abs(d - 1 / FR) < 0.004
        if one and st is None: st = k
        if (not one or k == n - 2) and st is not None:
            e = k + (1 if one else 0)
            if e - st >= 15: runs.append((f0 + st, f0 + e))
            st = None
amb = np.zeros((N, 2), np.float32)
duck = np.ones(N, np.float32)
for a, b in runs:
    s0 = frames[a][1]; s1 = frames[b][1]; t0 = a / FR
    x = fade(srct(s0, s1), 0.08, 0.08); put(x, t0, 1.0, amb)
    i, j = int(t0 * SR), int(t0 * SR) + len(x)
    duck[i:j] = np.minimum(duck[i:j], 0.35)
duck = np.convolve(duck, np.ones(4800) / 4800, 'same').astype(np.float32)
amb += bed * duck[:, None]
fx = np.zeros((N, 2), np.float32)

# 3) SFX
whoosh = dec(SFX + 'whoosh-short.mp3'); pop = dec(SFX + 'pop.mp3')
mc = clips['main']; srcs = [frames[mc['f0'] + k][1] for k in range(mc['n'])]
import bisect
t_in = (mc['f0'] + bisect.bisect_left(srcs, 53.9)) / m['fps']   # stepping through D1 into the house
cuts = [t_in]
for t in cuts: put(whoosh, max(t - 0.25, 0), 1.0, fx)
put(pop, TOUR0 + 0.30, 1.0, fx)
# tail fade
fx_pk = {'whoosh': float(np.abs(whoosh).max()), 'pop': float(np.abs(pop).max())}
for name, x in (('dlg', out), ('amb', amb), ('fx', fx)):
    x[int((m['total'] - 0.6) * SR):int(m['total'] * SR)] *= np.linspace(1, 0, int(0.6 * SR))[:, None]
    x = x[:int(round(m['total'] * SR))]
    w = wave.open(f'work/stem_{name}.wav', 'wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
    w.writeframes((np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()); w.close()
print('sfx peaks', fx_pk)
json.dump({'runs_1x': [[a / FR, b / FR, frames[a][1], frames[b][1]] for a, b in runs], 'whoosh': cuts, 'pop': TOUR0 + 0.3},
          open('work/audio_log.json', 'w'), indent=1)
print('runs', len(runs), 'whoosh', [round(c, 2) for c in cuts])
