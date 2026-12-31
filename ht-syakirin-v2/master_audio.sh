#!/usr/bin/env bash
# Final mix: dialogue (comp + gain), ambience (limited, low), SFX (subtle) -> -15 LUFS, TP <= -1.5 dBTP
G=${1:-18}
cd "$(dirname "$0")"
ffmpeg -nostdin -v error -y -i work/stem_dlg.wav -i work/stem_amb.wav -i work/stem_fx.wav -filter_complex "
[0]acompressor=threshold=-30dB:ratio=3:attack=5:release=150:knee=6,volume=${G}dB[d];
[1]volume=9dB,alimiter=limit=0.2:attack=2:release=80:level=false[a];
[2]volume=-19dB[f];
[d][a][f]amix=inputs=3:normalize=0,alimiter=limit=0.79:attack=3:release=60:level=false,aresample=192000,alimiter=limit=0.84:level=false,aresample=48000[o]" -map "[o]" -c:a pcm_s16le assets/audio/mix.wav
