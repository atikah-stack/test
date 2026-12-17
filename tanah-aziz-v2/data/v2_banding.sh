#!/bin/bash
# Pratonton banding SEBELUM | SELEPAS (720p, kiri-kanan) untuk bahagian yang dihaluskan. Tidak menimpa fail lama.
# Guna: bash data/v2_banding.sh <lama_mula> <lama_tempoh> <baharu.mp4> <keluaran.mp4> [audio: baharu|lama]
set -e
OLD=renders/TA-V2-PRATONTON-GERAKAN-720x1280-25fps.mp4
FT=/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf
SS="$1"; DUR="$2"; NEW="$3"; OUT="$4"; AU="${5:-baharu}"
LAB="drawtext=fontfile=$FT:fontsize=34:fontcolor=white:box=1:boxcolor=black@0.55:boxborderw=12:x=24:y=24:text"
if [ "$AU" = lama ]; then AM="0:a"; else AM="1:a"; fi
ffmpeg -y -v error -ss "$SS" -t "$DUR" -i "$OLD" -i "$NEW" -filter_complex \
 "[0:v]setpts=PTS-STARTPTS,$LAB='SEBELUM',tpad=stop_mode=clone:stop_duration=2[a];[1:v]setpts=PTS-STARTPTS,$LAB='SELEPAS',tpad=stop_mode=clone:stop_duration=2[b];[a][b]hstack=shortest=0,trim=duration=$(python3 -c "import sys;print(max(float(sys.argv[1]),float(sys.argv[2])))" "$DUR" "$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$NEW")")[v]" \
 -map "[v]" -map "$AM" -c:v libx264 -preset fast -crf 19 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$OUT"
echo "$OUT"
