# Penghalusan sauh 4B3E bingkai 0 dengan titik kawalan tanah (GCP) manual.
# Koordinat dibaca pada imej rujukan (ref) & bingkai 0 yang di-warp ke ruang rujukan (w) menggunakan sauh SIFT.
import cv2, numpy as np, json
A=json.load(open('work/f1a/anchor_copy_4B3E_0.json')); H=np.array(A['H'])
P=np.float32(json.load(open('data/pt9324_ref.json'))['bucu_px'])
G=[ # nama, ref(x,y), w(x,y), jenis
 ('Tepi timur jalan sisi @y900',(325,900),(339,900),'tanah'),
 ('Tepi timur jalan sisi @y1050',(324,1050),(340,1050),'tanah'),
 ('Tepi utara jalan utama @x600',(600,1162),(600,1162),'tanah'),
 ('Tepi utara jalan utama @x420',(420,1162),(420,1163),'tanah'),
 ('Bucu BL struktur berjaring',(449,995),(446,998),'tanah'),
 ('Bucu BD struktur berjaring',(449,1050),(447,1055),'tanah'),
 ('Bumbung 13270 bucu BL',(555,917),(552,912),'bumbung'),
 ('Bumbung 13270 bucu TG',(662,1060),(657,1061),'bumbung'),
]
src=np.float32([g[1] for g in G]); dst=np.float32([g[2] for g in G])
Gm,_=cv2.findHomography(src,dst,0)
res=np.linalg.norm(cv2.perspectiveTransform(src[None],Gm)[0]-dst,axis=1)
for g,r in zip(G,res): print('%-32s sisa %.1f px rujukan (%.2f m)'%(g[0],r,r*0.1344))
H2=H@Gm
p0=cv2.perspectiveTransform(P[None],H)[0]; p1=cv2.perspectiveTransform(P[None],H2)[0]
print('anjakan bucu (px bingkai):',np.round(np.linalg.norm(p1-p0,axis=1),1))
print('ralat pra-GCP pada GCP (px rujukan):',np.round(np.linalg.norm(src-dst,axis=1),1))
json.dump(dict(fn=A['fn'],idx=0,H=H2.tolist(),gcp=[dict(nama=g[0],ref=g[1],w=g[2],jenis=g[3]) for g in G],sisa_px=res.tolist(),poly=p1.tolist()),open('work/f1a/anchor_gcp_4B3E_0.json','w'))
