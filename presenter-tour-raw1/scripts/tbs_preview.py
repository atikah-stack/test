# Motion preview (evaluation only): Text Behind Subject hook over source 0.0-4.0 s, 30 fps, per-frame u2net person mask.
import sys,subprocess,numpy as np,cv2
from PIL import Image,ImageFilter
from rembg import remove,new_session
S=sys.argv[1]; raw=S+'/raw1/dl/raw.bin'; out=S+'/raw1/mp/MOTION_TextBehindSubject_hook.mp4'
tx=np.array(Image.open(S+'/raw1/mock/H2_text.png').convert('RGBA')).astype(np.float32)/255
fr=np.array(Image.open(S+'/raw1/mock/H2_front.png').convert('RGBA')).astype(np.float32)/255
sess=new_session('u2net_human_seg'); N=120
p=subprocess.Popen(['ffmpeg','-v','error','-ss','0','-t','4.0','-i',raw,'-vf','fps=30,scale=1080:1920:flags=accurate_rnd+full_chroma_int:out_color_matrix=bt709','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE)
enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s','1080x1920','-r','30','-i','-','-ss','0','-t','4.0','-i',raw,'-map','0:v','-map','1:a','-c:v','libx264','-crf','18','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k','-shortest',out],stdin=subprocess.PIPE)
ease=lambda x:1-(1-min(max(x,0),1))**3
shade=(np.clip(1-np.arange(1920)/1100,0,1)*70/255).astype(np.float32)[:,None,None]
def shift(L,dy,a):
    o=np.zeros_like(L); dy=int(round(dy))
    if dy>=0: o[dy:]=L[:1920-dy]
    else: o[:dy]=L[-dy:]
    o[...,3]*=a; return o
for i in range(N):
    b=p.stdout.read(1080*1920*3)
    if not b: break
    f=np.frombuffer(b,np.uint8).reshape(1920,1080,3).astype(np.float32)/255
    m=np.array(remove(Image.fromarray((f*255).astype(np.uint8)),session=sess,only_mask=True).filter(ImageFilter.GaussianBlur(1.2))).astype(np.float32)[...,None]/255
    t=i/30
    a1=ease((t-0.15)/0.6); a2=ease((t-0.55)/0.45); fade=1-ease((t-3.35)/0.5)
    T=shift(tx,(1-a1)*90,a1*fade); F=shift(fr,(1-a2)*40,a2*fade)
    c=f*(1-shade*fade)
    c=c*(1-T[...,3:])+T[...,:3]*T[...,3:]
    c=c*(1-m)+f*m
    c=c*(1-F[...,3:])+F[...,:3]*F[...,3:]
    enc.stdin.write((c.clip(0,1)*255).astype(np.uint8).tobytes())
enc.stdin.close(); enc.wait(); print('done',out)
