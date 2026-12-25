# Matte presenter V4 (RVM resnet50, ONNX CPU) untuk julat sumber terpilih sahaja, disampel 30 fps (sumber ~60 fps).
# Output FFV1 kelabu 1080x1920 (cache): work/matte/m_{a}_{b}.mkv, bingkai k = masa sumber a + k/30.
import onnxruntime as ort, numpy as np, cv2, subprocess, os, time
RANGES = [(0.00, 4.75), (18.00, 22.70), (82.30, 90.50), (102.60, 105.90)]
so = ort.SessionOptions(); so.intra_op_num_threads = 4
S = ort.InferenceSession('../tanah-aziz/work/models/rvm_resnet50_fp32.onnx', so, providers=['CPUExecutionProvider'])
for t0, t1 in RANGES:
    out = f'work/matte/m_{t0:.2f}_{t1:.2f}.mkv'
    if os.path.exists(out): continue
    cap = cv2.VideoCapture('assets/src/raw-presenter-v4.mov'); FPS = cap.get(cv2.CAP_PROP_FPS)
    cap.set(cv2.CAP_PROP_POS_MSEC, max(0, t0 - 0.3) * 1000)
    rec = [np.zeros([1, 1, 1, 1], np.float32)] * 4; dr = np.array([0.25], np.float32)
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', '1080x1920', '-r', '30', '-i', '-',
                           '-c:v', 'ffv1', '-level', '3', out + '.tmp.mkv'], stdin=subprocess.PIPE)
    st = time.time(); k = 0; n = int(round((t1 - t0) * 30))
    while k < n:
        ok, f = cap.read()
        if not ok: break
        tf = cap.get(cv2.CAP_PROP_POS_MSEC) / 1000
        x = cv2.cvtColor(f, cv2.COLOR_BGR2RGB).astype(np.float32).transpose(2, 0, 1)[None] / 255
        if tf < t0 + k / 30 - 0.012 and tf < t0 - 0.1: pass
        if tf + 0.012 < t0 + k / 30:                       # bingkai pra-gulung / antara: kemas kini keadaan sahaja jika dekat
            if tf > t0 - 0.3: _, _, *rec = S.run(None, {'src': x, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr}) if (round(tf * FPS) % 4 == 0) else (None, None, *rec)
            continue
        fgr, pha, *rec = S.run(None, {'src': x, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr})
        ff.stdin.write((pha[0, 0] * 255 + 0.5).clip(0, 255).astype(np.uint8).tobytes()); k += 1
    ff.stdin.close(); ff.wait(); os.rename(out + '.tmp.mkv', out); print(out, k, f'{k / (time.time() - st):.2f} fps', flush=True)
