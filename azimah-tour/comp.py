import json, subprocess, numpy as np, sys
gr=json.load(open('grade.json')); T=np.array([x['t'] for x in gr])
TM="zscale=w=1080:h=1920:tin=arib-std-b67:min=bt2020nc:pin=bt2020:rin=tv:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=mobius:desat=0,zscale=t=bt709:m=bt709:r=tv,format=gbrp"
def gf(t):
    i=lambda k: float(np.interp(t,T,[x[k] for x in gr]))
    return f"colorchannelmixer=rr={i('r'):.4f}:gg={i('g'):.4f}:bb={i('b'):.4f},eq=gamma={i('gamma'):.4f}:contrast=1.05:saturation=1.03,curves=all='0/0 0.5/0.5 0.9/0.89 1/0.975'"
def frame(t,ov,out,w=432,grade=True):
    f=TM+","+(gf(t) if grade else "null")
    fc=f"[0:v]{f}[g];[g][1:v]overlay,scale={w}:-1" if ov else f"[0:v]{f},scale={w}:-1"
    cmd=["ffmpeg","-v","error","-y","-ss",str(t),"-i","../drive/raw.bin"]+(["-i",ov] if ov else [])+["-filter_complex",fc,"-frames:v","1","-q:v","4",out]
    subprocess.run(cmd,check=True)
if __name__=="__main__":
    for s in json.load(open('shots.json')):
        n=f"{s['i']:02d}"; frame(s['raw'],f"sb/o_{n}.png",f"sb/c_{n}.jpg")
    conf=json.load(open('conf.json'))
    for i,(l,t) in enumerate(conf): frame(t,None,f"sb/k_{i:02d}.jpg",360)
    # before / after grade
    for t in [19.5,30.0,41.5,57.5,74.5,99.0]:
        frame(t,None,f"sb/ga_{t}.jpg",300,grade=False); frame(t,None,f"sb/gb_{t}.jpg",300)
        subprocess.run(["ffmpeg","-v","error","-y","-i",f"sb/ga_{t}.jpg","-i",f"sb/gb_{t}.jpg","-filter_complex","hstack","-q:v","4",f"sb/grade_{t}.jpg"],check=True)
