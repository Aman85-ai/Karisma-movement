---
name: video-rekap
description: Buat video rekap berita TikTok 9:16 gaya "Glob 365 Hari" (glob malam 3D, negara timbul menyala, foto berita sebenar, kapsyen ikut suara lelaki Melayu, kesan bunyi kecil, cover) untuk @penulis_berita_semasa. Guna bila pengguna minta video rekap tahunan atau bulanan, video berita dunia atas peta atau glob, "goodbye/welcome tahun", atau video seperti Goodbye 2026. Skrip wajib diluluskan pengguna sebelum apa-apa dibina.
---

# Video rekap berita (gaya Glob 365 Hari)

Contoh siap: *Goodbye 2026, Welcome 2027* (11 babak, 88 saat). Projek asalnya ialah folder `berita-semasa/`; jika folder itu tiada dalam branch ini, lihat branch `claude/relaxed-hawking-imaiiz`. Skill ini lengkap sendiri: semua alatan ada di sini.
Baca juga skill `/hyperframes` (kontrak render) sebelum menulis babak.

## 0. WAJIB: skrip diluluskan dahulu

**Jangan jana suara, glob, gambar atau video sebelum pengguna meluluskan skrip dalam chat.**

1. Jika permintaan belum jelas, beri cadangan dan rancangan dahulu.
2. Cari dan semak fakta (bahagian 1).
3. Tunjuk **jalan cerita penuh** dalam chat: jadual babak, ayat suara yang tepat, apa yang kelihatan, anggaran masa, dan sumber bagi setiap fakta. Beri 2 hingga 3 pilihan untuk ayat yang sensitif atau yang melibatkan pendapat.
4. Berhenti dan tunggu. Hanya jawapan jelas pengguna ("okey", "lulus", "saya pilih A") dikira lulus. Diam, atau soalan daripada pengguna, bukan kelulusan.
5. Jika pengguna mengubah ayat, tunjuk semula ayat itu sebelum bina.
6. Selepas lulus: bina **terus sampai siap** dan hantar **satu video penuh** dengan laporan pendek, melainkan pengguna minta babak demi babak.
7. Berhenti dan tanya semula hanya jika berita berubah sehingga ayat yang diluluskan menjadi salah. Jangan ubah ayat senyap-senyap.

## 1. Semak fakta

- Video contoh daripada pengguna ialah rujukan **gaya sahaja**. Faktanya jangan diambil; cari sendiri.
- Cari berita terkini dengan carian web. Jangan bergantung pada ingatan.
- Setiap angka, tarikh, nama dan skor perlu sumber yang dibuka dan dibaca. Utamakan agensi berita, badan rasmi dan laporan asal. Angka korban dan dakwaan tentera perlu dua sumber jika boleh.
- Jumlah korban berubah: guna jumlah rasmi terkini dan catat tarikhnya. Tulis "lebih ..." jika angka masih bergerak.
- Dakwaan sebelah pihak mesti dinyatakan begitu (contoh: "SASARAN, KATA TENTERA AS").
- Jangan tulis "tertinggi", "pertama" atau "terbesar" tanpa sumber yang menyebutnya.
- Hal masa depan ditanda **JANGKAAN** dan diucap "dijangka" atau "rancang".
- **Semak semula berita yang masih bergerak pada hari video dihantar**, dan beritahu pengguna jika ada tarikh luput.
- Simpan semua sumber dan keputusan dalam `NOTA.md` projek.

### Gambar
- Foto sebenar sahaja, berlesen bebas atau domain awam (Wikimedia Commons, NASA, DVIDS, ESA). **Buka halaman fail** dan baca lesen, tarikh, penerangan dan nama jurugambar.
- Kredit kecil pada skrin dan dalam kapsyen TikTok (wajib untuk CC BY dan CC BY-SA).
- Tiada gambar AI bagi peristiwa sebenar, tiada tiruan kad agensi berita, tiada foto tahun lain seolah-olah foto semasa. Jika tiada foto bebas, guna peta atau animasi sahaja.
- Sempadan peta ikut pengiktirafan PBB (`glob.py` sudah meletakkan Crimea dalam Ukraine). Maklumkan pengguna jika ada wilayah sensitif.

## 2. Gaya dan warna

| Perkara | Nilai |
|---|---|
| Saiz | 1080×1920, 30 fps |
| Latar | `#04070f`, glob malam NASA biru tua |
| Emas (negara utama, kaunter, kata kunci) | `#ffc53d` pada teks; pada glob `#FFB52A` atau `#E8A020` (emas terang nampak pudar) |
| Merah (serangan, mangsa, angka buruk) | `#ff4b40`; pada kapsyen `#ff6a5f`; garisan `#FF3B30` / `#FF8A3D` |
| Biru (teknologi) | `#2f9bff` / `#7cc4ff` |
| Kapsyen belum disebut | `#8d9bb5`, menjadi putih, emas atau merah bila disebut |
| Kad foto | bingkai `#f6f3ec`, condong 1 hingga 5 darjah |
| Font | Archivo Black (tajuk, kapsyen), Montserrat 700 (teks kecil) |

