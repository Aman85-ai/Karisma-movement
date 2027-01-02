#!/usr/bin/env bash
# Sediakan projek video kolaj baru. Guna (dari akar repo): bash .claude/skills/video-kolaj/mula.sh berita-semasa/<nama>
set -euo pipefail
K=$(cd "$(dirname "$0")" && pwd); P=${1:?beri nama folder projek}; N=$(basename "$P")
[ -e "$P" ] && { echo "$P sudah wujud; pilih nama lain"; exit 1; }
mkdir -p "$P"/{foto/asal,suara,hasil,video/assets/foto}; cp -r "$K"/alat "$K"/cover "$P"/; cp "$K"/contoh-bina.py "$P"/bina.py; cp "$K"/gitignore-projek "$P"/.gitignore
cp "$K"/aset/*.jpg "$P"/video/assets/; cp -r "$K"/aset/font "$P"/video/assets/; cp "$K"/aset/hyperframes.json "$P"/video/
echo "{\"id\":\"$N\",\"name\":\"$N\"}" > "$P"/video/meta.json; echo "{\"name\":\"$N\",\"private\":true,\"type\":\"module\"}" > "$P"/video/package.json
python3 -c "import cv2" 2>/dev/null || pip install -q opencv-python-headless 2>/dev/null
(cd "$P" && python3 bina.py); echo "Siap: $P. Ubah bina.py."
