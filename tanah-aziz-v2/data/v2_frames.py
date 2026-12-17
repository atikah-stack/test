# Semakan pantas: komposit bingkai output terpilih -> lembaran kontak (tiada video). Guna: python3 data/v2_frames.py out.jpg t1 t2 ...
import sys, cv2, numpy as np; sys.path.insert(0, 'data')
import v2_render as V
CU = V.cues(); V.build_sprites(V.IDS, [c['html'] for c in CU])
ims = []
for t in map(float, sys.argv[2:]):
    F, nm = V.compose(int(round(t * 25))); F = V.subtitles(F, t, CU)
    im = cv2.resize(np.clip(F, 0, 255).astype(np.uint8), (360, 640), interpolation=cv2.INTER_AREA)
    cv2.putText(im, f'{t:.2f} {nm}', (6, 22), 0, 0.6, (0, 255, 255), 2); ims.append(im)
while len(ims) % 6: ims.append(np.zeros_like(ims[0]))
cv2.imwrite(sys.argv[1], np.vstack([np.hstack(ims[i:i + 6]) for i in range(0, len(ims), 6)]), [cv2.IMWRITE_JPEG_QUALITY, 88])
