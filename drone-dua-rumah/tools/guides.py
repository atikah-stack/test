"""Copy chosen snapshot frames to preview/ and draw safe-zone guide versions."""
import sys
from PIL import Image, ImageDraw, ImageFont
D = sys.argv[1]
f = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 26)
for name, t in [("01_hook", "2.8s"), ("02_counter_pin", "10.2s"), ("03_closing", "16.4s"), ("04_outro", "19s")]:
    im = Image.open(f"{D}/" + next(x for x in __import__("os").listdir(D) if x.endswith(f"-at-{t}.png"))).convert("RGB")
    im.save(f"preview/{name}.jpg", quality=92)
    d = ImageDraw.Draw(im)
    for x in (90, 990): d.line([(x, 0), (x, 1920)], fill=(255, 70, 70), width=2)
    for y in (288, 1536): d.line([(0, y), (1080, y)], fill=(255, 70, 70), width=2)
    d.line([(540, 0), (540, 1920)], fill=(0, 230, 255), width=2); d.line([(918, 1000), (918, 1920)], fill=(255, 150, 0), width=2)
    d.text((100, 250), "safe zone atas (288)", fill=(255, 70, 70), font=f); d.text((100, 1546), "safe zone bawah (1536)", fill=(255, 70, 70), font=f)
    d.text((552, 1880), "X = 540", fill=(0, 230, 255), font=f); d.text((700, 1010), "ikon kanan →", fill=(255, 150, 0), font=f)
    im.save(f"preview/{name}_GUIDE.jpg", quality=88)
