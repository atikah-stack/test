#!/usr/bin/env bash
# Rebuild the enhanced house tour. Needs: source.mov (original edit, not in git), ffmpeg, node + playwright, python3 + numpy.
set -e; cd "$(dirname "$0")"
Z122="crop=886:1574:97:346,scale=1080:1920:flags=lanczos"; Z118="crop=916:1628:82:292,scale=1080:1920:flags=lanczos"; Z1="null"
seg(){ echo "[v$1]trim=start=$2:end=$3,setpts=PTS-STARTPTS,$4,setsar=1[s$5];"; }
FC="[0:v]fps=60000/1001,split=7[v0][v1][v2][v3][v4][v5][v6];"
FC+=$(seg 0 0 3.0 "$Z1" 0); FC+=$(seg 1 3.0 4.97 "$Z122" 1); FC+=$(seg 2 4.97 8.98 "$Z1" 2)
FC+=$(seg 3 9.48 11.70 "$Z122" 3); FC+=$(seg 4 11.70 17.90 "$Z1" 4)
FC+=$(seg 5 17.90 19.52 "$Z118" 5); FC+=$(seg 6 19.52 999 "$Z1" 6)
FC+="[s0][s1][s2][s3][s4][s5][s6]concat=n=7:v=1:a=0,format=yuv420p[v]"
ffmpeg -y -i source.mov -filter_complex "$FC" -map "[v]" -c:v libx264 -crf 12 base.mp4
python3 sfx.py
AF="[0:a]aresample=48000,asplit[a0][a1];[a0]atrim=0:9.00,asetpts=PTS-STARTPTS[p1];[a1]atrim=start=9.46,asetpts=PTS-STARTPTS[p2];[p1][p2]acrossfade=d=0.04:c1=tri:c2=tri,highpass=f=70,equalizer=f=250:t=q:w=1:g=-1.5:enable='lt(t,20.9)',equalizer=f=3200:t=q:w=1.2:g=2.5:enable='lt(t,20.9)'[m];[1:a]volume=0.9[s];[m][s]amix=inputs=2:normalize=0:duration=first[mx]"
ffmpeg -y -i source.mov -i sfx.wav -filter_complex "$AF" -map "[mx]" -c:a pcm_s24le premix.wav
node render.js "$PWD/ov" 60000/1001 71.64
# Chromium writes fully opaque frames as RGB; mixed formats glitch ffmpeg, so force RGBA
python3 -c "import glob;from PIL import Image;[Image.open(p).convert('RGBA').save(p) for p in glob.glob('ov/f_*.png') if Image.open(p).mode!='RGBA']"
mkdir -p ../output
ffmpeg -y -i base.mp4 -framerate 60000/1001 -i ov/f_%05d.png -i premix.wav -filter_complex "[1:v]format=rgba[o];[0:v][o]overlay=0:0:format=auto:eof_action=pass,format=yuv420p[v];[2:a]loudnorm=I=-14:TP=-1.0:LRA=11,aresample=48000[a]" \
  -map "[v]" -map "[a]" -c:v libx264 -preset slow -crf 16 -profile:v high -level 4.2 -maxrate 25M -bufsize 50M -c:a aac -b:a 320k -movflags +faststart -shortest ../output/house-tour-umar-hanif-9x16.mp4
