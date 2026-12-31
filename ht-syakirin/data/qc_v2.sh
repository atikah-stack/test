set -e
F=deliverables/HT_SYAKIRIN_V2.mp4
printf "file 'v2_0.mp4'\nfile 'v2_1.mp4'\nfile 'v2_2.mp4'\nfile 'v2_3.mp4'\n" > work/v2.txt
ffmpeg -v error -y -f concat -safe 0 -i work/v2.txt -i work/a_v2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -ar 48000 -movflags +faststart $F
ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,avg_frame_rate,r_frame_rate,nb_frames,duration,bit_rate,pix_fmt,color_space,color_range,sample_rate -of compact $F
(ffprobe -v error -select_streams v -show_entries packet=pts_time -of csv=p=0 $F | tr -d , | sort -g | awk 'NR>1{d=$1-p;if(d>m)m=d;if(n==""||d<n)n=d}{p=$1}END{print "selang bingkai min/maks",n,m}') &
(ffmpeg -hide_banner -i $F -vf "scale=270:480,blackdetect=d=0.03:pix_th=0.08" -an -f null - 2>&1 | grep black_start || echo "tiada bingkai hitam dikesan") &
(ffmpeg -hide_banner -i $F -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak):"; ffmpeg -v error -y -i $F -vn -c:a pcm_f32le work/qa2.wav; python3 - <<'P'
import soundfile as sf,numpy as np,json
x,sr=sf.read('work/qa2.wav'); print('maks audio dari 25.62:',abs(x[int(25.62*sr):]).max(),' dari 25.65:',abs(x[int(25.65*sr):]).max())
a,_=sf.read('work/a_final.wav'); n=min(len(a),len(x),26*sr); e=x[:n]-a[:n]; print('beza vs dialog V1 di luar SFX (12-17 s): %.1f dB'%(20*np.log10(np.sqrt((e[12*sr:17*sr]**2).mean())+1e-12)),' offset',int(np.argmax(np.correlate(x[12*sr:12*sr+48000,0],a[12*sr+2000:12*sr+46000,0],'valid')))-2000)
b=[r for p in range(4) for r in json.load(open(f'work/log2_{p}.json'))]
hk=[r for r in b if r[1].startswith('v2/hk')]; print('hook bingkai',min(r[0] for r in hk),max(r[0] for r in hk),'x',min(r[2] for r in hk),max(r[3] for r in hk),'y',min(r[4] for r in hk),max(r[5] for r in hk))
o=[r for r in b if not r[1].startswith('v2/hk')]; print('luar zon x60-1020/y220-1500:',[r for r in o if r[2]<60 or r[3]>1020 or r[4]<220 or r[5]>1500][:3]); print('label',len({r[1] for r in b if r[1].startswith('v2/n')}),'pelan',len({r[1] for r in b if r[1].startswith('v2/p')}))
P
) &
wait
