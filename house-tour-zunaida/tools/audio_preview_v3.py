"""Audio preview of Part 2 V3: the edited owner voice (same SEGS as the video) + the timeline's SFX, -14 LUFS."""
import re, subprocess, json, sys
html = open('parts/part2v3.html').read()
PT = json.load(open('parts/part2v3.json'))['PT']
sfx = re.findall(r'<audio id="x\d+" class="clip" src="([^"]+)" data-start="([\d.]+)" data-duration="([\d.]+)" data-volume="([\d.]+)"', html)
inp = ['-i', 'assets/audio/part2v3-voice.wav']
fl = ['[0:a]aformat=sample_rates=48000:channel_layouts=stereo,apad,atrim=0:%s[v]' % PT]
for k, (src, st, d, v) in enumerate(sfx, 1):
    inp += ['-i', src]
    fl.append(f'[{k}:a]aformat=sample_rates=48000:channel_layouts=stereo,atrim=0:{d},afade=t=out:st={max(0, float(d) - 0.2)}:d=0.2,'
              f'volume={v},adelay={int(float(st) * 1000)}:all=1[s{k}]')
fl.append('[v]' + ''.join(f'[s{k}]' for k in range(1, len(sfx) + 1)) +
          f'amix=inputs={len(sfx) + 1}:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11,aresample=48000[o]')
out = sys.argv[1]
subprocess.run(['ffmpeg', '-y', '-v', 'error', *inp, '-filter_complex', ';'.join(fl), '-map', '[o]', '-ac', '2', out + '.wav'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', out + '.wav', '-c:a', 'aac', '-b:a', '192k', '-movflags', '+faststart', out + '.m4a'], check=True)
subprocess.run(['ffmpeg', '-y', '-v', 'error', '-i', out + '.wav', '-c:a', 'libmp3lame', '-b:a', '192k', out + '.mp3'], check=True)
print(len(sfx), 'sfx mixed')
