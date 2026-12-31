"""V2.1: guna semula enjin V1 (render.py) — peta masa identik; ganti hook, gred DJI, label 15 ruang, pelan mini, zoom pilihan.
--part i/n (pemaparan selari) | --stills k,k"""
import sys, json, argparse, subprocess, time, cv2, numpy as np
sys.path.insert(0,'data'); import plan as P, plan_v2 as V, render as R
from scipy.interpolate import PchipInterpolator
W,H,FPS=R.W,R.H,R.FPS
OLD=json.load(open('work/srcmap.json')); assert OLD['NF']==R.NF==4168
V1MAP={int(k):v for k,v in OLD['map'].items()}
CURVE=np.clip(PchipInterpolator([0,18,40,70,110,150,185,210,235,255],[0,13,48,96,140,166,189,214,241,252])(np.arange(256))+.5,0,255).astype(np.uint8)
_orig=R.grade
def grade(F,gain=1.0,sat=1.04,contrast=1.04,wb=(1,1,1)):
    if contrast!=1.02: return _orig(F,gain,sat,contrast,wb)          # telefon: kekal V1
    F=cv2.LUT(F,CURVE).astype(np.float32); C=np.array((.114,.587,.299),np.float32)   # DJI: midtone & bayang naik
    g=(F@C)[...,None]; h=np.clip((g-140)/50,0,1)                        # h: kawasan cerah (langit/dinding) lebih neutral-sejuk
    F*=(1-h)*np.array((.985,1,1.02),np.float32)+h*np.array((1.035,1.0,.97),np.float32)
    g=(F@C)[...,None]; return np.clip(g+(F-g)*1.3+.5,0,255).astype(np.uint8)
R.grade=grade
def sp2(n):
    key='v2/'+n
    if key not in R.SPR:
        a=cv2.imread(f'work/gfx2/{n}.png',-1).astype(np.float32)/255; a=cv2.resize(a,(a.shape[1]//2,a.shape[0]//2),interpolation=cv2.INTER_AREA)
        al=a[...,3:4]; y,x=((al[...,0]>.75)&(a[...,:3].max(2)>.7) if n[0]!='p' else al[...,0]>.5).nonzero()
        R.SPR[key]=(a[...,:3]*al,al,((x.min()+x.max())/2,(y.min()+y.max())/2),(x.min(),x.max(),y.min(),y.max()))
    return key
WIN=[(i,R.NA+int(np.searchsorted(R.TOUR,a)),R.NA+int(np.searchsorted(R.TOUR,b)),g) for i,_,_,a,b,g in V.ROOMS]
_ov=R.overlays
def overlays(F,k):
    if k<120:
        h1,h2=V.HOOK_H; R.place(F,sp2('hk1'),540,V.HOOK_Y[0]+h1/2,k=k); R.place(F,sp2('hk2'),540,V.HOOK_Y[1]-h2/2,k=k); return
    _ov(F,k)
    for i,a,b,g in WIN:
        if not a<=k<b: continue
        t=(k-a)/FPS; out=1-R.ss((k-(b-6))/6)                          # keluar 0.2 s
        for n,y,d in ((f'n{i}',V.LAB_Y[0],0),(f'd{i}',V.LAB_Y[1],.1)):
            u=R.eo((t-d)/.25); R.place(F,sp2(n),540,y+15*(1-u),alpha=u*out,k=k)
        if g=='C': R.place(F,sp2(f'p{i}'),*V.PLAN_C,alpha=R.eo(t/.25)*out,k=k)
def pushin(F,t):
    (a,_),(m,z),(b,_)=V.ZOOM
    if a<t<b:
        s=1+(z-1)*(R.ss((t-a)/(m-a)) if t<m else 1-R.ss((t-m)/(b-m)))
        return cv2.warpAffine(F,np.float32([[s,0,540*(1-s)],[0,s,1050*(1-s)]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REFLECT)
    return R_push(F,t)
R_push=R.pushin
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--part'); ap.add_argument('--stills'); A=ap.parse_args(); R.build_expo(); T0=time.time(); NF=R.NF
    if A.stills: ks=sorted(map(int,A.stills.split(',')))
    else: B=[0,1140,2220,3240,NF]; p=int(A.part); ks=list(range(B[p],B[p+1]))
    enc=None
    if A.part:
        enc=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','bgr24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','libx264','-preset','slow','-crf','16','-pix_fmt','yuv420p','-profile:v','high','-x264-params','keyint=60:min-keyint=30:open-gop=0','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-color_range','tv',f'work/v2_{p}.mp4'],stdin=subprocess.PIPE)
    cap=cv2.VideoCapture(R.MAIN); ci=-1; bro={}
    for n,k in enumerate(ks):
        t=k/FPS; seg=next((s for s in P.BROLL if s[0]<=t<s[1]),None)
        if seg:
            if k not in bro: bro=R.load_broll(seg)[0]
            F=bro.pop(k).copy()
        else:
            i=V1MAP[k]                                                  # indeks sumber sama seperti V1
            while ci<i:
                if not cap.grab(): raise SystemExit('gagal baca')
                ci+=1
            if n==0 or i!=last: ok,Fr=cap.retrieve(); last=i
            F=pushin(R.grade(Fr,gain=R.expo_gain(R.PTS[i]),sat=1.04),t)
        overlays(F,k)
        if k>=NF-int(P.FADE_OUT*FPS): F=(F.astype(np.float32)*(1-R.ss((k-(NF-P.FADE_OUT*FPS))/(P.FADE_OUT*FPS)))).astype(np.uint8)
        if enc: enc.stdin.write(F.tobytes())
        else: cv2.imwrite(f'work/s2_{k:04d}.jpg',F,[1,95])
        if n%200==199: print(n+1,'/',len(ks),f'{time.time()-T0:.0f}s',flush=True)
    if enc:
        enc.stdin.close(); assert enc.wait()==0
        json.dump([[int(r[0]),r[1]]+[float(v) for v in r[2:]] for r in R.LOG],open(f'work/log2_{p}.json','w'))
    print('siap',len(ks),f'{time.time()-T0:.0f}s')
if __name__=='__main__': main()
