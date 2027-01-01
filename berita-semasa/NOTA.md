# Video berita: GOODBYE 2026, WELCOME 2027
Untuk TikTok **@penulis_berita_semasa**. Tiada kaitan dengan Karisma: jangan guna nama, logo, font atau gayanya di sini.

## Keputusan yang diluluskan
- Gaya "Glob 365 Hari": glob malam, negara timbul menyala (emas/merah), kaunter bulan JAN → DIS, kapsyen menyala ikut suara.
- Suara lelaki Bahasa Melayu, rentak laju gaya berita. **Tiada muzik dan tiada kesan bunyi.**
- Gambar sebenar berlesen bebas dengan kredit. Tiada gambar AI bagi peristiwa sebenar, tiada tiruan kad agensi berita.
- Fakta dicari sendiri dan disemak semula sebelum video akhir (Cuba, Iran dan Ukraine masih bergerak).

## Skrip (±80 saat)
| Babak | Suara |
|---|---|
| 1 Pembukaan (siap) | 2026. Tahun dunia tak sempat tarik nafas. |
| 1 JAN (siap) | Baru tiga hari tahun baru, tentera Amerika tangkap Presiden Venezuela, Maduro. |
| 2 FEB (siap) | Februari, Amerika dan Israel serang Iran. Khamenei terbunuh. Selat Hormuz ditutup, harga minyak melambung. (angka $118) |
| 3 APR (siap) | April, empat manusia terbang mengelilingi Bulan. Kali pertama sejak 1972. |
| 4 JUL (siap) | Julai, Sepanyol juara Piala Dunia. Argentina tewas 1-0. |
| 5 OGOS (siap) | Ogos, glasier runtuh di Nepal. Lebih 5,000 terkorban. Di Pakistan, banjir ragut lebih 180 nyawa. |
| 6 SEP (siap) | September, jerebu. Bacaan di Serian melebihi 500. |
| 7 DIS | Disember, perang Ukraine masih belum tamat. Senjata berhenti, tapi hanya 48 jam. |
| 8 AS-Cuba (ringkas) | 28 Disember, Amerika serang Havana. 2027, berunding atau perang? |
| 9 Teknologi | Teknologi pula? Robot manusia dijangka mula bekerja di kilang. Teksi tanpa pemandu masuk lebih banyak bandar. Dan NASA rancang hantar empat lagi angkasawan ke orbit. (label: Jangkaan 2027) |
| 10 Malaysia | Dan Malaysia pula... bagaimana agaknya keadaan kita pada 2027? |
| 11 Penutup | Goodbye 2026. Welcome 2027. (teks: Tulis harapan anda di komen) |

## Cara bina
1. `bash alat/sedia-data.sh` (data peta, ±230 MB, tidak di-commit).
2. `python3 alat/glob.py babak/<nama>/glob.json x --frame 0,2,5 uji.png` untuk uji, kemudian
   `python3 alat/glob.py babak/<nama>/glob.json babak/<nama>/assets/glob-malam-glob.mp4`.
3. `bash alat/siap.sh babak/<nama> hasil/<nama>.mp4 <10 masa>`: semak, render, mampat dan buat lembaran 10 bingkai untuk dilihat.

`glob.json`: `kamera` (t, lon, lat, r = jejari piksel, cy = pusat menegak), `negara` (kod ISO angka, warna, kunci terang), `pin`.
Pilihan: `garis` (lengkung serangan bercahaya), `letupan` (gelang di lokasi), `palang` (garisan sekatan), `api` (titik api berkelip) dan `asap` (asap hanyut, contoh: `babak/06-september-jerebu/glob.json`). Contoh: `babak/02-februari-iran/glob.json`.

`bulan` (jalankan `bash alat/sedia-bulan.sh` dahulu): Bulan 3D dengan laluan angka lapan. `di` dan `r` dalam unit jejari Bumi, `orion` = [masa, bahagian laluan]. Kamera `fx`/`fy` mengalih fokus keluar dari Bumi. Contoh: `babak/03-april-bulan/glob.json`.

## Suara
ElevenLabs `eleven_v4`, suara "Shahrul - Energetic Social Media Creator" (`1uDSnuWUOvbosqTWAzfW`),
arahan `[serious, confident news narration, brisk pace]`. Masa setiap perkataan datang daripada `creative_get_flow_run_status`.

