Vertical -> 16:9 pillarbox (1920x1080), audio stream-copied.
ffmpeg -i src -vf "scale=-2:1080:flags=lanczos,pad=1920:1080:(ow-iw)/2:(oh-ih)/2:color=black,setsar=1" -c:v libx264 -preset slower -crf 13 -c:a copy out.mp4
