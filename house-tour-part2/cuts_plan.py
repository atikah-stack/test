#!/usr/bin/env python3
"""Part 2 smart-trim plan (source seconds of the original 6:59 take). Phase 2 report only - no video is cut yet.
REMOVE ranges are word-boundary based (Whisper large-v3 timings); boundaries are kept >= 0.2 s away from the
source take's own cuts so no stray frame flashes (the Part 1 01:55 lesson)."""
SRC_DUR = 418.86
SOURCE_CUTS = [35.86, 37.55, 46.90, 60.94, 94.38, 96.30, 142.56, 157.50, 185.97, 204.72, 290.03, 313.79, 351.64, 417.665]
REMOVE = [  # (start, end, what, category)
    (10.40, 14.70, "Siapa sebelum ni tengok video part 1, tak tengok lagi, boleh tengok dulu. Ni sambungnya dia.", "TRIM"),
    (82.55, 84.55, "Haa, maksudnya upgrade sampai ke atas.", "REMOVE"),
    (93.90, 97.60, "Haa, jom kita tengok dekat seterusnya pula jom. Okey, jom kita tengok pula.", "TRIM"),
    (138.40, 142.78, "Haa, (dari) kot ni, (sampai) kot ni, sepuluh kaki panjang dah. Dan", "TRIM"),
    (187.90, 194.75, "Sebab rumah ni, ni lah kegunaan eh, bina rumah atas tanah sendiri tuan-puan. Kita boleh buat ikut gaya kita. Haa,", "TRIM"),
    (198.60, 199.95, "yang terakhir ni,", "TRIM"),
    (202.75, 203.25, "(jeda)", "SMOOTH"),
    (231.25, 234.25, "Jadi, itulah yang Aisyah ulang banyak kali.", "TRIM"),
    (286.35, 289.25, "Bahagian tandas dia, tengok lah tuan-puan.", "TRIM"),
    (304.35, 307.35, "Ada bathtub. Dia punya mozek macam separas ceiling.", "TRIM"),
    (318.25, 320.35, "Kita tutup pintu. (jeda)", "TRIM"),
    (354.35, 356.35, "Sangat-sangat memenuhi lah.", "TRIM"),
    (363.35, 364.95, "Haa, dia tahu dah.", "TRIM"),
    (369.35, 373.25, "Memang betul-betul dibina mengikut cita rasa pelanggan, tuan-puan.", "TRIM"),
    (399.25, 403.25, "Saya review semua tu. Haa, daripada part 1 ni video, part 2.", "TRIM"),
    # 06:56.8-06:58.9 is the creator's own outro animation (grid lines -> B&W grain grid, Aisyah waves and walks out): kept whole
]
if __name__ == "__main__":
    for s, e, *_ in REMOVE:
        near = [c for c in SOURCE_CUTS if abs(c - s) < 0.2 or abs(c - e) < 0.2]
        assert not near or e == SRC_DUR, (s, e, near)
    cut = sum(e - s for s, e, *_ in REMOVE)
    print(f"removed {cut:.1f} s -> final {SRC_DUR - cut:.1f} s ({int((SRC_DUR - cut)//60)}:{(SRC_DUR - cut)%60:04.1f})")
    keep, t = [], 0.0
    for s, e, *_ in sorted(REMOVE):
        if s > t: keep.append((t, s))
        t = e
    if t < SRC_DUR: keep.append((t, SRC_DUR))
    print(len(keep), "kept passages /", len(keep) - 1, "edit points")
    for a, b in keep: print(f"  {int(a//60):02d}:{a%60:05.2f} - {int(b//60):02d}:{b%60:05.2f}")
