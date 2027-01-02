---
name: video-kolaj
description: Buat video berita TikTok 9:16 gaya kolaj kertas (keratan foto sebenar, kertas koyak, cop merah, benang merah, gerak henti) untuk @penulis_berita_semasa, dengan suara lelaki Melayu, kapsyen ikut perkataan, kesan bunyi kecil, cover dan kapsyen berkredit. Gaya utama untuk video berita semasa atau berita tular; guna bila pengguna beri artikel berita atau minta video berita. Ganti gaya glob (video-rekap), yang pengguna tidak mahu lagi.
---

# Video berita gaya kolaj kertas

Contoh siap: `berita-semasa/perang-kembali/` (9 babak, 50 saat; `bina.py` dan `NOTA.md`). Baca juga skill `/hyperframes` untuk kontrak render.

## Cara kerja

1. **Semak fakta dahulu.** Jika pengguna beri artikel, beritahu apa yang tepat, apa yang hanya satu sumber, dan apa yang tidak ditemui. Buka dan baca sumber; angka korban dan dakwaan tentera perlu dua sumber jika boleh. Dakwaan sebelah pihak ditulis begitu ("MENURUT PEGAWAI AS").
2. **Tunjuk skrip** dalam jadual: babak, ayat suara, gambar. Tunggu kelulusan sebelum menjana suara atau video. Ayat yang sudah diluluskan tidak diubah senyap-senyap.
3. **Suara**: ElevenLabs, satu rakaman, suara lelaki Melayu. "Perang Kembali" guna Imran (`3jxi1CZwNEucz07D3nOw`, `eleven_v4`). Semak baki kredit dahulu. Ambil masa setiap perkataan untuk kapsyen. Setarakan: `ffmpeg -i suara.mp3 -af loudnorm=I=-15:TP=-1.5:LRA=9 -ar 48000 video/assets/suara.wav`.
4. **Foto sebenar berlesen bebas** (bahagian bawah). Kredit penuh dalam kapsyen TikTok, bukan pada skrin.
5. **Bina, semak, render**, lihat bingkai, kemudian semak fakta sekali lagi sebelum menghantar.
6. Hantar **MP4 dan cover PNG** dalam chat bersama kapsyen siap salin. Commit dan push.

## Arahan

```bash
bash tools/setup-hyperframes.sh                                   # sekali setiap sesi
bash .claude/skills/video-kolaj/mula.sh berita-semasa/<nama>      # projek baru yang terus boleh dirender
cd berita-semasa/<nama>
# foto ke foto/asal/<nama>.jpg; potret: buang latar dahulu
npx hyperframes remove-background foto/asal/trump.jpg -o <folder>/c_trump.png
python3 alat/potong.py <folder>                                   # ubah senarai di hujung fail dahulu
python3 bina.py                                                   # ubah MASA, KAPSYEN, BABAK, JS dahulu
node alat/lihat.cjs <folder2> 0,2.5,7 && python3 alat/lembaran.py <folder2> lembaran.jpg   # bingkai pantas tanpa render
(cd video && npx hyperframes check --json > /tmp/ck.json); python3 alat/semak.py /tmp/ck.json
bash alat/siap.sh hasil/<nama>.mp4 0 2.5 7                        # TUGAS LATAR: render, bunyi, -14 LUFS, lembaran
python3 cover/buat.py                                             # ubah `isi` dahulu
```

| Fail | Guna |
|---|---|
| `alat/kolaj.py` | Pustaka: `kertas()` `foto()` `gbr()` `cop()` `teks()` `svg()`, CSS, animasi, `tulis()` |
| `alat/potong.py` | `orang()` potret jadi keratan bersempadan putih; `petak()` foto segi empat; kedua-duanya bertitik cetakan |
| `alat/bunyi.py` | Kertas, koyak, spidol, cop, whoosh, dengan ducking. Ubah `ACARA` ikut masa animasi |
| `alat/peta.cjs` | Peta rata Asia Barat (bukan glob). Ubah `box`, `warna`, `k`. Perlu npm `world-atlas topojson-client d3-geo` dalam folder sementara |
| `alat/tekstur.py` | Jana semula tekstur kertas (sudah disediakan dalam `aset/`) |

## Gaya

- 1080×1920, 30 fps, 45 hingga 60 saat. Warna: merah `#c8321f`, hitam `#1c1a18`, krim, biru tua, kraf, papan gabus. Tukar latar setiap babak.
- Oswald 700 (tajuk, kapsyen), Special Elite (label mesin taip), Permanent Marker (tulisan tangan).
- Gerakan ditahan 3 bingkai (10 kali sesaat) supaya terasa seperti gerak henti.
- Bingkai pertama mesti sudah kuat: tajuk, tarikh dan foto terus kelihatan.
- Kandungan y 168 hingga 1090, kapsyen sekitar y 1110 hingga 1310, akaun y 1395. Bawahnya kosong untuk butang TikTok. Teks sekurang-kurangnya 28 px.
- **Babak korban**: kertas hitam, angka kecil, pudar perlahan (`senyap=(5,)`), tiada kesan bunyi.
- Jangan letak cop atau sasaran atas muka orang. Jangan ubah muka orang; potong dan warna sahaja.
- Akhiri dengan soalan dua pilihan untuk komen. Tiada muzik. Tiada apa-apa tentang Karisma Car Rental kecuali jika diminta.

## Foto

- Sumber: Wikimedia Commons, Unsplash, laman rasmi kerajaan (White House, DVIDS). **Buka halaman fail** dan baca lesen, pemilik dan tarikh.
- Foto lama mesti berlabel **GAMBAR FAIL**. Tiada gambar AI bagi peristiwa sebenar, tiada tiruan kad agensi berita.
- Foto yang dihantar pengguna tanpa maklumat lesen: semak metadata; jika tiada, jangan guna dan terangkan sebabnya. Memberi kredit tidak sama dengan mendapat kebenaran.
- Wikimedia mengembalikan 429 jika muat turun terlalu rapat: satu fail setiap 20 saat atau lebih, atau guna URL lakaran `thumb/.../960px-`.
- Catat pemilik dan lesen dalam `NOTA.md` dan `KAPSYEN-TIKTOK.md`. Nyatakan foto dipotong dan diwarnakan semula.

## Pengajaran teknikal

- `id` berulang membuat animasi menggerakkan elemen yang salah (pernah menolak seluruh babak); `tulis()` kini berhenti jika ada.
- Render dijalankan sebagai tugas latar. Jika dimulakan dengan `&` dalam arahan biasa, ia terbunuh apabila arahan itu tamat.
- `remove-background` bagus untuk potret, tetapi gagal pada sayap pesawat dan benda kecil: guna GrabCut atau topeng warna (contoh dalam `perang-kembali/alat/potong.py`).
- Amaran `text_occluded` selama sekitar 0.1 saat ketika cop besar jatuh boleh diterima; sahkan dengan `lihat.cjs`.
- Claude tidak boleh mendengar: minta pengguna dengar, dan sebut saat yang perlu disemak.
