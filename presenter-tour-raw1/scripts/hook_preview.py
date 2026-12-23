# 4.0 s hook motion preview (NOT final). Raw 0-4 s at 1.0x, original audio, pop-in / accent / exit animation.
import subprocess,sys,numpy as np,cv2,json
S=sys.argv[1]; W,H,FPS,DUR=1080,1920,30,4.0; N=int(DUR*FPS)
b=subprocess.run(['ffmpeg','-v','error','-i',S+'/raw1/dl/raw.bin','-t','4.2','-vf','fps=30,scale=1080:1920:flags=accurate_rnd+full_chroma_int:out_color_matrix=bt709','-frames:v',str(N),'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
P=np.frombuffer(b,np.uint8).reshape(-1,H,W,3); assert len(P)==N,len(P)
def layer(p):
    a=cv2.imread(p,cv2.IMREAD_UNCHANGED).astype(np.float32)/255; rgb=a[...,2::-1].copy(); al=a[...,3:4]
    ys,xs=np.where(a[...,3]>0.004); return rgb*al,al,((xs.min()+xs.max())/2,(ys.min()+ys.max())/2)   # premultiplied
LA=layer(S+'/hook/ly/hook_a.png'); LB=layer(S+'/hook/ly/hook_b.png')
c01=lambda x:min(max(x,0.0),1.0)
def back(x,k=1.25): x=c01(x); x-=1; return 1+x*x*((k+1)*x+k)
def ein(x): x=c01(x); return x*x*x
def smooth(x): x=c01(x); return x*x*(3-2*x)
def state(t,t0,t1,s0,k,e0,e1,accent=None):
    if t<e0:
        u=(t-t0)/(t1-t0); op=smooth(u*1.6); sc=s0+(1-s0)*back(u,k); dy=(1-smooth(u))*10
    else:
        u=(t-e0)/(e1-e0); op=1-smooth(u); sc=1-0.04*ein(u); dy=-14*smooth(u)
    if accent and accent[0]<=t<=accent[0]+accent[1]:
        v=(t-accent[0])/accent[1]; sc*=1+accent[2]*np.sin(np.pi*v)**2
    return (op if t>=t0 else 0.0),sc,dy
def comp(fr,L,op,sc,dy):
    if op<=0: return fr
    pm,al,(cx,cy)=L; M=np.float32([[sc,0,cx-sc*cx],[0,sc,cy-sc*cy+dy]])
    pm2=cv2.warpAffine(pm,M,(W,H),flags=cv2.INTER_CUBIC); a2=cv2.warpAffine(al,M,(W,H),flags=cv2.INTER_CUBIC)[...,None]
    return fr*(1-a2*op)+pm2*255*op
yy=np.arange(H,dtype=np.float32)[:,None,None]
ND=0.24*np.clip((600-yy)/260,0,1)**0.8*np.clip((yy-120)/120,0,1)   # graduated darkening: full 240-340, fades to 0 at y 600 and above y 120
def nd(fr,k): return fr*(1-ND*k) if k>0 else fr
log=[]
e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-t','4','-i',S+'/raw1/dl/raw.bin','-map','0:v','-map','1:a',
  '-af','afade=t=in:d=0.02,afade=t=out:st=3.9:d=0.1','-c:v','libx264','-crf','16','-preset','slow','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-t','4','-movflags','+faststart',S+'/hook/PREVIEW_Hook_PasirPuteh_4s.mp4'],stdin=subprocess.PIPE)
for n in range(N):
    t=n/FPS; fr=P[n].astype(np.float32)
    a=state(t,0.00,0.34,0.86,1.2,3.46,3.80); bb=state(t,0.10,0.50,0.78,1.7,3.54,3.90,accent=(1.98,0.36,0.045))
    fr=nd(fr,max(a[0],bb[0]))
    fr=comp(fr,LA,*a); fr=comp(fr,LB,*bb); o=np.clip(fr,0,255).astype(np.uint8); e.stdin.write(o.tobytes())
    log.append([round(t,3),round(a[0],3),round(a[1],3),round(bb[0],3),round(bb[1],3)])
    if n in (0,3,6,9,15,60,62,66,105,108,111,114,117,119): cv2.imwrite(f'{S}/hook/st_{n:03d}.jpg',cv2.cvtColor(o,cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,88])
e.stdin.close(); e.wait(); json.dump(log,open(S+'/hook/anim_log.json','w')); print('ok')
