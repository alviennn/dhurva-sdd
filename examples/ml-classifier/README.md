# Evaluasi offline pemilah tiket

Contoh ini melatih model Naive Bayes dari 12 judul tiket sintetis untuk menyarankan antrean `akses` atau `tagihan`. Delapan tiket terpisah dipakai untuk mengukur apakah model memperbaiki tebakan kelas terbanyak. Data uji memuat tiket dengan kata-kata yang belum pernah terlihat saat latihan.

Dengan Python 3.10 atau lebih baru, jalankan dari root toolkit. Evaluator memakai pustaka standar dan data di folder contoh ini.

```sh
python examples/ml-classifier/evaluate.py
python -m unittest discover -s examples/ml-classifier -v
```

Untuk melihat penolakan dari jalur evaluasi yang sama, jalankan:

```sh
python examples/ml-classifier/evaluate.py --candidate majority
```

| Kandidat pada fixture v1 | Tepat | Recall akses / tagihan | Keputusan |
| --- | --- | --- | --- |
| Naive Bayes | 7/8 | 100% / 75% | Lulus, exit 0 |
| Kelas terbanyak | 4/8 | 100% / 0% | Ditolak, exit 1 |

Tiket `G08` menggambarkan pemotongan saldo dengan kosakata baru. Model menggunakan prior kelas dan merutekannya ke akses, padahal labelnya tagihan. Kasus ini membatasi kesimpulan yang bisa diambil dari fixture kecil. Ambang, pembagian data, dan batas penggunaan tercantum dalam [spesifikasi model](docs/vault/MODEL_SPEC.md). [Intent](docs/vault/INTENT.md) dan [bukti per Bolt](docs/vault/UNITS.md) menghubungkan hasil uji dengan kebutuhan operator.
