# App Semak Tarikh Kereta (Karisma)

Tujuan: kegunaan peribadi pemilik untuk semak tarikh tamat **Road Tax**, **Puspakom** dan **Insurans** setiap kereta.

## Keputusan yang dipersetujui
- Had amaran: merah ≤7 hari, oren ≤30 hari.
- Butang "Dah Renew" (tarikh baru dikira dari tarikh tamat lama, boleh diubah sendiri):
  - Kereta **perlu Puspakom**: Road Tax +6 bulan, Insurans +1 tahun, Puspakom +6 bulan.
  - Kereta **tiada Puspakom**: Road Tax +1 tahun, Insurans +1 tahun.
- Setiap kereta ada tetapan "Perlu Puspakom: Ya / Tidak" yang boleh ditukar dalam app. 8 kereta tanpa tarikh Puspakom (VKG 6945, VME 3900, VHM 8240, VKH 597, VMC 3673, VHP 5072, VMD 1733, VMD 1736): sebahagiannya ada Puspakom; pemilik akan isi kemudian. Tarikh kosong = kelabu "Belum isi", bukan "Tiada Puspakom".
- Tiada peringatan Google Calendar. Tiada maklumat tambahan (kekal ringkas).
- Data asal: Claude Sheet "Karisma – Tarikh Tamat Road Tax, Puspakom & Insurans" (48 kereta). Data kosong akan diisi pemilik kemudian.

## App sebenar (siap 6 Dis 2026)
- Pautan: https://claude.ai/artifact/6RfmyfoghLJvS24xDQHHdy  (slug `2bef70a4-81bc-472d-b11c-bfa6044bdb50`, dipin di sidebar)
- Kod: `index.html`. Data awal 48 kereta: `data-awal.json`.
- Pangkalan data: koleksi `kereta`, satu dokumen setiap kereta, id = plat dengan `-` (cth `kereta/VJB-8779`).
  Medan: `plat`, `model`, `pp` (perlu Puspakom, true/false), `rt`, `pk`, `ins` (tarikh `YYYY-MM-DD` atau null), `dikemaskini`.
  Peraturan: hanya pemilik boleh baca dan tulis.
- Untuk kemas kini data dari chat: Claude guna `db_list` / `db_write` (perlu `ifVersion`) pada slug di atas.
- Republish: `publish_files` dengan slug + base_version terkini (semak `get_artifact`). Keupayaan `db` mesti kekal diisytihar.
- Uji di telefon maya (mock db): `node apps/semak-tarikh/uji-app.js` (hasilkan s1-s6.png).

## Status
- [x] Lakaran diluluskan.
- [x] App dibina, data dimasukkan, dipin.
