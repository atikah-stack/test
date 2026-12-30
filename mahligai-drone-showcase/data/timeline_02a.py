# Revisi 02A (Raya) — garis masa 30.00 s @ 25 fps, diselaraskan dengan muzik Raya yang dibekalkan (±136 BPM).
# Penanda pengguna: 0.00 / 3.93 / 6.17 / 8.50 / 12.88 / 26.31. Hentaman bass terkuat lagu (selepas rehat bass 13.7-14.9) = 15.03.
# Potongan dalam montaj jatuh pada onset bass sebenar lagu: 16.83, 21.76. Penyelesai kelajuan dikongsi dengan timeline.py.
import numpy as np, sys; sys.path.insert(0, 'data')
from timeline import FPS, SRC, NF, base, solve, speed, src_time
DUR = 30.0; IMPACT = 15.03
SEG = [
 ('A', 'C6A86F1B', 0.00, 6.17, 0.00, 6.60, False, [(0, 1.0), (0.5, 1.15), (1, 1.0)]),                       # sindiran: depan, panjang tersembunyi
 ('B', 'EB095D05', 6.17, 8.50, 9.90, None, False, [(0, 1.0), (1, 1.0)]),                                       # "Ada je…": porch depan, 1.0x
 ('C', '84DCBF4A', 8.50, 12.88, 0.00, 5.38, False, [(0, 1.0), (0.45, 1.0), (0.70, 1.4), (0.90, 2.6), (1, 4.0)]),  # punchline: pecutan ke hentaman
 ('D', '02CAB7C5', 12.88, 16.83, 0.06, 4.30, False, [(0, 1.0), (0.50, 1.0), (0.56, 2.2), (0.70, 1.0), (0.92, 1.0), (1, 1.6)]),
 ('E', '88972FAB', 16.83, 21.76, 0.04, 9.00, False, [(0, 4.5), (0.12, 2.0), (0.24, 1.0), (0.66, 1.0), (0.88, 5.0), (1, 3.0)]),
 ('F', 'EB095D05', 21.76, 26.31, 1.60, 8.28, False, [(0, 3.0), (0.16, 1.0), (0.42, 1.0), (0.64, 3.5), (0.84, 1.0), (1, 1.0)]),
 ('G', 'C8669698', 26.31, 30.00, 14.68, 12.40, True, [(0, 1.0), (0.12, 2.0), (0.30, 4.5), (0.48, 6.0), (0.74, 3.0), (1, 1.0)])]
def seg_at(t):
    for s in SEG:
        if s[2] <= t < s[3]: return s
    return SEG[-1]
if __name__ == '__main__':
    for s in SEG:
        lam = solve(s); a = src_time(s, s[2]); b = src_time(s, s[3] - 1e-6); D = s[3] - s[2]
        u = np.linspace(0, 1, 400); v = 1 + lam * (base(s[7], u) - 1)
        print(f"{s[0]} {s[1]} out {s[2]:5.2f}-{s[3]:5.2f} | sumber {a:6.3f}->{b:6.3f} (ada {NF[s[1]]/FPS:5.2f}) | min {v.min():.2f}x puncak {v.max():.2f}x | "
              + ' '.join(f"{s[2]+uk*D:.2f}s={1+lam*(vk-1):.2f}x" for uk, vk in s[7]))
