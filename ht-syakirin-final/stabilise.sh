#!/usr/bin/env bash
# Light stabilisation of standard1 (SDR already). CFR 60, fixed 4% zoom, capped shift/angle -> no bent doors, no black edges.
set -e; cd "$(dirname "$0")"
ffmpeg -nostdin -v error -y -i assets/src/standard1.mov -vf fps=60,vidstabdetect=shakiness=5:accuracy=15:result=work/stab.trf -f null -
ffmpeg -nostdin -v error -y -i assets/src/standard1.mov -vf "fps=60,vidstabtransform=input=work/stab.trf:smoothing=12:optzoom=0:zoom=4:maxshift=18:maxangle=0.008:interpol=bicubic:crop=keep" -an -c:v libx264 -preset fast -crf 12 -pix_fmt yuv420p assets/video/stab60.mov
echo stab-done
