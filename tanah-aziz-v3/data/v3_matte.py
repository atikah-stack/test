# Matte presenter V3 (RVM resnet50, ONNX CPU) untuk julat sumber terpilih sahaja. Output FFV1 kelabu 1080x1920 (cache).
# Guna: python3 data/v3_matte.py
import onnxruntime as ort, numpy as np, cv2, subprocess, os, time
RANGES = [(0.00, 4.40), (34.90, 39.20), (44.50, 48.00), (66.40, 75.80), (61.40, 65.40), (88.00, 94.80)]
so = ort.SessionOptions(); so.intra_op_num_threads = 4
S = ort.InferenceSession('../tanah-aziz/work/models/rvm_resnet50_fp32.onnx', so, providers=['CPUExecutionProvider'])
for t0, t1 in RANGES:
    out = f'work/matte/m_{t0:.2f}_{t1:.2f}.mkv'
    if os.path.exists(out): continue
    cap = cv2.VideoCapture('assets/src/raw-presenter-v3.mov'); i0, i1 = int(round(t0 * 25)), int(round(t1 * 25))
    cap.set(cv2.CAP_PROP_POS_FRAMES, i0)
    rec = [np.zeros([1, 1, 1, 1], np.float32)] * 4; dr = np.array([0.25], np.float32)
    # pra-gulung 10 bingkai untuk menstabilkan keadaan berulang
    ff = subprocess.Popen(['ffmpeg', '-y', '-v', 'error', '-f', 'rawvideo', '-pix_fmt', 'gray', '-s', '1080x1920', '-r', '25', '-i', '-',
                           '-c:v', 'ffv1', '-level', '3', out + '.tmp.mkv'], stdin=subprocess.PIPE)
    st = time.time()
    for i in range(i0, i1):
        ok, f = cap.read()
        if not ok: break
        x = cv2.cvtColor(f, cv2.COLOR_BGR2RGB).astype(np.float32).transpose(2, 0, 1)[None] / 255
        fgr, pha, *rec = S.run(None, {'src': x, 'r1i': rec[0], 'r2i': rec[1], 'r3i': rec[2], 'r4i': rec[3], 'downsample_ratio': dr})
        ff.stdin.write((pha[0, 0] * 255 + 0.5).clip(0, 255).astype(np.uint8).tobytes())
    ff.stdin.close(); ff.wait(); os.rename(out + '.tmp.mkv', out); print(out, i1 - i0, f'{(i1 - i0) / (time.time() - st):.2f} fps', flush=True)
