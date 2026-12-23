# Phase-1 speed-ramp estimate (source timestamps from the raw). Easing = raised-cosine of R s of OUTPUT time, placed in the faster
# neighbour, so 1.0x/1.2x showcase sections keep their exact speed. Prints per-segment edited duration.
import json,sys,numpy as np
R=0.9
SEG=[ # (src_start, src_end, speed, area, camera movement, kind, justification)
(0.00,29.60,1.0,'Presenter — dialog penuh','Statik, presenter di tengah, rumah di belakang','talk','Dialog 1.0x, tiada ramp'),
(29.60,35.00,2.6,'Berjalan ke rumah','Ikut presenter ke hadapan (forward), stabil','walk','Laluan lurus berulang, tiada maklumat baru'),
(35.00,39.00,1.0,'Anjung + gable English Style','Masuk bawah porch, tilt naik ke gable & tingkap arch','highlight','Highlight seni bina luar: gable + tingkap arch'),
(39.00,43.50,2.0,'Merentas anjung ke pintu utama','Forward, pan kecil ke kanan','walk','Laluan anjung'),
(43.50,47.50,1.2,'Pintu utama dibuka','Forward melalui pintu, eksposur berubah luar→dalam','doorway','Lalu pintu — perlahankan, beri masa mata menyesuaikan cahaya'),
(47.50,53.00,1.0,'Ruang Tamu','Presenter beraksi, pan perlahan kiri','highlight','Highlight: chandelier + siling bertingkat dengan lampu cove'),
(53.00,55.00,2.2,'Pan ke ruang keluarga','Pan laju ke kanan (motion blur 54s)','walk','Pan laju — dipercepat untuk elak blur lama'),
(55.00,58.50,1.2,'Ruang Keluarga','Forward perlahan, kipas + langsir emas','room','Reveal ruang terbuka'),
(58.50,61.50,2.0,'Ke pintu bilik tidur','Forward ke pintu kanan','walk','Laluan'),
(61.50,64.50,1.2,'Masuk Bilik Tidur (pink, besar)','Lalu pintu, reveal bilik','doorway','Room reveal'),
(64.50,71.00,1.3,'Bilik Tidur (pink, besar)','Pan kanan ke almari & tingkap (blur 66-67s)','room','Showcase'),
(71.00,72.50,1.5,'Ke pintu bilik air','Forward ke pintu','walk','Pendek'),
(72.50,78.50,1.2,'Bilik Air 1','Statik/pan perlahan, jubin chevron','room','Showcase jubin'),
(78.50,81.00,2.6,'Keluar bilik air','Pan laju kiri (blur 79s)','walk','Whip pan'),
(81.00,84.50,2.0,'Merentas bilik ke pintu keluar','Forward','walk','Laluan berulang'),
(84.50,91.00,1.3,'Ruang Keluarga / dewan','Forward, presenter beraksi','room','Ruang terbuka panjang'),
(91.00,96.00,2.6,'Koridor ke bilik','Pan laju (blur 91-92s) + koridor','walk','Laluan'),
(96.00,102.00,1.2,'Bilik Tidur (biru)','Lalu pintu, pan kanan','room','Showcase'),
(102.00,105.00,2.2,'Keluar → pintu bilik seterusnya','Pan laju (blur 102-103s)','walk','Laluan'),
(105.00,111.00,1.2,'Bilik Tidur (pink muda)','Reveal + pan kanan','room','Showcase'),
(111.00,117.00,2.0,'Pan ke meja solek → keluar ke bilik seterusnya','Pan laju (blur 112-113s), lalu pintu','walk','Laluan'),
(117.00,122.50,1.2,'Bilik Tidur (lilac)','Reveal, almari cermin, permaidani','room','Showcase'),
(122.50,126.00,2.0,'Keluar → pintu bilik air','Pan laju (blur 123s)','walk','Laluan'),
(126.00,131.00,1.2,'Bilik Air 2','Masuk, jubin kelabu + corak','room','Showcase'),
(131.00,135.50,1.6,'Bilik Air 2 (sambungan)','Tilt/pan dalam bilik air','room','Bahagian berulang'),
(135.50,140.00,2.6,'Koridor → ruang makan → dapur','Whip pan (blur 136-137s) + forward','walk','Laluan'),
(140.00,146.00,1.2,'Dapur','Presenter tunjuk kabinet, pan kiri','room','Showcase'),
(146.00,149.00,1.6,'Ke ruang servis / pintu belakang','Forward + pan','walk','Laluan pendek'),
(149.00,151.50,1.2,'Ruang servis (mesin basuh, pintu belakang)','Statik pendek','room','Ruang tambahan — perlu disahkan'),
(151.50,156.00,1.2,'Bilik Air 3','Masuk, jubin segi tiga hitam-putih','room','Showcase jubin'),
(156.00,160.00,1.6,'Bilik Air 3 (sambungan)','Pan dalam bilik air','room','Bahagian berulang'),
(160.00,162.00,2.6,'Keluar bilik air','Whip pan (blur 161s)','walk','Whip pan'),
(162.00,167.00,2.0,'Dapur → ruang makan','Forward','walk','Laluan kembali'),
(167.00,169.40,1.0,'Penutup — presenter bersorak','Statik, presenter lompat/bersorak','outro','Penutup — tamat sebelum whip pan ke siling (169.5s+)'),
]
SB=[(a,b,v) for a,b,v,*_ in SEG]; out=[];T0=0.0
for k,(a,b,V) in enumerate(SB):
    L=b-a; pa=SB[k-1][2] if k>0 else V; pb=SB[k+1][2] if k+1<len(SB) else V
    rin=R if pa<V else 0.0; rout=R if pb<V else 0.0
    need=lambda V_,ri,ro: ri*(pa+V_)/2+ro*(V_+pb)/2
    Vp=V
    if need(V,rin,rout)>L:
        Vp=max((L-rin*pa/2-rout*pb/2)/((rin+rout)/2),max(pa if rin else 1.0,pb if rout else 1.0))
        if need(Vp,rin,rout)>L: f=L/need(Vp,rin,rout); rin*=f; rout*=f
    plat=max(0.0,(L-need(Vp,rin,rout))/Vp); dur=rin+rout+plat
    out.append(dict(src=[a,b],speed=V,peak=round(Vp,2),ramp_in=round(rin,2),hold=round(plat,2),ramp_out=round(rout,2),out=[round(T0,2),round(T0+dur,2)],dur=round(dur,2),
        area=SEG[k][3],cam=SEG[k][4],kind=SEG[k][5],why=SEG[k][6])); T0+=dur
json.dump(dict(segments=out,total=round(T0,2),src_total=169.4),open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
for s in out: print(f"{s['src'][0]:6.1f}-{s['src'][1]:6.1f} {s['speed']:.1f}x peak {s['peak']:.2f} in {s['ramp_in']:.2f} hold {s['hold']:.2f} out {s['ramp_out']:.2f} -> {s['out'][0]:6.2f}-{s['out'][1]:6.2f} ({s['dur']:.2f}) {s['area']}")
print('TOTAL',round(T0,2))
