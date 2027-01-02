---
name: karisma-pos-sosial
description: Pos dan urus media sosial Karisma Car Rental (Facebook, TikTok, Google Business) melalui Buffer dan Windsor.ai. Guna bila pengguna minta semak page atau prestasi, pos gambar atau video, buat Reel, pos ke Google Business, semak atau baiki profil Google, kemas kini servis, link tempahan atau kategori. Draf ditunjuk dan diluluskan dahulu sebelum apa-apa keluar kepada umum.
---

# Pos dan urus media sosial Karisma

Repo ini awam. Jangan tulis ID akaun, token, statistik, ulasan atau hal dalaman pengguna di sini; cari semasa bekerja.

## 0. Kelulusan dahulu
1. Tunjuk draf penuh (ayat, gambar atau video, saluran, masa), kemudian tunggu jawapan jelas ("pos sekarang", "ya").
2. Kelulusan hanya untuk kandungan dan saluran yang ditunjuk. Jika perlu ubah ayat atau media, tunjuk semula.
3. Jika pengguna hantar video sendiri (contohnya sudah ditambah muzik), guna fail itu.
4. Harga diambil daripada laman web syarikat atau pengguna; jangan reka. Nyatakan sama ada termasuk SST.

## 1. Apa boleh dibuat di mana

| Saluran | Alat | Nota |
|---|---|---|
| Facebook | Buffer | `metadata.facebook.type`: `post` atau `reel` |
| TikTok | Buffer | Link dalam kapsyen biasanya tidak boleh ditekan. `isBrandOrganic: true` memaparkan label promosi; tanya dahulu |
| Google Business: pos | Buffer atau Windsor.ai | Gambar sahaja. Buffer menolak video dan nombor telefon; guna butang `book` + link |
| Google Business: profil | Windsor.ai | Servis, kategori, atribut, waktu, alamat, balasan ulasan |

Had yang dijumpai:
- Pos yang sudah keluar tidak boleh diedit melalui Buffer. `delete_post` hanya memadam rekod Buffer; pos di Facebook dipadam oleh pengguna sendiri.
- Buffer tidak menunjukkan isi komen, mesej atau jumlah pengikut. `facebook_organic` di Windsor.ai perlu disambung berasingan.
- Pos Google dengan video boleh dibuat terus dari profil Google oleh pengguna.
- Windsor.ai versi percubaan: data 30 hari sahaja. Guna `last_28d`.

## 2. Cara pos dengan Buffer
1. `get_account`, kemudian `list_channels` untuk ID saluran (semak `isLocked`).
2. `upload_asset` dengan `file: {name, size}`, `size` ialah bait tepat (`stat -c %s`).
3. `curl -sS --fail-with-body -X PUT --data-binary "@FAIL" "URL"`; tunggu `status: ready`.
4. `create_post`: `schedulingType: automatic`, `mode: shareNow` hanya jika diminta keluar sekarang; jika tidak `addToQueue` atau `customScheduled`.
5. Semak semula dengan `get_post`: `sent` dan `externalLink`. `sending` bermaksud belum selesai.

Sebelum pos video: semak dengan `ffprobe` (1080x1920, ada audio) dan lihat beberapa bingkai. Ingatkan tentang hak cipta muzik.

## 3. Semak profil Google (Windsor.ai, `google_my_business`)
Panggil `get_fields`, kemudian baca: nama, kategori, telefon, laman web, penerangan, waktu, alamat, servis, atribut, `has_pending_edits`, ulasan, pos dan prestasi. Bandingkan dengan laman web syarikat.

Semasa menulis:
- `update_service_items` dan `update_categories` **menggantikan seluruh senarai**: baca dahulu dan hantar semula semuanya.
- Had: penerangan servis 300 aksara, penerangan perniagaan 750, pos 1,500.
- Servis tidak menerima baris baharu atau dua ruang berturut-turut.
- Alamat dan kategori boleh mencetuskan pengesahan semula. Terangkan risiko dan minta kelulusan; elak jika `has_pending_edits` masih `true`.
- Baca semula selepas menulis.

Teks servis yang diluluskan: [servis-google.md](servis-google.md).

## 4. Alat kandungan
- **Video ringkas 9:16**: salin `promo-video/fb-ringkas/`, ubah `index.html`, kemudian `npx hyperframes check --json` dan `npx hyperframes render -o <fail>.mp4`.
- **Gambar Google 4:3 (1200x900)**:
  ```bash
  node .claude/skills/karisma-pos-sosial/scripts/gambar-google.js \
    --gambar promo-video/fb-ringkas/assets/ofis.jpg --tajuk "Mendarat di Kota Bharu?" \
    --bawah "Ofis kami depan Balai Ketibaan" --fokus 46 --out promo-video/karisma_google.jpg
  ```
  Saiz tulisan mengecil sendiri supaya muat satu baris. `--fokus` (0-100) memilih bahagian gambar dari atas ke bawah.

## 5. Selepas pos
Beri pautan, sebut apa yang belum siap, dan semak prestasi selepas 2 hingga 3 hari. Bandingkan klik, bukan capaian sahaja.
