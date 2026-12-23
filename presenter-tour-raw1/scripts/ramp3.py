# Phase-1 speed-ramp estimate (source timestamps from the raw). Easing = raised-cosine of R s of OUTPUT time, placed in the faster
# neighbour, so 1.0x/1.2x showcase sections keep their exact speed. Prints per-segment edited duration.
import json,sys,numpy as np
R=0.9
SEG=[ # (src_start, src_end, speed, area, camera, kind, justification, room_no or None)
(29.60,35.50,2.6,'Ke Porch','Ikut presenter ke hadapan atas kerikil','walk','Laluan lurus berulang',None),
(35.50,41.00,1.1,'Porch','Masuk bawah bumbung porch, tilt naik ke gable & siling berkipas','room','Reveal porch + gable English Style',1),
(41.00,44.00,2.0,'Ke pintu utama','Forward merentas lantai porch','walk','Laluan',None),
(44.00,47.50,1.2,'Pintu utama','Presenter buka pintu kaligrafi, lalu pintu; exposure luar→dalam','door','Perlahan di pintu — kesinambungan ruang',None),
(47.50,52.50,1.0,'Ruang Tamu','Reveal chandelier + siling bertingkat, presenter beraksi','room','Highlight utama — 1.0x',2),
(52.50,55.00,2.2,'Pan ke Ruang Keluarga','Pan laju kanan (blur 53–55 s)','walk','Pendekkan blur',None),
(55.00,58.50,1.2,'Ruang Keluarga','Forward perlahan, kipas + tingkap berlangsir','room','Ruang terbuka',3),
(58.50,61.50,2.0,'Ke pintu Bilik Tidur Utama','Forward ke pintu kanan','walk','Laluan',None),
(61.50,65.00,1.1,'Bilik Tidur Utama','Lalu pintu, reveal bilik pink + langsir','room','Reveal bilik utama',4),
(65.00,68.00,1.9,'Bilik Tidur Utama — pan','Pan kanan, kipas di hadapan kanta (blur)','walk','Pan kabur — dipercepat',None),
(68.00,70.50,1.3,'Bilik Tidur Utama — tingkap/almari','Forward perlahan ke sudut bilik air','room','Sambungan showcase',None),
(70.50,72.50,1.8,'Ke pintu Bilik Air 1','Forward ke pintu','walk','Laluan pendek',None),
(72.50,78.50,1.2,'Bilik Air 1','Pintu dibuka, statik/pan perlahan — jubin chevron','room','Showcase bilik air',5),
(78.50,80.50,2.6,'Keluar Bilik Air 1','Whip pan kiri (blur 79–80 s)','walk','Whip pan',None),
(80.50,83.50,2.0,'Bilik Tidur Utama — almari built-in','Merentas bilik (sudut berulang)','walk','Sudut ulangan bilik utama',None),
(83.50,88.00,2.6,'Ke Ruang Makan','Keluar bilik utama, merentas ruang keluarga','walk','Laluan berulang',None),
(88.00,91.50,1.2,'Ruang Makan','Langsir emas pintu gelangsar balkoni, lampu dinding, presenter beraksi','room','Reveal ruang makan',6),
(91.50,96.00,2.4,'Ke Bilik Tidur 4','Pan kanan (blur 91–92 s) + koridor pintu bilik','walk','Laluan',None),
(96.00,98.50,1.2,'Pintu Bilik Tidur 4','Presenter buka pintu, reveal dinding biru','door','Reveal',None),
(98.50,102.50,1.2,'Bilik Tidur 4','Pan perlahan kanan — katil, meja, tingkap','room','Showcase',7),
(102.50,106.00,2.4,'Ke Bilik Tidur 3','Keluar + pintu seterusnya (blur 102–103 s)','walk','Laluan',None),
(106.00,108.00,1.2,'Pintu Bilik Tidur 3','Lalu pintu, reveal dinding pink + langsir','door','Reveal',None),
(108.00,113.50,1.3,'Bilik Tidur 3','Pan kanan (kipas lalu 109–110.5 s) ke meja solek','room','Showcase',8),
(113.50,117.50,2.2,'Ke Bilik Tidur 2','Keluar + buka pintu seterusnya','walk','Laluan',None),
(117.50,122.50,1.2,'Bilik Tidur 2','Reveal lilac, permaidani, almari cermin, pan kanan','room','Showcase',9),
(122.50,127.50,2.6,'Ke Bilik Air 2','Keluar (blur 123 s), presenter buka pintu hitam','walk','Masa mati di pintu',None),
(127.50,132.00,1.3,'Bilik Air 2','Reveal jubin kelabu + jalur corak','room','Showcase',10),
(132.00,135.50,2.0,'Bilik Air 2 — sudut ulangan','Statik berulang','walk','Sudut berulang',None),
(135.50,140.50,2.6,'Ke Ruang Dapur','Whip pan (blur 136–137 s) + merentas ruang makan','walk','Laluan',None),
(140.50,146.00,1.2,'Ruang Dapur','Kabinet putih/krim, hob, presenter beraksi','room','Showcase',11),
(146.00,147.50,1.8,'Ke Ruang Dobi','Forward + pan','walk','Pendek',None),
(147.50,150.50,1.2,'Ruang Dobi','Pintu belakang hitam, mesin basuh, jubin dinding','room','Showcase ruang utiliti',12),
(150.50,152.50,1.8,'Ke Bilik Air 3','Presenter buka pintu','walk','Pendek',None),
(152.50,156.50,1.2,'Bilik Air 3','Reveal jubin segi tiga hitam-putih','room','Showcase jubin ciri',13),
(156.50,160.00,1.8,'Bilik Air 3 — sudut ulangan','Pan perlahan berulang','walk','Sudut berulang',None),
(160.00,167.00,2.6,'Keluar ke ruang penutup','Whip pan (161 s) + forward, generator & barang','walk','Laluan + kekacauan',None),
(167.00,169.40,1.0,'Penutup','Presenter bersorak','outro','Penutup 1.0x',14),
]
SB=[(a,b,v) for a,b,v,*_ in SEG]; out=[];T0=0.0
for k,(a,b,V) in enumerate(SB):
    L=b-a; pa=SB[k-1][2] if k>0 else 1.0; pb=SB[k+1][2] if k+1<len(SB) else V
    rin=R if pa<V else 0.0; rout=R if pb<V else 0.0
    need=lambda V_,ri,ro: ri*(pa+V_)/2+ro*(V_+pb)/2
    Vp=V
    if need(V,rin,rout)>L:
        Vp=max((L-rin*pa/2-rout*pb/2)/((rin+rout)/2),max(pa if rin else 1.0,pb if rout else 1.0))
        if need(Vp,rin,rout)>L: f=L/need(Vp,rin,rout); rin*=f; rout*=f
    plat=max(0.0,(L-need(Vp,rin,rout))/Vp); dur=rin+rout+plat
    out.append(dict(src=[a,b],speed=V,peak=round(Vp,2),ramp_in=round(rin,2),hold=round(plat,2),ramp_out=round(rout,2),out=[round(T0,2),round(T0+dur,2)],dur=round(dur,2),
        area=SEG[k][3],cam=SEG[k][4],kind=SEG[k][5],why=SEG[k][6],room=SEG[k][7])); T0+=dur
json.dump(dict(segments=out,total=round(T0,2),src_total=169.4),open(sys.argv[1],'w'),ensure_ascii=False,indent=1)
for s in out: print(f"{s['src'][0]:6.1f}-{s['src'][1]:6.1f} {s['speed']:.1f}x peak {s['peak']:.2f} in {s['ramp_in']:.2f} hold {s['hold']:.2f} out {s['ramp_out']:.2f} -> {s['out'][0]:6.2f}-{s['out'][1]:6.2f} ({s['dur']:.2f}) {s['area']}")
print('TOTAL',round(T0,2))
