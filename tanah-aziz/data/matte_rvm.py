# Matte presenter dengan RobustVideoMatting (ONNX, CPU). Output: alpha kelabu 8-bit -> FFV1 tanpa kehilangan.
# Guna: python3 matte_rvm.py <model> <mula_s> <tamat_s> <out.mkv> [downsample]
import onnxruntime as ort, numpy as np, cv2, subprocess, sys, time
mdl,t0,t1,out=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),sys.argv[4]; ds=float(sys.argv[5]) if len(sys.argv)>5 else 0.25
so=ort.SessionOptions(); so.intra_op_num_threads=4
S=ort.InferenceSession(mdl,so,providers=['CPUExecutionProvider'])
cap=cv2.VideoCapture('assets/src/raw-presenter-1.mov'); fps=cap.get(cv2.CAP_PROP_FPS)
i0=int(round(t0*fps)); i1=int(round(t1*fps)); cap.set(cv2.CAP_PROP_POS_FRAMES,i0)
rec=[np.zeros([1,1,1,1],np.float32)]*4; dr=np.array([ds],np.float32)
ff=subprocess.Popen(['ffmpeg','-y','-v','error','-f','rawvideo','-pix_fmt','gray','-s','1080x1920','-r',str(fps),'-i','-','-c:v','ffv1','-level','3',out],stdin=subprocess.PIPE)
st=time.time(); n=0
for i in range(i0,i1):
    ok,f=cap.read()
    if not ok: break
    x=cv2.cvtColor(f,cv2.COLOR_BGR2RGB).astype(np.float32).transpose(2,0,1)[None]/255
    fgr,pha,*rec=S.run(None,{'src':x,'r1i':rec[0],'r2i':rec[1],'r3i':rec[2],'r4i':rec[3],'downsample_ratio':dr})
    ff.stdin.write((pha[0,0]*255+0.5).clip(0,255).astype(np.uint8).tobytes()); n+=1
ff.stdin.close(); ff.wait(); print(out,n,'bingkai',f'{n/(time.time()-st):.2f} fps')
