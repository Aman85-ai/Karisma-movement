#!/usr/bin/env bash
# Muat turun data peta (semua domain awam / lesen terbuka) ke berita-semasa/data/
#  - Natural Earth shaded relief (domain awam), world-atlas (sempadan, ISC), lampu malam NASA (domain awam)
set -euo pipefail
cd "$(dirname "$0")/.."; mkdir -p data && cd data
[ -f SR_HR.tif ] || { curl -fL -o sr.zip https://naciscdn.org/naturalearth/10m/raster/SR_HR.zip; unzip -qo sr.zip SR_HR.tif; rm sr.zip; }
[ -f countries-10m.json ] || npm pack world-atlas@2.0.2 >/dev/null 2>&1 && tar xzf world-atlas-*.tgz --strip-components=1 package/countries-10m.json package/countries-50m.json package/land-10m.json 2>/dev/null || true
[ -f earth-night.jpg ] || { npm pack three-globe@2.45.7 >/dev/null 2>&1; tar xzf three-globe-*.tgz --strip-components=3 package/example/img/earth-night.jpg; }
rm -f ./*.tgz; python3 -c "import cv2" 2>/dev/null || pip install -q opencv-python-headless
ls -la
