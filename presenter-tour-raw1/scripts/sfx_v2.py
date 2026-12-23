# Procedurally synthesised SFX (no external libraries/services) + mix under presenter voice. Output times are PREVIEW times.
import numpy as np,sys,json,subprocess,wave
S=sys.argv[1]; SR=48000; rng=np.random.default_rng(7)
def env(n,a,d):  # attack/decay exponential envelope
    t=np.arange(n)/SR; e=np.minimum(1,t/max(a,1e-4))*np.exp(-np.maximum(0,t-a)/d); return e
def db(x,peak): return x/np.abs(x).max()*10**(peak/20)
def bp_noise(n,f0,f1,q=1.2):
    # swept band-pass via FFT-free resonator (2-pole), freq sweep f0->f1
    x=rng.standard_normal(n); y=np.zeros(n); y1=y2=0.0
    fs=np.geomspace(f0,f1,n)
    for i in range(n):
        w=2*np.pi*fs[i]/SR; r=np.exp(-w/(2*q)); a1=-2*r*np.cos(w); a2=r*r
        y0=x[i]*(1-r)-a1*y1-a2*y2; y[i]=y0; y2=y1; y1=y0
    return y
def sweep_sine(n,f0,f1,shape=np.geomspace): ph=2*np.pi*np.cumsum(shape(f0,f1,n))/SR; return np.sin(ph)
def lp(x,a=0.15):
    y=np.zeros_like(x); s=0.0
    for i,v in enumerate(x): s+=a*(v-s); y[i]=s
    return y
FX={}
n=int(.22*SR); FX['thump']=db(sweep_sine(n,140,55)*env(n,.004,.07)+0.25*lp(rng.standard_normal(n),.3)*env(n,.001,.01),-24)
n=int(.55*SR); w=bp_noise(n,350,2600,1.0); e=np.sin(np.pi*np.linspace(0,1,n))**2*np.linspace(.4,1,n); FX['whoosh_br']=db(w*e,-27)
n=int(.12*SR); c=rng.standard_normal(n)*env(n,.0005,.004); c2=np.roll(rng.standard_normal(n)*env(n,.0005,.006),int(.045*SR)); FX['click']=db(lp(c+0.7*c2,.5),-27)
def nope(f0,f1,dur,peak):
    n=int(dur*SR); t=np.arange(n)/SR; f=np.linspace(f0,f1,n); ph=2*np.pi*np.cumsum(f)/SR
    tone=np.sin(ph)+0.35*np.sin(2*ph)+0.12*np.sin(3*ph)   # soft, rounded "buzz"
    e=np.minimum(1,t/.006)*np.clip((dur-t)/.04,0,1)*np.exp(-t/(dur*0.9)); return db(lp(tone*e,.35),peak)
FX['nope1']=nope(560,470,.13,-23); FX['nope2']=nope(420,300,.20,-22)
n=int(1.0*SR); w=bp_noise(n,180,1400,0.8); e=(np.linspace(0,1,n)**2)*np.clip((1-np.linspace(0,1,n))*6,0,1); FX['whoosh_drone']=db(w*e,-28)
n=int(.16*SR); FX['pop']=db(sweep_sine(n,900,1500)*env(n,.002,.035),-29)
n=int(.7*SR); w=bp_noise(n,500,3200,1.1); e=np.sin(np.pi*np.linspace(0,1,n))**1.5; FX['whoosh_tour']=db(w*e,-29)
# cue list: (preview_time_of_sync_point, fx, offset_of_sync_point_within_fx, note)
CUES=[(0.00,'thump',0.0,'Hook pop-in (baris 1)'),
      (5.10,'whoosh_br',0.30,'Masuk B-roll English Style (puncak pada cut 5.10)'),
      (5.95,'click',0.0,'Cut ke detail tingkap arch'),
      (6.97,'nope1',0.0,'❌ pertama — “Tak duk,”'),
      (7.35,'nope2',0.0,'❌ kedua — “tak duk.”'),
      (18.10,'whoosh_drone',0.70,'Masuk drone + blueprint (puncak pada dissolve 18.10)'),
      (20.40,'pop',0.0,'Angka “1,794 FT²” muncul'),
      (28.90,'whoosh_tour',0.45,'“Jom ikut abang.” → pecutan masuk house tour (28.90)')]
v=subprocess.run(['ffmpeg','-v','error','-i',S+'/full/w/audio_v2_voice.wav','-f','f32le','-ac','2','-ar',str(SR),'-'],capture_output=True).stdout
voice=np.frombuffer(v,np.float32).reshape(-1,2).copy(); fxbus=np.zeros_like(voice)
log=[]
for t,name,off,note in CUES:
    x=FX[name]; s0=int(round((t-off)*SR)) if (t-off)>=0 else 0; s1=min(len(fxbus),s0+len(x))
    fxbus[s0:s1]+=x[:s1-s0,None]; log.append(dict(start=round(s0/SR,3),sync=t,dur=round(len(x)/SR,3),fx=name,peak_dbfs=round(float(20*np.log10(np.abs(x).max())),1),note=note))
mix=voice+fxbus; pk=np.abs(mix).max(); 
if pk>0.97: mix*=0.97/pk
with wave.open(S+'/full/w/audio_v2.wav','wb') as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((np.clip(mix,-1,1)*32767).astype(np.int16).tobytes())
# voice-vs-sfx check: voice RMS (dBFS) in +-150 ms window around each cue vs sfx peak
for L in log:
    a,b=int((L['sync']-0.15)*SR),int((L['sync']+0.15)*SR); a=max(a,0)
    L['voice_rms_dbfs']=round(float(20*np.log10(np.sqrt((voice[a:b]**2).mean())+1e-9)),1)
    L['sfx_rms_dbfs']=round(float(20*np.log10(np.sqrt((fxbus[a:b]**2).mean())+1e-9)),1)
json.dump(log,open(S+'/v2/sfx_log.json','w'),ensure_ascii=False,indent=1)
for L in log: print(L)
for k,x in FX.items():
    with wave.open(S+f'/v2/sfx_{k}.wav','wb') as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes())
