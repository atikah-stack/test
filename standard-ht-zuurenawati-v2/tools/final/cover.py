"""Cover stills straight from RGB (no video compression): t = 2.5 s, hook A fully on, no subtitles/cards."""
import sys; sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/pylib"); sys.path.insert(0,"/tmp/claude-0/s/472480194831/scratchpad/eng2")
import numpy as np, cv2, os
import events; events.HOOK_LAYOUT="A"
from events import hook
from build import *
from src import Source
T=2.5; OUT=sys.argv[1]; os.makedirs(OUT,exist_ok=True)
ev=[dict(e, t0=e["t0"]-T, t1=e["t1"]-T) for e in hook()]
od,idx=render_overlay(ev, 1/FPS, "cover_final")
src=Source(); raw,_=fetch(src,T,1.0,False); f=grade(raw,0.0); f=composite(f,od,idx,0)
img=np.clip(f+0.5,0,255).astype(np.uint8)[...,::-1]
crops={"9x16":(0,1920),"4x5_tengah":(285,1635),"1x1_dianjak_atas":(250,1330)}
for k,(y0,y1) in crops.items():
    c=img[y0:y1]; cv2.imwrite(f"{OUT}/Cover_{k}_{c.shape[1]}x{c.shape[0]}.jpg",c,[cv2.IMWRITE_JPEG_QUALITY,96]); cv2.imwrite(f"{OUT}/Cover_{k}_{c.shape[1]}x{c.shape[0]}.png",c)
print("covers ok")
