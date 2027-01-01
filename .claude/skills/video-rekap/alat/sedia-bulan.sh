#!/usr/bin/env bash
# Peta Bulan NASA (LRO, domain awam) untuk babak yang guna "bulan" dalam glob.json. Simpan: data/bulan-lroc-4k.jpg
set -e
D="$(cd "$(dirname "$0")/.." && pwd)/data"; mkdir -p "$D"; T=$(mktemp --suffix=.tif)
curl -fsSL -o "$T" https://svs.gsfc.nasa.gov/vis/a000000/a004700/a004720/lroc_color_16bit_srgb_4k.tif
python3 - "$T" "$D/bulan-lroc-4k.jpg" <<'P'
import sys, cv2, numpy as np
cv2.imwrite(sys.argv[2], (cv2.imread(sys.argv[1], -1) / 257).astype(np.uint8), [1, 93])
P
rm -f "$T"; ls -la "$D/bulan-lroc-4k.jpg"
