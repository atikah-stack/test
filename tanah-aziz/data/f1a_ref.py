# Fasa 1A langkah 1: anotasi penanda kekal pada imej rujukan
import json
from PIL import Image, ImageDraw, ImageFont
R='assets/src/rujukan-kedudukan-tanah.png'
P=json.load(open('data/pt9324_ref.json'))['bucu_px']
im=Image.open(R).convert('RGB'); x0,y0,x1,y1=120,520,941,1260; S=2
c=im.crop((x0,y0,x1,y1)).resize(((x1-x0)*S,(y1-y0)*S),Image.LANCZOS)
ov=Image.new('RGBA',c.size,(0,0,0,0)); d=ImageDraw.Draw(ov)
F=ImageFont.truetype('/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf',24)
f=lambda p:((p[0]-x0)*S,(p[1]-y0)*S)
Y=(255,200,61,255); C=(0,230,255,255)
d.line([f(p) for p in P]+[f(P[0])],fill=Y,width=6)
for i,p in enumerate(P):
    q=f(p); d.ellipse([q[0]-9,q[1]-9,q[0]+9,q[1]+9],fill=Y)
    d.text((q[0]+12,q[1]-30),f'V{i+1}',fill=Y,font=F,stroke_width=3,stroke_fill=(0,0,0))
L=[('L1 Simpang-T jalan sisi/jalan utama',(322,1160)),
   ('L2 Struktur berjaring dlm lot',(475,1020)),
   ('L3 Bumbung rumah Lot 13270',(610,990)),
   ('L4 Bumbung rumah Lot 13272',(615,840)),
   ('L5 Lot 13273 (kosong, rumput)',(420,840)),
   ('L6 Jalan sisi (simpanan jalan)',(324,1000)),
   ('L7 Jalan utama',(560,1170)),
   ('L8 Padang bola (garisan putih)',(200,900)),
   ('L9 Selekoh jalan atas',(350,700)),
   ('L10 Jalur pokok/parit selatan',(470,1125)),
   ('L11 Pokok kelapa',(630,1080))]
for t,p in L:
    q=f(p); d.ellipse([q[0]-7,q[1]-7,q[0]+7,q[1]+7],outline=C,width=4)
    d.text((q[0]+10,q[1]+4),t.split(' ')[0],fill=C,font=F,stroke_width=3,stroke_fill=(0,0,0))
c=Image.alpha_composite(c.convert('RGBA'),ov).convert('RGB')
W=c.width; leg=Image.new('RGB',(W,520),(18,18,18)); g=ImageDraw.Draw(leg)
g.text((20,15),'RUJUKAN ASAL: rujukan-kedudukan-tanah.png (941x1672) - Utara ke atas - PT 9324 = 565 m2 / 6,081 KPS',fill=Y,font=F)
for i,(t,p) in enumerate(L):
    g.text((20+(i%2)*W//2,60+(i//2)*40),f'{t}  @({p[0]},{p[1]})',fill=C,font=F)
g.text((20,60+6*40),'V1..V5 = bucu PT 9324 (px rujukan): '+', '.join(f'({int(a)},{int(b)})' for a,b in P),fill=Y,font=F)
g.text((20,60+7*40),'Sisi: V1-V2 ~24.2 m | V2-V3 ~23.7 m | V3-V4 ~19.6 m | V4-V5 ~6.8 m (serong) | V5-V1 ~19.1 m',fill=Y,font=F)
out=Image.new('RGB',(W,c.height+520)); out.paste(c,(0,0)); out.paste(leg,(0,c.height))
out.save('renders/fasa1a/TA-1A-01-PENANDA-RUJUKAN.jpg',quality=92)
