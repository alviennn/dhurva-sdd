# Verifikasi pemilah tiket

## Unit 1: Evaluasi rute tiket

Kontrak v1 dan ambang keputusan ada di [spesifikasi model](MODEL_SPEC.md). Jalankan perintah dari root toolkit.

| Bolt | Criteria | Status | Verification Evidence |
| --- | --- | --- | --- |
| B1 | AC-01 | done | PASS: `python -m unittest discover -s examples/ml-classifier -v` memverifikasi kosakata latih serta penolakan ID dan teks terduplikasi di golden. |
| B2 | AC-02 | done | PASS: `python examples/ml-classifier/evaluate.py` menghasilkan 7/8 benar, naik dari 4/8. Pada `--candidate majority`, kenaikan 0 dan exit 1 membuktikan kandidat ditolak. |
| B3 | AC-03 | done | PASS: `test_reproduce_report_from_another_directory` membandingkan keluaran dua proses Python dari direktori berbeda dan menghasilkan JSON identik. |
