#!/usr/bin/env bash
# Working copy of main.mov on the raw (natural-speed) timeline, CFR 60, then light stabilisation (fixed 3% zoom).
# main.mov = raw take with 0-25.6 s at 1x and the rest played 1.5x at 90 fps (all frames kept) -> raw = 1.5*t - 12.8
set -e; cd "$(dirname "$0")"
ffmpeg -nostdin -v error -y -i assets/src/main.mov -vf "setpts='if(lt(T,25.6),T,1.5*T-12.8)/TB',fps=60" -an -c:v libx264 -preset fast -crf 10 -pix_fmt yuv420p assets/video/raw60.mov
ffmpeg -nostdin -v error -y -i assets/video/raw60.mov -vf vidstabdetect=shakiness=5:accuracy=15:result=work/stab.trf -f null -
ffmpeg -nostdin -v error -y -i assets/video/raw60.mov -vf "vidstabtransform=input=work/stab.trf:smoothing=12:optzoom=0:zoom=3:maxshift=16:maxangle=0.008:interpol=bicubic:crop=keep" -c:v libx264 -preset fast -crf 12 -pix_fmt yuv420p assets/video/stab60.mov
echo prep-done
