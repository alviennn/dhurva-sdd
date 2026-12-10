# SDD Teach — Explanation & Handoff Formats

Use these compact templates when explaining decisions, Bolt completions, root causes, or walkthroughs. Adapt language to match the user and omit sections that do not apply.

---

## 1. Decision / Gate Brief Format

Use when presenting a trade-off or requesting Gate 1 / Gate 2 / Gate 3 approval:

```markdown
**Keputusan / Gerbang:** <apa yang diputuskan sekarang>
**Konteks nyata:** <perilaku saat ini atau kendala dari codebase/spesifikasi>

1. **(Recommended) <Opsi A>** — <dampak langsung ke pengguna/kode>; <trade-off / batasannya>; <mudah/sulit dibalik>.
2. **<Opsi B>** — <dampak langsung>; <trade-off>; <mudah/sulit dibalik>.

**Cara kita memverifikasi setelah disetujui:** <tes / perintah / observasi spesifik>
```

---

## 2. Bolt Delivery Summary Format

Use at the end of a Stage 3 Bolt (or multi-file fix):

```markdown
**Hasil sekarang:** <apa yang kini bisa dilakukan pengguna — sebelum → sesudah>
**Perubahan utama:**
- [file-a](file:///abs/path) — <alasan perubahan dalam 1 baris>
- [file-b](file:///abs/path) — <alasan perubahan dalam 1 baris>

**Bukti verifikasi:**
- `<command>` → `<jumlah lulus / hasil aktual>`
- **Belum terverifikasi:** <sebutkan secara eksplisit jika ada, atau tulis "Tidak ada di cakupan Bolt ini">
```

---

## 3. Root-Cause Bug Explanation Format

Use after diagnosing a bug (`systematic-debugging` / `diagnosing-bugs` / `surgical-patch`):

```markdown
**Gejala:** <apa yang gagal / perilaku keliru yang terlihat>
**Akar masalah:** <mekanisme penyebabnya, menunjuk ke file:baris nyata>
**Perbaikan:** <perubahan terkecil yang memutus akar masalah>
**Bukti tidak regresi:** `<perintah tes baru + tes lama>` → `<hasil aktual>`
```

---

## 4. Concrete Code Walkthrough & 1-Step Check Format

Use when the user asks to understand a mechanism or learn a concept from the codebase:

```markdown
**Konsep inti (1 kalimat):** <definisi praktis yang langsung terkait ke kode proyek>
**Alur nyata (1 contoh input → output):**
1. **Input:** `<contoh konkret>` masuk ke [entry.ext](file:///abs/path#L10-L20).
2. **Proses / Keputusan:** <apa yang dicek atau diubah pada state/data>.
3. **Output / Efek:** `<hasil akhir atau recovery state>`.

*(Opsional jika user ingin latihan)* **Cek cepat:** Jika input diubah menjadi `<kasus tepi>`, menurut Anda hasil apa yang keluar?
```
