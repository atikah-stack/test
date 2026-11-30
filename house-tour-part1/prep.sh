#!/usr/bin/env bash
# Builds the cut presenter track (assets/video/base.mp4) from the untouched original and cuts.json,
# one segment at a time (low memory), then joins them losslessly.
# Each cut alternates a subtle punch-in (100% / 106%) so jump cuts read as intentional;
# 12 ms audio fades on every edit stop clicks. Colour is not graded. 25 fps CFR = source rate.
# Overlay stills are upscaled to 1080x1920 (cover) for the composition.
set -euo pipefail
cd "$(dirname "$0")"
T=assets/video/seg; rm -rf $T; mkdir -p $T
python3 -c "
import json
for i, s in enumerate(json.load(open('cuts.json'))):
    print(i, s['src_in'], round(s['src_out'] - s['src_in'], 3))" | while read i ss d; do
  if (( i % 2 )); then Z="scale=1146:2036:flags=lanczos,crop=1080:1920:33:40"; else Z="null"; fi
  ffmpeg -v error -y -ss $ss -i assets/src/original.mov -t $d -vf "fps=25,$Z,setsar=1,format=yuv420p" \
    -af "aresample=48000,highpass=f=75,afftdn=nr=8:nf=-40,afade=t=in:d=0.012,afade=t=out:st=$(python3 -c "print(round($d-0.012,3))"):d=0.012" \
    -c:v libx264 -preset slow -crf 14 -g 50 -threads 4 -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
    -c:a pcm_s16le -ar 48000 $T/$(printf %02d $i).mov < /dev/null
done
ls $T/*.mov | sed "s|^|file '$PWD/|; s|$|'|" > $T/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $T/list.txt -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart assets/video/base.mp4
rm -rf $T
mkdir -p assets/img
for n in kucing office porch; do
  ffmpeg -v error -y -i assets/src/$n.png -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920" -q:v 2 assets/img/$n.jpg
done
ffprobe -v error -show_entries format=duration -of csv=p=0 assets/video/base.mp4
