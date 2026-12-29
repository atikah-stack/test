#!/bin/bash
# music + SFX -> -14 LUFS integrated, true peak <= -1 dBTP (4x oversampled limiter at -1.5 dBFS), 48 kHz stereo
m="$1"; s="$2"; out="$3"
ffmpeg -nostdin -v error -y -i "$m" -i "$s" -filter_complex "[0][1]amix=inputs=2:normalize=0:duration=first" -c:a pcm_f32le pre.wav
I=$(ffmpeg -nostdin -i pre.wav -af ebur128 -f null - 2>&1 | grep -A1 "Integrated loudness" | grep "I:" | awk '{print $2}')
G=$(python3 -c "print(round(-14.0-($I),2))")
ffmpeg -nostdin -v error -y -i pre.wav -af "volume=${G}dB,aresample=192000,alimiter=limit=0.8414:attack=1:release=80:level=disabled,aresample=48000" -c:a pcm_s24le "$out"
echo "pre I=$I gain=$G"; ffmpeg -nostdin -i "$out" -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|Peak|LRA):" 
