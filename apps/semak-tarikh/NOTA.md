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

## Status
- [x] Lakaran (`lakaran/lakaran-app.png`), menunggu kelulusan.
- [ ] Bina app (artifact Claude + pangkalan data), pin, simpan kod di sini.
