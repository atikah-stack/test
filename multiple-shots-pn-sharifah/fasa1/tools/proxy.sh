#!/bin/bash
# $1 input, $2 output proxy (540x960, SDR BT.709, native fps, intra-ish)
in="$1"; out="$2"
trc=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$in")
if [ "$trc" = "arib-std-b67" ]; then
 vf="zscale=t=linear:npl=203:tin=arib-std-b67:pin=bt2020:min=bt2020nc:rin=tv,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0:peak=4.9,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=540:960:flags=lanczos"
else vf="scale=540:960:flags=lanczos,format=yuv420p"; fi
ffmpeg -nostdin -v error -y -i "$in" -vf "$vf" -an -c:v libx264 -crf 18 -preset veryfast -g 6 "$out"
