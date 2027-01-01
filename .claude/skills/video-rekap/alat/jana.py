"""Jana index.html satu babak daripada templat. Dipanggil oleh babak.py projek (lihat contoh-babak.py).

buat(nama, tajuk, tempoh, isi, js, kapsyen, css='', akaun='@nama')   tulis babak/<nama>/index.html
hud(tempoh, penuh, besar, kecil)     kaunter atas: teks besar (JAN / 2027), teks kecil, `penuh` = bilangan bar emas (0-12)
foto(id, fail, alt, tanda, kredit, mula, lama)    kad foto + kredit;  fotojs(...) animasinya
kapsyen: [(mula, tamat, [(saat, perkataan, warna?) atau 'br'])]   warna: 'emas' | 'merah'. Maksimum dua baris.
"""
import json, os, re, subprocess
AKAR = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..')
TEMPLAT = open(os.path.join(AKAR, 'templat.html')).read()

def foto(i, src, alt, tanda, kredit, m, d, tr=4):
    return f'''      <div id="{i}" class="clip lapis foto" data-start="{m}" data-duration="{d}" data-track-index="{tr}"><div class="kad" id="{i}-kad"><div class="gambar" data-layout-allow-overflow>
        <img id="{i}-img" src="assets/{src}" alt="{alt}" /><div class="tebal tanda" data-layout-allow-overlap>{tanda}</div></div></div></div>
      <div id="{i}-kr" class="clip lapis kredit" data-start="{m}" data-duration="{d}" data-track-index="{tr + 1}"><div id="{i}-krt">{kredit}</div></div>
'''
def fotojs(i, m, d, keluar=True, r=-1):
    j = f'''      tl.fromTo("#{i}-kad", {{ opacity: 0, y: 240, rotation: {r + 5} }}, {{ opacity: 1, y: 0, rotation: {r}, duration: 0.36, ease: "power3.out" }}, {m + .02:.2f});
      tl.fromTo("#{i}-img", {{ scale: 1 }}, {{ scale: 1.08, duration: {d}, ease: "none" }}, {m});
      tl.fromTo("#{i}-krt", {{ opacity: 0 }}, {{ opacity: 1, duration: 0.15 }}, {m + .1:.2f});
'''
    return j + (f'      tl.to(["#{i}-kad", "#{i}-krt"], {{ opacity: 0, duration: 0.16 }}, {m + d - .18:.2f});\n' if keluar else '')
def hud(D, penuh, besar, kecil):
    bar = ''.join('<i><b></b></i>' if k < penuh else '<i></i>' for k in range(12))
    return f'''      <div id="hud" class="clip lapis" data-start="0" data-duration="{D}" data-track-index="2">
        <div id="hud-isi">
          <div id="hud-baris"><div id="hud-bulan" class="tebal">{besar}</div><div id="hud-tahun">{kecil}</div></div>
          <div id="hud-garis">{bar}</div>
        </div>
      </div>
'''
def _kapsyen(baris):
    o = ''
    for n, (m, h, kata) in enumerate(baris, 1):
        o += f'        <div class="ayat" id="a{n}" data-m="{m}" data-h="{h}">' + ''.join('<br />' if x == 'br' else f'<span data-t="{x[0]}"' + (f' data-w="{x[2]}"' if len(x) > 2 else '') + f'>{x[1]}</span>' for x in kata) + '</div>\n'
    return o
def buat(nama, tajuk, D, isi, js, kapsyen, css='', akaun='@penulis_berita_semasa', suara_mula=0.2):
    f = os.path.join(AKAR, 'babak', nama); suara = os.path.join(f, 'assets/suara.wav')
    ds = int(float(subprocess.run(['ffprobe', '-v', 'error', '-show_entries', 'format=duration', '-of', 'csv=p=0', suara], capture_output=True, text=True, check=True).stdout) * 100) / 100
    assert suara_mula + ds <= D, f'{nama}: suara {ds}s lebih panjang daripada babak {D}s'
    badan = f'''  <body>
    <div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="1080" data-height="1920" data-fps="30">
      <video id="glob" class="clip" src="assets/glob-malam-glob.mp4" muted playsinline data-start="0" data-duration="{D}" data-track-index="0"></video>
      <audio id="suara" src="assets/suara.wav" data-start="{suara_mula}" data-duration="{ds}" data-track-index="9"></audio>
{isi}      <div id="akaun" class="clip lapis" data-start="0" data-duration="{D}" data-track-index="7"><div id="akaun-nama">{akaun}</div></div>
      <div id="kapsyen" class="clip lapis tebal" data-start="0" data-duration="{D}" data-track-index="10" data-track-kind="captions">
{_kapsyen(kapsyen)}      </div>
    </div>
'''
    h = TEMPLAT
    for a, b in (('TAJUK', tajuk), ('CSS', css), ('BADAN', badan), ('JS', js), ('TEMPOH', str(D))): h = h.replace(f'@@{a}@@', b)
    open(f'{f}/index.html', 'w').write(h)
    for n in ('hyperframes.json', 'meta.json', 'package.json'):
        s = open(os.path.join(AKAR, 'alat/projek', n)).read().replace('@@NAMA@@', nama); open(f'{f}/{n}', 'w').write(s)
    print('siap', nama, D)
