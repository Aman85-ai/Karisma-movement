#!/usr/bin/env bash
# Sediakan media: bash sedia-media.sh <folder muat naik>
# Gambar diputar tegak; klip dipotong, distabilkan dan dinaikkan ke 1080x1920 30fps (tanpa audio).
set -euo pipefail
U="$1"; A="$(cd "$(dirname "$0")" && pwd)/assets"; T=$(mktemp -d)
i=0; imgs=(8dce20c1 268c4998 ff2fc8bd 7d1e04f9 9277dd4b aa32d567 d1a0c583 e1c22296 de480c48 dc7bccd7 6be11fa1 4460e975 0358f8a7)
nums=(9784 9772 9727 9730 9708 9706 9574 9562 9546 9550 9723 9770 9803)
for h in "${imgs[@]}"; do ffmpeg -v error -y -i "$U/$h-image.jpg" -q:v 1 -qmin 1 "$A/p${nums[$i]}.jpg"; i=$((i+1)); done
klip() { # nama fail mula tempoh-sumber kelajuan
  local src; src=$(ls "$U"/*IMG_$2.mp4)
  ffmpeg -v error -y -ss "$3" -t "$4" -i "$src" -an -c:v libx264 -crf 8 -preset fast "$T/$1.mp4"
  ffmpeg -v error -y -i "$T/$1.mp4" -vf "vidstabdetect=shakiness=6:accuracy=15:result=$T/$1.trf" -f null -
  ffmpeg -v error -y -i "$T/$1.mp4" -vf "vidstabtransform=input=$T/$1.trf:smoothing=25:optzoom=1:interpol=bicubic,setpts=PTS/$5,fps=30,scale=1080:1920:flags=lanczos,unsharp=5:5:0.45:5:5:0,setsar=1" \
    -an -c:v libx264 -crf 14 -preset medium -g 15 -pix_fmt yuv420p -movflags +faststart "$A/$1.mp4"
}
klip v-hook 9699 0 5.3 1 &
klip v-dome 9699 6.4 7.75 1.5 &
klip v-duduk 9714 0 3.7 1 & wait
klip v-senja 9714 20 4.2 1 &
klip v-gajus1 9807 6.4 1.35 0.5 &
klip v-gajus2 9807 29.3 2.1 1 & wait
klip v-gajus3 9807 44.7 1.35 0.5 &
klip v-tutup 9714 28.7 3.0 0.5 & wait
rm -rf "$T"
