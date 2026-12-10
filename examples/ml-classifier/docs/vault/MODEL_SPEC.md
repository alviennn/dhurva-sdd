# Spesifikasi pemilah tiket v1

| Keputusan sebelum evaluasi | Kontrak |
| --- | --- |
| Pengguna dan tugas | Operator ingin menyarankan antrean awal dari judul tiket dalam bahasa Indonesia. Salah rute memerlukan pemindahan manual. |
| Data | `data/tickets-v1.csv` memuat contoh sintetis tanpa data pelanggan. Satu baris per tiket. `id`, `split`, `text`, dan `label` wajib diisi. Identitas dan teks setelah normalisasi harus unik. |
| Label | `akses` untuk akun dan autentikasi, `tagihan` untuk faktur dan pembayaran. Keduanya harus ada pada train dan golden. |
| Input model | Hanya teks yang tersedia saat tiket masuk. Token berupa kata berhuruf kecil. Kosakata, frekuensi, dan prior kelas dipelajari dari train. |
| Pembanding dan kandidat | Pembanding selalu memilih kelas terbanyak pada train. Kandidat v1 menggunakan multinomial Naive Bayes dengan Laplace smoothing 1. Token baru diabaikan. Jika semua token baru, prior kelas menentukan jawaban. Seri dipecahkan menurut urutan alfabet label. |
| Gate offline | Pada golden v1, akurasi minimal 75%, kenaikan akurasi minimal 25 poin persentase atas pembanding, dan recall tiap kelas minimal 50%. Semua syarat wajib lulus. Recall mengukur proporsi tiket suatu kelas yang masuk antrean yang benar. |
| Reproduksi | Pembagian tetap, tanpa pencarian parameter, jaringan, pengacakan, dan paket eksternal. Bandingkan prediksi di baris golden yang sama. Untuk iterasi hasil tuning, siapkan validasi terpisah dan golden independen versi berikutnya. |
| Batas klaim | Keputusan hanya berlaku pada fixture v1. Data pelanggan, kinerja pada bahasa lain, penghematan waktu operator, serta latensi dan biaya layanan produksi belum diukur. Saat kandidat ditolak, pertahankan proses perutean yang ada. |
