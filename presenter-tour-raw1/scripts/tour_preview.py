# Motion preview (NOT final): speed-ramped tour 29.6–169.4 s src with room overlays. Writes clean + HUD versions at 720x1280.
import json,subprocess,sys,numpy as np,math
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1]; W,H=720,1280; FPS=30
d=json.load(open(S+'/raw1/w/tour_sched.json')); src=np.array(d['src']); V=np.array(d['V']); sch=d['sched']
seg=json.load(open(S+'/raw1/w/ramp2.json'))['segments']
cards={}
for r in sch:
    for l in 'nd':
        im=Image.open(S+f"/raw1/cards_mid/r{r['no']:02d}_{l}.png").convert('RGBA').resize((W,H),Image.LANCZOS)
        a=np.asarray(im).astype(np.float32)/255; ys=np.where(a[...,3].max(1)>0)[0]; y0,y1=max(ys[0]-4,0),ys[-1]+5
        cards[(r['no'],l)]=(a[y0:y1],y0)
def ease(x): x=min(max(x,0),1); return 1-(1-x)**3
def put(fr,a,y0,alpha,dy):
    y=int(round(y0+dy)); h=a.shape[0]; sl=fr[y:y+h]; al=a[...,3:4]*alpha
    sl[:]=sl*(1-al)+a[...,:3]*255*al
SRC_FPS=60000/1001
dec=subprocess.Popen(['ffmpeg','-v','error','-ss','29.0','-i',S+'/raw1/dl/raw.bin','-an','-vf',f'fps={SRC_FPS},scale={W}:{H}:flags=lanczos:out_color_matrix=bt709','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
def enc(p): return subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r',str(FPS),'-i','-','-c:v','libx264','-crf','20','-preset','medium','-pix_fmt','yuv420p','-movflags','+faststart',p],stdin=subprocess.PIPE)
outs=[enc(S+'/raw1/mp/PREVIEW_SpeedRamp_RoomOverlay_bersih.mp4'),enc(S+'/raw1/mp/PREVIEW_SpeedRamp_RoomOverlay_analisis.mp4')]
fnt=ImageFont.truetype(S+'/raw1s/assets/fonts/Poppins-SemiBold.ttf',22)
cur=-1; idx=-1; frame=None; FS=1/SRC_FPS; t0=29.0
for n,(t,s,v) in enumerate(zip(np.arange(len(src))/FPS,src,V)):
    want=int(round((s-t0)/FS))
    while idx<want:
        b=dec.stdout.read(W*H*3)
        if len(b)<W*H*3: break
        frame=np.frombuffer(b,np.uint8).reshape(H,W,3); idx+=1
    fr=frame.astype(np.float32)
    for r in sch:
        ti,te=r['t_in'],r['t_out']
        if ti-0.01<=t<=te+0.4:
            for l,delay in (('n',0.0),('d',0.12)):
                a,y0=cards[(r['no'],l)]
                if t<te: k=ease((t-ti-delay)/0.5); al=k; dy=(1-k)*14
                else: k=min((t-te)/0.35,1); al=1-k; dy=-k*6
                if al>0: put(fr,a,y0,al,dy)
    o=np.clip(fr,0,255).astype(np.uint8)
    outs[0].stdin.write(o.tobytes())
    im=Image.fromarray(o); dr=ImageDraw.Draw(im)
    sg=next(g for g in seg if g['out'][0]-1e-6<=t<g['out'][1]+1e-6) if t<seg[-1]['out'][1] else seg[-1]
    col=(255,200,61) if v>1.5 else (255,255,255)
    dr.text((24,1190),f"{v:.2f}×   src {s:6.2f}s   out {t:5.2f}s",font=fnt,fill=col,stroke_width=2,stroke_fill=(0,0,0))
    dr.text((24,1222),sg['area'][:40],font=fnt,fill=(230,230,230),stroke_width=2,stroke_fill=(0,0,0))
    bw=int(min(v/3,1)*300); dr.rectangle([24,1176,24+bw,1182],fill=col)
    outs[1].stdin.write(np.asarray(im).tobytes())
for o in outs: o.stdin.close(); o.wait()
dec.kill(); print('done',len(src),'frames')
