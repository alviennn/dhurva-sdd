# Ekspor CSV dengan dan tanpa filter

Contoh brownfield kecil dengan satu fungsi publik dan konsumen lama yang memanggilnya tanpa parameter periode. Keputusan dan persetujuan di vault adalah simulasi untuk latihan handoff. Baca [Intent](docs/vault/INTENT.md) dan [Bolt](docs/vault/UNITS.md). Dari root toolkit jalankan:

```sh
python -m unittest discover -s examples/csv-export -v
python scripts/validate-vault.py examples/csv-export --close
```

Untuk latihan, ubah batas akhir menjadi inklusif pada salinan proyek, buka kembali B2, dan jalankan tes. Gunakan kegagalan pada tanggal batas untuk menemukan asumsi lama. Setelah perubahan disetujui, sesuaikan AC, implementasi, dan tes; rekam hasil aktual sebelum menutup Bolt.
