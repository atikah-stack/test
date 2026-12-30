#!/usr/bin/env python3
"""Phase 1 clean-cut preview: natural cuts, real speed, original audio (cleaned), review timecode burn-in."""
import subprocess, json, sys
SRC = 'assets/video/sdr60.mov'   # HLG->SDR tonemapped 1080x1920 60p mezzanine (see make-master.sh)
SEGS = [  # id, label, src_in, src_out
 ('S01','INTRO + SPEC (talent)',          3.70, 29.70),
 ('S02','FASAD — gesture & walk',        34.00, 43.00),
 ('S03','PORCH + PINTU SEKURITI',        47.00, 57.50),
 ('S04','RUANG TAMU',                    62.00, 70.00),
 ('S05','RUANG MAKAN — chandelier',      74.50, 80.00),
 ('S06','RUANG KELUARGA',                80.00, 87.00),
 ('S07','DAPUR KERING',                  88.50, 96.50),
 ('S08','DAPUR BASAH / DOBI',            98.50,104.50),
 ('S09','BILIK STOR / UTILITI',         106.50,111.00),
 ('S10','KORIDOR KE BILIK',             114.00,123.00),
 ('S11','BILIK TIDUR UTAMA',            123.00,135.00),
 ('S12','BILIK AIR UTAMA',              135.00,145.00),
 ('S13','BILIK TIDUR 2',                151.00,158.00),
 ('S14','BILIK AIR 2 (en-suite)',       160.50,172.00),
 ('S15','BILIK TIDUR 3',                177.50,188.50),
 ('S16','BILIK TIDUR 4',                190.50,201.00),
 ('S17','BILIK AIR 3 (umum)',           202.50,213.00),
 ('S18','PENUTUP — ruang tamu wide',    214.00,229.00),
]
if __name__ == '__main__':
    out = sys.argv[1] if len(sys.argv) > 1 else 'renders/cleancut-preview.mp4'
    parts = []; t = 0.0; edl = []
    for i,(sid,lab,a,b) in enumerate(SEGS):
        p = f'work/cc_{sid}.mov'; d = b - a
        txt = f"{sid} {lab}  |  SRC %{{pts\\:hms\\:{a}}}"
        vf = (f"fps=30,drawbox=x=0:y=0:w=iw:h=74:color=black@0.55:t=fill,"
              f"drawtext=text='{txt}':x=24:y=22:fontsize=30:fontcolor=white,"
              f"drawtext=text='CLEAN CUT PREVIEW':x=w-tw-24:y=22:fontsize=30:fontcolor=0xFFD230")
        af = f"afade=t=in:d=0.04,afade=t=out:st={d-0.06:.3f}:d=0.06"
        subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-ss',str(a),'-to',str(b),'-i',SRC,
            '-vf',vf,'-af',af,'-c:v','libx264','-preset','medium','-crf','18','-pix_fmt','yuv420p',
            '-c:a','pcm_s16le','-ar','48000','-ac','2',p], check=True)
        parts.append(p); edl.append({'id':sid,'label':lab,'src_in':a,'src_out':b,'dur':round(d,2),'rec_in':round(t,2),'rec_out':round(t+d,2)}); t += d
    open('work/cc_list.txt','w').write(''.join(f"file '{p.split('/',1)[1]}'\n" for p in parts))
    subprocess.run(['ffmpeg','-nostdin','-v','error','-y','-f','concat','-safe','0','-i','work/cc_list.txt',
        '-af','highpass=f=80,afftdn=nf=-28:nt=w,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=200,loudnorm=I=-14:TP=-1.5:LRA=11',
        '-c:v','libx264','-preset','slow','-crf','18','-maxrate','12M','-bufsize','24M','-pix_fmt','yuv420p',
        '-c:a','aac','-b:a','256k','-movflags','+faststart',out], check=True)
    json.dump(edl, open('cleancut-edl.json','w'), indent=1, ensure_ascii=False)
    print('total', round(t,2))
