import sys, numpy as np, wave
sys.path.insert(0, "/tmp/claude-0/s/472480194831/scratchpad/pylib")
import av
def rd(p):
    c = av.open(p); fr = [f.to_ndarray() for f in c.decode(audio=0)]; a = np.concatenate(fr, 1); a = a.astype(np.float64) / (32768.0 if a.dtype == np.int16 else 1.0)
    return a.T if a.shape[0] <= 2 else a
vo, mu, sx = rd("vo_p.wav"), rd("music.wav"), rd("sfx.wav"); duck = np.load("duck.npy").astype(np.float64)
n = min(len(vo), len(mu), len(sx), len(duck)); vo = vo[:n]; vo = np.repeat(vo, 2, 1) if vo.shape[1] == 1 else vo
LV, LM, LS = map(float, sys.argv[1:4])
gm = 10 ** ((LV - 9.0 - LM) / 20); gs = 10 ** ((LV - 13.0 - LS) / 20)
mix = vo + mu[:n] * gm * duck[:n, None] + sx[:n] * gs
w = wave.open("pre_mix.wav", "wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(48000)
pk = np.max(np.abs(mix)); mix = mix / pk * 0.89 if pk > 0.89 else mix
w.writeframes((np.clip(mix, -1, 1) * 32767).astype(np.int16).tobytes()); w.close(); print("gm", round(20*np.log10(gm),1), "gs", round(20*np.log10(gs),1), "peak", round(pk, 3))
