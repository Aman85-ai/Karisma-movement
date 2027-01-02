---
name: papan-berita
description: Buat video cerita berita TikTok 9:16 gaya "Papan Berita" - satu berita diceritakan seperti filem pendek 55 hingga 65 saat, visual bertukar setiap 2 hingga 4 saat (telefon berdering, foto dipin pada papan putih, mikrofon, peta zoom, neraca dua versi, tiket dicop), kapsyen pil kecil, dan soalan YA atau TIDAK di hujung. Guna bila pengguna sebut "papan berita", "gaya papan", "gaya weirdmapatlas", atau minta video satu berita atau satu isu dengan jalan cerita macam video Cuba. Bukan untuk rekap banyak berita (itu video-rekap).
---

# Papan Berita

Satu berita, satu cerita, satu soalan. Dipelajari daripada video contoh pengguna (akaun TikTok @weirdmapatlas, berita serangan di Cuba, 63 saat tanpa penutup TikTok, 2 Januari 2027). Contoh itu rujukan **gaya sahaja**: jangan ambil fakta, ayat, gambar atau nama akaunnya.

Baca juga skill `/hyperframes` sebelum mengubah templat.

## 1. Kenapa gaya ini menahan penonton

1. **Terus masuk kejutan.** Ayat pertama ialah bahagian paling pelik dalam berita, bukan salam atau latar. Contoh: "Cuba tahu bom akan datang."
2. **Setiap ayat buka soalan, ayat berikutnya jawab.** "Siapa yang buat panggilan itu?" → foto orangnya → fakta peribadi yang mengejutkan.
3. **Satu ayat, satu benda yang boleh dilihat.** Benda itu lambang yang semua orang kenal: panggilan = telefon, sumber berita = mikrofon, tak sepadan = neraca, pembatalan = tiket dicop.
4. **Visual bertukar setiap 2 hingga 4 saat.** Video contoh ada sekitar 23 visual dalam 63 saat (purata 2.7 saat), disambung dengan potongan terus tanpa kesan peralihan.
5. **Dua pihak, dua versi.** Percanggahan di tengah video membuat penonton mahu tahu siapa benar.
6. **Papan rahsia.** Semua foto sebenarnya dipin pada satu dinding. Foto bersebelahan disambung dengan luncuran kamera, dan di hujung kamera berundur menunjukkan seluruh papan sebelum menyelam ke foto terakhir.
7. **Soalan dua pilihan** dengan butang besar, supaya mudah dijawab dalam komen.

## 2. Jalan cerita (10 langkah)

| # | Langkah | Masa | Ayat contoh (video asal, diterjemah) | Visual (`jenis`) |
|---|---|---|---|---|
| 0 | Cover | 0.1 s | (tiada suara) | `kulit`: satu bingkai cover |
| 1 | Kejutan | 0-2 | "Cuba tahu bom akan datang." | `hook`: tajuk putih + jalur merah |
| 2 | Undur masa | 2-5 | "Beberapa jam sebelum itu, mereka diberi amaran." | `latar`, `telefon` |
| 3 | Siapa? | 5-11 | "Siapa yang telefon? Marco Rubio, anak pendatang Cuba." | `telefon` → `foto` (nama, kemudian fakta mengejut) |
| 4 | Sumber | 11-16 | "Itu kata dua pegawai kepada NBC News." | `mikrofon`, `peta` |
| 5 | Dakwaan pihak pertama | 16-21 | "Trump kata Cuba sudah diberitahu, tetapi tak dengar." | `foto`, `latar` |
| 6 | Kejadian | 21-24 | "Kemudian bom mengenai pelabuhan Havana." | `latar` + `tajuk` nama tempat |
| 7 | Pihak kedua menjawab | 24-32 | "Presiden Cuba kata seorang cedera." | `foto` orang → `foto` tempat (luncuran) |
| 8 | Cerita tak sepadan | 32-42 | "Trump kata begini. Pegawainya sendiri kata begitu." | `neraca` → `peta` versi A → `peta` versi B |
| 9 | Kesan pada orang biasa | 42-52 | "24 penerbangan dibatalkan hari ini." | `peta`, `tiket` + angka |
| 10 | Ancaman seterusnya dan soalan | 52-63 | "Kalau diserang lagi... Patutkah? Ya atau tidak?" | `latar`, `latar`, `soalan` |

Tidak semua berita ada dua versi yang bercanggah. Jika tiada, **jangan reka percanggahan**: ganti langkah 8 dengan "sebelum dan selepas" atau "apa yang masih belum diketahui".

