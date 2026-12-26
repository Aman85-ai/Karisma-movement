# Vlog perjalanan 9:16 (gambar + klip, tanpa muzik)

`bina.py` menukar satu fail susunan JSON kepada projek HyperFrames (`index.html` + media).

```bash
cp contoh-susunan.json susunan.json        # isi fail, urutan, masa dan label
curl -sS -o assets/gsap.min.js https://cdn.jsdelivr.net/npm/gsap@3.15.0/dist/gsap.min.js
python3 bina.py susunan.json               # klip yang tidak berubah diguna semula
npx hyperframes check --json
npx hyperframes render --quality high --max-bitrate 9M --workers 3 --fps 30 -o keluaran/vlog.mp4
```

- `fail` = awalan nama fail. Gambar: `mod` `pan`, `pan-kiri` (isi skrin, kamera menyusur seluruh lebar),
  `tingkap` (gambar melintang), `zum` (gambar yang sudah 9:16) atau
  `penuh` (tiada potongan, latar kabur). Guna `penuh` jika orang atau papan tanda sampai ke tepi gambar.
- Klip: `mula` + `saat`; babak berikutnya menindih 0.5 saat (cross dissolve), jadi pastikan 0.5 saat selepas potongan juga bersih.
- Klip HDR iPhone: `"hdr": true`. Klip iPhone baharu ada dua trek audio; trek ruang (`apac`) tidak boleh dibaca FFmpeg, guna trek AAC (`"0:2"`).
- Semak halangan pantas dalam klip pada 10 bingkai sesaat; 1 bingkai sesaat terlepas orang atau kenderaan yang melintas.
- **Privasi:** repo ini awam. Gambar, klip, `susunan.json`, `index.html` dan video siap diabaikan oleh `.gitignore`. Jangan commit.
