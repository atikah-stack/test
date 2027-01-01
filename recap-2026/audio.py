#!/usr/bin/env python3
"""Audio mix for recap: music + original ambience + soft SFX, numpy mixing at 48k."""
import subprocess, json, numpy as np, sys
S = '/tmp/claude-0/s/406360602281/scratchpad/recap'
SFX = '/home/user/test/lot-kg-wek/assets/sfx'
SR = 48000
TOTAL = 64.0
N = int(TOTAL * SR)

def load(path, ss=None, t=None):
    cmd = ['ffmpeg', '-v', 'error']
    if ss is not None: cmd += ['-ss', str(ss)]
    if t is not None: cmd += ['-t', str(t)]
    cmd += ['-i', path, '-ac', '2', '-ar', str(SR), '-f', 'f32le', '-']
    a = np.frombuffer(subprocess.run(cmd, capture_output=True).stdout, np.float32).copy()
    return a.reshape(-1, 2)

mix = np.zeros((N, 2), np.float32)
def place(buf, t, gain=1.0, fin=0.0, fout=0.0):
    buf = buf.copy() * gain
    n = len(buf)
    if fin > 0:
        k = min(n, int(fin * SR)); buf[:k] *= np.linspace(0, 1, k)[:, None]
    if fout > 0:
        k = min(n, int(fout * SR)); buf[n - k:] *= np.linspace(1, 0, k)[:, None]
    i0 = int(t * SR)
    if i0 < 0:
        buf = buf[-i0:]; i0 = 0
    i1 = min(N, i0 + len(buf))
    mix[i0:i1] += buf[:i1 - i0]

def db(x): return 10 ** (x / 20)

# music, offset 1.0s, duck under Team Building speech
mus = load(f'{S}/assets/music.mp3')
env = np.ones(len(mus), np.float32)
def duck(a, b, lvl):
    ia, ib = int((a - 1.0) * SR), int((b - 1.0) * SR)
    r = int(0.3 * SR)
    env[ia - r:ia] = np.minimum(env[ia - r:ia], np.linspace(1, lvl, r))
    env[ia:ib] = np.minimum(env[ia:ib], lvl)
    env[ib:ib + r] = np.minimum(env[ib:ib + r], np.linspace(lvl, 1, r))
duck(34.45, 37.2, db(-9))
place(mus * env[:, None], 1.0, db(-3), fin=0.4)

# original ambience of each video shot
shots = json.load(open(f'{S}/shots.json'))
for sh in shots:
    if sh['kind'] != 'v':
        continue
    t0 = sh['start'] - 0.35 if sh['name'] != 'A1' else 0.9
    t1 = sh['end'] + 0.35
    ss = sh['vin'] + (t0 - (sh['start'] - 0.35))
    a = load(f"{S}/hi/{sh['src']}", ss=max(0, ss), t=t1 - t0)
    g = sh['amb']
    if sh['name'] == 'E1':
        a = a * db(0)  # speech kept clear
    # highpass-ish: remove DC / rumble
    a = a - np.convolve(a[:, 0], np.ones(400) / 400, 'same')[:, None] * 0
    rms = np.sqrt((a ** 2).mean()) + 1e-6
    target = db(-30) if sh['name'] != 'E1' else db(-20)
    place(a * (target / rms), t0, 1.0 if sh['name'] != 'E1' else 1.0, fin=0.25, fout=0.3)

def sfx(name, t, gain_db, path=None):
    place(load(path or f'{SFX}/{name}.mp3'), t, db(gain_db))

# opening projector start
place(load(f'{S}/assets/projector.mp3'), 0.0, db(-12), fout=1.5)
shutter = f'{S}/assets/shutter.mp3'
# shutter clicks on each strip arrival (not montage/full)
for sh in shots:
    n = sh['name']
    if n.startswith('M') or n == 'A1':
        continue
    sfx(None, sh['start'] + 0.28, -17, path=shutter)
sfx(None, 1.2, -14, path=shutter)
# soft whooshes on scrolls between windows
for sh in shots[1:]:
    if sh['name'].startswith('M'):
        continue
    sfx('whoosh-short', sh['start'] - 0.3, -24)
# zoom into full-screen shots
for tz in (10.9, 17.8, 27.6, 45.55):
    sfx('whoosh-cinematic', tz - 0.15, -22)
# title card
sfx('sparkle', 4.75, -20)
sfx('impact-bass-1', 4.95, -24)
# montage: projector flutter + riser
place(load(f'{S}/assets/projector.mp3', ss=1.5, t=2.2), 55.6, db(-14), fin=0.3, fout=0.5)
riser = load(f'{SFX}/riser.mp3')
place(riser[-int(2.6 * SR):], 57.45 - 2.6, db(-22), fin=0.8, fout=0.15)
sfx('sparkle', 57.5, -18)
# end logo chime
sfx(None, 60.4, -16, path='/home/user/test/hook-kolam/assets/audio/chime.mp3')

# fade end
k = int(1.2 * SR); mix[N - k:] *= np.linspace(1, 0, k)[:, None]
out = f'{S}/mix_raw.wav'
subprocess.run(['ffmpeg', '-v', 'error', '-y', '-f', 'f32le', '-ar', str(SR), '-ac', '2', '-i', '-',
                '-af', 'loudnorm=I=-14:TP=-1.5:LRA=11', '-ar', str(SR), f'{S}/mix.wav'],
               input=np.clip(mix, -4, 4).astype(np.float32).tobytes())
print('ok')
