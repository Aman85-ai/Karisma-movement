#!/usr/bin/env python3
"""Bina vlog 9:16 daripada gambar + klip (tanpa muzik) untuk HyperFrames.

  python3 bina.py susunan.json   -> sediakan assets/media/ dan index.html

susunan.json: {"tajuk": [...], "sumber": "/folder", "babak": [...]}
Babak gambar: {"id","fail","mod":"pan|pan-kiri|penuh|tingkap|zum","saat","label"?}
  pan / pan-kiri = isi skrin, kamera menyusur seluruh lebar gambar
  tingkap        = gambar melintang: tinggi 1080 atas latar kabur, menyusur kiri ke kanan
  zum            = gambar yang sudah 9:16, zum keluar perlahan
  penuh          = gambar penuh tanpa potongan, latar kabur daripada gambar sama
Babak klip:   {"id","fail","mula","saat","trek_audio"?,"hdr"?,"gain"?,"label"?}
"sambung": true = potongan terus (tiada cross dissolve) daripada babak sebelumnya.
Fail media dan susunan.json peribadi, tidak di-commit (lihat .gitignore).
"""
import html, json, subprocess, sys
from pathlib import Path
from PIL import Image, ImageEnhance, ImageFilter, ImageOps

W, H, X = 1080, 1920, 0.5          # kanvas dan tempoh cross dissolve
AKAR = Path(__file__).resolve().parent
MEDIA = AKAR / "assets/media"
MEDIA.mkdir(parents=True, exist_ok=True)
K = json.loads(Path(sys.argv[1]).read_text())
SUMBER = Path(K["sumber"])


def cari(awalan):
    return next(iter(sorted(SUMBER.glob(awalan + "*"))))


def gambar(b):
    im = ImageOps.exif_transpose(Image.open(cari(b["fail"]))).convert("RGB")
    if b["mod"] in ("penuh", "tingkap"):
        latar = ImageOps.fit(im, (W // 4, H // 4)).filter(ImageFilter.GaussianBlur(16))
        ImageEnhance.Brightness(latar).enhance(0.6).resize((W, H), Image.BICUBIC).save(MEDIA / f"{b['id']}-latar.jpg", quality=90)
    lebar = 1620 if b["mod"] != "zum" else 1296
    im.resize((lebar, round(im.height * lebar / im.width)), Image.LANCZOS).save(MEDIA / f"{b['id']}.jpg", quality=94)
    return im.width / im.height


def klip(b, tempoh):
    kunci, tanda = MEDIA / f"{b['id']}.kunci", json.dumps([{k: v for k, v in b.items() if "label" not in k}, tempoh])
    if kunci.exists() and kunci.read_text() == tanda:      # klip tidak berubah, guna semula
        return
    vf = []
    if b.get("hdr"):   # HLG iPhone -> SDR
        vf += ["zscale=t=linear:npl=400", "format=gbrpf32le", "zscale=p=bt709", "tonemap=mobius:desat=0",
               "zscale=t=bt709:m=bt709:r=tv", "format=yuv420p", "eq=saturation=0.92"]
    vf += [f"scale={W}:{H}:flags=lanczos:force_original_aspect_ratio=increase", f"crop={W}:{H}", "fps=30", "format=yuv420p"]
    af = f"volume={b.get('gain', 0)}dB,afade=t=in:d=0.45,afade=t=out:st={tempoh - .5:.3f}:d=0.5"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(b["mula"]), "-t", f"{tempoh:.3f}", "-i", str(cari(b["fail"])),
                    "-map", "0:v:0", "-map", b.get("trek_audio", "0:a:0"), "-vf", ",".join(vf), "-af", af,
                    "-c:v", "libx264", "-crf", "15", "-preset", "medium", "-g", "30", "-bf", "0",
                    "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
                    "-c:a", "aac", "-b:a", "256k", "-ar", "48000", "-ac", "2", str(MEDIA / f"{b['id']}.mp4")], check=True)
    kunci.write_text(tanda)


