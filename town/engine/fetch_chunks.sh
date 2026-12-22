#!/usr/bin/env bash
# Скачивает куски рендера из запусков render-blend и склеивает их без перекодирования.
# fetch_chunks.sh <папка> <run_id> [run_id ...]  (недостающий кусок: dispatch render-blend с first/frames этого куска)
set -euo pipefail
DIR=$1; shift
R=lildisseek/Tiktok-farm
mkdir -p "$DIR/zips" "$DIR/chunks"
for RUN in "$@"; do
  curl -s "https://api.github.com/repos/$R/actions/runs/$RUN/artifacts?per_page=100" |
    python3 -c "import json,sys; [print(a['name'], a['archive_download_url']) for a in json.load(sys.stdin)['artifacts'] if '-chunk-' in a['name'] and not a['expired']]" |
    while read -r name url; do
      [ -f "$DIR/zips/$name.zip" ] || curl -sfL -o "$DIR/zips/$name.zip" "$url"
      unzip -o -q "$DIR/zips/$name.zip" -d "$DIR/chunks"
    done
done
cd "$DIR/chunks"
python3 - <<'EOF'
import glob, subprocess, re
fs = sorted(glob.glob("chunk_*.mp4"))
want, total, bad = 1, 0, []
for f in fs:
    s = int(re.findall(r"\d+", f)[0])
    n = int(subprocess.check_output(["ffprobe", "-v", "error", "-count_frames", "-select_streams", "v:0",
                                     "-show_entries", "stream=nb_read_frames", "-of", "csv=p=0", f]).decode().strip())
    if s != want:
        bad.append(f"разрыв: ждали {want}, а кусок с {s}")
    want = s + n
    total += n
open("list.txt", "w").write("".join(f"file '{f}'\n" for f in fs))
print("кусков", len(fs), "кадров", total, "следующий", want, *bad)
EOF
ffmpeg -v error -y -f concat -safe 0 -i list.txt -c copy -movflags +faststart ../video.part.mp4 && mv ../video.part.mp4 ../video.mp4
ffprobe -v error -count_frames -select_streams v:0 -show_entries stream=nb_read_frames,width,height,r_frame_rate -of default=nw=1 ../video.mp4
