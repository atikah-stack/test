# Score candidate vertical positions for the room overlay across each overlay's actual source interval.
import json,subprocess,numpy as np,cv2,sys
from PIL import Image
from rembg import remove,new_session
S=sys.argv[1]; sch=json.load(open(S+'/raw1/w/tour_sched.json'))['sched']; sess=new_session('u2net_human_seg')
C=[300,420,560,700,840,980,1120,1290]; H=150; X0,X1=230,850
res={c:dict(person=[],edge=[],lum=[]) for c in C}; per_room={}
for r in sch:
    rr={c:[] for c in C}
    for t in np.linspace(r['src_in']+0.2,r['src_out']-0.2,4):
        b=subprocess.run(['ffmpeg','-v','error','-ss',f'{t:.2f}','-i',S+'/raw1/w/proxy.mp4','-frames:v','1','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
        f=np.frombuffer(b,np.uint8).reshape(960,540,3); f=cv2.resize(f,(1080,1920))
        m=np.array(remove(Image.fromarray(f),session=sess,only_mask=True))>128
        g=cv2.cvtColor(f,cv2.COLOR_RGB2GRAY); e=cv2.Canny(g,60,160)>0
        for c in C:
            pm=m[c:c+H,X0:X1].mean(); ed=e[c:c+H,X0:X1].mean(); lu=g[c:c+H,X0:X1].mean()
            res[c]['person'].append(pm); res[c]['edge'].append(ed); res[c]['lum'].append(lu); rr[c].append(pm)
    per_room[r['name']]={c:round(float(np.max(rr[c]))*100,1) for c in C}
print('y_top  person%avg  person%max-frame  frames_hit(>3%)  edge%  luma')
for c in C:
    p=np.array(res[c]['person'])*100
    print(f"{c:5d}  {p.mean():8.1f}  {p.max():10.1f}  {int((p>3).sum()):5d}/{len(p)}  {np.mean(res[c]['edge'])*100:6.1f}  {np.mean(res[c]['lum']):5.0f}")
json.dump(per_room,open(S+'/raw1/w/cardpos.json','w'),ensure_ascii=False,indent=0)