badan, js, t = [], [], 0.0
B = K["babak"]
for i, b in enumerate(B):
    akhir = i == len(B) - 1
    ekor = 0 if akhir or B[i + 1].get("sambung") else X       # kekal di bawah semasa dissolve
    d, n = round(b["saat"] + ekor, 3), b["id"]
    masa = f'data-start="{t:.3f}" data-duration="{d}"'
    if "mula" in b:
        klip(b, d)
        isi = (f'<video id="{n}-v" class="clip isi" {masa} data-track-index="{i % 2}" data-has-audio="true" '
               f'playsinline src="assets/media/{n}.mp4"></video>')
    else:
        r = gambar(b)
        if b["mod"] == "penuh":
            h = round(W / r)
            isi = (f'<div id="{n}-g" class="clip isi" {masa} data-track-index="{i % 2}"><img class="isi" src="assets/media/{n}-latar.jpg" alt="">'
                   f'<img id="{n}-i" class="foto" style="width:{W}px;height:{h}px;top:{(H - h) // 2}px;left:0" src="assets/media/{n}.jpg" alt=""></div>')
            js.append(f'tl.fromTo("#{n}-i",{{scale:.94}},{{scale:1,duration:{d},ease:"none"}},{t:.3f});')
        elif b["mod"] == "tingkap":
            h, w = 1080, round(1080 * r)
            isi = (f'<div id="{n}-g" class="clip isi" {masa} data-track-index="{i % 2}" data-layout-allow-overflow><img class="isi" src="assets/media/{n}-latar.jpg" alt="">'
                   f'<img id="{n}-i" class="foto" style="width:{w}px;height:{h}px;top:{(H - h) // 2}px;left:0" src="assets/media/{n}.jpg" alt=""></div>')
            js.append(f'tl.fromTo("#{n}-i",{{x:0}},{{x:{W - w},duration:{d},ease:"sine.inOut"}},{t:.3f});')
        elif b["mod"] == "zum":
            isi = f'<div id="{n}-g" class="clip isi" {masa} data-track-index="{i % 2}"><img id="{n}-i" class="isi" src="assets/media/{n}.jpg" alt=""></div>'
            js.append(f'tl.fromTo("#{n}-i",{{scale:1.07}},{{scale:1,duration:{d},ease:"none"}},{t:.3f});')
        else:
            w = round(H * r)
            a, z = (0, W - w) if b["mod"] == "pan" else (W - w, 0)
            isi = (f'<div id="{n}-g" class="clip isi" {masa} data-track-index="{i % 2}" data-layout-allow-overflow>'
                   f'<img id="{n}-i" class="foto" style="width:{w}px;height:{H}px;top:0;left:0" src="assets/media/{n}.jpg" alt=""></div>')
            js.append(f'tl.fromTo("#{n}-i",{{x:{a}}},{{x:{z},duration:{d},ease:"sine.inOut"}},{t:.3f});')
    badan.append(f'<div id="{n}" class="isi" style="z-index:{i + 1}">{isi}</div>')
    if i and not b.get("sambung"):
        js.append(f'tl.fromTo("#{n}",{{opacity:0}},{{opacity:1,duration:{X},ease:"sine.inOut"}},{t:.3f});')
    if b.get("label"):
        ls = t + (0 if i == 0 else .35)
        ld = b.get("label_saat", min(2.6, d - .4))
        kelas = "label bawah-tajuk" if i == 0 else "label"
        badan.append(f'<div id="{n}-l" class="clip lapis" data-start="{ls:.3f}" data-duration="{ld:.3f}" data-track-index="3" data-track-kind="graphics">'
                     f'<div id="{n}-lt" class="teduh"{chr(32) + 'style="opacity:0"' if i else ''}><div class="{kelas}"><svg viewBox="0 0 24 24"><path fill="#fff" fill-rule="evenodd" d="M12 2a7 7 0 0 0-7 7c0 5.2 7 13 7 13s7-7.8 7-13a7 7 0 0 0-7-7Zm0 4.6a2.4 2.4 0 1 1 0 4.8 2.4 2.4 0 0 1 0-4.8Z"/></svg>'
                     f'<span>{html.escape(b["label"])}</span></div></div></div>')
        if i:
            js.append(f'tl.fromTo("#{n}-lt",{{opacity:0}},{{opacity:1,duration:.4}},{ls:.3f});')
        js.append(f'tl.to("#{n}-lt",{{opacity:0,duration:.35}},{ls + ld - .4:.3f});')
    t = round(t + b["saat"], 3)

td = B[0]["saat"] - .2
baris = "".join(f"<div>{html.escape(x)}</div>" for x in K["tajuk"])
badan.append(f'<div id="tajuk" class="clip lapis" data-start="0" data-duration="{td}" data-track-index="4" data-track-kind="graphics"><div id="tajuk-t" class="tajuk">{baris}</div></div>')
js.append(f'tl.to("#tajuk-t",{{opacity:0,duration:.4}},{td - .45:.3f});')
badan.append(f'<div id="tutup" class="clip lapis" data-start="{t - 1:.3f}" data-duration="1" data-track-index="5"><div id="tutup-h" class="isi" style="background:#000"></div></div>')
js.append(f'tl.fromTo("#tutup-h",{{opacity:0}},{{opacity:1,duration:.9,ease:"sine.in"}},{t - 1:.3f});')

(AKAR / "index.html").write_text(f"""<!doctype html>
<html lang="ms" data-resolution="portrait"><head><meta charset="UTF-8">
<meta name="viewport" content="width={W}, height={H}">
<script src="assets/gsap.min.js"></script>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
html,body{{width:{W}px;height:{H}px;overflow:hidden;background:#000}}
#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;font-family:"Montserrat",sans-serif;color:#fff}}
.isi{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;overflow:hidden;object-fit:cover}}
.foto{{position:absolute;display:block}}
.lapis{{position:absolute;inset:0;z-index:90}}
.teduh{{position:absolute;inset:0;background:linear-gradient(#0007,#0005 230px,#0000 480px)}}
.label{{position:absolute;left:72px;top:184px;display:flex;align-items:center;font-size:46px;font-weight:700;text-shadow:0 2px 14px #000a}}
.label svg{{width:50px;height:50px;margin-right:14px}}
.bawah-tajuk{{top:430px;font-size:38px}}
.tajuk{{position:absolute;left:72px;top:200px;font-size:84px;line-height:1.16;font-weight:900;letter-spacing:-1px;text-shadow:0 3px 22px #0009}}
</style></head><body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{t}" data-width="{W}" data-height="{H}">
{chr(10).join(badan)}
</div>
<script>
const tl=gsap.timeline({{paused:true}});
{chr(10).join(js)}
window.__timelines=window.__timelines||{{}};window.__timelines["main"]=tl;
</script></body></html>
""")
print("Tempoh", t, "saat;", len(B), "babak")
