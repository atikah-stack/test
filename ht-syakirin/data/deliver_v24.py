import sys, cv2, json, numpy as np; sys.path.insert(0,'data'); import plan_v2 as V, render as R, srt as S
from PIL import Image, ImageDraw, ImageFont
W=[(i,n,d,R.NA+int(np.searchsorted(R.TOUR,a)),R.NA+int(np.searchsorted(R.TOUR,b))) for i,n,d,a,b,_ in V.ROOMS]
S.write('deliverables/RUANG_SYAKIRIN_V2.srt',[(a/30,b/30,f'{n}\n{d}') for i,n,d,a,b in W])
if len(sys.argv)<2: sys.exit()
it=[(30,'Hook 9:16'),(30,'Hook 3:4'),(30,'Hook 4:5'),(135,'Pintu kaca'),(255,'Dron 0378 / harga'),(330,'Pelanggan & lokasi'),(390,'Dron 0375 / fasad'),(450,'Puncak bumbung'),(540,'Keluasan 2,187 kps'),(665,'4 bilik tidur / 3 bilik air'),(735,'Ajakan')]
it+=[((a+b)//2,f'{i:02d} {n}  {d}') for i,n,d,a,b in W]+[(R.NF-14,'Penutup (tanpa label)')]
need={k for k,_ in it}; G={}; c=cv2.VideoCapture('deliverables/HT_SYAKIRIN_V2_4.mp4')
for k in range(R.NF):
    c.grab()
    if k in need: G[k]=Image.fromarray(cv2.cvtColor(c.retrieve()[1],cv2.COLOR_BGR2RGB))
G[30].save('deliverables/COVER_SYAKIRIN_V2_4.jpg',quality=95,subsampling=0)
f=lambda n,s:ImageFont.truetype(f'/usr/share/fonts/truetype/dejavu/DejaVuSans{n}.ttf',s); pg=[]
for p in range(0,len(it),8):
    P=Image.new('RGB',(1700,1660),'white'); D=ImageDraw.Draw(P); D.text((40,30),'House Tour En. Syakirin / Storyboard V2.4 (bingkai sebenar video akhir)',fill='#132738',font=f('-Bold',34))
    for j,(k,l) in enumerate(it[p:p+8]):
        x=40+j%4*412; y=100+j//4*770; im=G[k]; ch={'Hook 3:4':1440,'Hook 4:5':1350}.get(l,1920); im=im.crop((0,(1920-ch)//2,1080,(1920+ch)//2)); P.paste(im.resize((384,round(384*ch/1080)),3),(x,y))
        D.text((x,y+688),l,fill='#132738',font=f('-Bold',19)); t=k/30; D.text((x,y+714),f'{int(t//60)}:{t%60:05.2f}',fill='#556',font=f('',18))
    pg.append(P)
pg[0].save('deliverables/STORYBOARD_SYAKIRIN_V2_4.pdf',save_all=True,append_images=pg[1:],resolution=150,quality=92)
