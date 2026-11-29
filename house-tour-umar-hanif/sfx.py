import numpy as np, wave
SR=48000; DUR=71.70
rng=np.random.default_rng(7)
def env(n,a,d): t=np.arange(n)/SR; return np.minimum(t/a,1)*np.exp(-t/d)
def lp(x,c):  # one-pole lowpass
    c=np.broadcast_to(np.asarray(c,float),x.shape); k=np.exp(-2*np.pi*c/SR)
    y=np.zeros_like(x); s=0.0
    for i in range(len(x)): s=(1-k[i])*x[i]+k[i]*s; y[i]=s
    return y
def impact():
    n=int(1.2*SR); t=np.arange(n)/SR
    f=48+60*np.exp(-t/0.05); boom=np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.003,0.35)
    nz=lp(rng.standard_normal(n),900)*env(n,0.001,0.06)*2.5
    return np.tanh(1.6*(boom+nz))*0.9
def pop(f0=700,f1=1300,g=0.35):
    n=int(0.14*SR); t=np.arange(n)/SR
    f=f0+(f1-f0)*np.minimum(t/0.04,1); x=np.sin(2*np.pi*np.cumsum(f)/SR)*env(n,0.002,0.03)
    return x*g
def whoosh(L=0.5,g=0.25):
    n=int(L*SR); t=np.arange(n)/SR
    x=rng.standard_normal(n); sh=np.sin(np.pi*t/L)**2
    hi=x-lp(x,400); y=lp(hi,2500+2500*t/L)
    return y/np.max(np.abs(y))*sh*g
def tick(g=0.18):
    return whoosh(0.28,g*0.7)+np.pad(pop(1100,1600,g),(int(0.18*SR),0))[:int(0.28*SR)]
track=np.zeros(int(DUR*SR)+SR)
def put(t,x):
    i=int(t*SR); track[i:i+len(x)]+=x
put(0.03,impact()); put(0.36,pop(500,900,0.30)); put(0.50,pop(600,1000,0.25)); put(2.62,whoosh(0.45,0.18))
put(4.80,whoosh(0.4,0.16)); put(7.05,whoosh(0.35,0.10))
put(10.70,whoosh(0.5,0.20)); put(11.78,pop(650,1200,0.30)); put(14.10,whoosh(0.45,0.10))
put(15.02,pop(800,1300,0.24)); put(16.24,pop(800,1300,0.24)); put(17.40,whoosh(0.45,0.16))
put(20.83,pop(650,1150,0.26)); put(63.58,pop(650,1150,0.28))
for s in [21.7,24.6,28.4,31.6,34.7,40.7,44.8,48.3,52.0,56.7,59.4,62.3]:
    put(s-0.5-0.2, tick(0.16))
track=track[:int(DUR*SR)]
st=np.stack([track,track],1)
w=wave.open('sfx.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR)
w.writeframes((np.clip(st,-1,1)*32767).astype(np.int16).tobytes()); w.close()
print('peak',np.abs(track).max())
