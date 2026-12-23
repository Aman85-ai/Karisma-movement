# Video travel: Krabi, Thailand

Vlog 9:16, 1080×1920, 30 fps, 65.5 saat, tanpa audio (pemilik tambah muzik sendiri).

- `sedia-media.sh <folder>`: putar gambar, potong + stabilkan klip (vidstab), gerak perlahan daripada 60 fps.
- `bina.mjs`: senarai babak, gerakan kamera, peralihan dan teks. Jana `index.html` dengan `node bina.mjs`.
- Render: `npx hyperframes render --crf 17 -o KRABI-THAILAND-TRAVEL.mp4`
- Semua potongan jatuh pada gandaan 0.5 saat (120 BPM).
- Gaya: tajuk Marcellus, teks kecil Outfit, putih di atas skrim lembut; tajuk penutup biru gelap di atas langit cerah.
- Kamera gambar `[cx, cy, zum]` guna koordinat gambar 1500×2000; zum 1 = penuh skrin, melebihi 1.35 mula membesarkan piksel.

**Repo ini awam.** Gambar keluarga, klip dan MP4 disekat dalam `.gitignore`; jangan commit.
