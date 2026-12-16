# Pratonton teknikal penjejakan: 4B3E bingkai 100–298 (2.00–5.96 s), setiap bingkai ke-2 -> 25 fps, 4.0 s, tanpa audio.
import cv2, numpy as np, subprocess, sys
sys.path.insert(0,'data'); from f1a_annot import boundary, texts, P, YR
VF=np.load('work/f1a/VF_copy_4B3E.npy'); fn='assets/src/copy_4B3ECF52-57B4-4209-9601-82608FB106D4.MOV'
dbg=len(sys.argv)>1 and sys.argv[1]=='debug'
out=f"renders/fasa1a/TA-1A-PRATONTON-JEJAK-4B3E{'-TEKNIKAL' if dbg else ''}-1080x1920-25fps.mp4"
ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','25','-i','-',
   '-c:v','libx264','-preset','slow','-crf','14','-profile:v','high','-pix_fmt','yuv420p','-r','25','-an','-movflags','+faststart',out],stdin=subprocess.PIPE)
cap=cv2.VideoCapture(fn); cap.set(cv2.CAP_PROP_POS_FRAMES,100); i=100; n=0
while i<=298:
    ok,f=cap.read()
    if not ok: break
    if (i-100)%2==0:
        q=VF[i]; boundary(f,q.astype(np.float64))
        if dbg:
            for k,p in enumerate(q): cv2.circle(f,(int(p[0]),int(p[1])),6,(0,0,255),-1)
            f=texts(f,[(f'4B3E  bingkai {i}  t={i/50:.2f} s',(40,330),(255,255,255),34,True),('Bucu merah = kedudukan jejak',(40,380),(255,255,255),28,False)])
        ff.stdin.write(f.tobytes()); n+=1
    i+=1
ff.stdin.close(); ff.wait(); print(out,n,'bingkai')
