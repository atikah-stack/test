# Track presenter head (top/centre) 6.8-8.6 s via person mask; save frames sheet.
import subprocess,numpy as np,json,sys,cv2
from PIL import Image,ImageDraw
from rembg import remove,new_session
S=sys.argv[1]; sess=new_session('u2net_human_seg'); out=[]
b=subprocess.run(['ffmpeg','-v','error','-ss','6.8','-i',S+'/raw1/dl/raw.bin','-t','1.8','-vf','fps=30,scale=1080:1920:out_color_matrix=bt709','-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
F=np.frombuffer(b,np.uint8).reshape(-1,1920,1080,3); sheet=[]
for i,f in enumerate(F):
    m=np.array(remove(Image.fromarray(f),session=sess,only_mask=True))>128
    ys,xs=np.where(m); top=ys.min()
    band=m[top:top+150]; hx=np.where(band.any(0))[0]
    # head = top 150 px of mask; face centre x
    out.append(dict(t=round(6.8+i/30,3),top=int(top),hx0=int(hx.min()),hx1=int(hx.max()),body_x0=int(xs.min()),body_x1=int(xs.max())))
    if i%3==0:
        im=Image.fromarray(f); d=ImageDraw.Draw(im); d.rectangle([hx.min(),top,hx.max(),top+190],outline=(255,0,0),width=4)
        sheet.append(im.crop((140,600,940,1500)).resize((200,225)))
W=Image.new('RGB',(200*len(sheet),225))
for i,s in enumerate(sheet): W.paste(s,(200*i,0))
W.save(S+'/v2/head_sheet.jpg',quality=85); json.dump(out,open(S+'/v2/head.json','w'))
for o in out[::3]: print(o)
