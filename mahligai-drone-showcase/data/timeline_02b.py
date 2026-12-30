# REV02B — garis masa 30.00 s @ 25 fps. Pendedahan dua peringkat:
#   12.88-15.00 atas-bawah (02CAB7C5) -> POTONGAN KERAS pada hentaman sebenar 15.00 (bass -47 -> -22 dB, puncak 15.02; disahkan 10 ms)
#   -> syot wira pepenjuru (88972FAB). Potongan lain pada onset bass sebenar: 19.48, 23.04 (dekat 19.50 / 23.00 yang dicadangkan).
import numpy as np, sys; sys.path.insert(0, 'data')
from timeline import FPS, SRC, NF, base, solve, speed, src_time
DUR = 30.0; IMPACT = 15.00
SEG = [
 ('A', 'C6A86F1B', 0.00, 6.17, 0.00, 6.60, False, [(0, 1.0), (0.5, 1.15), (1, 1.0)]),
 ('B', 'EB095D05', 6.17, 8.50, 9.90, None, False, [(0, 1.0), (1, 1.0)]),
 ('C', '84DCBF4A', 8.50, 12.88, 0.00, 5.40, False, [(0, 1.0), (0.66, 1.0), (0.88, 2.0), (1, 6.0)]),                 # ease-in ekspresif ke hentaman
 ('D', '02CAB7C5', 12.88, 15.00, 0.06, 4.34, False, [(0, 1.0), (0.38, 1.0), (0.78, 3.0), (1, 5.5)]),                 # dedah perlahan -> pecut ke potongan
 ('E', '88972FAB', 15.00, 19.48, 0.00, 9.04, False, [(0, 1.0), (0.24, 1.0), (0.50, 5.5), (0.72, 1.0), (0.90, 1.0), (1, 2.2)]),  # wira: tahan 1.0x pada hentaman
 ('F', 'EB095D05', 19.48, 23.04, 0.00, 5.10, False, [(0, 2.6), (0.18, 1.0), (0.56, 1.0), (0.80, 4.0), (1, 1.2)]),      # fly-by sisi
 ('G', 'EB095D05', 23.04, 26.31, 5.40, 4.46, False, [(0, 3.0), (0.20, 1.0), (0.64, 1.0), (0.82, 2.6), (1, 1.0)]),      # fasad & porch (sumber 5.40-9.86)
 ('H', 'C8669698', 26.31, 30.00, 14.68, 12.40, True, [(0, 1.0), (0.12, 2.0), (0.30, 4.5), (0.48, 6.0), (0.74, 3.0), (1, 1.0)])]
def seg_at(t):
    for s in SEG:
        if s[2] <= t < s[3]: return s
    return SEG[-1]
if __name__ == '__main__':
    for s in SEG:
        lam = solve(s); a = src_time(s, s[2]); b = src_time(s, s[3] - 1e-6); D = s[3] - s[2]
        u = np.linspace(0, 1, 2000); v = 1 + lam * (base(s[7], u) - 1); acc = np.abs(np.diff(v)).max() / (D / 2000)
        print(f"{s[0]} {s[1]} out {s[2]:5.2f}-{s[3]:5.2f} | sumber {a:6.3f}->{b:6.3f} (ada {NF[s[1]]/FPS:5.2f}) | min {v.min():.2f}x puncak {v.max():.2f}x | maks dv/dt {acc:4.1f}/s | "
              + ' '.join(f"{s[2]+uk*D:.2f}={1+lam*(vk-1):.2f}x" for uk, vk in s[7]))
