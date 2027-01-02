#!/usr/bin/env bash
# Semak, render, mampat dan buat lembaran bingkai (satu bingkai di tengah setiap babak).
# Guna: bash alat/siap.sh <folder projek> <hasil.mp4>
set -uo pipefail
O=$(realpath -m "$2"); cd "$1"; S=$(mktemp -d); mkdir -p renders
export HYPERFRAMES_BROWSER_PATH=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/*/chrome-headless-shell | head -1)
(hyperframes check --json > $S/c.json 2>/dev/null) & (hyperframes render -o renders/v.mp4 > $S/r.log 2>&1 || { echo "RENDER GAGAL"; tail -20 $S/r.log; }) & wait
python3 - $S/c.json <<'P'
import json, sys
s = open(sys.argv[1]).read(); d = json.loads(s[s.index('{'):]); n = set()
def w(o):
    if isinstance(o, dict):
        if o.get('severity') in ('error', 'warning') and o.get('code') not in ('nested_structure_needs_subcomposition', 'timeline_track_too_dense'): n.add((o['severity'], str(o.get('code')), str(o.get('message'))[:170], str(o.get('selector'))))
        [w(v) for v in o.values()]
    elif isinstance(o, list): [w(v) for v in o]
w(d); print('ralat:', sum(x[0] == 'error' for x in n), '| amaran:', sum(x[0] == 'warning' for x in n)); [print(*x, sep=' | ') for x in sorted(n)]
P
ffmpeg -v error -y -i renders/v.mp4 -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart "$O"
ffprobe -v error -show_entries stream=codec_name,width,height:format=duration,size -of compact "$O"
ffmpeg -hide_banner -i "$O" -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):'
i=0; for t in $(python3 -c "import json; print(*[round(b['mula'] + (b['tamat'] - b['mula']) * .7, 2) for b in json.load(open('cerita.json'))['babak']])"); do
  ffmpeg -v error -y -ss $t -i "$O" -frames:v 1 -vf scale=300:-1 $S/f$(printf %02d $i).png; i=$((i+1)); done
ffmpeg -v error -y -i $S/f%02d.png -vf "tile=6x$(((i+5)/6))" -frames:v 1 "${O%.mp4}-bingkai.png" && echo "Lembaran bingkai: ${O%.mp4}-bingkai.png"
