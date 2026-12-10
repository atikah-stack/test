import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng")
from src import *; import numpy as np
from rooms import ROOMS
from plan import HERO
from PIL import Image, ImageDraw, ImageFont
F="/home/user/test/standard-ht-zuurenawati/assets/fonts/"
fb=ImageFont.truetype(F+"Poppins-SemiBold.ttf",17); fm=ImageFont.truetype(F+"Poppins-Medium.ttf",13); fh=ImageFont.truetype(F+"Poppins-SemiBold.ttf",26)
EV={1:"Porch beratap, kipas siling",2:"Disebut presenter; pintu sisi",3:"Bilik kecil kosong;|jenis ruang tidak jelas",4:"Lobi kecil; tiada paip/|mesin basuh kelihatan",
5:"Tandas + rain shower",6:"Ruang terbuka berbumbung|jaring (E 66)",7:"Chandelier, siling berlapis",8:"Lantai kayu + tempat|wuduk (E 95.5)",
9:"Bilik air; turutan selepas|Ruang Solat",10:"Bilik tidur; turutan senarai",11:"Ruang penghubung 2 bilik;|jenis ruang tidak pasti",
12:"Bilik tidur + bilik air|en-suite (E 128.8)",13:"En-suite Bilik Tidur 2",14:"Chandelier ke-2, terus|ke dapur (E 139.9)",15:"Kabinet, ketuhar terbina",
16:"Hood, singki, pintu|belakang kunci digital",17:"Soket dinding sahaja;|tiada mesin basuh",18:"Bilik kecil kosong;|tiada rak pantry",
19:"Bilik besar + alkov",20:"Tab mandi, herringbone hitam",21:"Bilik kosong; tiada|perabot pejabat"}
s=Source(w=216,h=384); tiles=[]
for no,name,dim,e0,e1,conf in ROOMS:
    Rh,Lh=HERO[no]; i=int(round((Rh+Lh/2)*25)); ok=conf=="H"
    im=Image.fromarray(s.get(i).copy()); W0,H0=im.size
    if not ok: im=Image.blend(im,Image.new("RGB",im.size,(0,0,0)),0.35)
    canvas=Image.new("RGB",(W0,H0+92),(31,31,31)); canvas.paste(im,(0,0)); d=ImageDraw.Draw(canvas)
    d.rectangle([0,0,34,26],fill=(31,31,31)); d.text((6,2),str(no),font=fb,fill=(255,255,255))
    tag,col=("DILABEL",(80,200,120)) if ok else ("TIADA LABEL",(150,150,150))
    tw=d.textlength(tag,font=fm); d.rectangle([W0-tw-14,4,W0-4,24],fill=col); d.text((W0-tw-9,5),tag,font=fm,fill=(0,0,0))
    d.text((6,H0+4),name.title()[:18],font=fb,fill=(255,255,255) if ok else (170,170,170))
    d.text((6,H0+26),dim+f"   E {e0:.1f}–{e1:.1f}s",font=fm,fill=(220,220,220))
    for k,ln in enumerate(EV[no].split("|")): d.text((6,H0+46+k*18),ln,font=fm,fill=(255,212,59) if ok else (170,170,170))
    tiles.append(np.array(canvas))
while len(tiles)%7: tiles.append(np.zeros_like(tiles[0])+31)
sheet=np.vstack([np.hstack(tiles[i:i+7]) for i in range(0,len(tiles),7)])
hdr=Image.new("RGB",(sheet.shape[1],52),(17,17,17)); d=ImageDraw.Draw(hdr)
d.text((10,10),"PHASE 3 — SEMAKAN SEMULA PETA RUANG: 15 dilabel · 6 tanpa label (semua 21 ruang kekal dalam video)",font=fh,fill=(255,255,255))
out=np.vstack([np.array(hdr),sheet])
Image.fromarray(out).save("/home/user/test/standard-ht-zuurenawati/analisis/P3_semakan_peta_ruang.jpg",quality=85); print(out.shape)
