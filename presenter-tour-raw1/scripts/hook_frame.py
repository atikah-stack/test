# Measure sky area above roof and presenter extent over 0-4 s.
import subprocess,numpy as np,cv2,sys,json
from PIL import Image
from rembg import remove,new_session
S=sys.argv[1]; sess=new_session('u2net_human_seg'); res=[]
for t in np.arange(0,4.01,0.25):
    p=f'{S}/hook/f/h_{t:.2f}.png'
    subprocess.run(['ffmpeg','-v','error','-y','-ss',f'{t:.3f}','-i',S+'/raw1/dl/raw.bin','-frames:v','1','-vf','scale=1080:1920:flags=accurate_rnd+full_chroma_int:out_color_matrix=bt709',p])
    f=np.array(Image.open(p).convert('RGB')); m=np.array(remove(Image.fromarray(f),session=sess,only_mask=True))>128
    ys,xs=np.where(m); g=cv2.cvtColor(f,cv2.COLOR_RGB2HSV)
    # roof: first row from top where a dark (V<110) run spans >= 40px within x 200-880, outside person
    roof=None
    for y in range(200,1400):
        row=(g[y,150:930,2]<105)&(~m[y,150:930])
        if row.sum()>60: roof=y; break
    res.append(dict(t=round(float(t),2),head=int(ys.min()) if len(ys) else None,px0=int(xs.min()) if len(xs) else None,px1=int(xs.max()) if len(xs) else None,roof=roof))
    print(res[-1])
json.dump(res,open(S+'/hook/frame.json','w'))
