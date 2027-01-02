# Perang Kembali (2 Januari 2027)

Video berita 50 saat, 9:16, gaya **kolaj kertas** (keratan akhbar, koyakan, cop, benang merah, gerak henti). Tiada glob, tiada muzik, tiada kaitan dengan Karisma Car Rental.

## Bina semula
```bash
bash tools/setup-hyperframes.sh                     # dari akar repo, sekali setiap sesi
pip install opencv-python-headless
python3 alat/muat-foto.py                           # foto asal (jika 429, tunggu dan ulang)
# buang latar: npx hyperframes remove-background foto/asal/<nama>.jpg -o <folder>/c_<nama>.png (trump, eisenkot, mojtaba)
python3 alat/potong.py <folder>                     # keratan halftone + sempadan kertas
python3 alat/tekstur.py && python3 bina.py          # tekstur, video/index.html
node alat/lihat.cjs <folder> 0,3.6,7.5              # bingkai pantas, kemudian alat/lembaran.py
cd video && npx hyperframes check --json && npx hyperframes render -o renders/v.mp4 && cd ..
python3 alat/bunyi.py video/renders/v.mp4 <keluar.mp4>
python3 cover/buat.py
```
Kandungan babak: `BABAK`, kapsyen dan masa perkataan: `KAPSYEN`, animasi: `JS`, semuanya dalam `bina.py`.

## Suara
ElevenLabs, suara Imran (`3jxi1CZwNEucz07D3nOw`), `eleven_v4`, satu rakaman. Pelan percuma: tiada kegunaan komersial.

## Fakta dan sumber (disemak 2 Jan 2027, sehingga kira-kira 10.30 pagi waktu Malaysia)
| Fakta | Sumber |
|---|---|
| Serangan bersama AS dan Israel, nama True Alliance | AP, CNN, Times of Israel |
| B-1 lebih 15 jam secara rahsia; MOAB digugurkan | Pegawai AS, melalui CNN/Fox |
| Mojtaba Khamenei disasar di Mashhad, nasib belum diketahui | Axios, Times of Israel, Indian Express |
| 2 maut, 20 cedera di Mashhad | Fars melalui CNN (**satu sumber**, dinyatakan pada skrin) |
| Peluru berpandu ke arah Israel; letupan didengar di Dubai dan Iraq | AP, CNN, Times of Israel |
| Dakwaan senjata kimia dan nuklear; Iran lama menafikan senjata kimia | AP |
| Internet Iran sekitar 8% | NetBlocks (graf ialah lakaran, bukan data penuh) |
| MOAB hampir 10 tan (21,500 paun) | Jabatan Pertahanan AS |

## Foto dan lesen (semua dipotong, ditukar hitam putih dan diberi titik cetakan)
| Foto | Pemilik | Lesen |
|---|---|---|
| Trump, potret rasmi 2025 (whitehouse.gov) | Daniel Torok / White House | Domain awam |
| Gadi Eisenkot, Jun 2026 | Yahav Trudler / Yahav Studio | CC BY-SA 3.0 |
| Mojtaba Khamenei, 2026 | Khamenei.ir | CC BY 4.0 |
| B-1B, 2005 | U.S. Air Force / Staff Sgt. Bennie J. Davis III | Domain awam |
| MOAB, 2003 | U.S. Department of Defense | Domain awam |
| Ujian peluru berpandu Iran, Dis 2021 | Amin Ahouei / Tasnim | CC BY 4.0 |
| Tehran | Arvin Mogheyse | Unsplash |
| Dubai | ZQ Lee | Unsplash |
| Mashhad | Shabnam Alidoost | Unsplash |
| Tel Aviv | Shai Pal | Unsplash |
| Peta | Natural Earth (world-atlas) | Domain awam |

Empat foto yang dihantar pengguna (Tehran malam, asap, penunjuk perasaan, langit jingga) **tidak digunakan**: tiada maklumat pemilik atau lesen, dan rupanya seperti foto agensi berita.

Fon: Oswald, Special Elite, Permanent Marker (lesen terbuka). Kesan bunyi dijana sendiri oleh `alat/bunyi.py`.

`check` melaporkan `text_occluded` pada 2.8 s dan 14.0 s: cop besar menutup tulisan lain sekitar 0.1 s semasa jatuh (disengajakan).
