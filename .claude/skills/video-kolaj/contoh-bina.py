#!/usr/bin/env python3
"""Jana video/index.html. Ubah MASA, KAPSYEN, BABAK dan JS. Guna: python3 bina.py"""
import sys; sys.path.insert(0, "alat"); sys.dont_write_bytecode = True
from kolaj import *

MASA = [0, 3.0, 6.0]                                  # mula setiap babak + saat tamat
SUARA = None                                          # panjang video/assets/suara.wav, contoh 49.3
# perkataan@saat; | = kumpulan kapsyen baru; *kata* = merah
KAPSYEN = """Tajuk@.1 *berita*@.6 | Babak@3.0 *kedua*@3.5"""

# Elemen: kertas() foto() gbr() cop() teks() svg(). Latar: krim kraf biru merah hitam gabus. Setiap id mesti unik.
# foto("f1", "tehran", 50, 330, 980, 740, "TEHRAN, IRAN")   foto petak dari video/assets/foto/tehran.jpg, berlabel GAMBAR FAIL
# gbr("g1", "trump", 10, 392, 540)                           keratan dari video/assets/foto/trump.png
BABAK = [
    ("merah", kertas("k1", 60, 180, 960, 116, '<div class="tajuk" style="font-size:72px;line-height:112px">TAJUK KECIL</div>', "hitam")
     + cop("c1", 190, 480, 0, "TAJUK", 232)),
    ("krim", teks("t2", 60, 190, 960, "BABAK DUA", "besar", "font-size:126px;line-height:165px")
     + svg("s2", '<path id="p2" d="M150 500L500 480L640 850L950 870" fill="none" stroke="#c8321f" stroke-width="18" stroke-linecap="round"/>')),
]
# masuk(sel,saat,putar) kertas jatuh; luncur(sel,saat,putar,x,y) dari luar; cop(sel,saat,putar) cop; lukis(path,saat,tempoh); nampak(sel,saat,tempoh)
JS = """
tl.set('#k1',{rotation:-1.5},0);cop('#c1',1.1,-5);
masuk('#t2',3.1,-2);lukis('#p2',3.3,1.2);
"""
if __name__ == "__main__":
    tulis("Tajuk video", MASA, BABAK, KAPSYEN, JS, senyap=(), suara=SUARA)
