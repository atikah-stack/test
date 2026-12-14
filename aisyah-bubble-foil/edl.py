# Aisyah - Aluminium Bubble Foil: Clean Cut Preview (fasa 1).
# Sumber: raw original (baca sahaja). Titik potongan = sempadan bingkai 25 fps di dalam jeda sebenar waveform.
# Tiada teks, subtitle, muzik, SFX, grafik, grading, intro/outro atau logo.
import subprocess, json, glob

SRC = glob.glob('assets/src/*.mov')[0]
FPS = 25

# (source_in, source_out, label, dialog disahkan, catatan)
PIECES = [
    (43.98, 49.24, 'HOOK', 'Ha, dinding kita boleh pasang bata merah, tapi ramai orang tak tahu, adalah melalui atap.',
     'Dipindah ke depan sebagai hook (asal 00:44). Potong selepas "bumbung" pada dip -61 dB.'),
    (0.48, 12.52, 'INTRO', 'Haa ni, tengok ni, gapo dio ni? Aluminium Bubble Foil, tuan-puan. Hok mano-mano nak bina rumah, '
     'takde siap lagi tu, belum terlambat eh.',
     'Close-up foil, kamera swing ke Aisyah. Buang 0.48 s dead air awal. Jeda 0.96 s semasa kamera bergerak DIKEKALKAN '
     '(memotongnya menyebabkan swing kamera melompat).'),
    (12.96, 15.56, 'TIPS', 'Tips bina rumah hok tak nak rasa panas.',
     'Jeda 0.83 s dipendekkan ke 0.39 s.'),
    (22.48, 42.56, 'ATAP+FOIL', 'Atap ni pun, dio membuatkan macam panas jugak rumah. Boleh letak hok ni. Kalau ada bajet, '
     'boleh pasang lah ke seluruh area. Tengok ni, alik ni penuh doh. Haa ni jadinya, panas daripada luar tu, dio boleh '
     'pantul ke balik. Sedikit sebanyak boleh kurangkan panas, dale rumah tuan-puan, melalui...',
     'Ayat bata merah pertama (15.87-22.17) dibuang: diulang dengan lebih jelas dalam hook.'),
    (43.32, 43.98, 'BUMBUNG', '...bumbung.', 'Jeda tersangkut 1.11 s sebelum "bumbung" dipendekkan ke 0.35 s.'),
    (58.92, 60.04, 'NASIHAT-1', 'Pasang sekali dah,', 'Buang "Ha iaitu dengan pasangnya benda ni. Jadi berapa ringgit... kena kira-kira dulu. Tapi" (49.24-58.92).'),
    (61.00, 76.72, 'NASIHAT-2+DEMO', 'time buat rumah, insyaAllah boleh kurangkan panas rumah tuan-puan. Ni tips deh, sapo nak buat '
     'rumah, jangan tinggal pasal benda ni. Tunjuk sikit. Haa ni, comel, komplit. Kita pasang sebelum pasang atap deh.',
     'Buang pengulangan tersangkut "time aa" (60.03-60.99). Demo pan ke foil dikekalkan penuh. "Okey, beres" (76.92) dibuang.'),
]

_PTS = None
def pts():
    global _PTS
    if _PTS is None:
        o = subprocess.run(['ffprobe', '-v', 'error', '-select_streams', 'v', '-show_entries', 'frame=pts_time', '-of', 'csv=p=0', SRC],
                           capture_output=True, text=True).stdout
        _PTS = [float(x.strip(',')) for x in o.split() if x.strip(',')]
    return _PTS
# Masa bingkai sumber tidak tepat 0.04 s (bingkai akhir 77.592 s, bukan 77.56 s): pilih bingkai ikut PTS sebenar,
# dan audio dipotong pada PTS bingkai itu supaya lip-sync tepat dalam setiap kepingan.
def fr(t):
    p = pts(); return min(range(len(p)), key=lambda i: abs(p[i] - t))
def ptime(i): return pts()[i]
PIECE_GAIN = {'BUMBUNG': -2.5, 'NASIHAT-1': -3.0}   # dua kepingan ini 6-7 dB lebih kuat dalam rakaman asal -> diselaraskan, penekanan semula jadi masih ada
AFFTDN_LAT = 0.025   # afftdn menangguhkan audio tepat 25.0 ms (diukur) -> dikompensasi