### Cara menulis ayat
- 55 hingga 65 saat, sekitar 130 hingga 160 patah perkataan. Ayat pendek, 5 hingga 14 patah, bahasa bercakap.
- Kata penghubung membawa cerita: "Kemudian...", "Tetapi...", "Buat masa ini...", "Jadi...".
- Dakwaan sentiasa ada pemilik: "Trump kata", "menurut pegawai". Tulisan pada skrin juga menyebutnya ("KATA TRUMP").
- Nama orang: sebut jawatan **dan** satu fakta yang membuat penonton terkejut.
- Tajuk pada skrin 1 hingga 4 patah perkataan, dan tidak mengulang seluruh kapsyen.

## 3. Aliran kerja

1. **Faham permintaan.** Jika isu belum jelas, cadangkan 2 atau 3 berita terkini dengan satu ayat kejutan setiap satu dan beritahu yang mana paling sesuai.
2. **Semak fakta** mengikut bahagian 1 dalam `.claude/skills/video-rekap/SKILL.md`: cari berita terkini, buka dan baca sumber, dua sumber untuk angka korban dan dakwaan tentera.
3. **Tunjuk jalan cerita dalam chat dahulu**: jadual (masa, ayat suara, visual, tulisan pada skrin, sumber), ayat kejutan dan soalan akhir. **Tunggu kelulusan** sebelum menjana suara atau video.
4. **Foto**: foto sebenar berlesen bebas (Wikimedia Commons, White House, DVIDS, NASA). Buka halaman fail dan baca lesennya. Kredit dimasukkan dalam **kapsyen TikTok**; medan `kredit` meletakkannya pada skrin juga jika lesen atau pengguna memerlukannya. Tiada gambar AI bagi orang atau kejadian sebenar. Adegan lambang (telefon, neraca, peta) memang animasi dan tidak meniru rakaman sebenar.
5. **Suara**: lelaki Bahasa Melayu melalui ElevenLabs, satu fail untuk seluruh skrip. Tetapan suara dalam bahagian 3 skill video-rekap. Setarakan ke -15 LUFS, kemudian transkripsi untuk mendapat masa setiap perkataan.
6. **Tulis `cerita.json`**, jana, render, **lihat** lembaran bingkai, betulkan, hantar MP4.
7. Hantar bersama kapsyen TikTok siap salin (soalan, hashtag, kredit foto) dan cover (bingkai pertama).

```bash
bash tools/setup-hyperframes.sh                                   # sekali setiap sesi
K=.claude/skills/papan-berita; P=berita-semasa/<projek>
mkdir -p $P/assets                                                # letak foto, suara.wav dan cerita.json
python3 $K/alat/jana.py $P                                        # jana index.html dan kesan bunyi; baca AMARAN
bash $K/alat/siap.sh $P $P/hasil.mp4                              # semak + render + lembaran bingkai
```

Cuba dengan contoh: `cp -r $K/contoh /tmp/contoh && python3 $K/alat/jana.py /tmp/contoh`. Contoh itu menggunakan semua jenis babak.

## 4. Format `cerita.json`

Peringkat atas: `tajuk`, `tempoh` (saat), `akaun`, `kulit` {`atas`, `bawah`, `gambar`}, `suara` (nama fail dalam assets), `suara_mula`, `bunyi` (false untuk tiada kesan bunyi), `babak`, dan kapsyen:
- `perkataan`: `[[mula, tamat, "kata"], ...]` daripada transkripsi (**guna ini untuk video sebenar**; masa dikira dalam video, jadi tambah `suara_mula`), atau
- `ayat`: `[[mula, tamat, "ayat penuh"], ...]` untuk draf; masa perkataan dianggarkan.

Setiap babak ada `jenis`, `mula`, `tamat`. Babak mesti bersambung tanpa lompang.

