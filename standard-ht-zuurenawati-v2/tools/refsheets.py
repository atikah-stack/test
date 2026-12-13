import subprocess, io, sys
sys.path.insert(0,'.')
from rooms_v2 import ROOMS
from PIL import Image, ImageDraw, ImageFont
FD='/home/user/test/standard-ht-zuurenawati/assets/fonts/'
fb=ImageFont.truetype(FD+'Montserrat-VF.ttf',22); fb.set_variation_by_axes([700])
fs=ImageFont.truetype(FD+'Montserrat-VF.ttf',15); fs.set_variation_by_axes([500])
fh=ImageFont.truetype(FD+'Montserrat-VF.ttf',26); fh.set_variation_by_axes([700])
OUT='/home/user/test/standard-ht-zuurenawati-v2/analisis/'
BEST={1:26.0,2:43.0,3:57.0,4:68.0,5:80.0,6:86.0,7:92.5,8:97.0,9:101.8,10:111.0,11:127.5,12:142.0,13:149.0,14:166.0,15:171.5,16:183.5,17:217.0,18:240.0,19:254.5,20:268.5}
def grab(t,w,h,crop=None):
    vf=(crop+',' if crop else '')+f'scale={w}:{h}'
    p=subprocess.run(['ffmpeg','-v','error','-ss',str(t),'-i','src.mov','-frames:v','1','-vf',vf,'-f','image2pipe','-vcodec','png','-'],capture_output=True).stdout
    return Image.open(io.BytesIO(p)).convert('RGB')
W,H=216,384; cols=7; TH=H+92
tiles=[]
for no,n,d,a,b,c,note in ROOMS:
    im=Image.new('RGB',(W,TH),(28,28,28)); im.paste(grab(BEST[no],W,H),(0,0)); dr=ImageDraw.Draw(im)
    dr.rectangle([0,0,34,28],fill=(0,0,0)); dr.text((5,2),str(no),font=fb,fill=(255,255,255))
    col={'H':(80,200,120),'M':(255,190,60)}[c]; tag={'H':'TINGGI','M':'SEDERHANA'}[c]
    tw=dr.textlength(tag,font=fs)+10; dr.rectangle([W-tw-4,4,W-4,24],fill=col); dr.text((W-tw+1,6),tag,font=fs,fill=(0,0,0))
    nm=n if len(n)<18 else n.replace('Bilik Tidur 4 (Bilik Kucing)','BT4 / Bilik Kucing')
    dr.text((6,H+6),nm,font=fb,fill=(255,255,255))
    dr.text((6,H+36),f"{d}   E {a:.1f}–{b:.1f}s",font=fs,fill=(200,200,200))
    dr.text((6,H+58),f"Reveal terbaik ±{BEST[no]:.1f}s",font=fs,fill=(255,212,59))
    tiles.append(im)
# 21: ending placeholder
e=Image.new('RGB',(W,TH),(28,28,28)); e.paste(grab(270.0,W,H),(0,0)); dr=ImageDraw.Draw(e)
dr.rectangle([0,0,34,28],fill=0); dr.text((5,2),'21',font=fb,fill=(255,255,255)); dr.text((6,H+6),'Ending',font=fb,fill=(255,255,255)); dr.text((6,H+36),'Tiada shot ending khas',font=fs,fill=(200,200,200)); dr.text((6,H+58),'Footage tamat 272.98s',font=fs,fill=(255,212,59))
tiles.append(e)
rows=[tiles[i:i+cols] for i in range(0,len(tiles),cols)]
sheet=Image.new('RGB',(W*cols,TH*len(rows)+50),(17,17,17)); dr=ImageDraw.Draw(sheet)
dr.text((10,10),"V2 — PETA 20 RUANG + ENDING (masa sumber E = saat dalam fail 'v2')",font=fh,fill=(255,255,255))
for r,row in enumerate(rows):
    for c,t in enumerate(row): sheet.paste(t,(c*W,50+r*TH))
sheet.save(OUT+'V2_peta_20_ruang.jpg',quality=85); print('map',sheet.size)

# caption issue
a=grab(9.5,540,960); b=grab(14.0,540,960); c=grab(24.5,540,960)
cap=Image.new('RGB',(1620,1040),(17,17,17)); dr=ImageDraw.Draw(cap)
for i,(im,lab) in enumerate([(a,'E 9.5s: "2,829ft²" terbakar dalam video'),(b,'E 14.0s: kapsyen CapCut lama'),(c,'E 24.5s: selepas 22.05s, bersih')]):
    d2=ImageDraw.Draw(im); d2.rectangle([55,715,485,780],outline=(255,60,60),width=4) if i<2 else None
    cap.paste(im,(i*540,70)); dr.text((i*540+10,20),lab,font=fb,fill=(255,255,255))
cap.save(OUT+'V2_isu_kapsyen_terbakar.jpg',quality=85)

# opening / ending candidates
cands=[(0.2,'Buka 0.2s (kamera masih pan)'),(1.6,'Presenter 1.6s'),(8.6,'8.6s pusing tunjuk rumah'),(22.6,'Eksterior bersih 22.6s'),(240.0,'Teaser bilik kucing 240s'),(228.5,'Porch → luar 228.5s'),(267.5,'Courtyard lambai 267.5s'),(270.5,'Courtyard lambai 270.5s')]
W2,H2=270,480; im=Image.new('RGB',(W2*len(cands),H2+40),(17,17,17)); dr=ImageDraw.Draw(im)
for i,(t,l) in enumerate(cands):
    im.paste(grab(t,W2,H2),(i*W2,40)); dr.text((i*W2+6,10),l,font=fs,fill=(255,255,255))
im.save(OUT+'V2_rujukan_hook_ending.jpg',quality=85); print('ok')
