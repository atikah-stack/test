import json,subprocess,numpy as np
F='../zudi_final.mp4'
pr=json.loads(subprocess.run(["ffprobe","-v","error","-show_format","-show_streams","-of","json",F],capture_output=True,text=True).stdout)
print('streams',[(s['codec_type'],s.get('codec_name'),s.get('profile'),s.get('width'),s.get('height'),s.get('pix_fmt'),s.get('r_frame_rate'),s.get('nb_frames'),s.get('color_space')) for s in pr['streams']])
print('dur',pr['format']['duration'],'size MB',int(pr['format']['size'])/1e6,'bitrate Mbps',int(pr['format']['bit_rate'])/1e6)
h=subprocess.run(["head","-c","64",F],capture_output=True).stdout; print('moov early (faststart):', b'moov' in open(F,'rb').read(200000))
# frame-to-frame difference: detect frozen / repeated frames
p=subprocess.Popen(["ffmpeg","-v","error","-i",F,"-vf","scale=108:192","-pix_fmt","gray","-f","rawvideo","-"],stdout=subprocess.PIPE)
prev=None; diffs=[]
while True:
    b=p.stdout.read(108*192)
    if len(b)<108*192: break
    a=np.frombuffer(b,np.uint8).astype(int)
    if prev is not None: diffs.append(np.abs(a-prev).mean())
    prev=a
diffs=np.array(diffs); print('decoded frames',len(diffs)+1,'min diff',diffs.min().round(3),'frames diff<0.05:',int((diffs<0.05).sum()))
print('lowest diffs at', [(int(i+1),round(float(diffs[i]),3)) for i in np.argsort(diffs)[:5]])
