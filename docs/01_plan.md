# Project Plan: ExpenseTrackerCLI
------------------
## Problem and Users
Mahasiswa sering tidak tahu uangnya habis untuk apa saja, karena pengeluaran kecil tidak dicatat.
ExpenseCLI adalah aplikasi terminal untuk mencatat pengeluaran harian dan melihat totalnya per kategori.
Pengguna: mahasiswa yang memakai laptop.

## SDLC Method
**Waterfall.** Aplikasinya sederehana dan fiturnya sudah jelas dari awal (tambah, lihat, hapus, total, simpan ke file), sehingga setiap tahap cukup dikerjakan sekali secara berurutan: Plan, Requirements, Use Case, Design, Code, Test.

## Members and Tasks
| No | Fitur | Perintah |
|----|-------|----------|
| 1 | Tambah pengeluaran (judul, nominal, kategori) | `add` |
| 2 | Lihat daftar pengeluaran | `list` |
| 3 | Hapus pengeluaran berdasarkan nomor | `delete` |
| 4 | Lihat total pengeluaran (keseluruhan dan per kategori) | `total` |
| 5 | Simpan dan muat data dari `expenses.json` | otomatis |

## Anggota dan Tugas

| Anggota | Tahap yang dikerjakan |
|---------|-----------------------|
| Claresta Amelinda Hutauruk (NRP: 50252521184) | Menulis draft requirements, review use case, merancang commands, code `add`, `list`, `total`, menguji fitur B |
| Mushallina Dzikri Rozana (NRP: 5025251218) | Review requirements, membuat diagram dan deskripsi use case, merancang format data dan struktur fungsi, code `delete` dan simpan/muat file, menguji fitur A |
| Berdua | Plan, `README.md`, slide presentasi, perbaikan bug |

## Schedule
Periode: Senin 30 November 2026 sampai Senin 14 Desember 2026 (presentasi).

| Tanggal | Tahap | Output |
|---------|-------|--------|
| 4 Desember  | Membuat Github dan Planning | `docs/01_plan.md` |
| 5 Desember  | Membuat Requirements | `docs/02_requirements.md` |
| 6 Desember - 7 Desember | Membuat Use Case | `docs/03_use_case/use_cases.md` |
| 8 Desember | Design | `docs/04_design.md` |
| 9 Desember  | Membuat Code | `README.md`|
| 10 - 12 Desember  | Testing dan memperbaiki bugs | `docs/05_testing.md` |
| 13 Desember  | Membuat PPT | `slides.pdf` |
| 14 Desember  | Final Check | `README.md` |
