import sys,glob
from PIL import Image,ImageDraw,ImageFont
d,out,step,start,count=sys.argv[1],sys.argv[2],float(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5])
fs=sorted(glob.glob(d+"/f_*.jpg"))[start:start+count]
cols=8;tw,th=180,320;rows=(len(fs)+cols-1)//cols
W=Image.new("RGB",(cols*tw,rows*th),"black");dr=ImageDraw.Draw(W)
try: ft=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",22)
except: ft=None
for i,f in enumerate(fs):
    k=start+i;t=k*step
    im=Image.open(f).resize((tw,th));W.paste(im,((i%cols)*tw,(i//cols)*th))
    dr.rectangle([(i%cols)*tw,(i//cols)*th,(i%cols)*tw+92,(i//cols)*th+26],fill=(0,0,0))
    dr.text(((i%cols)*tw+4,(i//cols)*th+2),f"{t:05.1f}",fill=(255,220,60),font=ft)
W.save(out,quality=85)
