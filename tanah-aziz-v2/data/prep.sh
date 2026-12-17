#!/bin/bash
# V2 persediaan sekali: (1) satu transkripsi Whisper large-v3, (2) mezzanine SDR 4K + proksi 1080.
set -e
cd "$(dirname "$0")/.."
W=/root/.cache/hyperframes/whisper
[ -f work/a16.wav ] || ffmpeg -v error -y -i assets/src/raw-presenter-v2.mov -ac 1 -ar 16000 work/a16.wav
$W/whisper.cpp/build/bin/whisper-cli -m $W/models/ggml-large-v3.bin -l ms -f work/a16.wav -ml 1 -sow -bs 5 -t 4 \
  --prompt "Tuan puan, Abe, Semerak, Tok Bali, Kuala Semerak, lot banglo, pakej bina rumah, kaki persegi." \
  -ojf -of work/whisper_v2 > work/whisper_v2.txt 2> work/whisper_v2.log
echo WHISPER_OK
TM="zscale=t=linear:npl=203,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,zscale=t=bt709:m=bt709:r=tv"
ffmpeg -v error -y -i assets/src/raw-presenter-v2.mov -filter_complex "[0:v]$TM,format=yuv420p,split=2[a][b];[b]scale=1080:1920:flags=lanczos[c]" \
  -map "[a]" -c:v libx264 -preset medium -crf 10 -x264-params keyint=25 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -an work/mezz_4k_sdr.mp4 \
  -map "[c]" -c:v libx264 -preset medium -crf 12 -x264-params keyint=25 -color_primaries bt709 -color_trc bt709 -colorspace bt709 -map 0:a -c:a copy work/proxy_1080_sdr.mp4
echo MEZZ_OK
