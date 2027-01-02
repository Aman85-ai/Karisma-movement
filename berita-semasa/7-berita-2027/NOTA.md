# 7 Berita, 1 Soalan (Januari 2027)

Video TikTok 9:16 untuk @penulis_berita_semasa. Gaya **Atlas Kertas**, suara Imran (ElevenLabs `3jxi1CZwNEucz07D3nOw`, `eleven_v4`). Tiada muzik.

## Bina semula
```bash
bash alat/sedia-data.sh                              # data peta (tidak di-commit)
python3 bina.py                                      # peta.json, video/index.html, masa.json daripada suara/
python3 alat/atlas.py peta.json video/assets/peta-glob.mp4
cd video && npx hyperframes check --json && npx hyperframes render -o ../renders/v.mp4 && cd ..
python3 alat/campur.py renders/v.mp4 hasil/penuh.mp4 # kesan bunyi
```
Suara yang tiada (`suara/<babak>.mp3`) dibiarkan senyap dengan masa anggaran. Letak fail, kemas kini masa perkataan dalam `suara/kata.json`, kemudian bina semula.

## Sumber (disemak 1 Jan 2027)
| No. | Fakta | Sumber |
|---|---|---|
| 7 UK | Haram dijual tembakau kepada sesiapa lahir pada atau selepas 1 Jan 2009 | gov.uk, Historic day in fight against harms of smoking |
| 6 Kanada | Tarif kereta 25% ke 35%, diumumkan 31 Dis, belum berkuat kuasa | Al Jazeera, 1 Jan 2027 |
| 5 Laut Merah | 26 periuk api: dakwaan pakatan Saudi, tidak disahkan bebas | The Media Line, 1 Jan 2027 |
| 4 Ukraine | Gencatan 48 jam, 30 Dis 23:01 hingga 1 Jan 23:01 waktu Kyiv, saling menuduh | RFE/RL, CBS/AP dan AFP/FMT, 1 Jan 2027 |
| 3 Kashmir | 72 maut di lima kampung, 10 hilang (polis, lewat 1 Jan). Skrip asal "dua kampung, 60 maut" dikemas kini dengan persetujuan pengguna | Deccan Chronicle; PTI/Rediff, 1 Jan 2027 |
| 1 Iran | Petikan Trump diucap Khamis 31 Dis (BBC). Euronews menulis Rabu | BBC, Newsweek |
| 3 Kashmir | 195 orang dipindahkan IAF setakat 30 Dis, dan lagi pada 1 Jan | The Tribune/PTI; National Herald |
| 2 Cuba | Serangan limbungan tentera Havana 28 Dis, pertama sejak 1961 | Al Jazeera dan AFP/CP24, 1 Jan 2027 |
| 1 Iran | Letupan dilaporkan; AS dan Iran menafikan; petikan Trump dan Araghchi; sidang serantau | Euronews dan Irish Times/Bloomberg, 1 Jan 2027 |
| Malaysia | Akta 889 berkuat kuasa 1 Jan 2027; s.23 deepfake hingga RM500,000 atau 7 tahun atau kedua-duanya | Dagang News/Bernama; The Rakyat Post |

## Keputusan
- Kashmir ditanda dengan pin sahaja, tanpa mewarnakan India atau Pakistan. Crimea dalam Ukraine (PBB).
- Garisan ke Havana ialah simbol "dari Amerika Syarikat", bukan laluan serangan sebenar.
- Kashmir tiada kesan bunyi.
- Semak semula Iran, Ukraine dan Kashmir pada hari hantar.

## Suara
Versi pertama guna Amirul; pengguna rasa terlalu kasar dan laju. Diganti dengan **Imran**, arahan `[calm, warm news narration, slow relaxed pace]` (Kashmir: `calm, respectful`). Skrip sama. Rakaman Amirul masih ada dalam sejarah git. Pelan percuma kadang-kadang sibuk: cuba semula beberapa minit kemudian.

## Iklan penutup (pilihan)
Diminta pengguna 2 Jan 2027: poster Karisma Car Rental, 8.4 saat, disambung selepas soalan penutup. Versi tanpa iklan kekal.
`iklan/` ialah projek HyperFrames kecil. Render ke `renders/iklan-v.mp4`, kemudian `python3 iklan/gabung.py`; peta tidak perlu dirender semula.
Lesen: pelan percuma ElevenLabs tidak membenarkan kegunaan komersial, dan naik taraf kemudian tidak meliputi audio lama (pusat bantuan ElevenLabs). Jana semula suara dalam pelan berbayar sebelum pos versi iklan.
