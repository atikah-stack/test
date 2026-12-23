set -e
enc="-c:v libx264 -crf 17 -preset medium -profile:v high -pix_fmt yuv420p -color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv -movflags +faststart"
aud="-f lavfi -i anullsrc=r=48000:cl=stereo"
cd /tmp/claude-0/s/472480194831/scratchpad/engY && python3 qc.py /tmp/claude-0/s/472480194831/scratchpad/yati/p2/PREVIEW_FASA2_PN_YATI.mp4 /tmp/claude-0/s/472480194831/scratchpad/yati/log_PREVIEW_FASA2_PN_YATI.json /tmp/claude-0/s/472480194831/scratchpad/yati/qc2.json > /tmp/claude-0/s/472480194831/scratchpad/yati/qc2.txt
cut(){ ffmpeg -nostdin -v error -y -ss $2 -t $3 -i /tmp/claude-0/s/472480194831/scratchpad/yati/p2/PREVIEW_FASA2_PN_YATI.mp4 $enc -c:a aac -b:a 128k /tmp/claude-0/s/472480194831/scratchpad/yati/p2/out/$1.mp4; ffmpeg -nostdin -v error -y -ss $2 -t $3 -i /tmp/claude-0/s/472480194831/scratchpad/yati/p2/PREVIEW_FASA2_PN_YATI.mp4 -i /tmp/claude-0/s/472480194831/scratchpad/yati/safeguide/f_00000.png -filter_complex "[0:v][1:v]overlay=0:0" -map 0:a $enc -c:a aac -b:a 128k /tmp/claude-0/s/472480194831/scratchpad/yati/p2/out/$4.mp4; }
cut P1_hook 0 4.6 P1b_hook_zon_selamat
cut P2_info_hartanah 3.7 5.3 P2b_info_zon_selamat
python3 -c "
import json
for l in json.load(open('/tmp/claude-0/s/472480194831/scratchpad/yati/qc2.json'))['labels']: print(f\"{l['o0']-0.3:.3f} {l['o1']-l['o0']+0.5:.3f}\")" > /tmp/claude-0/s/472480194831/scratchpad/yati/labcuts.txt
i=0; : > /tmp/claude-0/s/472480194831/scratchpad/yati/lablist.txt; : > /tmp/claude-0/s/472480194831/scratchpad/yati/lablistb.txt
while read a d; do ffmpeg -nostdin -v error -y -ss $a -t $d -i /tmp/claude-0/s/472480194831/scratchpad/yati/p2/PREVIEW_FASA2_PN_YATI.mp4 -an $enc /tmp/claude-0/s/472480194831/scratchpad/yati/lc_$i.mp4; ffmpeg -nostdin -v error -y -ss $a -t $d -i /tmp/claude-0/s/472480194831/scratchpad/yati/p2/PREVIEW_FASA2_PN_YATI.mp4 -i /tmp/claude-0/s/472480194831/scratchpad/yati/safeguide/f_00000.png -filter_complex "[0:v][1:v]overlay=0:0" -an $enc /tmp/claude-0/s/472480194831/scratchpad/yati/lcb_$i.mp4; echo "file '/tmp/claude-0/s/472480194831/scratchpad/yati/lc_$i.mp4'" >> /tmp/claude-0/s/472480194831/scratchpad/yati/lablist.txt; echo "file '/tmp/claude-0/s/472480194831/scratchpad/yati/lcb_$i.mp4'" >> /tmp/claude-0/s/472480194831/scratchpad/yati/lablistb.txt; i=$((i+1)); done < /tmp/claude-0/s/472480194831/scratchpad/yati/labcuts.txt
ffmpeg -nostdin -v error -y -f concat -safe 0 -i /tmp/claude-0/s/472480194831/scratchpad/yati/lablist.txt $aud -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 128k -shortest -movflags +faststart /tmp/claude-0/s/472480194831/scratchpad/yati/p2/out/P3_label_ruang_montaj.mp4
ffmpeg -nostdin -v error -y -f concat -safe 0 -i /tmp/claude-0/s/472480194831/scratchpad/yati/lablistb.txt $aud -map 0:v -map 1:a -c:v libx264 -crf 20 -preset medium -pix_fmt yuv420p -c:a aac -b:a 128k -shortest -movflags +faststart /tmp/claude-0/s/472480194831/scratchpad/yati/p2/out/P3b_label_zon_selamat.mp4
ffmpeg -nostdin -v error -y -ss 65.65 -t 3.32 -i /tmp/claude-0/s/472480194831/scratchpad/yati/p2/PREVIEW_FASA2_PN_YATI.mp4 -an -c:v libx264 -crf 16 /tmp/claude-0/s/472480194831/scratchpad/yati/reflA.mp4
python3 -c "
import sys; sys.argv=['x']; exec(open('compare.py').read().split('if __name__')[0])
refl_compare('/tmp/claude-0/s/472480194831/scratchpad/yati/reflA.mp4', '/tmp/claude-0/s/472480194831/scratchpad/yati/p2/refl_B.mp4', '/tmp/claude-0/s/472480194831/scratchpad/yati/p2/out/P5_banding_pantulan.mp4', a_m=(55.75, 59.0))
speed_compare('/tmp/claude-0/s/472480194831/scratchpad/yati/p2/PREVIEW_FASA2_PN_YATI.mp4', '/tmp/claude-0/s/472480194831/scratchpad/yati/log_PREVIEW_FASA2_PN_YATI.json', '/tmp/claude-0/s/472480194831/scratchpad/yati/P4_tmp.mp4')"
ffmpeg -nostdin -v error -y -i /tmp/claude-0/s/472480194831/scratchpad/yati/P4_tmp.mp4 -c:v libx264 -crf 21 -preset medium -pix_fmt yuv420p -movflags +faststart /tmp/claude-0/s/472480194831/scratchpad/yati/p2/out/P4_banding_speed_ramp.mp4
ffmpeg -nostdin -v error -y -i /tmp/claude-0/s/472480194831/scratchpad/yati/p2/out/P4_banding_speed_ramp.mp4 -vf scale=540:-2:flags=lanczos -c:v libx264 -crf 28 -preset slow -pix_fmt yuv420p -an -movflags +faststart /tmp/claude-0/s/472480194831/scratchpad/yati_r2/media/banding_speed_ramp.mp4
cp /tmp/claude-0/s/472480194831/scratchpad/yati/p2/out/P5_banding_pantulan.mp4 /tmp/claude-0/s/472480194831/scratchpad/yati_r2/media/banding_pantulan.mp4
ffmpeg -nostdin -v error -y -i /tmp/claude-0/s/472480194831/scratchpad/yati/p2/PREVIEW_FASA2_PN_YATI.mp4 -vf scale=540:960:flags=lanczos -c:v libx264 -crf 27 -preset slow -pix_fmt yuv420p -an -movflags +faststart /tmp/claude-0/s/472480194831/scratchpad/yati_r2/media/preview_proxy.mp4
rm -f /tmp/claude-0/s/472480194831/scratchpad/yati_r2/img/*.jpg; python3 build_r2.py; python3 qc_md.py /tmp/claude-0/s/472480194831/scratchpad/yati/QC_FASA2.md
echo DONE