def build(out):
    # Pembersihan audio (pada mono, kemudian stereo dwi-mono): hingar rendah ringan, kejelasan semula jadi.
    clean = ('pan=mono|c0=c0,highpass=f=80:p=2,afftdn=nr=8:nf=-58:tn=1,'
             'equalizer=f=220:t=q:w=1.0:g=-2,equalizer=f=3200:t=q:w=1.2:g=2,'
             'acompressor=threshold=-26dB:ratio=2.2:attack=12:release=180:makeup=2,aresample=48000,'
             f'atrim=start={AFFTDN_LAT},asetpts=PTS-STARTPTS')
    fc = [f'[0:a]{clean},asplit={len(PIECES)}' + ''.join(f'[a{i}]' for i in range(len(PIECES))) + ';',
          f'[0:v]split={len(PIECES)}' + ''.join(f'[v{i}]' for i in range(len(PIECES))) + ';']
    cat = ''
    for i, (a, b, *_ ) in enumerate(PIECES):
        f0, f1 = fr(a), fr(b); d = (f1 - f0) / FPS
        fc.append(f'[v{i}]trim=start_frame={f0}:end_frame={f1},setpts=N/({FPS}*TB)[V{i}];')
        # Audio = tempoh SEBENAR bingkai sumber (PTS f0 .. PTS f1, sumber ~24.99 fps), dilaras ke tepat d saat
        # dengan atempo (~0.04%, tidak kedengaran) supaya lip-sync kekal tepat sepanjang setiap kepingan.
        s0, s1 = ptime(f0), ptime(f1); tempo = (s1 - s0) / d
        fc.append(f'[a{i}]atrim=start={s0:.6f}:end={s1:.6f},asetpts=PTS-STARTPTS,atempo={tempo:.6f},'
                  f'apad=whole_dur={d:.6f},atrim=end={d:.6f},'
                  f'volume={PIECE_GAIN.get(PIECES[i][2], 0)}dB,'
                  f'afade=t=in:d=0.012,afade=t=out:st={d-0.015:.3f}:d=0.015[A{i}];')
        cat += f'[V{i}][A{i}]'
    fc.append(f'{cat}concat=n={len(PIECES)}:v=1:a=1[v][am];')
    # Kenyaringan: laluan 1 ukur integrated loudness audio yang telah dipotong (EBU R128), laluan 2 gain tetap ke -14 LUFS
    # + limiter puncak -1.5 dBFS (gain tetap: tiada 'pumping', dinamik suara asal dikekalkan).
    import re
    m = subprocess.run(['ffmpeg', '-hide_banner', '-i', SRC, '-filter_complex', ''.join(fc) + '[v]nullsink;[am]ebur128=framelog=quiet[a]',
                        '-map', '[a]', '-f', 'null', '-'], capture_output=True, text=True).stderr
    I = float(re.findall(r'I:\s+(-?[\d.]+) LUFS', m)[-1]); gain = -14.0 - 3.01 - I   # mono -> dwi-mono stereo menambah +3.01 LU dalam EBU R128
    print('loudness sebelum %.1f LUFS, gain %+.1f dB' % (I, gain))
    fc.append(f'[am]volume={gain:.2f}dB,alimiter=limit=0.80:attack=5:release=60:level=false,aresample=48000,pan=stereo|c0=c0|c1=c0[a]')
    subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', SRC, '-filter_complex', ''.join(fc), '-map', '[v]', '-map', '[a]',
                    '-c:v', 'libx264', '-preset', 'slow', '-crf', '14', '-profile:v', 'high', '-pix_fmt', 'yuv420p', '-r', str(FPS),
                    '-g', '50', '-colorspace', 'bt709', '-color_primaries', 'bt709', '-color_trc', 'bt709',
                    '-c:a', 'aac', '-b:a', '256k', '-ar', '48000', '-movflags', '+faststart', out], check=True)

def edl():
    rows = []; t = 0.0
    for a, b, lab, dia, note in PIECES:
        d = (fr(b) - fr(a)) / FPS
        rows.append(dict(label=lab, src_in=round(ptime(fr(a)), 3), src_out=round(ptime(fr(a)) + d, 3), out_in=round(t, 2), out_out=round(t + d, 2), dialog=dia, remark=note))
        t += d
    return rows, t

if __name__ == '__main__':
    rows, total = edl()
    json.dump(rows, open('edl.json', 'w'), indent=1, ensure_ascii=False)
    print('jumlah %.2f s' % total)
    build('renders/aisyah-clean-cut-preview.mp4')
