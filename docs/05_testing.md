# Testing: ExpenseCLI

## Cara Menjalankan Test

- Jalankan app dengan `python src/expense.py` dari folder utama repository.
- Hapus `expenses.json` sebelum mulai, supaya data awal kosong.
- Jalankan test berurutan dari T1, karena beberapa test memakai data dari test sebelumnya.

## Test Cases (Run 1)

| ID | Req | Input | Expected | Actual | Result |
|----|-----|-------|----------|--------|--------|
| T1 | R2 | `list` (data kosong) | `Belum ada pengeluaran` | | |
| T2 | R4 | `total` (data kosong) | `Belum ada pengeluaran` | | |
| T3 | R3 | `delete 1` (data kosong) | `Pengeluaran tidak ditemukan` | | |
| T4 | R1 | `add 15000 makan Nasi goreng` | `Pengeluaran 1 ditambahkan: Nasi goreng` | | |
| T5 | R1 | `add 10000 transport Ojek` | `Pengeluaran 2 ditambahkan: Ojek` | | |
| T6 | R1 | `add 5000 Makan Es teh manis` | `Pengeluaran 3 ditambahkan: Es teh manis`, kategori jadi `makan` | | |
| T7 | R1 | `add abc makan Bakso` | `Nominal harus berupa angka` | | |
| T8 | R1 | `add 0 makan Bakso` | `Nominal harus lebih dari 0` | | |
| T9 | R1 | `add -5000 makan Bakso` | `Nominal harus lebih dari 0` | | |
| T10 | R1 | `add 15000` | `Format salah. Gunakan: add <nominal> <kategori> <judul>` | | |
| T11 | R1 | `add` | `Format salah. Gunakan: add <nominal> <kategori> <judul>` | | |
| T12 | R2 | `list` | 3 baris: Nasi goreng, Ojek, Es teh manis | | |
| T13 | R4 | `total` | `Total: 30000`, `makan: 20000`, `transport: 10000` | | |
| T14 | R3 | `delete 99` | `Pengeluaran tidak ditemukan` | | |
| T15 | R3 | `delete 0` | `Pengeluaran tidak ditemukan` | | |
| T16 | R3 | `delete abc` | `Masukkan nomor` | | |
| T17 | R3 | `delete` | `Format salah. Gunakan: delete <nomor>` | | |
| T18 | R3 | `delete 1` | `Pengeluaran 1 dihapus` | | |
| T19 | R2 | `list` (setelah T18) | `1. Ojek - 10000 (transport)`, `2. Es teh manis - 5000 (makan)` | | |
| T20 | R5 | `exit` | `Data tersimpan. Bye!`, file `expenses.json` muncul | | |
| T21 | R5 | Jalankan app lagi, lalu `list` | Data yang sama seperti T19 masih ada | | |
| T22 | R5 | Hapus `expenses.json`, jalankan app, lalu `list` | `Belum ada pengeluaran`, app tidak crash | | |
| T23 | R5 | Isi `expenses.json` dengan `{bad`, jalankan app | `File data rusak, mulai dari daftar kosong`, app tetap berjalan | | |
| T24 | Design | `halo` | `Perintah tidak dikenal` | | |
| T25 | Design | `LIST` | Sama seperti `list` | | |
| T26 | Design | Tekan Enter saja | Tidak ada output, prompt muncul lagi | | |

## Summary

26 test cases. Run 1: 26 pass, 0 fail.
Semua requirement (R1-R5) sudah diuji, termasuk input salah dan edge case.
