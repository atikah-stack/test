# Post-render QC on the exported MP4: stream checks, full decode, black/frozen frame scan, loudness, contact sheets.
import subprocess,json,sys,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont
S=sys.argv[1]; V=sys.argv[2]; Q=S+'/'+(sys.argv[4] if len(sys.argv)>4 else 'full/qc')+'/'; import os; os.makedirs(Q,exist_ok=True)
pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-of','json',V],capture_output=True,text=True).stdout)
vs=[s for s in pr['streams'] if s['codec_type']=='video'][0]; au=[s for s in pr['streams'] if s['codec_type']=='audio'][0]
info=dict(w=vs['width'],h=vs['height'],codec=vs['codec_name'],profile=vs.get('profile'),pix=vs['pix_fmt'],r=vs['r_frame_rate'],avg=vs['avg_frame_rate'],nb=int(vs['nb_frames']),vdur=float(vs['duration']),
          acodec=au['codec_name'],ar=au['sample_rate'],ach=au['channels'],adur=float(au['duration']),size_mb=round(int(pr['format']['size'])/1e6,1),br_mbps=round(int(pr['format']['bit_rate'])/1e6,2))
# full decode scan
cap=cv2.VideoCapture(V); prev=None; lum=[]; diff=[]; n=0; thumbs={}
lg=json.load(open(S+'/'+(sys.argv[3] if len(sys.argv)>3 else 'full/w')+'/render_log.json')); want=set()
for t in np.arange(0,info['vdur'],1.0): want.add(int(round(t*30)))
while True:
    ok,f=cap.read()
    if not ok: break
    g=cv2.cvtColor(cv2.resize(f,(270,480)),cv2.COLOR_BGR2GRAY).astype(np.float32); lum.append(float(g.mean()))
    diff.append(float(np.abs(g-prev).mean()) if prev is not None else 0.0); prev=g
    if n in want: thumbs[n]=cv2.resize(f,(216,384))[...,::-1]
    n+=1
info['decoded_frames']=n
lum=np.array(lum); diff=np.array(diff)
info['black_frames']=[i for i in range(n) if lum[i]<8]
frz=[i for i in range(1,n) if diff[i]<0.05]; info['frozen_frames']=len(frz); info['frozen_list']=frz[:40]
# loudness
r=subprocess.run(['ffmpeg','-hide_banner','-i',V,'-t','28.9','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr
info['loud_I']=[l.strip() for l in r.splitlines() if l.strip().startswith('I:')][-1]; info['true_peak']=[l.strip() for l in r.splitlines() if 'Peak:' in l][-1]
# audio gap scan around presenter (silence >0.6 s inside dialogue)
r=subprocess.run(['ffmpeg','-hide_banner','-i',V,'-t','28.9','-af','silencedetect=n=-40dB:d=0.6','-f','null','-'],capture_output=True,text=True).stderr
info['silences_presenter']=[l.split('] ')[1] for l in r.splitlines() if 'silence_' in l]
json.dump(info,open(Q+'qc.json','w'),indent=1)
# contact sheet 1 s
fnt=ImageFont.truetype(S+'/raw1s/assets/fonts/Poppins-SemiBold.ttf',18)
ks=sorted(thumbs); cols=12; rows=(len(ks)+cols-1)//cols
sheet=Image.new('RGB',(cols*216,rows*410),'white'); d=ImageDraw.Draw(sheet)
for i,k in enumerate(ks):
    x,y=216*(i%cols),410*(i//cols); sheet.paste(Image.fromarray(thumbs[k]),(x,y)); e=lg['log'][k]
    d.text((x+4,y+386),f"{k/30:5.1f}s  {e[2][:9]} {e[3]:.1f}×",font=fnt,fill=(0,0,0))
sheet.save(Q+'contact_1s.jpg',quality=82)
print(json.dumps({k:v for k,v in info.items() if k!='frozen_list'},indent=1))