## Sumber
- Peta: Natural Earth (domain awam), world-atlas, lampu malam NASA.
- Gambar Maduro: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Nicolas_Maduro_on_board_the_USS_Iwo_Jima.jpg), domain awam, tentera AS, 3 Jan 2026.
- Fakta Januari: [PBS](https://www.pbs.org/newshour/world/how-u-s-forces-captured-venezuelan-leader-nicolas-maduro-in-caracas).
- Gambar Khamenei: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Ali_Khamenei_2025_(3x4_cropped).jpg), Khamenei.ir, CC BY 4.0 (kredit wajib), Jun 2025.
- Fakta Februari: serangan dan kematian Khamenei 28 Feb 2026 ([NPR](https://www.npr.org/2026/02/28/nx-s1-5730158/israel-iran-strikes-trump)).
- Brent: $72.48 pada 27 Feb ([PFL](https://pflpetroleum.com/reports/petroleum-daily-report-2-27-2026/)), sekitar $118 akhir Mac ([Wikipedia](https://en.wikipedia.org/wiki/2026_Iran_war_fuel_crisis)). Jangan tulis "paras tertinggi": harga spot dilaporkan lebih tinggi pada April.
- Peta Bulan: [NASA SVS, CGI Moon Kit](https://svs.gsfc.nasa.gov/4720), domain awam.
- Foto kru: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Artemis_2_Crew_Portrait.jpg), NASA, domain awam.
- Foto Earthset: [Wikimedia Commons](https://commons.wikimedia.org/wiki/File:Earthset_(art002e009288).jpg), NASA, domain awam, 6 Apr 2026.
- Fakta April: Artemis II, 1 hingga 11 April 2026, penerbangan berkru pertama melepasi orbit rendah Bumi sejak Apollo 17 pada 1972 ([Wikipedia](https://en.wikipedia.org/wiki/Artemis_II)).
- Foto Julai: [Sepanyol menjulang piala](https://commons.wikimedia.org/wiki/File:Spain_World_Cup_winners_Argentina_v_Spain_19_July_2026-341.jpg) dan [Messi](https://commons.wikimedia.org/wiki/File:Lionel_Messi_Argentina_v_Spain_19_July_2026-305.jpg), Bryan Berlin / WikiPortraits, CC BY-SA 4.0 (kredit wajib, gambar dipotong). Letak juga kredit dalam kapsyen TikTok.
- Fakta Julai: Sepanyol 1-0 Argentina selepas masa tambahan, 19 Julai 2026, gol Ferran Torres ([Wikipedia](https://en.wikipedia.org/wiki/2026_FIFA_World_Cup_final)).
- Skor "1-0" ditulis "satu kosong" dalam teks suara supaya disebut dengan betul.
- Imej Ogos: satelit [24 Ogos](https://commons.wikimedia.org/wiki/File:Nepal_glacier_collapse_and_flood_24_August_2026.jpg) (ESA, CC BY-SA 3.0 IGO) dan [26 Ogos](https://commons.wikimedia.org/wiki/File:Nepal_glacier_collapse_and_flood_(after)_(55504451912).jpg) (Landsat 9, diproses ESA, CC BY 4.0), dipotong. Warna imej ialah inframerah, bukan warna sebenar.
- Fakta Nepal: 26 Ogos, Langtang Lirung; jumlah rasmi 5,366 sejak 3 Disember, termasuk 3,915 orang hilang yang diisytiharkan meninggal ([BBC](https://bbc.com/news/articles/crvg2xldnkk8o)). Laporan lama menyebut sekitar 1,500.
- Fakta Pakistan: 199 kematian berkaitan monsun, 26 Jun hingga akhir September ([data laporan NDMA](https://figshare.com/articles/dataset/NDMA_Monsoon_2026_Daily_Situation_Reports_Pakistan_Tidy_Tables_of_Casualties_Damages_Relief_and_Rescue_97_Reports_26_June_30_September_2026_/35012830)). Suara sebut "lebih 180".
- Tiada foto bebas lesen untuk banjir Pakistan 2026; jangan guna foto tahun lain seolah-olah foto 2026.
- Ayat Pakistan kekal "lebih 180" (keputusan pemilik; jumlah akhir musim 199).
- Imej September: [NASA Earth Observatory, 1 September 2026](https://science.nasa.gov/missions/aqua/peatland-fires-darken-skies-in-indonesia), dipotong.
- Fakta September: IPU Serian 521 pada 2 petang, 4 September; darurat diisytiharkan hari yang sama ([NST](https://nst.com.my/news/nation/2026/09/1525711/updated-king-consents-emergency-declaration-serian-watch)), punca kebakaran di Indonesia ([Reuters](https://yahoo.com/news/world/articles/malaysias-sarawak-declares-emergency-serian-080130767.html)). Titik api pada glob ialah ilustrasi, bukan koordinat sebenar.
