#!/bin/bash
# frames (alpha_####.png, key_####.png) + mix.wav -> Alpha ProRes 4444, Key H.264
set -e; P=${1:-/home/claude/b3d/post1}; O=/home/claude/b3d/final/output; A=/home/claude/b3d/final/mix.wav; Q=${2:-10}
T="-color_primaries bt709 -color_trc bt709 -colorspace bt709 -color_range tv"
ffmpeg -v error -y -framerate 60 -i $P/key_%04d.png -i $A -vf "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuv420p" -frames:v 408 -c:v libx264 -preset slow -crf ${CRF:-15} -maxrate 24M -bufsize 24M -profile:v high -level 4.2 -r 60 $T -c:a aac -b:a 256k -ar 48000 -movflags +faststart $O/k.part.mp4 && mv $O/k.part.mp4 $O/WinDrop-Drops-3D-Key.mp4
[ -n "$KEYONLY" ] || { ffmpeg -v error -y -framerate 60 -i $P/alpha_%04d.png -i $A -vf "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int,format=yuva444p10le" -frames:v 408 -c:v prores_ks -profile:v 4444 -vendor apl0 -alpha_bits 16 -qscale:v $Q $T -c:a pcm_s16le -ar 48000 $O/a.part.mov && mv $O/a.part.mov $O/WinDrop-Drops-3D-Alpha.mov; }
ls -la $O
