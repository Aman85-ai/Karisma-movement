#!/usr/bin/env bash
# Gabung semua babak (render asal dalam babak/*/renders/v.mp4) menjadi satu video penuh. Guna: bash alat/gabung.sh hasil/penuh.mp4
set -e; cd "$(dirname "$0")/.."; I=(); F=""; n=0
for d in babak/*/; do
  v=$d/renders/v.mp4; [ -f "$v" ] || { echo "Tiada $v: render babak ini dahulu (alat/siap.sh)"; exit 1; }
  # potong kepada bilangan bingkai sebenar supaya suara dan gambar kekal selari
  b=$(ffprobe -v error -select_streams v -show_entries stream=nb_frames -of csv=p=0 "$v" | tr -d ,); t=$(python3 -c "print($b/30)")
  I+=(-i "$v"); F+="[$n:v]fps=30,setpts=PTS-STARTPTS[v$n];[$n:a]aresample=48000,apad,atrim=0:$t,asetpts=PTS-STARTPTS[a$n];"; S+="[v$n][a$n]"; n=$((n+1))
done
ffmpeg -v error -y "${I[@]}" -filter_complex "$F${S}concat=n=$n:v=1:a=1[v][a]" -map "[v]" -map "[a]" -c:v libx264 -preset medium -crf 24 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$1"
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate,duration:format=duration,size -of compact "$1"
ffmpeg -hide_banner -i "$1" -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):'
