# 7 Berita, 1 Soalan: nota projek

Video menegak 1080×1920, 30 fps, 92.6 saat untuk @penulis_berita_semasa. Gaya: atlas kertas, peta condong, satu kamera berterusan.
Skrip diluluskan pengguna pada 1 Januari 2027.

## Cara bina
0. Sekali sahaja: `ffmpeg -i suara/asal.mp3 -ar 48000 -ac 1 -af volume=-0.6dB assets/suara.wav` (fail WAV tidak di-commit)
1. `bina.py` (kapsyen, masa, kamera, ikon, sumber) + `gaya.css` + `gerak.js` → `python3 bina.py` → `index.html`
2. `node alat/lihat.cjs uji.png 3,12,30` = lembaran bingkai pantas; `node alat/ukur.cjs` = semak kapsyen maksimum dua baris
3. `npx hyperframes check --json` (0 ralat), `npx hyperframes render -o renders/mentah.mp4`
4. `python3 alat/bunyi.py renders/mentah.mp4 renders/bunyi.mp4` dengan suara diturunkan 2.2 dB dahulu (`volume=-2.2dB`) supaya hasil sekitar -14 LUFS (alas ambien + kesan kecil; masa dalam `ACARA`)
5. `node cover/buat.cjs` → `hasil/cover-tiktok.png`

- Peta: `alat/peta.cjs` membina `assets/js/peta.js` daripada world-atlas 50m (`data/`, tidak di-commit). Enjin lukisan: `assets/js/atlas.js`.
- Kamera dalam `bina.py`: `lon`, `lat`, `k` (zum), `t` (mula bergerak), `d` (tempoh). Kad maklumat menutup sehingga y 740, kapsyen bermula y 1110: letak ikon di antaranya.
- Suara: ElevenLabs "Imran - Malay Calm Narrator", eleven_v4, `suara/asal.mp3`. Disemak dengan transkripsi Whisper: semua ayat sepadan dengan skrip.

- Render: lukisan peta memudahkan garisan ikut zum (`ZUM`, `HAL`, `KASAR` dalam `atlas.js`). Tanpa ini render lapan kali lebih perlahan.

## Peta sensitif
- Crimea dilukis dalam Ukraine (pengiktirafan PBB).
- Kashmir ditanda dengan cakera dan nama Lembah Gurez sahaja; sempadan kawasan itu bergaris putus-putus, tiada negara diwarnakan.
- Iran: bulatan putus-putus ialah kawasan umum selatan Iran, bukan lokasi tepat.

## Sumber (dibuka dan dibaca 1 Januari 2027)
| Babak | Sumber | Catatan |
|---|---|---|
| UK | SCMP/AFP, NHS Better Health | Jualan dilarang kepada yang lahir pada atau selepas 1 Jan 2009 |
| Kanada | The Irish Times | 25% → 35%; tarikh kuat kuasa bergantung pada penerbitan Federal Register |
| Laut Merah | The Defense Post | 26 periuk api ialah kenyataan gabungan; tidak disahkan secara bebas |
| Ukraine-Rusia | CBS News | Ukraine dakwa 5,700+ pelanggaran, Rusia dakwa 4,000+ |
| Kashmir | France 24/AFP | 72 terkorban, 10 hilang. Angka 195 tidak dapat disahkan, tidak digunakan |
| Cuba | Al Jazeera | Serangan 28 Dis; "paling langsung" sejak 1961 |
| Iran | NV, Times of Israel | Letupan dilaporkan; AS dan Iran menafikan serangan |
| Malaysia | Bernama/MKN (Akta 889, 1 Jan), SAYS (hukuman) | Hukuman daripada laporan tentang RUU, belum disemak dengan teks warta |
