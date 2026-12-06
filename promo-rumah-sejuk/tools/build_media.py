import subprocess, json, os
R='assets/src/raw/'
TM="zscale=tin=arib-std-b67:pin=bt2020:min=bt2020nc:t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=tonemap=mobius:param=0.3:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p"
G="eq=contrast=1.03:saturation=1.04,colorbalance=rs=0.01:bs=-0.01"
G3="eq=brightness=0.06:gamma=1.25:contrast=1.04:saturation=1.05"
# talent pieces: (clip, a, b)
P=[('1',1.95,10.42),
   ('2',0.0,7.70),('2',7.90,14.12),('2',14.33,17.32),('2',17.66,24.28),('2',24.52,28.40),('2',28.76,31.40),('2',31.54,33.32),
   ('3',1.22,8.06),('3',8.60,10.66),
   ('4',1.30,8.74),('4',8.94,16.30)]
t=0.0; segs=[]
for i,(c,a,b) in enumerate(P):
    d=round(b-a,3); segs.append(dict(i=i,clip=c,a=a,b=b,start=round(t,3),dur=d)); t+=d
json.dump(segs,open('tools/segs.json','w'),indent=1)
TALK=round(t,3); print('talk total',TALK)
def M(c,x):
    for s in segs:
        if s['clip']==c and s['a']-1e-6<=x<=s['b']+1e-6: return round(s['start']+x-s['a'],3)
    raise Exception(f'unmapped {c} {x}')
json.dump({'TALK':TALK},open('tools/total.json','w'))
if os.environ.get('SKIPMEDIA'): raise SystemExit
procs=[]
def run(cmd):
    procs.append(subprocess.Popen(cmd))
    if len(procs)>=4:
        for p in procs: p.wait()
        procs.clear()
# video per piece (60fps sources -> 30fps)
for s in segs:
    g=G3 if s['clip']=='3' else G
    run(['ffmpeg','-v','error','-y','-ss',str(s['a']),'-t',str(s['dur']+0.08),'-i',R+s['clip']+'.MOV','-vf',f"{TM},scale=1080:1920:flags=lanczos,{g},setsar=1",'-an','-r','30','-c:v','libx264','-preset','slow','-crf','12','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',f"assets/shots/p{s['i']:02d}.mp4"])
# b-roll
for name,src,ss,d,hdr in [('bata1','bata_merah.mp4',0.0,3.0,False),('bata2','bata_merah.mp4',6.0,2.5,False),('bata3','bata_merah.mp4',12.0,3.0,False),('bata4','bata_merah.mp4',15.5,3.0,False),
                          ('foil1','IMG_2320.MOV',0.3,4.4,True),('foil2','IMG_2319.MOV',1.0,3.0,True),('foil3','IMG_2319.MOV',4.2,3.0,True)]:
    vf=(TM+',' if hdr else '')+"scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,"+G+",setsar=1"
    run(['ffmpeg','-v','error','-y','-ss',str(ss),'-t',str(d),'-i',R+src,'-vf',vf,'-an','-r','30','-c:v','libx264','-preset','slow','-crf','12','-pix_fmt','yuv420p','-color_primaries','bt709','-color_trc','bt709','-colorspace','bt709','-movflags','+faststart',f"assets/shots/{name}.mp4"])
for p in procs: p.wait()
# audio: cleaned per clip, then pieces with micro fades, concat, loudness
for c in '1234':
    subprocess.run(['ffmpeg','-v','error','-y','-i',R+c+'.MOV','-vn','-af','highpass=f=80,afftdn=nr=8:nf=-42','-ar','48000','-ac','1',f'assets/src/c{c}.wav'],check=True)
ins=[];fc=[]
for s in segs:
    ins+=['-i',f"assets/src/c{s['clip']}.wav"]
for k,s in enumerate(segs):
    fc.append(f"[{k}:a]atrim={s['a']}:{s['b']},asetpts=PTS-STARTPTS,afade=t=in:d=0.012,afade=t=out:st={round(s['dur']-0.015,3)}:d=0.015[a{k}]")
fc.append("".join(f"[a{k}]" for k in range(len(segs)))+f"concat=n={len(segs)}:v=0:a=1,loudnorm=I=-14:TP=-1.5:LRA=9[o]")
subprocess.run(['ffmpeg','-v','error','-y']+ins+['-filter_complex',";".join(fc),'-map','[o]','-ar','48000','-ac','2','-c:a','aac','-b:a','256k','assets/shots/talk.m4a'],check=True)
print('done')
