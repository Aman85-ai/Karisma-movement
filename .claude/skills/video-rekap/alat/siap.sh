#!/usr/bin/env bash
# Semak, render, mampat dan buat lembaran bingkai. Guna: bash alat/siap.sh <folder babak> <hasil.mp4> <10 masa dalam saat>
O=$(realpath -m "$2"); cd "$1"; shift 2; export S=$(mktemp -d)
export HYPERFRAMES_BROWSER_PATH=$(ls -d /opt/pw-browsers/chromium_headless_shell-*/*/chrome-headless-shell|head -1)
(hyperframes check --json > $S/c.json 2>/dev/null; echo check $?) & (hyperframes render -o renders/v.mp4 > $S/r.log 2>&1; echo render $?) & wait
python3 - <<'P'
import json
s=open(__import__('os').environ['S'] + '/c.json').read();d=json.loads(s[s.index('{'):]);n=set()
def w(o):
    if isinstance(o,dict):
        if o.get('severity') in('error','warning') and o.get('code')!='nested_structure_needs_subcomposition': n.add((o['severity'],o.get('code'),str(o.get('message'))[:220],str(o.get('selector')),o.get('time')))
        for v in o.values(): w(v)
    elif isinstance(o,list):
        for v in o: w(v)
w(d); [print(x) for x in n]
P
ffmpeg -v error -y -i renders/v.mp4 -c:v libx264 -preset medium -crf 21 -pix_fmt yuv420p -c:a aac -b:a 192k -movflags +faststart $O
ffprobe -v error -show_entries stream=codec_name,width,height,r_frame_rate:format=duration,size -of compact $O
ffmpeg -hide_banner -i $O -af ebur128=peak=true -f null - 2>&1 | grep -E '^ +(I|Peak):'
F=""; for t in "$@"; do ffmpeg -v error -y -ss $t -i $O -frames:v 1 -vf scale=420:-1 $S/f$t.png; F="$F $S/f$t.png"; done
python3 -c "
import cv2,sys,numpy as np
i=[cv2.imread(f) for f in sys.argv[1:]];cv2.imwrite('$S/f.png',np.vstack([np.hstack(i[:5]),np.hstack(i[5:])]))" $F
echo "Lembaran bingkai: $S/f.png"
