# Verifikasi pratinjau judul

## Unit 1: Alur pratinjau judul dan pemulihan kesalahan

Halaman berada di `examples/web-form/index.html` dengan tes browser Chromium pada viewport desktop `1440×900` dan seluler `375×812` di `examples/web-form/test_form.py`. Jalankan perintah dari root toolkit.

| Bolt | Criteria | Status | Verification Evidence |
| --- | --- | --- | --- |
| B1 | AC-01 | done | PASS: `python -m unittest discover -s examples/web-form -v` lulus (2/2: `test_desktop`, `test_mobile`); pratinjau teks `Pratinjau judul: Agenda tim` terlihat di viewport pada `1440×900` dan `375×812` (tangkapan layar `desktop-success.png`, `mobile-success.png`). |
| B2 | AC-02 | done | PASS: `python -m unittest discover -s examples/web-form -v` lulus (2/2: `test_desktop`, `test_mobile`); judul spasi membersihkan pratinjau, menampilkan pesan koreksi, menandai `aria-invalid="true"`, dan mengembalikan fokus ke input; menekan Enter setelah diisi ulang memulihkan pratinjau serta menghapus pesan dan `aria-invalid` (tangkapan layar `*-error.png`, `*-recovered.png`). |

Catatan cakupan: verifikasi seluler menggunakan viewport `375×812` pada Chromium headless (bukan perangkat iOS/Android fisik).
