"""V2.1: dialog V1 (a_final.wav, tidak diubah) + 4 SFX sintesis, 16 dB bawah suara setempat; sifar mutlak dari 25.62 s."""
import json, numpy as np, soundfile as sf
from scipy.signal import butter, sosfiltfilt
x,sr=sf.read('work/a_final.wav'); N=len(x); rng=np.random.default_rng(21)
lg=json.load(open('work/overlay_log.json')); first=lambda n:min(r[0] for r in lg if r[1]==n)/30     # bingkai grafik sebenar
def whoosh(d=.18):
    n=int(d*sr); t=np.arange(n)/n; z=rng.standard_normal(n+4000); lo=sosfiltfilt(butter(2,[350,1400],'band',fs=sr,output='sos'),z)[2000:-2000]; hi=sosfiltfilt(butter(2,[1200,4200],'band',fs=sr,output='sos'),z)[2000:-2000]
    return ((1-t)*lo/lo.std()+t*.7*hi/hi.std())*np.sin(np.pi*t**.8)**2
def tick(d=.08): t=np.arange(int(d*sr))/sr; return np.sin(2*np.pi*2100*t)*np.exp(-t/.012)*np.minimum(1,t/.001)*np.minimum(1,(d-t)/.01)
def pop(f,d=.10):
    t=np.arange(int(d*sr))/sr; ph=2*np.pi*np.cumsum(f*(1+.5*np.exp(-t/.012)))/sr; return np.sin(ph)*np.exp(-t/.026)*np.minimum(1,t/.003)*np.minimum(1,(d-t)/.015)
S=[('whoosh RM361,000',first('pr2'),whoosh(),16),('detik 2,187 kps',first('n2187'),tick(),16),('pop 4 bilik tidur',first('bed'),pop(620),16),('pop 3 bilik air',first('bath'),pop(520),16)]
fx=np.zeros(N); m=x.mean(1)
for n,t,s,db in S:
    i=int(round(t*sr)); w=m[max(0,i-int(.5*sr)):i+int(.5*sr)]; fr=w[:len(w)//480*480].reshape(-1,480); r=np.sqrt((fr**2).mean(1)); v=np.sqrt((r[r>r.max()*.1]**2).mean())
    e=np.abs(s)>np.abs(s).max()*.1; s=s*v*10**(-db/20)/np.sqrt((s[e]**2).mean()); fx[i:i+len(s)]+=s
    loc=np.sqrt((m[i:i+len(s)]**2).mean()); print(f'{n}: {t:.3f} s, {len(s)/sr:.2f} s, suara setempat {20*np.log10(v):.1f} dB, SFX -{db} dB, puncak {20*np.log10(abs(s).max()):.1f}, suara tepat pada masa itu {20*np.log10(loc+1e-9):.1f} dB')
y=x+fx[:,None]; y[int(25.595*sr):]=0  # awal 25 ms supaya sisa bingkai AAC tidak melepasi 25.62
sf.write('work/a_v2.wav',y,sr,subtype='PCM_24'); print('puncak',20*np.log10(abs(y).max()),'baki',abs(y[int(25.62*sr):]).max())
