import json,subprocess,numpy as np,cv2,glob,os,hashlib
F='../FINAL_Azimah_BangloSplitLevel_1080x1920.mp4'; P=json.load(open('plan_m3.json')); sel=np.load('sel_m.npy'); Q={}
pr=json.loads(subprocess.run(['ffprobe','-v','error','-show_streams','-show_format','-count_frames','-of','json',F],capture_output=True,text=True).stdout)
v=[s for s in pr['streams'] if s['codec_type']=='video'][0]
Q['streams']=[s['codec_type'] for s in pr['streams']]; Q['audio_streams']=sum(s['codec_type']=='audio' for s in pr['streams'])
Q.update(codec=v['codec_name'],profile=v.get('profile'),w=v['width'],h=v['height'],pix=v['pix_fmt'],fps=v['r_frame_rate'],avg_fps=v['avg_frame_rate'],
  frames=int(v['nb_read_frames']),duration=float(pr['format']['duration']),size_bytes=int(pr['format']['size']),bitrate_kbps=int(pr['format']['bit_rate'])//1000,
  color=[v.get('color_space'),v.get('color_primaries'),v.get('color_transfer'),v.get('color_range')],faststart=None)
with open(F,'rb') as f: head=f.read(4096); Q['faststart']=head.find(b'moov')!=-1 and (head.find(b'mdat')==-1 or head.find(b'moov')<head.find(b'mdat'))
h=hashlib.md5(); f=open(F,'rb')
for c in iter(lambda:f.read(1<<20),b''): h.update(c)
Q['md5']=h.hexdigest()
# frame-exact colour/footage check on frames WITHOUT graphics: final frame n vs master frame sel[n]
gfx=set(int(os.path.basename(p)[2:7]) for p in glob.glob('ovf3/o_*.png'))
cand=[n for n in range(0,len(sel),97) if n not in gfx][:30]
def grab(path,idx,passthru):
    vf=f"select=eq(n\\,{idx}),scale=in_color_matrix=bt709:in_range=tv:flags=accurate_rnd+full_chroma_int"
    a=['ffmpeg','-v','quiet','-i',path,'-map','0:v:0']+(['-fps_mode','passthrough'] if passthru else [])+['-vf',vf,'-frames:v','1','-pix_fmt','bgr24','-f','rawvideo','-']
    return np.frombuffer(subprocess.run(a,capture_output=True).stdout,np.uint8).reshape(1920,1080,3).astype(float)
D=[]
for n in cand[:12]:
    a=grab(F,n,False); b=grab('../dl/master.bin',int(sel[n]),True); D.append((n,int(sel[n]),round(float(np.abs(a-b).mean()),3),round(float((a-b).mean()),3)))
Q['colour_check']=D
# safe zone
bad=0;bb=[9999,0,9999,0]
for p in glob.glob('ovf3/o_*.png'):
    al=cv2.imread(p,cv2.IMREAD_UNCHANGED)[:,:,3]; ys,xs=np.where(al>200)
    if len(xs)==0: continue
    bb=[min(bb[0],xs.min()),max(bb[1],xs.max()),min(bb[2],ys.min()),max(bb[3],ys.max())]
    bad+= xs.min()<100 or xs.max()>900 or ys.min()<250 or ys.max()>1470
Q['overlay_frames']=len(gfx); Q['safe_zone_violations']=int(bad); Q['overlay_bbox']=[int(x) for x in bb]
d=np.diff(sel); Q['sel']=dict(first=int(sel[0]),last=int(sel[-1]),monotonic=bool((d>=0).all()),repeats=int((d==0).sum()),max_step=int(d.max()))
# content check vs brief
SPEC={'PORCH':"27’ × 26’",'VERANDA':"15’ × 5’",'RUANG TAMU':"17’ × 15’",'RUANG MAKAN':"16’ × 8’",'BILIK TIDUR 4':"12’ × 11’",'BILIK AIR 2':"7’ × 5’",'BILIK UTILITI':"11’ × 9’",
 'BILIK TIDUR 3':"14’ × 11’",'RUANG DAPUR':"10’ × 10’",'RUANG DOBI':"6’ × 4’",'BILIK AIR 3':"6’ × 4’",'RUANG KELUARGA':"13’ × 11’",'BILIK TIDUR 2':"13’ × 10’",
 'BILIK TIDUR UTAMA':"19’ × 13’",'WALK-IN CLOSET':"8’ × 7’",'BILIK AIR 1':"6’ × 5’"}
got={g['t1']:g['t2'] for g in P['graphics'] if g['kind']=='room'}
po=[g for g in P['graphics'] if g['kind']=='porch'][0]; got['PORCH']=po['t1'].replace('PORCH ','')
Q['dims_ok']=all(got.get(k)==v for k,v in SPEC.items()) and len(got)==16; Q['dims_mismatch']={k:(v,got.get(k)) for k,v in SPEC.items() if got.get(k)!=v}
Q['texts']=sorted(set(x for g in P['graphics'] for x in (g.get('t1'),g.get('t2'),g.get('t3')) if x and x not in('landskap','split','imprint')))
Q['price_text']=any('RM' in t or 'HARGA' in t.upper() for t in Q['texts'])
o=sorted(g['out'] for g in P['graphics']); Q['graphic_overlap']=any(o[i][1]>o[i+1][0] for i in range(len(o)-1))
json.dump(Q,open('qc_final.json','w'),ensure_ascii=False,indent=1); print(json.dumps(Q,ensure_ascii=False,indent=1))
