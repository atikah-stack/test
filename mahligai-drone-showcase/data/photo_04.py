# REVISI 04 — Babak 06 (25.00-30.00): foto penyerahan kunci ASAL. Tiada pemegang tempat: modul ini hanya berjalan jika foto wujud.
# Peraturan: nisbah aspek asal dikekalkan (tiada regangan/mampatan), wajah & kunci tidak dilindungi teks, zum sinematik lembut,
# video berakhir dengan foto ini. Latar bagi ruang kosong = foto yang sama dikaburkan (tiada jalur hitam).
import cv2, numpy as np, glob, os
from PIL import Image, ImageOps
W, H = 1080, 1920
def find_photo():
    L = sorted(glob.glob('assets/src/photo/*'))
    return L[0] if L else None
def load(path):
    im = ImageOps.exif_transpose(Image.open(path)).convert('RGB')          # orientasi EXIF betul
    return cv2.cvtColor(np.asarray(im), cv2.COLOR_RGB2BGR)
def faces(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY); c = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    return c.detectMultiScale(g, 1.1, 6, minSize=(max(24, img.shape[1] // 40),) * 2)
class Photo:
    def __init__(self, path, text_h=420):
        self.img = load(path); h, w = self.img.shape[:2]; self.path = path; self.F = faces(self.img)
        s = W / w                                                           # muat lebar penuh, nisbah aspek dikekalkan
        if h * s > H - text_h - 260: s = (H - text_h - 260) / h               # potret tinggi: kecilkan supaya ada ruang teks
        self.s = s; self.pw, self.ph = int(round(w * s)), int(round(h * s))
        self.py = 230 + text_h + 40                                          # foto di bawah blok teks (teks tidak pernah menindih foto)
        self.py = min(self.py, H - 300 - self.ph) if self.py + self.ph > H - 300 else self.py
        bg = cv2.resize(self.img, (W, int(round(h * W / w))) if h * W / w >= H else (int(round(w * H / h)), H), interpolation=cv2.INTER_AREA)
        y0 = (bg.shape[0] - H) // 2; x0 = (bg.shape[1] - W) // 2; bg = bg[y0:y0 + H, x0:x0 + W]
        self.bg = (cv2.GaussianBlur(bg, (0, 0), 40).astype(np.float32) * 0.55)
    def frame(self, t, t0=25.0):
        u = (t - t0) / 5.0; z = 1.0 + 0.05 * (u * u * (3 - 2 * u))           # zum sinematik lembut 1.00 -> 1.05 (seragam, tiada herotan)
        pw, ph = int(round(self.pw * z)), int(round(self.ph * z)); P = cv2.resize(self.img, (pw, ph), interpolation=cv2.INTER_AREA if z * self.s < 1 else cv2.INTER_CUBIC).astype(np.float32)
        F = self.bg.copy(); cx, cy = W // 2, self.py + self.ph // 2; x0, y0 = cx - pw // 2, cy - ph // 2
        xa, ya = max(0, x0), max(0, y0); xb, yb = min(W, x0 + pw), min(H, y0 + ph)
        F[ya:yb, xa:xb] = P[ya - y0:yb - y0, xa - x0:xb - x0]; return F
    def report(self):
        h, w = self.img.shape[:2]
        return dict(fail=os.path.basename(self.path), asal=f'{w}x{h}', nisbah=round(w / h, 4), dipapar=f'{self.pw}x{self.ph}', nisbah_dipapar=round(self.pw / self.ph, 4),
                    y_foto=self.py, wajah_dikesan=len(self.F))
