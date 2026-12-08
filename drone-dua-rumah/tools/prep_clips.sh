#!/bin/bash
# D-Log M -> Rec.709 (G2 "natural warm"), 25 fps -> 30 fps by playing every source frame once (0.833x, no duplicated frames),
# scaled to 1080 wide keeping the source aspect, centre-cropped <=2 px to 1920 high. Output time = source time x 1.2.
set -e
cd "$(dirname "$0")/.."
G="curves=all='0/0.01 0.2/0.15 0.5/0.5 0.8/0.86 1/1',eq=saturation=1.25:gamma=0.98,colorbalance=rs=0.02:gs=0.0:bs=-0.03:rm=0.03:bm=-0.03:rh=0.02:bh=-0.02"
for n in "$@"; do
  f=$(ls assets/raw/*_${n}_*.mov)
  ffmpeg -v error -y -i "$f" -an -vf "setpts=PTS*1.2,fps=30,format=yuv444p10le,$G,scale=1080:-2:flags=lanczos,crop=1080:1920,format=yuv420p,setsar=1" \
    -c:v libx264 -preset slow -crf 12 -profile:v high -g 15 -movflags +faststart -color_primaries bt709 -color_trc bt709 -colorspace bt709 "assets/clips/d${n}.mp4"
  echo "d${n}: $(ffprobe -v error -show_entries stream=width,height,r_frame_rate:format=duration -of csv=p=0 assets/clips/d${n}.mp4 | tr '\n' ' ')"
done
