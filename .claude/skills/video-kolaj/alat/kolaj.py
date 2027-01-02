"""Pustaka kolaj kertas: bahagian kertas, foto, cop, kapsyen, animasi dan penulis index.html. Diguna oleh bina.py."""
import random, json

def sobek(w, h, benih, tepi="tblr", kasar=9, langkah=17):
    """clip-path kertas koyak; tepi yang tidak disenarai kekal lurus."""
    r = random.Random(benih); p = []
    def sisi(n, f, on):
        d = 0
        for i in range(0, n, langkah):
            d = max(0, min(kasar * 1.7, d + r.uniform(-1, 1) * kasar * .8)) if on else 0
            p.append(f(i, d + (r.uniform(0, 3) if on else 0)))
    sisi(w, lambda i, d: (i, d), "t" in tepi); sisi(h, lambda i, d: (w - d, i), "r" in tepi)
    sisi(w, lambda i, d: (w - i, h - d), "b" in tepi); sisi(h, lambda i, d: (d, h - i), "l" in tepi)
    return "polygon(" + ",".join(f"{x:.0f}px {y:.0f}px" for x, y in p) + ")"

n = [0]
def kertas(id, x, y, w, h, isi, warna="krim", tepi="tblr", kelas="", kasar=9):
    """Sekeping kertas koyak (bayang pada luar, koyakan pada dalam)."""
    n[0] += 1
    return (f'<div id="{id}" class="kt {kelas}" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" data-layout-allow-overflow data-layout-allow-overlap>'
            f'<div class="in {warna}" style="clip-path:{sobek(w, h, n[0] * 31, tepi, kasar)}" data-layout-allow-overflow data-layout-allow-overlap>{isi}</div></div>')
def gbr(id, f, x, y, w, kelas=""):
    return f'<img id="{id}" class="gb {kelas}" src="assets/foto/{f}.png" alt="" style="left:{x}px;top:{y}px;width:{w}px" data-layout-allow-overflow data-layout-allow-overlap>'
def foto(id, f, x, y, w, h, label, fail=True, pos="50% 50%"):
    """Foto bercetak dengan bingkai putih dan pita."""
    return (f'<div id="{id}" class="foto" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px" data-layout-allow-overflow data-layout-allow-overlap>'
            f'<div class="imej" style="background-image:url(assets/foto/{f}.jpg);background-position:{pos}"></div>'
            + (f'<div class="nama">{label}</div>' if label else '') + ('<div class="fail">GAMBAR FAIL</div>' if fail else '') + '<i class="pita"></i></div>')
def teks(id, x, y, w, isi, kelas, gaya=""):
    return f'<div id="{id}" class="t {kelas}" style="left:{x}px;top:{y}px;width:{w}px;{gaya}" data-layout-allow-overlap>{isi}</div>'
def cop(id, x, y, w, isi, saiz):
    return f'<div id="{id}" class="cop" style="left:{x}px;top:{y}px;font-size:{saiz}px" data-layout-allow-overflow data-layout-allow-overlap>{isi}</div>'
def svg(id, isi, kelas=""):
    return f'<svg id="{id}" class="sv {kelas}" viewBox="0 0 1080 1920" data-layout-allow-overflow data-layout-allow-overlap>{isi}</svg>'


def _babak(BABAK, M, AKHIR):
    o = []
    for i, (latar, isi) in enumerate(BABAK):
        a = max(0, M[i] - .3) if i else 0; b = AKHIR if i == len(BABAK) - 1 else M[i + 1] + .2
        o.append(f'<section id="babak{i+1}" class="clip babak" data-start="{a:.2f}" data-duration="{b-a:.2f}" data-track-index="{1 + i % 2}" style="z-index:{i+1}" data-layout-allow-overflow>'
                 f'<div id="helaian{i+1}" class="helaian" data-layout-allow-overflow><div class="alas {latar}" data-layout-allow-overflow></div><div id="kamera{i+1}" class="kam" data-layout-allow-overflow>{isi}</div></div></section>')
    return "\n".join(o)
