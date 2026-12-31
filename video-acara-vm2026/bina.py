#!/usr/bin/env python3
"""Potong klip dan bina index.html HyperFrames untuk video acara (9:16, 44 saat, tanpa bunyi).

  python3 bina.py <folder-bahan>
  npx hyperframes check --json && npx hyperframes render -o acara.mp4
Ubah SUSUNAN untuk tukar turutan, masa mula klip, atau tempoh.
"""
import pathlib, subprocess, sys
SRC, OUT = pathlib.Path(sys.argv[1]), pathlib.Path(__file__).parent
FADE = 0.3
# (jenis, fail, masa mula dalam klip, tempoh)  |  gambar: (.., (x mula, x akhir) % atau None jika sudah 9:16, tempoh)
SUSUNAN = [
    ("v", "*IMG_9976.mp4", 25.6, 3.4),          # beruang mendekati kamera
    ("g", "*77a4b8e5-image.jpg", (56, 62), 3.2),  # kumpulan muzik di pentas
    ("v", "*IMG_9976.mp4", 19.4, 2.4),          # pentas
    ("v", "*IMG_9975.mp4", 24.6, 5.8),          # menari berdua
    ("g", "*11ab9a91-image.jpg", (0, 100), 4.2),  # gambar kumpulan, pan kiri ke kanan
    ("v", "*IMG_9976.mp4", 0.3, 6.2),           # menari
    ("v", "*IMG_9975.mp4", 33.0, 3.0),          # menari bersama pengunjung
    ("v", "*IMG_9976.mp4", 11.9, 4.4),          # lambai tangan
    ("g", "*65519871-image.jpg", None, 3.6),    # peluk beruang (gambar sudah 9:16)
    ("v", "*IMG_9975.mp4", 41.2, 2.4),
    ("g", "*bd848a57-image.jpg", (47, 47), 5.4),  # gambar penutup
]
(OUT / "assets").mkdir(exist_ok=True)
html, js, t = [], [], 0.0
for i, (k, pat, a, d) in enumerate(SUSUNAN):
    f = next(SRC.glob(pat)); s, e = t, t + d
    if k == "v":
        if i and SUSUNAN[i-1][0] == "g": s -= FADE; a -= FADE
        if i + 1 < len(SUSUNAN) and SUSUNAN[i+1][0] == "g": e += FADE
        n = e - s
        subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{max(a,0):.3f}","-i",f,"-t",f"{n+.2:.3f}","-an",
            "-vf","scale=1080:1920:flags=lanczos,unsharp=5:5:0.4,fps=30","-c:v","libx264","-crf","14",
            "-preset","medium","-g","15","-pix_fmt","yuv420p","-movflags","+faststart",OUT/f"assets/k{i}.mp4"],check=True)
        html.append(f'<video id="k{i}" class="clip" src="assets/k{i}.mp4" muted playsinline data-start="{s:.2f}" data-duration="{n:.2f}" data-track-index="{i%2}"></video>')
    else:
        subprocess.run(["ffmpeg","-v","error","-y","-i",f,"-q:v","2",OUT/f"assets/g{i}.jpg"],check=True)
        html.append(f'<div id="g{i}" class="clip foto" data-start="{s:.2f}" data-duration="{d:.2f}" data-track-index="2" data-layout-allow-overflow><img id="g{i}i"{"" if a else ' class="penuh"'} src="assets/g{i}.jpg" alt="" /></div>')
        x = [-(1440-1080)*p/100 for p in a] if a else [0, 0]
        z = 1.0 if a and a[0] != a[1] else 1.05   # gambar tanpa pan: zum keluar perlahan
        js.append(f'tl.fromTo("#g{i}i",{{x:{x[0]:.0f},scale:{z}}},{{x:{x[1]:.0f},scale:1,duration:{d:.2f},ease:"sine.inOut"}},{s:.2f});')
        js.append(f'tl.fromTo("#g{i}i",{{opacity:0}},{{opacity:1,duration:{FADE},ease:"none"}},{s:.2f});')
        if i + 1 < len(SUSUNAN): js.append(f'tl.to("#g{i}i",{{opacity:0,duration:{FADE-.02:.2f},ease:"none"}},{e-FADE:.2f});')
    t += d
(OUT/"index.html").write_text(f'''<!doctype html>
<html lang="ms" data-resolution="portrait">
<head><meta charset="UTF-8" /><meta name="viewport" content="width=1080, height=1920" />
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:1080px;height:1920px;overflow:hidden;background:#000}}
#root{{position:relative;width:1080px;height:1920px;overflow:hidden}}
video{{position:absolute;inset:0;width:1080px;height:1920px;object-fit:cover}}
.foto{{position:absolute;inset:0;z-index:5;overflow:hidden}}
.foto img{{position:absolute;left:0;top:0;width:1440px;height:1920px}}
.foto img.penuh{{width:1080px;object-fit:cover}}
</style></head>
<body><div id="root" data-composition-id="main" data-start="0" data-duration="{t:.2f}" data-width="1080" data-height="1920">
{chr(10).join(html)}
</div><script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{chr(10).join(js)}
window.__timelines["main"] = tl;
</script></body></html>
''')
print("Jumlah:", round(t, 2), "saat")
