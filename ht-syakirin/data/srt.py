"""Jana HT_SYAKIRIN_TRANSCRIPT.srt dan HT_SYAKIRIN_ROOM_LABELS.srt (label bilik TIDAK dibakar dalam video)."""
import sys, numpy as np; sys.path.insert(0, 'data'); import plan as P, render as R
def ts(t):
    ms = int(round(t * 1000)); return f'{ms//3600000:02d}:{ms//60000%60:02d}:{ms//1000%60:02d},{ms%1000:03d}'
def write(path, rows):
    with open(path, 'w', encoding='utf-8') as f:
        for i, (a, b, s) in enumerate(rows, 1): f.write(f'{i}\n{ts(a)} --> {ts(b)}\n{s}\n\n')
# Transkrip: teks disahkan 100% sepadan audio (Whisper large-v3) ; masa rujukan brief disahkan dengan peta tenaga 50 ms.
TR = [(0.00, 1.88, 'Kayu cengal ukiran lama,'), (1.92, 4.40, 'dipadan kaca, nampak bergaya.'), (4.50, 6.68, 'Usahlah segan, marilah bersama,'),
      (6.83, 9.73, 'kita meninjau segenap ruangnya.'), (9.96, 11.89, 'Tuan-puan, di belakang Aisyah ketika ini,'),
      (12.10, 14.23, 'tersergam indah banglo yang berkonsepkan'), (14.24, 15.65, 'Modern Traditional,'), (15.95, 17.11, 'yang berkeluasan'),
      (17.12, 19.99, 'dua ribu seratus lapan puluh tujuh kaki persegi,'), (20.00, 21.27, 'ada empat bilik tidur'),
      (21.28, 22.88, 'dan juga tiga bilik air.'), (23.20, 24.28, 'Apa tunggu lagi?'), (24.37, 25.62, 'Jom kita house tour!')]
def out_t(s):
    if s <= P.DIALOG_END: return s
    return (R.NA + int(np.searchsorted(R.TOUR, s))) / R.FPS
rooms = []
for s0, s1, name, size in P.ROOMS:
    a, b = out_t(s0), out_t(s1); rooms.append((a + 0.2, b - 0.1, f'{name} — {size}'))
if __name__ == '__main__':
    write('deliverables/HT_SYAKIRIN_TRANSCRIPT.srt', TR); write('deliverables/HT_SYAKIRIN_ROOM_LABELS.srt', rooms)
    for r in rooms: print(f'{r[0]:7.2f}-{r[1]:7.2f} {r[2]}')
