#!/bin/bash
# $1 source, $2 out, $3 W, $4 H, $5 crf, $6 gop, $7 pixfmt : HLG (BT.2020, ARIB STD-B67) -> SDR BT.709 via linear light, BT.709 primaries, Hable tone map
in="$1"; out="$2"
if ffprobe -v error -select_streams v:0 -show_entries stream=color_transfer -of csv=p=0 "$in" | grep -q "arib-std-b67"; then
 vf="zscale=t=linear:npl=203:tin=arib-std-b67:pin=bt2020:min=bt2020nc:rin=tv,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0:peak=4.9,zscale=t=bt709:m=bt709:r=tv:w=$3:h=$4:f=lanczos,format=$7"
else echo "NOT HLG: $in" >&2; exit 3; fi
ffmpeg -nostdin -v error -y -i "$in" -an -vf "$vf" -c:v libx264 -preset fast -crf $5 -g $6 -color_primaries bt709 -color_trc bt709 -colorspace bt709 "$out"
