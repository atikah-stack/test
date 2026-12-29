#!/bin/bash
# full-res 1080x1920 SDR still: $1 source path, $2 time, $3 out png
in="$1"; t="$2"; out="$3"
trc=$(ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$in")
if [ "$trc" = "arib-std-b67" ]; then
 vf="zscale=t=linear:npl=203:tin=arib-std-b67:pin=bt2020:min=bt2020nc:rin=tv,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0:peak=4.9,zscale=t=bt709:m=bt709:r=tv,format=yuv420p,scale=1080:1920:flags=lanczos"
else vf="scale=1080:1920:flags=lanczos"; fi
ffmpeg -nostdin -v error -y -ss "$t" -i "$in" -frames:v 1 -vf "$vf" "$out"
