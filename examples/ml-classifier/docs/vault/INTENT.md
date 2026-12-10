# Pemilahan tiket dukungan

Contoh keputusan untuk operator dukungan. Model mengusulkan antrean dari judul tiket. Evaluasi offline menentukan apakah kandidat pantas dievaluasi lebih lanjut dengan data operasional.

- [x] AC-01 — Fit hanya menggunakan train. Data golden yang mengulang ID atau teks train memicu kegagalan sebelum skor dihitung.
- [x] AC-02 — Kandidat dibandingkan dengan tebakan kelas terbanyak pada golden yang sama. Hasil di bawah ambang pada spesifikasi model mengembalikan exit 1.
- [x] AC-03 — Perintah dari direktori kerja berbeda menghasilkan laporan JSON yang sama, termasuk hitungan per kelas.
