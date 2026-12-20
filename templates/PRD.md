---
title: "<nama produk> — PRD"
version: "<revisi>"
date: "<YYYY-MM-DD>"
classification: Internal
mode: forward
maturity: draft
source: "<brief atau bukti sistem lama>"
---

# <Nama produk> — PRD

Pemilik <peran> · Platform <cakupan> · Persetujuan <revisi, tanggal, pemberi keputusan>

## 1. Latar Belakang & Tujuan
### 1.1 Latar Belakang
<Siapa yang mengalami masalah, dalam kondisi apa, dampak dan sumber bukti.>
### 1.2 Tujuan
| Sasaran | Baseline | Target | Cara ukur | Sumber |
| --- | --- | --- | --- | --- |
| <hasil pengguna> | UNVERIFIED | <ambang> | <pengukuran> | <rujukan> |

## 2. Aktor
| Aktor | Tanggung jawab dan batas akses | Sumber |
| --- | --- | --- |
| <peran> | <aksi yang boleh dan tidak boleh dilakukan> | <rujukan> |

## 3. Kebutuhan Fungsional
### 3.1 <Modul>
| ID | Prioritas | Perilaku dan aturan bisnis | Alur | Kriteria | Sumber |
| --- | --- | --- | --- | --- | --- |
| REQ-01 | P0 | <pemicu dan hasil> | UJ-1 | AC-01 | <keputusan atau bukti> |

### Non-Goals
<Di luar rilis ini dan alasan.>

## 4. User Journey
### UJ-1 — <tujuan aktor>
- Aktor, kondisi awal dan pemicu <...>
- Langkah pengguna → respons sistem → perubahan data <...>
- Gagal, pembatalan, pemulihan dan kondisi akhir <...>
- Rujukan REQ-01 → AC-01 di INTENT.md

## 5. Kebutuhan Non-Fungsional
| Aspek | Batas yang disepakati | Verifikasi | Sumber |
| --- | --- | --- | --- |
| Performa | <beban dan ambang> | <uji> | <bukti> |
| Keamanan | <akses dan data> | <uji izin dan penolakan> | <bukti> |
| Ketersediaan | <target dan pemulihan> | <simulasi> | <bukti> |
| Kepatuhan dan batas lain | <aturan relevan> | <pemeriksaan> | <versi> |

## 6. Open Items
| ID | Pertanyaan atau keputusan | Prioritas | Asal | Pemilik | Status dan dampak |
| --- | --- | --- | --- | --- | --- |
| OQ-FL-1 | <ketidakpastian> | P1 | UJ-1 | <peran> | <terbuka atau keputusan D-001> |

### Riwayat keputusan
- D-001 · <tanggal, alasan, pemberi persetujuan, revisi dan AC terdampak>.