| `jenis` | Medan | Guna bila |
|---|---|---|
| `hook` | `atas`, `bawah`, `gambar`/`video`/`gaya` | Ayat pertama |
| `latar` | `gambar`/`video`/`gaya` (`api`, `langit`, `malam`, `senja`), `tajuk`, `fokus` | Suasana, tempat, kejadian |
| `foto` | `gambar` atau `video`, `nama`, `sub`, `kredit`, `fokus` ("50% 30%"), `nama_masa`, `sub_masa` | Orang atau bukti. Kad dipin pada papan mengikut susunan |
| `telefon` | `nama`, `sub`, `gambar` (bendera) atau `huruf` | Panggilan, amaran, mesej |
| `mikrofon` | `tajuk`, `nama` (hingga 6 label generik) | Menyebut sumber. Jangan guna logo media sebenar |
| `peta` | `pusat` [lon, lat], `lebar` (darjah), `fokus` [negara, nama Inggeris], `label` [{`di`, `teks`, `masa`}], `laluan` [{`dari`, `ke`, `masa`, `tempoh`, `ikon`: pesawat/panah, `warna`}], `tajuk` | Di mana, dari mana ke mana |
| `neraca` | `kiri`, `kanan`, `tajuk` | Dua versi, dua pilihan |
| `tiket` | `kad` (hingga 5), `cop`, `kepala`, `tajuk` | Pembatalan, saman, bil, permohonan |
| `soalan` | `gambar`, `butang` [dua pilihan], `butang_masa`, `selam_masa` | Babak terakhir; beri sekurang-kurangnya 3.5 saat |

- `tajuk_masa`, `nama_masa`, `butang_masa`: samakan dengan saat perkataan itu disebut.
- Dua babak `foto` bersebelahan disambung dengan luncuran kamera secara automatik.
- 5 hingga 8 kad membuat dedahan papan paling cantik. Dengan 1 atau 2 kad, papan nampak kosong.
- Peta: data Natural Earth 1:50m (domain awam), sempadan *de facto*, tetapi Crimea sudah diletakkan dalam Ukraine (pengiktirafan PBB). Semak dan maklumkan pengguna jika kawasan lain itu dipertikaikan.
- Perlu lambang baharu (contoh pam minyak, sekolah, bilik mahkamah)? Tambah satu fungsi dalam `jana.py` mengikut corak `neraca`, daftarkan dalam `JENIS`, dan tambah baris dalam jadual ini.

## 5. Rupa

| Perkara | Nilai |
|---|---|
| Saiz | 1080×1920, 30 fps |
| Tajuk | Anton, huruf besar. Hook: hitam atas putih, kemudian putih atas merah `#c5121f`, condong 2.5 darjah |
| Kapsyen | Poppins 700, 48 px, pil gelap `#23272f`, 1 hingga 4 patah, kelabu menjadi putih ikut suara, y 1462 |
| Papan | Putih kelabu dengan vignet, kad bulat berbingkai hitam, pin biru/emas/merah, condong sekitar 1 darjah |
| Babak lambang | Latar gelap (meja kayu, tirai biru, pentas hitam) supaya kontras dengan papan putih |
| Gerakan | Zoom masuk sangat perlahan pada setiap babak; tiada bingkai yang benar-benar diam |
| Bunyi | Suara di hadapan, **tiada muzik**. Kesan kecil dijana automatik (whoosh, dering, cop, klik) |

Selang-selikan papan putih dengan babak gelap. Bahagian bawah y 1620 dibiarkan kosong untuk butang TikTok.

## 6. Had dan berhati-hati

- Video contoh menggunakan adegan 3D (jet, kapal, letupan). Templat ini ialah animasi 2D dan latar warna. Untuk kesan lebih hidup, guna foto atau klip berlesen bebas pada `latar`; adegan 3D perlu dibina berasingan dengan Three.js (lihat skill `/hyperframes`).
- Korban sebenar: nada hormat, tiada letupan dramatik pada ayat kematian, dan jangan jadikan jumlah korban sebagai hook sensasi.
- Soalan akhir mesti adil kepada kedua-dua pihak dan tidak menghasut. Elakkan soalan ya/tidak tentang kaum, agama atau keganasan.
- Kandungan `@penulis_berita_semasa` tidak menyebut Karisma Car Rental kecuali pengguna memintanya untuk video itu. Gaya ini juga boleh digunakan untuk kandungan lain; tukar `akaun`.

## 7. Senarai semak sebelum hantar

- [ ] Ayat pertama ialah bahagian paling mengejutkan, dan benar
- [ ] Tiada babak melebihi 4.3 saat (`jana.py` memberi AMARAN)
- [ ] Setiap dakwaan ada pemilik, setiap angka ada sumber
- [ ] `siap.sh`: 0 ralat. Amaran `line_unread` pada `kulit` dan pil kapsyen pendek boleh diterima
- [ ] Lembaran bingkai dilihat: muka tidak terpotong, label peta tidak bertindih, ejaan betul
- [ ] Kredit foto dalam kapsyen TikTok
