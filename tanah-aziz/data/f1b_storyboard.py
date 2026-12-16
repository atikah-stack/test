import cv2, numpy as np, sys
from PIL import Image, ImageDraw, ImageFont
FB='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; FR='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'
def grab(p,i):
    c=cv2.VideoCapture(p); c.set(1,i); ok,f=c.read(); return f
def over(f,png):
    o=cv2.imread(png,cv2.IMREAD_UNCHANGED); a=o[:,:,3:]/255; return (o[:,:,:3]*a+f*(1-a)).astype(np.uint8)
S='assets/src/'; PV='renders/fasa1b/TA-1B-PRATONTON-'
lc=over(grab(S+'copy_1A8470FB-2871-4F82-B9B1-7FA7323142DA.MOV',100),'work/f1b/loc.png'); cv2.imwrite('renders/fasa1b/TA-1B-SAMPEL-LOKASI-KEMUDAHAN.jpg',lc,[cv2.IMWRITE_JPEG_QUALITY,92])
B=[('0.00–2.60','Pembukaan: dron 144FC skrin penuh + hook\n(teks hook dipilih dari Fasa 1). Audio presenter berterusan.',grab(S+'copy_144FC4FD-CCD7-435D-8D95-6DE12BD0F3E5.MOV',60),'DRON PENUH'),
 ('2.60–6.30','Presenter asli. "Ramai orang tanya Abe…"',grab(S+'raw-presenter-1.mov',100),'PRESENTER'),
 ('6.30–7.80','Tutup jump cut: dron 1836 (darat/jauh)\nketika "alah kot KB, bandar".',grab(S+'copy_183605CB-21B8-462D-AD33-06F146DF4955.MOV',30),'DRON PENUH'),
 ('10.68–13.55','Cip lokasi terapung di ruang langit:\nKUALA SEMERAK, TOK BALI.',grab(S+'raw-presenter-1.mov',300),'MAKLUMAT TERAPUNG'),
 ('13.55–18.05','Panel dron 4B3E (sempadan dijejak)\nDI BELAKANG presenter. [Pratonton 1]',grab(PV+'1-PANEL-BELAKANG-PRESENTER.mp4',60),'MASKING + PANEL'),
 ('18.05–24.17','Kad harga terapung: PAKEJ TANAH + RUMAH\nBERMULA RM388,000 (dari audio).',grab(S+'raw-presenter-1.mov',560),'MAKLUMAT TERAPUNG'),
 ('24.17–28.27','4B3E skrin penuh: sempadan dijejak +\nPT 9324 / 6,081 KPS. [Pratonton 3]',grab(PV+'3-SEMPADAN-DIJEJAK.mp4',70),'DIJEJAK TANAH'),
 ('28.27–33.02','DJI dekat (gred D-Log) + kad\nRUMAH BERMULA 1,400 KPS. Tutup potongan.',grab(S+'dji_fly_20261210_124150_0335_1796890071545_video_d_logm.mov',120),'DRON PENUH'),
 ('33.02–37.12','Cip "DESAIN BOLEH CUSTOM", kemudian\nimej rujukan sebagai panel belakang.',cv2.resize(cv2.imread(S+'rujukan-kedudukan-tanah.png'),(1080,1919)),'PANEL RUJUKAN'),
 ('37.12–44.74','jalan-utama skrin penuh (7.6 s) + baris\nPantai Bisikan Bayu (JARAK PERLU SAHKAN).',grab(S+'jalan-utama-ke-tanah.mov',250),'DRON + MAKLUMAT'),
 ('44.74–48.19','4E71: simpang & jalan. "500 m ke jalan\nutama Tok Bali" (grafik maklumat, bukan pin).',grab(S+'copy_4E71482E-3622-4163-88B6-096183437ACF.MOV',200),'DRON + MAKLUMAT'),
 ('48.19–55.87','Masjid 1 km / PETRON 1.5 km: kad senarai\n(masking TIDAK sesuai: kamera laju, tangan naik).',lc,'MAKLUMAT (BUKAN PIN)'),
 ('55.87–58.04','4B3E akhir (5.5–7.7 s) skrin penuh,\nsempadan dijejak. "Memang sangat comel…"',grab(PV+'3-SEMPADAN-DIJEJAK.mp4',124),'DIJEJAK TANAH'),
 ('58.04–62.56','CTA presenter + kad "PM ABE SEKARANG"\ndi zon bawah selamat.',grab(S+'raw-presenter-1.mov',1930),'PRESENTER + CTA')]
TW,TH,CH=340,604,120; cols=7; im=Image.new('RGB',(cols*TW+(cols+1)*12,80+2*(TH+CH+12)),(18,18,18)); d=ImageDraw.Draw(im)
d.text((14,18),'TANAH AZIZ — PAPAN CERITA GRAFIK GERAK (garis masa output clean cut 62.56 s)',fill=(255,200,61),font=ImageFont.truetype(FB,30))
for k,(tm,tx,f,tag) in enumerate(B):
    x=12+(k%cols)*(TW+12); y=70+(k//cols)*(TH+CH+12)
    t=Image.fromarray(cv2.cvtColor(cv2.resize(f,(TW,TH),interpolation=cv2.INTER_AREA),cv2.COLOR_BGR2RGB)); im.paste(t,(x,y))
    d.rectangle([x,y,x+TW,y+34],fill=(0,0,0)); d.text((x+8,y+6),f'{k+1}. {tm}',fill=(255,200,61),font=ImageFont.truetype(FB,20))
    d.text((x+4,y+TH+8),tag,fill=(255,200,61),font=ImageFont.truetype(FB,17))
    d.multiline_text((x+4,y+TH+34),tx,fill=(235,235,235),font=ImageFont.truetype(FR,13),spacing=4)
im.save('renders/fasa1b/TA-1B-PAPAN-CERITA-GRAFIK.jpg',quality=90)
