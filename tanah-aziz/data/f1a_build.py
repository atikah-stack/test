import cv2, numpy as np, json, sys, os
sys.path.insert(0,'data'); from f1a_annot import *
O='renders/fasa1a'; os.makedirs(O+'/bingkai',exist_ok=True)
B4='copy_4B3ECF52-57B4-4209-9601-82608FB106D4.MOV'; DJ='dji_fly_20261210_124150_0335_1796890071545_video_d_logm.mov'
A1='copy_1A8470FB-2871-4F82-B9B1-7FA7323142DA.MOV'; E4='copy_4E71482E-3622-4163-88B6-096183437ACF.MOV'
VF=np.load('work/f1a/VF_copy_4B3E.npy'); VJ=json.load(open('work/f1a/via4b.json'))[DJ]
def H4(k): return cv2.findHomography(P,VF[k].astype(np.float32))[0]
def save(name,img): cv2.imwrite(f'{O}/bingkai/{name}.jpg',img,[cv2.IMWRITE_JPEG_QUALITY,90]); return img
def sbs(name,panels):
    sm=[cv2.resize(p,(540,960),interpolation=cv2.INTER_AREA) for p in panels]
    cv2.imwrite(f'{O}/{name}.jpg',np.hstack(sm),[cv2.IMWRITE_JPEG_QUALITY,90])
rp=refpanel()
# 4B3E — TINGGI
m4='Sauh: SIFT+RANSAC (20 inlier) + 8 GCP manual (baki 0.03–0.92 m); jejak KLT+homografi terus'
for k,tag in ((0,'awal'),(195,'tengah'),(389,'akhir')):
    H=H4(k); a=save(f'4B3E_{tag}_f{k}',annotate(B4,k,50,H,conf='TINGGI',method=m4,note='Pandangan atas, diputar ~180° berbanding rujukan (utara ke bawah).\nSempadan dikunci pada satah tanah; bucu dari rujukan asal.'))
    sbs(f'TA-1A-SBS-4B3E-{tag}',[rp,warpedref(H,a.shape),a])
# DJI — TINGGI (bukan semua bucu dalam bingkai)
md='Sauh tidak langsung: rujukan→4B3E(389)→DJI, SIFT+CLAHE 535–1275 inlier'
for k,tag in ((0,'awal'),(117,'tengah'),(233,'akhir')):
    H=np.array(VJ[str(k)]['H']); a=save(f'DJI_{tag}_f{k}',annotate(DJ,k,25,H,marks=[],conf='TINGGI (sebahagian sempadan luar bingkai)',method=md,note='Rakaman D-Log M (warna rata) — perlu gred warna sebelum guna.\nLot lebih besar daripada bingkai: hanya sebahagian sempadan kelihatan.'))
    sbs(f'TA-1A-SBS-DJI-{tag}',[rp,warpedref(H,a.shape),a])
# 1A84 — serong: lokasi dikenal pasti, sempadan TIDAK dilukis
n1='Serong rendah. Lokasi lot dikenal pasti melalui struktur berjaring,\nsimpang jalan, parit & rumah jiran. Sempadan TIDAK dilukis:\ntitik kawalan tanah tidak mencukupi untuk penjajaran tepat.'
M1={312:[('L2 Struktur berjaring',(660,1020)),('L1 Simpang jalan',(720,1400)),('Rumah jiran (13270/13272)',(430,760)),('Parit/longkang',(660,1290))],
    380:[('L2 Struktur berjaring',(670,960)),('L1 Simpang jalan',(900,1400)),('Rumah jiran (13270/13272)',(420,660)),('Parit/longkang',(720,1285))],
    448:[('L2 Struktur berjaring',(747,900)),('Rumah jiran (13270/13272)',(267,527)),('Jalan',(400,1313)),('Parit/longkang',(867,1353))]}
for k,tag in ((312,'awal'),(380,'tengah'),(448,'akhir')):
    a=save(f'1A84_{tag}_f{k}',annotate(A1,k,62.5,None,M1[k],conf='SEDERHANA (lokasi) / RENDAH (sempadan)',method='Padanan visual penanda kekal; SIFT automatik gagal (≤16 inlier, rawak)',note=n1+'\nAsap pembakaran jiran kelihatan 3.5–7.2 s.'))
    sbs(f'TA-1A-SBS-1A84-{tag}',[rp,a])
# 4E71 — serong jauh
n4='Serong dari atas padang bola, menghadap timur. Lokasi lot dikenal pasti:\njalan sisi (melintang), jalan utama (menjauh, kanan), selekoh jalan atas\n(kiri), parit di tepi jalan utama. Sempadan TIDAK dilukis.'
M4={0:[('L2 Struktur berjaring',(650,980)),('L1 Simpang jalan',(950,1160)),('L6 Jalan sisi',(300,1150)),('Rumah jiran',(600,830)),('L8 Padang bola',(450,1500))],
    200:[('L2 Struktur berjaring',(660,953)),('L1 Simpang jalan',(1000,1090)),('L6 Jalan sisi',(260,1100)),('Rumah jiran',(560,820)),('L8 Padang bola',(400,1300))],
    370:[('L2 Struktur berjaring',(680,910)),('L1 Simpang jalan',(1040,1030)),('L9 Selekoh jalan atas',(70,1080)),('Rumah jiran',(280,800)),('L8 Padang bola (tiang gol)',(380,1320))]}
for k,tag in ((0,'awal'),(200,'tengah'),(370,'akhir')):
    a=save(f'4E71_{tag}_f{k}',annotate(E4,k,50,None,M4[k],conf='SEDERHANA (lokasi) / RENDAH (sempadan)',method='Padanan visual penanda kekal; SIFT automatik gagal (≤9 inlier)',note=n4))
    sbs(f'TA-1A-SBS-4E71-{tag}',[rp,a])
# Konteks / ditolak
C=[('copy_144FC4FD-CCD7-435D-8D95-6DE12BD0F3E5.MOV',330,62.5,'RENDAH (lot tidak dapat dipastikan)','Konteks: kawasan kejiranan & laut di ufuk. Lot terlalu kecil/\ntidak dapat dipastikan. Sesuai untuk pembukaan/penutup sahaja.',[]),
   ('copy_183605CB-21B8-462D-AD33-06F146DF4955.MOV',120,55,'RENDAH (lot tidak dapat dipastikan)','Konteks: pandangan ke darat & bukit. Tiada penanda lot yang pasti.\nSesuai untuk syot penetapan (establishing) sahaja.',[]),
   ('jalan-utama-ke-tanah.mov',375,50,'RENDAH (lot) / SEDERHANA (laluan)','Konteks laluan: terbang sepanjang jalan/parit, berakhir di padang\nyang berkemungkinan padang bola L8. Lot di luar bingkai/terlindung.',[('Padang (kemungkinan L8)',(420,1000))]),
   ('IMG_2825.MOV',180,59.94,'DITOLAK','Rakaman aras tanah (telefon), kamera senget ~37°.\nTiada pandangan lot dari atas — tidak sesuai untuk pengenalpastian.',[])]
for fn,k,fps,cf,nt,mk in C:
    a=annotate(fn,k,fps,None,mk,conf=cf,method='Semakan visual; SIFT automatik tiada padanan sah',note=nt)
    if a.shape[1]!=1080: a=cv2.resize(a,(1080,int(a.shape[0]*1080/a.shape[1])))
    save(f'KONTEKS_{fn[:12]}_f{k}',a)
print('siap')
