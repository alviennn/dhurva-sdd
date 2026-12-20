# Kontrak preview proyek konsumen · revisi 3 · AC-10

Toolkit menyediakan alur perancangan melalui CLI dan panduan agent. Setiap produk menentukan token visualnya sendiri. Kontrak ini berlaku saat menghasilkan UI produk, tanpa menambah layar aplikasi ke toolkit.

| Lingkup | Sebelum implementasi | Bukti |
| --- | --- | --- |
| UI baru atau redesign besar | Pilih alur utama dan konten realistis. Catat tujuan visual, kepadatan, hierarki, pola yang dipakai dan dihindari. | Di Gate 2 tampilkan satu layar representatif pada setiap ukuran sasaran beserta pemulihan kesalahan. |
| Perubahan kecil | Pertahankan token dan komponen produk. Jelaskan satu keputusan terkait perubahan. | Bandingkan area terdampak dan uji aksi terkait. Direct cukup di chat. |
| CLI atau pekerjaan nonvisual | Lewati proses desain visual produk. | Uji keluaran dan kode keluar. |

**Pemilihan sumber.** Mulai dari referensi pengguna dan sistem lokal. Jika bertentangan dengan keputusan terkunci, minta klarifikasi. Bila berguna, pilih satu referensi eksternal seperti VoltAgent. Catat sumber, versi atau tanggal, unsur yang dipakai dan yang ditolak. Tanpa jaringan gunakan sumber lokal. Jangan menimpa DESIGN.md dengan dokumen pihak ketiga.

**Kontrak keluaran.** Ikuti [sistem desain](skills/sdd-lifecycle/references/ui-design-system.md) dan [layar](skills/sdd-lifecycle/references/ui-screens.md). Pada DESIGN.md produk catat warna semantik, ukuran teks dan tinggi baris, grid, jarak, radius, elevasi, breakpoint dan satuan aktual. Tentukan default, hover, focus, disabled, loading, empty, error dan retry sesuai komponen. Jelaskan perubahan urutan, navigasi dan fokus saat layar menyempit.

**Uji.** Gunakan preview lokal atau mockup yang dapat dilihat. Untuk web responsif, periksa desktop dan mobile dengan data sama, reflow 320 CSS px bila berlaku, fokus keyboard serta kontras WCAG 2.2 AA (1.4.3, 1.4.10, 1.4.11, 2.4.7). Catat pasangan warna, rasio, hasil, ukuran layar dan lokasi artefak. Pada mockup statis, tandai interaksi tertunda sampai implementasi. Setelah implementasi, jalankan alur sukses dan pemulihan serta audit ulang render. Bukti wajib yang hilang berstatus UNVERIFIED dan menghalangi persetujuan visual.
