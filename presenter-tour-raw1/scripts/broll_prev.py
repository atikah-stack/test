# English Style B-roll previews (NOT final, NOT integrated). Presenter src 3.0-8.4 s; B-roll replaces picture 4.86-6.86 s; original voice continuous.
import subprocess,sys,numpy as np,cv2
S=sys.argv[1]; W,H=1080,1920; FPS=30; T0,T1=3.0,8.4; IN,OUT,CUT=4.86,6.86,5.70
def frames(path,ss,n,extra=''):
    vf=f'fps=30,scale={W}:{H}:flags=accurate_rnd+full_chroma_int'+extra
    b=subprocess.run(['ffmpeg','-v','error','-ss',f'{ss}','-i',path,'-frames:v',str(n),'-vf',vf,'-f','rawvideo','-pix_fmt','rgb24','-'],capture_output=True).stdout
    return np.frombuffer(b,np.uint8).reshape(-1,H,W,3)
N=int(round((T1-T0)*FPS)); P=frames(S+'/raw1/dl/raw.bin',T0,N,':out_color_matrix=bt709')
F02=frames(S+'/broll/t/sdr_02.mp4',6.80,62); F04=frames(S+'/broll/t/sdr_04.mp4',1.00,40)
ref=P[int((5.5-T0)*FPS)]
def lab_stats(im): L=cv2.cvtColor(im[:int(H*.55)],cv2.COLOR_RGB2LAB).reshape(-1,3).astype(np.float32); return L.mean(0),L.std(0)
def matcher(clip,k=.5):
    mr,sr=lab_stats(ref); mc,sc=lab_stats(clip[len(clip)//2]); g=1+k*(sr/sc-1); o=k*(mr-mc)
    print('match gain',g.round(3),'offset',o.round(2))
    def f(im):
        L=cv2.cvtColor(im,cv2.COLOR_RGB2LAB).astype(np.float32); L=(L-mc)*g+mc+o
        return cv2.cvtColor(np.clip(L,0,255).astype(np.uint8),cv2.COLOR_LAB2RGB)
    return f
m02=matcher(F02); m04=matcher(F04)
def zoom(im,s,cy=.45):
    if s<=1.0001: return im
    w,h=W/s,H/s; x0=(W-w)/2; y0=(H-h)*cy
    M=np.array([[s,0,-x0*s],[0,s,-y0*s]],np.float32); return cv2.warpAffine(im,M,(W,H),flags=cv2.INTER_CUBIC)
def sharpen(im,a=.35): bl=cv2.GaussianBlur(im,(0,0),1.6); return cv2.addWeighted(im,1+a,bl,-a,0)
ty=cv2.imread(S+'/broll/ty/es_text.png',cv2.IMREAD_UNCHANGED); ru=cv2.imread(S+'/broll/ty/es_rule.png',cv2.IMREAD_UNCHANGED)
def over(fr,rgba,al,dy=0,wipe=None):
    a=rgba[...,3:4].astype(np.float32)/255*al; c=rgba[...,2::-1].astype(np.float32)
    if dy: a=np.roll(a,int(dy),0); c=np.roll(c,int(dy),0)
    if wipe is not None:
        xs=np.abs(np.arange(W)-W/2)[None,:,None]; a=a*np.clip((wipe*W/2+40-xs)/40,0,1)
    return (fr*(1-a)+c*a)
def ease(x): x=min(max(x,0),1); return x*x*(3-2*x)
def build(opt):
    out=[]
    for n in range(N):
        t=T0+n/FPS; fr=P[n]
        if IN<=t<OUT:
            u=t-IN; k=n-int(round((IN-T0)*FPS))
            if opt=='B' and t>=CUT:
                j=int(round((t-CUT)*FPS)); fr=zoom(sharpen(m04(F04[j])),1.04+0.08*(t-CUT)/(OUT-CUT),.42)
            else:
                fr=zoom(m02(F02[k]),1.0+0.05*u/(OUT-IN),.40)
            fr=fr.astype(np.float32)
            if opt=='C':
                a=ease((t-5.06)/0.45)*(1-ease((t-6.52)/0.30)); 
                if a>0:
                    fr=over(fr,ty,a,dy=(1-ease((t-5.06)/0.45))*16)
                    fr=over(fr,ru,a,wipe=ease((t-5.30)/0.5))
            fr=np.clip(fr,0,255).astype(np.uint8)
        out.append(fr)
    p=f'{S}/broll/out/PREVIEW_EnglishStyle_Opsyen{opt}.mp4'
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-ss',str(T0),'-t',str(T1-T0),'-i',S+'/raw1/dl/raw.bin',
      '-map','0:v','-map','1:a','-af','afade=t=in:d=0.08,afade=t=out:st=5.25:d=0.15','-c:v','libx264','-crf','17','-preset','medium','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-shortest','-movflags','+faststart',p],stdin=subprocess.PIPE)
    for f in out: e.stdin.write(f.tobytes())
    e.stdin.close(); e.wait()
    for tt in (4.7,5.2,6.2,6.6,7.0):
        cv2.imwrite(f'{S}/broll/out/shot_{opt}_{tt}.jpg',cv2.cvtColor(out[int(round((tt-T0)*FPS))],cv2.COLOR_RGB2BGR),[cv2.IMWRITE_JPEG_QUALITY,90])
for o in 'ABC': build(o); print('done',o)
