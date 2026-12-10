import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng")
from src import *; import cv2,numpy as np
from rooms import ROOMS
from plan import HERO
from PIL import Image, ImageDraw, ImageFont
F="/home/user/test/standard-ht-zuurenawati/assets/fonts/"
fb=ImageFont.truetype(F+"Poppins-SemiBold.ttf",17); fm=ImageFont.truetype(F+"Poppins-Medium.ttf",14)
s=Source(w=216,h=384); tiles=[]
CC={"H":(80,200,120),"M":(255,212,59),"L":(255,110,90)}
for no,name,dim,e0,e1,conf in ROOMS:
    Rh,Lh=HERO[no]; i=int(round((Rh+Lh/2)*25))
    im=Image.fromarray(s.get(i).copy()); W0,H0=im.size
    canvas=Image.new("RGB",(W0,H0+70),(31,31,31)); canvas.paste(im,(0,0)); d=ImageDraw.Draw(canvas)
    d.rectangle([0,0,34,26],fill=(31,31,31)); d.text((6,2),str(no),font=fb,fill=(255,255,255))
    d.rectangle([W0-28,4,W0-6,22],fill=CC[conf]); d.text((W0-23,3),conf,font=fm,fill=(0,0,0))
    d.text((6,H0+4),name.title() if len(name)<17 else name.title()[:17],font=fb,fill=(255,255,255))
    d.text((6,H0+27),dim+f"   E {e0:.1f}–{e1:.1f}s",font=fm,fill=(220,220,220))
    d.text((6,H0+46),f"frame contoh E {PTS[i]:.1f}s",font=fm,fill=(160,160,160))
    tiles.append(np.array(canvas))
while len(tiles)%7: tiles.append(np.zeros_like(tiles[0])+31)
sheet=np.vstack([np.hstack(tiles[i:i+7]) for i in range(0,len(tiles),7)])
Image.fromarray(sheet).save("/home/user/test/standard-ht-zuurenawati/analisis/peta_21_ruang.jpg",quality=85); print(sheet.shape)