def _kapsyen(teks, AKHIR):
    o, js, kump = [], [], [[w.rsplit("@", 1) for w in g.split()] for g in teks.split("|") if g.strip()]
    for i, g in enumerate(kump):
        a = 0 if i == 0 else float(g[0][1]) - .06; b = float(kump[i + 1][0][1]) - .06 if i + 1 < len(kump) else AKHIR
        s = "".join(f'<span id="w{i}_{j}" class="w">{w.strip("*")}</span>' for j, (w, _) in enumerate(g))
        o.append(f'<div id="kp{i}" class="clip kps" data-start="{a:.3f}" data-duration="{b-a-.001:.3f}" data-track-index="5"><div class="kpj">{s}</div></div>')
        js += [[f"#w{i}_{j}", max(0, float(t) - .03), "#b3261a" if w.startswith("*") else "#15130f"] for j, (w, t) in enumerate(g)]
    return "\n".join(o), json.dumps(js)

CSS = """
@font-face{font-family:"Oswald";font-weight:200 700;src:url(assets/font/oswald.woff2)}
@font-face{font-family:"Permanent Marker";src:url(assets/font/permanent-marker-latin-400-normal.woff2)}
@font-face{font-family:"Special Elite";src:url(assets/font/special-elite-latin-400-normal.woff2)}
*{margin:0;padding:0;box-sizing:border-box}
html,body{width:1080px;height:1920px;overflow:hidden;background:#2a2018}
#root{position:relative;width:1080px;height:1920px;overflow:hidden;font-family:"Oswald",sans-serif;color:#1c1a18}
.babak,.helaian,.alas,.kam,.sv{position:absolute;left:0;top:0;width:1080px;height:1920px}
.babak{overflow:hidden}.helaian{box-shadow:0 0 70px rgba(0,0,0,.6)}
.alas{left:-40px;top:-60px;width:1160px;height:2040px;background-size:100% 100%}
.krim{background-image:url(assets/krim.jpg)}.kraf{background-image:url(assets/kraf.jpg)}.biru{background-image:url(assets/biru.jpg)}
.merah{background-image:url(assets/merah.jpg)}.hitam{background-image:url(assets/hitam.jpg);color:#f6eedb}.gabus{background-image:url(assets/gabus.jpg)}
.kt,.gb,.foto,.t,.cop,.kal,.failm,.peta{position:absolute}
.kt,.gb{filter:drop-shadow(0 12px 9px rgba(0,0,0,.42))}
.in{position:absolute;inset:0;background-size:1080px 1920px}
.sv{overflow:visible}
.tajuk{text-align:center;font-weight:700;letter-spacing:1px;white-space:nowrap}.tajuk.k{font-size:62px;color:#b3261a}
.foto{background:#f8f2e4;padding:16px 16px 62px;box-shadow:0 16px 26px rgba(0,0,0,.45)}
.imej{width:100%;height:100%;background-size:cover}
.nama{position:absolute;left:18px;right:10px;bottom:10px;font-family:"Special Elite";font-size:30px;line-height:40px;white-space:nowrap}
.fail{position:absolute;right:24px;top:24px;background:#1c1a18;color:#fff;font-family:"Special Elite";font-size:28px;line-height:42px;padding:2px 12px 0;white-space:nowrap}
.pita{position:absolute;left:50%;top:-24px;width:150px;height:46px;margin-left:-75px;background:rgba(232,210,150,.82)}
.cop{font-weight:700;text-align:center;line-height:1.08;color:#c8321f;border:14px solid #c8321f;border-radius:16px;background:rgba(250,243,228,.93);padding:.04em .16em .08em;letter-spacing:2px;white-space:nowrap}
.kal{width:550px;height:620px;filter:drop-shadow(0 18px 14px rgba(0,0,0,.5))}
.kalin{position:absolute;inset:0;background:#f8f2e4;text-align:center;font-weight:700}
.kalatas{background:#b3261a;color:#fff;font-size:66px;line-height:120px;letter-spacing:3px}
.kalno{font-size:390px;line-height:390px}.kalhari{font-size:62px;line-height:80px;color:#4b443a;letter-spacing:10px}
.besar{font-weight:700;letter-spacing:1px;white-space:nowrap;text-align:center;color:#b3261a}
.nm{font-weight:700;font-size:48px;line-height:54px;text-align:center;padding-top:10px;white-space:nowrap}.nm small{display:block;font-family:"Special Elite";font-weight:400;font-size:30px;line-height:38px}
.failm{width:900px;height:500px;filter:drop-shadow(0 20px 18px rgba(0,0,0,.5))}
.tab{position:absolute;left:30px;top:0;width:330px;height:80px;background:#c99e5c;border-radius:16px 16px 0 0;font-family:"Special Elite";font-size:34px;line-height:62px;text-align:center}
.muka{position:absolute;left:0;top:54px;width:900px;height:446px;background:#dcb673;border-radius:10px;padding:34px 50px}
.ketik{font-family:"Special Elite";font-size:38px;line-height:50px}
.op{font-weight:700;font-size:150px;line-height:165px;color:#9c1f13;letter-spacing:4px;text-align:center}
.tangan{font-family:"Permanent Marker";white-space:nowrap;text-align:center}
.moabt{position:absolute;left:46px;top:74px;font-weight:700;font-size:130px;line-height:140px}.moabk{position:absolute;left:50px;bottom:34px;font-family:"Special Elite";font-size:40px}
.angka{font-weight:700;font-size:300px;line-height:330px;text-align:center;color:#f6eedb}.angkak{font-size:80px;line-height:100px;text-align:center;color:#f6eedb}
.peta{left:0;width:1080px;height:1000px;border-top:12px solid #f8f2e4;border-bottom:12px solid #f8f2e4;box-shadow:0 14px 26px rgba(0,0,0,.4);overflow:hidden}.peta img{position:absolute;left:0;top:-12px;width:1080px}
.lb{font-weight:700;text-align:center;line-height:100px}.lbk{font-weight:700;font-size:50px;line-height:78px;text-align:center}
.imejb{position:absolute;left:0;top:0;width:1140px;height:1400px;background-size:cover;background-position:30% 60%}
.h7t{position:absolute;left:90px;top:60px;background:#f6eedb;color:#1c1a18;font-weight:700;font-size:104px;line-height:130px;padding:0 30px 8px}
.h7k{position:absolute;left:90px;top:225px;width:800px;background:#1c1a18;color:#fff;font-family:"Special Elite";font-size:44px;line-height:60px;padding:16px 26px 8px}
.pil{font-weight:700;font-size:64px;line-height:144px;text-align:center;white-space:nowrap}
.papan{position:absolute;left:0;top:0;width:1080px;height:1920px}
.kps{position:absolute;left:0;top:1110px;width:1080px;height:200px;z-index:40;display:flex;align-items:center;justify-content:center}
.kpj{background:#fbf5e6;box-shadow:0 10px 20px rgba(0,0,0,.45);padding:10px 20px 16px 34px;max-width:1000px;text-align:center;font-weight:700;font-size:64px;line-height:80px;text-transform:uppercase}
.w{display:inline-block;margin-right:16px;color:#746b5d}
#akaun{position:absolute;left:290px;top:1395px;width:500px;text-align:center;z-index:41;background:#1c1a18;color:#fff;font-family:"Special Elite";font-size:32px;line-height:54px;padding-top:4px}
"""

