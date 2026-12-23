# Preview: presenter (raw 17.25-18.65) -> dissolve -> graded slow drone + blueprint overlay -> dissolve -> presenter (to 25.40). Audio = presenter, untouched.
import sys,subprocess,numpy as np,cv2
import os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from bp_comp import comp
S,opt,out=sys.argv[1],sys.argv[2],sys.argv[3]
T0,T1,D0,ND,DIS=17.25,25.40,18.55,181,6
raw=S+'/raw1/dl/raw.bin'; N=int(round((T1-T0)*30))
p=subprocess.Popen(['ffmpeg','-v','error','-ss',f'{T0}','-t',f'{T1-T0+0.2}','-i',raw,'-vf','fps=30,scale=1080:1920:flags=accurate_rnd+full_chroma_int:out_color_matrix=bt709','-pix_fmt','bgr24','-f','rawvideo','-'],stdout=subprocess.PIPE)
cap=cv2.VideoCapture(S+'/drone/t/drone_slow.mp4'); dr=[]
while True:
    ok,f=cap.read()
    if not ok: break
    dr.append(f)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s','1080x1920','-r','30','-i','-','-ss',f'{T0}','-t',f'{T1-T0}','-i',raw,'-map','0:v','-map','1:a',
 '-af','afade=t=in:d=0.15,afade=t=out:st=%.2f:d=0.25'%(T1-T0-0.25),'-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest',out],stdin=subprocess.PIPE)
k0=int(round((D0-T0)*30))
for j in range(N):
    b=p.stdout.read(1080*1920*3); pres=np.frombuffer(b,np.uint8).reshape(1920,1080,3) if len(b)==1080*1920*3 else pres
    k=j-k0
    if 0<=k<ND:
        f=comp(dr[min(k,len(dr)-1)],f'{S}/drone/anim/{opt}/o_{k:03d}.png')
        a=min(1,(k+1)/DIS,(ND-k)/DIS)
        a=a*a*(3-2*a)
        f=(f.astype(np.float32)*a+pres.astype(np.float32)*(1-a)).astype(np.uint8) if a<1 else f
    else: f=pres
    enc.stdin.write(np.ascontiguousarray(f).tobytes())
enc.stdin.close(); enc.wait(); print('done',out,N)
