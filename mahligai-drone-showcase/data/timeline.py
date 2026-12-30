# Garis masa 30.00 s @ 25 fps (750 bingkai). Muzik 120 BPM: setiap potongan jatuh tepat pada ketukan (grid 0.5 s).
# Lengkung kelajuan: kunci kelajuan (kedudukan u 0..1 dalam segmen, kelajuan) disambung dengan lengkung Bezier ease-in/out
# (smoothstep), kemudian lebihan di atas 1.0x diskalakan (lam) supaya penggunaan bingkai sumber tepat seperti sasaran.
import numpy as np
FPS = 25; DUR = 30.0
SRC = {'C6A86F1B': 'copy_C6A86F1B-B4E8-4FC4-8F6C-4203C490670D.mov', '84DCBF4A': 'copy_84DCBF4A-B977-4F08-A298-B93934D2253A.mov',
       '02CAB7C5': 'copy_02CAB7C5-D3CF-4F69-AFDB-267DE8A43928.mov', '88972FAB': 'copy_88972FAB-56F5-456F-B64E-436550E4C229.mov',
       'EB095D05': 'copy_EB095D05-B7AF-48EB-A4E1-366D77753A95.mov', 'C8669698': 'copy_C8669698-9875-43F2-BDBE-A6F86C51E3F8.mov'}
NF = {'C6A86F1B': 178, '84DCBF4A': 136, '02CAB7C5': 111, '88972FAB': 227, 'EB095D05': 306, 'C8669698': 368}
# (nama, klip, o0, o1, src0, penggunaan sumber sasaran (s) atau None=ikut lengkung, terbalik, kunci [(u, v)])
SEG = [
 ('A', 'C6A86F1B', 0.0, 5.0, 0.00, None, False, [(0, 1.0), (0.55, 1.3), (1, 1.0)]),
 ('B', '84DCBF4A', 5.0, 9.0, 0.00, 5.36, False, [(0, 1.0), (0.50, 1.0), (0.62, 1.2), (0.84, 2.5), (1, 4.0)]),
 ('C', '02CAB7C5', 9.0, 13.0, 0.06, 4.30, False, [(0, 1.5), (0.22, 1.0), (1, 1.0)]),
 ('D', '88972FAB', 13.0, 19.5, 0.04, 9.00, False, [(0, 4.0), (0.12, 2.0), (0.26, 1.0), (0.80, 1.0), (1, 3.0)]),
 ('E', 'EB095D05', 19.5, 26.0, 1.60, 10.58, False, [(0, 3.0), (0.16, 1.0), (0.40, 1.0), (0.62, 2.5), (0.84, 1.0), (1, 1.0)]),
 ('F', 'C8669698', 26.0, 30.0, 14.68, 13.20, True, [(0, 1.0), (0.12, 2.0), (0.30, 4.0), (0.48, 6.0), (0.74, 3.0), (1, 1.0)])]
def ss(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def base(K, u):
    u = np.asarray(u, float); v = np.full_like(u, K[0][1])
    for (u0, v0), (u1, v1) in zip(K[:-1], K[1:]):
        m = (u >= u0) & (u <= u1); v[m] = v0 + (v1 - v0) * ss((u[m] - u0) / (u1 - u0))
    return v
def solve(seg):
    n, c, o0, o1, s0, tgt, rev, K = seg; D = o1 - o0; N = 4000; u = (np.arange(N) + 0.5) / N; b = base(K, u)
    if tgt is None: lam = 1.0
    else:                                                   # D * mean(1 + lam*(b-1)) = tgt
        lam = (tgt / D - 1) / max(1e-9, np.mean(b - 1))
    return lam
def speed(seg, t):
    lam = solve(seg); n, c, o0, o1, s0, tgt, rev, K = seg; u = (t - o0) / (o1 - o0)
    return 1 + lam * (base(K, [u])[0] - 1)
def src_time(seg, t):
    """masa sumber (s) bagi masa output t dalam segmen — kamiran berangka lengkung kelajuan"""
    lam = solve(seg); n, c, o0, o1, s0, tgt, rev, K = seg; D = o1 - o0; u = np.clip((t - o0) / D, 0, 1)
    M = 2000; uu = np.linspace(0, u, M); vv = 1 + lam * (base(K, uu) - 1); I = np.trapezoid(vv, uu) * D
    return s0 - I if rev else s0 + I
def seg_at(t):
    for s in SEG:
        if s[2] <= t < s[3]: return s
    return SEG[-1]
if __name__ == '__main__':
    for s in SEG:
        lam = solve(s); a = src_time(s, s[2]); b = src_time(s, s[3] - 1e-6); D = s[3] - s[2]
        u = np.linspace(0, 1, 400); v = 1 + lam * (base(s[7], u) - 1)
        print(f"{s[0]} {s[1]} out {s[2]:5.2f}-{s[3]:5.2f} | sumber {a:6.3f}->{b:6.3f} (guna {abs(b-a):5.2f} s / ada {s[1] and NF[s[1]]/FPS:5.2f}) | "
              f"lam {lam:.3f} | min {v.min():.2f}x puncak {v.max():.2f}x | kunci: " + ' '.join(f"{s[2]+uk*D:.2f}s={1+lam*(vk-1):.2f}x" for uk, vk in s[7]))
