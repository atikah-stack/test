SH = "unsharp=13:13:0.30:13:13:0,unsharp=5:5:0.40:5:5:0"
SOIL = "selectivecolor=correction_method=relative:yellows='0 0.07 0.05 0.15':reds='0 0.02 0 0.06':greens='0.12 0 0 0.19'"
SOILHS = "huesaturation=hue=-5:saturation=0.13:intensity=-0.03:colors=r+y:strength=1"
GRADES = {
 # A-roll temu bual: gred asal yang telah diluluskan (hangat semula jadi)
 'A': "colorbalance=rs=0.03:gs=0.01:bs=-0.03:rm=0.02:bm=-0.02,eq=contrast=1.03:saturation=1.04",
 # pembinaan: highlight dikawal, tanah kurang kuning pucat, hijau lebih dalam, clarity + sharpness
 'IMG_3102.mov': "curves=master='0/0.012 0.2/0.17 0.45/0.42 0.65/0.59 0.8/0.735 0.92/0.85 1/0.93'," + SOIL + "," + SOILHS + ",vibrance=intensity=0.05," + SH,
 'IMG_3064.mov': "curves=master='0/0.014 0.2/0.18 0.45/0.43 0.65/0.60 0.8/0.735 0.92/0.84 1/0.92'," + SOIL + "," + SOILHS + ",vibrance=intensity=0.05," + SH,
 'IMG_3089.mov': "colorbalance=rm=-0.02:bm=0.02:rh=-0.01:bh=0.01,curves=master='0/0.015 0.2/0.175 0.45/0.42 0.65/0.59 0.8/0.735 0.92/0.85 1/0.93'," + SOIL + "," + SOILHS + ",vibrance=intensity=0.05," + SH,
 # staf & klien: dinding terlalu terang -> highlight rolloff
 'IMG_7111a.mov': "curves=master='0/0.01 0.25/0.235 0.5/0.48 0.75/0.725 0.9/0.855 1/0.935',colorbalance=rs=0.02:bs=-0.02:rm=0.01:bm=-0.01,eq=contrast=1.03:saturation=1.03,unsharp=5:5:0.30:5:5:0",
 # interior: sudah hangat -> neutral sedikit, kontras ringan
 'IMG_3783.mov': "colorbalance=rm=-0.01:bm=0.01,curves=master='0/0.012 0.25/0.24 0.5/0.49 0.75/0.75 1/0.97',eq=contrast=1.04:saturation=1.02,unsharp=5:5:0.30:5:5:0",
 # drone 94BE: gelap -> angkat midtone, hijau dalam
 'copy_94BE.mov': "curves=master='0/0.02 0.25/0.275 0.5/0.535 0.75/0.77 1/0.97',selectivecolor=correction_method=relative:greens='0.06 0 0 0.08',colorbalance=rs=0.02:bs=-0.01,eq=contrast=1.04:saturation=1.02,unsharp=5:5:0.30:5:5:0",
 # drone BE74: sejuk kebiruan -> panaskan sedikit supaya sepadan
 'copy_BE74.mov': "colorbalance=rs=0.02:bs=-0.02:rm=0.035:bm=-0.035,curves=master='0/0.015 0.5/0.49 1/0.96',selectivecolor=correction_method=relative:greens='0.06 0 0 0.08',eq=contrast=1.04:saturation=1.02,unsharp=5:5:0.30:5:5:0",
}
