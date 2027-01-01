"""Contoh babak (Malaysia, rekap 2026). Salin dan ubah. Jalankan dari folder projek: python3 babak.py"""
import sys; sys.path.insert(0, 'alat')
from jana import *
D = 5.6
buat('10-malaysia', 'Babak 10: Malaysia', D,
     hud(D, 0, '2027', '') + f'      <div id="my" class="clip lapis" data-start="0.5" data-duration="5.1" data-track-index="3"><div id="my-nama" class="tebal">MALAYSIA</div></div>\n',
     '      tl.fromTo("#my-nama", { opacity: 0, scale: 0.8, y: 30 }, { opacity: 1, scale: 1, y: 0, duration: 0.45, ease: "power3.out" }, 0.6);\n',
     [(.2, 1.52, [(.25, 'Dan'), (.48, 'Malaysia', 'emas'), 'br', (.88, 'pula...')]),
      (1.54, 3.18, [(1.62, 'bagaimana'), 'br', (2.4, 'agaknya')]),
      (3.2, D, [(3.24, 'keadaan'), (3.3, 'kita', 'emas'), 'br', (3.52, 'pada'), (3.82, '2027?', 'emas')])],
     css='      #my { z-index: 3; }\n      #my-nama { position: absolute; left: 0; right: 0; top: 985px; text-align: center; font-size: 104px; letter-spacing: 6px; color: var(--emas); text-shadow: 0 6px 30px #000; }\n')
# Babak berfoto: tambah foto('kyiv', 'kyiv.jpg', 'penerangan', 'KYIV, 2 DISEMBER 2026', 'Foto: nama, lesen', 1.5, 1.65)
# ke dalam isi, dan fotojs('kyiv', 1.5, 1.65) ke dalam js.
