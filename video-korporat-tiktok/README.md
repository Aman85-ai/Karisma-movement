# Video korporat TikTok Karisma

9:16, 1080x1920, 30fps, 38.5 saat. Audio asal sahaja, tiada muzik latar.

## Fail
- `index.html`: susunan babak, teks dan animasi (HyperFrames).
- `sediakan.py`: menukar bahan asal kepada klip SDR, mewarna, memotong/mengaburkan dan mencampur audio.
- `STORYBOARD.md`: jalan cerita.
- `bahan/`, `assets/clips/`, `assets/audio.wav`, `renders/`: **tidak di-commit** (besar dan ada wajah orang). Simpan bahan asal sendiri.

## Ubah teks
Buka `index.html` dan ubah nilai `default` dalam `data-composition-variables` di bahagian atas, contohnya `telefon` atau `waktu`. Teks dalam badan HTML hanya sandaran.

## Render semula
1. Letak fail asal dalam `bahan/`: IMG_9932.mov, IMG_9951.mov, IMG_9976.mp4, IMG_9958.mp4, IMG_9959.mp4, IMG_9968.jpg, IMG_9957.jpg.
2. Dari akar repo: `bash tools/setup-hyperframes.sh`
3. Dalam folder ini: `python3 sediakan.py` (perlu FFmpeg, numpy, Pillow). Langkau jika hanya teks berubah dan klip masih ada.
4. `npx hyperframes check`
5. `npx hyperframes render --quality high -o renders/karisma-korporat.mp4`

## Cover TikTok
Ubah tajuk dalam `cover.html`, kemudian `node cover.cjs` (perlu Playwright). Hasil: `renders/cover-tiktok.png`. Perlu `assets/clips/pejabat.jpg` daripada `sediakan.py`.

## Ubah klip
Masa potongan ada dalam `KLIP`, audio dalam `AUDIO` (`sediakan.py`). Masa di skrin ada pada `data-start` dan `data-duration` (`index.html`).

Jika masa klip `kaunter` diubah, bingkai templat jejakan (24, 46 dan 90) dalam fungsi `kaunter()` mesti dikira semula, kemudian semak setiap bingkai.

## Privasi dan jenama
Dikaburkan: papan/logo Hawk, nombor lama 019, muka bayi di kaunter, kad ID pada baju. Papan Hertz dipotong.
