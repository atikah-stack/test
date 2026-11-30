#!/usr/bin/env bash
# Final composite: the user's original edit (footage, order, colour, song untouched)
# + transparent hook overlay (renders/hook.mov, 0-3.6 s)
# + the only timing fix: the hard cut to black at 63.43 s becomes a soft 0.5 s fade.
# Render the overlay first: npx hyperframes render -f 60 --format mov --prores-profile 4444 -o renders/hook.mov
set -euo pipefail
cd "$(dirname "$0")"
ffmpeg -v error -y -i assets/src/house-tour.mov -i renders/hook.mov -filter_complex \
 "[0:v]fps=60,setpts=PTS-STARTPTS,format=yuv420p[b];[1:v]setpts=PTS-STARTPTS[h];[b][h]overlay=eof_action=pass:format=auto,fade=t=out:st=62.93:d=0.5,format=yuv420p[v];[0:a]afade=t=out:st=63.2:d=0.4,aresample=48000[a]" \
 -map "[v]" -map "[a]" -c:v libx264 -preset slow -b:v 18M -maxrate 20M -bufsize 40M -profile:v high -level 5.1 -g 120 -pix_fmt yuv420p \
 -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 320k -ar 48000 -movflags +faststart renders/mahligai-house-tour-60-saat.mp4
