#!/usr/bin/env bash
# ffmpeg и ffprobe на раннере GitHub. 26.12.2026 apt завис на 11 минут и сорвал публикацию, поэтому у каждой попытки есть срок,
# а если зеркало Ubuntu лежит, берём готовую сборку (пакет static-ffmpeg).
set -u
command -v ffprobe >/dev/null && command -v ffmpeg >/dev/null && exit 0
opt="-o Acquire::Retries=2 -o Acquire::http::Timeout=15 -o Acquire::https::Timeout=15 -o DPkg::Lock::Timeout=30"
for i in 1 2; do
  sudo timeout -k 5 45 apt-get $opt update -qq
  sudo timeout -k 5 75 apt-get $opt install -y -qq --no-install-recommends ffmpeg >/dev/null
  command -v ffprobe >/dev/null && { ffmpeg -version | head -1; exit 0; }
  echo "apt не справился, попытка $i"
done
timeout 60 pip install -q static-ffmpeg && timeout 90 python3 - <<'E'
import subprocess, static_ffmpeg.run as r
for p in r.get_or_fetch_platform_executables_else_raise():
    subprocess.run(["sudo", "ln", "-sf", p, "/usr/local/bin/" + p.rsplit("/", 1)[1]], check=True)
E
command -v ffprobe && ffmpeg -version | head -1
