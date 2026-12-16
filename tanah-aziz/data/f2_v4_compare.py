# Bandingan sebelum (V3) / selepas (V4) untuk segmen V4. Visual: sebelah-menyebelah (audio V4). Audio: berturutan V3 kemudian V4.
import subprocess, sys
import os
V3=os.environ.get('REF','renders/fasa2/TA-FASA2-PRATONTON-PENUH-v3-1080x1920-25fps.mp4'); LA=os.environ.get('LA','V3 SEBELUM'); LB=os.environ.get('LB','V4 SELEPAS')
def lab(txt): return f"drawtext=fontfile=assets/fonts/Montserrat-Bold.ttf:text='{txt}':x=20:y=20:fontsize=34:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=10"
seg=sys.argv[1]; v3a,v3b=float(sys.argv[2]),float(sys.argv[3]); v4=sys.argv[4]; out=sys.argv[5]; mode=sys.argv[6]
if mode=='sbs':
    fc=(f"[0:v]trim={v3a}:{v3b},setpts=PTS-STARTPTS,scale=720:1280,drawtext=text='{LA}':x=20:y=20:fontsize=40:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=12[a];"
        f"[1:v]drawtext=text='{LB}':x=20:y=20:fontsize=40:fontcolor=0xFFC83D:box=1:boxcolor=black@0.6:boxborderw=12[b];[a][b]hstack=2[v]")
    cmd=['ffmpeg','-v','error','-y','-i',V3,'-i',v4,'-filter_complex',fc,'-map','[v]','-map','1:a','-c:v','libx264','-preset','fast','-crf','20','-c:a','aac','-b:a','192k','-shortest',out]
else:
    fc=(f"[0:v]trim={v3a}:{v3b},setpts=PTS-STARTPTS,scale=720:1280,drawtext=text='{LA}':x=20:y=20:fontsize=40:fontcolor=white:box=1:boxcolor=black@0.6:boxborderw=12[a];"
        f"[0:a]atrim={v3a}:{v3b},asetpts=PTS-STARTPTS[aa];"
        f"[1:v]drawtext=text='{LB}':x=20:y=20:fontsize=40:fontcolor=0xFFC83D:box=1:boxcolor=black@0.6:boxborderw=12,setpts=PTS-STARTPTS[b];[1:a]asetpts=PTS-STARTPTS[ba];"
        f"[a][aa][b][ba]concat=n=2:v=1:a=1[v][au]")
    cmd=['ffmpeg','-v','error','-y','-i',V3,'-i',v4,'-filter_complex',fc,'-map','[v]','-map','[au]','-c:v','libx264','-preset','fast','-crf','20','-c:a','aac','-b:a','192k',out]
subprocess.run(cmd,check=True); print(out)
