#!/usr/bin/env bash
# Sediakan folder projek video baru. Guna: bash .claude/skills/video-rekap/mula.sh berita-semasa/rekap-2027
set -euo pipefail
K=$(cd "$(dirname "$0")" && pwd); P=${1:?beri nama folder projek}
[ -e "$P" ] && { echo "$P sudah wujud; pilih nama lain"; exit 1; }
mkdir -p "$P"/{babak,hasil}; cp -r "$K"/alat "$K"/cover "$K"/templat.html "$P"/; cp "$K"/gitignore-projek "$P"/.gitignore
cp "$K"/contoh-babak.py "$P"/babak.py; cp "$K"/contoh-glob.json "$P"/contoh-glob.json
echo "Siap: $P. Seterusnya: bash $P/alat/sedia-data.sh (data peta, sekitar 230 MB)"
