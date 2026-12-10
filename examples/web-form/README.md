# Contoh web · pratinjau judul

Buka `index.html` di browser. Masukkan judul, lalu pilih **Pratinjau**. Kosongkan judul dan coba lagi untuk melihat pesan koreksi. Setelah judul diperbaiki, tekan Enter. Pratinjau ini berjalan sepenuhnya di browser.

Jalankan dari root toolkit dengan Python dalam virtual environment:

```sh
python -m pip install -r examples/web-form/requirements.txt
python -m playwright install chromium --only-shell
python -m unittest discover -s examples/web-form -v
```

Di CI Linux, gunakan `python -m playwright install --with-deps chromium --only-shell` untuk menyiapkan pustaka sistem. Tes membuka halaman yang sama di Chromium headless pada 1440×900 dan 375×812. Untuk merekam tangkapan layar sukses, kesalahan, dan pemulihan, setel `SDD_WEB_EVIDENCE_DIR` ke direktori keluaran sebelum menjalankan tes. Cakupan seluler di sini adalah ukuran viewport Chromium.

Kriteria dan hasil pengujian tersedia di [INTENT](docs/vault/INTENT.md) dan [UNITS](docs/vault/UNITS.md).
