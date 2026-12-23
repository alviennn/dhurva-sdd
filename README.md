<div align="center">

<img src="assets/dhurva-banner.png" alt="dhurva tech — dhurva-sdd Spec-Driven Development Toolkit" width="100%" />

# dhurva-sdd

**Toolkit Spec-Driven Development (*SDD*) lintas agen coding — dari ide sampai rilis produksi.**

[![Toolkit CI](https://github.com/alviennn/dhurva-sdd/actions/workflows/toolkit.yml/badge.svg)](https://github.com/alviennn/dhurva-sdd/actions/workflows/toolkit.yml)
[![Lisensi MIT](https://img.shields.io/badge/Lisensi-MIT-10b981.svg)](LICENSE)
[![Multi-Agen](https://img.shields.io/badge/Agen-Antigravity%20%7C%20Codex%20%7C%20Claude%20%7C%20Cursor%20%7C%20Copilot-0f172a.svg)](#arsitektur-living-vault--multi-agen)
[![Python 3.10+](https://img.shields.io/badge/Python-3.10%2B-38bdf8.svg)](#validasi-vault--contoh-yang-bisa-dijalankan)

[Mulai Cepat](#mulai-cepat) · [Alur 5 Tahap](#alur-5-tahap--3-gerbang-persetujuan) · [Instalasi](#instalasi--pembaruan) · [Living Vault](#arsitektur-living-vault--multi-agen) · [Skill & Ekosistem](#skill-bundel--ekosistem-pendamping) · [Contoh Runnable](#validasi-vault--contoh-yang-bisa-dijalankan) · [Peta Repo](#peta-repository)

</div>

---

**`dhurva-sdd`** membantu developer dan agen coding menyepakati perilaku yang ingin dibangun sebelum menulis kode, mengerjakannya dalam langkah kecil (**Bolt**), memverifikasi hasilnya dengan alat milik proyek, dan menyimpan seluruh keputusan di dalam repo agar developer atau agen lain bisa langsung melanjutkan pekerjaan tanpa kehilangan konteks.

| Prinsip Inti | Nilai Praktis Saat Development |
| --- | --- |
| **Spesifikasi, bukan prompt acak** | Alur terstruktur **Ground → Intent → Units & Design → Bolts → Release** dengan 3 gerbang persetujuan eksplisit (**Gate 1–3**). |
| **Bukti nyata sebelum klaim selesai** | Setiap Bolt wajib terhubung ke kriteria penerimaan (**AC**) dan bukti `PASS:` yang dapat dicek ulang dengan `validate-vault.py --close`. |
| **Portabel lintas agen & hemat token** | Seluruh memori proyek hidup sebagai Markdown ringkas (**Living Vault**), memuat maksimal 1–3 skill relevan per langkah, dan aman di-reset antar fase. |
| **Cakupan multi-domain** | Mendukung **Web & API**, **Mobile**, **ML/AI**, serta **Produksi**, lengkap dengan jalur cepat (*Escape Hatch*) untuk perbaikan kecil. |

---

## Mulai Cepat

Pasang sekali dengan **Python 3.10+** dan koneksi internet. Tidak perlu Git, folder repo, atau hak administrator. Perintah berikut menjalankan [kode installer](skills/sdd-lifecycle/scripts/dhurva.py) dari cabang `main` di GitHub. Tinjau sumbernya sebelum menjalankan.

**Windows · PowerShell**

```powershell
python -I -c "from urllib.request import urlopen; exec(urlopen('https://raw.githubusercontent.com/alviennn/dhurva-sdd/main/skills/sdd-lifecycle/scripts/dhurva.py', timeout=20).read())" install
```

**macOS / Linux · Bash atau Zsh**

```bash
python3 -I -c "from urllib.request import urlopen; exec(urlopen('https://raw.githubusercontent.com/alviennn/dhurva-sdd/main/skills/sdd-lifecycle/scripts/dhurva.py', timeout=20).read())" install
```

1. Pilih **Codex**, **Claude Code**, **Antigravity / Gemini**, atau **semua**. Tekan Enter tanpa pilihan untuk batal. Tambahkan `codex`, `claude`, `antigravity`, atau `all` setelah `install` untuk melewati menu.
2. Jalankan `dhurva doctor`. Jika perintah belum dikenali, ikuti [petunjuk PATH](#mengaktifkan-perintah-dhurva).
3. Buka sesi baru di agent pilihan, masuk ke folder aplikasi, lalu tulis permintaan seperti *“Tambahkan filter periode pada ekspor CSV. Periksa perilaku lama sebelum mengubah kode.”*

Untuk versi berikutnya cukup jalankan **`dhurva update`**. Target agent tersimpan di `~/.dhurva/state.json`.

## Alur 5 Tahap & 3 Gerbang Persetujuan

<p align="center">
  <img src="assets/sdd-pipeline.svg" alt="Alur 5 tahap dhurva-sdd dari Ground sampai Release dengan 3 gerbang persetujuan" width="100%" />
</p>

| Tahap | Pekerjaan Agen | Artefak & Gerbang |
| --- | --- | --- |
| **0 · Ground** *(existing)* | Baca instruksi lokal, periksa working tree, telusuri entry point hingga konsumen, dan rekam baseline tes sebelum mengedit. | `docs/vault/CODEBASE.md` — acuan mengikat agar perubahan selaras dengan repo nyata. |
| **1 · Intent & PRD** *(Idea)* | Pastikan masalah, persona, KPI, kebutuhan `REQ-XX`, non-goal, alur utama/pemulihan, dan kriteria penerimaan (`AC-XX`). | **Gate 1** — persetujuan eksplisit atas `docs/vault/PRD.md` & `INTENT.md` sebelum perencanaan. |
| **2 · Units & Design** *(Plan)* | Pecah fitur menjadi **Unit** & **Bolt** terurut, rancang sistem/layar UI atau kontrak evaluasi ML, lalu kunci aturan proyek. | **Gate 2** — persetujuan atas `UNITS.md`, `AGENTS.md`, serta `DESIGN.md` / `MODEL_SPEC.md`. |
| **3 · Bolts** *(Build → Verify → Review)* | Implementasi 1:1 seminimal mungkin (`ponytail`), verifikasi dengan tes/browser/eval nyata, jalankan `code-review` 2 sumbu (*Standards + Spec*), lalu cek `--close`. | Tautkan bukti aktual `PASS:` ke AC di berkas Unit aktif. |
| **4 · Release** *(Ship)* | Lengkapi audit keamanan, paritas env/secrets, migrasi + rollback, observabilitas, lalu jalankan smoke test pascarilis. | **Gate 3** — konfirmasi eksplisit sebelum deploy produksi, tag rilis, atau submit store; hasil masuk `RELEASE.md`. |

> [!TIP]
> **Unit** adalah potongan fitur dengan kontrak yang jelas. **Bolt** adalah satu langkah implementasi terverifikasi di dalam Unit. **AC** (*Acceptance Criterion*) adalah hasil nyata yang bisa diamati. Saat muncul ambiguitas, agen mengajukan 1–3 pertanyaan pilihan ganda dengan opsi **`(Recommended)`** di urutan pertama. Lihat aturan lengkap di [rules/GLOBAL_SDD.md](rules/GLOBAL_SDD.md).

---

## Migrasi tech stack

Jalankan dari checkout atau gunakan jalur absolut ke `workflow.py` dalam skill terpasang. Gunakan dua direktori proyek terpisah.

```sh
python scripts/workflow.py map-features lama --target baru --json
```

Inventaris statis memasangkan dekorator rute Python, panggilan literal app/router/server JavaScript dan nama tes sederhana. Tinjau lokasi sumber, pasangan ambigu, fitur hilang dan tambahan. Rute dinamis, prefix router dan framework lain perlu diperiksa manual. Nama cocok belum membuktikan perilaku setara.

### Migrasi SQLite

Gunakan snapshot SQLite lokal yang sudah ditutup, tanpa WAL atau journal aktif, dan cukup RAM untuk satu salinan database. Simulasi berlangsung di memori. Buat `lama/peta.json` bila nama tabel atau kolom berubah. Misalnya `{"tables":{"team":"groups"},"columns":{"team":{"label":"name"}}}`. Kunci memakai nama asal. Tanpa pemetaan, struktur dipertahankan.

```sh
python scripts/workflow.py migrate-data lama --source data.db --mapping peta.json --target baru/data.db
python scripts/workflow.py migrate-data lama --source data.db --mapping peta.json --target baru/data.db --apply
```

Tujuan relatif terhadap direktori kerja. Siapkan folder tujuan terlebih dahulu. Setelah pemeriksaan isi dan integritas, publikasi memakai hard link lokal tanpa menimpa berkas lama. Hasil identik dapat digunakan ulang. Saat konflik, pertahankan database lama dan pilih tujuan kosong. Uji konsumen sebelum beralih. Perubahan tipe, konversi mesin lain dan database produksi tidak didukung.

### Uji paralel lokal

Gunakan hanya runner tepercaya yang berjalan sebagai satu proses, tanpa turunan atau akses produksi. Jalankan di dua salinan proyek terisolasi. Runner menerima satu nilai JSON lewat stdin per kasus dan harus mencetak hasil deterministik ke stdout. Contoh `lama/cases.json` berisi `{"valid":{"qty":2},"empty":{"qty":0}}`. ID kasus tampil di laporan, jadi jangan memakai informasi sensitif sebagai ID.

```sh
python scripts/workflow.py compare-runs lama --target baru --cases cases.json \
  --legacy-cmd '["/usr/bin/python3","runner.py"]' \
  --candidate-cmd '["/usr/bin/node","runner.js"]' --timeout 10 --approve --json
```

Sesuaikan jalur absolut program dengan mesin lokal. Di Windows, gunakan jalur seperti `C:/Python/python.exe` di dalam array JSON. Argumen diberikan langsung tanpa shell. Pakai `--approve` hanya setelah meninjau dua perintah. Ini menjalankan kode lokal dengan izin pengguna dan tidak menyediakan sandbox. Laporan membandingkan byte stdout tanpa mencetak payload, stdout atau stderr. Keluaran kosong, hasil berbeda, exit gagal dan timeout memblokir perbandingan. Batas waktu berlaku per proses per kasus. Hasil sama hanya berlaku untuk kasus yang diuji.

## Bekerja dengan proyek SDD

Bootstrap proyek menambahkan `/docs/` ke `.gitignore` dan menjaga aturan sebelumnya. Dokumen diskusi tetap lokal. Jika muncul `TRACKED_DOCS`, Git sudah melacak sebagian file. Installer mempertahankan indeks Git. Agent harus mengecualikan direktori itu saat commit dan meminta persetujuan sebelum melepas pelacakan. Aturan ini hanya berlaku di root proyek. Contoh di `examples/*/docs/` tetap bisa diuji.

### Buka satu Unit

Gunakan [PRD enam bagian](templates/PRD.md) untuk review tim. [Panduan dokumen](skills/sdd-lifecycle/references/vault-templates.md) mengadaptasi struktur Mega-SDD. Hubungkan kebutuhan ke alur di `context.md`, kriteria di `INTENT.md` dan satu Unit pelaksana. Setiap Unit menyebutkan sumber, file target, klaim, dependensi, aturan dan bukti pengujian.

Pada rencana baru, cari hasil yang dituju di `docs/vault/UNITS.md` milik proyek. Jika sudah tahu ID, langsung buka berkas terkait di `docs/vault/units/`. Lihat [format indeks dan Unit](skills/sdd-lifecycle/references/vault-templates.md). Contoh berikut membaca Unit pertama pada proyek contoh dari checkout toolkit.

```sh
python scripts/workflow.py unit examples/csv-export --unit 1
python scripts/workflow.py inspect . --task "perubahan techstack" --require git --json
```

Di proyek konsumen gunakan jalur absolut ke `sdd-lifecycle/scripts/workflow.py` yang terpasang. Bentuk umum perintah adalah `python scripts/workflow.py AKSI PROYEK`. Gunakan `--change NAMA` untuk tugas dalam perubahan terbatas. ID angka dan U-005 didukung. Validator memeriksa keseluruhan indeks secara lokal tanpa meminta agent memuat semua Unit. Vault lama tetap terbaca.

| Aksi | Masukan dan hasil |
| --- | --- |
| inspect | Ulangi `--file`, `--require`, `--optional`, `--env NAMA` atau `--skill DIREKTORI`. Periksa rekomendasi dengan pemanggil asli. Risiko tinggi tetap guarded. |
| bind / index | `bind . --file scripts/workflow.py` menghasilkan SHA-256. Gunakan `--expect jalur:sha256`, `--new jalur`, `--symbol modul.py:nama`. `index . --file modul.py` membaca definisi Python tingkat atas. |
| preview | `--surface web --file DESIGN.md --desktop layar.html --mobile layar.html --recovery galat.html` memeriksa keberadaan artefak. Agent tetap harus membuka dan menilai render. |
| checkpoint / resume | `checkpoint . --unit 5 --bolt B5.1 --revision 3 --proof "hasil tes" --file jalur --next "uji regresi"` mengganti checkpoint lokal. Lanjutkan dengan `resume . --revision 3`. |
| sync | `sync . --base HEAD` melaporkan Unit terdampak dan file yang belum dipetakan. Gunakan SHA terakhir yang terverifikasi untuk perubahan lintas commit. |
| delivery | `--revision 3 --report hasil.json` memeriksa laporan seperti `{"revision":"3","intent":"SHA256_INTENT","results":{"AC-01":{"status":"PASS","proof":"tes aktual","files":{"jalur":"SHA256"}}}}`. Isi semua AC dengan bukti asli. |
| remember / recall / promote / undo | `remember . --key layout --value compact` menyimpan preferensi lokal. `promote . --key layout --approve` mencatat izin berbagi. Tidak mengubah konfigurasi global. `undo . --key layout` membatalkan perubahan terakhir. |
| parity | `parity lama --target baru --file hasil/alur.json` membandingkan berkas hasil uji di dua direktori terpisah. Jalankan aplikasi dan tes perilaku secara terpisah. |

Status READY dan WARNING memakai kode 0, BLOCKED memakai 1, masukan tidak valid memakai 2. Keputusan memerlukan tombol interaktif dari host. Tanpa dukungan tersebut agent menahan langkah terkait dengan DECISION_PENDING.

### Contoh permintaan ke agent

> **Proyek baru (Greenfield):**
> *"Saya ingin pelanggan bisa memilih slot jadwal dan mendapat konfirmasi booking, termasuk penanganan saat slot sudah diambil. Mulai dari Intent."*

> **Proyek existing (Brownfield):**
> *"Tambahkan filter periode pada ekspor CSV. Telusuri eksportir dan pemanggilnya dulu, rekam hasil baseline tanpa filter, lalu susun rencana perubahan."*

> **Perbaikan kecil (Escape Hatch):**
> *"Langsung perbaiki bug validasi kosong di form ini dan jalankan tesnya."*

---

## Instalasi & Pembaruan

### Kelola instalasi dari folder mana pun

| Perintah | Hasil |
| --- | --- |
| `dhurva version` | Tampilkan ID versi dan agent terpasang. |
| `dhurva doctor` | Periksa file yang hilang atau berubah. |
| `dhurva update --check` | Cek versi sekarang tanpa memasang apa pun. |
| `dhurva update` | Unduh file baru atau berubah dan pulihkan file terkelola yang hilang untuk semua target tersimpan. |
| `dhurva add claude` | Tambahkan Claude Code. Pilihan lainnya `codex` dan `antigravity`. |
| `dhurva uninstall` | Minta konfirmasi lalu hapus file terkelola yang masih cocok dengan catatan instalasi. |

**Kapan ada notifikasi?** Saat `version` atau `doctor` dijalankan, Dhurva memeriksa GitHub paling sering sekali per 24 jam. Jika ada versi baru, terminal menyarankan `dhurva update`. Membuka agent saja tidak memicu pemeriksaan. Saat offline, pemeriksaan lokal tetap berjalan. Gunakan `update --check` untuk melewati jeda harian.

Versi adalah ID pendek dari isi empat skill dan aturan global di `main`. Perubahan README saja tidak memicu update. CLI mencocokkan setiap file yang diunduh dengan ID objek GitHub sebelum menerapkan perubahan. Jika jaringan gagal atau isi tidak cocok, coba lagi nanti. Jika terjadi konflik, cadangkan edit lokal, pindahkan file yang dilaporkan ke luar folder skill, lalu ulangi perintah. Bandingkan cadangan sebelum menggabungkan kembali perubahan.

**Instalasi lama** dari `scripts/install.*` belum memiliki inventaris CLI. Cadangkan dan pindahkan empat folder skill lama pada tabel di bawah sebelum [memasang CLI](#mulai-cepat) sekali. File aturan yang sudah ada tetap milik pengguna. Update global tidak menyentuh salinan `.sdd` di proyek.

### Mengaktifkan perintah dhurva

Launcher berada di `~/.local/bin`. Jika folder ini belum ada di PATH, tambahkan ke PATH pengguna. Untuk langsung menjalankan dari terminal saat ini, gunakan salah satu perintah berikut.

```powershell
$env:Path += ";$HOME\.local\bin"
dhurva doctor
```

```bash
export PATH="$HOME/.local/bin:$PATH"
dhurva doctor
```

Agar berlaku di terminal baru, tambahkan `%USERPROFILE%\.local\bin` ke **Path** pengguna Windows atau simpan baris `export` di `~/.bashrc` atau `~/.zshrc` sesuai shell.

### Installer lokal dan bootstrap proyek

Perintah berikut khusus untuk pengguna yang sudah memiliki folder toolkit, misalnya dari [arsip ZIP](https://github.com/alviennn/dhurva-sdd/archive/refs/heads/main.zip). Installer lokal tidak mencatat target CLI. Untuk target yang sudah dikelola CLI, gunakan `dhurva add` atau `dhurva update`.

| Tujuan | PowerShell (dari folder toolkit) | Bash (dari folder toolkit) |
| --- | --- | --- |
| Pasang untuk **Antigravity / Gemini** | `.\scripts\install.ps1 -Target antigravity` | `bash scripts/install.sh --target antigravity` |
| Pasang untuk **Codex CLI** | `.\scripts\install.ps1 -Target codex` | `bash scripts/install.sh --target codex` |
| Pasang untuk **Claude Code** | `.\scripts\install.ps1 -Target claude` | `bash scripts/install.sh --target claude` |
| Pasang untuk **ketiga target global** | `.\scripts\install.ps1 -Target all` | `bash scripts/install.sh --target all` |
| Hanya bootstrap repo proyek | `.\scripts\install.ps1 -Target none -Project "D:\Project\aplikasi"` | `bash scripts/install.sh --target none --project "/path/to/aplikasi"` |
| Pasang global + bootstrap proyek sekaligus | `.\scripts\install.ps1 -Target codex -Project "D:\Project\aplikasi"` | `bash scripts/install.sh --target codex --project "/path/to/aplikasi"` |

> [!NOTE]
> Target bawaan adalah `antigravity`, termasuk saat hanya memberi `-Project` / `--project`. Gunakan `none` secara eksplisit untuk bootstrap lokal saja. Installer **tidak pernah menimpa** file aturan yang sudah ada — pesan `[KEEP]` menunjukkan file berbeda yang perlu dibandingkan secara manual. Rincian lengkap ada di [scripts/install.ps1](scripts/install.ps1) dan [scripts/install.sh](scripts/install.sh).

### File yang ditulis installer

| Target Global | Aturan Global | Folder Skill Terkelola |
| --- | --- | --- |
| Antigravity / Gemini | `~/.gemini/config/GEMINI.md` | `~/.gemini/config/skills/{sdd-lifecycle,sdd-teach,ponytail,playwright-cli}/` |
| Codex CLI | `~/.codex/AGENTS.md` | `~/.codex/skills/{sdd-lifecycle,sdd-teach,ponytail,playwright-cli}/` |
| Claude Code | `~/.claude/CLAUDE.md` | `~/.claude/skills/{sdd-lifecycle,sdd-teach,ponytail,playwright-cli}/` |

| Bootstrap di Repo Proyek | Perilaku |
| --- | --- |
| `AGENTS.md` | Disalin jika belum ada; file lama dipertahankan (`[KEEP]`). |
| `CLAUDE.md`, `.cursor/rules/sdd.mdc`, `.github/copilot-instructions.md` | Adapter tipis menunjuk ke `AGENTS.md` dan `docs/vault/` tanpa duplikasi aturan. |
| `.sdd/validate-vault.py`, `.sdd/route_lane.py`, & `docs/vault/` | Validator portabel (`--close`, `--diff`), router 0-token (`direct`/`assisted`/`guarded`), & folder vault siap pakai. |

<details>
<summary><strong>Cara memeriksa hasil pemasangan</strong></summary>

Contoh pemeriksaan untuk target Codex dari folder mana pun (sesuaikan path untuk Gemini/Claude berdasarkan tabel di atas):

```powershell
Test-Path "$HOME/.codex/AGENTS.md"
Test-Path "$HOME/.codex/skills/sdd-lifecycle/SKILL.md"
Test-Path "$HOME/.codex/skills/sdd-lifecycle/scripts/validate-vault.py"
Test-Path "$HOME/.codex/skills/sdd-teach/SKILL.md"
```

```bash
ls -l ~/.codex/AGENTS.md ~/.codex/skills/sdd-lifecycle/SKILL.md
ls -l ~/.codex/skills/sdd-lifecycle/scripts/validate-vault.py ~/.codex/skills/sdd-teach/SKILL.md
```

Untuk memeriksa aktivasi di agen, buka proyek Anda dan minta agen menyebut tahap awal, skill yang tersedia, serta aturan proyek yang dibacanya.

</details>

---

## Arsitektur Living Vault & Multi-Agen

<p align="center">
  <img src="assets/living-vault.svg" alt="Arsitektur Living Vault portabel lintas agen pada dhurva-sdd" width="100%" />
</p>

Seluruh keputusan, spesifikasi, dan bukti verifikasi disimpan sebagai Markdown ringkas di repo aplikasi Anda — sehingga Anda bisa merencanakan di **Antigravity**, mengerjakan Bolt di **Codex** atau **Claude Code**, dan meninjau di **Cursor** atau **Copilot** tanpa kehilangan konteks.

| File di Proyek Pengguna | Kapan Dibuat / Diperbarui | Isi Utama |
| --- | --- | --- |
| `AGENTS.md` | Bootstrap, Gate 2, atau saat aturan baru muncul | Perintah build/test/lint terverifikasi, konvensi, batas layanan pihak ketiga, keputusan tim |
| `docs/vault/changes/<feature>/` | Fitur / perubahan terisolasi | `spec.md` & `tasks.md` ringkas agar sesi cukup memuat konteks fitur aktif (*scoped context*) |
| `docs/vault/CODEBASE.md` | Stage 0 (sistem existing) | Revisi, peta area terdampak, kontrak, baseline tes, kendala |
| `docs/vault/PRD.md` | Stage 1 (proyek baru / fitur utama) | Masalah & bukti, persona, KPI, `REQ-XX` (`P0–P2`), non-goal, user journey, NFR/guardrails, & decision log ([template](templates/PRD.md)) |
| `docs/vault/INTENT.md` | Stage 1 (kontrak ringkas) | Tujuan, lingkup, non-goal, fakta domain, log persetujuan, & daftar kanonis `AC-XX` untuk validator |
| `docs/vault/UNITS.md` | Stage 2 & saat status berubah | Indeks tautan, dependensi dan status |
| `docs/vault/units/U-001.md` | Setiap Bolt | Detail satu Unit, AC, bukti aktual `PASS:`, hambatan dan titik lanjut |
| `DESIGN.md` | Saat ada antarmuka UI | Token warna/tipografi/spasi, kontrak komponen, screen ID, alur & recovery state |
| `docs/vault/MODEL_SPEC.md` | Saat ada ML / AI | Kontrak data, baseline, golden set, metrik, batas latensi/biaya, fallback |
| `docs/vault/RELEASE.md` | Stage 4 (Release) | Checklist prarilis, sinyal sehat, pemicu rollback, hasil smoke test pascarilis |

> Catat bukti dengan format ringkas: `PASS: <perintah atau artefak> → <hasil aktual>` beserta revisi dan cakupan yang belum terverifikasi. Jangan simpan kredensial atau data pengguna di dalam vault. Lihat [Template Living Vault](skills/sdd-lifecycle/references/vault-templates.md) dan [Panduan Multi-Agen & Handoff](skills/sdd-lifecycle/references/multi-agent.md).

---

## Skill Bundel & Ekosistem Pendamping

**4 skill dibundel langsung oleh installer** ke folder terpisah di direktori skill agen:

| Skill Bundel | Peran di Pipeline |
| --- | --- |
| **`sdd-lifecycle`** | Titik masuk utama 5 tahap SDD dan pemilih referensi track ([SKILL.md](skills/sdd-lifecycle/SKILL.md)). |
| **`sdd-teach`** | Menjelaskan keputusan, trade-off, dan bukti verifikasi secara jelas dalam bahasa pengguna di tiap tahap & jalur cepat ([SKILL.md](skills/sdd-teach/SKILL.md)). |
| **`ponytail`** | Memprioritaskan perubahan terkecil yang memanfaatkan ulang kode dan dependensi yang sudah ada saat Stage 3 Bolts ([Sumber MIT](https://github.com/DietrichGebert/ponytail/tree/025dd5eee267e68e46ea0ef5cfdfe55b8f8c2f60/skills/ponytail)). |
| **`playwright-cli`** | Pengujian browser UI nyata, viewport responsif, dan pemulihan state pada Stage 3 ([Sumber Microsoft](https://github.com/microsoft/playwright-cli/tree/783ef86e2b59985e5af2d0056c64801266c8e0a9/skills/playwright-cli)). |

### Pemetaan Skill Pendamping per Tahap

| Tahap | Skill yang Dirujuk (dimuat maksimal 1–3 yang paling relevan) |
| --- | --- |
| **Ground** | `sdd-lifecycle`, `sdd-teach`, `caveman-explore`, `research`, `investigate-first` *(+ `product-marketing` untuk lingkup GTM)* |
| **Intent** | `sdd-lifecycle`, `brainstorming`, `grilling`, `prototype` *(+ `customer-research`, `pricing` untuk produk/GTM)* |
| **Units & Design** | `writing-plans`, `codebase-design`, `domain-modeling`, `writing-for-agents`, `migration`, `supabase-postgres-best-practices` · UI/React: `design-taste-frontend`, `frontend-design`, `vercel-composition-patterns`, `antislop*`, `figma-*` · Marketing: `site-architecture`, `copywriting`, `cro`, `onboarding` |
| **Bolts** | `ponytail`, `playwright-cli`, `executing-plans`, `lean-build`, `tdd` / `test-driven-development`, `antislop`, `code-review`, `security-audit`, `verification-before-completion`, `finishing-a-development-branch`, `pr` *(+ `vercel-react-best-practices`, `web-design-guidelines`, `supabase-postgres-best-practices`, `diagnosing-bugs` / `surgical-patch` / `safe-refactor`, serta SEO/analytics bila relevan)* |
| **Release** | `sdd-lifecycle` (`production.md`), `security-audit`, `verification-before-completion`, `pr`, `wizard` *(+ `launch`, `directory-submissions`, `marketing-loops`, `/retro`)* |

Ketersediaan skill pendamping (termasuk skill resmi dari [anthropics/skills](https://github.com/anthropics/skills), [vercel-labs/agent-skills](https://github.com/vercel-labs/agent-skills), [supabase/agent-skills](https://github.com/supabase/agent-skills), pack engineering Matt Pocock, Superpowers, AntiSlop, Caveman, serta [coreyhaines31/marketingskills](https://github.com/coreyhaines31/marketingskills)) bergantung pada katalog agen. Pemetaan lengkap beserta mode pemanggilan tersedia di [Katalog Skill Pendamping](skills/sdd-lifecycle/references/skills-catalog.md). Jika skill tertentu tidak tersedia, agen menggunakan alat bawaan proyek dan mencatat keterbatasannya.

> Untuk menguji alur web dengan Playwright CLI, gunakan instalasi Playwright proyek atau pasang secara global lewat `npm install -g @playwright/cli`, siapkan browser uji, lalu tautkan hasil interaksi ke AC Bolt.

---

## Track Pengembangan

<p align="center">
  <img src="assets/sdd-blueprint-illustration.jpg" alt="Ilustrasi arsitektur lima tahap dhurva-sdd dari grounding sampai rilis produksi" width="100%" />
  <br />
  <sub><em>Dari kiri ke kanan: Grounding sistem → Framing Intent → Desain Unit &amp; Kontrak → Verifikasi Bolt → Rilis Produksi.</em></sub>
</p>

Saat Gate 2, pilih kriteria dari standar yang berlaku dan catat versi sumber, skenario uji, serta ambang kelulusannya ([Peta Standar & Bukti](skills/sdd-lifecycle/references/standards.md)):

| Track | Fokus Spesifikasi | Contoh Verifikasi |
| --- | --- | --- |
| [**Web & API**](skills/sdd-lifecycle/references/web.md) | Routing, rendering, kontrak API, cache, otorisasi, responsivitas, aksesibilitas | Tes endpoint/konsumen, build, alur browser Playwright, screenshot `1440px`/`375px`, navigasi keyboard |
| [**Mobile**](skills/sdd-lifecycle/references/mobile.md) | Navigasi, deep link, offline, izin, keyboard, safe area, penyimpanan lokal | Uji device/emulator, restart, penolakan izin, pemulihan offline, skala font, alur store |
| [**ML & AI**](skills/sdd-lifecycle/references/ml-ai.md) | Kontrak data, split bebas leakage, baseline, golden set, anggaran biaya & latensi | Bandingkan metrik pada dataset berversi, kandidat lulus vs ditolak, kasus gagal, fallback |
| [**Produksi**](skills/sdd-lifecycle/references/production.md) | Paritas env/secrets, migrasi + rollback, rollout bertahap, observabilitas | Uji migrasi terisolasi, audit keamanan, pemicu rollback, smoke test pascarilis |

---

## Validasi Vault & Contoh yang Bisa Dijalankan

### Routing lane (0 token), validasi rencana, & deteksi drift (`--diff`)

```sh
# 1. Klasifikasi lane deterministik sebelum membuat dokumen vault:
python .sdd/route_lane.py --task "perbaiki typo label tombol" --files "src/Button.tsx"

# 2. Validasi vault, deteksi drift git diff, & gerbang penutupan:
python .sdd/validate-vault.py .                 # cek struktur rencana (menerima todo)
python .sdd/validate-vault.py . --diff          # deteksi file di luar rencana & Unit terdampak
python .sdd/validate-vault.py . --close --unit 1 # tutup Unit 1 saat Unit lain masih berjalan
python .sdd/validate-vault.py . --close         # tutup seluruh proyek (wajib done + PASS:)
python .sdd/validate-vault.py . --change <fitur> --close # tutup scoped change

# Dari checkout toolkit ini:
python scripts/route_lane.py --task "migrasi skema auth" --json
python scripts/validate-vault.py <folder-proyek> --close
```

Pada instalasi global tanpa bootstrap proyek, jalankan `scripts/validate-vault.py` langsung dari folder skill `sdd-lifecycle` terpasang dengan argumen yang sama. Validator memastikan setiap AC di `INTENT.md` tercakup di `UNITS.md` dan mode `--close` menolak status terbuka, gagal, atau bukti tanpa awalan `PASS:`.

### Tiga contoh executable di repository ini

| Contoh | Domain | Apa yang Dibuktikan | Panduan |
| --- | --- | --- | --- |
| **Ekspor CSV** | Backend / CLI (Brownfield) | Menambah filter periode sambil menjaga kompatibilitas byte-for-byte ekspor lama + `--close` lulus | [examples/csv-export/README.md](examples/csv-export/README.md) |
| **Pratinjau Judul** | Web UI (Playwright Chromium) | Alur sukses, validasi spasi, fokus kembali, & pemulihan via Enter pada `1440×900` & `375×812` + tangkapan layar | [examples/web-form/README.md](examples/web-form/README.md) |
| **Pemilah Tiket** | ML / AI Offline | Dataset berversi `tickets-v1.csv`, bebas data leakage, kandidat Naive Bayes lulus (`exit 0`) & baseline mayoritas ditolak (`exit 1`) | [examples/ml-classifier/README.md](examples/ml-classifier/README.md) |

---

## Panduan Mendalam

<details>
<summary><strong>Memilih jalur proyek (Greenfield, Brownfield, Monorepo, Migrasi, Jalur Cepat)</strong></summary>

| Kondisi Nyata | Mulai Dari | Yang Diperiksa |
| --- | --- | --- |
| Folder kosong, brief, atau hanya file bootstrap | **Intent** | Pengguna pertama, masalah, satu hasil terukur, batas rilis pertama |
| Aplikasi existing, fork, starter yang sudah berjalan | **Ground** | Perilaku nyata, instruksi lokal, perubahan pengguna, kontrak, baseline tes |
| Package baru di monorepo | **Ground** workspace → **Intent** package | Konfigurasi bersama, dependensi, pemilik kontrak, konsumen |
| Aplikasi baru memakai API atau data lama | **Intent** aplikasi + **Ground** integrasi | Versi API, contoh respons, batas kompatibilitas, penanganan kegagalan |
| Migrasi atau penggantian sistem | **Ground** | Data lama, perilaku yang harus bertahan, urutan transisi, pemulihan |
| Pertanyaan, typo, atau perbaikan kecil terisolasi | **Jalur cepat** (*Escape Hatch*) | Jawab langsung atau lakukan perubahan terfokus dan verifikasi hasilnya |

Perintah seperti *"skip spec"* atau *"langsung coding"* mengaktifkan jalur cepat sambil tetap mempertahankan verifikasi fakta, bukti hasil, dan konfirmasi tindakan destruktif. Baca selengkapnya di [Panduan Pengerjaan Proyek](skills/sdd-lifecycle/references/project-workflows.md).

</details>

<details>
<summary><strong>Desain UI dari sistem sampai layar (<code>DESIGN.md</code>)</strong></summary>

1. **Brief & inventaris:** Tentukan tugas pengguna, perangkat, metode input, bahasa, serta inventaris token/komponen yang sudah ada pada produk existing.
2. **Fondasi visual:** Tetapkan peran warna per tema (kontras terukur), tipografi, line height, spacing, grid, radius, elevation, ikon, dan motion.
3. **Kontrak komponen:** Catat anatomi, variant, event, navigasi keyboard/sentuh, nama aksesibel, dan kombinasi state (`default`, `hover`, `focus-visible`, `disabled`, `loading`, `empty`, `error`).
4. **Alur & spesifikasi layar:** Beri ID layar terhubung ke AC, entry point, aksi utama, dan seluruh kondisi pemulihan (*empty*, *loading*, *error*, *unauthorized*, *stale*).
5. **Prototipe & paritas Figma:** Uji konten panjang, data kosong, viewport sempit/lebar, serta kembalinya fokus setelah dialog/error.
6. **Review & QA:** Verifikasi satu tugas utama dan satu alur pemulihan di browser nyata dengan viewport, tema, dan fixture yang sama.

Referensi lengkap: [Panduan Design System](skills/sdd-lifecycle/references/ui-design-system.md) · [Spesifikasi & Contoh Layar](skills/sdd-lifecycle/references/ui-screens.md).

</details>

<details>
<summary><strong>Contoh alur satu fitur sampai rilis (Filter Periode Ekspor CSV)</strong></summary>

**Permintaan:** *"Tambahkan filter periode pada ekspor CSV. Ekspor terjadwal yang ada harus tetap berjalan."*

| Langkah | Catatan Ringkas |
| --- | --- |
| **Ground** | Temukan route ekspor, pembentuk CSV, job terjadwal, dan tesnya. Rekam keluaran lama sebagai baseline. |
| **Intent** | `AC-01` ekspor tanpa filter setara baseline; `AC-02` filter mengikuti zona waktu & batas inklusif/eksklusif; `AC-03` hasil kosong tetap mengeluarkan header benar. |
| **Units & Design** | Kunci kontrak parameter tanggal; bila ada UI, tetapkan validasi rentang terbalik dan pesan hasil kosong. |
| **Bolt 1** | Implementasi filter pada pemilik logika ekspor, jalankan fixture batas awal/akhir & kosong → bukti `AC-02`, `AC-03`. |
| **Bolt 2** | Jalankan ekspor biasa & job terjadwal tanpa parameter baru, bandingkan byte-for-byte dengan baseline → bukti `AC-01`. |
| **Release** | Validasi `--close`, uji ekspor lama & terfilter, catat pemicu rollback, penanggung jawab, dan hasil smoke test. |

</details>

<details>
<summary><strong>Prompt harian & protokol handoff lintas sesi / agen</strong></summary>

- **Mulai Bolt setelah Gate 2:**
  > *"Baca AGENTS.md dan cari Unit siap di indeks. Buka hanya berkas Unit itu, kerjakan Bolt pertama yang siap, uji AC dan catat buktinya."*
- **Melanjutkan di agen lain (Antigravity ↔ Codex ↔ Claude Code):**
  > *"Baca AGENTS.md dan berkas Unit aktif. Cocokkan revisi dan perubahan lokal dengan catatan handoff, lalu lanjutkan dari pemeriksaan terakhir."*
- **Meninjau UI sebelum coding:**
  > *"Tinjau `DESIGN.md` bersama alur di `INTENT.md`. Jalankan tugas utama dan alur pemulihan pada preview, lalu catat masalah atau keputusan untuk Gate 2."*
- **Menyiapkan rilis (Stage 4):**
  > *"Cocokkan semua AC dengan bukti terbaru dan jalankan `--close`. Susun `docs/vault/RELEASE.md` berisi status migrasi, smoke test, sinyal sehat, dan langkah rollback untuk persetujuan Gate 3."*

Untuk menghemat token, mulai sesi baru (atau `/compact`) tepat setelah **Gate 2** dan di antara **Unit besar**.

</details>

<details>
<summary><strong>Pemecahan masalah umum</strong></summary>

| Gejala | Pemeriksaan & Tindakan |
| --- | --- |
| Skill belum terdeteksi | Cocokkan target instalasi dan lokasi `SKILL.md` pada tabel instalasi, pastikan memakai akun/agen yang sama, lalu buka sesi baru. |
| Ada `docs/vault/` tapi kosong | Bootstrap hanya menyiapkan folder dan instruksi proyek; mulai Stage 0 (Ground) atau Stage 1 (Intent) untuk mengisi dokumen pertama. |
| Aturan lama masih muncul | Installer mempertahankan file lama (`[KEEP]`). Bandingkan `AGENTS.md` / aturan global lama dengan template terbaru dan gabungkan seperlunya. |
| Skill pendamping belum terpasang | Gunakan alat bawaan proyek (linter, tes, checker kontras), lalu catat alat yang dipakai dan keterbatasan yang tersisa. |
| Tugas kecil mendapat rencana terlalu panjang | Nyatakan lingkup kecilnya atau minta jalur cepat (*"perbaiki typo ini langsung"*). |
| Bolt bertanda selesai tapi bukti kurang | Jalankan `validate-vault.py . --close`; buka kembali Bolt yang belum memiliki perintah, revisi, dan hasil aktual `PASS:`. |
| Dua agen menyentuh area yang sama | Bagi kepemilikan menurut file/kontrak, sinkronkan status di `UNITS.md`, lalu uji ulang integrasi setelah penggabungan. |

</details>

---

## Peta Repository

| Lokasi | Isi |
| --- | --- |
| [rules/GLOBAL_SDD.md](rules/GLOBAL_SDD.md) | Aturan global, pemanggilan skill, 5 tahap, gerbang persetujuan, efisiensi token, & jalur cepat |
| [skills/sdd-lifecycle/SKILL.md](skills/sdd-lifecycle/SKILL.md) | Titik masuk skill SDD, progressive disclosure, & validator portabel ([scripts/validate-vault.py](skills/sdd-lifecycle/scripts/validate-vault.py)) |
| [skills/sdd-lifecycle/references/](skills/sdd-lifecycle/references/) | Referensi proyek, web, mobile, ML/AI, produksi, design system, layar, vault, multi-agent, standar, & [katalog skill](skills/sdd-lifecycle/references/skills-catalog.md) |
| [skills/sdd-teach/SKILL.md](skills/sdd-teach/SKILL.md) | Skill penjelasan keputusan SDD, walkthrough, & template ringkasan ([explanation-formats.md](skills/sdd-teach/references/explanation-formats.md)) |
| [skills/ponytail/](skills/ponytail/) & [skills/playwright-cli/](skills/playwright-cli/) | Skill bundel untuk implementasi minimal dan verifikasi UI browser |
| [templates/](templates/) | Template universal `AGENTS.md`, [template PRD.md](templates/PRD.md), serta adapter tipis untuk Claude Code, Cursor, & GitHub Copilot |
| [scripts/](scripts/) | Installer [PowerShell](scripts/install.ps1), [Bash](scripts/install.sh), router [route_lane.py](scripts/route_lane.py), & wrapper [validate-vault.py](scripts/validate-vault.py) |
| [examples/](examples/) | Tiga contoh runnable: [csv-export](examples/csv-export/README.md), [web-form](examples/web-form/README.md), & [ml-classifier](examples/ml-classifier/README.md) |
| [assets/](assets/) | Banner brand `dhurva tech`, ilustrasi blueprint isometrik, & diagram arsitektur vektor SVG |
| [CONTRIBUTING.md](CONTRIBUTING.md) & [CHANGELOG.md](CHANGELOG.md) | Panduan kontribusi, invarian ukuran/token, & catatan rilis |
| [LICENSE](LICENSE) | Lisensi MIT |

---

<div align="center">
  <sub>Dirancang untuk kolaborasi manusia &amp; agen coding yang terukur, transparan, dan portabel · Berlisensi <a href="LICENSE">MIT</a></sub>
</div>
