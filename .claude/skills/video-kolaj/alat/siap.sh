#!/usr/bin/env bash
# Render, bunyi, mampat ke -14 LUFS dan lembaran bingkai. JALANKAN SEBAGAI TUGAS LATAR (sekitar 3 minit bagi 50 saat video).
# Guna: bash alat/siap.sh hasil/<nama>.mp4 <saat> <saat> ...
set -euo pipefail
O=$(realpath -m "$1"); shift; cd "$(dirname "$0")/.."; T=$(mktemp -d); mkdir -p "$(dirname "$O")" video/renders "$T/b"
export HYPERFRAMES_BROWSER_PATH=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/*/chrome-headless-shell | head -1)
(cd video && npx hyperframes render -o renders/v.mp4 > "$T/r.log" 2>&1) || { tail -20 "$T/r.log"; exit 1; }
M=video/renders/v.mp4
if ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 $M | grep -q .; then
  python3 alat/bunyi.py $M "$T/b.mp4"
  I=$(ffmpeg -hide_banner -i "$T/b.mp4" -af ebur128 -f null - 2>&1 | grep -E '^ +I:' | tail -1 | grep -oE -- '-?[0-9.]+' | head -1)
  G=$(python3 -c "print(round(max(-12,min(6,-14-($I))),1))")
  ffmpeg -v error -y -i "$T/b.mp4" -af "volume=${G}dB,alimiter=limit=0.84:level=false" -ar 48000 -c:v libx264 -preset fast -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$O"
else
  echo "Tiada suara: kesan bunyi dilangkau"; ffmpeg -v error -y -i $M -c:v libx264 -preset fast -crf 21 -pix_fmt yuv420p -movflags +faststart "$O"
fi
ffprobe -v error -show_entries stream=codec_name,width,height:format=duration,size -of compact "$O"
ffmpeg -hide_banner -i "$O" -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):' || true
for t in "$@"; do ffmpeg -v error -ss "$t" -i "$O" -frames:v 1 "$T/b/$(printf %06.2f "$t").jpg"; done
[ $# -gt 0 ] && python3 alat/lembaran.py "$T/b" video/renders/lembaran.jpg 6 330 && echo "Lembaran: video/renders/lembaran.jpg"