- Kaunter atas kiri: bulan dan tahun dengan 12 bar, bergerak JAN ke DIS, kemudian bertukar ke tahun baru.
- Kapsyen huruf besar di y 1206, maksimum dua baris, menyala perkataan demi perkataan.
- `@penulis_berita_semasa` di y 1400. Ruang bawah dibiarkan kosong untuk butang TikTok.
- Teks sekurang-kurangnya 28 px.
- **Tiada apa-apa tentang Karisma Car Rental**: nama, logo, telefon, font atau gaya.
- Korban sebenar: nada hormat. Tiada darah, tiada bunyi dramatik.

## 3. Suara

- Suara **lelaki Bahasa Melayu**, rentak berita yang laju dan serius.
- ElevenLabs: model `eleven_v4`, suara "Shahrul - Energetic Social Media Creator" (`1uDSnuWUOvbosqTWAzfW`), arahan `[serious, confident news narration, brisk pace]`. Semak suara masih ada dengan `creative_list_voices`, dan semak baki kredit dahulu.
- Satu fail setiap babak. Setarakan ke -15 LUFS, simpan sebagai `babak/<nama>/assets/suara.wav`.
- Transkripsi setiap fail dan bandingkan dengan skrip. Masa setiap perkataan menentukan kapsyen: masa kapsyen = masa dalam fail + 0.2 (`suara_mula`).
- Skor "1-0" ditulis "satu kosong" dalam teks suara.
- **Tiada muzik.** Maklumkan pengguna tentang syarat lesen pelan ElevenLabs mereka (kredit dan kegunaan komersial).

## 4. Susunan babak

Sasaran 80 hingga 90 saat, 5 hingga 11 saat setiap babak, satu berita satu babak.

| Bahagian | Isi | Contoh 2026 |
|---|---|---|
| Pembukaan (4 saat) | Tahun besar, glob berpusing, negara dalam berita menyala | "2026. Tahun dunia tak sempat tarik nafas." |
| Berita ikut bulan | 6 hingga 8 berita, selang-seli perang, bencana, sukan dan sains | Venezuela, Iran, Artemis II, Piala Dunia, Nepal/Pakistan, jerebu Serian, Ukraine |
| Isu bersambung (pendek) | Berita yang dibawa ke tahun baru, berakhir dengan soalan | AS dan Cuba: "berunding atau perang?" |
| Teknologi tahun depan (sedikit) | 3 kad, label JANGKAAN | Robot, teksi tanpa pemandu, Artemis III |
| Malaysia | **Soalan** kepada penonton, bukan cadangan atau ramalan | "bagaimana agaknya keadaan kita pada 2027?" |
| Penutup (8 saat) | 3-2-1, tahun lama pecah, tahun baru, bunga api, ajakan komen | "Goodbye 2026. Welcome 2027." |

Setiap babak bermula pada kedudukan kamera babak sebelumnya supaya sambungan licin.

## 5. Bina dan render

```bash
bash tools/setup-hyperframes.sh                                   # sekali setiap sesi
bash .claude/skills/video-rekap/mula.sh berita-semasa/<projek>    # folder projek baru
cd berita-semasa/<projek>
bash alat/sedia-data.sh                                           # data peta, sekitar 230 MB, tidak di-commit
# untuk setiap babak: letak suara.wav dan foto dalam babak/<nama>/assets/, tulis babak/<nama>/glob.json
python3 alat/glob.py babak/<nama>/glob.json x --frame 0,2,5 uji.png                                # uji kamera dahulu
python3 alat/glob.py babak/<nama>/glob.json babak/<nama>/assets/glob-malam-glob.mp4                # 1 hingga 3 minit
python3 babak.py                                                  # jana index.html (ubah daripada contoh)
bash alat/siap.sh babak/<nama> hasil/<nama>.mp4 <10 masa>         # semak, render, mampat, lembaran 10 bingkai
bash alat/gabung.sh hasil/penuh.mp4                               # gabung semua babak (ikut susunan nama)
python3 alat/bunyi.py hasil/penuh.mp4 hasil/penuh-bunyi.mp4       # selepas ACARA ditukar
```

- `glob.json`: `durasi`, `kamera` (t, lon, lat, r = jejari piksel, cy = pusat menegak), `negara` (kod ISO angka, warna, kunci terang), dan pilihan `pin`, `garis`, `letupan`, `palang`, `api`, `asap`, `bulan` (jalankan `alat/sedia-bulan.sh` dahulu).
- Kedudukan pin setiap bingkai ditulis ke `assets/glob-malam-glob-pin.json`; guna untuk meletak label bandar.
- Semakan `check` mesti 0 ralat. Amaran `line_unread` pada kredit foto boleh diterima jika kredit kekal 1.5 saat atau lebih.
- **Lihat** lembaran bingkai setiap babak: tulisan terlindung, foto terpotong, kad menutup negara, ejaan. Selepas gabung, lihat bingkai sebelum dan selepas setiap sambungan, dan semak tempoh, saiz dan kekuatan suara (sekitar -14 LUFS).
- Jangan render lebih daripada dua babak serentak pada mesin 4 teras.
- Video penuh sekitar 40 MB (crf 24) supaya mudah dihantar ke telefon.

