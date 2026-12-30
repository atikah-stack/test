#!/usr/bin/env bash
# Rebuild ignored media from the Drive original.
set -e; cd "$(dirname "$0")"
mkdir -p assets/src assets/video work renders
[ -f assets/src/IMG_original.mov ] || curl -L -o assets/src/IMG_original.mov "https://drive.usercontent.google.com/download?id=1Vzd93i6BSePNDyugcooT6QGXBCXb7yDz&export=download&confirm=t"
ffmpeg -nostdin -y -i assets/src/IMG_original.mov -vf "zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1080:1920:flags=lanczos" -r 60 -c:v libx264 -preset fast -crf 14 -c:a pcm_s16le assets/video/sdr60.mov
python3 cleancut.py
