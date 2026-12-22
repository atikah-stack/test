#!/bin/bash
# V3 persediaan sekali: satu transkripsi Whisper large-v3 bercap masa (perkataan). Sumber sudah SDR 1080p: tiada mezzanine.
set -e
cd "$(dirname "$0")/.."
W=/root/.cache/hyperframes/whisper
[ -f work/a16.wav ] || ffmpeg -v error -y -i assets/src/raw-presenter-v3.mov -ac 1 -ar 16000 work/a16.wav
$W/whisper.cpp/build/bin/whisper-cli -m $W/models/ggml-large-v3.bin -l ms -f work/a16.wav -ml 1 -sow -bs 5 -t 4 \
  --prompt "Tuan puan, Abe, Semerak, Tok Bali, Kuala Semerak, PT 9324, lot banglo, pakej tanah dan rumah, kaki persegi, Pantai Bisikan Bayu, PETRON." \
  -ojf -of work/whisper_v3 > work/whisper_v3.txt 2> work/whisper_v3.log
echo WHISPER_OK
