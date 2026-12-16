# Audio suntingan: potong ikut EDL (sempadan bingkai), fade 8 ms setiap potongan, kemudian rantai pembersihan dialog.
import numpy as np, subprocess, sys, json
sys.path.insert(0,'data'); from edl_v2 import KEEP
SR=48000
x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i','assets/src/raw-presenter-1.mov','-vn','-ac','1','-ar',str(SR),'-f','f32le','-']),np.float32)
fd=int(0.008*SR); ramp=np.sin(np.linspace(0,np.pi/2,fd))**2; parts=[]
for a,b,_ in KEEP:
    s=x[int(a/25*SR):int(b/25*SR)].copy(); s[:fd]*=ramp; s[-fd:]*=ramp[::-1]; parts.append(s)
y=np.concatenate(parts); y.astype(np.float32).tofile('work/f2/cut.f32'); print('sampel',len(y),len(y)/SR,'s')
chain='highpass=f=85,afftdn=nf=-50:nr=10:tn=1,equalizer=f=250:t=q:w=1.2:g=-2,equalizer=f=3500:t=q:w=1.5:g=2,acompressor=threshold=-22dB:ratio=2.5:attack=8:release=160:makeup=1'
m=subprocess.run(['ffmpeg','-v','info','-f','f32le','-ar',str(SR),'-ac','1','-i','work/f2/cut.f32','-af',chain+',loudnorm=I=-14:TP=-1.5:LRA=7:print_format=json','-f','null','-'],capture_output=True,text=True).stderr
j=json.loads(m[m.rfind('{'):])
ln=f"loudnorm=I=-14:TP=-1.5:LRA=7:measured_I={j['input_i']}:measured_TP={j['input_tp']}:measured_LRA={j['input_lra']}:measured_thresh={j['input_thresh']}:offset={j['target_offset']}:linear=true"
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','work/f2/cut.f32','-af',chain+','+ln+',aresample=48000','-c:a','pcm_s24le','work/f2/audio_v2.wav'],check=True)
subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','work/f2/cut.f32','-c:a','pcm_s24le','work/f2/audio_v2_mentah.wav'],check=True)
print(subprocess.run(['ffmpeg','-v','info','-i','work/f2/audio_v2.wav','-af','ebur128=peak=true','-f','null','-'],capture_output=True,text=True).stderr.split('Summary:')[-1])
