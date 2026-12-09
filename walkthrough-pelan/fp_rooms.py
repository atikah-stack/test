# room polygons in plan display coords (2296-wide view); scale 1.0187 to 2339px original
K=2339/2296
def R(x0,y0,x1,y1): return [(x0,y0),(x1,y0),(x1,y1),(x0,y1)]
ROOMS={
 'porch':("PORCH",R(857,812,1066,1052)),
 'terr':("TERES",R(1072,860,1253,925)),
 'living':("RUANG TAMU",R(1070,650,1255,808)),
 'dining':("RUANG MAKAN",R(857,650,1064,808)),
 'dry':("DAPUR KERING",[(857,490),(1002,490),(1002,585),(1066,585),(1066,646),(857,646)]),
 'wet':("DAPUR BASAH",R(857,382,1001,488)),
 'wash':("RUANG BASUH",R(1004,490,1068,583)),
 'bathA':("BILIK AIR",R(1004,382,1068,488)),
 'family':("RUANG KELUARGA",R(1258,586,1520,808)),
 'master':("BILIK UTAMA",R(1444,812,1600,1074)),
 'colset':("COLSET",R(1604,812,1693,938)),
 'bath1':("BILIK AIR 1",R(1604,942,1693,1074)),
 'bed3':("BILIK TIDUR 3",[(1484,382),(1626,382),(1626,582),(1443,582),(1443,492),(1484,492)]),
 'bathB':("BILIK AIR",R(1402,382,1482,490)),
 'bed4':("BILIK TIDUR 4",[(1258,382),(1400,382),(1400,492),(1441,492),(1441,582),(1258,582)]),
 'bed5':("BILIK TIDUR 5",R(1070,382,1255,582)),
}
