"""Object list for the three Fasa 2B test rooms. Coordinates are full-res (1080x1920) at the reference frame.
hull: generous outline; the mask inside it = object pixels (colour/darkness/shadow) found automatically, holes filled,
dilated. keep: polygons that must never be touched (protected items next to the object)."""
OBJ = {}
OBJ["makan_clutter"] = dict(room="makan", t0=41.6, t1=44.75, tref=42.3,
    desc="Bakul merah berisi barang, tangga lipat hitam, batang merah bersandar, papan kekisi, kotak berwarna, beg kelabu",
    hull=[[(806, 838), (840, 838), (842, 925), (952, 925), (955, 1300), (952, 1418), (872, 1418), (828, 1345), (760, 1300), (690, 1268), (686, 1195), (742, 1160), (790, 1090)]],
    keep=[[(590, 870), (767, 870), (767, 1116), (590, 1116)]],     # bedroom door on the far wall
    dark_v=0.62, sat=0.30, dil=11, hullonly=True,
    hull_add=[[(782, 840), (812, 840), (805, 1000), (790, 1060), (790, 1128), (760, 1195), (745, 1195), (750, 1100), (762, 1040)], [(715, 1150), (760, 1150), (760, 1200), (715, 1200)],
              [(855, 1350), (900, 1350), (900, 1418), (855, 1418)]],
    grow=30,
    geo=dict(floor_track=[[(0, 1130), (1080, 1130), (1080, 1920), (0, 1920)]],
             edge_track=[[(770, 640), (900, 640), (900, 835), (770, 835)]],
             door_track=[[(585, 860), (770, 860), (770, 1118), (585, 1118)]],
             edge_top=(821.0, 780.0), soft_column=True,
             floor_pts=dict(fwL=(-400, 1119), fwL_t=(-400, 1106), fw_c=(821, 1119), fw_ct=(821, 1106), c0=(821, 1200), c0_ct=(821, 1191),
                            c1=(927, 1397), c1_t=(927, 1384), r1=(1400, 1480), r1_t=(1400, 1466))),
    dsat=0.2, dval=0.3, roi_pad=90, red_refl=True,
    fill="plane",
    regions=[[[(767, 860), (782, 860), (782, 1117), (767, 1117)]],                     # door frame trim (right side)
             [[(782, 700), (821, 700), (821, 1106), (782, 1106)]],                     # far wall (cream)
             [[(500, 1106), (588, 1106), (588, 1119), (500, 1119)], [(782, 1106), (821, 1106), (821, 1119), (782, 1119)]],   # far-wall skirting
             [[(821, 700), (957, 700), (957, 1383), (927, 1384), (821, 1191)]],        # column face (white)
             [[(821, 1191), (927, 1384), (1010, 1384), (1010, 1440), (927, 1397), (821, 1200)]],   # skirting along column base (towards vanishing point 697,970)
             [[(560, 1119), (821, 1119), (821, 1200), (927, 1397), (1010, 1440), (1010, 1720), (560, 1720)]]],   # floor
    tex=[([[(560, 1124), (816, 1128), (924, 1410), (1000, 1408), (1000, 1720), (560, 1720)]], 0, -300, 12.0)])
OBJ["kel_tangga"] = dict(room="keluarga", t0=22.62, t1=24.0, tref=23.1,
    desc="Tangga lipat hitam, panel hiasan bercorak (belum dipasang) dan baldi merah bersandar di dinding hujung kiri",
    hull=[[(296, 1075), (343, 945), (423, 890), (532, 890), (548, 1000), (544, 1266), (420, 1266), (296, 1222)]],
    keep=[[(640, 1000), (770, 1000), (770, 1340), (640, 1340)]],          # wooden side table (furniture)
    lines={"skirt_top": [(300, 1196), (552, 1204)], "floor": [(300, 1210), (552, 1218)]},
    line_pol={"skirt_top": -1, "floor": 1},
    dsat=0.2, dval=0.25, dshadow=0.07, shadow_r=30, roi_grow=20, tex3=1.0)
OBJ["porch_gulung"] = dict(room="porch", t0=9.4, t1=12.4, tref=11.4,
    desc="Gulungan tikar/paip (sisa kerja) terbaring di tepi lantai porch",
    hull=[[(66, 1141), (170, 1136), (174, 1192), (150, 1199), (95, 1203), (64, 1197)]],
    sat=0.22, dark_v=0.0, dil=5, hullonly=True, grow=0, fill="criminisi", hue=(330, 45), mr_grow=12)
