#!/usr/bin/env bash
# Builds assets/video (git-ignored) from Drive folder 10S8Wvm7OFy16McDkVHj03uWA9zvLfH2c.
# Presenter at its native 60 fps with natural correction, light denoise and subtle sharpening;
# overlays upright 1080x1920 60 fps; landscape items fitted over a blurred fill (no stretching).
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p assets/video
V="-c:v libx264 -preset slow -crf 14 -g 60 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
G="hqdn3d=1.5:1.5:3:3,eq=contrast=1.04:saturation=1.04:gamma=0.99,colorbalance=rm=.01:bm=-.01,unsharp=5:5:0.35:3:3:0"
ffmpeg -v error -y -i assets/src/talent.mov -map 0:v:0 -map 0:a:0 -vf "fps=60,$G" $V \
  -af "highpass=f=90,afftdn=nf=-28,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-16:TP=-1.5" -c:a aac -b:a 320k -ar 48000 assets/video/talent.mp4
for f in assets/src/IMG_*; do
  n=$(basename "${f%.*}")
  ffmpeg -v error -y -i "$f" -map 0:v:0 -an -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=60,$G" $V "assets/video/$n.mp4"
done
ffmpeg -v error -y -i assets/src/drone-vert.mp4 -map 0:v:0 -an -vf "scale=1080:1920:flags=lanczos,fps=60,$G" $V assets/video/drone-vert.mp4
FILL="split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.08[bg];[b]scale=1080:-2:flags=lanczos,$G[fg];[bg][fg]overlay=0:(H-h)/2,fps=60[v]"
ffmpeg -v error -y -i assets/src/drone-land.mp4 -filter_complex "[0:v:0]$FILL" -map "[v]" -an $V assets/video/drone-land.mp4
for k in 1 2; do ffmpeg -v error -y -loop 1 -t 3 -i assets/src/paving-$k.jpg -filter_complex "[0:v]$FILL" -map "[v]" -an $V assets/video/paving-$k.mp4; done