## 6. Kesan bunyi

Semua bunyi dijana oleh `alat/bunyi.py` (numpy, tiada hak cipta, tiada kredit). **`ACARA` dalam fail itu mengandungi masa video 2026: ganti dengan masa video baru.**

- Kecil dan di bawah suara (8 hingga 20 dB), dengan ducking automatik. Suara asal tidak diubah.
- Bunyi pada saat penting sahaja: whoosh semasa zoom glob (yang pertama paling jelas), desiran garisan serangan dan dentuman jauh, hentakan cap, **nombor yang naik (contoh harga $72 ke $118) dengan detik makin tinggi dan "ding"**, detik jam, dengung angkasa, sorakan, hujan, bunyi digital kad teknologi, 3-2-1, kaca pecah dan bunga api.
- Tiada jeritan, siren atau letupan kuat. **Senyap pada ayat jumlah kematian** dan soalan Malaysia.
- Claude tidak boleh mendengar: ukur aras, kemudian minta pengguna dengar dan beritahu bahagian yang paling berisiko kedengaran palsu.

## 7. Cover dan penghantaran

- Cover: ubah `cover/index.html` (ia merujuk foto dan glob video 2026; tukar laluan dan kredit, dan letak satu bingkai glob sebagai `cover/assets/glob.jpg`), kemudian `node cover/buat.cjs`. Satu tulisan paling besar, foto dan tulisan utama dalam petak tengah 3:4 (y 240 hingga 1680). Semak pada saiz kecil 270 px.
- Hantar fail MP4 dan PNG terus dalam chat (pengguna guna telefon), bukan pautan.
- Sertakan kapsyen TikTok siap salin: ajakan komen, hashtag dan kredit foto. Simpan juga dalam `KAPSYEN-TIKTOK.md`.
- Laporan pendek dalam Bahasa Melayu, dengan perkara yang perlu pengguna semak dan satu ilmu baru.
- Commit dan push ke branch kerja. Folder `data/`, `renders/` dan `*-glob.mp4` tidak di-commit.

## 8. Pembetulan yang sudah diberi pengguna

Jangan ulang kesilapan ini:

1. Video ini tiada kaitan dengan Karisma Car Rental.
2. Video contoh untuk gaya sahaja; maklumat mesti benar dan terkini, dan rupa mesti berbeza daripada contoh.
3. Tulis jalan cerita dahulu untuk dilihat, baru buat.
4. Babak AS dan Cuba diringkaskan.
5. Teknologi tahun depan ditambah, sedikit sahaja.
6. Bahagian Malaysia ditukar daripada cadangan kepada soalan untuk penonton.
7. Suara lelaki sahaja, gaya membaca seperti video contoh, tanpa muzik.
8. Selepas beberapa babak diluluskan satu demi satu, pengguna memilih cara "buat terus sampai siap dan hantar video penuh".
9. Kemudian pengguna membenarkan kesan bunyi kecil, termasuk bunyi zoom glob, garisan serangan dan harga minyak yang naik.
10. Ayat yang sudah diputuskan dikekalkan (contoh "lebih 180 nyawa", walaupun jumlah akhir 199).

Pengajaran teknikal (ditemui semasa membina):
- Kad yang menutup negara: naikkan kamera (`cy` lebih kecil), jangan kecilkan kad.
- Foto yang dipotong tengah boleh memotong kepala: lihat potongan sebelum render.
- Bunyi yang diukur pada puncak kedengaran terlalu perlahan di telefon: ukur RMS dalam jalur 200 Hz ke atas.
- Retakan pada angka 0 membuatnya seperti "Q": retak melintang merentas semua nombor.
- Emoji: jangan namakan font emoji dalam CSS, `check` akan gagal.

## 9. Gaya kedua: Atlas Kertas (diluluskan, video "7 Berita, 1 Soalan")

Guna bila pengguna mahu rupa lain daripada glob malam, atau format kiraan nombor. Contoh lengkap: `berita-semasa/7-berita-2027/` (baca `NOTA.md` untuk langkah bina).
- `alat/atlas.py`: peta rata potongan kertas (laut teal, daratan krim, negara berita terangkat). `--julat a,b` merender semula sebahagian sahaja; mula pada gandaan 0.5 saat supaya boleh dicantum dengan `-c copy`.
- `bina.py`: satu fail untuk skrip, kamera, kad, kapsyen dan bunyi, semuanya ikut masa perkataan dalam `suara/kata.json`.
- Suara: **Imran** (`3jxi1CZwNEucz07D3nOw`), `eleven_v4`, arahan `[calm, warm news narration, slow relaxed pace]`. Pengguna menolak Amirul kerana terlalu kasar dan laju.
- Render panjang mesti dijalankan sebagai tugas latar. `nohup ... &` dalam arahan biasa akan membatalkan render apabila arahan itu tamat.
- Semak berita sekali lagi sejurus sebelum render final: angka Kashmir berubah daripada 60 kepada 72 dalam beberapa jam.
