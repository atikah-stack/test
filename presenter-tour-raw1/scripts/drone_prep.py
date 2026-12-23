# Grade D-Log M drone clip (approx. Rec.709 conversion), scale to 1080x1920, write PNG frames (evaluation only; original untouched).
import sys,subprocess,numpy as np,cv2
sys.path.insert(0,sys.argv[3]); from dlogm_grade import grade
src,out=sys.argv[1],sys.argv[2]; W,H=1214,2160
p=subprocess.Popen(['ffmpeg','-v','error','-i',src,'-map','0:v:0','-pix_fmt','rgb48le','-f','rawvideo','-'],stdout=subprocess.PIPE)
i=0
while True:
    b=p.stdout.read(W*H*6)
    if len(b)<W*H*6: break
    a=np.frombuffer(b,np.uint16).reshape(H,W,3).astype(np.float32)/65535
    g=grade(a); g=cv2.resize(g,(1080,1922),interpolation=cv2.INTER_AREA)[1:1921]
    cv2.imwrite(f'{out}/g_{i:03d}.png',(g[...,::-1]*255+0.5).astype(np.uint8)); i+=1
print('frames',i)