JS_ASAS = """
const tl=gsap.timeline({paused:true});
// gerak henti (stop motion): setiap langkah ditahan 3 bingkai (10 gambar sesaat)
const H=(e,d)=>{const f=gsap.parseEase(e),n=Math.max(1,Math.round(d*10));return p=>p>=1?1:f(Math.floor(p*n+1e-6)/n)};
const masuk=(s,t,r=0,o={})=>nampak(s,t).fromTo(s,{scale:o.s||1.45,rotation:r+(o.dr??9),x:o.x||0,y:o.y||-30},{scale:1,rotation:r,x:0,y:0,duration:.4,ease:H('power3.out',.4)},t);
const luncur=(s,t,r,x,y,d=.5)=>tl.fromTo(s,{x,y,rotation:r*3},{x:0,y:0,rotation:r,duration:d,ease:H('power3.out',d)},t);
const cop=(s,t,r)=>nampak(s,t).fromTo(s,{scale:2.1,rotation:r},{scale:1,rotation:r,duration:.2,ease:H('power2.in',.2)},t);
const lukis=(s,t,d,e='power1.inOut')=>{const p=document.querySelector(s),L=p.getTotalLength()+20;tl.fromTo(p,{strokeDasharray:L,strokeDashoffset:L},{strokeDashoffset:0,duration:d,ease:H(e,d)},t)};
const nampak=(s,t,d=.01)=>tl.fromTo(s,{opacity:0},{opacity:1,duration:d,ease:'none'},t);
const M=__MASA__,SENYAP=__SENYAP__,N=M.length-1;
// helaian baru menutup helaian lama; babak SENYAP masuk dengan pudar perlahan
const ARAH=[[0,1900,2],[1150,0,-3],[0,-1950,2],[-1150,0,3],[0,1900,-2],[1150,0,3]];
for(let i=2;i<=N;i++){const t=M[i-1]-.28,[x,y,r]=ARAH[(i-2)%6];
  if(SENYAP.includes(i))nampak('#helaian'+i,t,.35);else tl.fromTo('#helaian'+i,{x,y,rotation:r},{x:0,y:0,rotation:0,duration:.4,ease:H('power2.out',.4)},t)}
// kamera rapat perlahan
for(let i=1;i<=N;i++)tl.fromTo('#kamera'+i,{scale:1},{scale:SENYAP.includes(i)?1.02:1.045,duration:M[i]-M[i-1]+.2,ease:'none'},M[i-1]);
"""
def tulis(tajuk, MASA, BABAK, KAPSYEN, JS, css="", senyap=(), akaun="@penulis_berita_semasa", suara=None, fail="video/index.html"):
    """MASA = mula setiap babak + saat tamat. senyap = nombor babak tanpa gerak henti. suara = panjang assets/suara.wav (saat) atau None."""
    assert len(MASA) == len(BABAK) + 1, "MASA mesti satu lebih daripada BABAK"
    A = MASA[-1]; kp, kata = _kapsyen(KAPSYEN, A); isi = _babak(BABAK, MASA, A)
    import re, collections
    dua = [k for k, v in collections.Counter(re.findall(r' id="([^"]+)"', isi + kp)).items() if v > 1]
    assert not dua, f"id berulang: {dua}"            # id berulang menyebabkan animasi menggerakkan elemen yang salah
    js = (JS_ASAS.replace("__MASA__", json.dumps(MASA)).replace("__SENYAP__", json.dumps(list(senyap))) + JS
          + f"\n{kata}.forEach(([s,t,c])=>tl.set(s,{{color:c}},t));\ntl.set({{}},{{}},{A});\nwindow.__timelines=window.__timelines||{{}};window.__timelines['utama']=tl;")
    bunyi = f'<audio id="suara" class="clip" src="assets/suara.wav" data-start="0" data-duration="{suara}" data-track-index="8" data-volume="1"></audio>' if suara else ""
    open(fail, "w").write(f"""<!doctype html>
<html lang="ms" data-resolution="portrait"><head><meta charset="UTF-8"><meta name="viewport" content="width=1080, height=1920"><title>{tajuk}</title>
<script src="https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js"></script><style>{CSS}{css}</style></head><body>
<div id="root" data-composition-id="utama" data-start="0" data-duration="{A}" data-width="1080" data-height="1920">
{isi}
{kp}
<div id="akaun">{akaun}</div>
{bunyi}
</div><script>{js}</script></body></html>""")
    print(fail, "siap:", len(BABAK), "babak,", A, "saat")
