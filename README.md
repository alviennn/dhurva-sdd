# dhurva-sdd

**dhurva-sdd membantu developer dan agen coding menyepakati perilaku yang ingin dibangun, mengerjakannya dalam langkah kecil, dan menyimpan bukti bahwa hasilnya sesuai.** Alurnya adalah **Ground → Intent → Units & Design → Bolts → Release**. Proyek baru mulai dari Intent. Pekerjaan pada sistem yang sudah berjalan mulai dari Ground.

Toolkit berisi aturan Markdown, skill `sdd-lifecycle`, referensi per domain, template instruksi agen, serta installer PowerShell dan Bash. Agen menjalankan build, tes, dan pemeriksaan memakai alat milik proyek. Keputusan dan hasilnya disimpan di repo sehingga developer lain atau agen lain bisa melanjutkan pekerjaan.

## Isi panduan

- [Mulai cepat](#mulai-cepat) · [Instalasi dan pembaruan](#instalasi-dan-pembaruan)
- [Memilih jalur proyek](#memilih-jalur-proyek) · [Lima tahap dan persetujuannya](#lima-tahap-dan-persetujuannya)
- [Pemanggilan skill](#pemanggilan-skill) · [Isi Living Vault](#isi-living-vault)
- [Desain UI dari sistem sampai layar](#desain-ui-dari-sistem-sampai-layar) · [Track pengembangan](#track-pengembangan)
- [Contoh satu fitur sampai rilis](#contoh-satu-fitur-sampai-rilis) · [Handoff dan penggunaan harian](#handoff-dan-penggunaan-harian)
- [Pemecahan masalah](#pemecahan-masalah) · [Peta repository](#peta-repository)

## Mulai cepat

1. Siapkan Git untuk mengambil toolkit, PowerShell atau Bash untuk menjalankan installer, dan agen coding pilihanmu. Clone toolkit ke folder tersendiri.
2. Pilih target instalasi. Installer mempertahankan file aturan yang sudah ada. Pesan `[KEEP]` menunjukkan file berbeda yang perlu dibandingkan dan digabung secara manual.
3. Jalankan installer dari folder toolkit. Buka **folder aplikasi yang akan dikerjakan** di agen. Bootstrap proyek bersifat opsional dan berguna untuk menyimpan instruksi lintas agen di repo tim.
4. Berikan satu permintaan konkret. Pada proyek baru, hasil pertama yang ditinjau adalah tujuan dan kriteria penerimaan. Pada proyek existing, periksa dahulu ringkasan perilaku saat ini dan bukti awal.

```sh
git clone https://github.com/alviennn/dhurva-sdd.git
cd dhurva-sdd
```

Contoh permintaan pertama untuk proyek baru:

> Gunakan sdd-lifecycle. Saya ingin pelanggan bisa memilih slot dan mendapat konfirmasi booking. Susun Intent untuk alur pertama, termasuk kondisi saat slot sudah diambil.

Untuk proyek existing:

> Gunakan sdd-lifecycle untuk menambah filter pada ekspor CSV. Telusuri eksportir dan pemanggilnya, rekam hasil ekspor tanpa filter, lalu susun rencana perubahan.

## Instalasi dan pembaruan

### Pilih lingkup pemasangan

| Tujuan | PowerShell dari folder toolkit | Bash dari folder toolkit |
| --- | --- | --- |
| Pasang aturan dan skill untuk Codex | `.\scripts\install.ps1 -Target codex` | `bash scripts/install.sh --target codex` |
| Pasang untuk Claude Code | `.\scripts\install.ps1 -Target claude` | `bash scripts/install.sh --target claude` |
| Pasang untuk Antigravity / Gemini | `.\scripts\install.ps1 -Target antigravity` | `bash scripts/install.sh --target antigravity` |
| Pasang untuk ketiga target global | `.\scripts\install.ps1 -Target all` | `bash scripts/install.sh --target all` |
| Hanya siapkan repo proyek | `.\scripts\install.ps1 -Target none -Project "D:\Project\aplikasi"` | `bash scripts/install.sh --target none --project "/path/to/aplikasi"` |
| Pasang global dan siapkan proyek sekaligus | `.\scripts\install.ps1 -Target codex -Project "D:\Project\aplikasi"` | `bash scripts/install.sh --target codex --project "/path/to/aplikasi"` |

Target bawaan adalah `antigravity`, termasuk ketika hanya memberikan argumen `-Project` atau `--project`. Gunakan `none` secara eksplisit untuk bootstrap lokal saja. Ganti path contoh dengan direktori proyek yang dimaksud. Skrip bisa membuat direktori baru jika path tersebut belum ada.

### File yang ditulis

| Target global | Aturan yang disalin | Folder skill beserta referensinya |
| --- | --- | --- |
| Antigravity / Gemini | `~/.gemini/config/GEMINI.md` | `~/.gemini/config/skills/sdd-lifecycle/` |
| Claude Code | `~/.claude/CLAUDE.md` | `~/.claude/skills/sdd-lifecycle/` |
| Codex CLI | `~/.codex/AGENTS.md` | `~/.codex/skills/sdd-lifecycle/` |

| Tujuan di repo proyek | Perilaku bootstrap |
| --- | --- |
| `AGENTS.md` | Disalin hanya jika file belum ada. Jika sudah ada, gabungkan bagian SDD yang relevan dari template secara manual. |
| `CLAUDE.md`, `.cursor/rules/sdd.mdc`, `.github/copilot-instructions.md` | File baru disalin jika belum ada. File berbeda dipertahankan dan dilaporkan dengan `[KEEP]`. |
| `docs/vault/` | Direktori dibuat. Dokumen spesifikasi diisi bersama agen saat mencapai tahap yang relevan. |

Aturan global juga dipertahankan. Saat memperbarui toolkit, jalankan installer kembali dan tinjau perbedaan yang dilaporkan. Folder skill `sdd-lifecycle` adalah salinan terkelola; simpan modifikasi lokal pada skill sebelum memperbaruinya. Rincian operasi dapat diperiksa langsung di [installer PowerShell](scripts/install.ps1) dan [installer Bash](scripts/install.sh).

### Periksa hasil pemasangan

Contoh untuk target Codex, dari folder mana pun:

```powershell
Test-Path "$HOME/.codex/AGENTS.md"
Test-Path "$HOME/.codex/skills/sdd-lifecycle/SKILL.md"
Test-Path "$HOME/.codex/skills/sdd-lifecycle/references/ui-screens.md"
```

```bash
ls -l ~/.codex/AGENTS.md ~/.codex/skills/sdd-lifecycle/SKILL.md
ls -l ~/.codex/skills/sdd-lifecycle/references/ui-screens.md
```

Sesuaikan path untuk Claude atau Gemini menggunakan tabel target. Pemeriksaan file memastikan hasil penyalinan. Untuk memeriksa pemakaian di agen, buka proyek dan minta agen menyebut tahap awal, skill yang tersedia, serta aturan proyek yang dibacanya. Cursor dan Copilot mendapat adapter tingkat proyek melalui bootstrap. Untuk agen lain seperti Windsurf, arahkan instruksi workspace ke `AGENTS.md` dan vault sesuai mekanisme agen tersebut.

## Memilih jalur proyek

| Kondisi nyata | Mulai dari | Yang diperiksa |
| --- | --- | --- |
| Folder kosong, brief, atau hanya file bootstrap | Intent | Pengguna pertama, masalah, satu hasil terukur, batas rilis pertama |
| Aplikasi existing, fork, starter yang sudah berjalan | Ground | Perilaku nyata, instruksi lokal, perubahan pengguna, kontrak, tes awal |
| Package baru di monorepo | Ground untuk workspace, lalu Intent untuk package | Konfigurasi bersama, dependensi, pemilik kontrak, konsumen |
| Aplikasi baru memakai API atau data lama | Intent untuk aplikasi, Ground untuk integrasi | Versi API, contoh respons, batas kompatibilitas, penanganan kegagalan |
| Migrasi atau penggantian sistem | Ground | Data lama, perilaku yang harus bertahan, urutan transisi, pemulihan |
| Pertanyaan, typo, atau perbaikan kecil terisolasi | Jalur cepat | Jawab langsung atau lakukan perubahan terfokus dan periksa hasilnya |

Perintah seperti *“skip spec”* atau *“langsung coding”* mengaktifkan jalur cepat. Pemeriksaan fakta, bukti hasil, dan persetujuan untuk tindakan destruktif tetap berlaku. Untuk repo lama, kegagalan tes yang sudah ada dicatat sebelum mengedit agar bisa dibandingkan dengan kondisi sesudahnya. [Panduan pengerjaan proyek](skills/sdd-lifecycle/references/project-workflows.md)

## Lima tahap dan persetujuannya

| Tahap | Pekerjaan agen | Hasil yang ditinjau |
| --- | --- | --- |
| **0 · Ground** | Baca instruksi repo, periksa working tree, telusuri entry point sampai konsumen, lalu jalankan pemeriksaan awal pada area terdampak. | `CODEBASE.md` menjadi acuan perencanaan. Penyimpangan dari konvensi yang sudah dipastikan memerlukan keputusan eksplisit. |
| **1 · Intent** | Pastikan aktor, masalah, ruang lingkup, non-goal, kendala, dan kriteria penerimaan. | **Gate 1** — pengguna menyetujui `INTENT.md` sebelum penyusunan Units. |
| **2 · Units & Design** | Pecah pekerjaan, identifikasi kontrak dan risiko, rancang UI atau evaluasi model sesuai domain, lalu urutkan langkah implementasi. | **Gate 2** — pengguna menyetujui `UNITS.md`, aturan proyek, dan spesifikasi domain yang berlaku sebelum coding. |
| **3 · Bolts** | Kerjakan satu langkah yang bisa diuji. Verifikasi perilaku baru dan lama, catat hasil, lalu perbarui status dan keputusan. | Bukti dikaitkan ke kriteria penerimaan. Masalah yang masih terbuka memiliki langkah pemeriksaan berikutnya. |
| **4 · Release** | Siapkan pemeriksaan lingkungan, migrasi, observabilitas, rollback, serta smoke test. | **Gate 3** — persetujuan eksplisit sebelum deploy produksi, push tag rilis, atau submit build ke store. Hasil pascarilis masuk `RELEASE.md`. |

**Unit** adalah bagian fitur dengan lingkup dan kontrak yang jelas. **Bolt** adalah satu langkah implementasi dalam Unit yang bisa diverifikasi. **AC** (*acceptance criterion*) menyatakan hasil yang bisa diamati. Misalnya, satu Unit ekspor laporan dapat memiliki Bolt untuk filter, Bolt untuk kompatibilitas ekspor lama, dan AC yang menyebut hasil masing-masing.

Saat muncul pilihan yang memengaruhi perilaku, agen mengajukan 1–3 pertanyaan terfokus. Untuk pilihan ganda, opsi `(Recommended)` berada di urutan pertama dengan alasan singkat. Keputusan yang sudah dikonfirmasi disimpan di vault atau `AGENTS.md` agar dapat dipakai pada sesi berikutnya. [Aturan global](rules/GLOBAL_SDD.md)

## Pemanggilan skill

**Panggil `sdd-lifecycle` saat memulai pekerjaan SDD.** Gunakan `sdd-teach` di semua tahap dan tugas jalur cepat agar pengguna memahami perubahan, alasan keputusan penting, dan bukti hasilnya. Pada awal setiap tahap, agen memanggil skill pendamping terpasang yang sesuai sebelum mengerjakan artefaknya. Referensi Markdown menyediakan prosedur, checklist, dan template untuk pekerjaan tersebut.

| Tahap | Skill yang dirujuk oleh aturan |
| --- | --- |
| Ground | `sdd-lifecycle`, serta `caveman-explore`, `research`, atau `investigate-first` untuk penelusuran luas/diagnosis (+ `product-marketing` bila ada lingkup marketing/GTM) |
| Intent | `sdd-lifecycle`, `brainstorming`, `grilling` (+ `prototype` bila butuh pembuktian cepat; + `customer-research`, `pricing` untuk lingkup produk/GTM) |
| Units & Design | `sdd-lifecycle`, `writing-plans`, `codebase-design`, `domain-modeling`, `writing-for-agents` (+ `migration`, `supabase-postgres-best-practices` untuk DB/Postgres). Untuk UI/React, pilih `design-taste-frontend`, `frontend-design`, `vercel-composition-patterns`, `antislop*`, dan `figma-*`. Untuk halaman/konversi marketing, gunakan `site-architecture`, `copywriting`, `cro`, `onboarding`. |
| Bolts | `playwright-cli` untuk pengujian UI web, `ponytail`, `executing-plans`, `lean-build`, `tdd` atau `test-driven-development`, `antislop`, `code-review`, `security-audit`, `verification-before-completion`, `finishing-a-development-branch`, `pr` (+ `vercel-react-best-practices`, `web-design-guidelines`, `supabase-postgres-best-practices` untuk Web/React/Postgres; + `diagnosing-bugs`/`surgical-patch`/`safe-refactor` bila relevan; + `seo-audit`, `schema`, `ai-seo`, `analytics`, `conversion-tracking` untuk web/SEO/tracking) |
| Release | `sdd-lifecycle` bersama referensi produksi, `security-audit`, `verification-before-completion`, `pr`, `wizard` (+ `launch`, `directory-submissions`, `marketing-loops` untuk rilis GTM) |

Skill yang dibundel installer adalah **`sdd-lifecycle`**, **`ponytail`**, **`playwright-cli`**, dan **`sdd-teach`**, masing-masing dalam folder tersendiri di direktori skills agen. Saat Bolt implementasi, Ponytail memprioritaskan penggunaan ulang kode dan dependensi yang tersedia sesuai spesifikasi yang disetujui. [Sumber Ponytail (MIT)](https://github.com/DietrichGebert/ponytail/tree/025dd5eee267e68e46ea0ef5cfdfe55b8f8c2f60/skills/ponytail). Ketersediaan skill pendamping (termasuk skill resmi dari [anthropics/skills](https://github.com/anthropics/skills), [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills), [supabase/agent-skills](https://github.com/supabase/agent-skills), pack engineering Matt Pocock, Superpowers, AntiSlop, Caveman, serta [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)) bergantung pada katalog agen. Pemetaan lengkap seluruh skill pendamping per tahap dan mode pemanggilannya tersedia di [Katalog skill pendamping](skills/sdd-lifecycle/references/skills-catalog.md). Pola seperti `figma-*` merujuk ke skill konkret yang cocok dengan tugas. Jika suatu skill atau alat tidak tersedia, catat keterbatasan yang memengaruhi hasil dan jalankan pemeriksaan yang dapat dilakukan. Muat hanya referensi yang relevan dengan Unit aktif. [Panduan skill](skills/sdd-lifecycle/SKILL.md)

Untuk menguji alur web, gunakan CLI dari instalasi Playwright proyek jika tersedia. Untuk memasang perintah mandiri, jalankan `npm install -g @playwright/cli`. Siapkan browser yang akan diuji. Catat hasil interaksi dan tautkan bukti ke kriteria penerimaan Bolt. [Skill Playwright CLI dari Microsoft](https://github.com/microsoft/playwright-cli/tree/783ef86e2b59985e5af2d0056c64801266c8e0a9/skills/playwright-cli)

## Isi Living Vault

*Living Vault* adalah catatan keputusan, spesifikasi, dan hasil verifikasi di repo aplikasi. File di root membawa aturan dan desain lintas agen. Detail perilaku dan kemajuan disimpan di `docs/vault/`.

| File di proyek pengguna | Kapan dibuat atau diperbarui | Isi |
| --- | --- | --- |
| `AGENTS.md` | Bootstrap, perencanaan, atau saat keputusan berubah | Perintah build/test/lint yang sudah dicek, konvensi, batas pihak ketiga, keputusan tim |
| `docs/vault/CODEBASE.md` | Ground untuk sistem existing | Revisi, peta area terdampak, kontrak, baseline, kendala |
| `docs/vault/INTENT.md` | Intent | Tujuan, pengguna, lingkup, non-goal, fakta domain, AC |
| `docs/vault/UNITS.md` | Perencanaan dan setiap Bolt | Unit, Bolt, AC, status, bukti aktual, hambatan, titik lanjut |
| `DESIGN.md` | Saat ada UI | Token, komponen, alur, layar, state, perilaku input, referensi implementasi |
| `docs/vault/MODEL_SPEC.md` | Saat ada ML/AI | Kontrak data, baseline, golden set, metrik, batas biaya/latensi, fallback |
| `docs/vault/RELEASE.md` | Persiapan dan pelaksanaan rilis | Pemeriksaan, sinyal sehat, pemicu rollback, smoke test, tindak lanjut |

Untuk merekam bukti, sertakan revisi, direktori kerja, perintah atau observasi, hasil aktual, serta hal yang masih belum terverifikasi. Tautkan ke artefak CI, screenshot, atau evaluasi bila ada. Hindari memasukkan kredensial dan data pengguna ke dalam bukti. [Template Living Vault](skills/sdd-lifecycle/references/vault-templates.md)

## Desain UI dari sistem sampai layar

1. **Brief dan inventaris.** Tentukan pekerjaan pengguna, perangkat, metode input, bahasa, dan konteks penggunaan. Untuk produk existing, cari sumber token, komponen bersama, override lokal, dan layar pemakainya. Bandingkan desain dengan produk yang berjalan.
2. **Fondasi visual.** Definisikan peran warna per tema, tipografi dan fallback font, line height, spacing, grid, lebar konten, radius, elevation, ikon, motion, dan visualisasi data bila relevan. Hubungkan token semantik ke implementasi. Misalnya, peran `focus.ring` menentukan indikator fokus pada beberapa jenis kontrol.
3. **Kontrak komponen.** Catat anatomi, variant, nilai awal, event, perilaku keyboard/touch, nama aksesibel, serta state yang berlaku. Tentukan perilaku kombinasi state, misalnya field invalid ketika form sedang mengirim data.
4. **Alur dan spesifikasi layar.** Beri ID layar dan kaitkan ke AC. Tentukan aktor, entry point, urutan baca, aksi utama, data, dan tujuan setelah berhasil atau batal. Rancang kondisi kosong, loading, gagal, akses ditolak, data kedaluwarsa, dan pemulihan sesuai kebutuhan.
5. **Wireframe, desain detail, prototipe.** Gunakan konten representatif termasuk nama panjang, data hilang, dan terjemahan. Uji layout sempit dan lebar, perilaku scroll, dan fokus setelah dialog ditutup. Jika memakai Figma, hubungkan frame, variables, styles, dan instance ke kontrak kode. Preview aplikasi dapat digunakan dalam alur code-first.
6. **Review dan QA.** Minta reviewer menyelesaikan satu tugas utama dan satu alur pemulihan. Bandingkan implementasi dengan desain pada viewport, tema, state, dan fixture yang sama. Verifikasi navigasi keyboard, keterbacaan, input sentuh, dan pengumuman status melalui interaksi nyata.

Contoh pada layar konfirmasi booking: setelah slot diambil pengguna lain, tampilkan pesan konflik, kembalikan fokus ke pemilihan slot, dan pertahankan data kontak. Screenshot membuktikan tampilan pesan. Tes interaksi membuktikan fokus serta data yang dipertahankan. [Panduan design system](skills/sdd-lifecycle/references/ui-design-system.md) · [Spesifikasi dan contoh layar](skills/sdd-lifecycle/references/ui-screens.md)

## Track pengembangan

Saat Gate 2, pilih kriteria dari standar yang berlaku dan catat versi, skenario uji, ambang yang disepakati, serta bukti yang akan direkam. [Peta standar dan contoh bukti](skills/sdd-lifecycle/references/standards.md) menghubungkan WCAG, OpenAPI, ASVS, MASVS, panduan platform, NIST SSDF, NIST AI RMF, dan praktik rekayasa ML dengan pemeriksaan proyek.

| Track | Fokus spesifikasi | Contoh verifikasi |
| --- | --- | --- |
| [Web dan API](skills/sdd-lifecycle/references/web.md) | Routing, rendering, kontrak API, cache, otorisasi, browser dan layout | Tes endpoint dan konsumen, build, alur browser, screenshot responsif, keyboard. Untuk API-only fokus pada kontrak. |
| [Mobile](skills/sdd-lifecycle/references/mobile.md) | Navigasi, deep link, offline, izin, keyboard, safe area, penyimpanan lokal | Uji device/emulator, restart, penolakan izin, pemulihan offline, ukuran teks, dan alur store bila merilis. |
| [ML dan AI](skills/sdd-lifecycle/references/ml-ai.md) | Input/output, pembagian data, baseline, golden set, anggaran biaya dan latensi, versi prompt/model | Bandingkan metrik pada dataset berversi, periksa kasus gagal, fallback, latensi, dan biaya. |
| [Produksi](skills/sdd-lifecycle/references/production.md) | Paritas konfigurasi, migrasi, rollout bertahap, observabilitas dan pemulihan | Uji migrasi di lingkungan terisolasi, periksa sinyal kesehatan, rekam smoke test sesudah deploy disetujui. |

Untuk produk gabungan, misalnya aplikasi mobile dengan API dan model rekomendasi, buka track sesuai batas yang disentuh Bolt. Kontrak lintas komponen perlu diuji dari sisi pemanggil maupun penyedia.

## Contoh satu fitur sampai rilis

**Permintaan:** *“Tambahkan filter periode pada ekspor CSV. Ekspor terjadwal yang ada harus tetap berjalan.”* Berikut contoh isi artefak untuk repo existing. Nama kriteria dan Bolt bersifat ilustratif.

| Langkah | Contoh catatan |
| --- | --- |
| Ground | Temukan route ekspor, fungsi pembentuk CSV, job terjadwal, dan tesnya. Simpan fixture tersanitasi serta urutan kolom dan baris keluaran lama. |
| Intent | AC-01: ekspor tanpa filter menghasilkan keluaran setara baseline. AC-02: filter memakai zona waktu yang disepakati. AC-03: periode tanpa hasil tetap menghasilkan header yang benar. |
| Units & Design | Tetapkan kontrak input tanggal dan batas inklusif/eksklusif. Bila filter tersedia di UI, definisikan layar, validasi rentang terbalik, label zona waktu, serta pesan hasil kosong. |
| Bolt pertama | Implementasikan filter pada pemilik logika ekspor. Jalankan fixture untuk batas awal/akhir dan hasil kosong. Hubungkan hasil aktual ke AC-02 dan AC-03. |
| Bolt berikutnya | Jalankan ekspor biasa dan job terjadwal tanpa parameter baru. Bandingkan dengan baseline dan catat hasil untuk AC-01. Verifikasi interaksi UI jika ada. |
| Release | Periksa satu ekspor lama dan satu ekspor terfilter. Catat pemicu rollback, pihak yang bertindak, dan hasil smoke test sesudah rilis. |

Jika tes baseline sudah gagal, rekam kegagalannya sebelum mengubah kode. Bila kredensial layanan tidak tersedia, uji logika lokal dengan fixture, lalu catat perintah integrasi dan prasyarat yang masih diperlukan. Status hasil harus mencerminkan pemeriksaan yang benar-benar dijalankan.

### Memeriksa vault dan perubahan spesifikasi

Dari proyek yang disiapkan dengan installer, jalankan `python .sdd/validate-vault.py .` untuk memeriksa struktur rencana. Tambahkan `--close --unit 1` untuk menutup Unit 1 atau `--close` untuk seluruh proyek. Pada instalasi global tanpa bootstrap proyek, gunakan `scripts/validate-vault.py` di folder skill `sdd-lifecycle` terpasang dengan argumen yang sama. Saat menutup pekerjaan, jalankan tes lalu catat `PASS: <perintah atau artefak dan hasil aktual>` pada setiap Bolt yang selesai. Validator memeriksa catatan tersebut. Pembuktian perilaku berasal dari tes atau observasi yang dirujuk.

Dari checkout toolkit, jalankan `python scripts/validate-vault.py <folder-proyek>` dengan Python 3. Pemeriksaan membaca daftar AC di INTENT dan tabel Bolt di UNITS sesuai template. Exit code 1 menandakan referensi, status, atau bukti bermasalah. Pemeriksaan struktur ini melengkapi pengujian fitur. Jika AC yang sudah disetujui berubah, catat perilaku lama dan baru, persetujuan serta revisinya, buka kembali Bolt terkait, dan jalankan ulang pemeriksaannya. Contoh yang bisa dijalankan: [Ekspor CSV](examples/csv-export/README.md) · [Web UI Pratinjau Judul](examples/web-form/README.md) · [Evaluasi ML Offline](examples/ml-classifier/README.md).

## Handoff dan penggunaan harian

**Mulai Bolt setelah persetujuan**

> Baca keputusan terakhir di AGENTS.md dan UNITS.md. Kerjakan Bolt pertama yang siap, jalankan pemeriksaan terkait AC, lalu catat hasil dan revisinya.

**Melanjutkan pekerjaan di agen lain**

> Baca AGENTS.md dan entri Bolt aktif di docs/vault/UNITS.md. Cocokkan revisi dan perubahan lokal dengan catatan handoff. Lanjutkan dari pemeriksaan terakhir dan laporkan jika asumsi sudah berubah.

**Meninjau UI sebelum coding**

> Tinjau DESIGN.md bersama alur di INTENT.md. Jalankan tugas utama dan alur pemulihan pada prototipe atau preview. Catat screen ID, masalah, serta keputusan yang perlu disepakati di Gate 2.

**Menyiapkan rilis**

> Cocokkan semua AC dengan bukti terbaru. Susun RELEASE.md berisi status migrasi, smoke test yang akan dijalankan, sinyal sehat, dan langkah pemulihan. Sajikan ringkasan untuk persetujuan rilis.

Sebelum berpindah sesi, simpan Bolt aktif, revisi, perubahan lokal, hasil terakhir, dan satu langkah lanjut yang dapat dijalankan. Untuk menghemat konteks, baca dokumen sesuai tahap. Sesi baru setelah Gate 2 atau antar-Unit dapat dimulai dari keputusan yang telah dicatat. Gunakan perintah pemadatan konteks bila tersedia di agen. [Panduan handoff dan adapter](skills/sdd-lifecycle/references/multi-agent.md)

## Pemecahan masalah

| Gejala | Pemeriksaan dan tindakan |
| --- | --- |
| Skill belum terdeteksi | Cocokkan target instalasi dan lokasi `SKILL.md` dengan tabel. Pastikan sesi memakai agen dan akun yang sama. Buka sesi proyek baru dan periksa katalog skill. |
| Ada `docs/vault/` tetapi belum ada spesifikasi | Bootstrap hanya membuat folder dan instruksi proyek. Mulai Ground atau Intent untuk mengisi dokumen pertama. |
| Instruksi proyek lama masih muncul | Periksa `AGENTS.md` di root dan instruksi lokal di package terkait. Installer mempertahankan `AGENTS.md` yang sudah ada. Gabungkan perubahan template yang diperlukan. |
| Aturan kustom berubah setelah pemasangan | Bandingkan file tujuan dengan salinan sebelumnya atau riwayat Git. Gabungkan bagian SDD dan aturan lokal sebelum bootstrap berikutnya. |
| Skill pendamping atau pemeriksa kontras belum tersedia | Periksa katalog dan alat proyek. Dokumentasikan alat yang benar-benar dipakai serta pemeriksaan yang masih tertunda. |
| Pekerjaan kecil mendapat rencana terlalu panjang | Nyatakan lingkupnya dan gunakan jalur cepat, misalnya “perbaiki typo ini langsung”. |
| Status Bolt selesai tetapi bukti kurang | Minta perintah, revisi, fixture, dan hasil aktual. Buka kembali kriteria yang belum bisa diverifikasi. |
| Dua agen mengerjakan area yang sama | Sinkronkan revisi dan status Bolt. Bagi kepemilikan pekerjaan menurut file atau kontrak, lalu periksa kembali integrasi setelah perubahan digabung. |

## Peta repository

| Lokasi | Isi |
| --- | --- |
| [rules/GLOBAL_SDD.md](rules/GLOBAL_SDD.md) | Aturan global, pemanggilan skill, tahapan, persetujuan, bukti, dan jalur cepat |
| [skills/sdd-lifecycle/SKILL.md](skills/sdd-lifecycle/SKILL.md) | Titik masuk skill dan pemilihan referensi |
| [skills/sdd-lifecycle/references/](skills/sdd-lifecycle/references/) | Alur proyek, web, mobile, ML/AI, produksi, design system, layar, vault, multi-agent, standar, dan katalog skill pendamping |
| [templates/AGENTS.md](templates/AGENTS.md) | Aturan proyek yang dapat digunakan lintas agen |
| [templates/CLAUDE.md](templates/CLAUDE.md), [Cursor](templates/cursor-sdd.mdc), [Copilot](templates/copilot-instructions.md) | Adapter proyek menuju instruksi bersama |
| [scripts/](scripts/) | Installer PowerShell dan Bash |
| [LICENSE](LICENSE) | Lisensi MIT |

Saat memodifikasi toolkit, ubah aturan universal di `GLOBAL_SDD.md`, alur pemanggilan di `SKILL.md`, dan detail domain di referensi terkait. Periksa kembali contoh perintah di README ketika mengubah installer.
