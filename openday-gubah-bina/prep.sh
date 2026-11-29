#!/usr/bin/env bash
# Builds assets/video (git-ignored) from Drive folder 10S8Wvm7OFy16McDkVHj03uWA9zvLfH2c:
# talent.mp4 (presenter, constant 60 fps, voice cleaned) and one upright 1080x1920 60 fps clip per overlay (native rate).
set -euo pipefail
cd "$(dirname "$0")"; mkdir -p assets/video
V="-c:v libx264 -preset medium -crf 15 -g 60 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709"
ffmpeg -v error -y -i assets/src/talent.mov -map 0:v:0 -map 0:a:0 -vf "fps=60,eq=contrast=1.04:saturation=1.05,unsharp=5:5:0.3:3:3:0" $V \
  -af "highpass=f=90,afftdn=nf=-28,acompressor=threshold=-20dB:ratio=2.5:attack=8:release=120,loudnorm=I=-16:TP=-1.5" -c:a aac -b:a 256k -ar 48000 assets/video/talent.mp4
for f in assets/src/IMG_*; do
  n=$(basename "${f%.*}")
  ffmpeg -v error -y -i "$f" -map 0:v:0 -an -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,fps=60,eq=contrast=1.04:saturation=1.05,unsharp=5:5:0.3:3:3:0" $V "assets/video/$n.mp4"
done
# finished-paving overlays supplied later (2 drone clips, 2 photos): blurred-fill to 9:16 where not vertical
G="eq=contrast=1.04:saturation=1.05,unsharp=5:5:0.5:3:3:0"; V="-c:v libx264 -preset medium -crf 15 -g 60 -pix_fmt yuv420p -an"
ffmpeg -v error -y -i assets/src/drone-vert.mov -map 0:v:0 -vf "scale=1080:1920:flags=lanczos,$G,fps=60" $V assets/video/drone-vert.mp4
ffmpeg -v error -y -i assets/src/drone-land.mov -filter_complex "[0:v:0]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.08[bg];[b]scale=1080:-2:flags=lanczos,$G[fg];[bg][fg]overlay=0:(H-h)/2,fps=60[v]" -map "[v]" $V assets/video/drone-land.mp4
for k in 1 2; do ffmpeg -v error -y -loop 1 -t 3 -i assets/src/paving-$k.jpg -filter_complex "[0:v]split[a][b];[a]scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920,boxblur=30:3,eq=brightness=-0.08[bg];[b]scale=1080:-2:flags=lanczos[fg];[bg][fg]overlay=0:(H-h)/2,fps=60" $V assets/video/paving-$k.mp4; done
