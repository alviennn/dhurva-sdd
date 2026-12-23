# SDD Toolkit

Toolkit CLI Python dengan installer PowerShell dan Bash. Gunakan aturan global SDD dan kontrak lokal `docs/vault/INTENT.md` bila tersedia. Periksa status persetujuan di indeks lokal sebelum memulai Bolt. Untuk perubahan lokal, baca hanya spesifikasi dan tugas yang relevan.

Jaga seluruh `/docs/` di root toolkit tetap lokal. Jangan masukkan catatan diskusi ke commit atau push. Pilih jalur yang relevan secara eksplisit dan periksa isi staging sebelum commit. Fixture dalam `examples/*/docs/` tetap bagian dari pengujian.

## Urutan kerja

1. Periksa `git status --short` dan jalankan `python scripts/route_lane.py --task "<ringkasan>" --files "<jalur dipisah koma>"`. Pisahkan risiko pekerjaan dari jenis proyek dan kesiapan alat.
2. Telusuri pemanggil di checkout dan instalasi konsumen. Perubahan CLI dimulai dari tes gagal di direktori sementara. Implementasi portabel berada di `skills/sdd-lifecycle/scripts/`. Wrapper di `scripts/` hanya meneruskan eksekusi.
3. Jalankan `python -m unittest discover -s tests -v`, `python scripts/validate-vault.py .` dan `git diff --check`. Untuk contoh yang berubah, jalankan tes dari README contoh. Laporkan cakupan yang tidak dijalankan.
4. Periksa dampak dengan `python scripts/validate-vault.py . --diff`. Catat bukti aktual pada Bolt terkait. Saat Unit siap, gunakan `python scripts/validate-vault.py . --close --unit <id>`. Jalankan penutupan penuh hanya setelah semua Unit selesai.
5. Saat serah terima, sebutkan revisi, Bolt terakhir, bukti, perubahan lokal, hambatan dan langkah berikutnya. Minta persetujuan produksi tersendiri.

## Confirmed Decisions & Do-Not-Repeat Rules

Keputusan wajib memakai tombol pilihan interaktif, termasuk ya/tidak dan persetujuan gate. Tampilkan `(Recommended)` pertama dengan alasan. Tanpa tombol, tandai DECISION_PENDING dan tahan langkah terkait. Jangan meminta balasan angka atau teks sebagai pengganti.

Untuk vault baru gunakan UNITS.md sebagai indeks dan satu file per Unit di docs/vault/units/. Buka hanya Unit aktif beserta rujukan yang diperlukan. Pertahankan kompatibilitas vault lama.

| Keputusan | Batas |
| --- | --- |
| Gate 1 revisi 3, P0 → P1 → P2 | Jangan memulai implementasi sebelum persetujuan Gate 2. Pertahankan kontrak AC-01 sampai AC-05. |
| Proyek baru dan existing | Proyek baru dimulai dari Intent. Starterkit dan kontrak yang tersedia diperiksa sebelum perencanaan. Pertahankan tiga lane. |
| Privasi dan kompatibilitas | Inspeksi offline, tanpa eksekusi kode proyek, pencatatan nilai rahasia, pemasangan dependensi otomatis, stash, commit atau perubahan aturan global diam-diam. |
| Referensi | Utamakan aset pengguna dan pola lokal. Mega-SDD, ECC dan VoltAgent merupakan referensi opsional. Jangan mewajibkan plugin atau hook vendor. |
| Instalasi dan pembaruan | Instalasi harus bisa dilakukan tanpa `git clone`. Sediakan alur pembaruan tersendiri tanpa mengulang instalasi atau meminta pengguna memilih ulang target. |
| Kualitas visual | Ikuti [kontrak preview](DESIGN.md) untuk permukaan visual. Pisahkan hasil tes teks, evaluasi agent nyata dan pemeriksaan render. |
