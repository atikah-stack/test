import sys, subprocess, numpy as np
from PIL import Image, ImageDraw, ImageFont
sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng")
F=ImageFont.truetype("/home/user/test/standard-ht-zuurenawati/assets/fonts/Poppins-SemiBold.ttf",18)
def grab(E):
    r=subprocess.run(["ffmpeg","-v","error","-ss",f"{E:.2f}","-i","/tmp/claude-0/s/472480194831/scratchpad/src.mov","-frames:v","1","-vf","scale=216:384","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True)
    return Image.frombytes("RGB",(216,384),r.stdout)
def sheet(rows,out):
    W=216;H=384;n=max(len(t) for _,t in rows)
    im=Image.new("RGB",(W*n,(H+26)*len(rows)),(20,20,20));d=ImageDraw.Draw(im)
    for i,(lab,ts) in enumerate(rows):
        for j,E in enumerate(ts):
            im.paste(grab(E),(j*W,i*(H+26)+26)); d.text((j*W+4,i*(H+26)+2),f"{lab}  E{E:.1f}" if j==0 else f"E{E:.1f}",font=F,fill=(255,220,60))
    im.save(out,quality=85)
if __name__=="__main__":
    import json; rows=json.loads(sys.argv[1]); sheet(rows,sys.argv[2])
