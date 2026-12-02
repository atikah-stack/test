#!/usr/bin/env bash
# Part 2 media prep (low memory, one piece at a time).
#  assets/video/base.mp4  : the presenter take cut by cuts_plan.py; alternate passages punched in 6%
#                           so the remaining jump cuts read as camera moves; 12 ms audio fades on every edit.
#  assets/video/hook.mp4  : 3.4 s bathtub cold open (source 04:51.8), voice not used.
#  assets/video/ov-*.mp4  : muted B-roll from the Drive folder, auto-rotated to 1080x1920, 25 fps,
#                           trimmed and slowed (60 fps sources) exactly as OVERLAY-PLAN.md.
set -euo pipefail
cd "$(dirname "$0")"
V=assets/video; T=$V/seg; rm -rf $T; mkdir -p $T
python3 -c "
import importlib.util
s=importlib.util.spec_from_file_location('c','cuts_plan.py'); c=importlib.util.module_from_spec(s); s.loader.exec_module(c)
t=0.0
for a,b,*_ in sorted(c.REMOVE):
    if a>t: print(round(t,3), round(a-t,3))
    t=b
if t<c.SRC_DUR: print(round(t,3), round(c.SRC_DUR-t,3))" | nl -v0 | while read i ss d; do
  if (( i % 2 )); then Z="scale=1146:2036:flags=lanczos,crop=1080:1920:33:40"; else Z="null"; fi
  ffmpeg -v error -y -ss $ss -i assets/src/original.mov -t $d -vf "fps=25,$Z,setsar=1,format=yuv420p" \
    -af "aresample=48000,highpass=f=75,afftdn=nr=8:nf=-40,afade=t=in:d=0.012,afade=t=out:st=$(python3 -c "print(round($d-0.012,3))"):d=0.012" \
    -c:v libx264 -preset slow -crf 15 -g 50 -threads 4 -colorspace bt709 -color_primaries bt709 -color_trc bt709 \
    -c:a pcm_s16le -ar 48000 $T/$(printf %02d $i).mov < /dev/null
done
ls $T/*.mov | sed "s|^|file '$PWD/|; s|$|'|" > $T/list.txt
ffmpeg -v error -y -f concat -safe 0 -i $T/list.txt -c:v copy -c:a aac -b:a 320k -ar 48000 -movflags +faststart $V/base.mp4
rm -rf $T
[ -f $V/hook.mp4 ] || ffmpeg -v error -y -ss 291.8 -i assets/src/original.mov -t 3.4 -vf "fps=25,setsar=1,format=yuv420p" -an -c:v libx264 -preset slow -crf 14 -g 25 $V/hook.mp4
O=assets/src/ov
ov() { # name src start dur speed
  ffmpeg -v error -y -ss $3 -t $4 -i $O/$2 -vf "setpts=PTS/$5,fps=25,scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920,setsar=1,format=yuv420p" -an \
    -c:v libx264 -preset slow -crf 15 -g 25 $V/ov-$1.mp4 < /dev/null; }
ov panning dapur-panning.mov 2.0 5.05 1
ov kering2 dapur-kering2.mov 0 4.48 1
ov basah2 dapur-basah2.mov 0 3.2 0.85
ov laundry laundry.mov 0 1.89 0.75
ov master1 tandas-master1.mov 0 4.15 1
ov master2 tandas-master2.mov 0 2.25 0.9
ov kering1 dapur-kering1.mov 0 3.45 1
ov basah1 dapur-basah1.mov 0 3.7 1
ov bilik3 bilik3.mov 0.6 1.79 0.6
# cross-dissolve covers for the 01:30 edit and the source's own zoom jump at 98.96 (original frames just before each jump)
ffmpeg -v error -y -ss 93.78 -i assets/src/original.mov -t 0.48 -vf "fps=25,setsar=1,format=yuv420p" -an -c:v libx264 -preset slow -crf 15 $V/dz1.mp4
ffmpeg -v error -y -ss 98.6 -i assets/src/original.mov -t 0.36 -vf "fps=25,scale=1146:2036:flags=lanczos,crop=1080:1920:33:40,setsar=1,format=yuv420p" -an -c:v libx264 -preset slow -crf 15 $V/dz2.mp4
mkdir -p assets/img
ffmpeg -v error -y -i $O/ilustrasi-master.png -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920" -q:v 2 assets/img/ilustrasi-master.jpg
ffmpeg -v error -y -i $O/ilustrasi-wardrobe.png -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920" -q:v 2 assets/img/ilustrasi-wardrobe.jpg
cp ../house-tour-part1/assets/img/master.png assets/img/visual-3d.png
ffmpeg -v error -y -i $O/ilustrasi-keluarga.png -vf "scale=1080:1920:force_original_aspect_ratio=increase:flags=lanczos,crop=1080:1920" -q:v 2 assets/img/ilustrasi-keluarga.jpg
# glitch SFX for the hook (synthetic, deterministic): stepped noise bursts + bit-crushed tone, 0.45 s
ffmpeg -v error -y -f lavfi -i "aevalsrc='0.5*sin(2*PI*(180+900*mod(floor(t*28),5))*t)*(1-eq(mod(floor(t*40),3),1))+0.35*(random(1)-0.5)*(mod(floor(t*33),2))':s=48000:d=0.45" -af "acrusher=bits=6:samples=8,afade=t=out:st=0.33:d=0.12,volume=0.9" -c:a libmp3lame -b:a 192k assets/sfx/glitch.mp3
for f in $V/*.mp4; do echo "$f $(ffprobe -v error -show_entries format=duration -of csv=p=0 $f)"; done
