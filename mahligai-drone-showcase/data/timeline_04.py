# REVISI 04 — Cikgu Sharifah. Susunan visual BAHARU (bukan susunan Raya), 30.00 s @ 25 fps, SFX sahaja.
# 0-25 s rakaman dron asal dengan lengkung kelajuan tersuai; 25-30 s foto penyerahan kunci (penutup).
import numpy as np, sys; sys.path.insert(0, 'data')
from timeline import FPS, SRC, NF, base, solve, speed, src_time
DUR = 30.0; PHOTO_T0 = 25.0; REVEAL = 13.00
SEG = [
 ('A', 'C8669698', 0.00, 5.00, 0.00, 5.40, False, [(0, 1.0), (0.5, 1.15), (1, 1.0)]),                          # 01 sindiran: konteks kampung, rumah jauh & kecil
 ('B', 'C6A86F1B', 5.00, 7.00, 5.00, 2.06, False, [(0, 1.0), (1, 1.0)]),                                         # 02 EH, SIAPA CAKAP?!: porch depan + punch-in
 ('C', 'EB095D05', 7.00, 10.00, 5.40, 3.80, False, [(0, 2.2), (0.30, 1.0), (1, 1.0)]),                           # 03 Ni, Cikgu Sharifah…: porch & pintu utama
 ('D', '84DCBF4A', 10.00, 13.00, 0.00, 5.40, False, [(0, 1.0), (0.45, 1.0), (0.80, 2.2), (1, 5.0)]),             # 04 dron naik & memecut ke pendedahan
 ('E', '02CAB7C5', 13.00, 17.00, 0.06, 4.34, False, [(0, 1.6), (0.20, 1.0), (1, 1.0)]),                          # 04 pendedahan atas-bawah (hentaman 13.00)
 ('F', '88972FAB', 17.00, 20.20, 0.04, 8.80, False, [(0, 4.0), (0.20, 1.0), (0.50, 1.0), (0.80, 6.0), (1, 3.0)]), # 05 syot wira pepenjuru
 ('G', 'C8669698', 20.20, 22.60, 5.60, 9.06, False, [(0, 3.0), (0.40, 6.0), (0.80, 2.5), (1, 1.0)]),             # 05 terjunan ke fasad
 ('H', 'EB095D05', 22.60, 25.00, 0.00, 3.60, False, [(0, 3.0), (0.30, 1.0), (1, 1.0)])]                          # 05 fly-by sisi, mendap 1.0x
def seg_at(t):
    for s in SEG:
        if s[2] <= t < s[3]: return s
    return None                                                                                                    # >= 25.00: foto
if __name__ == '__main__':
    for s in SEG:
        lam = solve(s); a = src_time(s, s[2]); b = src_time(s, s[3] - 1e-6); D = s[3] - s[2]
        u = np.linspace(0, 1, 2000); v = 1 + lam * (base(s[7], u) - 1)
        print(f"{s[0]} {s[1]} out {s[2]:5.2f}-{s[3]:5.2f} | sumber {a:6.3f}->{b:6.3f} (ada {NF[s[1]]/FPS:5.2f}) | min {v.min():.2f}x puncak {v.max():.2f}x | "
              + ' '.join(f"{s[2]+uk*D:.2f}={1+lam*(vk-1):.2f}x" for uk, vk in s[7]))
