#!/bin/bash
# ttget.sh имя пользователь номер … — скачать ролики танцев в /home/claude/dances
cd /home/claude/dances
while [ $# -ge 3 ];do [ -f $1.mp4 ] || timeout 120 yt-dlp -q --no-warnings -f "bv*[vcodec^=h264]+ba/b[vcodec^=h264]/b" --merge-output-format mp4 -o "$1.mp4" "https://www.tiktok.com/@$2/video/$3" 2>&1 | tail -1;[ -f $1.mp4 ] || echo "нет $1";shift 3;done
