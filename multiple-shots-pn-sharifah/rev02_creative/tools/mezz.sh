#!/bin/bash
# $1 source path, $2 out mp4 : HLG -> SDR BT.709 (same chain as proxies), 1080x1920, native fps, near-lossless
in="$1"; out="$2"
trc=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$in")
if [ "$trc" = "arib-std-b67" ]; then
 vf="zscale=t=linear:npl=203:tin=arib-std-b67:pin=bt2020:min=bt2020nc:rin=tv,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0:peak=4.9,zscale=t=bt709:m=bt709:r=tv:w=1080:h=1920:f=lanczos,format=yuv444p"
else vf="scale=1080:1920:flags=lanczos,format=yuv444p"; fi
ffmpeg -nostdin -v error -y -i "$in" -an -vf "$vf" -c:v libx264 -preset fast -crf 10 -g 1 -color_primaries bt709 -color_trc bt709 -colorspace bt709 "$out"
