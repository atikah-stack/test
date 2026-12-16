import json, subprocess, numpy as np
C=json.load(open('work/f2/filler_calon.json')); d=np.load('work/f2_db.npy')
WC='/root/.cache/hyperframes/whisper/whisper.cpp/build/bin/whisper-cli'; M='/root/.cache/hyperframes/whisper/models/ggml-large-v3.bin'
def tr(a,b,prompt=True):
    subprocess.run(['ffmpeg','-v','error','-y','-ss',str(a),'-t',str(b-a),'-i','work/f2/src16.wav','-af','apad=pad_dur=0.6','work/f2/c.wav'],check=True)
    cmd=[WC,'-m',M,'-l','ms','-t','4','-nt','-f','work/f2/c.wav']
    if prompt: cmd+=['--prompt','Err, erm, emm, aa, hmm. Ramai orang tanya Abe, err, Abe.']
    return ' '.join(subprocess.run(cmd,capture_output=True,text=True).stdout.split())
for c in C:
    pb=float(d[int(c['s']*100)-15:int(c['s']*100)].min()); pa=float(d[int(c['e']*100):int(c['e']*100)+15].min())
    c['jeda_sebelum_db']=round(pb,1); c['jeda_selepas_db']=round(pa,1)
    c['konteks']=tr(c['s']-0.7,c['e']+0.7); c['calon']=tr(c['s']-0.02,c['e']+0.02)
    print(c,flush=True)
json.dump(C,open('work/f2/filler_kelas.json','w'),indent=1,ensure_ascii=False)
